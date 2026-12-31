# Spec: maintenance round of the audit and edit skills

Thread `20261231_maintenance_round`. Not tied to a GitHub issue. Confirmed by the owner on 2026-12-31.

## Overview

`kamma/edits/common.md` → Maintenance describes a round for the skills `audit` and `edit-all` in dpd-pali-courses (courses) and study-tools (`../sasanarakkha/study-tools`, pali-class). It is due: 55 decisions since 2026-12-27, the limit is 40. `common.md`, `audit-guide.md`, `decisions.md`, `improvements.md` and both `scripts/` folders live in the courses and are symlinked into study-tools.

## Request lines

- **R1:** "maintenance round of the audit and edit skills: kamma/edits/common.md → Maintenance, steps 1-4 and 6-8; step 5 was done in 20261231_skill_improvements"
  - Answer (user, 2026-12-31): "yes", to the 15 items below, with the edits in study-tools.

## What it should do

Step 1 (`decisions.py check`) has no finding in either repo.

**A. Index questions 9 and 10 of study-tools (step 7).** Two rows in `decisions.md` → `## patimokkha`:

1. The TSV `data/patimokkha_word_by_word.tsv` keeps its `pali` cells and part rows: no apostrophes added, no `etad-` → `etaṃ-`, `na` parts stay, a repeated sandhi is not split again. Reason: `pali` is the key of the Anki note, and a changed cell makes a new note without its review history. Changed: pos `comp` → `sandhi` (404 rows); in the grammar cell only the word `sandhi` goes (`sandhi, adv + masc` → `adv + masc`). The cell is not emptied, because 230 of the rows have no part rows and the tags would be lost.
2. The TSV keeps `masc nom sg of x` and the English compound names (`genitive tappurisa`): the Anki deck is built from these cells, and they are the same through the whole file. Changed: `, ptp of <verb>` in every `ptp` row.

`common.md` → Which key style names the TSV as an exception and points to these rows. In `units/patimokkha.md` the rows that name question 9 or 10 follow the answers (595, 630, 637, 671, 673), and so do 060 and 172, which suggest `sandhi, …` for a grammar cell. Both questions leave `units/index.md`. The TSV itself is not changed.

**B. Conflicts (step 2)**

3. `pāram-` → `pāraṃ-` in the decision on prepositions (2026-12-28). It went against the decision of 2026-12-25: no consonant except `ṃ` before the hyphen. DPD: `pāraṃ`, `ind`, `prep`.
4. The decisions on prepositions and on exclamations (2026-12-28) hold for all keys and the pali-class pages. The rows `purato`/`pacchato` (Class 10) and `uddhaṃ`/`adho` (Class 13) move to Many classes with their notes on open audit rows. The keys already follow both decisions, except `vata` "indeed" in IPC class 25, Extra (`aho vata re`), which has no tag. No new audit row for it: open row 25-33 merges these cells into one idiom row, and two rows may not edit the same cell.
5. `common.md` → Rules win over the pages: "Old notation in a page is never a reason for an exception, unless a decision says that old text stays." Four decisions say so: opening quotation mark, plain `adj`, capitals in a split sentence (all 2026-12-27), single opening mark (2026-12-31).
6. `common.md` → Straight apostrophes and quotation marks: names the exception `'idaṃ dukkhan'ti` (a single opening mark before a Pāḷi quotation on the pali-class pages stays).

**C. Merged and deleted rows (step 3)**

7. Syntax marking, IPC classes 23–29: the 3 general rows and the 18 "changed" rows of 2026-12-30 become one rule in `kamma/edits/guide.md` → Syntax marking in the IPC keys, with: "where the source's colour goes against the grammar row, the grammar row wins". The 2 "kept" rows (class 25 `aho vata re …`, class 26 `ambil'aggehi'pi`) stay.
8. Deleted, because a rule in `common.md` says it or the work is done: root marks (2026-11-29); straight quotation marks, hyphen notation by script (2026-12-28); `n'atthi`, `seyyathā'pi`, `n'eva` (2026-12-27; → Which key style). The row on the table header `Pāḷi` (2026-12-28) joins "Pāḷi everywhere" (2026-11-13). Every text that cites a deleted row gets the new place.

**D. Place of the rules (step 4)**

9. study-tools `kamma/audit/guide.md` → Pātimokkha: "and for the notation scripts …" goes, because they ran on 2026-12-31; the wait for #31 stays.
10. `## pubbakicca-analysis` → `## pubbakicca` in `decisions.md`, the name of the unit. With the old name the command that prints one unit misses the section.
11. The row "Pātimokkha TSV, part rows and Anki" moves to `## patimokkha`; it and the `theyya` row then point to each other correctly.
12. study-tools `AGENTS.md` → Pali-class Edits: the point "Work from a thread or a draft …" goes, because `kamma/workflow.md` says the same; `kamma/workflow.md` of both repos says "threads and drafts".
13. `kamma/edits/guide.md`: the pointer "Prefix + root cells" goes; nothing cites it.

**E. Noticed line and leftovers (step 6)**

14. study-tools `docs/6-pali-class/suttas/sn-35/35-228.md`: the type `instrumental tappurisa` of `rūpamayo`, `dhammamayo`, `dhammamayaṃ` is emptied with the `edit-all` skill; part rows stay. The decision of 2026-12-26 on `-maya` (all IPC keys) holds for the pali-class pages too. The line leaves `kamma/edits/handoff.md` of study-tools.
15. Curly quotation marks in the courses (746 in 115 files of `bpc`, `ipc`, `bpc_ex`, `ipc_ex`; none in the keys): one line under "Postponed" in `kamma/edits/handoff.md` of the courses. Nothing is converted here.

**Step 8:** `Last maintenance: 2026-12-31` in `decisions.md`.

## Assumptions and uncertainties

- Verified on 2026-12-31 by script or DPD: the counts above; the ten root decisions for the TSV; the compound types in the class 16 rows and of `viharitukāmo`, `sotukāmo`, `kattukāmo`.
- `ptp` rows: 217, of which 83 have the verb. Audit row 673 says 133 without it; the file gives 134.
- Not compared yet: the class 16 and 17 rows of 2026-12-29 with their lesson pages. A new conflict goes to the owner before anything is written.
- `kamma/edits/handoff.md` is not in git in either repo.

## Constraints

- No text in `docs/` changes except the three cells of item 14. No write to dpd-db, unless the edit skill finds an SBS row for item 14; then the owner is asked first.
- No line numbers in guides and decisions. Never invent a reason, a date or the owner's words.
- Files changed by another session stay untouched. Commit only when the owner asks, each repo on its own.

## How we'll know it's done

- Each of the 15 items is found in its file; no text cites a deleted row.
- `decisions.py check` exits 0 in both repos and in dpd-db; `decisions.py status` prints nothing in both repos.
- A comparison of the old and new `decisions.md` shows a reason for every row that is gone or changed.
- `verify_rows.py` has no FAIL for `patimokkha.md` and `class_13.md`.
- study-tools `scripts/verify_key.py` exits 0, and its diff in `docs/` is three cells.

## What's not included

- Changing the TSV (waits for #31), applying audit rows, converting the curly marks.
- Step 5 of the round; the two lines in `improvements.md` stay open.
- New checks or scripts.
