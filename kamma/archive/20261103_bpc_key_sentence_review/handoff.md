# STATE 2026-11-05 (latest): IPC APPLIED (78/78, docs/ipc_key, 14 files). verify_key.py + --dpd exit 0. NOT committed. Remaining: hand notes_bpc.md/notes_ipc.md to user, smoke gate, /kamma:3-review.

# STATE 2026-11-05 (latest): BPC APPLIED. NEXT SESSION = IPC.
- BPC: 97/98 items from approval_bpc.md applied to docs/bpc_key (14 files, 97 rows). verify_key.py exit 0; --dpd exit 0.
  NOT committed (user commits). Draft commit msg: "Apply BPC key sentence-review corrections (docs/bpc_key/): gender, case, person, roots".
- UPDATE: user confirmed - ujū/suhujū reverted; atthi example removed from bpc_key + bpc_ex class 2 and items 6-31 renumbered (done, verified). Hindi bpc_hi_key/bpc_hi_ex still contain it (not touched). Items (1) and (3) below are RESOLVED.
- OPEN for user: (1) [resolved] `atthi` held - user wrote "remove this example from class 2, renumber, same in docs/bpc_ex/". Conflicts with CLAUDE.md
  data-preservation + spec constraint; needs explicit yes (then: bpc_key 2_class item 5, bpc_ex 2_class matching item, renumber both, check docs/bpc refs).
  (2) Three interpreted items listed in plan.md Notes (bhāsitaṃ, aṅgehi/2, kāreyya/apaccakkhāya root format). (3) ujū/suhujū now IMPOSSIBLE by design.
  (4) Hand notes_bpc.md (UND/TRANSLATION lists) to user - not yet handed over.
- IPC next: user reviews/edits approval_ipc.md (78 items), confirms; then run `/kamma:2-do 20261103_bpc_key_sentence_review`.
  Apply method: scratchpad script is gone-able; recreate: read item, locate via temp/key_dpd_report.tsv line (REGENERATE report first, it is current for bpc but
  ipc lines are unchanged), assert old word/pos/grammar, split row on "|" (NOT " | " - rows with empty trailing root cell end "| |"), edit cells, write.
  Gotchas: root cell format is DPD style `√kar･7 \*e (do, make)` not bare `√kar`; causatives are pos `verb.caus` + grammar without "caus";
  check malformed targets (e.g. pos "nt") in the user-edited file before applying; verifier then --dpd report.
  Then notes_ipc.md to user, then Phase 5 end + smoke + /kamma:3-review.

# (older) NEXT SESSION: `/kamma:2-do 20261103_bpc_key_sentence_review` -> start Phase 5 (apply)
Precondition: the USER has edited and confirmed `approval_bpc.md` and `approval_ipc.md` (deleted rejected lines,
edited targets, optionally copied items in from `notes_*.md`). Do NOT apply anything until the user says they are confirmed.
Phase 5 steps:
1. Read both approval files as they are NOW (user's edits are authoritative). Items = lines starting `- ` .
   Each: `row_key` word | old pos | old grammar -> new pos | new grammar [| root: X] [| gloss: Y] - reason.
2. For each item locate the row in docs/<course>_key/<N>_class.md via row_key = course/file/section/item/word/occ
   (section main/extra, item number, nth occurrence of the word in that item). Edit ONLY the named cells in place
   (POS, Grammar, and Root/gloss only if given). Keep `<br>`/escapes verbatim. Never touch *_ex/, bpc_hi_key/, scripts/.
   Use temp/key_dpd_report.tsv (col line) only as a hint; lines may shift after edits, re-locate each time.
3. Verify: `git diff --word-diff docs/bpc_key docs/ipc_key` -> changed table rows per file = item count per file; only those cells change.
4. Re-run `uv run python scripts/verify_key.py --course all --dpd --report temp/key_dpd_report.tsv` (exit 0; no applied row_key is IMPOSSIBLE).
   Then smoke gate `uv run python scripts/verify_key.py` exit 0.
5. Hand the Undecided + Translation lists (notes_bpc.md / notes_ipc.md) to the user with counts. Tell user it is ready to commit (agent must not run git).
Notes: duplicate row_keys exist in the report (bhante etc., same row in two buckets) - none is CORRECT, ignore.
Original counts before user edits: bpc 96 items, ipc 78 items. (bpc 1-4 were RE-RUN with the strict prompt on 2026-11-05 and the files rebuilt; old parts kept as parts/bpc_[1-4]_class.OLD.tsv; result unchanged: same 1 CORRECT bhāsitaṃ, UNDECIDED reduced.) Lower-confidence caveat for bpc 1-4 no longer applies.

# Handoff — bpc/ipc key sentence review (10c)

## STATE 2026-11-05: Phases 1–4 DONE. approval_bpc.md (96), approval_ipc.md (78), notes_bpc.md, notes_ipc.md built; checklists merged and coverage-verified. WAITING for user to edit/confirm approval files, then Phase 5 (apply).

## Older state (2026-11-04)
- Phase 1 DONE. Phase 2 DONE and verified: `checklist_bpc.tsv` (68 rows: 17 CORRECT / 51 FP / 0 UND),
  `checklist_ipc.tsv` (132 rows: 24 CORRECT / 96 FP / 12 UND). Both with header, coverage `comm -3` = 0.
- Phase 3 (AMBIGUOUS) IN PROGRESS. Per-class verdicts live in `parts/<course>_<N>_class.tsv`
  (NO header, 11 cols: row_key bucket word pos grammar verdict new_pos new_grammar new_root new_gloss reason).
  Merge into `checklist_<course>.tsv` is NOT done yet (do it after all parts exist: append parts in
  numeric order, then full coverage check vs `temp/key_dpd_report.tsv`).
- Verified parts (comm 0 diffs, 11 fields): bpc 1–15 ALL DONE (13, 14 completed before the rate limit; re-verified 2026-11-05).
- ipc 16–19 verified DONE; ipc 20,21,22 launched 2026-11-05 (check parts/); 23–29 not started.
- Phases 4/5 not started. `docs/` untouched (`git status --short docs/` empty).

## Spec/plan drift already recorded
- Approval files contain ONLY CORRECT items; Undecided + TRANSLATION notes go to `notes_<course>.md`.
- Agents write per-class part files (no concurrent appends); I merge.

## How to run a class agent (reuse)
Packets exist in the session scratchpad `amb/<course>_<N>_class.md.tsv`; scratchpad is session-specific.
Regenerate if missing:
`mkdir -p <scratch>/amb && awk -F'\t' -v S=<scratch>/amb 'NR==1{h=$0;next} $16=="AMBIGUOUS"{n=split($3,p,"/"); f=S"/"$2"_"p[n]".tsv"; if(!(f in s)){print h > f; s[f]=1} print $0 >> f}' temp/key_dpd_report.tsv`
Spawn `Agent` with `subagent_type: general-purpose`, `model: "sonnet"` (explicit), ≤4 in parallel, one per
class file. Prompt (the stricter one): judge EVERY row individually; do not script verdicts or default to
CONFIRMED; CONFIRMED needs a mandatory short reason naming deciding evidence; CORRECT only when context
clearly demands it (new_pos, new_grammar, optional root/gloss, reason); UNDECIDED never guess; `TRANSLATION:`
prefix for translation doubts; write `parts/<course>_<N>_class.tsv` no header, 11 cols, one row per input
row, no tabs/newlines in fields; verify row_keys with comm; edit nothing under docs/; reply counts only.

## Quality notes
- bpc 1–4 were done with a weaker prompt (blank/boilerplate reasons on CONFIRMED rows; agent said it did
  not cross-check row_keys, but I verified coverage myself). A 12-row spot check found all tags right.
  Optional: re-run bpc 1–4 with the stricter prompt (bpc 1–4 gave 1 CORRECT + 6 UNDECIDED).
- bpc 5 CORRECT rows were spot-checked by me against sentences: sound. `kuṭivatthussa` dat→gen is the
  least certain; keep in approval list for user decision.
- bpc 15 Kaccānagotta rows (`taṃ` CORRECT, `yathābhūtaṃ` UNDECIDED) were judged from the agent's memory of
  the sutta (sentence column held only a title). Flag as lower confidence in the approval file.
- Verified since last edit: bpc 12 and 15 parts (0 diffs, 11 fields). Only bpc 13, 14 were still pending.
- Agents sometimes leave helper scripts in the scratchpad (e.g. `mk8.py`); harmless, not in repo.

## Remaining
1. Verify bpc 12–15 parts. 2. Run ipc 16–29 (≤4 parallel). 3. Merge parts → checklists; coverage check
(`comm -3` all report row_keys vs checklist row_keys, both courses; `cut -f1 | sort | uniq -d` empty).
4. Build `approval_*.md` (CORRECT only, per class, numeric order, format in spec §4) and `notes_*.md`
(UNDECIDED + TRANSLATION). Counts must match. 5. STOP, hand both approval files to user.
6. After user confirms: Phase 5 apply, re-run verifier, hand over notes lists.

## Files touched
- thread folder only: plan.md, spec.md, handoff.md, checklist_bpc.tsv, checklist_ipc.tsv, parts/*.tsv
- temp/key_dpd_report.tsv (git-ignored, regenerated)

## Known issues
- None blocking. Earlier hook rewriting model to haiku is fixed (sonnet pin worked).
