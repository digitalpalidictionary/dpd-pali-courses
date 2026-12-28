# Spec: BPC + IPC key sentence-level review (stage 10c)

Thread dir keeps its original name `20261103_bpc_key_sentence_review` (referenced by the archived
thread `kamma/archive/20261103_verify_bpc_key/`). Scope now covers both BPC and IPC keys.
Sources: `temp/bpc_key_review.md` §10c; hand-off in `kamma/archive/20261103_verify_bpc_key/spec.md`
§"Hand-off to thread 10c". No GitHub issue.

## Overview
`scripts/verify_key.py --dpd` (thread 10a/10b, done, commit ce99ea0) checks every POS/Grammar tag
in `docs/bpc_key/` and `docs/ipc_key/` against DPD. Four buckets of rows remain that DPD cannot
settle alone:
- **IMPOSSIBLE** — tag not among the DPD readings for the form (likely real errors, e.g.
  `ipc/16_class.md/main/4/aṅgāni/1` tagged `nt.instr.pl`).
- **NOT-FOUND** — form not in DPD.
- **ROOT-MISMATCH** — key root differs from the DPD root.
- **AMBIGUOUS** — tag valid, but the form allows other readings (gen/dat, nom/acc/voc,
  nom.pl/abl.sg, loc.sg/acc.pl, aor person…); only sentence context decides.

This thread gives every row a verdict against its sentence and translation, produces Markdown
approval files for the user to edit, stops, and after the user confirms applies exactly the
corrections left in those files.

## Input (verified 2026-11-04)
- Report: `temp/key_dpd_report.tsv` (git-ignored). Regenerate with
  `uv run python scripts/verify_key.py --course all --dpd --report temp/key_dpd_report.tsv`
  (exit 0; DB default `/Users/deva/Documents/dpd-db/dpd.db`). Deterministic: a regenerated copy
  was byte-identical to the existing file.
- Columns: `row_key course file line section item occ word pos grammar root gloss sentence
  translation check bucket dpd_readings`. `row_key` = `course/file/section/item/word/occ`; it does
  not contain the tag, so it stays stable when a tag is corrected. Always key by `row_key`, never
  `line`.
- Counts:

  | bucket | bpc | ipc |
  |---|---|---|
  | IMPOSSIBLE | 32 | 107 |
  | NOT-FOUND | 12 | 21 |
  | ROOT-MISMATCH | 24 | 4 |
  | AMBIGUOUS | 2084 | 2330 |

  AMBIGUOUS per class file ranges from 4 (bpc 1) to 228 (ipc 23); 29 class files in total
  (`docs/bpc_key/1–15_class.md`, `docs/ipc_key/16–29_class.md`).
- AMBIGUOUS composition (measured): ≈424 rows differ only in gender; the rest are genuine
  case/number/person syncretisms — most common acc.sg vs nom.sg(/voc) ≈1,000, gen vs dat ≈380,
  nom.pl vs abl/instr.sg ≈250, loc.sg vs acc.pl ≈160. No large trivially-safe subset exists, so
  sampling would skip whole error classes.
- Size: AMBIGUOUS row data ≈650 KB plus ≈210 KB unique sentence/translation text (≈300k tokens) —
  a full review split by class is feasible.

## What it should do
1. Review all four buckets for both courses: small buckets first (IMPOSSIBLE, NOT-FOUND,
   ROOT-MISMATCH — 200 rows, highest error yield), then AMBIGUOUS one class file at a time.
2. For each row decide from: the Pāli sentence, the English translation, the row's gloss, and the
   DPD readings. Verdicts:
   - `CONFIRMED` — key tag fits context (AMBIGUOUS only; reason optional).
   - `CORRECT` — key is wrong; give new POS/Grammar (and Root/gloss only if that row needs it) and
     a one-line reason.
   - `FALSE-POSITIVE` — IMPOSSIBLE/NOT-FOUND/ROOT-MISMATCH where the key is right and DPD or the
     verifier's matching is the gap; one-line reason.
   - `UNDECIDED` — context does not settle it; one-line reason.
   A suspected translation error is noted in the reason prefixed `TRANSLATION:` (report only,
   never fixed).
3. Full verdict record (for coverage): `checklist_bpc.tsv` and `checklist_ipc.tsv` in the thread
   folder (UTF-8 TSV, header row). Columns: `row_key bucket word pos grammar verdict new_pos
   new_grammar new_root new_gloss reason`.
4. Approval files: `approval_bpc.md` and `approval_ipc.md` in the thread folder, grouped by class
   file in numeric order (`## bpc 4_class.md`). One list item per CORRECT row:
   `` - `<row_key>` <word> | <pos> | <grammar> → <new_pos> | <new_grammar> [| root: X] [| gloss: Y] — <reason> ``
   The approval files contain ONLY CORRECT items (what will change) — nothing the user does not need
   to decide on. Undecided rows and Translation notes go to a separate read-only info file
   `notes_bpc.md` / `notes_ipc.md` (same class grouping), not into the approval files. (Changed
   2026-11-04 at user request: review only things that will change.)
5. **STOP.** The agent hands both approval files to the user and does nothing else.
6. The user edits the files: deletes rejected CORRECT items, may edit target values, may add an item
   (copied from the notes file) with values. Then the user confirms.
7. The agent applies every item remaining in the approval files, exactly as written, as in-place
   cell edits on that row only. The notes files are never applied.

## Decisions
- D1 Coverage: review every row (≈4,600), not a sample — the measured mix shows no safe subset.
- D2 Location: checklists and approval files live in the thread folder (archived with it at
  finalize). `tests/review/` (the review's suggestion) does not exist, and checklists are not tests.
- D3 Gloss edits only as an explicit `gloss:` part of a CORRECT item (e.g. gen→dat "of"→"for").
- D4 Model: Sonnet throughout. The thread is executed on Sonnet; verdict sub-agents are pinned
  `model: "sonnet"` explicitly. The user's edit of the approval files is the final authority. No
  model split.
- No new scripts: packets and coverage checks use awk/comm; fixes are applied with manual edits.

## Assumptions & uncertainties
- Verified: report counts, columns, determinism, `row_key` stability; `tests/review/` absent;
  `docs/bpc_key/` and `docs/ipc_key/` share the row format; verifier exits 0 on current tree.
- Assumed: the DPD readings in the report are complete enough to judge; where context needs a
  reading DPD lacks, the verdict is `UNDECIDED`, not a guess.
- Assumed: a tag correction never changes `row_key`, but it can move a row to another bucket —
  caught by the closing re-run.
- Unknown: the real error rate in AMBIGUOUS, so the number of edits can't be estimated.
- Concurrent thread `20261104_ipc_c10_hygiene` edits `docs/ipc/` only — no overlap.
- Hindi `docs/bpc_hi_key/` copies the English key; corrections may need mirroring later (out of
  scope).

## Constraints
- Data preservation: in-place cell edits only; never delete rows, Pāli, or translations.
- Only `docs/bpc_key/*.md`, `docs/ipc_key/*.md` and the thread's own files may change — not
  `*_ex/`, `bpc_hi_key/`, or `scripts/verify_key.py`.
- Clean Markdown: keep existing `<br>` and escapes verbatim; no new HTML.
- Nothing in `docs/` changes before the user confirms the edited approval files.
- Delegation must pin the model by name (project memory).
- `uv run python scripts/verify_key.py` must exit 0 before any commit touching the keys
  (CLAUDE.md).

## How we'll know it's done
- Every `row_key` in the report (all four buckets, both courses) has exactly one checklist row
  (`comm -3` of sorted row_key lists is empty).
- Every CORRECT item remaining in the approval files is applied; the number of changed table rows in
  `git diff` equals the number of remaining items, and no other cells change.
- Final re-run: verifier exits 0; every remaining IMPOSSIBLE/NOT-FOUND/ROOT-MISMATCH row is one
  the user did not approve for change.
- Undecided rows and Translation notes are handed to the user as lists; none dropped silently.

## What's not included
- Verifier changes or new tooling.
- Word-coverage warnings (bpc 465 / ipc 63): the archived review deferred them to 10c, but a sample
  shows compound/sandhi/reference noise — separate thread if wanted.
- SKIPPED rows (multi-alternative Grammar cells with `<br>` / ` or `).
- Fixing translations; mirroring to the Hindi key.

## Process change for future re-runs (user decision 2026-11-05)
The user wants to see **errors only**. Rows where several readings fit the context, the context is not
decisive, or the translation sheds no light are valid as they stand and must not be surfaced.
For a repeat of this review:
- Verdicts: `CONFIRMED` (key tag is a valid reading, including ambiguous cases — leave as is) and
  `CORRECT` (definite error). Drop `UNDECIDED`; `FALSE-POSITIVE` stays for the three small buckets.
- No `notes_*.md` files and no hand-over of Undecided lists. A `TRANSLATION:` note is raised only for a
  clearly wrong translation, and goes into the approval file as an error to decide, not a separate list.
- The approval file remains the only thing the user reviews. Sub-agent prompts must say: when in doubt,
  CONFIRMED, not UNDECIDED.
Observed in the first run: 190 UNDECIDED rows (bpc 62 / ipc 128) were produced; the user used almost none of them.
