## Thread
- **ID:** 20261127_shared_dpd_core
- **Objective:** One shared DPD core (`dpd_check.py`) for the courses and study-tools key verifiers, a reusable SBS check in `sbs_sync.py`, EXAMPLE-CONFLICT for study-tools, and empty readings → NOT-FOUND in both repos.

## Files Changed
- C `kamma/edits/scripts/dpd_check.py` — new shared DPD library (tag parsing, readings, DpdDb, buckets, TSV writer)
- C `kamma/edits/scripts/verify_key.py` — front end of the core; Row protocol properties; local report format
- C `kamma/edits/scripts/sbs_sync.py` — `load_rows`/`compare`/`text_at`/`new_since` split; twin comments removed
- C `AGENTS.md`, `README.md`, `kamma/tech.md` — shared-module and NOT-FOUND docs
- S `scripts/verify_key.py` — front end of the core; `sentence`/`headword_ids`/`dpd_root`; `block_above`, `id_column`
- S `scripts/sbs_sync.py` (deleted file link), `tests/test_verify_key.py`, `AGENTS.md`, `README.md`, `kamma/tech.md`
- Commits: C `db06a7df`, S `dd4c0a66`. Review fixes are uncommitted (see below).

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | C `dpd_check.py` `parse_tag` (POS-prefix strip) | `reflx.opt.1st.sg` lost its reflexive flag (`reflx` was stripped as a POS word) | regression vs C's old `parse_key_tag`; already in S's old parser | keep `refl`/`reflx`/`reflex` out of the prefix strip |
| 2 | minor | C `dpd_check.py` `strip_annotations` | shared version strips `{…}`, so C's gating POS/grammar/stray checks stopped flagging braces | the gate got weaker; the byte-identical proof can't show this (0 brace cells) | `braces` keyword; C structural checks pass `braces=False` |
| 3 | minor | C `sbs_sync.py` `load_rows` | `where {where} and …` not wrapped in parentheses | an `OR` clause from a handoff-4 caller would leak empty examples | `where ({where}) and …` |
| 4 | minor (deferred) | `dpd_check.py` tag dialect | trailing `?` stays in the number slot → IMPOSSIBLE | S 3 rows, C 0; already in S's old parser | deferred to S draft 3 |
| 5 | already there (deferred) | `dpd_check.py` dpd dialect | `opt reflx …` never sets reflx; `masc/fem` slot dropped | S's old parser behaviour | deferred to S draft 3 |
| 6 | nit | S `AGENTS.md` (shared modules bullet) | repeated "edit in dpd-pali-courses" sentence | redundancy | merged into one sentence |

CodeRabbit (1 run, committed C diff) raised #1–#5 plus two `kamma/tech.md` wording points (TSV vs console buckets; `--dpd` "never gates" vs a bad DB path). Rejected: that text was there before this thread and is out of scope.

## Fixes Applied
- #1, #2, #3, #6 fixed; #4, #5 written into `S/kamma/draft/3-dpd-example-rule.md` → "Tag-parser gaps".
- New C tests (git-ignored): `test_parse_tag_keeps_a_leading_reflexive_marker`, `test_course_gate_flags_braces`, `test_load_rows_filters_empty_examples_across_an_or_clause`. With the fixes stashed, all 3 fail; with the fixes in place, they pass.

## Test Evidence
- C ruff/format/pyright/pyrefly on `dpd_check.py`, `verify_key.py`, `sbs_sync.py` (each file) → 0 errors, 0 warnings
- C `pytest tests/test_verify_key.py tests/test_sbs_sync.py tests/test_dpd_lookup.py` (all tests touching the changed modules) → 111 passed
- S gates on `scripts/verify_key.py`, `tests/test_verify_key.py` → clean; `pytest tests/test_verify_key.py` → 92 passed
- C proof, reviewer re-run (whole courses, all 29 key files): struct stdout identical; `--dpd` TSV vs pre-thread baseline differs in exactly 20 lines, bucket column only (IMPOSSIBLE → NOT-FOUND, empty readings); `sbs_sync check` ± `--since` byte-identical. After review fixes: all three byte-identical again.
- S proof (whole repo, all 4 sources): struct identical; report minus EXAMPLE-CONFLICT `cmp`-identical to baseline; EC per 121 / sutta 548 / tsv 208 / pat 0. After review fixes: report and console byte-identical.
- AST: no name defined in both `dpd_check.py` and either `verify_key.py`; no unused top-level names in either front end; `grep "twin of"` empty.

## Not Verified
- EXAMPLE-CONFLICT precision on S: only the 5 implementer spot-checks (mechanism, not verdicts); most sutta EC rows have an empty POS (calibration in handoff 3).
- `--since` proof used `HEAD~16` (= the baseline's `HEAD~15`, since one commit landed in between).
- `pos_ok` vs `headword_key_pos` unification is not done here (handoff 4, recorded in its draft).

## Pending Commits (for /kamma:4-finalize)
- C: `kamma/edits/scripts/dpd_check.py`, `kamma/edits/scripts/verify_key.py`, `kamma/edits/scripts/sbs_sync.py`. Message: `fix: review fixes for the shared DPD core` (reflx prefix kept in parse_tag; `strip_annotations(braces=False)` for the course gate; `load_rows` parenthesises `where`; all course outputs byte-identical).
- S: `AGENTS.md`. Message: `docs: merge the repeated shared-module sentence in AGENTS.md`. The untracked `kamma/draft/3-dpd-example-rule.md` gained "Tag-parser gaps"; whether it goes in is the owner's call.

## Verdict
PASSED
- Review date: 2026-11-27
- Reviewer: Claude Opus 5.5 (fresh session, not the implementer)
