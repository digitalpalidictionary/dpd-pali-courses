# Improvements of the audit and edit skills

Shared by the `edit-all` and `audit` skills in dpd-pali-courses and study-tools. Improvements to the skills themselves (the guides, the structure of `kamma/edits/` and `kamma/audit/`, the scripts in both `scripts/` folders) that are not for now; not content of the texts. One line each: date, repo ("both" if both are affected), what, where; no line numbers. When a point is done or dropped, remove its line. What happens with them: `kamma/edits/common.md` → Maintenance.

- 2026-12-27 · both · `decisions.py check` accepts an "open audit row" note if any open row of the class has the word, also when the row that was meant is gone; compare the row number or the place · `kamma/edits/scripts/decisions.py`
- 2026-12-27 · both · `decisions.py status` does not count decisions made later on the day of a maintenance round, because it compares dates only · `kamma/edits/scripts/decisions.py`
- 2026-12-27 · courses · the stop at a conflicting decision (Step 3, "Decisions checked") was seen only in a dry run; at the first real conflict, check that the edit stops and gives the three choices, then delete this line · `kamma/edits/common.md` → Steps
- 2026-12-29 · study-tools · the apply modes of the `audit` skill were not tried there; at the first apply, check that they work with the unit files, then delete this line · `kamma/audit/guide.md`
- 2026-12-29 · both · `sbs_sync.py check` misses or misreports translations: it reads only the first bold line of a key translation, and lists class 1 cards as orphans although class 1 is left out of the sync (`kamma/edits/guide.md`) · `kamma/edits/scripts/sbs_sync.py`
- 2026-12-30 · both · `verify_rows.py` reads the TSV as raw text, where quotation marks are doubled, so a correct `Current` with a mark in it can fail; and no script checks that two rows do not change the same cell · `kamma/audit/scripts/verify_rows.py`
- 2026-12-31 · both · `verify_rows.py` exits 0 with `OK 0` when it finds no source file (e.g. root `.` for `per-52.md`); it must fail then · `kamma/audit/scripts/verify_rows.py`
