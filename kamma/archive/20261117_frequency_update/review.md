## Thread
- **ID:** 20261117_frequency_update
- **Objective:** Script that checks/updates every corpus frequency and DPD count in BPC/IPC, with year footnotes (GitHub #7).

## Files Changed
- `scripts/check_frequencies.py` — new checker/updater (read-only report; `--write` updates numbers, kita order/tables, years, renumbers footnotes)
- `docs/bpc/class_{2,3,4,5,6,8,9,10,14}/…`, `docs/ipc/class_21/8_imperf.md` — updated numbers, standard year footnotes
- `docs/ipc/class_28/1_kita_1.md`, `2_kita_less.md` — re-ranked sections (`tar` ↔ `*ana`), rebuilt POS/ranking tables and suffix lists, new footnotes
- `docs/ipc/class_22–24/…` — footnote ids only (renumbering)
- `kamma/audit/ipc-audit.md` — one-off remap of locations; resolved rows moved to `## Resolved by #7`
- `README.md`, `kamma/tech.md` — registry entry, "Frequency and DPD counts" section
- `tests/test_check_frequencies.py` — local (git-ignored) tests

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `tests/test_check_frequencies.py` | Year test monkeypatched `current_year` but only called `rewrite_years`; no test of `process()` or of `load_data` with a fixture DB, despite the plan's architecture decision | Count logic and year/exit paths were verified only against the live DB | Added `process()` tests (claim + year rewrite; missing year → error, exit 1) and a tiny sqlite + freq JSON test of `load_data` |
| 2 | minor | `scripts/check_frequencies.py` `update_pos_table` | With no table and a multi-line description, the table was inserted mid-paragraph; the guard strips tables, so it could not catch it | Latent (every section has a table now), but a future run could corrupt a section silently | Raise `ValueError` (abort) when the description is not one line; test added |
| 3 | nit | `check_frequencies.py` `KitaPlan.rows` | Unused field | Dead code | Removed |
| 4 | nit | `check_frequencies.py` `_corpus_values` | NFC applied to the probe only, not to the JSON keys | Asymmetric normalisation (harmless today: 0 non-NFC keys) | JSON keys normalised too |
| 5 | nit | `plan.md` execution notes | "NOTICED - NOT TOUCHING" bullet stale after phase 6 | Misleading handoff | Annotated as superseded |
| 6 | nit | `check_frequencies.py` `join_sections` | Used only by the tests | Minor dead code in product | Kept (spec'd round-trip test); noted |

CodeRabbit: 2 content findings (`dāru` labelled `m`, `nimitta` in the masc table in `2_kita_less.md`). Confirmed in DPD (both nt) but pre-existing, moved verbatim, and already tracked in `ipc-audit.md` (rows 327, 735). Out of scope.

## Fixes Applied
- Findings 1–5 above.

## Test Evidence
- `uv run python scripts/check_frequencies.py` (scope: all 67 claims + 45 kita sections + 12 year files against the real DB `v0.4.20261105`) → 127 OK, 0 CHANGED, 0 NOT FOUND, 0 REORDER, exit 0
- `uv run pytest tests/test_check_frequencies.py` (scope: the script's units + fixture process/load_data) → 14 passed
- ruff check/format, pyright, pyrefly `--min-severity warn` (scope: script) → clean
- `renumber_footnotes.py --dry-run` (scope: all courses) → ok; year lines: 15, all 2026
- Independent line-multiset diff of both kita pages vs HEAD (scope: every non-blank line) → only table/rank/list/intro-number lines and the new footnotes differ; suffix-list token sets identical
- `verify_rows.py` ipc → OK 1002 / FAIL 18, same 18 failures as baseline (line numbers masked); ipc-key and bpc-key outputs byte-identical to baselines
- Non-kita `docs/` diff read in full (word-diff) → numbers, specified footnote texts and ids only; `docs/generated/` clean

## Not Verified
- `--write` was not re-run in this review (it was run by the implementer; the read-only run shows it converged). The write/renumber/re-check path in `main()` has no automated test.
- Expected values were not recomputed independently of the script; agreement with the spec tables comes from the same definitions.
- The tests are git-ignored and stay local only.
- Pedagogical impact of large changes (ahaṃ 14232→1554, tvaṃ 16207→1290, KN tvā 9200→5600, all nt 17000→10000, kita `ta` 2014→1442) and bold "most common" markers in class 5 is for the owner to judge.

## Verdict
PASSED
- Review date: 2026-11-17
- Reviewer: Claude Opus 5.5 (fresh session, /kamma:3-review) + CodeRabbit
