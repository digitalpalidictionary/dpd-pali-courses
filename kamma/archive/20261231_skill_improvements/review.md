# Review

## Thread
- **ID:** 20261231_skill_improvements
- **Objective:** correct wrong and missed findings in three shared check scripts, and the guides that describe them. No GitHub issue.

## Files Changed
- `.github/workflows/deploy_site.yaml`, `.github/workflows/release_class.yaml`: the new test file in the test list
- `AGENTS.md`, `kamma/edits/common.md`: dpd-db named as a user of the scripts; how a note on open rows is written
- `README.md`, `kamma/audit/audit-guide.md`, `kamma/edits/guide.md`: the new behaviour of the scripts
- `kamma/audit/classes/class_23.md`: second quote of row 23-16
- `kamma/audit/decisions.md`: 16 notes with 58 row numbers
- `kamma/audit/scripts/verify_rows.py`, `kamma/edits/scripts/decisions.py`, `kamma/edits/scripts/sbs_sync.py`: the fixes
- `kamma/edits/improvements.md`: five settled lines removed
- `tests/test_decisions.py`, `tests/test_sbs_sync.py`, `tests/test_verify_rows.py` (new)

## Findings
1–7 from the independent reviewer, 8–11 from CodeRabbit (4 findings, all reported as minor).

| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `decisions.md`, `vitakka`, `vicāra` | the note lacked row 26-29 | the note would go too early | number added |
| 2 | minor | `decisions.py`, `stale_notes` | only the first note of a decision was read; `99` or `23–99` beside a right number passed | the check missed wrong notes | all notes read; unreadable text reported; 3 test cases |
| 3 | minor | `README.md`, `verify_rows.py` | "a source file is not found": true only if none of the named files exists | wrong statement | reworded |
| 4 | nit | `README.md`, `sbs_sync.py` | "differs in another way" holds only for TRANS and PALI | wrong statement | reworded |
| 5 | nit | `tests/test_sbs_sync.py` | no test that a sentence does not take the next translation | fault could return | test added |
| 6 | nit | `tests/test_verify_rows.py` | no test that `SAME CELL` leaves out tables | same | test added |
| 7 | nit | `sbs_sync.py`, `_translation` | an indented bold line (Pāli) could count as a translation | wrong finding possible | fixed; test case added |
| 8 | minor | `verify_rows.py` | rows of two audit files with the same name in different folders could count as one row | missed pair | fixed; test added |
| 9 | minor | `verify_rows.py` | quotes of different words in one cell are not paired | missed pair | dropped by the owner (Leftovers, 2026-12-31); the guide says so |
| 10 | minor | `verify_rows.py` | a quote beside the cited line is not paired | missed pair | wording only: a search in the lines around would pair common words such as `adj` |
| 11 | minor | `sbs_sync.py`, `_translation` | copies the rest of the file for each table | needless work | iterator |

## Fixes Applied
- All of the above except 9. The owner asked to fix everything and finalize (2026-12-31).

## Test Evidence
- The five test files of plan 4.3, by name → 203 passed. Every new test failed on the old code or on a planted fault.
- study-tools, six test files by name → 228 passed; its two page checks print the same as before the thread (run before fixes 8 and 11).
- `verify_rows.py`: all 29 class files OK 1461, FAIL 0, 94 pairs; patimokkha OK 691; `planted.md` finds its three faults.
- `compare_sbs.py 328a195c` (all keys but class 1) → TRANS 99 → 42, other kinds the same.
- `decisions.py check` → exit 0 in the three repos.
- Commit hooks (ruff, pyright, pyrefly) on the changed files → passed.

## Not Verified
- The full test suite (project rule: the owner runs it) and the GitHub workflows.
- The 42 translation findings and the 94 pairs, one by one.
- `sbs_sync.py restore` and any `--apply`: the thread writes nothing to the database.
- The fixes for 1–11 were checked by the implementer with tests, not by a second reviewer.
- Request lines: R1–R9 all met.

## Verdict
PASSED
- Review date: 2026-12-31
- Reviewer: independent subagent, model: Opus; then CodeRabbit
- Independence: full (separate context) for the review; fixes by the implementing session
