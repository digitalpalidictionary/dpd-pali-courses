# Spec: better checks in the audit and edit scripts

Thread `20261231_skill_improvements`. Bug fixes in three shared scripts. Not tied to a GitHub issue.

## Overview

`kamma/edits/improvements.md` lists seven open points on the `audit` and `edit-all` skills. Five of them are about scripts that give wrong findings or miss real ones; this thread settles them. The other two wait for a real case and stay in the list. Two small points found on the way were added with the owner's approval.

The scripts live in this repo and are linked into other repos: `kamma/edits/scripts/` into study-tools (`../sasanarakkha/study-tools`) and dpd-db (`../dpd-db`), `kamma/audit/scripts/` into study-tools.

Words used here:

- **Audit row:** one finding in `kamma/audit/classes/class_NN.md` (courses) or `kamma/audit/units/<unit>.md` (study-tools). Its number, such as `23-72`, is never used again. Its `Current` cell quotes the source text in backticks.
- **Note:** the words "(open audit row until applied)" in a decision in `kamma/audit/decisions.md`. They say that some places still have the old form.
- **Card:** a row of the SBS table in dpd-db with a key sentence (`class_example`) and its translation (`class_example_translation`). Cards with the same sentence are counted here as one example.

## Request lines

R1. "- 2026-12-27 · both · `decisions.py check` accepts an "open audit row" note if any open row of the class has the word, also when the row that was meant is gone; compare the row number or the place · `kamma/edits/scripts/decisions.py`"
Answer (user, 2026-12-31): "agree" (each note names its rows, and the check looks for those numbers)

R2. "- 2026-12-27 · both · `decisions.py status` does not count decisions made later on the day of a maintenance round, because it compares dates only · `kamma/edits/scripts/decisions.py`"
Answer (user, 2026-12-31): "agree" (drop the line without a change)

R3. "- 2026-12-27 · courses · the stop at a conflicting decision (Step 3, "Decisions checked") was seen only in a dry run; at the first real conflict, check that the edit stops and gives the three choices, then delete this line · `kamma/edits/common.md` → Steps"
Answer (user, 2026-12-31): "agree" (the line stays)

R4. "- 2026-12-29 · study-tools · the apply modes of the `audit` skill were not tried there; at the first apply, check that they work with the unit files, then delete this line · `kamma/audit/guide.md`"
Answer (user, 2026-12-31): "agree" (the line stays)

R5. "- 2026-12-29 · both · `sbs_sync.py check` misses or misreports translations: it reads only the first bold line of a key translation, and lists class 1 cards as orphans although class 1 is left out of the sync (`kamma/edits/guide.md`) · `kamma/edits/scripts/sbs_sync.py`"
Answer (user, 2026-12-31): "agree" (read the whole translation, ignore the capital at the start of a line, leave out class 1; also close the gap of `--since` and compare the long examples)

R6. "- 2026-12-30 · both · `verify_rows.py` reads the TSV as raw text, where quotation marks are doubled, so a correct `Current` with a mark in it can fail; and no script checks that two rows do not change the same cell · `kamma/audit/scripts/verify_rows.py`"
Answer (user, 2026-12-31): "agree" (fix the marks; list rows that change the same cell, without failing)

R7. "- 2026-12-31 · both · `verify_rows.py` exits 0 with `OK 0` when it finds no source file (e.g. root `.` for `per-52.md`); it must fail then · `kamma/audit/scripts/verify_rows.py`"
Answer (user, 2026-12-31): "agree"

R8. Suggested in chat: "`verify_rows.py` fails on 18 quotes, 17 of them only because footnotes were renumbered. I suggest it ignores footnote numbers, and I correct the last quote (row 23-16)."
Answer (user, 2026-12-31): "agree"

R9. Suggested in chat: "dpd-db also uses the scripts in `kamma/edits/scripts/`, but `AGENTS.md` and `common.md` don't say so. I suggest adding it."
Answer (user, 2026-12-31): "agree"

## What it should do

**`decisions.py check` (R1)**

- A note names its rows: "(open audit rows 23-72, 24-45 until applied)" or "(open audit row 24-52 until applied)".
- The check reports a note without a number, and every number that is no open row any more. So a number is taken out of the note when its row is applied, and the note goes with its last number. A mistyped number is found too. All notes of a decision are read, and text that is no full row number is reported (added in the review).
- A row whose class or unit has no audit file in the repo is skipped. This replaces the search for words and its two special cases.
- The 16 notes of today get their 58 row numbers. Each number was checked against its row; the list goes into the plan.
- The guides say how a note is written and when a number is taken out. Today only the removal is described.

**`decisions.py status` (R2):** no change.

**`sbs_sync.py check` (R5)**

- The translation of a key sentence is the first paragraph below its table that is bold from start to end and is not a word analysis. All its lines count.
- The first letter of each line may be a capital in the key and small on the card, or the other way round. Everything else is compared as today.
- An example that holds several key sentences in a row is compared with their translations together. Examples that hold only a part of a sentence stay uncompared and are counted in the last line, as today.
- With `--since`, a translation or Pāli sentence that differs from the card is reported if the key text has changed since then, also when it already differed before.
- For class 1 the script says that the class is left out, and exits 0.
- The other findings (PALI, POS, ORPHAN, NO-SBS) stay as they are for all other classes.

**`verify_rows.py` (R6, R7, R8)**

- A `.tsv` source is read as a table: a doubled quotation mark counts as one, and a record may cover several lines.
- The number of a footnote mark (`[^27]`) is ignored in the row and in the source, because it changes when a footnote is added before it.
- A row whose Location names no file under the source root is printed as `NO SOURCE`, and the script exits 1. A file without rows still exits 0.
- Two rows with overlapping quotes on the same line of a Markdown source are listed as `SAME CELL`, with both row numbers and the place. This does not change the exit code.
- The second quote of row 23-16 is corrected to today's text.

**Documents (R1, R5, R6, R7, R9)**

- `AGENTS.md` and `kamma/edits/common.md` name dpd-db as a user of `kamma/edits/scripts/`.
- `kamma/audit/audit-guide.md`, `kamma/edits/common.md`, `kamma/edits/guide.md` and `README.md` describe the new behaviour where they describe the scripts today.
- `kamma/edits/improvements.md` keeps only the lines of R3 and R4.

## Facts checked, and what is assumed

Checked on 31 December against the real files and the database, with working prototypes in a copy of the repo:

| Check | Today | After |
| --- | --- | --- |
| Notes on open rows | 16, none with a number; for numerals any of 136 rows is enough | 58 numbers, each compared |
| Translation findings, 29 keys | 99: 72 false, 27 real; 3 real ones missed, 12 long examples not compared | 42 real (217 cards) |
| Class 1 | 24 findings, all false | left out |
| `--since`, new translation where the card already differed | hidden in 47 of 47 tests | reported |
| `verify_rows.py`, 29 class files | OK 1443, FAIL 18 | OK 1461, FAIL 0 |
| `verify_rows.py`, patimokkha | OK 691 in 32 seconds | OK 691 in under 1 second |
| `verify_rows.py`, wrong source root | exit 0 | exit 1 |
| Rows on the same cell | not shown | 94 pairs in the courses, 0 in `per-52` |

Assumed or left open:

- The numbers move when keys, cards or rows are edited before the work starts. Then the old and the new script are compared again on that day.
- Six keys give two versions of a translation, such as "(lit.)" and "(fig.)", and the card has one. They stay in the 42 findings; there is no special rule for them.
- `SAME CELL` covers Markdown sources only. For the Pātimokkha TSV it would have to know the columns. Nothing is missed there today: the one pair of rows that quotes the same text (patimokkha-591 and 592) changes two different columns.
- study-tools imports parts of `sbs_sync.py` for its page check, so the names and fields it uses stay. Its pages have no translations; only the `--since` change for Pāli sentences reaches it.

## Constraints

- No change in `docs/` and no write to the database.
- Nothing is edited in study-tools or dpd-db; they get the changes through the links.
- The new `decisions.py` and the 16 notes go into one commit, because the new check fails on a note without a number, in all repos that link the file.
- The output style of the scripts stays as it is.
- Guides never cite line numbers of course files.
- Tests are run by file name, never the full suite. A commit only when the owner asks for it.

## How we'll know it's done

1. Every fault has a test that failed before the fix; the failure output is in `plan.md`.
2. The real data gives the numbers of the table above.
3. `decisions.py check` exits 0 in all three repos. In a copy where one applied row is deleted, it names exactly that number.
4. `verify_rows.py` fails on a planted wrong quote, a wrong line and a wrong file name, and accepts a correct quote with quotation marks, all in the form of real rows.
5. The named tests of both repos pass; ruff, pyright and pyrefly are clean for the changed Python files.
6. The new `tests/test_verify_rows.py` is in the test lists of `deploy_site.yaml` and `release_class.yaml`.
7. `improvements.md` has two lines left.

## What's not included

- The 42 examples where key and card differ: an `edit-all` session after this thread, with the owner's approval.
- The maintenance round, which is due (55 decisions since 27 December): its own thread, started by the owner.
- Merging the 94 pairs of rows: done when a class is applied.
- Notes for decisions that have open rows but no note today.
