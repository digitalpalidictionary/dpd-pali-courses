## Thread
- **ID:** 20261105_sutta_links_dhamma_gift
- **Objective:** Replace dead `find.dhamma.gift/bw/...` sutta/Vinaya links in `docs/` with working `s.dhamma.gift` URLs (GitHub #9) and prove they work.

## Files Changed
- `docs/**/*.md` (164 files, incl. Hindi mirrors bpc_hi*) — link targets only, 2562 links
- `scripts/rewrite_sutta_links.py` — new; `map_url` + dry-run/`--write` rewriter, exit 1 on unmapped
- `scripts/check_sutta_links.py` — new; live HTTP 200 + anchor-id checker with `temp/` cache
- `README.md` — both scripts added to the script registry
- `kamma/tech.md` — "Sutta links" section (host, mapping rules, how to re-run)
- `tests/test_rewrite_sutta_links.py`, `tests/test_check_sutta_links.py` — local only (tests/ is git-ignored)

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | nit | `scripts/check_sutta_links.py:59` | A slow/failed fetch is reported as `HTTP 0` with no retry; on a slow link this gave a false failure for `dn/dn23` | Noisy on poor connections; re-run needed | Optional: one retry on timeout. Not required. |
| 2 | nit | plan.md Notes | Spec said fallback (no-anchor) links are "listed"; they are described by category, not per link | Minor spec/plan drift, categories are by design (mn, dn, iti, bu-vb-an, kd) | None needed |

No blocking or major findings. No dead code introduced.

## Fixes Applied
- None during review.

## Test Evidence
- `ruff check` + `ruff format --check` on the 2 scripts and 2 test files → clean
- `pyright` on the same 4 files → 0 errors, 0 warnings
- `pyrefly check --min-severity warn` on the 2 scripts → 0 diagnostics (no pyrefly.toml; preset `basic`)
- `uv run pytest tests/test_rewrite_sutta_links.py tests/test_check_sutta_links.py` (scope: both new test files) → 31 passed
- `uv run python scripts/rewrite_sutta_links.py` (dry run, whole `docs/`) → 0 unmapped, nothing left to replace
- `grep -rI find.dhamma.gift docs` (whole tree) → 0 hits
- Independent stripped-URL diff of `git diff -U0 -- docs` (all hunks, my own script) → 2561 removed vs 2561 added lines, identical after URL stripping; no file added/removed/renamed in `docs/`
- `uv run python scripts/verify_key.py` → exit 0
- `uv run python scripts/check_sutta_links.py` (cached ids, 363 links / 136 pages) → exit 0
- `uv run python scripts/check_sutta_links.py --refresh` (live, no cache, 363 links / 136 pages, ~18 min) → 362 OK, 1 `HTTP 0` (`dn/dn23`, timeout)
- `curl https://s.dhamma.gift/dn/dn23/index.html` → HTTP 200, 1.5 MB (no anchor on dn links, so 200 suffices)

## Not Verified
- Browser landing was confirmed by the user for: pm5, pm7, kd11, sn35.194, dhp334/100/60, thag7.1, thag18.1, bu-vb-as page, iti index. No browser confirmation for mn, dn, an (`#anX.Y`), ud, kp, snp or a Vinaya rule id; those rest on HTTP 200 + id presence only.
- Anchor checks prove the id exists on the page, not that the sutta text matches the citation. Fallback links (kd chapter derived from link text, `bu-vb-an` page-only, tha/thi `.1` first poem only, iti index) are by design coarse.
- `uv run mkdocs build` exits 0 but the repo has no `mkdocs.yml`, so no site build was actually verified.
- CodeRabbit not run (not available/requested in this environment).

## Verdict
PASSED
- Review date: 2026-11-05
- Reviewer: Claude (Sonnet 5.5), fresh session
