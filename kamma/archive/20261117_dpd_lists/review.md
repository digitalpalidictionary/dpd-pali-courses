## Thread
- **ID:** 20261117_dpd_lists
- **Objective:** Re-runnable script that rebuilds the five DPD-derived BPC word lists from the local DPD DB (GitHub #12).

## Files Changed
- `scripts/update_dpd_lists.py` — new script (dry run by default, `--write`), pure builders + marker-based replacement
- `tests/test_update_dpd_lists.py` — 18 fixture tests (no DB)
- `docs/bpc/class_12/3_card.md` — L1 cardinals table (93 rows), L2 large-numbers table (17 rows)
- `docs/bpc/class_3/5_roots.md` — √bandh (70) and √bhū (243) lines
- `docs/bpc/class_14/4_ptp.md` — ptp list after `ptp - ` (804 words, Pāḷi order)
- `README.md` — registry entry under Content Cleanup & Maintenance

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | nit | `.gitignore:10` | `tests/` is gitignored, so `tests/test_update_dpd_lists.py` will not be committed | Regression tests live only on this machine; same as every other test in the repo (`git ls-files tests` is empty) | None in this thread — project-wide convention; owner's call |
| 2 | nit | `scripts/update_dpd_lists.py:203` | `_list_text` re-implements the list-location logic of `replace_after_marker` | Two copies to keep in sync if a kind changes; safe today because it is only called after a successful replace | Optional: have `replace_after_marker` return the old list span |
| 3 | nit | `scripts/update_dpd_lists.py:129,140,143` | `assert isinstance(...)` used for type narrowing of `new` | Stripped under `python -O`; harmless for this CLI | Optional |
| 4 | nit | `spec.md` (L1 Expected) | Spec lists 17 as an expected gap, but DPD `sattarasa 1` has `meaning_1` "seventeen (17)" and row 17 is present | Spec text only; output follows the rules | None (spec is archived as-is) |

No blocking, major or minor findings.

## Fixes Applied
- None

## Test Evidence
- `uv run pytest tests/test_update_dpd_lists.py -q` (scope: this script's pure functions, fixture data) → 18 passed
- `uv run ruff check` / `ruff format --check` (scope: both new files) → pass
- `uv run pyright` (both new files) → 0 errors, 0 warnings
- `uv run --with pyrefly pyrefly check --min-severity warn` (both new files) → 0 diagnostics
- `uv run python scripts/update_dpd_lists.py` (scope: all five lists against real DB v0.4.20261105) → all "up to date", exit 0 (idempotence)
- Independent count/order check on the written docs (all five lists, full data): L1 93 rows, L2 17 rows, √bandh 70 and √bhū 243 in Pāḷi order, ptp 804 words = identical set to HEAD list, in Pāḷi order
- `git diff docs/` read in full: changes are confined to the five lists, plus the owner's own footnote edit in `4_ptp.md`
- Spot-checks in DB: `te 3` ("three (3)", stem `!*`), `sate` ("one hundred (100)", stem `!sat`), `bā` ("two (2)") — included correctly per the irregular/regular rules
- `coderabbit review --agent --type uncommitted --base main` (scope: tracked files only — README + 3 docs; the untracked script and the ignored test file were NOT reviewed) → 0 findings

## Not Verified
- CodeRabbit did not see `scripts/update_dpd_lists.py` or the test file (untracked/ignored); the script was reviewed by this agent only.
- `4_ptp.md` vs HEAD also drops the footnote sentence "This list is meant to show the vast number of ptp in the Canon. Don’t worry if you can’t read the end of it." The spec attributes this to the owner's uncommitted footnote edit, not the script; the owner should confirm that the removal is intentional before committing (data-preservation rule).
- The irregular-case regex and the superscript scan were checked against the current DPD data only (an assumption the spec states).
- Error paths (missing DB, marker errors in the real files) were exercised by unit tests only, not end to end.

## Verdict
PASSED
- Review date: 2026-11-17
- Reviewer: Claude Opus 5.5 (fresh session after /clear, Claude Code)
