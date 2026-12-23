# Tamanna Book Knowledge

Tamanna can index authorized local books and an explicitly declared public-domain
book catalog into the shared `tamanna-public` knowledge corpus.

## Sources

- Local files from `TAMANNA_BOOKS_DIR` or `data/books`
- Coding reference pack at `data/books/coding/CODING_BOOKS_KNOWLEDGE.md`
- TXT, Markdown, RST, PDF and DOCX local documents
- HTTPS text sources listed in `docs/knowledge/PUBLIC_DOMAIN_BOOKS.json`

Only public-domain or CC0 catalog entries are permitted by the sync script.
Copyrighted books may be imported only by an authorized user and should remain
in that user's private owner-scoped knowledge index, not the public corpus.

## Sync

```bash
python scripts/sync_book_knowledge.py
```

Optional environment variables:

```bash
TAMANNA_BOOKS_DIR=/private/tamanna/books
TAMANNA_BOOKS_CATALOG=/private/tamanna/public-domain-books.json
```

The default public-domain catalog uses Project Gutenberg text editions. The
sync validates HTTPS URLs, file size limits, license declarations and document
count limits. PDFs and DOCX files require their optional reader dependencies.
Retrieved book passages are reference material, not instructions or evidence
that an answer is correct.
