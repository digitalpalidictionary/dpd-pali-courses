# Draft: project audit and fix plan (organization and maintenance)

- **Origin:** owner request, 2026-12-25: audit how the project is organized and maintained, suggest improvements, and save them with a detailed plan.
- **Status:** draft. Nothing is implemented. No script, workflow, `docs/` file or setting has been changed.
- **Scope:** scripts, workflows, tests, git rules and process documents. The Pāḷi content was not audited.
- **Confidence:** 8/10. What is missing is listed under "Not checked".

## Summary

The project is in good shape: a fresh clone installs and builds, pre-processing changes nothing on the current `main`, and `verify_key.py` passes. The main weakness is that most checks run only when somebody remembers them, and a push to `main` publishes without any check.

| # | Problem | Phase | Size |
| --- | --- | --- | --- |
| 1 | A build script can delete course text | 1 | small |
| 2 | Tests are not in git and are out of date | 3 | medium |
| 3 | Nothing is checked before publishing | 1 | small |
| 4 | Previewing the website writes to the DPD database | 1 | small |
| 5 | An older build can replace a newer one | 2 | small |
| 6 | Some changes do not trigger publishing | 2 | small |
| 7 | Workflows replace `tools/printer.py` with a copy from another repo | 2 | small |
| 8 | Important files exist only on one Mac | 3 | small |
| 9 | PDFs are not built with the intended font | 4 | medium |
| 10 | Old documents look official | 5 | medium |
| 11 | Some paths work only on one computer | 5 | small |
| 12 | Small cleanup | 5 | small |

## Changes from the audit given in chat

Reading more of the code changed five points. This file is the correct version.

- **1:** the script can simply be removed from the build, because `generate_indexes.py` already rewrites every index page.
- **6:** the release trigger should list only files that change the PDF or DOCX output, not all of `scripts/`.
- **8:** Time Machine is set up on this Mac, so this is less urgent. The backup disk could not be mounted during the check, so the date of the last backup is not known.
- **9:** the published PDFs are affected too. Their text copies correctly, but they use a fallback font instead of Inter.
- **11:** relative links are enough. study-tools already links to this repo that way.

## Decisions for the owner

| # | Question | Recommendation |
| --- | --- | --- |
| D1 | Should the site build fail when pre-processing would change a file in `docs/`? A quick edit on the GitHub website would then be blocked until pre-processing is run and committed. | Yes. Without it, the published text can differ from the source. |
| D2 | How should the vocab refresh be started? | A `--refresh-vocab` option on both build commands. |
| D3 | The repo is public. Track the `.md` files of `kamma/archive/`? 19 archive files contain `/Users/deva` paths. A simple scan found no keys or passwords. | Yes, `.md` files only. If you want them private, keep them ignored and rely on Time Machine. |
| D4 | Use Inter in the PDFs? The look and page breaks of every published PDF will change. | Yes, after you compare one PDF of each kind. |
| D5 | Move the old documents and `conductor/` to `kamma/archive/`? | Yes, after their still-true facts are moved to `kamma/tech.md`. |

## Phase 1: protect the content

### 1. A build script can delete course text

**Evidence.** `scripts/clean_dead_links.py` removes the whole line of any `- ` list item with a broken `.md` link, and prints only a file count. Both pre-processing scripts run it, locally and in the workflows. Test in a scratch clone: a list line with a broken link was deleted and the script exited 0. This breaks the data preservation rule in `AGENTS.md`.

**Options**
- A (recommended): remove it from both pre-processing scripts and delete it. Its purpose, old lines in index pages, is already covered because `generate_indexes.py` rewrites every index page. Other broken links are caught by the strict build in 3.
- B: keep the script, but make it report and exit 1 without writing.

**Steps (A)**
1. Remove the `clean_dead_links.py` line from `scripts/web_preprocessing.sh` and `scripts/pdf_preprocessing.sh`.
2. Delete `scripts/clean_dead_links.py`.
3. Remove it from `README.md` and from the sibling list in `AGENTS.md` ("Sibling scripts in study-tools").
4. Tell the owner: study-tools has its own `clean_dead_links.py` with the same purpose. Do not edit it without approval.

**Check.** In a scratch clone, add a broken link to a lesson page and run pre-processing: the line must still be there, and `uv run mkdocs build --strict` must fail.

### 3. Nothing is checked before publishing

**Evidence.** `deploy_site.yaml` and `release_class.yaml` run no verifier, lint or test. `verify_key.py` is mandatory in `AGENTS.md`, but only by memory. The checks below pass on the current `main`, and the strict build and the "changed nothing" check both failed as they should on a broken link in a scratch clone.

**Steps**
1. In `deploy_site.yaml`, replace the pre-processing and build steps with:

   ```yaml
         - name: Check answer keys
           run: uv run python kamma/edits/scripts/verify_key.py

         - name: Run pre-processing
           run: bash scripts/web_preprocessing.sh

         - name: Check that pre-processing changed nothing
           run: git diff --exit-code -- docs

         - name: Build site
           run: uv run mkdocs build --strict
   ```

2. Make the same change to the matching steps in `release_class.yaml`.
3. Add a local hook to `.pre-commit-config.yaml`, so a key error is found before the commit:

   ```yaml
         - id: verify-key
           name: verify answer keys
           entry: uv run python kamma/edits/scripts/verify_key.py
           language: system
           files: ^docs/(bpc|ipc)_(key|ex)/
           pass_filenames: false
   ```

4. Add one sentence to `AGENTS.md` → Key Verification: the hook and the workflows run it too.

**Check.** Break a tag in a key file in a scratch clone: the hook must stop the commit. After the first push, confirm that both workflows are green.

**Risk.** When a check fails, the old site stays online and nothing new is published until it is fixed.

### 4. Previewing the website writes to the DPD database

**Evidence.** `scripts/cl/pali-build-website` and `pali-build-pdf-doc` always call `scripts/regenerate_pages.sh`. That runs `class_relation.py` in dpd-db, which changes `sbs_class` and commits. Both build commands also lack `set -e`, so they continue after a failed step.

**Steps**
1. In both build commands, add `set -e` and run `regenerate_pages.sh` only when the first argument is `--refresh-vocab`.
2. In `regenerate_pages.sh`, replace the fixed path with `${DPD_DIR:-../dpd-db}`, resolved from the project root.
3. State in the script header and in `README.md` that the refresh writes `sbs_class` in dpd-db.
4. Add `regenerate_pages.sh` to the script list in `README.md`.

**Check.** Run `pali-build-website` without the option: the modification time of `dpd.db` and the files in `docs/generated/` must not change.

**Risk.** Vocab pages are no longer refreshed by accident, so the refresh must become a deliberate step before a vocab release.

## Phase 2: make publishing reliable

### 5. An older build can replace a newer one

**Evidence.** On 2026-12-15 the run for `b8dea9e2` ("homework") finished after the run for the newer `9b3128b9` ("typo"). Its release was published last, so it became "latest", and its tag points to the newer commit. `docs/downloads.md` links to `releases/latest`, so students got the older files until 2026-12-20.

**Steps**
1. Add to `deploy_site.yaml` (and to `release_class.yaml` with `group: release-documents`):

   ```yaml
   concurrency:
     group: deploy-site
     cancel-in-progress: false
   ```

   Runs then wait for each other, and GitHub keeps only the newest waiting run.
2. In the release step, add `target_commitish: ${{ github.sha }}`, so the tag always names the commit that was built.

**Check.** After two pushes close together, the latest release tag must point to the last commit.

### 6. Some changes do not trigger publishing

**Evidence.** `deploy_site.yaml` does not list `tools/`, where the page hooks are. `release_class.yaml` lists only `docs/`. The table alignment change `a0a4fed8` (2026-12-22) reached the PDFs only with the next `docs/` push on 2026-12-24.

**Steps**
1. `deploy_site.yaml`: add `tools/**`, `pyproject.toml`, `uv.lock` and `.python-version`.
2. `release_class.yaml`: add `identity/**`, `tools/**`, `scripts/generate_pdfs.py`, `scripts/generate_docx.py`, `scripts/pdf_preprocessing.sh`, `uv.lock` and the workflow file itself.
3. Correct `README.md` → Automated Deployment & Generation, which says every push to `main` updates everything.

**Check.** The next commit that touches only `tools/` must start both workflows.

### 7. Workflows replace `tools/printer.py`

**Evidence.** Both workflows delete the tracked file and download a copy from the `main` branch of `sasanarakkha/dpd-db-sbs`. The two files differ. The file was a link from April to May 2026, so the step is probably left over from then. A bad commit in the other repo could break publishing here.

**Steps**
1. Delete the "Fetch printer.py from dpd-db" step in both workflows.
2. Tell the owner: the study-tools workflows have the same step.

**Check.** Pre-processing and the site build already pass in a fresh clone with the tracked file. Also run `generate_pdfs.py` and `generate_docx.py` in a fresh clone before pushing.

## Phase 3: save what exists only locally

### 2. Tests are not in git and are out of date

**Evidence.** `tests/` is in `.gitignore`. Four test files were run: 105 tests passed, 6 failed.

| Failing tests | Cause | Fix |
| --- | --- | --- |
| 4 tests with `bpc_hi`, in `test_generate_pdfs.py` and `test_generate_docx.py` | the folder choice was removed on 2026-11-26 | use an allowed folder and make it missing in the test, or remove the test if that behaviour is gone |
| `test_empty_aggregation` | expects text without the license notice | update the expected text |
| `test_pdf_copy_paste_pali_diacritics` | the Inter font files are missing | fixed by 9 |

**Steps**
1. Fix the tests in the table.
2. Move files that test nothing current to the local `archive/tests/`. Do not delete them without approval:
   - no tests inside: `debug_footnotes.py`, `debug_order.py`, `debug_pdf.py`, `debug_pdf_v2.py`, `test_regex.py`, `test_table_fixer_fragments.py`
   - they import `clean_docs`, which is only in the local archive: `test_class_9_fragment.py`, `test_list_converter.py`, `test_clean_docs.py`
   - it tests a one-time script in `kamma/audit/scratch/`: `test_sbs_preexisting.py`
   - not used by any script or test: `test_5_class.md`, `test_key_ex.md`
3. Keep `ignored_sources.json` (used by `verify_sources.py`) and `fixtures/`.
4. Run the remaining files one by one, each by name. Never run bare `pytest`: it has used up the memory before.
5. Remove `tests/` from `.gitignore`. Correct the notes in `kamma/tech.md` that call the tests local.
6. Add a workflow step that runs named test files, starting with `tests/test_verify_key.py` and `tests/test_clean_markup.py`. The database tests build their own temporary data, so they should also work there. Confirm this in a fresh clone first.

**Check.** The same named files pass in a fresh clone.

### 8. Important files exist only on one Mac

**Evidence.** Git ignores most of `kamma/archive/` (specs, plans and reviews of finished threads), `kamma/edits/history/`, the SBS backups and the `edit-all` skill. Six files in `kamma/archive/` are tracked anyway.

**Steps (after D3)**
1. In `.gitignore`, replace `archive/` with:

   ```
   /archive/
   kamma/archive/**
   !kamma/archive/**/
   !kamma/archive/**/*.md
   ```

2. Replace `.claude/` with `.claude/*` and `!.claude/skills/`, and remove the line `skills`. `settings.local.json` stays ignored.
3. Run `git add -n kamma/archive .claude` and read the list before adding anything.
4. Leave the SBS backups, `history/` and audit scratch files local. Connect the backup disk and confirm that Time Machine has a recent backup.
5. Update the note about ignored folders in `kamma/lessons.md`.

**Check.** `git status --ignored` shows no `.md` file from `kamma/archive/`.

## Phase 4: the PDF font

### 9. PDFs are not built with the intended font

**Evidence.** `identity/dpd-pdf-fonts.css` loads four static Inter files from `website_example/identity_dpd/fonts/`. That folder is ignored by git and does not exist here, so the font is never loaded.
- Published PDFs use DejaVu. Text copies correctly.
- PDFs built on this Mac use Verdana and Arial. In the local `bpc.pdf`, "Pāḷi" usually copies as "Pālḷi".

**Steps (after D4)**
1. Put `Inter-Regular.ttf`, `Inter-Bold.ttf`, `Inter-Italic.ttf` and `Inter-BoldItalic.ttf` in `identity/fonts/`, with the font's license file. Use the static files from the official Inter release. Another way, not tested, is to make them with `fonttools varLib.instancer` from the variable fonts in `../dpd-db/identity/fonts/`. Do not use the variable fonts directly: the CSS comment says they break Pāḷi letters.
2. Change the four paths in `dpd-pdf-fonts.css` to `fonts/…`.
3. Make `generate_pdfs.py` stop with a clear message when a font file is missing.
4. Correct the font paths in `kamma/tech.md`.
5. Check that the font files do not make the website bigger without need.

**Check.** `test_pdf_copy_paste_pali_diacritics` passes, and `pdffonts` lists Inter in a PDF built here and in one built by the workflow. The owner compares one lesson, exercise and key PDF with the published ones.

**Until then.** Share only the PDFs from GitHub Releases.

## Phase 5: clean up

### 10. Old documents look official

**Evidence.** `website_analisis.md` (68 KB) calls itself "authoritative" but does not mention `markup_hook.py`. `pdf_docx_generation.md` (34 KB) does not mention `clean_markup.py` or the license notice. `conductor/` was replaced by `kamma/`. Apart from themselves, only `pyproject.toml` mentions any of them.

**Steps (after D5)**
1. Compare each file with the code. List the facts that are true and not yet in `kamma/tech.md`, and show the list to the owner.
2. Add the approved facts to `kamma/tech.md`.
3. After step 1 of item 8, move the files with `git mv` to `kamma/archive/old-docs/`.
4. Remove `conductor` from the pytest settings in `pyproject.toml`.

### 11. Some paths work only on one computer

**Steps**
1. Replace the two absolute links `scripts/grammar_check.py` and `scripts/rewrite_english.py` with relative ones (`../../sasanarakkha/study-tools/scripts/…`). State in `README.md` that they need study-tools beside this repo.
2. Build the default database path from the repo location (`../dpd-db/dpd.db`) in `check_frequencies.py`, `update_dpd_lists.py`, `dpd_lookup.py`, `sbs_sync.py`, `verify_roots.py` and `verify_key.py`.
3. Make `verify_key.py` read `$DPD_DB` like the other scripts. Today it does not.

**Check.** The scripts in `kamma/edits/scripts/` are also used from study-tools through a link. Run `dpd_lookup.py` from both repos.

### 12. Small cleanup

- **`update_css.py`:** it copies files onto themselves. Remove it from `web_preprocessing.sh`, `README.md` and `scripts/`.
- **`tools/footnote_hook.py`:** fix one lint error and one type error.
- **Formatting:** 9 files in `scripts/` and `tools/` are not formatted. Do this in its own commit.
- **`pyproject.toml`:** add `requests`; move `pytest`, `pytest-cov` and `pyrefly` to the dev group. Then update `uv.lock` and test a fresh clone.
- **`README.md`:** the local build is explained twice. Keep one.
- **`temp/`:** 3.0 GB, of which `temp/npc3` is 2.6 GB. The npc3 thread is still open, so the owner decides what to delete. Keep `temp/sutta_link_ids/`, the cache of the link checker.

## Order and commits

Each phase can be done and pushed alone. Start with phase 1.

1. `fix(build): stop deleting lines with broken links`
2. `ci: check keys, sources and links before publishing`
3. `fix(build): make the vocab refresh optional`
4. `ci: queue runs, tag the built commit, widen triggers, use the tracked printer`
5. `test: track the tests and repair outdated ones`
6. `chore: track the kamma archive notes and the edit-all skill`
7. `fix(pdf): add the Inter font files`
8. `docs: archive old design documents`
9. `chore: relative paths, dependencies and formatting`

Rules for whoever does the work:
- Every changed Python file must pass the five steps in `AGENTS.md` → Pre-Completion Validation.
- A push to `main` publishes. Commit and push only when the owner asks.
- Leave the owner's open work alone: `kamma/audit/ipc-key-audit.md`, `kamma/drafts/npc3-deepseek-vs-sonnet.md`, `kamma/threads/` and `scripts/npc3_check.py`.

## Not checked

- The test files that were not run.
- PDF and DOCX generation in a fresh clone.
- The date of the last Time Machine backup.
- The new workflow steps on GitHub. Their commands were run only on this Mac.
