# Re-audit IPC and refresh the IPC key audit to the audit guide

GitHub: digitalpalidictionary/dpd-pali-courses #6 (course audits)
Template: kamma/archive/20261113_bpc_reaudit/ (spec, plan, review)

## Overview

- `kamma/audit/ipc-audit.md` (docs/ipc, 136 files, 8 436 lines; 492 rows) was written before
  `kamma/audit/audit-guide.md` existed.
  - No DPD lookup was run.
  - Class 28 (63 rows) was read by a subagent.
  - 10 excerpts fail.
  - It was not built with `verify_rows.py` / `merge_audit.py`.
  - It has no category I.
- Phase 0 (2026-11-13): DPD refuted 10 of 14 sampled class 16–27 A rows. 1 held only in part, 3 held.
  - Refuted: abbhaya, ekagghana, nissaṭa (nī + √sar), dubbaṇṇa (2 rows), nīyati "departs", anupekkhati
    (anu + pa), nessati (√nas), apihālu, satīmant, sāraṇīya (√raj).
  - Partly held: mahesī.
  - Held: ānaṇya, ādhipateyya, labbha.
  - Five of the refuted rows had confidence 8.
  - So the whole folder gets a fresh read, not only a DPD round.
- `kamma/audit/ipc-key-audit.md` (docs/ipc_key, 15 files, 9 068 lines; 703 rows) is close to the guide.
  - It was read by the main session; `verify_rows` gives 0 failures.
  - It used `verify_key --dpd` plus targeted lookups.
  - Gaps: no category I; its own `ipc_key_mech.py` instead of `mech_checks.py` / `key_vs_ex.py`;
    not every doubtful form was looked up.
  - It gets a light pass.
- The owner has reviewed neither audit, so there are no owner decisions or rejected ids to carry over.

## What it should do

1. **Clear `kamma/audit/scratch/`** (owner-approved 2026-11-13; this removes `scratch/bpc` and `scratch/bpc-key`).
   Then freeze the old audits:
   - `git show HEAD:kamma/audit/ipc-audit.md` → `kamma/audit/scratch/ipc/old-audit.md`.
   - `…/ipc-key-audit.md` → `scratch/ipc-key/old-audit.md`.
   - Neither old audit has row ids. While freezing, give every row of the category tables (A–H) an id by
     category and order (`A1`, `A2`, …), as a leading id cell in the frozen copy.
     The originals stay unchanged in git.
   - Write `scratch/ipc/STATE.md` and `scratch/ipc-key/STATE.md`.
2. **ipc mechanical checks.**
   - `mech_checks.py docs/ipc --folder-footnotes --links-out …`.
   - HTTP status of every link not on `s.dhamma.gift`.
   - `scripts/check_sutta_links.py docs/ipc`.
3. **ipc fresh read.** Read every line, slice by slice, with the full "What to look for" checklist and
   categories A–I, as in the BPC thread.
   - Suspicious lemmas go to `dpd-todo.tsv`, and their rows get `DPD pending:`.
   - Each slice file holds data rows only and ends with a `Checklist applied:` line.
4. **ipc re-check.** In each slice, every old row is kept or corrected, tagged `(old <id>)`. Otherwise it is
   dropped to `dropped.md` with a one-line reason. A row that merges several old rows carries one tag per id.
5. **ipc_key light pass, no re-read.**
   - `mech_checks.py docs/ipc_key --folder-footnotes`.
   - `key_vs_ex.py docs/ipc_key docs/ipc_ex --glob "*_class.md"`.
   - Add only findings that no old row or old M1–M4 already covers.
   - Convert the old rows mechanically into per-class slice files (`(old <id>)` appended, `\|` → `¦`).
   - Every row with confidence below 8, or with "verify" / "DPD lookup" in Suggested, gets its lemmas in
     `dpd-todo.tsv` and is marked `DPD pending:`.
   - Add category I rows where the existing rows or the new checks call for them.
6. **One deferred DPD round** for both sources.
7. **Resolve every `DPD pending` row.**
   - Drop it if DPD contradicts the finding; an old row goes to `dropped.md`.
   - Otherwise finalise it; if DPD is silent, write `DPD lookup` and a lower confidence.
8. **Cross-check (BPC review finding 1).** A candidate list matches the two sets of slices on shared roots and
   Pāli words. Where both audits touch the same sentence, form or gloss, their Suggested fixes must agree.
9. **Verify and merge.** `verify_rows.py` on every slice. Then `merge_audit.py`. Then `verify_rows.py` on
   both finals. This overwrites `kamma/audit/ipc-audit.md` and `kamma/audit/ipc-key-audit.md` in the BPC
   layout: head (method, limits) → summary → mid (owner-decision topics, dropped old rows with reasons) →
   one table per category → mechanical detail.

## Assumptions & uncertainties

- **Verified (2026-11-13):**
  - docs/ipc and docs/ipc_key last changed 2026-11-05.
  - Footnote ids rise across each folder with no duplicates, so `--folder-footnotes` applies to both.
  - Neither old audit has row ids.
  - `scratch/` holds only `bpc`, `bpc-key`.
  - ipc_key has 254 rows below confidence 8.
  - Class 28's 988 non-blank lines are almost all in `1_kita_1.md` (582) and `2_kita_less.md` (388).
- **Corrected:** the brief's "68 rows say Check DPD". grep finds 14; 74 lines mention DPD.
- **Assumption:** the old row totals are 492 and 703, from the old summaries. The numbering in Phase 1 confirms
  this or records the real counts.
- **Assumption:** the old ipc "Decisions for the owner", "Mechanical detail" and "Notes" sections are not rows.
  - Their topics go into mid / mechanical detail.
  - They are not counted in the id accounting.
  - The same holds for the key's M1–M4 and its owner-decision list.
- **Assumption:** the key slices go by class, read from the Location prefix `NN_class.md`. The old "key vs ex"
  summary column disappears; new key_vs_ex findings go in a separate `knew.md` slice.
- **Assumption:** the cross-check works on candidates (shared tokens), not on proof. A conflict that uses
  different words for the same form may be missed.
- **Not doable:** checking quoted canonical wording against a text edition (rows say `verify`); building the
  rendered site or PDF.

## Constraints

- Read-only on `docs/`. No commits, no pushes.
- No parallel subagents. The main session reads and judges, one slice at a time.
- Save after every slice and update `scratch/ipc*/STATE.md`.
- **Model split:**
  - Fast = Sonnet 5.5 runs every script: mechanical checks, `dpd_lookup.py`, excerpt check, merge, id counts,
    the row conversion, cross-check candidates.
  - Pro only reads and judges: Fable 5.2 for the dense analysis (ipc read, DPD resolution, cross-check),
    Opus 5.5 for the key light pass.
  - Each phase runs in its own session, started from the restart prompt in STATE.md.
- Slice files hold data rows only: no header, no separator. Each ends with `Checklist applied:`.
- The owner deletes `scratch/ipc*` after reading.
- No changes to the guide or the scripts (`kamma/audit/scripts/`, `scripts/`). No new repo scripts.
  One-off shell or inline Python is used for the id numbering, the conversion and the cross-candidates.

## How we'll know it's done

- Both finals are in the guide format.
- `verify_rows.py` reports 0 failures on every slice and on both finals.
- `merge_audit.py` reports 0 skipped rows.
- An id grep shows every old ipc id (492) and every old ipc_key id (703) as `(old <id>)` in its final file,
  or listed in that file's dropped list.
- `grep -c "DPD pending"` = 0 in both finals.
- Every slice carries its `Checklist applied:` line.
- The cross-check result is recorded in STATE.md: candidates reviewed, conflicts fixed.
- `git status --short docs/` is empty.

## What's not included

- Fixing anything in `docs/` (ipc_ex defects are only noted).
- A full re-read of docs/ipc_key.
- Changing the guide or the scripts.
- Deleting the scratch folders.
