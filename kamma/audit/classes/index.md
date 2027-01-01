# Course audit, class by class: overview

Audit of 2026-12-25 of `docs/bpc`, `docs/bpc_ex`, `docs/bpc_key`, `docs/ipc`, `docs/ipc_ex`, `docs/ipc_key` (state of commit 4bb9bf97). Nothing in `docs/` was changed.

Related to #6 Course enhancement with AI: add a reference to that issue when you commit.

## How to use it

1. Read the decisions below first. An answer there holds for all classes.
2. Open one class file, e.g. [class_16.md](class_16.md). It has everything for that class: lesson pages, key, exercise.
3. Approve by number, e.g. "apply 16-01 to 16-10, not 16-04". The fixes follow `kamma/edits/guide.md`.
4. A row that is applied leaves the class file. Numbers of the other rows stay the same.

Row format: `No. + category | Location | Current | Problem | Suggested | Conf.` Categories: A Pāḷi and grammar, B tables, C translation and gloss, D English, E Markdown, F one form in all places, G links, H check again, I other. `Conf.` is 1 to 10; below 8, check first. D rows have `—`: they are sure and need no approval; sure E, F and G rows need none either (`kamma/audit/guide.md`).

The open rows of the earlier key audit (now in `kamma/archive/audit/ipc-key-audit.md`) are in the class files 23 to 29, marked `(audit of 2026-11-13: …)`, with your decisions in `Suggested`.

## Decisions for the owner

A new question that concerns many classes gets the next free number, 21.

| No. | Question | Where | My proposal |
| --- | --- | --- | --- |
| 20 | Seven SBS words now have another part of speech in the key than their DPD headword: `akāla` (DN16), `buddha` (DHP422), `aho vata re` and `tevijjaka` (DN3), `yathāpaṭipanna` (DN9), `kiñci` (SNP51), `ambuja` (SNP47) | ipc_key 23, 24, 25, 27, 28, 29; `sbs_sync.py check` → POS | Keep the key tags (course convention) and leave the SBS headwords; go through them one by one if a card looks wrong | Answered questions are in `kamma/audit/decisions.md` → Many classes or, where they became a rule, in `kamma/edits/common.md`.


## Classes

Open rows per class: `grep -c '^| [0-9][0-9]-' kamma/audit/classes/class_*.md`.

| Class | Last audit (date, model, commit) | Last applied |
| --- | --- | --- |
| [1](class_01.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [2](class_02.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [3](class_03.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [4](class_04.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [5](class_05.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [6](class_06.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [7](class_07.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [8](class_08.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [9](class_09.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [10](class_10.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [11](class_11.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [12](class_12.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [13](class_13.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [14](class_14.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [15](class_15.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [16](class_16.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-29 |
| [17](class_17.md) | 2026-12-26, Opus 5.6, ad468eec | 2026-12-27 |
| [18](class_18.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [19](class_19.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [20](class_20.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [21](class_21.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [22](class_22.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [23](class_23.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2027-01-01 |
| [24](class_24.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2027-01-01 |
| [25](class_25.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2027-01-01 |
| [26](class_26.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2027-01-01 |
| [27](class_27.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2027-01-01 |
| [28](class_28.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2027-01-01 |
| [29](class_29.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2027-01-01 |

## What was checked, and what was not

Checked:

- Every page of the 29 classes was read: lesson, exercise and key.
- Doubtful forms, tags, roots and compound types were looked up in DPD.
- Every quoted text was compared with the source by `verify_rows.py`: no mismatch.
- A script confirmed that every open row of the earlier key audit is in a class file.

Not checked:

- Pāḷi readings against a printed or online edition. Such rows say `verify`.
- The built site, PDF and DOCX.
- The notes `(name)` in the BPC exercises.
