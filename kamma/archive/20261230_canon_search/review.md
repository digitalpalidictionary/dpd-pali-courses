## Thread
- **ID:** 20261230_canon_search
- **Objective:** instructions for the `edit-all` and `audit` skills to search the canon with the vicaya tools

## Files Changed
- `kamma/edits/common.md` — new section Canon search
- `kamma/audit/audit-guide.md` — pointer to it at the DPD check
- in `~/Documents/dps/vicaya` (uncommitted there): `tools/canon_paragraphs.py` (variants listed), `tools/research_sources.py` (Vinaya verdict, Sanskrit crash), `skill/vicaya/SKILL.md` (two helper rows), `tests/test_canon_paragraphs.py`, `tests/test_research_sources.py`

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | major | Canon search, steps 6 and 9 | described vicaya before its fix of the same day | false statements | rewritten to the fixed behaviour |
| 2 | major | Canon search, step 9 | worked only for part of the Vinaya rules | wrong rule numbers | closing lines per class, vagga sizes, bhikkhunī rules added |
| 3 | minor | `search-sanskrit` | crashed on a badly encoded line | read as "not found" | fixed in vicaya, with a test |
| 4 | minor | Which spelling wins | `find` ignores apostrophes, only `grep` does not | half true | corrected |
| 5 | minor | step 5 | did not say how to check the sutta | Reference case depends on it | `sutta-numbers` named |
| 6 | nit | spec | small additions not recorded | drift | recorded |

## Fixes Applied
- All six. Also `VICAYA_SCRATCH=/dev/null/none` in the call form, and three clarifications after the test of step 9.

## Test Evidence
- Fresh Sonnet agent, six cases of the plan, first text of the section → all passed
- Fresh Sonnet agent, rewritten steps 5, 6 and 9 (Pācittiya 84, Nissaggiya 19, Saṅghādisesa 1, variants at SNP8) → all correct
- Every command type of the section from both repos, first call form → pass; new call form: three commands, one of them from study-tools → pass
- vicaya: `pytest tests/test_canon_paragraphs.py tests/test_research_sources.py tests/test_check_docs.py` (affected files only) → pass; the four new tests failed before the fixes; ruff and pyright → clean
- `pre-commit run --files` on the two guides and the thread files → no hook applies to Markdown

## Not Verified
- CodeRabbit: not reviewed (rate limit).
- The vicaya full test suite (GitHub runs it on push) and its own check through a `/vicaya` run.
- The number of a pārājika, aniyata, pāṭidesanīya or sekhiya: only the closing lines were checked.
- The last three clarifications of the section were not tested with another agent.
- The vicaya fixes were made after the reviewer started; the reviewer saw two of them, and nobody independent reviewed their code.

## Verdict
PASSED
- Review date: 2026-12-30
- Reviewer: independent subagent, model: Opus
- Independence: full for the section (separate context); reduced for the fixes made after the review and for the vicaya code (implementer)
