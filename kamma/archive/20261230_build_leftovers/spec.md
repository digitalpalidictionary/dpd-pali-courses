# Spec: build leftovers

**GitHub issue:** ref #14 (only the column widths of the Word exercise tables; the issue stays open unless the owner says otherwise)

## Overview

Small known faults in the build scripts, hooks, tests and one workflow, collected from three drafts, now in `kamma/archive/drafts/`: `docx-separator-rows.md`, `docx-long-word-wrap.md`, `project-audit-leftovers.md`. The items do not depend on each other, except that the release workflow is changed after the tests. No file in `docs/` changes.

## Request lines

- R1: "need to organize drafts in one thread - or few -"
- R2: "kamma/drafts/anki-moves.md - is just notes for next anki update - out of scope now"
- R3: "kamma/drafts/npc3-deepseek-vs-sonnet.md - there just as a refference, almost ready to remove, so out of scope"
- R4: "you do for the first one and keep the second in draft for now - clean all in draft once you done with planning" (the first one = this thread; the second = `kamma/drafts/pali-canon-search-tool.md`)
- R5: "yes it may" (the agent's question: may the first column of the Word exercise tables become wider, with the space taken from "English"?)

## What it should do

Current state read in the source on 2026-12-30.

### Word output (`scripts/generate_docx.py`)

1. **Separator rows.** `HYPHEN_RUN_RE` also matches `| :--- |` and escapes it, so pandoc sees no table and the table is lost. No page in `docs/` had such a row on 2026-12-29; study-tools already has the fix. Wanted: rows with colons stay as they are.
2. **Links to the wrong class.** `fix_internal_links` and `aggregate_markdown` build link targets from the file name only, so files with the same name in different classes share one target (15 × `_index_md`, 13 × `_1_review_md` in `bpc.docx` of 2026-11-26). Wanted: the same behaviour as the PDF build (`file_anchor_id`, `resolve_md_links` in `scripts/generate_pdfs.py`): one target per file, found by full path; a link to a page outside the document goes to the published site.
3. **Long words.** In `EXERCISE_COLUMN_WIDTHS` the first column is 1909 twips (4 and 5 columns). `sabrahmacārīsu` and `brahmacariyapariyosānaṃ` break in the middle. Wanted: a wider first column, the space taken from "English" (index 3), total still 9228. The new width comes from a measurement of all first-column words.

### Scripts and hooks

4. **`tools/nav_hook.py`:** every page without `bpc` in its path is reported as "Intermediate Pāḷi Course (IPC)", also home, About and Anki pages. Wanted: BPC for `bpc*` folders, IPC for `ipc*` folders, no course value for other pages.
5. **`scripts/generate_pdfs.py`, `main`:** the block that runs `verify_numbering.py` is there twice. Wanted: once.
6. **`scripts/verify_sources.py`:** `load_ignored` stores the JSON key as `global`, but `verify_source` reads `Global`, so the entries under `global` in `tests/ignored_sources.json` have no effect. Wanted: they have effect, for all three input shapes of `load_ignored`.
7. **`scripts/convert_br_markup.py`:** pyrefly warns about `markdown.extensions.toc`. Wanted: no warning, with the `# pyrefly: ignore [untyped-import]` form already used in other scripts.

### Tests and release

8. **Fresh clone.** `test_get_markdown_files` (in `tests/test_generate_docx.py` and `tests/test_generate_pdfs.py`), `test_main_html_only` and `test_main_single_folder` fail until `scripts/generate_mkdocs_yaml.py` has run, because `mkdocs.yaml` is generated and ignored by git. Wanted: they pass without that step.
9. **Tests that delete files.** `test_generate_docx` deletes an existing `test_output.docx`; `test_main_html_only` replaces and deletes `pdf_exports/bpc_debug.html`. Wanted: a temporary folder.
10. **Weak tests.** `test_generate_pdf_from_html` calls its own mock; `test_main_single_folder` looks for `bpc`, which `bpc_ex` and `bpc_key` also match; `tests/test_renumber_footnotes.py` compares references with definitions but not their number with the source. Wanted: each fails when the behaviour it names is broken.
11. **Release without tests.** Only `deploy_site.yaml` has the "Run tests" step. Wanted: the same step in `release_class.yaml` after "Install dependencies".

### Documentation and check after a push

12. **`kamma/tech.md`, dark-mode images line:** says "except pacman/arrow"; `identity/extra.css` excludes `pacman` and `sandhi-`.
13. **After a push:** checked and closed on 2026-12-30; result in `plan.md` → Leftovers.

## Assumptions & uncertainties

- Item 3: how many words break is not counted, and Microsoft Word was not checked. The longest compounds may not fit in any sensible width.
- Item 4: assumed that the Google form accepts a link without the course value; not tried.
- Item 6: the entries start to work, so `verify_sources.py` may report fewer missing phrases. Only the listed phrases may disappear.
- Item 11: the list of test files is then in two workflows. Accepted, no shared file is made for it.

## Constraints

- No change in `docs/`. Never run the full test suite; name the test files.
- Every changed Python file passes the five steps in `AGENTS.md` → Pre-Completion Validation.
- `generate_docx.py`, `generate_pdfs.py` and `release_class.yaml` have counterparts in `../sasanarakkha/study-tools`. Tell the owner which changes fit there; do not edit that repo.
- Commit and push only when the owner asks. A push to `main` publishes.

## How we'll know it's done

- Each fault in items 1-6 has a test that failed before the fix and passes after it.
- In a fresh clone without `mkdocs.yaml`, both generator test files pass and leave no files behind.
- In a newly built `bpc.docx`, no link target is used twice and every internal link has a target.
- The owner has looked at one exercise table with the new widths.

## What's not included

- `kamma/drafts/pali-canon-search-tool.md` (stays a draft), `remove-hash-part-support.md` (waits for study-tools), `anki-moves.md`, `npc3-deepseek-vs-sonnet.md`.
- Any change in study-tools.
