# Plan: better checks in the audit and edit scripts

Thread `20261231_skill_improvements`. Spec: `spec.md` in this folder. The owner confirmed the spec and approved this plan on 2026-12-31. Not tied to a GitHub issue. Based on commit `328a195c`.

## How to work with this plan

The whole change is already written. It was tested on 31 December in a copy of the repo with the real data, and lies in `patches/`, one patch for each step. The work is: apply a patch, run the check, compare with the expected result.

- Run everything from the root of dpd-pali-courses, unless a step names another repo. In the commands, `$T` is `kamma/threads/20261231_skill_improvements` (set it in the same call: `T=kamma/threads/20261231_skill_improvements`).
- Apply a patch: first `git apply --check $T/patches/<name>.patch` (prints nothing if it fits), then the same without `--check`. Nothing is staged.
- If a patch does not fit, somebody has changed the file since. Make the change by hand from the text of the patch, keep the other change, and note it under the task.
- The numbers are from 31 December. If keys, cards or rows have changed since, the rule of the step counts and not the number; note the new number.
- Nothing is edited in study-tools (`../sasanarakkha/study-tools`), in dpd-db (`../dpd-db`), in `docs/` or in the database.
- Never run the full test suite. "Linters" means the four commands in `AGENTS.md` → Pre-Completion Validation. No commit before the owner asks for it.

## Architecture Decisions

1. **Notes name row numbers, and the check looks for these numbers.** The search for words and its two special cases go away. A number is never used again, so it cannot point to a wrong row.
2. **Numbers first, script second (Phase 2).** The old check passes over a note with numbers, the new one fails on a note without them. In this order the check fails in no repo at any time.
3. **One commit for everything,** when the owner asks. The scripts are linked, so other repos see every change at once.
4. **`SAME CELL` is a list, not a failure.** There are 94 such pairs today; they are merged when a class is applied.
5. **The translation of a sentence stays one text,** its lines joined with a line break, because study-tools uses the same class. Several sentences are put together only to compare a translation; the pairing for the other findings does not change.
6. **Left out on purpose:** a rule for keys with two versions of a translation, and columns of the Pātimokkha table for `SAME CELL`.
7. **No task for the owner's decisions,** because no course text and no notation changes.

## New wording in the guides

| File and place | New text |
| --- | --- |
| `kamma/audit/audit-guide.md`, "One cell, one row" | added: "`verify_rows.py` lists them for Markdown sources (`SAME CELL`); in a TSV, look for them by hand." |
| same, Apply one unit, step 8 | instead of taking out the whole note: "Take the numbers of the deleted rows out of the notes in the decisions file (`kamma/edits/common.md` → Record of decisions): `uv run python kamma/edits/scripts/decisions.py check` names them, and must exit 0." |
| same, Scripts, `verify_rows.py` | added: "A `.tsv` is read as a table, and the number of a footnote mark is ignored." Changed: "Reports `NOT FOUND`, `WRONG LINE` and `NO SOURCE` (the `Location` names no existing file), and exits 1 on any of them. Also lists pairs of rows on the same cell (`SAME CELL`, → Row format), which do not count as a failure." |
| `kamma/edits/common.md`, Record of decisions | new point: "**Places that wait in open audit rows.** A decision that is not applied everywhere yet can say so with the numbers of the rows: `(open audit rows 23-72, 24-45 until applied)`. When a row is deleted, take its number out, and the whole note with the last number. `decisions.py check` reports a note without a number, and a number that is no open row." |
| same, Steps, step 8 | added: "Take the numbers of the removed rows out of the notes in the decisions file: `uv run python kamma/edits/scripts/decisions.py check` must exit 0." |
| same, first paragraph | added: "dpd-db links `kamma/edits/scripts/` too, with its own decisions file; its guide uses `decisions.py`, `feedback.py` and `sbs_sync.py`. After a change to one of these, check that it still works there." |
| `kamma/edits/guide.md`, class 1 rule | added: "`sbs_sync.py check` leaves the class out." |
| `AGENTS.md`, Shared by symlink | added after `kamma/edits/scripts/`: "(dpd-db, `../dpd-db`, links it too)" |
| `README.md`, the three scripts | the same facts, in short |

## Numbers of the notes

In `kamma/audit/decisions.md`, 16 notes with 58 numbers. Each number was compared with its row. (57 at first; the review added 26-29.)

| Decision | Open audit rows |
| --- | --- |
| Many classes: name of the Anki grammar deck | 23-72, 24-45, 25-46, 27-42 |
| Many classes: `aññadatthu` | 28-45 |
| Many classes: `tad`, `etad`, `yad`, `sat` | 19-18, 23-12, 23-22, 28-36 |
| Many classes: passive and causative | 09-49, 13-48, 14-61, 15-23 |
| Many classes: `vitakka`, `vicāra` | 26-29, 26-57 |
| Many classes: `evaṃ` and `atha kho` | 06-34, 08-48, 21-45, 21-46, 22-50, 22-51, 23-81, 24-53, 25-31, 25-52, 25-53 |
| Many classes: numerals | 19-16, 23-82, 25-54, 26-28, 28-24 |
| Many classes: `ubho` | 15-24, 28-28 |
| Many classes: `yāvadeva` | 24-52 |
| Many classes: apostrophe inside a compound | 06-36, 07-38, 08-50, 09-51, 10-52, 11-52, 14-62, 15-26, 18-39, 19-42, 20-45, 21-47, 22-53, 23-85, 25-57, 26-62, 28-52, 29-54 |
| Class 10: `purato`, `pacchato` | 10-49 |
| Class 11: `‘so loko so attā` | 11-50 |
| Class 13: `uddhaṃ`, `adho` | 13-49 |
| Class 14: `dukkhasamudayaṃ` | 14-31 |
| Class 22: `ay`, `av` and `āy`, `āv` | 22-49 |
| Class 22: `kiñcimattaṃ` | 22-48 |

## Model Strategy

| Phase | Tier | Suggested model | Effort | Reason |
| --- | --- | --- | --- | --- |
| 1 `verify_rows.py` | Fast | Sonnet | medium | ready patches, fixed results |
| 2 Notes and `decisions.py` | Fast | Sonnet | medium | ready patches, fixed results |
| 3 `sbs_sync.py` | Fast | Sonnet | medium | ready patches, fixed results |
| 4 Documents and final check | Pro | Opus | high | reading the guides against the scripts needs judgment; `/kamma:3-review` can follow on the same model and effort |

## Phase 1 — Audit rows, `verify_rows.py` (R6, R7, R8) — *Fast*

- [x] **1.1 Failing tests.** Baseline first: `uv run pytest tests/test_decisions.py tests/test_sbs_sync.py tests/test_verify_key.py tests/test_missing_dpd_db.py -q` (165 passed). Then apply `1a_rows_tests.patch`: the new `tests/test_verify_rows.py`, and its name in the test lists of `.github/workflows/deploy_site.yaml` and `release_class.yaml`.
  → verify: `uv run pytest tests/test_verify_rows.py -q` gives 6 failed, 9 passed. Paste the output here before 1.2. The six: the missing source file, the quotation marks, the record on two lines, the footnote number (twice), the two rows on one cell.
  Result: baseline 165 passed; then 6 failed, 9 passed: `test_a_row_without_a_source_file_fails`, `test_a_tsv_is_read_as_a_table` (quotation marks, two-line record), `test_the_number_of_a_footnote_mark_does_not_matter` (twice), `test_two_rows_on_the_same_cell_are_listed_and_do_not_fail`.
- [x] **1.2 Fix.** Apply `1b_rows_fix.patch`: `kamma/audit/scripts/verify_rows.py`, the second quote of row 23-16 in `kamma/audit/classes/class_23.md`, `kamma/audit/audit-guide.md`, `README.md`.
  → verify: the same test file gives 15 passed. `uv run python kamma/audit/scripts/verify_rows.py docs kamma/audit/classes/class_*.md | tail -1` gives `OK 1461  FAIL 0`, 0 rows without a source file, 94 pairs.
- [x] **1.3 Planted errors and the units of study-tools.** `planted.md` in this folder has five rows in real form: two right quotes with quotation marks, a wrong quote, a wrong line, a wrong file name.
  → verify: `uv run python kamma/audit/scripts/verify_rows.py ../sasanarakkha/study-tools/data $T/planted.md` exits 1 with `OK 2  FAIL 2`: line 5 `NOT FOUND`, line 6 `WRONG LINE`, line 7 `NO SOURCE`. In study-tools, `uv run python kamma/audit/scripts/verify_rows.py data kamma/audit/units/patimokkha.md` gives `OK 691  FAIL 0`; root `docs/6-pali-class` with `kamma/audit/units/per-52.md` gives `OK 42  FAIL 0`; root `.` with the same file exits 1.
- [x] **1.4 Check of the phase.**
  → verify: linters for `kamma/audit/scripts/verify_rows.py` and `tests/test_verify_rows.py`: no finding.

## Phase 2 — Notes on open rows, `decisions.py` (R1) — *Fast*

- [x] **2.1 Failing tests.** Apply `2a_notes_tests.patch` (`tests/test_decisions.py`).
  → verify: `uv run pytest tests/test_decisions.py -q` gives 7 failed, 37 passed. Paste the output here before 2.2.
  Result: 7 failed, 37 passed: `test_check_compares_the_row_numbers_of_a_note` (3), `test_check_reads_the_rows_of_a_unit` (per-03, sn22.59), `test_check_does_not_take_per_30_for_per_03`, `test_a_note_on_many_units_names_rows_of_each`.
- [x] **2.2 Numbers into the notes.** Apply `2b_notes_numbers.patch` (`kamma/audit/decisions.md`; the table above).
  → verify: `uv run python kamma/edits/scripts/decisions.py check`, still the old script, exits 0.
- [x] **2.3 Fix.** Apply `2c_notes_fix.patch`: `kamma/edits/scripts/decisions.py`, `kamma/audit/audit-guide.md`, `kamma/edits/common.md`, `README.md`.
  → verify: the test file gives 44 passed. `uv run python kamma/edits/scripts/decisions.py check` exits 0 here, in study-tools and in dpd-db. If it names a number, that row was applied in the meantime: take the number out of the note.
- [x] **2.4 Trial with a deleted row,** in a copy: `mkdir -p temp/skill_improvements/kamma/audit && cp -R kamma/audit/decisions.md kamma/audit/classes temp/skill_improvements/kamma/audit/ && sed -i '' '/^| 23-72 /d' temp/skill_improvements/kamma/audit/classes/class_23.md`, then `cd temp/skill_improvements && uv run python ../../kamma/edits/scripts/decisions.py check`.
  → verify: exit 1 and one finding, "no open audit row 23-72".
- [x] **2.5 Check of the phase.**
  → verify: linters for `kamma/edits/scripts/decisions.py` and `tests/test_decisions.py`: no finding.

## Phase 3 — Check of the SBS cards, `sbs_sync.py` (R5) — *Fast*

- [x] **3.1 Failing tests.** Apply `3a_sbs_tests.patch` (`tests/test_sbs_sync.py`).
  → verify: `uv run pytest tests/test_sbs_sync.py -q` gives 10 failed, 45 passed. Paste the output here before 3.2.
  Result: 10 failed, 45 passed: `test_split_sentence_tables_join_translation`, `test_translation_is_the_first_bold_paragraph_that_is_no_word_analysis` (several lines, word analysis first), `test_check_allows_either_case_only_at_the_start_of_a_key_line` (2), `test_check_compares_a_card_of_several_key_sentences` (same, differs), `test_since_reports_a_sentence_that_differs_in_another_way_than_before` (translation, Pāli), `test_check_leaves_out_class_1`.
- [x] **3.2 Fix.** First save what the page check of study-tools prints with the old script. In study-tools, for `sbs-per-analysis` and for `suttas`: `uv run python scripts/sbs_check.py docs/6-pali-class/<folder> > ../../dpd-pali-courses/temp/skill_improvements/<folder>_before.txt`. Then apply `3b_sbs_fix.patch`: `kamma/edits/scripts/sbs_sync.py`, `kamma/edits/guide.md`, `README.md`.
  → verify: `uv run pytest tests/test_sbs_sync.py tests/test_verify_key.py -q` gives 131 passed. `uv run python $T/compare_sbs.py 328a195c` (old and new script on all keys but class 1) gives TRANS 99 → 42, 217 cards, and "the other kinds are the same: yes".
- [x] **3.3 Class 1, `--since` and study-tools.**
  → verify: `uv run python kamma/edits/scripts/sbs_sync.py check docs/bpc_key/1_class.md` prints that class 1 is left out and exits 0. The same command with `docs/ipc_key/19_class.md --since adf4f81d --only TRANS` shows one finding, SN20.7, which the old script did not show. In study-tools: `uv run pytest tests/test_sbs_check.py tests/test_sbs_sync_preexisting.py tests/test_dpd_example_rule.py tests/test_verify_key.py tests/test_epub_check.py tests/test_epub_apply.py -q` gives 228 passed, and the two page checks print the same as before the fix.
- [x] **3.4 Check of the phase.**
  → verify: linters for `kamma/edits/scripts/sbs_sync.py` and `tests/test_sbs_sync.py`: no finding.

## Phase 4 — Documents and final check (R2, R3, R4, R9) — *Pro*

- [x] **4.1 Last documents.** Apply `4_docs.patch`: `AGENTS.md`, `kamma/edits/common.md`, `kamma/edits/improvements.md`.
  → verify: `grep -c '^- 20' kamma/edits/improvements.md` gives 2: the stop at a conflicting decision, and the apply modes in study-tools.
- [x] **4.2 Read the guides against the scripts.** Read every changed paragraph in its file, and compare each statement with the code and with the results of Phases 1–3.
  → verify: write here which statement was compared with what. A wrong statement is corrected, and its new wording goes into the last message to the owner.
  Result, statement against code or run:
  - `NOT FOUND`, `WRONG LINE`, `NO SOURCE`, exit 1; a `.tsv` as a table; footnote numbers ignored (audit guide, README): `check`, `source`, `norm` and `main` in `verify_rows.py`, `planted.md`. Right.
  - `SAME CELL` "lists them for Markdown sources" (audit guide, two places, README): wrong. A small trial showed that only overlapping quotes on a cited line are listed; two rows that quote different words of one cell, or a row without a line number, are not. Corrected in the three places; the script follows the spec and stays.
  - Notes (common guide, two places, audit guide step 8, README): `stale_notes` and `open_rows` in `decisions.py`, and the trial with the deleted row 23-72 (exit 1, that number only). Right, but a number whose class or unit has no audit file here is skipped (`77-72` passed). Added to `common.md`.
  - Class 1 left out, and `--since` "new, or differs in another way" (courses guide, README): `cmd_check`, `_ikey`, a run on class 1. Right.
  - dpd-db links the scripts folder and its guide uses the three scripts (`AGENTS.md`, `common.md`): the link and `../dpd-db/kamma/edits/guide.md`. Right.
- [x] **4.3 Final check.**
  → verify: `uv run pytest tests/test_verify_rows.py tests/test_decisions.py tests/test_sbs_sync.py tests/test_verify_key.py tests/test_missing_dpd_db.py -q` gives 196 passed. Write the result of each of the seven points of the spec ("How we'll know it's done") here. `git status --short` lists the 16 files of this plan and the thread folder; any other file belongs to another session and stays untouched.
  Result: 196 passed. The seven points of the spec:
  1. Failure output is under 1.1, 2.1 and 3.1.
  2. Rows: OK 1461, FAIL 0, 94 pairs; patimokkha OK 691, per-52 OK 42. Cards: TRANS 99 → 42, 217 cards, other kinds the same.
  3. `decisions.py check` exits 0 in the three repos; with row 23-72 deleted in a copy it names only 23-72.
  4. `planted.md`: exit 1, OK 2, FAIL 2, one `NO SOURCE`.
  5. 196 passed here, 228 in study-tools; ruff, pyright and pyrefly clean for the six Python files; the commit hooks passed and rewrote nothing.
  6. `test_verify_rows.py` is in both workflows.
  7. `improvements.md` has two lines.
  Status: the 16 files and the thread folder; nothing in `docs/`. The full suite was not run (project rule).

Draft of the commit message: `fix: correct wrong and missed findings of the audit and edit checks`

Nothing for the owner to test: the scripts and the real data show everything.

The review (`review.md`) added fixes and tests after Phase 4: the tests of 4.3 now give 203 passed.

## Leftovers

Gone over with the owner on 2026-12-31.

- Cards and key differ in 42 examples on 217 SBS cards: an `edit-all` session after this thread, with the owner's approval. The list, class by class: `uv run python kamma/edits/scripts/sbs_sync.py check <key> --only TRANS`. **Answer (owner, 2026-12-31): yes, an `edit-all` session after this thread; no draft.**
  - First the 10 examples (70 cards) with words that do not belong on the card, such as a list of bahubbīhi compounds: class 13 SNP23, class 14 AN5.54, class 19 SN20.7, class 20 AN10.176, MN51, SN12.23, MN40 (two examples) and DN22.18, class 29 card 35000 (a remark that begins with "N.B.").
  - In 6 examples the key gives two translations and the card only one: class 3 SN22.1 (simpl), class 10 MN10, class 11 MN107, class 17 AN3.70 and DHP2, class 22 DHP143. The owner decides whether that stays.
  - The other 26 differ in punctuation, capitals or a few words. Card 27279 (class 13, NP 10) was left as it is on purpose, see `kamma/edits/history/20261229_03_sbs-translation-sync.md`.
  - Not in the list, because the key has only the first sentence: class 9 AN3.112, cards 13801, 19645, 30913 and 37192. The Pāli on the card ends with `katamāni tīṇi?`, but "Which three?" is missing in the translation. **Answer (owner, 2026-12-31): yes, in the same `edit-all` session.**
- A maintenance round of the skills is due (55 decisions since 2026-12-27, the limit is 40): its own thread after this one, on Opus, started by the owner. This thread does only its step 5 (`kamma/edits/common.md` → Maintenance). Steps 1–4 and 6–8 are left; for steps 6 and 7 there are one noticed line and the index questions 9 and 10 in study-tools, and nothing in the courses. **Answer (owner, 2026-12-31): yes, its own thread after this one, started by the owner.**
- At finalize, `kamma/lessons.md`: the lesson of 2026-12-22 says that git ignores `tests/`. That is no longer true, only `mkdocs.yaml` is ignored. Correct it and add: in a clone, copy or worktree of the repo, Python still imports `kamma.*` and `tools.*` from the real repo; set `PYTHONPATH` to the root of the copy to test the scripts there. `test_npc3_database_is_looked_for_beside_the_repo` fails in a copy also without a change. **Answer (owner, 2026-12-31): yes, do it at finalize.** Done: `kamma/lessons.md`.
- Done in 4.3: in dpd-db `decisions.py check`, `feedback.py list dpd --count` and `sbs_sync.py` `find`, `show` and `set` (dry run) work. Not run there: `restore` and any `--apply`, because this thread writes nothing to the database; that code was not changed. **Answer (owner, 2026-12-31): yes, nothing left to do.**
- `kamma/audit/scripts/verify_rows.py`: `SAME CELL` misses two rows that quote different words of one cell, and rows without a line number. The guides now say so. **Answer (owner, 2026-12-31): yes, dropped.** Dropped: "yes".
- `kamma/edits/scripts/decisions.py`: a note with a mistyped class number (`77-72`) passes, because a class without an audit file is skipped. The guide now says so. **Answer (owner, 2026-12-31): yes, dropped.** Dropped: "yes".
