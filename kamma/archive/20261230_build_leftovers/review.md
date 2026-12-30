## Thread
- **ID:** 20261230_build_leftovers
- **Objective:** fix small known faults in the build scripts, hooks, tests and the release workflow (ref #14 for the Word column widths)

## Files Changed
- `.github/workflows/deploy_site.yaml`, `release_class.yaml` — same list of 21 test files in both; the release now runs it
- `README.md`, `kamma/tech.md` — workflow, link and dark-mode notes
- `scripts/generate_docx.py` — separator rows, links per file, wider first column
- `scripts/generate_pdfs.py` — link helpers moved out, second numbering check removed
- `scripts/verify_sources.py` — global ignore entries have effect
- `scripts/convert_br_markup.py` — pyrefly comment
- `tools/md_links.py` (new) — link targets shared by the PDF and Word builds
- `tools/nav_hook.py` — course value only on course pages
- `tests/test_generate_docx.py`, `test_generate_pdfs.py`, `test_renumber_footnotes.py` — temporary folder, stronger checks
- `tests/test_nav_hook.py`, `test_verify_sources.py`, `workspace.py` (new)
- `kamma/drafts/` → `kamma/archive/drafts/` — five finished drafts

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `scripts/generate_docx.py`, `EXERCISE_COLUMN_WIDTHS` | `brahmacariyapariyosānaṃ`, named in the spec, still breaks at 2600 | needs 2999; "English" would shrink to 2825 | owner's choice, saved |
| 2 | nit | `scripts/generate_pdfs.py`, `fix_internal_links` | no caller, already before this thread | dead code | saved |

## Fixes Applied
- None in code. Phase 4 documentation was written during the review.

## Test Evidence
- the six affected test files by name, run by the reviewer → 58 passed
- the 21-file workflow list in a fresh clone, run by the implementer → 350 passed
- ruff, ruff format, pyright, pyrefly on all 12 changed Python files → pass
- `uv run mkdocs build --strict` → exit 0
- links and bookmarks in all six current Word files, read by the reviewer → no duplicate, no dangling link; new widths in both exercise books
- each new or changed test seen failing once by the implementer (evidence in `plan.md`)
- CodeRabbit, uncommitted and untracked files, 22 files → 0 findings

## Not Verified
- R1-R4: met. R5: met in the built files; Waiting for the user: do the tables look right, and is 2600 or 3000 wanted?
- Microsoft Word was not run; widths were measured with Aptos, with base letters for seven Pāḷi letters.
- The new release step has not run on GitHub.
- The feedback form was requested over HTTP only, not opened in a browser.
- On the six real course files the ignore list fix changes nothing: no `global` phrase is among the missing ones.

## Verdict
PASSED
- Review date: 2026-12-30
- Reviewer: lead session, model: Opus 5.6
- Independence: partial: the code was written by a separate Sonnet subagent, the plan and the phase 4 documentation by the reviewer
