## Thread
- **ID:** 20261126_dpd_example_match
- **Objective:** DPD checks find DPD's own example sentences (owner rule: a DPD example quoting the key sentence keeps the key's reading unless there is a real grammatical error); re-evaluate and apply approved verdicts.

## Files Changed
- `scripts/verify_key.py` — twin matcher (`norm`, `strip_item_marks`, `example_coverage`, `example_matches`), `DpdDb.example_headwords`, `example_conflict`, EXAMPLE-CONFLICT bucket
- `kamma/audit/scripts/sbs_sync.py` — matcher (primary copy); `check_key` POS suffix when the DPD example quotes the sentence
- `kamma/audit/scripts/dpd_lookup.py` — argparse, `--sentence` marks `EXAMPLE` headwords
- `README.md`, `kamma/tech.md`, `kamma/audit/audit-guide.md` — bucket, flag, owner rule
- `docs/bpc_key/{5,8,9,10,11,12,13}`, `docs/ipc_key/{17,20,22,23,24}` — 21 approved lines; `docs/bpc_key/11` + `docs/bpc_ex/11` — SNP8 moved to Extra 7, main renumbered 1–25
- `kamma/audit/bpc-key-audit.md`, `ipc-key-audit.md` — 22 resolved rows removed; move procedure + `Item moves` log
- dpd.db SBS (outside repo): 1359→1364 class move + translation, 6 class-9 MN27 translations, 7 SNP8 rows `class_extra=extra`

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `kamma/audit/bpc-key-audit.md:133` | Mettā move status still said "SBS `class_extra` pending 6.3" | SBS was already applied (DB shows all 7 `extra`); CodeRabbit misread it as undone work | Status → `applied (uncommitted; SBS class_extra set 2026-11-26)` |
| 2 | minor | `README.md:205` | `dpd_lookup` entry said "≥85 %" | Constant is 0.80 since task 4.0 | → "≥80 %" |
| 3 | minor | `handoff.md` | State said "Blocked on 6.3" | Stale; 6.3 and Phase 7 are done | State updated |
| 4 | nit | `scripts/verify_key.py` `VERB_POS` | Includes `cs`, not in the 1.1 tense list | `cs` is a real DPD pos (28 rows); harmless, undocumented deviation | None needed |

## Fixes Applied
- Findings 1–3 fixed (text only). Finding 4 left as is.

## Test Evidence
- `uv run pytest tests/test_sbs_sync.py tests/test_dpd_lookup.py tests/test_verify_key.py` (scope: the three affected test files) → 98 passed
- ruff check, ruff format --check, pyright (scope: the 3 scripts) → clean; pyrefly `--search-path kamma/audit/scripts` → 0 diagnostics
- `uv run python scripts/verify_key.py` (scope: structural layer, bpc + ipc) → exit 0
- `verify_key.py --course all --dpd --report temp/review_dpd_report.tsv` (scope: all eligible rows, real DB) → 149 EXAMPLE-CONFLICT (145 in 1.7 at 0.85; rise expected from 0.80 + mark stripping); no `bpc/9_class.md/main/5/kallaṃ` EXAMPLE line
- `dpd_lookup.py kallaṃ --sentence <SN22.59>` → only `kallaṃ | ind` marked; no-flag output diffed against HEAD's script for `kallaṃ dhammaṃ` → identical
- Twin check: `norm` and `ITEM_MARK_RE`…`example_matches` diffed between both copies → identical
- `docs/` diff read line by line against the Phase 5 approved table (incl. b2 `ādittacelo` partial keep) → matches; class-11 key/ex line counts unchanged (723/614), sorted lines equal modulo item numbers
- Audit diff → only the 22 approved removals + 6.0 additions; `verify_rows.py` bpc → OK 27 / FAIL 250 (= 296 − 19 removed; FAILs are pre-existing line drift)
- SBS: sqlite read-only queries → 7 SNP8 rows `extra`; 1364 class 9 MN27 new translation; old text only in 48913 (class 1); backup file present
- CodeRabbit `--type uncommitted` → 1 finding (= finding 1)

## Not Verified
- Pāli judgments in Phase 3/5 (owner-approved; not re-judged).
- Plain pyrefly (no search path) still reports `missing-import` for `from sbs_sync import …` in `dpd_lookup.py`; owner decided not to add a config.
- SBS row 48913 (class 1) keeps the old MN27 translation; not checked against the class-1 key.
- Twin unit tests were not cross-checked for distinct failure reasons; only that they pass.
- `docs/generated/vocab/` has 23 exporter-changed files that appeared after task 7.1 (e.g. `ajjhāvasanta 1` from the SBS move). They are not this thread's and must stay out of both commits.

## Verdict
PASSED
- Review date: 2026-11-26
- Reviewer: Claude Opus 5.5 (fresh session, Claude Code)
