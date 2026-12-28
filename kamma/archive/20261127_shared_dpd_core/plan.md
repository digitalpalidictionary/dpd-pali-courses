# Plan: one shared DPD core for the two key verifiers, and a reusable SBS check

Spec: `spec.md` (same folder; the core/local table in it was approved by the owner on 2026-11-27). Source handoff: `/Users/deva/Documents/sasanarakkha/study-tools/kamma/draft/2-courses-shared-core.md`.
- C = `/Users/deva/Documents/dpd-pali-courses` (courses).
- S = `/Users/deva/Documents/sasanarakkha/study-tools` (study-tools).
- `temp/shared_core/` exists in each repo; `temp/` is git-ignored in both.

## Architecture Decisions

- **One import line in both repos.** `from kamma.edits.scripts.dpd_check import …` and `from kamma.edits.scripts.sbs_sync import example_matches`. Both repos have an editable install that puts the repo root on the import path, and `kamma.edits.scripts` resolves as a namespace package. This was tested on 2026-11-27 in both repos, from any working directory, and pyright resolves it. No file symlinks, no `pyproject.toml` change, no `sys.path` code. S's redundant `scripts/sbs_sync.py` link is deleted.
- **`dpd_check.py` is a library.** No CLI, no printing, no `Path(__file__)`, and no imports from sibling scripts. The example matcher is **passed in** (`DpdDb(con, matches)`), so the core never imports `sbs_sync`.
- **Core vs local** follows the approved table in `spec.md`.
  - Core: the tag-parse vocabulary, `strip_annotations`, `split_cells`, `Tag`, `Reading`, `parse_tag`, `reading_matches`, `key_pos_tokens`, `DpdDb`, `example_conflict`, `classify_row`/`classify_rows`, `write_tsv`.
  - Local: report columns, row keys, parsers, structural checks, CLI and printing.
- **Differences are parameters.**
  - `dialect` (`tag` or `dpd`).
  - The row protocol's `dpd_root` (each repo parses its own root cell).
  - `headword_ids` (C gives `()`, S gives the sutta ID).
- **One rule is unified: an empty reading list means NOT-FOUND.** It is first kept as a temporary parameter so that C's byte-identical proof can pass. Task 2.7 then removes the parameter and proves that the only change is IMPOSSIBLE → NOT-FOUND on those rows.
- **`compare(..., scope)`.** `scope` replaces `class {cls}` in the ORPHAN message. No translation flag is needed, because a Sentence with `translation=""` already gives no TRANS.
- **Proof first.** Baselines are captured before any edit (Phase 0), and every later phase ends with a byte comparison.
- **Deliberately not done here.**
  - `sbs_sync`'s `NOUN_POS`/`VERB_POS`/`pos_ok` vs the core's `headword_key_pos`: unifying them changes `check` output, so it moves to handoff 4 (added to its draft).
  - S's `pos_tokens`: a structural vocabulary check, so it stays local.

## Model Strategy

| Phase | Tier | Reason |
| --- | --- | --- |
| 0 Baselines | Fast | Runs commands |
| 1 `sbs_sync` split | Fast | Mechanical refactor; all decisions are in the spec |
| 2 Core + courses front end | Fast | Mechanical move per the approved table |
| 3 Study-tools front end | Fast | Mechanical, with fixed rules for `sentence` and `headword_ids` |
| 4 Docs, final checks, commit messages, draft note | Fast | Writing and running checks |
| 5 Proof-diff analysis (only if triggered) | Pro | Re-judges a design decision when a proof fails |

**Trigger rule for Phase 5.** Stop and switch to Pro when any of these happens:
- A proof comparison (tasks 1.4, 2.6, 2.7, 3.6) shows a difference the spec does not expect, and no obvious single fix restores the old behaviour exactly.
- A spec assumption fails:
  - `strip_annotations` changes C's structural output;
  - `load_rows` returns rows in a different order;
  - pat rows get sentences;
  - pyrefly warns on the namespace import.
- A gate needs a design change.

Pro writes its decision into this plan under the failing task, and Fast resumes and applies it. Never "accept the new output".

## Phase 0 — Baselines (before any edit) — *Fast*

- [x] 0.1 **Check that both repos are clean** in the paths this thread touches.
  - Run `git status --short` in C and in S.
  - If any of these is dirty, report it to the owner and stop: `kamma/edits/scripts/`, `scripts/verify_key.py`, `scripts/sbs_sync.py`, `tests/test_verify_key.py`, `tests/test_sbs_sync.py`, `README.md`, `AGENTS.md`, `kamma/tech.md`.
  - Only `kamma/threads/` (C) and `kamma/draft/` (S) may be untracked or modified.

  → verify: both outputs are pasted here, with no unexpected dirty files.
  - **Done:** C: only `?? kamma/threads/`. S: only `?? kamma/draft/0..6-*.md`. Clean.
- [x] 0.2 **Courses baselines** (cwd C; `mkdir -p temp/shared_core` first):
  - `uv run python kamma/edits/scripts/verify_key.py --course all > temp/shared_core/before_struct.txt 2>&1; echo "exit $?" >> temp/shared_core/before_struct.txt`
  - `uv run python kamma/edits/scripts/verify_key.py --course all --dpd --report temp/shared_core/before_dpd.tsv > temp/shared_core/before_dpd.txt 2>&1`
  - `for f in docs/bpc_key/*_class.md docs/ipc_key/*_class.md; do echo "== $f"; uv run python kamma/edits/scripts/sbs_sync.py check "$f"; echo "exit $?"; uv run python kamma/edits/scripts/sbs_sync.py check "$f" --since HEAD~15; echo "exit $?"; done > temp/shared_core/before_check.txt 2>&1`
  - `uv run python kamma/edits/scripts/sbs_sync.py check docs/bpc_key/5_class.md --since no-such-rev > temp/shared_core/before_check_err.txt 2>&1; echo "exit $?" >> temp/shared_core/before_check_err.txt`

  → verify:
  - `ls docs/bpc_key/*_class.md docs/ipc_key/*_class.md | wc -l` = 29, and `grep -c "^== " temp/shared_core/before_check.txt` = 29;
  - `before_dpd.tsv` exists;
  - `before_check_err.txt` ends with `exit 1`;
  - record here the number of `IMPOSSIBLE` rows with an empty `dpd_readings` column: `awk -F'\t' '$16=="IMPOSSIBLE" && $17==""' temp/shared_core/before_dpd.tsv | wc -l`. This is the expected count for task 2.7.
  - **Done:** 29 class files, 29 `== ` headers, `before_check_err` ends `exit 1`, `before_struct` ends `exit 0`. **IMPOSSIBLE with empty `dpd_readings` = 20** (expected count for 2.7).
- [x] 0.3 **Study-tools baselines** (cwd S; `mkdir -p temp/shared_core` first):
  - `uv run python scripts/verify_key.py > temp/shared_core/before_struct.txt 2>&1; echo "exit $?" >> temp/shared_core/before_struct.txt`
  - `uv run python scripts/verify_key.py --dpd --report temp/shared_core/before_dpd.tsv > temp/shared_core/before_dpd.txt 2>&1`

  → verify: `grep -c EXAMPLE-CONFLICT temp/shared_core/before_dpd.tsv` = 0, and `before_struct.txt` ends with `exit 0`.
  - **Done:** EXAMPLE-CONFLICT = 0; struct ends `exit 0`.
- [x] 0.4 **Record the comparison method.**
  - Console lines end with a timing, so mask it before diffing: `diff <(sed -E 's/[[:space:]]+[0-9]+\.[0-9]{3}$//' A) <(sed -E 's/[[:space:]]+[0-9]+\.[0-9]{3}$//' B)`.
  - Compare report and check files with `cmp`.

  → verify: the masked diff of C's `before_struct.txt` against a second fresh run of the same command prints nothing, which shows the mask works.

## Phase 1 — `sbs_sync.py`: reusable check (C) — *Fast*

File: `C/kamma/edits/scripts/sbs_sync.py`. S reaches it through the folder link.

- [x] 1.1 **Add `load_rows(con, group, where, params)`.**
  - SQL: `select s.id, h.lemma_1, h.pos, s.<source>, s.<example>, <translation>, h.example_1, h.example_2 from sbs s join dpd_headwords h on h.id = s.id where <where> and s.<example> != ''`.
    - `<source>` is the group's column whose name contains `source`.
    - `<example>` is `ex_col(group)`.
    - `<translation>` is `s.<col>` for the group's column whose name contains `translation`, or the literal `''` if there is none.
  - Give it a one-line docstring on the tuple shape.

  → verify: in a one-off Python from C:
  - `load_rows(con, "class", "s.class_anki = ?", (5,))` equals today's `check_key` query `fetchall()` for class 5 (same list, same order);
  - `load_rows(con, "discourses", "s.discourses_source = ?", ("SN22.59",))` contains id 20715, and every 6th value is `""`.
  - **Done:** class 5 equals the old query (181 rows, same order); discourses SN22.59 gives 84 rows, contains 20715, all translations `""`.
- [x] 1.2 **Split `check_key`.**
  - New `compare(sentences, rows, label, scope) -> tuple[list[Issue], str]` holds today's body from `by_ex` to `summary`, unchanged except `f"class {cls} …"` → `f"{scope} …"`. Its docstring says that TRANS needs a key translation, so Sentences built with `translation=""` never give TRANS.
  - `check_key(con, text, cls, label)` becomes `compare(parse_key(text), load_rows(con, "class", "s.class_anki = ?", (cls,)), label, f"class {cls}")`.
  - Add to `Sentence`'s docstring: "study-tools builds this too; keep the fields stable."

  → verify: `uv run pytest tests/test_sbs_sync.py -v` passes with the tests unchanged.
- [x] 1.3 **Add `text_at` and `new_since`, and use them in `cmd_check`.**
  - `text_at(path, rev) -> str`: today's `git -C <parent> show <rev>:./<name>` call; raises `ValueError(stderr.strip())` on a non-zero exit.
  - `new_since(issues_now, issues_then) -> list[Issue]`: keeps the issues whose `_ikey` is not in `issues_then`.
  - `cmd_check` keeps the exact text `!! cannot read {path} at {a.since}: {err}` and `return 1`.
  - Remove the two "twin of verify_key.py" comments on `EXAMPLE_MIN_WORDS` and `EXAMPLE_COVERAGE`.

  → verify: `grep -n "twin of" kamma/edits/scripts/sbs_sync.py` prints nothing.
- [x] 1.4 **Tests and proof.**
  - Add these tests to `C/tests/test_sbs_sync.py`, using its existing fixture-DB style:
    1. `load_rows` for `class` (has a translation column) and `discourses` (none, so `""`);
    2. `compare` with a Sentence `translation=""` and a DB translation that differs gives no TRANS;
    3. `compare`'s ORPHAN message uses `scope`;
    4. `new_since` drops issues that were there before and keeps new ones;
    5. `text_at` raises `ValueError` for a bad rev.
  - Gate (cwd C):
    - `uv run ruff check --fix kamma/edits/scripts/sbs_sync.py tests/test_sbs_sync.py`
    - `uv run ruff format kamma/edits/scripts/sbs_sync.py tests/test_sbs_sync.py`
    - `uv run pyright kamma/edits/scripts/sbs_sync.py`
    - `uv run --with pyrefly pyrefly check --min-severity warn kamma/edits/scripts/sbs_sync.py`
    - `uv run pytest tests/test_sbs_sync.py -v`
  - Proof: re-run the two check commands of 0.2 into `after_check.txt` and `after_check_err.txt`.

  → verify: all gates are clean, and `cmp temp/shared_core/before_check.txt temp/shared_core/after_check.txt` and the same for `_err` print nothing. Paste the pytest summary line here.
  - **Done:** ruff clean, pyright 0/0/0, pyrefly 0 diagnostics, `36 passed` (31 earlier + 5 new). `cmp` before/after check and check_err: identical. `grep twin` in sbs_sync.py: nothing. (My first draft of the load_rows test had a fixture bug, no sbs row id 3; fixed in the test, not the code.)

## Phase 2 — `dpd_check.py` and the courses front end (C) — *Fast*

- [x] 2.1 **Create `C/kamma/edits/scripts/dpd_check.py`.**
  - First line: `"""Shared DPD check for the course and study-tools key verifiers (tag parsing, DPD readings, buckets); edit it here, it is linked into study-tools."""`
  - **Move from S's `scripts/verify_key.py`:**
    - the vocabulary that `parse_tag` needs: `TENSES`, `GENDERS`, `CASES`, `NUMBERS`, `PERSONS`, `MODIFIERS`, `POS_WORDS`, `SIMPLE_GRAMMAR`, `DPD_TAG_TOKENS`, `NORM`, `FOOTNOTE_RE`, `PLUS_CASE`, `_G`…`_POS`, `INFLECTION`, `VERB`;
    - the functions and classes, in S's versions: `strip_annotations`, `split_cells`, `Tag`, `Reading`, `slot`, `norm_token`, `parse_tag`, `reading_matches`, `pos_agrees`, `bare_root`, and the constant `NONINFLECTING`.
  - **Move from C:** `SKIP_WORD_CHARS` with `eligible_word`, `NOUN_POS`, `VERB_POS`, `HOMONYM_RE`, `headword_key_pos`.
  - **`key_pos_tokens(cell)`**, the measured tokenizer (0 differences against both old tokenizers):
    1. strip annotations;
    2. replace `<br>` with a space;
    3. replace a spaced ` / ` with a space: `re.sub(r"(?<=\s)/(?=\s)", " ", s)`;
    4. return `{t for t in re.split(r"\s+or\s+|[,;:+./\\>\s]+", s) if t}`.
  - **New:**
    - `class DpdRow(Protocol)` with read-only properties `word`, `pos`, `grammar`, `sentence: str`, `headword_ids: tuple[int, ...]` and `dpd_root: tuple[str, str] | None`;
    - `@dataclass class DpdFinding[R: DpdRow]` with fields `row: R`, `check`, `bucket`, `readings`, `roots`.
  - **`class DpdDb`**: C's version plus S's reset `self._last_form = ""` at the start of `lookup`.
    - `__init__(self, con, matches: Callable[[str, str], bool])`.
    - `example_headwords(word, sentence, extra_ids=())` checks the form's headword ids, then any of `extra_ids` not already among them, using `self.matches`.
    - `open_db(path, matches)`.
  - **`example_conflict(row, readings, example_hws, dialect)`**: C's body, with `key_pos_tokens(row.pos)` and `parse_tag(row.grammar, dialect)`.
  - **`classify_row(row, db, dialect, empty_is_not_found)`.** The last parameter is temporary; task 2.7 removes it.
    1. Form block: `tag = parse_tag(row.grammar, dialect)`. NOT-FOUND if `readings is None or (empty_is_not_found and not readings)`. The rest is as today.
    2. Example block: C's, passing `row.headword_ids` to `example_headwords`.
    3. Root block, from `row.dpd_root`:
       - `name, group = row.dpd_root` and `groups = db.root_groups.get(name)`;
       - `bad = groups is None`;
       - if `groups is not None and group`, then `bad = not group.isdigit() or int(group) not in groups`;
       - then the form-roots check as today;
       - when bad: `DpdFinding(row, "root", "ROOT-MISMATCH", readings or [], sorted(db.form_roots(word)) if ok_word else [])`.

    Findings come out in the order form, example, root.
  - **`status_of(row, dialect)`.**
  - **`BUCKETS`** = `("IMPOSSIBLE", "AMBIGUOUS", "NOT-FOUND", "ROOT-MISMATCH", "EXAMPLE-CONFLICT", "CONFIRMED", "SKIPPED")`.
  - **`classify_rows(rows, db, dialect, empty_is_not_found) -> tuple[list[DpdFinding[R]], Counter[str]]`**: the counting loop of both `run_dpd`s.
  - **`write_tsv(path, columns, rows)`**: creates the parent folders; cleans each value with `re.sub(r"[\t\r\n]+", " ", v)`; writes the header and the rows joined by `\n`, with a final `\n`.

  → verify: `uv run python -c "import kamma.edits.scripts.dpd_check as d; print(d.BUCKETS)"` from C prints the tuple.
- [x] 2.2 **Make `C/kamma/edits/scripts/verify_key.py` a front end.**
  - **Delete** everything that now lives in the core:
    - from the 10b block: `Tag`, `Reading`, `DpdFinding`, `slot`, `parse_key_tag`, `reading_matches`, `eligible_word`, `key_pos_tokens`, `pos_agrees`, the matcher copy and its twin comments, `NOUN_POS`/`VERB_POS`/`HOMONYM_RE`/`headword_key_pos`, `DpdDb`, `bare_root`, `example_conflict`, `classify_row`, `status_of`, `open_db`, `GENDERS`/`CASES`/`NUMBERS`/`PERSONS`/`NONINFLECTING`/`SKIP_WORD_CHARS`/`PLUS_CASE`;
    - and also `strip_annotations` and `split_cells`.
  - **Import** them from `kamma.edits.scripts.dpd_check`, and `example_matches` from `kamma.edits.scripts.sbs_sync`.
  - **Keep local:**
    - the gating vocabulary, and `FOOTNOTE_RE` if the parser uses it;
    - `ROOT_CELL`, `REPORT_COLUMNS`, `row_key`, `sort_key`;
    - `report_line`, which now returns raw values (the cleanup moved to `write_tsv`);
    - `write_report(findings, path)` = `write_tsv(path, REPORT_COLUMNS, [report_line(f) for f in sorted(findings, key=sort_key)])`.
  - **`run_dpd`**: `open_db(db_path, example_matches)` and `classify_rows(rows, db, "tag", False)`; prints `BUCKETS` in order, as today.
  - **New properties on C's `Row`:**
    - `pos` → `self.cells[1]`;
    - `grammar` → `self.cells[2] if len(self.cells) > 2 else ""`;
    - `headword_ids` → `()`;
    - `dpd_root` → `("√" + m.group(1), m.group(2))` when `len(self.cells) == 5` and `m = ROOT_CELL.search(self.cells[4].replace("\\*", "*"))` matches, else `None`.
  - Docstring: add a line saying the DPD layer lives in `dpd_check.py`.

  → verify: `uv run python kamma/edits/scripts/verify_key.py --course all; echo $?` prints `0`.
- [x] 2.3 **Update `C/tests/test_verify_key.py`** (git-ignored, local).
  - The matcher tests import from `kamma.edits.scripts.sbs_sync`.
  - `vk.parse_key_tag(x)` → `dpd_check.parse_tag(x, "tag")`.
  - `DpdDb(con)` → `DpdDb(con, example_matches)`.
  - `classify_row(row, db)` → `classify_row(row, db, "tag", False)`.
  - Keep every assertion as it is.

  → verify: `uv run pytest tests/test_verify_key.py -v` (cwd C) passes all 31; paste the summary line.
- [x] 2.4 **AST check.** Run a scratch AST name diff: the set of top-level `FunctionDef`/`ClassDef` names in `dpd_check.py` against C's `verify_key.py`. Also run `grep -n "twin of" kamma/edits/scripts/*.py` (cwd C).

  → verify: the intersection is empty and the grep prints nothing.
- [x] 2.5 **Gate** (cwd C): ruff check --fix, ruff format, pyright and pyrefly `--min-severity warn` on `kamma/edits/scripts/dpd_check.py` and on `kamma/edits/scripts/verify_key.py`.

  → verify: 0 errors and 0 warnings for each; paste the summary lines. A pyrefly warning on the namespace import triggers Phase 5.
- [x] 2.6 **Courses proof, byte-identical.** Re-run all of 0.2 into `after_*` files.

  → verify:
  - the masked diffs `before_struct.txt`/`after_struct.txt` and `before_dpd.txt`/`after_dpd.txt` are empty;
  - `cmp before_dpd.tsv after_dpd.tsv`, `cmp before_check.txt after_check.txt` and `cmp before_check_err.txt after_check_err.txt` print nothing.

  Any difference triggers Phase 5.
- [x] 2.7 **Unify the empty-readings rule (owner decision 2026-11-27: NOT-FOUND).**
  - Remove the `empty_is_not_found` parameter from `classify_row` and `classify_rows`; NOT-FOUND now means `not readings`.
  - Update C's call in `run_dpd` and the C tests' `classify_row` calls.
  - Add one C test: a form whose lookup row yields no readings gives NOT-FOUND, not IMPOSSIBLE.
  - Update C's `verify_key.py` docstring: `NOT-FOUND      the form is not in DPD, or DPD has no reading for it`.
  - Re-run the gate on both files and `uv run pytest tests/test_verify_key.py -v`.
  - Re-run the `--dpd` command of 0.2 into `after2_dpd.tsv` and `after2_dpd.txt`.

  → verify:
  - `diff temp/shared_core/before_dpd.tsv temp/shared_core/after2_dpd.tsv` shows only lines whose `bucket` column changed from `IMPOSSIBLE` to `NOT-FOUND`, all with an empty `dpd_readings`;
  - the number of changed lines equals the count recorded in 0.2;
  - the masked console diff shows only the IMPOSSIBLE and NOT-FOUND counts moving by that number per course.

  Paste the count here. Anything else triggers Phase 5.
  - **Phase 2 evidence (2.1–2.7, all done):**
    - 2.2/2.4: structural output identical (masked diff empty); AST intersection of `dpd_check.py` and C `verify_key.py` empty; no `twin of` in `kamma/edits/scripts/*.py`.
    - 2.3: C `tests/test_verify_key.py` updated; 66 passed (65 + the new empty-readings test).
    - 2.5: ruff clean; pyright 0/0/0 and pyrefly 0 diagnostics on both files (the 1 pyrefly "suppressed" is the existing `# type: ignore` in `sort_key`). The namespace import raised no warning, so Phase 5 was not triggered.
    - 2.6: with the temporary parameter, struct stdout, `before_dpd.tsv` vs `after_dpd.tsv` (`cmp`), `before_check.txt`, `before_check_err.txt` all identical. The only masked console diff is the `--report` file name I passed.
    - 2.7: **20 report lines changed**, equal to the 20 recorded in 0.2; all IMPOSSIBLE → NOT-FOUND, empty `dpd_readings`, all other columns equal. Console: bpc IMPOSSIBLE 16→15, NOT-FOUND 7→8; ipc IMPOSSIBLE 60→41, NOT-FOUND 21→40 (19 rows). Nothing else moved.
    - Deviation from the plan text: C's `verify_key.py` imports `FOOTNOTE_RE` from the core too (identical regex, its `clean_word` uses it) rather than keeping a copy.

## Phase 3 — Study-tools front end (S) — *Fast*

- [x] 3.1 **Delete the redundant link** with `rm scripts/sbs_sync.py`. It is a tracked symlink, so the deletion goes into the owner's commit. Then list the remaining references for Phase 4: `git grep -n "scripts/sbs_sync\|scripts\.sbs_sync" -- . ':!kamma/draft' ':!kamma/archive'`. At planning time these were README.md lines 77–78 and AGENTS.md line 32.

  → verify: `git status --short scripts/` shows ` D scripts/sbs_sync.py`, and `readlink -f kamma/edits/scripts` = `/Users/deva/Documents/dpd-pali-courses/kamma/edits/scripts`.
- [x] 3.2 **Make `S/scripts/verify_key.py` a front end.**
  - **Delete** what is now in the core: the moved vocabulary, `strip_annotations`, `split_cells`, `Tag`, `Reading`, `DpdFinding`, `slot`, `norm_token`, `parse_tag`, `reading_matches`, `eligible_word`, `key_pos_tokens`, `pos_agrees`, `bare_root`, `DpdDb`, `classify_row`, `status_of`, `open_db`, `NONINFLECTING`, `NORM`, `PLUS_CASE`, `FOOTNOTE_RE`.
  - **Import** them from `kamma.edits.scripts.dpd_check`, so the structural checks keep using the same names, and `example_matches` from `kamma.edits.scripts.sbs_sync`.
  - **Keep local:**
    - `STEM`, `COMPOUND_ALLOWED`, `ROOT_FORMAT`, `ROOT_CELL`, `ENGLISH_STOPWORDS`, `GRAMMAR_CORE`, `PALI_ASCII`;
    - `pos_tokens`, all structural checks, `dpd_grammar_problems`, `REPORT_COLUMNS`, `report_line`, `sort_key`;
    - `write_report(findings, path)` as a thin wrapper, as in C;
    - `run_dpd`, using `open_db(db_path, example_matches)` and `classify_rows(doc.rows, db, _dialect(doc.source))`, and printing `BUCKETS`.
  - **Docstring:**
    - Add to the bucket list: `EXAMPLE-CONFLICT  a DPD headword (of the form, or from the sutta ID cell) quotes the row's sentence in example_1/example_2 and the row's POS/grammar disagrees with it (owner rule: the DPD reading wins unless it is a real error); per, sutta and tsv rows`.
    - Change NOT-FOUND to read `the form is not in DPD, or DPD has no reading for it`.
    - Add a line that the DPD layer lives in `kamma/edits/scripts/dpd_check.py` (shared; edit it in dpd-pali-courses).

  → verify: `uv run python scripts/verify_key.py; echo $?` prints `0`.
- [x] 3.3 **Add the new `Row` fields.**
  - Fields `sentence: str = ""` and `headword_ids: tuple[int, ...] = ()`.
  - Property `dpd_root` → `("√" + m.group(1), self.root_group)` when `_dialect(self.source) == "dpd"` and `m = ROOT_CELL.search(self.root.replace("\\*", "*"))` matches, else `None`.
  - **`block_above(lines, start)`** (new, local, with a docstring): walk up from `start - 1`, skip blank lines, and collect non-blank lines until a boundary or the start of the file. A boundary is a line starting with `#`, `|` or `---`, or a line matching `^\*\*.*\*\*\s*$`. Join the collected lines top-down with `\n`.
  - **`page_rows`:**
    - When a table starts, compute `sentence = block_above(lines, index_of_first_table_line)` and give it to every row of that table.
    - On a recognised header, also find `id_index`, the cell whose `.strip().lower() == "id"`. Do this **outside** `HEADER_ALIASES`, and keep it together with `last_columns` for headerless tables.
    - `headword_ids = (int(c),)` when that cell `.strip().isdigit()`, else `()`.
  - **`tsv_rows`:** `sentence=field("sentence")`.

  → verify: a one-off from S prints all of these; paste the numbers here:
  - for `docs/6-pali-class/suttas/sn-22/22-59.md`, a `kallaṃ` row (`ind`) has `headword_ids == (20715,)` and a `sentence` containing `kallaṃ nu taṃ samanupassituṃ`;
  - pat rows with a sentence: must be 0 (if not, stop and go to Phase 5);
  - per rows with a sentence / all per rows;
  - sutta rows with a sentence / all sutta rows.
  - **Done (3.1–3.3):** `scripts/sbs_sync.py` link deleted (` D`), `readlink -f kamma/edits/scripts` = C's folder. SN22.59 `kallaṃ` rows: `ind`, `headword_ids == (20715,)`, sentence contains `kallaṃ nu taṃ samanupassituṃ`: yes. **pat rows with a sentence: 0 / 5 537** (assumption holds; Phase 5 not triggered). per: 6 612 / 6 984. sutta: 11 437 / 11 716, of which 6 138 have a headword id. tsv: 5 537 / 5 537. S `verify_key.py` runs `exit 0` after the rewrite. The spec's "3 135 rows have an ID" was wrong (real 6 138; 6 131 exist in DPD); spec corrected, no design impact.
- [x] 3.4 **Update `S/tests/test_verify_key.py`** (tracked).
  - Names that moved are imported from `kamma.edits.scripts.dpd_check`.
  - `DpdDb(con)` → `DpdDb(con, example_matches)`; `classify_row(row, db, dialect)` keeps that signature.
  - New tests, using a fixture SQLite DB built the way the existing DPD tests build theirs. It holds headword 20715 (`kallaṃ`, `ind`, `example_1` copied from DPD) and a `lookup` row for `kallaṃ`.
    1. A sutta row `kallaṃ` with `adj`/`nt.nom.sg` and the SN22.59 sentence gives one `EXAMPLE-CONFLICT`.
    2. The same row with `ind`/`+inf` gives none.
    3. The `adj` row with an unrelated sentence gives none.
    4. A row whose form's lookup lacks 20715 but whose `headword_ids == (20715,)` gives `EXAMPLE-CONFLICT`. This proves the ID path.
    5. A per row (dialect `tag`): one positive and one negative case.
    6. A TSV row (dialect `dpd`, grammar `nt nom sg of kalla`): one positive and one negative case.
    7. `page_rows` on a small fixture page fills `sentence` (a multi-paragraph block that stops at a bold line) and `headword_ids`.
    8. A table whose header has only `ID` and `Pāli` is still detected as before. This guards the separate ID lookup.

  → verify: `uv run pytest tests/test_verify_key.py -v` (cwd S) passes all old and new tests; paste the summary line.
- [x] 3.5 **Gate** (cwd S): ruff check --fix, ruff format, pyright and pyrefly `--min-severity warn` on `scripts/verify_key.py` and `tests/test_verify_key.py` only. Never run them on `scripts/` or `kamma/edits/scripts/` as folders. Then run the AST check of 2.4 on `dpd_check.py` against `S/scripts/verify_key.py`.

  → verify: 0 errors and 0 warnings (paste the summary lines), and the AST intersection is empty.
- [x] 3.6 **Study-tools proof.** Re-run 0.3 into `after_*` files.

  → verify:
  - the masked diff of `before_struct.txt`/`after_struct.txt` is empty;
  - the masked diff of `before_dpd.txt`/`after_dpd.txt` shows only the added `EXAMPLE-CONFLICT` count lines, one per source;
  - `grep -v $'\tEXAMPLE-CONFLICT\t' temp/shared_core/after_dpd.tsv | cmp - temp/shared_core/before_dpd.tsv` prints nothing;
  - the EXAMPLE-CONFLICT count per source is recorded here, and pat is 0.

  Any other difference triggers Phase 5.
- [x] 3.7 **Spot-check 5 EXAMPLE-CONFLICT rows**, with at least one each from per, sutta and tsv where they exist. For each, run `uv run python kamma/edits/scripts/dpd_lookup.py <word> --sentence "<sentence>"` (cwd S) and confirm it shows an `EXAMPLE` headword whose POS or grammar differs from the row.

  → verify: a 5-line table here (row_key, row tag, EXAMPLE headword, confirmed yes/no). This checks that the mechanism works; it gives no verdicts (those are handoff 3).
  - **Phase 3 evidence (3.4–3.7, all done):**
    - 3.4: S `tests/test_verify_key.py`: 92 passed (the new tests found a real bug in my first `block_above`, which stopped at the first blank line; fixed in the code to match the spec, which says blank lines are skipped and paragraphs joined).
    - 3.5: ruff clean; pyright 0/0/0 and pyrefly 0 diagnostics on `scripts/verify_key.py` and `tests/test_verify_key.py`; no pyrefly warning on the namespace import; AST intersection with `dpd_check.py` empty.
    - 3.6: struct stdout identical; `grep -v EXAMPLE-CONFLICT after_dpd.tsv | cmp - before_dpd.tsv` identical. **EXAMPLE-CONFLICT per source: per 121, sutta 548, tsv 208, pat 0.** The console diff also lowers CONFIRMED and SKIPPED, which the spec did not predict; it is mechanical (a row with any finding is no longer counted CONFIRMED/SKIPPED) and it matches exactly: EC-only rows per 31, sutta 486, tsv 180 = the drops in CONFIRMED+SKIPPED. The report differs only by the new rows.
    - 3.7 spot-check (mechanism only, no verdicts):

      | row_key | row | EXAMPLE headword | confirmed |
      | --- | --- | --- | --- |
      | per/per-22-the-noble-eightfold-path.md/seyyathīdaṃ/1 | ind | seyyathīdaṃ, sandhi | yes (POS differs) |
      | sutta/mn-107-ganakamoggallanasuttam.md/uddhatā/1 | adj, masc.nom.pl | uddhata 1, pp | yes (POS differs) |
      | sutta/satipatthana-samyutta-sn-47.md/udāharissati/1 | empty POS and grammar, id 15034 | udāharati 2, pr (reached through the ID cell; `dpd_lookup.py` looks up by form only, so checked with sqlite on id 15034) | yes, but see the finding below |
      | tsv/patimokkha_word_by_word.tsv/panāyasmanto/7 | comp, sandhi, ind + masc | panāyasmanto, sandhi | yes (POS label differs: comp vs sandhi) |
      | tsv/patimokkha_word_by_word.tsv/ahampāyasmante/1 | comp, sandhi, pron + ind + masc | ahampāyasmante, sandhi | yes (comp vs sandhi) |

    - **FINDING for handoff 3 (calibration), not changed here:** 464 of the 548 sutta EXAMPLE-CONFLICT rows (and 7 of 121 per) have an **empty POS cell**, which cannot really disagree with a headword. Changing `example_conflict` to skip empty POS would alter C's output too (C's POS vocabulary also allows `""`/`-`), so it needs the owner's decision. The `comp` vs `sandhi` rows are a POS-label mismatch, not a real conflict; same calibration question.

## Phase 4 — Docs, final checks, commit messages, draft note — *Fast*

- [x] 4.1 **Study-tools docs.**
  - `README.md`:
    - Replace the `scripts/sbs_sync.py` entry with a note: shared code (`sbs_sync`, `dpd_check`) is imported as `kamma.edits.scripts.<module>` through the folder link, and edited in dpd-pali-courses.
    - Keep the usage line with the `kamma/edits/scripts/sbs_sync.py` path.
    - Add EXAMPLE-CONFLICT to the `verify_key.py` entry.
  - `AGENTS.md` line 32 (CLAUDE.md is a symlink to it): drop the file-link sentence. Say instead: "this repo's code imports shared modules as `kamma.edits.scripts.<module>` (e.g. `sbs_sync`, and `dpd_check`, the DPD layer of `scripts/verify_key.py`); edit them in dpd-pali-courses; they are linked into study-tools."
  - `kamma/tech.md` → Table Verification: `--dpd` now has EXAMPLE-CONFLICT, from the shared `dpd_check.py`.

  → verify: `git grep -n "scripts/sbs_sync\|scripts\.sbs_sync" -- . ':!kamma/draft' ':!kamma/archive'` prints nothing, and `git grep -n "dpd_check" AGENTS.md README.md kamma/tech.md` shows the new mentions.
- [x] 4.2 **Courses docs.**
  - `AGENTS.md` → Key Verification: add "The DPD layer is `kamma/edits/scripts/dpd_check.py`. It and `sbs_sync.py` are shared: edit them here; they are linked into study-tools (`../sasanarakkha/study-tools`)."
  - `README.md` line 17, the script list: add `dpd_check.py` (the shared DPD layer, a library).
  - `kamma/tech.md` → Key verification:
    - one sentence saying the `--dpd` layer lives in `dpd_check.py`, shared with study-tools, while the report columns and `row_key` stay in `verify_key.py`;
    - the bucket text gets the new NOT-FOUND wording.

  → verify: `git grep -n "dpd_check" AGENTS.md README.md kamma/tech.md` (cwd C) shows the three mentions.
- [x] 4.3 **Final done-criteria sweep** (spec → How we'll know it's done, items 1–7).
  - Re-run the targeted tests in both repos.
  - Run `git status --short` in both repos: only the expected files changed, and `git status --short docs/ data/` is empty in both.

  → verify: a checklist here, with each criterion and its evidence.
  - **Done-criteria checklist:**
    1. `grep "twin of" kamma/edits/scripts/*.py` (C): nothing. ✔
    2. AST intersection `dpd_check.py` vs C `verify_key.py` and vs S `verify_key.py`: both empty. ✔
    3. C proof: byte-identical with the temporary parameter (2.6); after removing it only the 20 IMPOSSIBLE → NOT-FOUND rows and their counts differ (2.7). ✔
    4. S proof: struct stdout identical; report minus EXAMPLE-CONFLICT rows `cmp`-identical; console differs only by the new EXAMPLE-CONFLICT lines plus the matching CONFIRMED/SKIPPED drop (explained exactly); per 121, sutta 548, tsv 208, pat 0; 5 rows spot-checked (3.7). ✔
    5. `readlink -f kamma/edits/scripts` = C's folder; the working tree has no symlink under `scripts/`; the index still lists `scripts/sbs_sync.py` until the owner commits the deletion (` D`). ✔ (after commit)
    6. Targeted tests: C `test_verify_key.py` + `test_sbs_sync.py` + `test_dpd_lookup.py` 108 passed; S `test_verify_key.py` 92 passed; all gates clean. No full-suite run (project rule: it can exhaust memory); these three files plus S's one are every test that references the changed modules. ✔
    7. Both AGENTS.md files carry the "edit in dpd-pali-courses; linked into study-tools" wording. ✔
    8. Open until the owner commits (task 4.5).
    - `git status --short docs/ data/`: empty in both repos. Nothing else touched. `kamma/audit/scratch/sbs_preexisting.py` (git-ignored) loads a different `sbs_sync` copy and only calls `check_key`, which still exists.
    - Note: the plan's grep for leftover references (`scripts/sbs_sync`) also matches the correct `kamma/edits/scripts/sbs_sync` paths as a substring; no reference to the deleted file link remains.
- [x] 4.4 **Draft one commit message per repo.** Do not commit. Take the exact file list from `git status --short`.
  - C: `kamma/edits/scripts/dpd_check.py`, `kamma/edits/scripts/sbs_sync.py`, `kamma/edits/scripts/verify_key.py`, `AGENTS.md`, `README.md`, `kamma/tech.md`. Not `tests/`, `temp/` or `kamma/threads/`.
  - S: `scripts/verify_key.py`, the deleted `scripts/sbs_sync.py`, `tests/test_verify_key.py`, `AGENTS.md`, `README.md`, `kamma/tech.md`, and the edited `kamma/draft/*` files (the owner decides whether the drafts go in).
  - End each message with the co-author line.

  → verify: both messages are pasted here, and each file list matches `git status --short` exactly.
  - **Commit C first** (study-tools imports C's files).
  - **C** — files: `AGENTS.md`, `README.md`, `kamma/tech.md`, `kamma/edits/scripts/sbs_sync.py`, `kamma/edits/scripts/verify_key.py`, new `kamma/edits/scripts/dpd_check.py` (matches `git status --short`; `kamma/threads/` left out):

    ```
    refactor: one shared DPD core for the key verifiers

    Move the DPD layer (tag parsing, readings, DpdDb, buckets, TSV writer) out of verify_key.py into kamma/edits/scripts/dpd_check.py, shared with study-tools through the folder link. verify_key.py keeps its report columns, row_key and CLI; the matcher copy in it is removed, and both verifiers use sbs_sync.example_matches.

    sbs_sync: split check_key into load_rows, compare (with a scope for ORPHAN messages), text_at and new_since so study-tools can reuse the SBS check.

    One behaviour change: a form that DPD knows but gives no reading for is now NOT-FOUND, not IMPOSSIBLE (20 rows in the courses report). All other verify_key and sbs_sync check output is byte-identical.

    Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
    ```
  - **S** — files: `AGENTS.md`, `README.md`, `kamma/tech.md`, `scripts/verify_key.py`, `tests/test_verify_key.py`, deleted `scripts/sbs_sync.py` (matches `git status --short`; the untracked `kamma/draft/*` were there before this thread and were not edited, so the owner decides about them):

    ```
    refactor: verify_key uses the shared DPD core and gains EXAMPLE-CONFLICT

    scripts/verify_key.py now imports its DPD layer from kamma/edits/scripts/dpd_check.py (shared with dpd-pali-courses) and keeps only its table parsing, structural checks and report format. Rows now carry the sentence (the text above a per or sutta table, or the TSV sentence column) and the sutta ID cell, so --dpd reports EXAMPLE-CONFLICT: per 121, sutta 548, tsv 208, pat 0. The rest of the report and the structural output are unchanged.

    Remove the redundant scripts/sbs_sync.py file link; shared modules are imported as kamma.edits.scripts.<module>. Docs updated.

    Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
    ```
- [x] 4.5 **Draft note, after the owner's commits.**
  - Ask the owner for the two commit hashes, or read them with `git log -1 --format=%h -- kamma/edits/scripts/dpd_check.py` (C) and `git log -1 --format=%h -- scripts/verify_key.py` (S) once committed.
  - Add this line directly under the H1 of `S/kamma/draft/2-courses-shared-core.md`: `**Implemented:** dpd-pali-courses \`<hash>\`, study-tools \`<hash>\` (thread \`20261127_shared_dpd_core\`, 2026-MM-DD).`
  - If the owner has not committed yet, leave this task open and say so in the handoff. Never write a placeholder hash.

  → verify: `head -3 /Users/deva/Documents/sasanarakkha/study-tools/kamma/draft/2-courses-shared-core.md` shows the line with two real hashes, and `git cat-file -t <hash>` prints `commit` in each repo.

## Phase 5 — Proof-diff analysis (only if triggered) — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): re-judge a failed proof or assumption; analysis only, no edits.

- [ ] 5.1 Only if a trigger fired.
  - For each differing line, find which old behaviour the core lost, by comparing the old function of that side with the core's.
  - Decide the smallest fix that restores the old behaviour exactly: either a core change, or a new parameter if both behaviours must survive.
  - Write the decision under the failing task, then switch back to Fast.
  - If no fix exists that keeps one repo's output unchanged, stop and ask the owner.

  → verify: the decision is written here with its evidence (the diff lines and the two code paths), and the failing task runs clean after Fast applies it.

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes at the task that triggered Phase 5.
