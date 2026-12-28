## Thread
- **ID:** 20261103_bpc_key_sentence_review
- **Objective:** Sentence-level review of every flagged row in docs/bpc_key and docs/ipc_key; apply only user-approved corrections.

## Files Changed
- `docs/bpc_key/2–15_class.md` (14 files) — tag corrections (commit 51ac6af); `atthi` example removed from class 2
- `docs/bpc_ex/2_class.md` — same `atthi` example removed, items renumbered (user-confirmed)
- `docs/ipc_key/16–29_class.md` (14 files) — 78 tag corrections (commit 59c86c7)
- Thread folder: checklists, approval/notes files, parts/, plan/spec updates (untracked `kamma/threads/`)

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `plan.md` Phase 5 | Three checkboxes left unticked though the work was done/dropped | Stale plan state | Ticked/annotated during review |
| 2 | nit | `docs/ipc_key/27_class.md` `satī` (extra/4) | Applied as `masc.loc.sg (loc abs)`; verifier now reports IMPOSSIBLE (DPD lacks that reading) | Known, user-approved | None; noted |
| 3 | nit | `docs/bpc_hi_key/`, `docs/bpc_hi_ex/` | Hindi copies still contain `atthi` item and old tags | Out of scope per spec | Mirror in a later thread |

## Fixes Applied
- Plan checkboxes updated (finding 1). No content changes.

## Test Evidence
- `uv run python scripts/verify_key.py` (scope: whole project, both courses) → exit 0
- `uv run python scripts/verify_key.py --course all --dpd --report <scratch>` (scope: all rows, local DPD) → exit 0
- Approval vs checklist counts: ipc 78 items = 78 CORRECT; bpc 98 items vs 96 CORRECT (+2 user-added from notes, per plan Notes)
- `git diff` of commits: ipc 78 table rows changed = 78 items; bpc 105 removed table rows = tag edits + deleted `atthi` rows
- Checklist coverage `comm -3` vs current report: 62 diffs, all explained by class-2 renumbering (28) and rows that moved buckets after fixes (rest); not a coverage gap

## Not Verified
- Each individual edit was not re-read against its sentence; relied on user-approved lists + apply-script assertions (old values asserted) + verifier
- Original coverage `comm` (pre-apply report) not re-run; pre-apply report no longer exists
- CodeRabbit not run (docs-only data change, no code)

## Verdict
PASSED
- Review date: 2026-11-05
- Reviewer: Claude Sonnet 5.5 (fresh session)
