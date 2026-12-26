# Handoff (2026-12-26, all tasks done)

## State

- All tasks are done. The owner accepted one gap of 6.1 for now: the Opus reader saved its findings only at the end. The fix stands in `kamma/audit/improvements.md`, and "audit all" starts with a reminder of the open points there.
- **Next, in a new session, one of two (the owner says which):**
  - **Edits needed:** the owner found something wrong in the git diff. Use the `edit-all` skill, one request at a time. These changes are the owner's decisions and go to `kamma/audit/decisions.md`. If the place came from the bulk round, its audit row is in `kamma/audit/scratch/bulk/list.md`, and the SBS rows before the round are in `kamma/edits/backups/sbs_backup_edit_20261226_02.json`.
  - **Review:** the diff is fine. Run `/kamma:3-review` on this thread.
- Class 17 was audited again: 40 new rows, 17-29 to 17-68, 23 of them sure. They wait for the owner and are not part of this thread. How each row was checked: `kamma/audit/scratch/STATE.md`.
- Owner rules of 2026-12-26, now in the guides: what counts as a decision (`kamma/edits/guide.md` → Record of decisions), nothing from a bulk list is recorded (`kamma/audit/audit-guide.md` → Apply bulk), sure E, F and G rows are applied without asking (`kamma/audit/guide.md`). 86 bulk rows were taken out of `decisions.md`; copy in `kamma/audit/scratch/bulk/decisions_removed.md`.
- Staged on 2026-12-26 for the owner's commit: `docs/` (104 files, bulk round of Phase 5), `kamma/audit/`, `kamma/edits/guide.md`, `kamma/edits/improvements.md`, the deleted `kamma/drafts/audit-system.md`, this thread's files. Commit messages carry `(ref #6)` and no AI credit line.
- Not ours, leave alone: `kamma/drafts/npc3-deepseek-vs-sonnet.md`, `kamma/drafts/project-audit-fix-plan.md`, `scripts/npc3_check.py`, threads `20261207_*`, `20261222_*`.

## Open for the owner, outside this thread

- Index questions 17 to 19 (`kamma/audit/classes/index.md`).
- Older owner rules (stem tags without a full stop, gender of `pp`/`adj` first parts, deck names, `…`) still apply to many lines with no audit row; a separate pass was suggested, not yet answered.
- Rows that failed the second check in the bulk round stay open: 08-32, 11-09, 11-38, 11-39, 13-32, 16-32, 21-05.
- Classes 23–29 sure rows wait for the underline thread to close.

## Checks at the end

`verify_key.py` exit 0; `verify_rows.py docs kamma/audit/classes/class_*.md` OK 1021, FAIL 0; `mkdocs build` into a scratch folder exit 0; `sbs_sync.py check` for classes 17, 19 and 21 since adf4f81d: 0 issues; `test_verify_key.py` 75, `test_sbs_sync.py` 40, `test_markup_hook.py` 5 passed. Not run: PDF and DOCX builds, the other test files. No Python or shell script changed in this thread.
