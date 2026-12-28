# Plan: BPC + IPC key sentence-level review (10c)

Read `spec.md` first. Run on Sonnet. Sub-agents: `model: "sonnet"`, always explicit.

## Architecture Decisions
- Process thread, not code. No new scripts: awk/comm for packets and coverage, manual Edit for
  applying fixes. The 10b TSV is the only input.
- Two artefacts: TSV checklists (complete, one verdict per row → coverage) and MD approval files
  (only CORRECT/UNDECIDED/translation notes, built for the user to edit by deleting lines).
- One hard stop, after both approval files exist. Nothing in `docs/` changes before the user
  confirms.
- Rows are keyed by `row_key`, never line numbers (lines shift after edits).

## Phase 1 — Intake
- [x] Regenerate the report:
  `uv run python scripts/verify_key.py --course all --dpd --report temp/key_dpd_report.tsv`
  → verify: exit 0; bucket counts match spec (bpc IMP/NF/RM/AMB 32/12/24/2084, ipc
  107/21/4/2330). If they differ, record the new counts in Notes and continue.

## Phase 2 — Small buckets (IMPOSSIBLE, NOT-FOUND, ROOT-MISMATCH; 200 rows)
- [x] One `model: "sonnet"` sub-agent per course. Prompt: the filtered TSV rows
  (`awk -F'\t' 'NR>1 && $2=="<course>" && $16!="AMBIGUOUS"' temp/key_dpd_report.tsv`), the verdict
  definitions and checklist column spec from spec.md. Output: rows written to
  `kamma/threads/20261103_bpc_key_sentence_review/checklist_<course>.tsv` (header row first).
  → verify: `comm -3` of sorted checklist row_keys vs report row_keys for these buckets is empty;
  every verdict ∈ {CORRECT, FALSE-POSITIVE, UNDECIDED}; every CORRECT has new_pos and new_grammar.

## Phase 3 — AMBIGUOUS, class by class (29 class files)
- [x] For each class file, one `model: "sonnet"` sub-agent (≤4 in parallel) with that class's
  AMBIGUOUS rows (bpc 1+2 share one agent). Drift: to avoid concurrent appends, each agent writes
  `parts/<course>_<N>_class.tsv` (no header) in the thread folder; the agent-less merge into
  `checklist_<course>.tsv` is done by me after each batch.
  → verify after each batch: rows added for the class = report AMBIGUOUS count for that class;
  no duplicate row_keys (`cut -f1 checklist_<course>.tsv | sort | uniq -d` empty).
- [x] Full coverage check.
  → verify: `comm -3` of sorted report row_keys vs checklist row_keys (both courses) is empty.

## Phase 4 — Approval files, then STOP
- [x] Build `approval_bpc.md` / `approval_ipc.md` in the thread folder from the checklists
  (format: spec "What it should do" §4), classes in numeric order. Approval files hold CORRECT
  items only. Build `notes_bpc.md` / `notes_ipc.md` (Undecided + Translation notes) separately.
  → verify: count of approval list items = count of CORRECT rows in the checklist; every UNDECIDED
  row and every `TRANSLATION:` note is present in the notes files.
- [x] Present both file paths and counts to the user. **STOP. Do not edit `docs/`.**
  → verify: `git status --short docs/` is empty.

## Phase 5 — Apply (only after the user confirms the edited approval files)
Split by course (user decision 2026-11-05): BPC applied this session, IPC in the next session.
- [x] BPC: 97 of 98 approved items applied to `docs/bpc_key/` (1 held: `atthi`, see Notes). 97 table rows
  changed, all in 14 files; `verify_key.py` exit 0; `--dpd` exit 0.
- [x] IPC: 78 of 78 approved items applied to `docs/ipc_key/` (14 files, 78 rows); `verify_key.py` exit 0; `--dpd` exit 0.
- [x] (done via the BPC/IPC apply items above) For each remaining CORRECT item, locate the row (file + section + item + word + occ from
  row_key) and edit only the named cells in place.
  → verify: changed table rows per file in `git diff --word-diff docs/bpc_key docs/ipc_key` =
  number of items for that file; only POS/Grammar/Root/gloss cells change.
- [x] (done per course) Re-run `uv run python scripts/verify_key.py --course all --dpd --report temp/key_dpd_report.tsv`.
  → verify: exit 0; no applied row_key appears as IMPOSSIBLE; every remaining
  IMPOSSIBLE/NOT-FOUND/ROOT-MISMATCH row was not approved for change.
- [x] (dropped 2026-11-05, see Notes) Hand the Undecided and Translation-note lists to the user.
  → verify: listed with counts in the final message.

## Notes (fill during execution)
- Bucket counts: match spec exactly (bpc 32/12/24/2084, ipc 107/21/4/2330); verifier exit 0.
- Checklist (final): bpc 2152 rows = 1943 CONFIRMED / 96 CORRECT / 51 FP / 62 UND (+2 TRANSLATION notes); ipc 2462 rows = 2160 CONFIRMED / 78 CORRECT / 96 FP / 128 UND (+1 TRANSLATION note).
- BPC apply (2026-11-05): user edited approval_bpc.md (98 items: added 2 from notes, edited several). Deviations, all flagged to user:
  held `bpc/2_class.md/main/5/atthi/1` (user asked to delete the example + renumber in bpc_key and bpc_ex; conflicts with CLAUDE.md data-preservation and spec constraint "no *_ex/" — needs explicit confirmation);
  `bhāsitaṃ` target "nt | nt.acc.sg" read as noun | nt.acc.sg; `aṅgehi/2` (no arrow) read as noun | nt.instr.pl;
  `kāreyya` written as verb.caus | opt.3rd.sg with root `√kar･7 \*e (do, make)` (repo convention, as kāretabbā) instead of "verb | opt.caus.3rd.sg | √kar";
  `apaccakkhāya` root written `√khā･1 a (tell, announce)` (as paccakkhānaṃ). `ujū`/`suhujū` (→ nom.sg) now report IMPOSSIBLE because DPD has only plural readings (approved).
  Method: throwaway scratchpad script (reads HEAD, edits only named cells, asserts old values); first run dropped a trailing `|` on 9 rows, caught by verifier, rebuilt from HEAD.
- Follow-up 2026-11-05 (user-confirmed): `ujū`/`suhujū` reverted to masc.nom.pl (BPC applied = 95 tag edits + 1 deletion); `atthi` example (DN22.5, main item 5) DELETED from docs/bpc_key/2_class.md and docs/bpc_ex/2_class.md, main items 6-31 renumbered 5-30 (extras unchanged). Hindi copies docs/bpc_hi_key/ and docs/bpc_hi_ex/ NOT changed (out of scope; still contain the item). Final bpc buckets: IMP 17 / NF 12 / RM 22 / AMB 2086; verify_key.py and --dpd exit 0.
- Duplicate row_keys (16 bpc, 4 ipc) exist in the report itself (same row in two buckets, e.g. bhante); none is CORRECT.
- IPC apply (2026-11-05): all 78 items applied from HEAD via scratchpad script (asserts old word/pos/grammar, edits only named cells). Deviation: `ipc/27_class.md/extra/4/satī/1` target text contained explanatory words (`with metrically lengthened ī`) in the grammar slot; applied as `masc.loc.sg (loc abs)` (kept the old `(loc abs)` marker). It now reports IMPOSSIBLE (DPD has no masc.loc.sg reading for satī) — approved by user, left as is. IPC buckets after apply: IMP 83 / NF 21 / RM 4 / AMB 2346.
- Process change for re-runs (2026-11-05): errors only — no UNDECIDED verdict, no notes files; see spec.md "Process change for future re-runs". The "hand Undecided and Translation lists" step is dropped; the user took what they needed from notes_*.md.
