## Thread
- **ID:** 20261113_bpc_reaudit
- **Objective:** Re-audit docs/bpc and docs/bpc_key to `kamma/audit/audit-guide.md`, re-checking every old row and carrying over the owner's decisions.

## Files Changed
- `kamma/audit/bpc-audit.md` — rewritten in guide format by `merge_audit.py` (383 rows)
- `kamma/audit/bpc-key-audit.md` — rewritten in guide format by `merge_audit.py` (484 rows)
- `kamma/audit/scratch/bpc*/` (gitignored) — slices, STATE.md, script outputs; kept for the owner
- Not this thread: `kamma/audit/audit-guide.md` (2-line `owner-decisions.md` note, modified before the thread; left alone)

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `bpc-key-audit.md:307` (`scratch/bpc-key/k04.md:19`) | Suggested translation for `okiranti` ("Flowers scatter down on the body…") is the wording `bpc-audit.md` (class_5/5_trans.md:17, old D19) rejects as intransitive | The two audits give conflicting fixes for the same DN 16 sentence | Key row now points to the lesson-audit translation ("Flowers cover the body of the Tathāgata.") and gives the gloss "strew; scatter on" (DPD sense). Found by CodeRabbit |
| 2 | minor | `bpc-audit.md` (`scratch/bpc/s09.md:6`), class_13/3_pass_verb.md:56 | Row filed under A, but its only remaining problem is a missing space after a semicolon (DPD supports the example) | Inflates category A; Phase 5 had already moved the matching class_8 row out of A | Moved to D |
| 3 | nit | `bpc-key-audit.md:62,76` | Old key row 5.1 dropped by extending the owner's bpc A13 rejection to the key; the spec scopes the rejections to bpc-audit only | Beyond spec, but disclosed and flagged for owner confirmation | None; owner confirms |
| 4 | nit | `spec.md` Overview | Spec says docs/bpc has 105 files; it has 106 (head.md states 106 correctly) | Spec inaccuracy only | None |

CodeRabbit also flagged `tassa me` (key rows 9_class.md:463 vs 11_class.md:515) as conflicting. Rejected: both rows make `tassa` agree with `me`, which the key tags dat in class 9 and gen in class 11.

## Fixes Applied
- Findings 1 and 2: slice files edited, both finals re-merged (0 skipped rows); diff against the previous finals shows only these two rows and the summary counts (bpc A 56→55, D 89→90).

## Test Evidence
- `verify_rows.py docs/bpc kamma/audit/bpc-audit.md` and `… scratch/bpc/s*.md` (scope: every row, final + all slices) → OK 421, FAIL 0
- `verify_rows.py docs/bpc_key kamma/audit/bpc-key-audit.md` and `… scratch/bpc-key/k*.md` (scope: every row, final + all slices) → OK 488, FAIL 0
- Rejected ids: `grep -nw` of the 15 ids in bpc-audit.md (scope: whole file, any form, not only `(old X)`) → only the rejected-list line 69
- Owner text: script compare (all 36 A-ids' Suggested cells) plus manual compare of all B, C and gloss rows vs `old-audit.md` lines 1–140 → verbatim; `Owner:` count 71
- Accounting loops re-run against the **final** files (not the slices): 83 old bpc D–H ids, 68 owner ids/gloss items, 369 old key ids → no MISSING
- Slice vs final row counts 383/383 and 484/484; no header rows in slices; every slice ends with `Checklist applied:`; `DPD pending` / `EXCERPT-RESULT-PENDING` 0 in both finals; `git status` shows `docs/` untouched
- Content spot-check against source + `dpd_lookup.py`: 4 bpc A rows (anagāriya, vokkamma, vidita, gamma) and 4 key rows (gaha, māna, vīsatigaṇa, paggaṇhāhi) → claims hold
- CodeRabbit `--type uncommitted` (scope: the three modified audit files) → 2 minor, 1 valid (fixed)

## Not Verified
- Content correctness of rows was spot-checked on 8 of 867 rows (~1%); the rest rests on the reader's judgement and the single DPD lookup round.
- Old-audit owner rows: the A-ids were compared by script; B/C/gloss were compared by eye (all 32 rows).
- Rows marked `verify against the DPD inflection table` / `DPD lookup` remain open by design (stated in each head).
- No Python changed, so no ruff/pyright/pytest run. Rendered site/PDF not built.

## Verdict
PASSED
- Review date: 2026-11-13
- Reviewer: Claude Opus 5.5 (fresh session, no implementation context)
