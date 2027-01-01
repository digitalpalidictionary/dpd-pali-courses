# Improvements of the audit and edit skills

Shared by the `edit-all` and `audit` skills in dpd-pali-courses and study-tools. Improvements to the skills themselves (the guides, the structure of `kamma/edits/` and `kamma/audit/`, the scripts in both `scripts/` folders) that are not for now; not content of the texts. One line each: date, repo ("both" if both are affected), what, where; no line numbers. When a point is done or dropped, remove its line. What happens with them: `kamma/edits/common.md` → Maintenance.

- 2026-12-27 · courses · the stop at a conflicting decision (Step 3, "Decisions checked") was seen only in a dry run; at the first real conflict, check that the edit stops and gives the three choices, then delete this line · `kamma/edits/common.md` → Steps
- 2026-12-29 · study-tools · the apply modes of the `audit` skill were not tried there; at the first apply, check that they work with the unit files, then delete this line · `kamma/audit/guide.md`
- 2027-01-01, courses: `sbs_sync.py check` does not read a translation line that follows a Pāḷi line without a table, so a correct card is listed as TRANS (`docs/bpc_key/9_class.md`, SN22.59).
- 2027-01-01 · courses · Apply bulk rewrites its merge, SBS and class-file scripts in every run, and nothing refreshes the quotes of open rows after an apply: make them shared scripts · `kamma/audit/scripts/`
- 2027-01-01 · courses · `verify_key.py` does not compare the last part of a compound with the whole word (case: `-pati` nom under `gahapati` voc; gender: a masc part with a case tag under a nt word) and does not report a blank tag on an `ind` row; class 23 had six such rows, found by hand: add both checks · `kamma/edits/scripts/verify_key.py`
