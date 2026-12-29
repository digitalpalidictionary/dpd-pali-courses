# Draft: Pāḷi Canon and grammar search for the audit and edit skills

**Created:** 2026-12-29 · **From:** class 16 audit, row 16-54

**Need:** the `audit` and `edit-all` skills have no script that searches the Canon or the Pāḷi grammars. `dpd_lookup.py` reads DPD only, `sbs_sync.py` the SBS table. Row 16-54 (second number of the Kaccāyana citation of `yam'edantass'ādeso`) could not be checked.

**Idea, not checked:** a small read-only script in `kamma/edits/scripts/` (shared with study-tools) that searches the texts dpd-db already holds: `../dpd-db/tools/pali_text_files.py`, `../dpd-db/tools/cst_source/` and `../dpd-db/resources/`. To find out at planning: which of these texts include Kaccāyana and Rūpasiddhi with their sutta numbers.

**Also:** name the script in `kamma/audit/audit-guide.md` → Process, so audits and edits use it.
