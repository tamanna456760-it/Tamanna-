from __future__ import annotations

import json
from pathlib import Path

import pytest

from scripts import sync_book_knowledge


def test_iter_local_books_rejects_missing_directory(tmp_path):
    with pytest.raises(ValueError, match="does not exist"):
        list(sync_book_knowledge.iter_local_books(tmp_path / "missing"))


def test_load_catalog_requires_public_domain_license(tmp_path):
    catalog = tmp_path / "books.json"
    catalog.write_text(json.dumps({"books": [
        {"title": "Example", "url": "https://example.org/book.txt", "license": "Copyrighted"}
    ]}), encoding="utf-8")

    books = sync_book_knowledge.load_catalog(catalog)
    assert books[0]["license"] == "Copyrighted"

    with pytest.raises(ValueError, match="public-domain/CC0"):
        sync_book_knowledge.sync_books(
            books_dir=tmp_path,
            catalog=catalog,
        )


def test_sync_local_markdown_without_catalog(tmp_path):
    books_dir = tmp_path / "books"
    books_dir.mkdir()
    (books_dir / "guide.md").write_text(
        "A bounded book knowledge sample about account security.",
        encoding="utf-8",
    )
    catalog = tmp_path / "catalog.json"
    catalog.write_text(json.dumps({"books": []}), encoding="utf-8")

    result = sync_book_knowledge.sync_books(
        books_dir=books_dir,
        catalog=catalog,
    )

    assert result["status"] == "ok"
    assert result["documents_indexed"] >= 1
    assert result["owner_id"] == "tamanna-public"
    matches = sync_book_knowledge.VectorKnowledgeStore(
        sync_book_knowledge.LocalFeatureEmbedder(),
    ).search("account security", owner_id="tamanna-public", limit=3)
    assert matches


def test_coding_books_pack_is_available_to_public_retrieval():
    source = Path(__file__).resolve().parents[1] / "data" / "books" / "coding" / "CODING_BOOKS_KNOWLEDGE.md"
    assert source.is_file()

    store = sync_book_knowledge.VectorKnowledgeStore(
        sync_book_knowledge.LocalFeatureEmbedder(),
    )
    store.index_text(
        source.read_text(encoding="utf-8"),
        owner_id="tamanna-public",
        source="book:coding:Coding-Books-Knowledge",
        title="Coding Books Knowledge",
    )

    matches = store.search(
        "data structures algorithms Python Git testing and backend APIs",
        owner_id="tamanna-public",
        limit=3,
    )
    assert matches
    assert "Coding Books Knowledge" in {
        str(match.get("title") or "") for match in matches
    }
