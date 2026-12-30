# Plan: build leftovers

**GitHub issue:** ref #14 (task 1.3 only)

Read `spec.md` first; the item numbers below are from there.

## Architecture Decisions

- **Link targets:** `file_anchor_id` and `resolve_md_links` move from `scripts/generate_pdfs.py` to a new `tools/md_links.py`, together with `SITE_URL` and `DOCS_ROOT`, and both generators import them. Copying them would let the two formats differ again; importing one generator from the other would load WeasyPrint for Word files.
- **Test step in two workflows:** the list is repeated in `release_class.yaml`. A shared list file is not worth it for one step.
- **Each bug starts with a failing test.** Paste its failure line under the task before fixing.

## Model Strategy

| Phase | Tier | Suggested model | Reason |
| --- | --- | --- | --- |
| 1. Word output | Fast | Sonnet | the fixes are specified; the width follows from a measurement |
| 2. Scripts and hooks | Fast | Sonnet | four small fixes |
| 3. Tests and release | Fast | Sonnet | clear faults in named tests |
| 4. Documentation and review | Pro | Opus | judges the built files and the whole change |

## Phase 1 — Word output — *Fast*

- [x] 1.1 Separator rows (item 1). Add to `tests/test_generate_docx.py` a test that `escape_part_hyphens` leaves `| :--- | ---: |`, `|:---|:---:|` and `| :-- | --: |` unchanged; see it fail; then set `HYPHEN_RUN_RE = re.compile(r"(?<=[^\s|:-])-{2,}|-{2,}(?=[^\s|:-])")` with a comment that says why `:` is there.
  → verify: the new test fails before and passes after; the combined Markdown of all six folders has the same hash before and after.
  Evidence: new test `test_escape_part_hyphens_leaves_aligned_separator_rows` failed first with `AssertionError: '| :\\-\\-\\- | \\-\\-\\-: |...' != '| :--- | ---: |...'`; after the fix `tests/test_generate_docx.py` 14 passed. Combined Markdown of the six folders: all six SHA-256 hashes the same before and after.
- [x] 1.2 Links (item 2). Write a failing test: two files `class_1/1_review.md` and `class_2/1_review.md`, a link from class 2 to its own review must point to the class 2 target, and a link to a page outside the document must go to the published site. Then move the two helpers to `tools/md_links.py` and use them in `aggregate_markdown`; replace the old `test_fix_internal_links` with tests of the new behaviour.
  → verify: `uv run pytest tests/test_generate_docx.py tests/test_generate_pdfs.py -v` passes; in a built `bpc.docx` no bookmark name occurs twice and every internal link has a bookmark (read `word/document.xml`); three links opened by hand go to the right class.
  Evidence: before the fix both new tests failed (`'[]{#class_1_1_review_md}' not found`, `'[key](https://.../bpc_key/2_class/#x)' not found`); after: 32 passed in the two files. All six Word files rebuilt: no bookmark name twice, no internal link without a bookmark (bpc 403 bookmarks / 193 links, ipc 527 / 248). Control: `bpc.docx` built from the old Markdown gives 5 names used twice or more and 11 dangling links, so the check can fail. The 14 links to the published site each have a source page in `docs/`. Not opened by hand: three "Review" links (classes 3, 8, 14) were followed in `word/document.xml` and each lands in its own class.
- [x] 1.3 Column widths (item 3, ref #14). With a script in `temp/`, measure every first-column word of the 4- and 5-column tables in `docs/bpc_ex/` and `docs/ipc_ex/` in the font of the Word file, less the cell margins. Write here how many words break at 1909 and at some wider values. Choose the width after which more space helps few words, take the difference from index 3, and update the widths and their test.
  → verify: both rows still add up to 9228; the count of breaking words before and after is written here; `sabrahmacārīsu` no longer breaks.
  Evidence: measured with Aptos 12 pt, the theme font of the built Word file (Microsoft's Aptos download, version 2.01, kept in `temp/bl/aptos_dl/`), column width less 216 twips of cell margins; script `temp/bl/measure.py`, full output `temp/bl/measure.txt`. 8192 first-column words. Aptos has no ṅ ṭ ḍ ṇ ḷ ṃ ṁ: those were measured as the base letter, and Word draws them in a substitute font. Word itself was not run. The test failed first (`[1909, ...] != [2600, ...]`).

  | first column (twips) | 1909 | 2000 | 2100 | 2200 | 2300 | 2400 | 2500 | 2600 | 2700 | 2800 | 2900 | 3000 | 3200 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | breaking words, Aptos | 341 | 263 | 193 | 137 | 103 | 69 | 50 | 34 | 26 | 19 | 17 | 13 | 5 |
  | breaking words, Arial | 379 | 282 | 208 | 153 | 105 | 77 | 53 | 41 | 26 | 23 | 18 | 16 | 7 |

  Chosen: 2600. Up to 2600 each further 100 twips helps 16 or more words, after it 8 or fewer. Rows: `(2600, 917, 1303, 3225, 1183)` and `(2600, 917, 1303, 4408)`, both 9228. Breaking words 341 before, 34 after. No English word breaks at the new width. `sabrahmacārīsu` needs about 1909 and fits. `brahmacariyapariyosānaṃ` needs 2999 and STILL BREAKS; 3000 would hold it and leave 2825 for English. Arial is a stand-in for an editor without Aptos.
- [x] 1.4 Phase check.
  → verify: `uv run pytest tests/test_generate_docx.py tests/test_generate_pdfs.py -v` passes; the validation steps of `AGENTS.md` pass on every changed Python file; `bpc_ex.docx` and `ipc_ex.docx` are built and their paths given to the owner for a look at the tables.
  Evidence: `test_generate_docx.py`, `test_generate_pdfs.py` (and `test_dedup.py`) 38 passed; ruff, format, pyright, pyrefly clean on `generate_docx.py`, `generate_pdfs.py`, `tools/md_links.py`, `test_generate_docx.py`. Built: `docx_exports/bpc_ex.docx`, `docx_exports/ipc_ex.docx`; the owner's look is still to come.

## Phase 2 — Scripts and hooks — *Fast*

- [x] 2.1 Feedback link (item 4). Failing test for four paths: `bpc_ex/1_class.md` → BPC, `ipc/class_16/index.md` → IPC, `index.md` and an Anki page → no `entry.957833742` in the link. Then fix `tools/nav_hook.py`.
  → verify: the new test passes; the link of a page without a course value opens the form in the browser.
  Evidence: new `tests/test_nav_hook.py` failed first with `'entry.957833742' unexpectedly found in {... ['Intermediate Pāḷi Course (IPC)'], 'entry.390426412': ['index']} : index.md`; after the fix 2 passed, and the built site shows the course only on `bpc*` and `ipc*` pages. Not opened in a browser: an HTTP request of the form with only the page value returned 200 with the form (not submitted). "Which Course?" is a required field there, so the reader picks it by hand.
- [x] 2.2 Ignore list (item 6). Failing test in a new `tests/test_verify_sources.py`: a phrase under `global` is not reported, for the dict, list and `.docx`-key shapes. Then use the lower-case key everywhere in `scripts/verify_sources.py`.
  → verify: the new test passes; run `verify_sources.py` before and after on one course file: only phrases from the `global` list have disappeared.
  Evidence: new `tests/test_verify_sources.py` failed first for the dict shape (`['translation assignment', 'another missing phrase'] != ['another missing phrase']`); list and `.docx`-key shapes already worked, because both sides read `Global`. After the fix all three pass. `verify_sources` on six course files (keystrokes stubbed, copy of the ignore list, DOCX check only): the reported phrases are the same before and after, because none of the six `global` phrases is among the missing ones. `tests/ignored_sources.json` unchanged.
- [x] 2.3 Remove the second `verify_numbering.py` block in `scripts/generate_pdfs.py` (item 5), and add the pyrefly comment in `scripts/convert_br_markup.py` (item 7).
  → verify: `rg -c verify_numbering scripts/generate_pdfs.py` prints 1; pyrefly gives no warning for `convert_br_markup.py`.
  Evidence: `rg -c verify_numbering scripts/generate_pdfs.py` prints 1; pyrefly on `convert_br_markup.py`: 1 diagnostic before, 0 after.
- [x] 2.4 Phase check.
  → verify: the test files of this phase and `tests/test_convert_br_markup.py` pass; the validation steps pass on every changed Python file; `uv run mkdocs build --strict` passes.
  Evidence: the phase's test files, `test_convert_br_markup.py` and the generator tests, 56 passed; five checks clean on the changed files; `mkdocs build --strict` exit 0 (built into `temp/bl/site`).

## Phase 3 — Tests and release — *Fast*

- [x] 3.1 Fresh clone and temporary files (items 8, 9). In both generator test files, build the `mkdocs.yaml` they need in a temporary folder, and write all output there.
  → verify: in a fresh clone without `mkdocs.yaml` both files pass; an existing `test_output.docx` and `pdf_exports/bpc_debug.html` have the same hash after the run.
  Evidence: fresh clone of HEAD: 4 failed, 26 passed (the four named tests). With the changes: 32 passed, no `mkdocs.yaml` in the clone, `test_output.docx` and `pdf_exports/bpc_debug.html` keep their hashes, no file added or removed. The temporary project folder is one shared helper, `tests/workspace.py` (not named in the plan). `test_main_with_data` was also covered: it ran the real `verify_docx_content.py` and overwrote `docx_exports/vocab.docx` and `abbreviations.docx`; both were regenerated.
- [x] 3.2 Weak tests (item 10). Make `test_generate_pdf_from_html` write a real small PDF; make `test_main_single_folder` compare exact output names; make the footnote tests compare the number of references and definitions with the source.
  → verify: break each behaviour once on purpose (no PDF written, a second folder built, one footnote dropped); the matching test fails each time. Undo the breaks; all pass.
  Evidence: on purpose broken, then restored (hashes of both scripts match): `generate_pdf` returns early -> `AssertionError: False is not true : no PDF was written`; `main` builds `bpc*` -> `['pdf_exports/bpc.pdf', 'pdf_exports/bpc_ex.pdf', 'pdf_exports/bpc_key.pdf'] != ['pdf_exports/bpc.pdf']`; the last footnote's reference and definition dropped -> `a reference was lost or added`, 7 failed. All pass after the restore.
- [x] 3.3 Add the "Run tests" step of `deploy_site.yaml` to `release_class.yaml` after "Install dependencies" (item 11), and add `tests/test_verify_sources.py` and the feedback link test to both lists. Update `README.md` → Automated Deployment & Generation.
  → verify: both workflows have the same list; the step's command passes in a fresh clone.
  Evidence: the parsed `run` of both workflows is identical, 21 test files; in a fresh clone without `mkdocs.yaml` that command gives 350 passed. No GitHub Actions run.
- [x] 3.4 Phase check.
  → verify: all test files changed in this thread pass in one command, by name.
  Evidence: the five test files changed or added, in one command: 43 passed. Smoke pass (the workflow list, both generator files and `test_dedup.py`): 388 passed. `pre-commit run --files` on the changed files: ruff, format, pyright, pyrefly passed and rewrote nothing.

## Phase 4 — Documentation and review — *Pro*

- [x] 4.1 Correct the dark-mode images line in `kamma/tech.md` (item 12), and describe `tools/md_links.py` where that file describes the generators.
  → verify: the line names the same two exceptions as the rule in `identity/extra.css`.
  Evidence: done 2026-12-30: the line names `pacman` and `sandhi-`, the same two as the rule in `identity/extra.css`; `tools/md_links.py` described under the Word tables line.
- [x] 4.2 Tell the owner which changes also fit study-tools (`generate_docx.py`, `generate_pdfs.py`, release workflow).
  → verify: the list is under Leftovers.
  Evidence: done 2026-12-30: see Leftovers, study-tools.
- [x] 4.3 Final check of the whole change against `spec.md`.
  → verify: each of the items 1-12 is ticked with its evidence; `git status --short` shows no file in `docs/` changed by this thread.
  Evidence: done 2026-12-30: `review.md`. Items 1-13 covered; no file in `docs/` changed.

## Leftovers

Saved in thread `20261230_build_leftovers_leftovers`:
- Owner's look at the new column widths, with the choice between 2600 and 3000 twips (`brahmacariyapariyosānaṃ` needs 2999 and still breaks). Not checked in Microsoft Word.
- First release run with the new test step, after the push. A push with only `tools/` changes has also not happened yet.
- `scripts/generate_pdfs.py` → `fix_internal_links` has no caller (it had none before this thread).
- `kamma/audit/decisions.md`, row of 2026-12-28 on the hyphen notation, names `kamma/drafts/sandhi-comp-parts-marking.md`, now in `kamma/archive/drafts/`.
- `--refresh-vocab` was tried only with a stub.
- study-tools: its Word and PDF builds still make link targets from the file name only, and its document workflow has no test step. It already has the separator-row fix.

Done:
- Item 13, checked 2026-12-30 after the push of `29f430d0`: both workflows green, `release-20261230-091635` is on that commit, all six published PDFs list Inter in `pdffonts`.

Dropped:
- Aptos, the font of the Word file, has no ṅ ṭ ḍ ṇ ḷ ṃ ṁ, so Word uses a substitute font for them: a fact, no fault reported.
- Feedback form: "Which Course?" is required, so a reader from the home, About or Anki pages chooses it: wanted, better than a wrong course.
- `temp/` is 3.0 GB: belongs to thread `20261207_npc3_transcription`.
