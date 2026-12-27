## Thread
- **ID:** 20261227_skill_maintenance (GitHub #6)
- **Objective:** one decisions system for the `course-audit` and `edit-all` skills: an edit checks earlier decisions first, the decisions do not contradict each other, and the skills get regular maintenance.

## Files Changed
- `kamma/edits/scripts/decisions.py` — new: `find`, `check`, `status`
- `kamma/edits/scripts/sbs_sync.py`, `verify_roots.py`, `verify_key.py` — two bug fixes, one docstring line
- `kamma/edits/common.md`, `kamma/edits/guide.md`, `kamma/audit/audit-guide.md`, `kamma/audit/guide.md` — rules, steps, maintenance
- `kamma/audit/decisions.md` — rows compared, merged, corrected; the owner's answers of this thread
- `kamma/audit/classes/*.md` — audit rows that follow from the decisions
- `kamma/edits/improvements.md` — one list; `kamma/audit/improvements.md` and `learnings.md` removed
- `AGENTS.md`, `README.md` — pointers and usage
- `docs/ipc/class_17/`, `docs/ipc_key/17_class.md`, `docs/ipc_ex/17_class.md`, `docs/ipc_key/26_class.md` — only by the two trials
- study-tools, commit 618ea0c9 — link and mentions of `learnings.md` removed

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | major | `decisions.py` `names()` | two decisions on one word in the same class were never reported | the row "named" the other by its own class name | same section: only a date counts; whole-word match of the section |
| 2 | major | `decisions.py` `find`, `common.md` Step 2 | inflected forms (`ottappaṃ`, `brāhmaṇo`) gave "none" | an edit could pass the check without seeing its decision | search again with the stem; the step asks for the dictionary form |
| 3 | major | `decisions.md`, `brāhmaṇa` | the general row named only the Anki deck | the decision for the course texts was lost in the merge | Place widened to all courses |
| 4 | minor | audit row 13-32 | suggested a small first letter | against the decision on capitals | corrected |
| 5 | minor | `plan.md` 1.9, 1.10, 4.2, 4.4; `spec.md` 14, 15 | changes and test output not noted | record not true | noted; output made by running the new tests on the old scripts |
| 6 | minor | audit rows 21-15/21-34, 22-38/22-51, 25-37/25-51 | two rows ask for different things, or the same thing twice | cannot both be applied | corrected; the apply steps now settle rows on the same line first |
| 7 | minor | audit rows 27-10, 29-52, 29-53 | not in line with the decision on participles, or not clearly covered by the copula rule | wrong or unsure suggestion | corrected; 29-53 is now for the owner |
| 8 | minor | `common.md` Step 6 | the search for the old text cannot pass if the new text contains it | step cannot be carried out | compare the whole new text |
| 9 | nit | `decisions.py`, `common.md`, `guide.md`, `tejodhātu` row | Unicode form, wrong maintenance date, old sentence on learnings, example without backticks, wording on `na`, full stop | small faults | corrected |

Not followed:
- CodeRabbit points that part rows must stay in `docs/`: the owner approved their removal (R7; the `atha kho` decision).
- The old example in `8_nig_1.md`: owner's decision, 17-34.
- Footnote 47 in `12_nig_5.md`: it translates the rule, which has one `ñ`.
- Brackets in 27-50 and 28-51: owner, no brackets around the copula.
- The reviewer's note on 23-49 is answered in row 23-48.

## Fixes Applied
- All findings above. The stricter check showed 6 pairs in `decisions.md`; none is a contradiction, and each now names the other.

## Test Evidence
- `tests/test_decisions.py`, `test_sbs_sync.py`, `test_verify_key.py`, `test_verify_roots.py` (4 files, not the whole suite) → 182 passed
- the two new bug tests on the scripts of e03f4a3d → both fail, as they should
- ruff, ruff format --check, pyright, pyrefly (the 4 scripts and 4 test files) → pass
- `decisions.py check` (all rows) → ok; on the committed file before the fixes → 6 findings
- `verify_rows.py` (all class files; checks quotes and places, not whether a suggestion is right) → 1518 OK, 0 FAIL
- `verify_key.py` (BPC and IPC keys) → exit 0
- CodeRabbit on e03f4a3d to the working tree → 19 points, each one corrected, not followed (above) or listed below

## Not Verified
- Full test suite: blocked by a hook that protects memory.
- R2: the stop at a conflict was seen in a dry run (3.1), not yet in a real edit. R10: cannot be checked from files.
- R12: decided and written as audit rows; not yet applied in the BPC keys.
- Audit rows: the reviewer read 40 of 214 new rows and about 7 of 28 changed ones. About 90 pairs of open rows share a source line; only the pairs named above were compared.
- `decisions.py check` takes an "open audit row" note as valid if any open row of the class has the word; decisions made later on the day of a maintenance round are not counted by `status`.
- Website, PDF and DOCX builds were not run.

## Verdict
PASSED
- Review date: 2026-12-27
- Reviewer: independent subagent (Opus 5.6) and CodeRabbit; findings checked and corrected by the implementing session (Opus 5.6)
- Independence: full for the review (separate context); reduced for the fixes, which only the implementing session checked
