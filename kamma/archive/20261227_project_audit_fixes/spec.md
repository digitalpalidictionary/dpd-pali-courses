# Spec: project audit fixes

## Overview

Fix the 12 problems in `kamma/drafts/project-audit-fix-plan.md`: protect course text, check before publishing, make releases reliable, save local-only files, fix the PDF font, and clean up.

## Request lines

- R1: "@kamma/drafts/project-audit-fix-plan.md make one thread for all those fixes"

## What it should do

- No build step deletes course text. A broken link stops the build instead.
- Both workflows stop on a key error, on a pre-processing change or on a broken link.
- A preview or PDF build never writes to dpd-db or commits, unless `--refresh-vocab` is given.
- The newest commit always gives the "latest" release, and its tag names the commit that was built.
- Tests are in git, pass in a fresh clone, and the light ones run before publishing.
- PDFs use Inter, both here and on GitHub.

## Decisions (user, 2026-12-27: "yes" to the plan with these answers)

- **D1:** the workflows fail when pre-processing would change a file in `docs/`.
- **D2:** the vocab refresh runs only with `--refresh-vocab`, on both build commands.
- **D3:** the `.md` files of `kamma/archive/` are tracked in this public repo (116 files on 2026-12-28, 13 of them already tracked; 19 contain `/Users/deva`; no keys or private emails found by a scan). Show the user the `git add -n` list before adding. Confirmed on 2026-12-28 against the newer Archive rule in `kamma/workflow.md` → Project Rules (git-ignored, `git add -f`): D3 wins, and task 14 changes that rule.
- **D4:** the PDFs use Inter. Page counts change (`bpc.pdf` 229 → 226, `bpc_ex.pdf` 237 → 235, `bpc_key.pdf` 290 → 278, built on this Mac).
- **D5:** the old documents and `conductor/` move to `kamma/archive/old-docs/`, after the user approves the list of facts to keep.
- **D7 (user, 2026-12-28: "yes"):** delete the 4 tests that check the removed "sources not on this branch" message, instead of giving them another folder name.
- **D6 (user, 2026-12-28):** `conductor/archive/` (never in git: 49 `.md` files and 11 others) is not published. It moves to the local, ignored `archive/conductor/` before `conductor/` is moved.

## Current behaviour: the 12 problems

Background and evidence: `kamma/drafts/project-audit-fix-plan.md`. Where it differs from this spec, this spec is right.

1. `scripts/clean_dead_links.py` deletes the whole line of any `- ` list item with a broken `.md` link and exits 0. Both pre-processing scripts run it.
2. `tests/` is ignored by git and out of date.
3. `deploy_site.yaml` and `release_class.yaml` run no check before publishing.
4. `scripts/cl/pali-build-website` and `pali-build-pdf-doc` always run `scripts/regenerate_pages.sh`. That writes `sbs_class` in dpd-db and commits `docs/generated/` here. Both commands lack `set -e`.
5. Release runs do not wait for each other, so an older build can become the "latest" release (seen on 2026-12-15).
6. The triggers miss `tools/` (site), and `identity/`, `tools/` and the generator scripts (release).
7. Both workflows replace `tools/printer.py` with a copy from `sasanarakkha/dpd-db-sbs`.
8. Most of `kamma/archive/` (103 of 116 `.md` files), the skills and the agents exist only on one Mac.
9. `identity/dpd-pdf-fonts.css` points to font files that do not exist, so PDFs use fallback fonts.
10. `website_analisis.md`, `pdf_docx_generation.md` and `conductor/` are old but look official.
11. Two script links and the default database paths contain `/Users/deva/…`.
12. Small cleanup: `update_css.py` copies files onto themselves; lint, formatting, dependencies and `README.md`.

## Facts checked on 2026-12-27 at `a952a5f6`

- Pre-processing now changes 49 files in `docs/`: footnote numbers, cell spacing and one link label. No text is lost.
- Many more tests are out of date: 18 fail and 4 files do not load (the draft said 6 fail). 325 pass.
- `generate_indexes.py` does not rewrite the class index pages; they hold real lesson text. So the deleting script is more dangerous than the draft says. The fix stays the same.
- The vocab refresh also makes a git commit in this repo (`docs: refresh DPD vocab exports`).
- The four static Inter files are already in study-tools (`identity/fonts/`). No download or conversion is needed.
- `pre-commit` is not in `pyproject.toml` or `uv.lock`. A plain `uv sync` would remove it, and then every commit would fail.
- study-tools workflows do not download `printer.py`, so there is nothing to report there for item 7.
- The `course-audit` skill and its two agents also exist only on this Mac.

## Checked again on 2026-12-28 at `2fe049a7`

- In a fresh clone: pre-processing still changes 49 files, the strict site build passes, and all 8 PDFs list Inter with the page counts in D4.
- The test failures are the ones named in tasks 11, 15 and 20. Apart from those, the light tests also pass when all local repos are hidden, as on GitHub.
- Four test files that task 11 did not name fail the commit hooks. The hooks never saw them, because `tests/` is ignored.
- `tests/test_decisions.py` is new and needs no database.
- Corrects the 2026-12-27 facts: `generate_indexes.py` does write the class index pages from class 2 on; only `class_1/index.md` is hand-written and skipped.
- The skip message "sources not on this branch" was removed on purpose in `d4a8a4a0`, so 4 tests in `test_generate_docx.py` and `test_generate_pdfs.py` check behaviour that no longer exists.

## Assumptions and uncertainties

- Checked in fresh clones: site, PDF and DOCX builds, `verify_key.py`, a strict build that fails on a dead link, the new ignore rules, and `bpc.pdf`, `bpc_ex.pdf` and `bpc_key.pdf` with Inter.
- Not checked: the new workflow steps on GitHub itself. They can be confirmed only after your push.
- Not run: `tests/test_npc3_check.py`. It belongs to the open npc3 thread.

## Constraints

- Never remove data from `docs/`. Do not edit study-tools or dpd-db.
- The agent never pushes or starts a workflow. It commits only when you say so.
- Leave alone: the npc3 thread, `scripts/npc3_check.py`, `tests/test_npc3_check.py`, `kamma/drafts/npc3-deepseek-vs-sonnet.md`, `kamma/archive/audit/ipc-key-audit.md`.
- Do not run this at the same time as `20261222_key_syntax_underline`: both change `verify_key.py`, `AGENTS.md` and `kamma/tech.md`.
- Never run bare `pytest`; always name the files.
- Each changed Python file passes the five steps in `AGENTS.md` → Pre-Completion Validation.

## How we'll know it's done

- Every `→ verify` below passes, and after your push both workflows are green.

## What's not included

- Deleting anything in `temp/` (3.0 GB). You decide after the npc3 thread is closed.
- Changes in study-tools. I will only report that its `clean_dead_links.py` is also called in its `web_preprocessing.sh`.
- Backups: connecting the Time Machine disk is for you to do.
