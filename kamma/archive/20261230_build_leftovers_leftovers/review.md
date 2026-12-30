## Thread
- **ID:** 20261230_build_leftovers_leftovers
- **Objective:** settle what was left of `20261230_build_leftovers` (ref #14 for the column width)

## Files Changed
- `scripts/generate_pdfs.py` — unused `fix_internal_links` removed
- `kamma/audit/decisions.md` — path of an archived draft corrected

## Findings
No findings.

## Test Evidence
- `tests/test_generate_pdfs.py` → 17 passed
- ruff, ruff format, pyright, pyrefly on `scripts/generate_pdfs.py` → pass
- `uv run python kamma/edits/scripts/decisions.py check` → exit 0

## Not Verified
- `--refresh-vocab` was not run; dropped by the owner.
- PDFs were not rebuilt after the removal; the function had no caller.

## Verdict
PASSED
- Review date: 2026-12-30
- Reviewer: lead session, model: Opus 5.6
- Independence: reduced (same session as implementer)
