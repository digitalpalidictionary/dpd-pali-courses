# Plan: Word exercise table borders and width (#14)

GitHub issue: https://github.com/digitalpalidictionary/dpd-pali-courses/issues/14 (`ref #14`)

Status: **approved** (user, 2026-12-29). Spec: `spec.md`.

## Architecture Decisions

- All in `scripts/generate_docx.py`, in the `_ex` branch of `post_process_docx` (python-docx), after the existing last-row merge. Pandoc cannot set borders or widths per table, and a reference `.docx` template would change all six files.
- Widths are one constant keyed by column count. All exercise tables of a given column count share headings, so no matching by text.
- Borders are written on each table, not in the `Table` style, so Google Docs keeps them.
- No new dependency and no new script.

## Model Strategy

| Phase | Tier | Suggested model | Reason |
| --- | --- | --- | --- |
| 1 | Fast | Sonnet | small, fully specified code change with tests |
| 2 | Fast | Sonnet | builds and checks |

## Phase 1 — Borders and widths — *Fast*

- [x] Add a failing test to `tests/test_generate_docx.py`: build a docx in a temp folder from a small Markdown with a 5-, 4- and 2-column table (each ending in `| |`), run `post_process_docx(path, "ipc_ex")`, assert per table: six `single` borders, `tblW` 9228 `dxa`, fixed layout, `gridCol` widths from the spec, each `tcW` (merged cell = sum). Add one assert that `"ipc_key"` leaves tables untouched.
  → verify: `uv run pytest tests/test_generate_docx.py -v` fails on the new test; paste the failure here.
  Result 2026-12-29, before the change: `test_exercise_table_borders_and_widths` → `AssertionError: 0 != 1` (no `tblBorders`); 1 failed, 10 passed. After: 11 passed; ruff, pyright, pyrefly clean.
- [x] Add a helper in `scripts/generate_docx.py` that sets borders, total width, layout, indent, grid and cell widths, and call it for every table of `_ex` folders after the merge. It must also override the relative widths pandoc sets on long tables. Keep the `tblPr` children in the order Word requires (`tblStyle`, `tblW`, `jc`, `tblInd`, `tblBorders`, `tblLayout`, `tblLook`) and replace existing elements, not duplicate them.
  → verify: `uv run pytest tests/test_generate_docx.py -v` passes.
- [x] Append to `kamma/tech.md` → Clean markup conventions one line: exercise table widths and borders are set in `post_process_docx`. Read the file again just before editing.
  → verify: `git diff kamma/tech.md` shows only the added line beyond what was there before.
- [x] Phase check: the validation commands in `AGENTS.md` → Pre-Completion Validation on both Python files.
  → verify: all clean, or a failure recorded as pre-existing.

## Phase 2 — Check the real files — *Fast*

- [x] Build both exercise files: `uv run python scripts/generate_docx.py --folder bpc_ex`, then the same with `ipc_ex` (run `scripts/generate_mkdocs_yaml.py` first if `mkdocs.yaml` is stale).
  → verify: a read-only script over both files reports no table without six borders or with a total other than 9228; table count and cell text equal a build made before the change.
  Result: bpc_ex 487 tables, ipc_ex 342, none off; cell text and paragraphs identical.
- [x] Parity: look at one exercise page on the website and in the PDF; no change is planned there. Report if their tables lack borders or are narrow.
  → verify: one line per format recorded here.
  Web (from `identity/extra.css`): tables full width, horizontal lines only, by design. Not changed.
  PDF (same stylesheet): horizontal lines only, by design. Not changed. Read from the styles, pages not rendered.
- [x] Owner check: upload `docx_exports/ipc_ex.docx` to Google Docs and open it in Word.
  → verify: owner confirms borders and widths.
  2026-12-29: agent uploaded `ipc_ex.docx` to the owner's Google Drive and opened it in Google Docs: borders and widths show on the Class 16 tables; long Pāḷi words wrap in the first column (`sabrahmacārīsu`). Owner, 2026-12-29, after the Google Docs copy without the page footer: "Ok looks good. Pls continue". Microsoft Word not checked.
- [x] Tell the owner about the sibling `generate_docx.py` in study-tools and suggest the matching change. Draft the commit message: `fix(docx): full borders and width for exercise tables (ref #14)`. Comment on the issue only with the owner's yes; keep it open until the release is out.
  → verify: owner has the message and the suggestion.

## Phase 3 — Licence only once (R3) — *Fast*

- [x] Remove the Word page footer (`scripts/generate_docx.py`) and the licence text from the PDF page footer (`identity/extra.css`, keep the page number); add a test that the licence is only in the opening text.
  → verify: `uv run pytest tests/test_generate_docx.py tests/test_generate_pdfs.py -v`; a built exercise PDF has the licence sentence once and no author footer.
  Result 2026-12-29: 27 tests passed; `ipc_ex.pdf` (205 pages) has the sentence once, no `©` on any page, page numbers kept. Other PDFs and Word files not rebuilt.

## Phase 4 — Licence in the About page (R4) — *Fast*

- [x] No opening notice in `bpc`/`ipc` Word and PDF (names only); no website footer licence; update README and tests.
  → verify: affected tests pass; built books and one website page have the licence once / only on About.
  Result 2026-12-29: 32 tests passed; `bpc`/`ipc` PDF and Word once each; built website: only `about/`.

## Phase 5 — Website footer link (R5) — *Fast*

- [x] `identity/partials/copyright.html` with the license link only; drop the ineffective `hide.generator` feature; add a test.
  → verify: affected test passes; a built page deep in the site shows the link, it reaches the About page, no tool credit.
  Result 2026-12-29: 3 tests passed; on a temp build the link on `bpc_ex/10_class/` opened `/about/#license`; no page credits the tool.

## Leftovers

- study-tools sibling script: saved in `20261229_docx_exercise_tables_leftovers`.
- Issue #14 comment and close: saved there.
- Microsoft Word and A4 printing not checked: saved there.
- `vocab.docx`, `abbreviations.docx` not built: dropped, they only lose the page footer, covered by the same code.
- R5 had no independent review: dropped, one template file and its style, checked in a test build.
- Full test suite not run: dropped, owner's rule.
- `TBL_PR_ORDER` lists more tags than occur: dropped, harmless.
- R3 reverses part of commit 2725ab3f: done, owner told.
- Review finding 1 (books said the licence twice): done in R4.
- CodeRabbit 2026-12-29: scripts no findings; the identity question was answered (the cover keeps the licence); tests folder not sent.
