## Thread
- **ID:** 20261231_maintenance_round
- **Objective:** maintenance round of the `audit` and `edit-all` skills in dpd-pali-courses and study-tools (`common.md` → Maintenance, steps 1-4 and 6-8).

## Files Changed
Courses:
- `kamma/audit/decisions.md` — rows merged, moved, corrected or deleted (456 → 430); 2 new Pātimokkha rows; date of the round
- `kamma/edits/common.md` — exceptions for old text, the Pātimokkha TSV and the single opening mark
- `kamma/edits/guide.md` — one syntax marking rule in place of 21 rows
- `kamma/workflow.md`, `kamma/audit/classes/class_13.md`, `kamma/audit/classes/index.md` — wording and citations

study-tools:
- `docs/6-pali-class/suttas/sn-35/35-228.md` — three compound types emptied
- `kamma/audit/units/patimokkha.md`, `kamma/audit/units/index.md` — questions 9 and 10 answered
- `AGENTS.md`, `kamma/audit/guide.md`, `kamma/workflow.md` — place of the rules

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | study-tools `kamma/audit/units/patimokkha.md`, rows 014 and 112 | They still suggested pos `comp`, grammar `sandhi, …` | Against the new decision; applied, they would bring the old style back. Also found by CodeRabbit (014) | pos `sandhi`, grammar `ind + opt` / `ind + adj` |
| 2 | nit | study-tools `kamma/audit/units/index.md` | Answered questions "go to Many classes", but 9 and 10 went to `## patimokkha` | Wrong place for the next question about one unit | "Many classes, or the section of its unit" |

Refused: CodeRabbit asked to restore `instrumental tappurisa` in SN 35.228 (data preservation). The owner approved the removal (item 14).

## Fixes Applied
- Findings 1 and 2. None left open.

## Test Evidence
- R1 and its 15 items: each found in its file → met
- `decisions.py check` (courses, study-tools, dpd-db) → exit 0; `status` prints nothing in all three
- `verify_rows.py`: `class_13.md` 58 OK, `patimokkha.md` 688 OK after the fixes, FAIL 0; a planted wrong quote gave FAIL 1
- study-tools `scripts/verify_key.py` → exit 0; `sbs_check.py` on SN 35.228 → 0 issues; the diff in `docs/` is three cells
- Own script on the whole TSV: 404 `comp` rows = the 404 lines of row 595; 217 `ptp` rows, 134 without the verb = 673 (133) + 200 (1); 132 of the 133 verbs match DPD by script, line 1653 was looked up separately
- Own count of curly marks: 746 in 115 files, none in the keys
- All 28 deleted rows read against the rule or row that replaced them; search for citations of deleted rows in the three repos: none left
- CodeRabbit, both repos, uncommitted and new files: courses 0 findings, study-tools 2 (above)

## Not Verified
- Website, PDF and DOCX were not built; only three table cells in `docs/` changed.
- The new syntax rule was compared with the deleted rows, not with every marked sentence of classes 23–29.
- The Phase 1 table (class 16 and 17 rows against the lessons) was read, not repeated.

## Verdict
PASSED
- Review date: 2027-01-01
- Reviewer: Claude Code, fresh session, model: Opus 5.6
- Independence: full (separate context)
