## Thread
- **ID:** 20261113_br_markup
- **Objective:** Replace raw `<br>` and `{: … }` in the six English course folders with plain-text conventions; recreate the layout at build time for web, PDF and DOCX.

## Files Changed
- `docs/{bpc,bpc_ex,bpc_key,ipc,ipc_ex,ipc_key}/**` (131 files) — markup converted
- `scripts/convert_br_markup.py` (new) — idempotent converter with a no-data-loss invariant
- `tools/clean_markup.py` (new) — `stack_table_cells`, `mark_attributions`
- `tools/markup_hook.py` (new) — MkDocs hook, registered first in `scripts/generate_mkdocs_yaml.py`
- `scripts/generate_pdfs.py`, `scripts/generate_docx.py` — use the shared transforms
- `scripts/verify_key.py`, `scripts/verify_docx_content.py`, `kamma/audit/scripts/key_vs_ex.py` — read the new formats
- `scripts/web_preprocessing.sh`, `scripts/pdf_preprocessing.sh` — run `rewrite_sutta_links.py --write` and the converter
- `README.md`, `kamma/tech.md` — registry entry, "Clean markup conventions"
- `tests/` is git-ignored (local only): `test_clean_markup.py`, `test_convert_br_markup.py`, `test_markup_hook.py` (new in review)

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | major | `tools/markup_hook.py`, `scripts/generate_pdfs.py` (`generate_reference_pdfs`) | The hook and the PDF reference builds stacked every spaced ` / ` in a table row, on all pages. `docs/generated/abbreviations.md:81` has `(should / could / may / might)`, which rendered as 4 stacked lines on web and in `abbreviations.pdf`/`vocab.pdf`. DOCX was not affected (its reference path does not stack). | The exporter output uses ` / ` as plain text; the spec's "stack" meaning only holds for the hand-written course sources. | FIXED: hook stacks only for the six course folders; `pre_process_content(..., stack_cells=False)` for the generated vocab/abbreviations PDFs. |
| 2 | nit | `scripts/verify_docx_content.py` | `ruff format` reformatted the whole file, so the diff is far larger than the 4 functional lines. | Noisy review and blame; no behaviour change. | None needed; mention in the commit message. |
| 3 | minor (design) | `tools/clean_markup.py` | A future spaced ` / ` in any course table cell (e.g. prose like "and / or") will stack. | Intended convention (documented in `kamma/tech.md`), but it is a silent trap for editors. | Left as is; documented. |
| 4 | note | working tree | `kamma/audit/bpc-audit.md` and `AGENTS.md` are modified but are not part of this thread's changes. | Likely the owner's own edits. | Not touched; the owner should decide what to commit with this thread. |

## Fixes Applied
- Finding 1: scoped the stacking to the course folders (web hook, PDF reference builds). Added `test_markup_hook.py` (3 tests) and a PDF test for `stack_cells=False`.

## Test Evidence
- `grep -ro '<br>'` and `grep -ro '{:'` over the 6 folders (scope: all 6 folders) → 0 / 0
- `uv run python scripts/convert_br_markup.py` dry run (scope: 129 files) → 0 changes, 0 invariant failures (idempotent)
- `uv run python scripts/verify_key.py` (scope: whole BPC + IPC) → exit 0; word-coverage warnings 63 for IPC, matching the plan's baseline (BPC 465 per the plan's notes; only the IPC line was re-read in this review)
- `uv run pytest tests/test_markup_hook.py test_clean_markup.py test_convert_br_markup.py test_verify_key.py test_generate_docx.py test_generate_pdfs.py test_generate_mkdocs_yaml.py` (scope: 7 targeted files) → 111 passed, 1 failed (`test_pdf_copy_paste_pali_diacritics`: the Inter fonts are absent from this machine; pre-existing, in the thread's Notes)
- ruff check/format, pyright, pyrefly (scope: all touched `.py` incl. new files) → clean; 0 errors / 0 diagnostics
- `uv run mkdocs build` after the fix (scope: whole site) → exit 0, 0 warnings; `generated/abbreviations` keeps `(should / could / may / might)` on one line; course pages still have `<br/>` stacks
- Phase 6 results (before/after DOCX text diff, PDF alignment, the 5 rewritten fragments) are as recorded in the plan's Notes; not re-run by this review

## Not Verified
- PDF and DOCX were not rebuilt after the fix. The fix touches only the reference PDFs (vocab, abbreviations) and has unit tests; a rebuild of `abbreviations.pdf` would confirm it.
- `verify_docx_content.py` / `verify_pdf_content.py` were not re-run in this review (plan notes: 0 findings).
- BPC warning count of `verify_key.py` was not re-checked against 465 (only the IPC line was read).
- CodeRabbit: not run (not requested in the environment; the independent review covered the diff manually).
- `docs/` diff (about 3,950 lines) was checked by the converter's invariant, the grep counts and a check that no added line has an odd number of `**`; it was not read line by line.

## Verdict
PASSED
- Review date: 2026-11-14
- Reviewer: Claude (Sonnet 5.5), fresh session, independent of the implementation
