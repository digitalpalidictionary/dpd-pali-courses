## Thread
- **ID:** 20261113_ipc_reaudit
- **Objective:** Re-audit docs/ipc in full and give docs/ipc_key a light pass to `kamma/audit/audit-guide.md`, re-checking every old row through one DPD round.

## Files Changed
- `kamma/audit/ipc-audit.md` — rewritten in guide format by `merge_audit.py` (597 rows; 415 old ids carried, 77 dropped with reasons)
- `kamma/audit/ipc-key-audit.md` — rewritten in guide format by `merge_audit.py` (703 rows; all 703 old ids carried)
- `kamma/audit/scratch/ipc*/` (gitignored) — slices, STATE.md, script outputs; kept for the owner
- Not this thread: `docs/bpc/**`, `docs/bpc_ex/5_class.md`, `docs/bpc_key/5_class.md`, `kamma/audit/bpc-audit.md` (dirty from another session; not touched)

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `ipc-audit.md:419` (`scratch/ipc/p11-cross.md:2`), mid line 72 | Suggested "One fixed gloss per word" for a list that includes words with distinct senses (`āsava` "effluent" vs "extract" in `madhvāsava`; `vyākaraṇa`) | Applying it literally would merge separate senses into one wrong gloss. Found by CodeRabbit | Now "one fixed gloss per sense, not per word", with the two examples; mid owner-decision line says "per sense" |
| 2 | nit | `ipc-audit.md:173` (`scratch/ipc/mid.md`) | "Fresh findings dropped … do not raise again" listed `gahe + tabba`, but old B51 on that form was restored by the cross-check (line 318) | The two parts of the file contradicted each other | Removed `gahe + tabba` from the dropped list |
| 3 | nit | e.g. `ipc-audit.md` A rows `class_28/2_kita_less.md:55, 107, 466, 480`, `class_22/4_irreg_base.md:28…60` | Some A rows keep locations whose items DPD confirmed ("the other three agree with DPD") | Adds lines to the editor's list where there is nothing to change; the row text says so | None; left as is |

CodeRabbit also flagged the summary delimiter rows in both finals as short by one cell. Rejected: the header, delimiter and first data row each have 14 cells (ipc) and 18 cells (key).

## Fixes Applied
- Findings 1 and 2: edited `scratch/ipc/p11-cross.md` and `scratch/ipc/mid.md`, then re-merged `ipc-audit.md` (0 skipped). A diff against the previous final shows only lines 72, 173 and 419 changed.

## Test Evidence
- `verify_rows.py docs/ipc` on the final and on all `p*.md` (scope: every row, after the fix) → OK 1037, FAIL 0
- `verify_rows.py docs/ipc_key` on the final and on all `k*.md` (scope: every row) → OK 813, FAIL 0
- Fresh re-merge of both `merge.toml` into the scratchpad, before the fix (scope: whole files) → byte-identical to both finals, so the finals match the current slices; 0 skipped rows
- Id loop against the **finals** (scope: all 492 + 703 old ids; `(old id)` or `- id —`) → 0 missing; no id both carried and dropped; ipc 415 carried + 77 dropped = 492
- Slice vs final rows 597/597 and 703/703; `DPD pending` / `EXCERPT-RESULT-PENDING` 0 in both finals; every slice ends with `Checklist applied:`; no header rows in slices
- `git status --short docs/ipc docs/ipc_key docs/ipc_ex` → empty; last commit touching them 2026-11-05
- Content spot-check against source + `dpd_lookup.py`: 8 key rows (settha, ajeḷaka, khandha, sammādiṭṭhisamādāna, dūre, sukhaṃ, rūpiya, mahabbhaya) and 8 ipc A rows (mahesī, saṅgha, pavagga, bhūmaṭṭha, palehiti, ādāna, sikkhita, nighaṇḍu) → all claims hold
- CodeRabbit `--type uncommitted --base main` (scope: all 11 dirty files, including other sessions' bpc files) → 3 minor; 1 valid (fixed), 2 false positives

## Not Verified
- Row content was spot-checked on 16 of 1 300 rows (~1.2%). The rest rests on the readers' judgement and the single DPD round.
- The key's DPD round kept all 68 pending rows; the ipc round dropped 123 of 217. The 8 sampled key rows were sound, but the gap was not looked into further.
- Spec criterion "`git status --short docs/` is empty" is not literally met: the dirty `docs/bpc*` files belong to another session. `docs/ipc*` is clean.
- Rows marked `verify` / `DPD lookup` stay open by design (stated in each head). The handoff's note on BPC row A20 (`√ādā`) is carried in the ipc mid and is out of scope here.
- No Python changed, so no ruff/pyright/pytest. Rendered site/PDF not built.

## Verdict
PASSED
- Review date: 2026-11-13
- Reviewer: Claude Opus 5.5 (fresh session after /clear, no implementation context)
