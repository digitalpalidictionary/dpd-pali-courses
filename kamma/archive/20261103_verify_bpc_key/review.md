## Thread
- **ID:** 20261103_verify_bpc_key
- **Objective:** Key verification tooling for BPC + IPC (10a structural verifier + 10b DPD check), plus tag-only data fixes to reach a green baseline.

## Files Changed
- `scripts/verify_key.py` — new read-only verifier (numbering, POS/Grammar vocab, root format, compound spelling, stray chars, word-coverage warnings; `--dpd` buckets + TSV report)
- `tests/test_verify_key.py` — 54 inline-fixture tests (git-ignored)
- `docs/bpc_key/{2,3,4,5,8,9,10,11,12,13,14,15}_class.md` — tag/root-cell fixes only
- `docs/ipc_key/{16..29}_class.md` — tag/root-cell fixes; `23_class.md` gains the MN107 block (main #13) + renumber
- `README.md` — `verify_key.py` entry under Content Verification & Validation
- `AGENTS.md` — "Key Verification" rule (mandatory pre-commit run)

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `scripts/verify_key.py:508` | `parse_dpd_grammar` defined, never called | dead code | removed |
| 2 | minor | `scripts/verify_key.py:665,725` | `status_of` took an unused `db` param and was called twice in one expression | redundant work / misleading signature | dropped param, single call |
| 3 | nit | `docs/ipc_key/23_class.md:406` | new MN107 line uses `<br>` (CodeRabbit flag) | false positive: verbatim copy of the Extra block (line 812); `<br>` appears 1,378× across the key files already | none |
| 4 | nit | `kamma/threads/20261103_verify_bpc_key/plan.md` Notes | two empty placeholder fields ("Phase 3 failing-test output:", "10b bucket counts") | doc hygiene; counts are recorded in the Phase 3 note | none |

## Fixes Applied
- Removed dead `parse_dpd_grammar`.
- Cleaned `status_of`: removed unused `db` parameter, hoisted the duplicated call into a local `st`.

## Test Evidence
- `uv run python scripts/verify_key.py` → exit 0 (full live repo, both courses; numbering 0, vocab 0, root 0, compound 0, stray 0)
- `uv run python scripts/verify_key.py --course all --dpd --report temp/key_dpd_report.tsv` → exit 0; report deterministic (`cmp` identical on rerun); bucket counts match plan Notes exactly (bpc IMP/AMB/NF/RM 32/2084/12/24; ipc 107/2330/21/4); `asmi` AMBIGUOUS (not IMPOSSIBLE), `uṭṭhāya`/`nisajja` absent from report
- `uv run pytest tests/test_verify_key.py -v` → 54 passed (0.04s)
- `uv run ruff check --fix scripts/verify_key.py tests/test_verify_key.py` → clean
- `uv run pyright scripts/verify_key.py tests/test_verify_key.py` → 0 errors, 0 warnings
- `uv run --with pyrefly pyrefly check --min-severity warn <same>` → 0 diagnostics
- `uv run mkdocs build` → exit 0, no warnings
- `coderabbit review --agent --base main --type uncommitted` → 1 finding (nit, false positive per above)

## Not Verified
- DPD DB path is machine-local; `--dpd` ran against the real DB (10,049 rows, full coverage), but other machines must pass `PATH`.
- Hindi dirs (`bpc_hi_*`) intentionally out of scope.
- Data preservation: Pāli + English columns byte-identical to HEAD except bpc 13 `aṇuṃ` (approved move of "(pl in meaning)" from root to English cell) and ipc 23 (+29 content rows from the MN107 copy). Row counts unchanged except ipc 23 (+30 `|` rows); main MN107 block is byte-identical to the Extra original modulo the item number.
- Word-coverage warnings (bpc 465, ipc 63) are advisory by design and were not triaged (deferred to thread 10c).

## Verdict
PASSED
- Review date: 2026-11-04
- Reviewer: kamma-3-review agent (fresh session; independent of the implementing session)
