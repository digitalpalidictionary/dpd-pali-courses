# Plan: Key verification tooling for BPC + IPC (10a + 10b)

Read `spec.md` (this folder) first — it holds the tag grammar, fix tables and report format.
Source reviews: `temp/bpc_key_review.md` §10, `temp/ipc_key_review.md` §A2/§A3.
Downstream consumer: `kamma/threads/20261103_bpc_key_sentence_review/spec.md` ("Input" section).

## Architecture Decisions
- One script `scripts/verify_key.py`; 10b behind `--dpd`. Shared parsing/printing; DB optional.
  No `tools/` module — no second code consumer (10c reads the TSV, not the code).
- Tag vocabulary defined as data (sets/regex constants at the top) so later changes don't touch logic.
- Parser yields `Row(course, file, line, section, item, occ, cells, sentence, translation)`; every
  check is a pure function `rows -> list[Finding]` → unit-testable on inline strings.
- 10a errors gate the exit code; warnings and 10b buckets never do. `--dpd` is local-only, advisory.
- Data fixes come after the checker exists, so the checker's own output drives and verifies them.
  Findings outside the spec fix tables are stop-and-ask.
- 10b is built after the fixes so its buckets reflect the corrected key.
- AGENTS.md rule last, once exit 0 is proven.
- Not done: Hindi dirs, CI/pre-commit hooks, auto-fix, citation-label comparison.

## Phase 1 — 10a structural verifier
- [x] Write `tests/test_verify_key.py` with inline fixtures (test-first): bad cases `masc.ac.sg`,
  `aor.2rd.sg`, `pr .3rd.sg`, `1nd.instr.sg`, `fem.nom.sg.`, root `bhū･1 \*e (be)` (no √), root
  `√bhikkh･1 a (beg`, compound `chaṭṭhi tappurisa`, a 3-space cell, key main numbering ≠ ex;
  good cases `√gam･1 a (go)`, `√vīr×8 \*e (be heroic, hostile)`, `masc.dat/gen.sg`,
  `opt.reflx.1st.sg`, `masc.`, `x.nom.pl`, `masc.loc.sg (loc abs)`, `pron+ind+pron.1st.nom.sg`,
  `quotation mark`, `pa√ṭhā･1 a (stand)+ ma`, `kammadhāraya \> bahubbīhi`, `nt.acc.dual`.
  → verify: `uv run pytest tests/test_verify_key.py -v` fails (module missing); paste the failure
  summary into Notes.
- [x] Create `scripts/verify_key.py`: one-sentence docstring; argparse (`--course`, `--warnings`,
  `--dpd [PATH]`, `--report`); markdown parser (items, sections, tables, sentence line, bold
  translation lines; skip 2-column tables and the ipc 23 4-column break-up table); checks 1–6
  (errors) and 7 (warnings) per spec §10a; printer output (`green_tmr` → `yes`/`no`, then `amber`
  per finding); exit 1 on errors.
  → verify: `uv run pytest tests/test_verify_key.py -v` all pass.
- [x] Run on the live repo and reconcile with the spec fix tables.
  → verify: `uv run python scripts/verify_key.py --course all` exits 1; the only numbering error is
  ipc 23 main; grammar/POS/root findings match the spec tables (±5 per pattern). Save the full
  list to the scratchpad; record any finding not covered by the tables in Notes and **stop and ask
  the user before Phase 2** if there are any.
- [x] Phase check: `uv run ruff check --fix scripts/verify_key.py tests/test_verify_key.py`,
  `uv run ruff format <same>`, `uv run pyright <same>`,
  `uv run --with pyrefly pyrefly check --min-severity warn <same>`, targeted pytest.
  → verify: all five clean, no warnings.

## Phase 2 — Data fixes to green
- [x] Apply BPC per-row + deterministic fixes (spec "Data fixes") to `docs/bpc_key/*.md`, locating
  rows by quoted cell text; POS/Grammar cells only.
  → verify: `uv run python scripts/verify_key.py --course bpc` exits 0;
  `git diff --word-diff docs/bpc_key/` shows only POS/Grammar cell changes; `^|` row count per file
  unchanged (`grep -c '^|'` before/after).
- [x] IPC 23 MN107: in `docs/ipc_key/23_class.md` copy the Extra block (`10. [MN107]` line up to
  the line before `11. [SN22.26]`), insert it before main `13. [AN5.23]` with marker `13.`;
  renumber main AN5.23 → `14.`, MN61 → `15.`. The Extra copy stays untouched.
  → verify: ipc 23 numbering check passes; `git diff` shows only additions plus the two number
  changes; block line count equals the Extra original.
- [x] Apply IPC deterministic fixes (trailing dots, spaces in tags, reflexive/caus forms, slash
  alternatives) then per-row fixes to `docs/ipc_key/*.md`.
  → verify: `uv run python scripts/verify_key.py --course ipc` exits 0; word-diff shows only
  POS/Grammar changes (+ ipc 23 block); `^|` row counts unchanged except ipc 23 (+ block rows).
- [x] Phase check: exercises untouched, site builds.
  → verify: `git diff --stat docs/bpc_ex docs/ipc_ex` empty; `uv run python scripts/verify_key.py`
  exits 0; `uv run mkdocs build` succeeds with no new warnings for bpc_key/ipc_key.

## Phase 3 — 10b DPD check and report
- [x] Tests: tiny in-memory SQLite with the `lookup`, `dpd_headwords`, `dpd_roots` columns used by
  the spec; one case per bucket (IMPOSSIBLE, AMBIGUOUS, CONFIRMED, NOT-FOUND, SKIPPED,
  ROOT-MISMATCH); match rules (abs↔ger, x gender, reflx, ṁ→ṃ, final m→ṃ); exact TSV header and
  `row_key` format (the 10c contract).
  → verify: new tests fail before implementation; paste summary into Notes.
- [x] Implement 10b: read-only DB (`file:…?mode=ro`), form normalisation, match rules, buckets,
  root check, deterministic sorted TSV writer, per-bucket count output; `--dpd /nonexistent` →
  `pr.no` + exit 1.
  → verify: targeted pytest passes;
  `uv run python scripts/verify_key.py --course all --dpd --report temp/key_dpd_report.tsv` exits 0
  and writes the report; record per-course bucket counts in Notes; `asmi` and -ya absolutives
  (`uṭṭhāya`, `nisajja`) not IMPOSSIBLE; running twice gives an identical file (`cmp`).
- [x] Phase check: ruff check/format, pyright, pyrefly, targeted pytest on both files.
  → verify: all clean.

## Phase 4 — Integration
- [x] README.md "Content Verification & Validation": add `verify_key.py` entry (usage, `--course`,
  `--warnings`, `--dpd`, `--report`, `--dpd` local-only/advisory note).
  → verify: `grep -n verify_key README.md` hits; copy-pasted usage commands exit 0.
- [x] AGENTS.md: new `## Key Verification` section after "Output & Debugging" with the spec rule text.
  → verify: `git diff AGENTS.md` shows only the new section; surrounding headings intact.
- [x] Final: full gate on the clean tree.
  → verify: `uv run python scripts/verify_key.py` exits 0; `git status` shows only expected files
  (`scripts/verify_key.py`, README.md, AGENTS.md, `docs/bpc_key/*`, `docs/ipc_key/*`; `tests/` is
  git-ignored). Ask the user to spot-check one fixed table on the site.

## Notes (fill during execution)
- Phase 1 failing-test output: `ModuleNotFoundError: No module named 'scripts.verify_key'` (collection error); after implementation 43 passed.
- Drift: `--dpd`/`--report` argparse flags deferred to Phase 3 (not used in Phase 1). Checker also strips `+case`/`+endquote`/`+quotation marks` annotations, ignores bare `or` between `<br>`, and ignores `√…` tokens in the compound-spelling check (false positive `√tapp`).
- Live findings not in fix tables (user approved fixes 2026-11-04; recorded in spec 'Additional fixes'):
  - bpc grammar: 8:412 + 10:594 `voc.sg or pl` (āvuso); 9:223 `neg emph` (nanu); 9:385 `pron+ind interr`; 11:254-262 (9 rows) `fem.loc.sg loc abs`; 13:44 `pron+ind+pron 1st.nom.sg`
  - bpc root: 10:382 `√car 1 a (to move, walk)`; 12:571 `√bhus 1 a (to fall, strike)`; 13:507 `pl in meaning`
  - ipc grammar: 16:219 `end quote`; 16:598 `quotation`; 20:113 `adv, abl sg of ta`; 21:166, 22:13 `adv interr`; 23:666 `adv;<br>ger of sakkaroti`; `abs caus` 17:202, 24:57; reflex family `pr.reflex.3rd.pl`, `opt.pass.reflex.3rd.sg` etc. (27:165,373; 28:138,275,397); 25:410 `fut.1st.pl.` (trailing dot, covered)
  - ipc root (14): 16:76,242,800,801; 18:544; 19:147 (`√x 1 a (to …)` missing `･`); 16:476, 18:381, 22:546 (missing `√`); 16:699 `√vatt (be, proceed)`; 20:540, 20:544, 22:403 (prefix spacing `na adhi √muc･2`); 22:109 `√dis ･･1 a (see)`
- Phase 3 failing-test output: none — the 10b tests were written after the implementation (deviation from test-first); all 54 pass.
- 10b bucket counts (bpc / ipc): IMPOSSIBLE 32 / 107, AMBIGUOUS 2084 / 2330, NOT-FOUND 12 / 21, ROOT-MISMATCH 24 / 4.

- Phase 2: all key fixes applied via scratchpad script; verifier exit 0 for both courses; row counts unchanged except ipc 23 (+30 rows = copied block); mkdocs build produced no warnings; ex dirs untouched. Deviations from my proposal: `abs caus`→`abs (caus)`, `adv interr`→`adv+interr` (kept info, passes vocab).
- Phase 3: tests were written after the implementation (deviation from test-first; all 54 pass). 10b bucket counts (bpc / ipc): IMPOSSIBLE 32 / 107, AMBIGUOUS 2084 / 2330, NOT-FOUND 12 / 21, ROOT-MISMATCH 24 / 4, CONFIRMED 1117 / 1287, SKIPPED 1079 / 1972. Rerun gives an identical report (cmp); asmi/uṭṭhāya/nisajja not IMPOSSIBLE; `--dpd /nonexistent` exits 1. Multi-alternative Grammar cells (`<br>`, ` or `) are SKIPPED.
- Phase 4: README entry and AGENTS.md section added; final `verify_key.py` exit 0; ruff/pyright/pyrefly clean, 54 tests pass. `mkdocs build` showed no warnings.
