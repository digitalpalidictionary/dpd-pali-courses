# Plan: project audit fixes

Spec: `spec.md` in this folder.

## Architecture decisions

- Remove the deleting script; do not repair it. `mkdocs build --strict` already finds dead links.
- Use a plain `git diff --exit-code -- docs` as the gate, not a new checker.
- Copy the fonts from study-tools into `identity/fonts/`, as there. This adds 1.6 MB to a 68 MB site.
- Find the database from the real file location (`Path(__file__).resolve()`), so scripts linked into study-tools still work.

## Model Strategy

| Phase | Tier | Suggested model | Reason |
| --- | --- | --- | --- |
| 1. Protect the content | Fast | Sonnet | exact steps, clear checks |
| 2. Make publishing reliable | Fast | Sonnet | exact workflow edits |
| 3. Save what exists only locally | Fast | Sonnet | known test failures, exact ignore rules |
| 4. The PDF font | Fast | Sonnet | the font files are already proven |
| 5. Old documents | Pro | Opus | judges which old facts are still true |
| 6. Paths and small cleanup | Fast | Sonnet | mechanical edits |

## Notes for the executor

- Read `spec.md` first: decisions D1–D6, constraints and checked facts are there.
- Scratch clone: `git clone` this repo into the session scratchpad, then `uv sync --frozen` there. Uncommitted changes are not in a clone: copy the changed files in.
- A hook blocks bare `pytest`. Write each file name in full, e.g. `uv run pytest tests/test_verify_key.py -v`.
- Do not run `uv sync` in the main folder before task 21: it removes `pre-commit`.
- When a command in the main folder may change `docs/`, check `git status --short` before and after.

### Snippets

Task 4, `deploy_site.yaml` (same order in `release_class.yaml`, before "Run pre-processing"):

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

Task 5, `.pre-commit-config.yaml`:

```yaml
      - id: verify-key
        name: verify answer keys
        entry: uv run python kamma/edits/scripts/verify_key.py
        language: system
        files: ^docs/(bpc|ipc)_(key|ex)/
        pass_filenames: false
```

Task 8, top level of `deploy_site.yaml` (`group: release-documents` in `release_class.yaml`):

```yaml
concurrency:
  group: deploy-site
  cancel-in-progress: false
```

Task 13, light test files: `test_check_frequencies.py`, `test_check_sutta_links.py`, `test_clean_markup.py`, `test_convert_br_markup.py`, `test_decisions.py`, `test_dpd_lookup.py`, `test_fix_heading_hierarchy.py`, `test_fixing_tables.py`, `test_generate_indexes.py`, `test_generate_mkdocs_yaml.py`, `test_markup_hook.py`, `test_renumber_footnotes.py`, `test_restyle.py`, `test_rewrite_sutta_links.py`, `test_sbs_sync.py`, `test_ssg_scripts.py`, `test_update_dpd_lists.py`, `test_verify_key.py`, `test_verify_roots.py`. `test_update_css` in `test_ssg_scripts.py` fails until task 20, so do task 20 before this step is pushed.

## Phase 1 — Protect the content — *Fast*

- [x] 1. Record the bug first: in a scratch clone, add `- [gone](no_such_page.md) with real text` to `docs/bpc/class_1/index.md` and run `scripts/clean_dead_links.py`.
  → verify: the line is gone and the exit code is 0 (seen today); paste the output into `plan.md`.
  Output (2026-12-28, scratch clone): `Cleaning dead links  1 files  0.048`, `exit 0`, lines with `no_such_page` before: 1, after: 0.
- [x] 2. Run `bash scripts/web_preprocessing.sh` on `main` and keep the result as its own commit.
  → verify: a second run changes nothing; ignoring footnote numbers and spaces, the only difference is `Class 15` → `Class 15 Exercises` in `docs/bpc_ex/index.md`; `verify_key.py` exits 0.
  Done 2026-12-28 (49 files; all three checks pass). Not committed yet: commit these `docs/` files alone, when the user says so.
- [x] 3. Remove `clean_dead_links.py` from `web_preprocessing.sh`, `pdf_preprocessing.sh`, `README.md` and the sibling list in `AGENTS.md`, then delete it.
  → verify: repeat task 1 with full pre-processing: the line stays, and `uv run mkdocs build --strict` exits 1.
- [x] 4. In both workflows: run `verify_key.py`, web pre-processing, `git diff --exit-code -- docs`, then `mkdocs build --strict`.
  → verify: both files load as YAML; the four commands exit 0 in a fresh clone; a wrong footnote number makes the diff step fail.
- [x] 5. Add the `verify-key` hook to `.pre-commit-config.yaml` for `^docs/(bpc|ipc)_(key|ex)/`. In `AGENTS.md` → Key Verification, say that the hook and workflows run it, and add: run `web_preprocessing.sh` before any commit that touches `docs/`.
  → verify: in a scratch clone, a wrong tag in a key file stops the commit.
- [x] 6. `scripts/cl/pali-build-website` and `pali-build-pdf-doc`: add `set -e`; call `regenerate_pages.sh` only with `--refresh-vocab`. In `regenerate_pages.sh`: use `${DPD_DIR:-../dpd-db}` from the project root and pass `--output-dir` for this repo. State in its header and in `README.md` that it writes `sbs_class` in dpd-db and commits `docs/generated/` here.
  → verify: without the option, the time of `dpd.db`, `docs/generated/` and `git log` stay the same; with the option and `DPD_DIR` set to a stub folder, both refresh scripts are called. The real database is not used for this test.
- [x] 7. Phase check: `bash -n` on the changed shell scripts, then site, PDF and DOCX builds in a fresh clone.
  → verify: all exit 0.

## Phase 2 — Make publishing reliable — *Fast*

- [x] 8. Add `concurrency` (`deploy-site` and `release-documents`, `cancel-in-progress: false`), and `target_commitish: ${{ github.sha }}` in the release step. Delete the "Fetch printer.py" step in both files.
  → verify: both load as YAML with these values; `grep -r printer.py .github` finds nothing.
- [x] 9. Triggers. Site: add `tools/**`, `pyproject.toml`, `uv.lock`, `.python-version`. Release: add `identity/**`, `tools/**`, `scripts/generate_pdfs.py`, `scripts/generate_docx.py`, `scripts/generate_mkdocs_yaml.py`, `scripts/pdf_preprocessing.sh`, `uv.lock` and its own workflow file. Correct `README.md` → Automated Deployment & Generation.
  → verify: every listed path exists; the README text matches the triggers.
- [x] 10. Phase check: PDF and DOCX builds in a fresh clone with the tracked `tools/printer.py`.
  → verify: both exit 0.

## Phase 3 — Save what exists only locally — *Fast*

- [x] 11. Repair tests. `test_renumber_footnotes.py`: pass the `warnings` list (8 tests). `test_restyle.py`: the image rule now has `sandhi-`, not `arrow`. `test_ssg_scripts.py`: class index pages are not generated. `test_generate_docx.py` and `test_generate_pdfs.py`: replace `bpc_hi` with an allowed folder that is missing (4 tests), and expect the license notice in the empty DOCX test. Then make the test files that stay pass the commit hooks, without changing what they check: remove the unused `import pytest` in `test_fix_heading_hierarchy.py` and `test_fixing_tables.py`; format these two and `test_dedup.py`; in `test_update_dpd_lists.py`, annotate the `rows` lists with the type that `cardinal_rows` and `large_rows` expect (4 pyrefly errors).
  → verify: these files pass, except `test_update_css` (task 20) and `test_pdf_copy_paste_pali_diacritics` (task 15); `ruff check`, `ruff format --check`, pyright and pyrefly are clean on every test file that will be tracked.
  Done 2026-12-28: the 4 missing-folder tests are deleted (user: "yes"). Commit `d4a8a4a0` had removed the message they checked.
- [x] 12. Move files that test nothing current to the local `archive/tests/`: the four `debug_*.py`, `test_regex.py`, `test_table_fixer_fragments.py`, `test_remove_hrs.py`, `test_sutta_links.py` (these test only code copied into themselves), `test_class_9_fragment.py`, `test_list_converter.py`, `test_clean_docs.py`, `test_sbs_preexisting.py`, `test_5_class.md`, `test_key_ex.md`.
  → verify: all 14 files are in `archive/tests/`; no script or remaining test mentions them.
- [x] 13. Remove `tests/` from `.gitignore`; correct the "tests are local" note in `kamma/tech.md`. Do not add `test_npc3_check.py`. In `deploy_site.yaml`, run the light test files by name (not PDF, DOCX or npc3).
  → verify: that exact command passes in a fresh clone.
- [x] 14. `.gitignore` (after D3): replace `archive/` with `/archive/`, `/conductor/archive/`, `kamma/archive/**`, `!kamma/archive/**/`, `!kamma/archive/**/*.md`; replace `.claude/` with `.claude/*`, `!.claude/skills/`, `!.claude/agents/`; remove `skills` and `agents`. Update the note in `kamma/lessons.md`. In `kamma/workflow.md` → Project Rules, change the Archive rule to: "The `.md` files in `kamma/archive/` are tracked, other files there are ignored. Commit a finished thread's folder only when the owner asks."
  → verify: `git add -n kamma/archive .claude` lists only `.md` files, and `settings.local.json` stays ignored; `kamma/workflow.md` no longer says `git add -f`. Show you the list before adding.
  Done 2026-12-28: 107 files listed, all `.md`, nothing added. 18 name `/Users/deva`; the only addresses are `noreply@anthropic.com`. List: `git add -n kamma/archive .claude`.

## Phase 4 — The PDF font (after D4) — *Fast*

- [x] 15. Copy the four Inter files from `../sasanarakkha/study-tools/identity/fonts/` to `identity/fonts/`, with the Inter 4.0 license text from the official release. Change the four paths in `identity/dpd-pdf-fonts.css` to `fonts/…`, and the font path in `kamma/tech.md`.
  → verify: `test_generate_pdfs.py` passes; `pdffonts` lists Inter in all 8 PDFs; "Pāḷi" copies correctly.
- [x] 16. Make `generate_pdfs.py` stop with a clear message when a font file is missing. Write the test first.
  → verify: with one font file renamed in a scratch clone, it exits 1 and names the file.

## Phase 5 — Old documents (after D5) — *Pro*

- [x] 17. Compare `website_analisis.md`, `pdf_docx_generation.md` and `conductor/` with the code. Write the facts that are true and not in `kamma/tech.md` to `old-docs-facts.md` in the thread folder.
  → verify: each fact names the file that proves it. Then wait for your answer on the list.
- [x] 18. Add the approved facts to `kamma/tech.md`. Move the ignored `conductor/archive/` to the local `archive/conductor/` first (D6: `git mv conductor` would take it along, and its `.md` files would no longer be ignored). Then `git mv` the documents to `kamma/archive/old-docs/`; remove `conductor` from the pytest settings and `/conductor/archive/` from `.gitignore`.
  → verify: `archive/conductor/` holds all 60 files and is ignored; `git status` shows renames, not deletions, and no untracked file from the old `conductor/archive/`; no live file links to the old places.

## Phase 6 — Paths and small cleanup — *Fast*

- [x] 19. Make the links `scripts/grammar_check.py` and `scripts/rewrite_english.py` relative, and say in `README.md` that they need study-tools beside this repo. Default the database to `../dpd-db/dpd.db` from the repo location in `check_frequencies.py`, `update_dpd_lists.py`, `dpd_lookup.py`, `sbs_sync.py`, `verify_roots.py` and `verify_key.py`; `verify_key.py` also reads `$DPD_DB`.
  → verify: `dpd_lookup.py` gives the same result from this repo and from study-tools; the tests for these scripts pass.
- [x] 20. Remove `update_css.py` with its test, README entry and pre-processing line, and the three `source_*` paths in `tools/paths.py` that only it used.
  → verify: `git grep update_css` finds nothing outside `kamma/archive/` and this thread's files; `test_ssg_scripts.py` passes.
  Done 2026-12-28, ahead of phase 5 (task 13 needed it). `git grep` still finds the name in `website_analisis.md` (task 18 moves it) and in `kamma/drafts/project-audit-fix-plan.md` (the record of the problem).
- [x] 21. `pyproject.toml`: add `requests`; move `pytest`, `pytest-cov` and `pyrefly` to the dev group; add `pre-commit` there. Update `uv.lock`.
  → verify: after `uv sync` in a fresh clone, `python -m pre_commit --version` works and the site, PDF and DOCX builds pass.
- [x] 22. Fix the lint and type errors in `tools/footnote_hook.py`. Keep one explanation of the local build in `README.md`. Format the 7 remaining unformatted files in `scripts/` and `tools/` as a separate commit.
  → verify: ruff, pyright and pyrefly are clean on these files; the built site is the same before and after formatting.
- [x] 23. Final check: all named test files, then site, PDF and DOCX builds in a fresh clone.
  → verify: all pass; report anything not tested.

## Commits (only when you say so)

- Task 2 alone, then one commit per phase, and formatting alone. Push task 2 before or together with the gates, or publishing will stop.

## After your push

- Both workflows are green, and the latest release tag names the last commit.
- A later commit that touches only `tools/` starts both workflows.
- The published PDFs list Inter in `pdffonts`.

## Status on 2026-12-28

All tasks are done. Nothing is committed; the moves of task 18 are staged (`git mv`). Reviewed on 2026-12-28, see `review.md`. Next: `/kamma:4-finalize`.

Task 18: all 18 facts approved (owner: "yes") and added to `kamma/tech.md`; `archive/conductor/` holds 60 files.

Final check in a fresh clone: `verify_key.py`, pre-processing (changes nothing in `docs/`), strict site build, 8 PDFs (all with Inter) and 8 DOCX files pass; 367 tests pass (all named files except `test_npc3_check.py`). The commit hooks pass, except one pyrefly warning, see point 6 in `kamma/drafts/project-audit-leftovers.md`. `ruff check scripts` run directly reports two missing files in a clone without study-tools beside it, the links into study-tools; this is expected.

Not tested: the new workflow steps on GitHub.

## Leftovers

- New workflow steps, `concurrency` and release tag not run on GitHub: saved, `kamma/drafts/project-audit-leftovers.md` point 11.
- `--refresh-vocab` tried only with a stub, not the real dpd-db: saved, same file, point 12.
- `generate_pdfs.py` for all folders in one run not repeated in review: saved, part of point 11.
- `tests/test_npc3_check.py` not run: already covered by thread `20261207_npc3_transcription`.
- Review finding 4 (weak tests, ignore key): saved, same file, points 5, 8 and 9.
- Other small problems found in this thread: saved, same file, points 1 to 10; the study-tools points were handled in study-tools commit `13fd6c6c`; its PDF footer point no longer applies.
