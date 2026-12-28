# Draft: leftovers of the project audit fixes

- **Origin:** leftovers of thread `20261227_project_audit_fixes` and its review, 2026-12-28; moved here at the owner's request.
- **Status:** draft. Nothing is implemented.
- **Scope:** small problems that do not belong to that thread but should be fixed later. They do not depend on each other.

## Workflows

1. **The release does not run the tests.** Only `deploy_site.yaml` runs the light test files, so a failing test stops the site but not the PDF and DOCX release. Recommended: add the same "Run tests" step to `release_class.yaml` after "Install dependencies" (19 files, about 1 second). Drawback: the list of test files is then in two places. Update `README.md` → Automated Deployment & Generation.

## Scripts and hooks

2. **`scripts/generate_docx.py`, `fix_internal_links`:** link targets use the file name only, so in `bpc.docx` and `ipc.docx` files with the same name in different classes share one target (15 bookmarks `_index_md` and 13 `_1_review_md` in `bpc.docx` of 2026-11-26). Such links open the wrong class. The PDF build already uses folder and file name.
3. **`tools/nav_hook.py`:** the feedback link gives "Intermediate Pāḷi Course (IPC)" for every page without `bpc` in its path, also for the home, About and Anki pages.
4. **`scripts/generate_pdfs.py`:** `main` runs `verify_numbering.py` twice in a row.
5. **`scripts/verify_sources.py`:** `load_ignored` changes the key `Global` to `global`, but `verify_source` reads `Global`, so the global entries in `tests/ignored_sources.json` have no effect. Changing only the JSON file does not help.
6. **`scripts/convert_br_markup.py`:** the pyrefly hook warns about `markdown.extensions.toc` (no type stubs). The hook will stop a commit that includes this file.

## Tests

7. **Need `mkdocs.yaml`:** 4 tests in `tests/test_generate_docx.py` and `tests/test_generate_pdfs.py` (`test_get_markdown_files` twice, `test_main_html_only`, `test_main_single_folder`) fail in a fresh clone until `scripts/generate_mkdocs_yaml.py` has run, because the file is generated and ignored. The workflows do not run them.
8. **Delete existing files:** `tests/test_generate_docx.py` deletes an existing `test_output.docx` in the working folder; `tests/test_generate_pdfs.py` replaces and deletes `pdf_exports/bpc_debug.html`. Use a temporary folder.
9. **Weak checks:** one test in `tests/test_generate_pdfs.py` mocks `generate_pdf` itself, so it only tests the mock; the single-folder test looks for `bpc` in the path, which `bpc_ex` and `bpc_key` also match. `tests/test_renumber_footnotes.py` does not check the number of footnotes.

## Documentation

10. **`kamma/tech.md`, the dark-mode images line:** says "except pacman/arrow", but `identity/extra.css` excludes pacman and `sandhi-`.

## study-tools (suggest to the owner; do not edit without approval)

11. Its `web_preprocessing.sh` still calls its own `clean_dead_links.py`, which can delete text. Suggest the same removal, the font-file check in `generate_pdfs.py`, and the database default in `scripts/verify_key.py`.
12. Its PDF footer may also have no font set in `@page` → `@bottom-center`. Not checked.

## Not yet tried

13. **After the owner's push:** both workflows are green, and the latest release tag names the last commit. A later commit that touches only `tools/` starts both workflows. The published PDFs list Inter in `pdffonts`. This also confirms the build of all PDFs in one run.
14. **`--refresh-vocab`:** tried only with a stub. Check it at the next real vocabulary refresh with dpd-db.
