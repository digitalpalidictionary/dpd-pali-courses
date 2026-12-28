## Thread
- **ID:** 20261227_project_audit_fixes
- **Objective:** Fix the 12 problems of the project audit: protect course text, check before publishing, reliable releases, save local-only files, PDF font, cleanup.

## Files Changed
- `.github/workflows/*.yaml` — gates, `concurrency`, triggers, `target_commitish`; no `printer.py` download
- `.pre-commit-config.yaml`, `.gitignore`, `pyproject.toml`, `uv.lock` — key hook, tracked tests/archive/skills, dev group
- `scripts/`, `kamma/edits/scripts/`, `tools/` — deleting script and `update_css.py` removed, `--refresh-vocab`, font check, database default, formatting
- `identity/fonts/`, `identity/dpd-pdf-fonts.css`, `identity/extra.css` — Inter in the PDFs
- `docs/` (49 files) — pre-processing output only
- `tests/`, `.claude/skills/`, `.claude/agents/`, `kamma/archive/**/*.md` — now visible to git, not added yet
- `README.md`, `AGENTS.md`, `kamma/tech.md`, `kamma/workflow.md`, `kamma/lessons.md` — documentation; old documents moved to `kamma/archive/old-docs/`

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `identity/extra.css`, `@bottom-center` | The footer of every PDF page used Times, not Inter | D4: the PDFs use Inter; on GitHub the fallback font can differ | Fixed: `font-family` set |
| 2 | minor | `scripts/generate_pdfs.py`, `main` | `--html-only` stopped when a font was missing (CodeRabbit) | It uses no fonts; it worked before this thread | Fixed: check only for PDF builds |
| 3 | nit | `kamma/lessons.md`, last note | Did not name the note of 2026-12-22, which also says `tests/` is ignored | A reader could follow the old note | Fixed: date added |
| 4 | minor | tests, `scripts/verify_sources.py` | Weak or unsafe tests; global ignore key never read (CodeRabbit) | Existed before this thread | Deferred: `kamma/drafts/project-audit-leftovers.md` |

## Fixes Applied
- Findings 1, 2 and 3.

## Test Evidence
All in fresh clones with the uncommitted changes copied in, without dpd-db or study-tools beside them.
- 19 light test files, the same list as in `deploy_site.yaml` → 332 passed
- `test_generate_pdfs.py`, `test_generate_docx.py`, `test_dedup.py`, `test_verify_pdf_content.py` (with `mkdocs.yaml` generated) → 35 passed; `test_generate_pdfs.py` again after the fixes → 15 passed
- `verify_key.py`, web and PDF pre-processing, `git diff --exit-code`, `mkdocs build --strict` → pass
- `docs/` compared with pre-processing run on the last commit → identical, all files
- All 8 PDFs, one folder per run, before and after the fixes → pass; Inter in all, Times in none after the fix; page counts as in D4. All 8 DOCX files → pass
- Known-bad input: dead link (line stays, strict build exits 1), wrong footnote number (gate exits 1), wrong tag (commit stopped), missing font (exits 1, names the file), stub `DPD_DIR` (both scripts called)
- ruff, ruff format, pyright, pyrefly on all 37 changed or new Python files → clean; again on `generate_pdfs.py` after the fix
- Site with the old and the new `footnote_hook.py`, 345 pages → identical
- `dpd_lookup.py pallaṅkena` from this repo and from study-tools → same output
- Files that will become public (archive, skills, tests): scan for keys and emails → only `noreply@anthropic.com`
- CodeRabbit: full diff refused (232 files, limit 150); the retry covered code, configuration, tests and kamma files, without `docs/`, the archive and the fonts

## Not Verified
- R1 partly met: the workflow steps, `concurrency` and the release tag have not run on GitHub. The owner's push must confirm them.
- `--refresh-vocab` with the real dpd-db: only with a stub.
- `tests/test_npc3_check.py`: not run, it belongs to the npc3 thread.
- `generate_pdfs.py` without a folder name (all PDFs in one run) was not repeated here.

## Verdict
PASSED
- Review date: 2026-12-28
- Reviewer: Claude Code, fresh session, model: claude-opus-5-6
- Independence: full (separate context); fixes 1–3 were made and checked by the reviewer
