# Plan: Regenerate DPD-derived word lists (GitHub #12)

**GitHub issue:** digitalpalidictionary/dpd-pali-courses#12 — "Lists of words from DPD are outdated".
**Spec:** `kamma/threads/20261117_dpd_lists/spec.md`. All rules, markers and expected counts are defined there; this plan does not repeat them.

## Architecture Decisions

- **One script, `scripts/update_dpd_lists.py`**, following the pattern of `scripts/rewrite_sutta_links.py`:
  - one-sentence module docstring;
  - `argparse` with `--write`, dry run by default;
  - `from tools.printer import printer as pr`;
  - `main() -> int` and `sys.exit(main())`;
  - `ROOT_DIR = Path(__file__).resolve().parent.parent`.
- **Pure functions, with DB access kept separate**, so the tests need no DB:
  - `pali_key(word)`: Pāḷi sort key.
  - `clean(lemma)`: strips the homonym number.
  - `group_digits(n)`: `1 000` style grouping.
  - `cardinal_rows(rows) -> tuple[list[str], set[str]]`: L1 table lines plus the set of L1 words. Input rows are `(lemma_1, stem, meaning_1)`.
  - `large_rows(rows, exclude) -> list[str]`: L2 table lines. Input rows are `(lemma_1, meaning_1, meaning_2)`.
  - `word_line(words, sep) -> str`: L3, L4 and L5 list text, in Pāḷi order.
  - `replace_after_marker(text, marker, new, kind) -> str`, where `kind` is "table", "line" or "inline" (see spec → Shared behaviour). It raises `ValueError` if the marker is missing, appears more than once, or has no list after it.
  - `fetch_*(db)`: thin SQL functions.
- **Lists are declared in one `LISTS` sequence** of (file, marker, kind, builder), so `main()` is a single loop. There is no general framework beyond that.
- **Two passes:** all five replacements are computed first, then files are written only if every marker resolved, so there is never a partial write.
- **No `tools/` helper:** nothing else in the repo needs Pāḷi sort or DPD list building today.
- **DB:** `os.environ.get("DPD_DB", "/Users/deva/Documents/dpd-db/dpd.db")`, opened read-only via `sqlite3.connect(f"file:{path}?mode=ro", uri=True)`.
- **Footnote independence:** the L5 marker is the text `ptp - `. No code reads footnote labels or numbers.

## Phase 1 — Script and tests

- [x] 1.1 Write `tests/test_update_dpd_lists.py` first, covering:
  - `pali_key`: "kh" sorts as one letter after "k"; "anuppabandha" < "anubandha"; "ā" sorts after "a".
  - `clean`: "aṭṭha 1.1" → "aṭṭha".
  - `group_digits`: 999 → "999"; 1000 → "1 000"; 10**14 → "100 000 000 000 000".
  - `cardinal_rows`:
    - rejects `(5 or 6)`, `(90+)`, `(7.5)`, `10⁵⁶` and meanings with no number;
    - drops an irregular (`!` stem) row "by five; with five (5)" but keeps an irregular row "four (4)";
    - puts irregular forms in parentheses after the regular words;
    - homonyms keep the lowest value, and a value left empty has no row;
    - rows are in numeric order.
  - `large_rows`:
    - reads the exponent from `meaning_2` when `meaning_1` is empty;
    - joins a shared exponent into one cell with ` / `;
    - drops a word in `exclude`;
    - writes the digit column correctly for 10^14.
  - `word_line`: Pāḷi order with separators " " and ", ".
  - `replace_after_marker`:
    - "table" replaces only the table;
    - "line" replaces only the next non-blank line;
    - "inline" replaces only the text after `ptp - `, keeping the prefix byte-identical for `[^7]: ptp - …`, `[^31]: ptp - …` and a bare `ptp - …` line;
    - a missing marker raises; a duplicate marker raises;
    - applying the same output twice gives identical text.

  → verify: `uv run pytest tests/test_update_dpd_lists.py -v` fails with ImportError (module not yet written).
- [x] 1.2 Implement `scripts/update_dpd_lists.py` per the Architecture Decisions and spec rules L1–L5.
  - The dry run prints, per list, "up to date" or "+added −removed" word counts.
  - `--write` writes only changed files and ends with `pr.summary("files written", n)`.
  - A missing DB or a marker `ValueError` → `pr.no(...)`, then `pr.amber(<file>: <reason>)`, exit 1, nothing written.

  → verify: `uv run pytest tests/test_update_dpd_lists.py -v`, all pass.
- [x] 1.3 Run the mandatory checks on both new files:
  - `uv run ruff check --fix`
  - `uv run ruff format`
  - `uv run pyright`
  - `uv run --with pyrefly pyrefly check --min-severity warn`

  → verify: all four report 0 errors and 0 warnings; re-run the pytest from 1.2, all pass.

## Phase 2 — Apply to docs and document

- [x] 2.1 Dry run: `uv run python scripts/update_dpd_lists.py`.
  → verify: exit 0. L1, L2, L3, L4 and L5 are all reported as changed. Paste the output into this plan.
- [x] 2.2 Write: `uv run python scripts/update_dpd_lists.py --write`.
  → verify:
  - `git diff --stat docs/` lists exactly `docs/bpc/class_12/3_card.md`, `docs/bpc/class_3/5_roots.md` and `docs/bpc/class_14/4_ptp.md`. `4_ptp.md` already holds the owner's uncommitted footnote edit; the thread changes only the text after `ptp - `.
  - In `git diff docs/`, every changed line is inside one of the five lists.
  - Counts:
    - L1 has 93 data rows; 101 and 800 are absent; there is no `soḷasī`; row 4 is `| 4 | catu / (catasso / caturo / cattāri / cattāro) |`.
    - L2 has 17 rows; `nahuta` is absent; the first row is `padma`.
    - The √bandh line has 70 words and the √bhū line 243.
    - The text after `ptp - ` has 804 words, the same set as before (compare sorted old and new).
  - If DPD was re-exported and the counts differ, record the new counts and the DPD version (`select value from db_info`) instead of forcing them.
- [x] 2.3 Idempotence: run the dry run again.
  → verify: all five lists report "up to date", exit 0.
- [x] 2.4 Add a README entry under "Content Cleanup & Maintenance", after `rewrite_sutta_links.py`, in the same format:
  - `**update_dpd_lists.py**`: one sentence naming the five lists, saying dry run by default and that it needs the local DPD DB (`$DPD_DB`).
  - Usage: `uv run python scripts/update_dpd_lists.py [--write]`.

  → verify: `grep -n "update_dpd_lists" README.md` shows the entry.
- [x] 2.5 Phase check:
  - `uv run pytest tests/test_update_dpd_lists.py -v` passes.
  - `git status --short docs/` shows only the three files from 2.2. Report any other `docs/` changes without touching them.
  - No `*_ex` or `*_key` file changed, so `verify_key.py` is not needed.

  → verify: all of the above hold. Paste the `git diff --stat` into this plan.

## Results (2026-11-17, DPD v0.4.20261105)

- 2.1 dry run: L1 +94 -3, L2 +12 -0, √bandh +15 -22, √bhū +34 -44, ptp reordered (same 804 words). Exit 0.
- 2.2 `--write`: 3 files written. L1 93 rows (no 101/800/soḷasī; row 4 `catu / (catasso / caturo / cattāri / cattāro)`); L2 17 rows, first `padma`, no `nahuta` row; √bandh 70, √bhū 243; ptp 804 words, set identical to old.
- 2.3 second run: all five "up to date", exit 0.
- 2.5 `git diff --stat docs/`: 3_card.md 103, 4_ptp.md 3, 5_roots.md 4 (87 insertions, 23 deletions). The `4_ptp.md` diff vs HEAD also includes the owner's uncommitted footnote edit.
- Checks: ruff, pyright, pyrefly 0 issues; `tests/test_update_dpd_lists.py` 18 passed.
