#!/usr/bin/env python3
"""Add books to Tamanna's public knowledge index.

Supports local TXT/Markdown/RST/PDF/DOCX files and a JSON catalog of
public-domain text sources. Downloaded sources must declare public-domain
licensing in the catalog.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from tamanna_ai.knowledge.document_loader import load_document_text
from tamanna_ai.knowledge.vector_store import LocalFeatureEmbedder, VectorKnowledgeStore

DEFAULT_BOOKS_DIR = BASE_DIR / "data" / "books"
DEFAULT_CATALOG = BASE_DIR / "docs" / "knowledge" / "PUBLIC_DOMAIN_BOOKS.json"
MAX_DOWNLOAD_BYTES = 15 * 1024 * 1024
MAX_DOCUMENTS = 500
MAX_DOCUMENT_BYTES = 10 * 1024 * 1024
SUPPORTED_SUFFIXES = {".txt", ".md", ".rst", ".pdf", ".docx"}


def validate_http_url(value: str) -> str:
    value = value.strip()
    if not re.fullmatch(r"https://[A-Za-z0-9._~-]+(?:/[A-Za-z0-9._~!$&'()*+,;=:@%/-]*)?", value):
        raise ValueError("Book URLs must use HTTPS")
    return value


def download_text(url: str, destination: Path) -> Path:
    url = validate_http_url(url)
    destination = destination.resolve()
    if destination.suffix.lower() not in {".txt", ".md", ".rst"}:
        raise ValueError("Public catalog text downloads must use TXT, Markdown or RST")
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Tamanna-AI-Public-Domain-Knowledge"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            size = int(response.headers.get("Content-Length", "0") or 0)
            if size > MAX_DOWNLOAD_BYTES:
                raise ValueError("Downloaded book exceeds the 15 MiB limit")
            data = response.read(MAX_DOWNLOAD_BYTES + 1)
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"Book download returned HTTP {exc.code}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Book download network error: {exc.reason}") from exc
    if len(data) > MAX_DOWNLOAD_BYTES:
        raise ValueError("Downloaded book exceeds the 15 MiB limit")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)
    return destination


def iter_local_books(directory: Path):
    directory = directory.resolve()
    if not directory.is_dir():
        raise ValueError("Books directory does not exist")
    count = 0
    for path in sorted(directory.rglob("*")):
        if not path.is_file() or path.is_symlink():
            continue
        if path.suffix.lower() not in SUPPORTED_SUFFIXES:
            continue
        count += 1
        if count > MAX_DOCUMENTS:
            raise ValueError("Book library exceeds the 500-document limit")
        yield path


def load_catalog(path: Path) -> list[dict]:
    path = path.resolve()
    if not path.is_file() or path.is_symlink():
        raise ValueError("Book catalog must be a regular file")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("books"), list):
        raise ValueError("Book catalog must contain a books array")
    books = data["books"]
    if len(books) > MAX_DOCUMENTS:
        raise ValueError("Book catalog exceeds the 500-document limit")
    return books


def sync_books(*, books_dir: Path, catalog: Path) -> dict:
    store = VectorKnowledgeStore(LocalFeatureEmbedder())
    documents = 0
    chunks = 0
    skipped_public_sources: list[str] = []

    for path in iter_local_books(books_dir):
        text = load_document_text(path, max_bytes=MAX_DOCUMENT_BYTES)
        if not text.strip():
            continue
        digest = hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]
        source = f"book:local:{path.name}:{digest}"
        chunks += store.index_text(
            text,
            owner_id="tamanna-public",
            source=source,
            title=f"Book: {path.stem}",
        )
        documents += 1

    cache = books_dir / "public-domain"
    for entry in load_catalog(catalog):
        if not isinstance(entry, dict):
            continue
        title = str(entry.get("title") or "").strip()[:200]
        url = str(entry.get("url") or "").strip()
        license_name = str(entry.get("license") or "").strip()
        if not title or not url or license_name.casefold() not in {"public domain", "cc0"}:
            raise ValueError("Each public catalog book needs title, HTTPS URL, and public-domain/CC0 license")
        try:
            url = validate_http_url(url)
            suffix = Path(url.split("?", 1)[0]).suffix.lower()
            if suffix not in {".txt", ".md", ".rst"}:
                raise ValueError("Catalog sources must point to TXT, Markdown or RST files")
            safe_name = re.sub(r"[^A-Za-z0-9._-]+", "-", title).strip("-").lower()
            path = download_text(url, cache / f"{safe_name}{suffix}")
            text = load_document_text(path, max_bytes=MAX_DOCUMENT_BYTES)
        except (OSError, ValueError, RuntimeError) as exc:
            skipped_public_sources.append(f"{title}: {exc}")
            continue
        if not text.strip():
            continue
        source = f"book:public-domain:{url}"
        chunks += store.index_text(
            text,
            owner_id="tamanna-public",
            source=source,
            title=f"Book: {title}",
        )
        documents += 1

    return {
        "status": "ok",
        "documents_indexed": documents,
        "chunks_indexed": chunks,
        "owner_id": "tamanna-public",
        "embedding": "local-feature",
        "hosted_api_used": False,
        "skipped_public_sources": skipped_public_sources,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--books-dir", default=os.getenv("TAMANNA_BOOKS_DIR", str(DEFAULT_BOOKS_DIR)))
    parser.add_argument("--catalog", default=os.getenv("TAMANNA_BOOKS_CATALOG", str(DEFAULT_CATALOG)))
    args = parser.parse_args()
    try:
        result = sync_books(
            books_dir=Path(args.books_dir),
            catalog=Path(args.catalog),
        )
    except (OSError, ValueError, RuntimeError, json.JSONDecodeError) as exc:
        print(f"Book knowledge sync failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    for key, value in result.items():
        print(f"{key}: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
