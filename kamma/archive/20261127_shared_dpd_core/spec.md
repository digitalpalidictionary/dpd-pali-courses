# Spec: one shared DPD core for the two key verifiers, and a reusable SBS check

**Thread:** `20261127_shared_dpd_core` (chore / refactor across two repos). It lives in dpd-pali-courses and edits **dpd-pali-courses** (C) and **study-tools** (S); the owner allowed changes in both.
**Source handoff:** `/Users/deva/Documents/sasanarakkha/study-tools/kamma/draft/2-courses-shared-core.md` (background: `0-overview.md` in the same folder).
**Paths:** C = `/Users/deva/Documents/dpd-pali-courses`; S = `/Users/deva/Documents/sasanarakkha/study-tools`; DPD DB = `/Users/deva/Documents/dpd-db/dpd.db` (read-only here).

## Overview

Each repo has its own `verify_key.py`, and the two are a fork: S's copy (1003 lines, `80ce02c1`) was adapted from C's (940 lines, `ce99ea08`), and neither file names the other. C's verifier also holds a copy ("twin") of the example matcher in `sbs_sync.py`. Owner rule: code both repos need lives **once** in `C/kamma/edits/scripts/`, and S reaches it through its existing folder symlink. Each repo keeps locally only what depends on its own file formats.

This thread:
1. creates `C/kamma/edits/scripts/dpd_check.py`, one DPD layer for both verifiers;
2. turns both `verify_key.py` files into front ends of it;
3. splits `sbs_sync.check_key` into reusable parts (`load_rows`, `compare`, `text_at`, `new_since`) for S's future `scripts/sbs_check.py` (handoff 4);
4. gives S the EXAMPLE-CONFLICT bucket;
5. unifies one rule: a form that DPD knows but gives no reading for is NOT-FOUND in both repos.

Apart from that one rule, C's output must not change by a single byte. S's output must not change except for the new EXAMPLE-CONFLICT rows.

## Current behaviour (verified 2026-11-27)

- **Links and imports.**
  - Handoff 1 is done (`acf0c7f9`). S has the folder symlink `kamma/edits/scripts` → `../../../../dpd-pali-courses/kamma/edits/scripts`, and a tracked file symlink `scripts/sbs_sync.py` (mode 120000) for `from scripts.sbs_sync import …`.
  - **The file link is redundant.** Both repos have an editable install (`_editable_impl_*.pth` adds the repo root to the import path). So `import kamma.edits.scripts.sbs_sync` works as a namespace package (no `__init__.py` anywhere in `kamma/`), in both repos and from any working directory. Tested.
  - pyright resolves `from kamma.edits.scripts.sbs_sync import example_matches` in S, and its negative control (an unknown name) errors. pyrefly reports nothing either way.
  - Nothing in S's code imports `scripts.sbs_sync`. Only README.md lines 77–78 and AGENTS.md line 32 mention it.
  - `tools/printer.py` is byte-identical in both repos. `CLAUDE.md` is a symlink to `AGENTS.md` in both repos.
- **The two DPD layers (AST diff).**
  - Byte-identical: `Tag`, `Reading`, `pos_agrees`, `bare_root`, `write_report`, `open_db`, `split_cells`.
  - Diverged: `reading_matches`, `DpdDb`, `classify_row`, `eligible_word`, `key_pos_tokens`, `report_line`, `sort_key`, `run_dpd`, …
  - Only in C: `parse_key_tag`, `example_conflict`, `headword_key_pos`, and the matcher copy (`norm`, `strip_item_marks`, `example_coverage`, `example_matches`, `EXAMPLE_MIN_WORDS`, `EXAMPLE_COVERAGE`).
  - Only in S: `parse_tag(cell, dialect)`, `norm_token`, `NORM`, `dpd_grammar_problems`, `_dialect`.
- **Measured on real rows.** C has 10 144 key rows. S has 6 984 per, 11 716 sutta, 5 537 pat and 5 537 tsv rows.
  1. **Tag parsing.** S's `parse_tag(cell, "tag")` returns the same tag as C's `parse_key_tag` on all 10 144 C grammar cells. S's vocabulary is a superset: `ins`, `1/2/3`, `refl`/`reflex`, a trailing `?`, and simple `pp/prp/ptp` tags.
  2. **POS tokens.** The two `key_pos_tokens` differ on 72 C cells (`verb.pass`: C splits on `.`) and 68 S cells (`noun\>adj`, `pp/adj`: S splits on `/ \ > :`). One tokenizer gives **0 differences on every row of both repos**: C's step first (a spaced ` / ` becomes a space), then split on `\s+or\s+|[,;:+./\\>\s]+`.
  3. **Empty readings.** When the DPD `lookup` row exists but yields no readings (`[]`), C buckets the row IMPOSSIBLE (its test is `readings is None`), and S buckets it NOT-FOUND (`not readings`). This affects 153 eligible C rows (e.g. `seyyathāpi`; only rows with a parsable tag get a form bucket) and 36/209/331/331 S rows.
  4. **Roots.**
     - C checks a root only when a row has 5 cells. The format is `√kar･7 …`, with the group inside the cell.
     - S checks a root only for the `dpd` dialect (pat/tsv). The format is `√kar (gloss)`, with the group in a separate `root_gp` column (it may be empty or non-numeric). S also reports the expected DPD roots (`dpd_roots` column).
  5. **`strip_annotations`.** S's version also removes `{…}`. C cells should contain none, because C's clean-markup rule forbids `{: … }`.
- **Report formats differ by design.**
  - C's columns are `row_key course file line section item occ word pos grammar root gloss sentence translation check bucket dpd_readings`. Its `row_key` is a contract with the sentence-review threads (`kamma/tech.md` → Key verification).
  - S's columns are `row_key source file line word pos grammar root check bucket dpd_readings dpd_roots`.
  - Console lines end with a timing (`0.000`), so stdout is compared with the timings masked.
- **S's page layout.**
  - per pages: the Pāli line is the text block above each table; the bold English line follows the table.
  - Sutta pages: one or more Pāli paragraphs sit above each table, bounded by a heading, `---` or a bold English paragraph. Tables have an `ID` column holding the DPD headword id (corrected in Phase 3: 6 138 of 11 716 sutta rows have one, 2 579 distinct ids, 6 131 of them exist in `dpd_headwords`; the original "3 135" was a measurement error and changes no design). `page_rows` does not read it, because `HEADER_ALIASES` has no `id`.
  - pat pages: the Pāli line is a `##` heading, and the pages are generated from the TSV.
  - The TSV has a `sentence` column with `<b>word</b>`. 1 235 TSV rows have an empty `pos` and are skipped (translation rows).
- **The kallaṃ fixture is real.** DPD 20715 `kallaṃ` (pos `ind`) has `example_1` = "yaṃ pan'āniccaṃ dukkhaṃ vipariṇāmadhammaṃ, <b>kallaṃ</b> nu taṃ samanupassituṃ …". SN22.59 (`docs/6-pali-class/suttas/sn-22/22-59.md`) has `| 20715 | kallaṃ | ind | +inf | …`.
- **SBS groups** (owner, 2026-11-27).
  - `class_*` belongs to C's keys; `sbs_*_1`/`sbs_*_2` to S's `sbs-per-analysis/`; `discourses_*` to S's `suttas/`.
  - `pat_*` is **not** S's data. S's Pātimokkha TSV is the single source for its pages and for the Anki export, so it has no SBS side.
  - Only `class` has a translation column. `sbs_chant_eng_N` is a chant title, not a translation.
- **`sbs_sync.check_key(con, text, cls, label)`.**
  - It runs SQL on `class_*` and calls `parse_key` inside.
  - Its ORPHAN message contains `class {cls}`.
  - TRANS fires only when a key sentence has a translation, the match is exact, and the DB translations differ. So a front end that builds Sentences with `translation=""` never gets TRANS.
  - `cmd_check` does the `--since` work inline: a `git show` call plus a set filter on `_ikey`.
- **Tests.**
  - C's `tests/` is git-ignored (local only). `tests/test_verify_key.py` (31 tests) loads the script by path with `importlib` and uses `vk.example_coverage`, `vk.example_matches`, `vk.strip_item_marks`, `vk.parse_key_tag`, `vk.DpdDb`, `vk.classify_row`, `vk.Reading`, `vk.Row` and `vk.write_report`. `tests/test_sbs_sync.py` has 28 tests.
  - S's `tests/test_verify_key.py` (tracked, 42 tests) imports `from scripts.verify_key import …`, including DPD names that will move.
- C's git status was clean at planning time.

## What it should do

### Core/local table (architecture decision; approved by the owner 2026-11-27)

`dpd_check.py` is a **library**. It has no CLI and no printing, never uses `Path(__file__)`, and imports nothing from the sibling scripts. It takes rows, a DB connection and the example matcher as arguments.

| Name(s) | Where | Reason |
| --- | --- | --- |
| Tag-parse vocabulary: `TENSES`, `GENDERS`, `CASES`, `NUMBERS`, `PERSONS`, `MODIFIERS`, `POS_WORDS`, `SIMPLE_GRAMMAR`, `DPD_TAG_TOKENS`, `NORM`, `PLUS_CASE`, `FOOTNOTE_RE`, the `_G`…`_POS` fragments, `INFLECTION`, `VERB` | **core** (S's superset) | `parse_tag` needs them, and they were measured equal on all C cells. S's structural layer **imports** them from the core instead of keeping its own copy. |
| C's gating vocabulary (`POS_WORDS`, `INFLECTION`, `VERB`, `STEM`, `SIMPLE_GRAMMAR`, `COMPOUND_*`, `ROOT_FORMAT`, `ROOT_APPLIES`) | **C only** | C's structural gate is deliberately stricter: it rejects `ins`, `3` and `?`. These are constants, not functions, and keep their names. |
| `STEM`, `COMPOUND_ALLOWED`, `ROOT_FORMAT`, `ROOT_CELL`, `ENGLISH_STOPWORDS`, `GRAMMAR_CORE`, `PALI_ASCII` | **S only** | Only S's structural checks and root parsing use them. |
| `strip_annotations` (S's version, which also removes `{…}`), `split_cells` (identical in both) | **core** | `parse_tag` uses `strip_annotations`. C's structural checks import it too; the C proof confirms no change. `split_cells` is identical code that both repos need, so it gets one home. |
| `Tag`, `Reading`, `slot`, `norm_token`, `parse_tag(cell, dialect)` | **core** | `dialect` is `tag` (dotted tags, both repos) or `dpd` (S's `masc nom sg of …`). C's `parse_key_tag` is deleted; its calls become `parse_tag(cell, "tag")`. |
| `reading_matches`, `eligible_word` (+ `SKIP_WORD_CHARS`), `pos_agrees`, `bare_root`, `NONINFLECTING` | **core** | The union of both versions. The `pp/prp/ptp` branch never fires for C's tags. |
| `key_pos_tokens` (the one measured tokenizer) | **core** | 0 differences in both repos. S's structural `pos_tokens` stays local: it is a vocabulary check with its own split. |
| `NOUN_POS`, `VERB_POS`, `HOMONYM_RE`, `headword_key_pos`, `example_conflict` | **core** | Taken from C. They differ from `sbs_sync`'s own `NOUN_POS`/`VERB_POS`/`pos_ok`. Unifying them changes `sbs_sync check` output, so it is deferred to handoff 4 (added to its draft). |
| `DpdDb` (with `example_headwords(word, sentence, extra_ids)`), `open_db(path, matches)` | **core** | The union: C's example cache plus S's reset of `_last_form`. The reset does not affect C's output, because `form_roots` and `example_headwords` run only after a successful lookup. The matcher is **passed in** (`matches: Callable[[str, str], bool]`). |
| `DpdRow` protocol, `DpdFinding[R]` (with `roots`), `classify_row`, `status_of`, `classify_rows`, `BUCKETS` | **core** | `classify_rows` returns `(findings, Counter)`, and the front ends print. `BUCKETS` is the console order: `IMPOSSIBLE, AMBIGUOUS, NOT-FOUND, ROOT-MISMATCH, EXAMPLE-CONFLICT, CONFIRMED, SKIPPED`. |
| `write_tsv(path, columns, rows)` | **core** | The identical body of both `write_report`s, plus the tab/newline cleanup that both `report_line`s do today. |
| `REPORT_COLUMNS`, `report_line`, `sort_key`, `row_key`/`Row.key`, `write_report(findings, path)` (a thin wrapper on `write_tsv`), `run_dpd`, `report`, `main`, `DEFAULT_DPD`, `DEFAULT_REPORT` | **local, both** | Report columns and row keys are per-repo contracts; the CLI and printing belong to the front ends. This departs from the handoff, which listed `report_line`/`sort_key`/`write_report` as core. |
| `Finding`, `Row`, `Doc`, `clean_word`, the parsers (`parse_doc`, `page_rows`, `tsv_rows`, `block_above`, …), all `check_*` / `*_problems` | **local** | Format-specific. |
| `dpd_grammar_problems`, `_dialect`, `Source`/`SOURCES` | **S only** | Structural checks and the source table. |
| `parse_doc`, `check_numbering*`, `check_words`, `COURSES`, `load_pairs`, `course_rows` | **C only** | C's numbering check and key parser. |
| The matcher (`norm`, `strip_item_marks`, `example_coverage`, `example_matches`, `EXAMPLE_MIN_WORDS`, `EXAMPLE_COVERAGE`) | **`sbs_sync.py` only** | The copy in C's `verify_key.py` is deleted, and the "twin" comments are removed from both files. Each front end imports `example_matches` from `kamma.edits.scripts.sbs_sync` and passes it to `open_db`. |

**Imports.** Both front ends use the same lines:
- `from kamma.edits.scripts.dpd_check import …`
- `from kamma.edits.scripts.sbs_sync import example_matches`

No file symlink, no `pyproject.toml` change, no `sys.path` code. S's redundant `scripts/sbs_sync.py` link is deleted.

**Row protocol** (`DpdRow`, read-only properties; both `Row` dataclasses satisfy it):

| Property | C `Row` | S `Row` |
| --- | --- | --- |
| `word` | existing (`clean_word(cells[0])`) | existing field |
| `pos` | **new** property: `cells[1]` | existing field |
| `grammar` | **new** property: `cells[2]` if there are more than 2 cells, else `""` | existing field |
| `sentence` | existing field | **new** field (see below) |
| `headword_ids` | **new** property: `()` | **new** field: the sutta `ID` cell as `(int,)` when it is all digits, else `()` |
| `dpd_root` | **new** property: `("√"+name, group)` from C's `ROOT_CELL` if the row has 5 cells and the pattern matches, else `None` | **new** property: `("√"+name, root_group)` from S's `ROOT_CELL` if the source's dialect is `dpd`, else `None` |

The core's root rule:
- Look up `groups = root_groups.get(name)`.
- The root is bad if `groups is None`, or if a group is given and it is non-numeric or not in `groups`.
- After that comes the form-root check, as today.

This reproduces both repos exactly.

**Parameters, not branches on the repo:**
- `dialect`: C always passes `tag`; S passes each source's dialect.

**The one rule that is unified (owner, 2026-11-27):** a form whose DPD lookup row yields no readings is **NOT-FOUND** in both repos. This is S's current rule. C's IMPOSSIBLE with an empty readings list claims a tag conflict where DPD simply has no reading for the form. The proof runs in two steps:
1. Prove byte-identity with C's old behaviour, kept behind a temporary parameter.
2. Remove the parameter, and re-prove that C's report differs **only** in the bucket of those rows (IMPOSSIBLE → NOT-FOUND, empty `dpd_readings`), with the matching console counts.

C's docstring and its `kamma/tech.md` bucket text say: "NOT-FOUND: the form is not in DPD, or DPD has no reading for it".

### New fields on S's `Row` (filled by `page_rows` / `tsv_rows`)

- **`sentence`.**
  - per and sutta pages: the text block directly above the row's table (`block_above`). It walks up from the table, skips blank lines, and collects non-blank lines until a boundary or the start of the file. Boundaries are a heading (`#`), a table line (`|`), `---`, and a bold-only line `**…**`. Paragraphs are joined with `\n`.
  - pat pages: `""`. Their Pāli is a `##` heading, which is a boundary, so this happens without a special case. It is verified, because the TSV carries the same rows and EXAMPLE-CONFLICT would otherwise be doubled.
  - TSV: the `sentence` column.
- **`headword_ids`.** Read from the `ID` column of sutta tables. That column is found **separately** from `HEADER_ALIASES`, because adding `id` there would change which tables count as having a header.
- **Not added:** a source label. Handoff 4 owns the source mapping (`META`) and adds it (noted in its draft).

### `sbs_sync.py`

- **`load_rows(con, group, where, params)`.**
  - It returns tuples `(id, lemma_1, pos, source, example, translation_or_"", example_1, example_2)` for any group in `GROUPS`.
  - It always filters on `example != ''`, joins `sbs s` with `dpd_headwords h on h.id = s.id`, and takes the group's `*translation*` column, or `''` if the group has none.
  - For `group="class", where="s.class_anki = ?", params=(cls,)` it must return the same rows in the same order as today's query.
- **`compare(sentences, rows, label, scope) -> (issues, summary)`.**
  - It holds today's pairing and issue logic, unchanged, except that `scope` replaces `class {cls}` in the ORPHAN message (C passes `f"class {cls}"`).
  - Docstring: TRANS needs a key translation, so Sentences built with `translation=""` (groups without a translation column) never give TRANS.
- **`check_key`** stays as a thin wrapper.
- **`text_at(path, rev) -> str`** runs `git show` and raises `ValueError(stderr)` on failure. **`new_since(issues_now, issues_then) -> list[Issue]`** filters by `_ikey`. `cmd_check` uses both and prints the same messages as today.
- **Docstrings and comments.** `Sentence`'s docstring says "study-tools builds this too; keep the fields stable". The "twin" comments are removed.
- **Not added:** the `backup` subcommand (deferred to handoff 5/6 by the owner).

### Tests

- **C** (git-ignored, local).
  - Update the moved names in `tests/test_verify_key.py`: the matcher comes from `kamma.edits.scripts.sbs_sync`; `vk.parse_key_tag(x)` becomes `dpd_check.parse_tag(x, "tag")`; `DpdDb` and `classify_row` use their new signatures.
  - Add a test for the unified empty-readings rule.
  - `tests/test_sbs_sync.py` gains tests for: `load_rows` (`class` with a translation, `discourses` without); `compare` with `translation=""` giving no TRANS; the ORPHAN `scope`; `new_since`; `text_at` on a bad rev.
- **S.** `tests/test_verify_key.py` imports the moved names from `kamma.edits.scripts.dpd_check`. New fixtures:
  - SN22.59 `kallaṃ` as `adj`/`nt.nom.sg` gives EXAMPLE-CONFLICT; as `ind` it gives none; the `adj` row with an unrelated sentence gives none.
  - The sutta-ID path.
  - One per row and one TSV row, each with a positive and a negative case.
  - `page_rows` fills `sentence` and `headword_ids`.
  - Header detection is unchanged for an `ID` + `Pāli` table.

### Docs

- **S.**
  - The `scripts/verify_key.py` docstring bucket list gains EXAMPLE-CONFLICT.
  - README: replace the `scripts/sbs_sync.py` entry, and add EXAMPLE-CONFLICT to the `verify_key.py` entry.
  - `kamma/tech.md` → Table Verification.
  - AGENTS.md line 32: drop the file-link sentence, and say that shared modules are imported as `kamma.edits.scripts.<module>`, are edited in dpd-pali-courses, and are linked into study-tools.
- **C.**
  - AGENTS.md → Key Verification: `dpd_check.py` and `sbs_sync.py` are shared; edit them here; they are linked into study-tools.
  - README line 17: add `dpd_check.py`.
  - `kamma/tech.md` → Key verification: one sentence on `dpd_check.py`, plus the NOT-FOUND wording.
  - The `verify_key.py` docstring NOT-FOUND wording.
- **After the owner commits:** a note at the top of `S/kamma/draft/2-courses-shared-core.md` naming the two commits that implemented it.

## Assumptions & uncertainties

- **Assumed:** C's structural output is unchanged when it uses the core's `strip_annotations`. Not measured; the proof decides.
- **Assumed:** `load_rows` returns rows in the same order as the old query (same join and where clause, no ORDER BY). The `check` proof on all 29 key files decides.
- **Assumed:** every pat-page row gets an empty `sentence`. Task 3.3 checks it.
- **Uncertain:** how many EXAMPLE-CONFLICT rows S gets, and how precise they are. A multi-paragraph sutta block raises the chance that a DPD example matches a different paragraph. This thread only reports counts per source and spot-checks 5. Calibration and verdicts are handoff 3.
- **Uncertain:** whether pyrefly in S warns on the namespace import. Today it reports nothing.
- **Fragility:** the imports depend on the editable install, so a fresh clone needs `uv sync`. Both repos already depend on it: `scripts` and `tools` are hatch packages.

## Constraints

- No DB writes. No changes under `docs/`, `data/`, or to any TSV in either repo.
- **Python gate** on each touched file, in its own repo:
  - `uv run ruff check --fix <file>`
  - `uv run ruff format <file>`
  - `uv run pyright <file>`
  - `uv run --with pyrefly pyrefly check --min-severity warn <file>`
  - targeted `uv run pytest tests/<file> -v`; never the whole suite.

  Shared files (`dpd_check.py`, `sbs_sync.py`) are gated **only from C**. Never run ruff on S's `scripts/` or `kamma/edits/scripts/` as folders; ruff would follow the links.
- **Proofs.** C's proof must be byte-identical, except for the one approved empty-readings change in its own step. S's must be identical except for the EXAMPLE-CONFLICT rows. If anything else differs, fix the core; never accept the new output.
- **No commits by the agent.** Draft one commit message per repo. In C, `tests/`, `temp/` and `kamma/archive/` are git-ignored, and `kamma/threads/` is untracked but not ignored, so leave it out of the file list.
- New `.py` files start with a one-sentence purpose docstring.

## How we'll know it's done

1. `grep -n "twin of" kamma/edits/scripts/*.py` (C) prints nothing.
2. An AST name diff shows that no function or class defined in `dpd_check.py` is also defined in either `verify_key.py`.
3. **C proof.** The before vs after outputs of these commands, compared with the timings masked:
   - `verify_key.py --course all` (stdout);
   - `--course all --dpd --report <file>` (stdout and the report);
   - `sbs_sync.py check <f>` and `check <f> --since HEAD~15` for all 29 files in `docs/bpc_key/` + `docs/ipc_key/`;
   - one bad-`--since` run.

   They are byte-identical with the temporary parameter. After it is removed, the only differences are the IMPOSSIBLE → NOT-FOUND rows and their counts.
4. **S proof.**
   - `uv run python scripts/verify_key.py` stdout is identical.
   - For `--dpd --report <file>`, the report minus its EXAMPLE-CONFLICT rows is byte-identical, and stdout differs only by the new EXAMPLE-CONFLICT count lines.
   - The EXAMPLE-CONFLICT counts are reported per source (pat = 0), and 5 rows are spot-checked with `dpd_lookup.py --sentence`.
5. In S: `readlink -f kamma/edits/scripts` points at C's folder, and S tracks no symlink under `scripts/`.
6. All gates pass, and the targeted tests pass: C's `test_verify_key.py` and `test_sbs_sync.py`, and S's `test_verify_key.py`.
7. Both AGENTS.md files name the shared modules with "edit in dpd-pali-courses; it is linked into study-tools".
8. After the owner commits, S's draft 2 carries an "Implemented in" note with both commit hashes.

## What's not included

- `sbs_sync.py backup` (deferred by the owner to handoff 5/6).
- S's `scripts/sbs_check.py`, the source label, `META`, and unifying `sbs_sync.pos_ok` with `headword_key_pos` (all handoff 4).
- Re-judging rows, verdicts, and calibrating the 0.80/4 thresholds on S's data (handoff 3).
- Any `pat_*` SBS work (not S's data).
- The shared guide, rules and skill (handoff 6). A single verifier CLI for both repos.
