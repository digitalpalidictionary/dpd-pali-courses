# Course audit, class by class: overview

Audit of 2026-12-25 of `docs/bpc`, `docs/bpc_ex`, `docs/bpc_key`, `docs/ipc`, `docs/ipc_ex`, `docs/ipc_key` (state of commit 4bb9bf97). Nothing in `docs/` was changed.

Related to #6 Course enhancement with AI: add a reference to that issue when you commit.

## How to use it

1. Read the decisions below first. An answer there holds for all classes.
2. Open one class file, e.g. [class_16.md](class_16.md). It has everything for that class: lesson pages, key, exercise.
3. Approve by number, e.g. "apply 16-01 to 16-10, not 16-04". The fixes follow `kamma/edits/guide.md`.
4. A row that is applied leaves the class file. Numbers of the other rows stay the same.

Row format: `No. + category | Location | Current | Problem | Suggested | Conf.` Categories: A Pāḷi and grammar, B tables, C translation and gloss, D English, E Markdown, F one form in all places, G links, H check again, I other. `Conf.` is 1 to 10; below 8, check first. D rows have `—`: they are sure and need no approval (`kamma/audit/guide.md`).

The open rows of the earlier key audit (now in `kamma/archive/audit/ipc-key-audit.md`) are in the class files 23 to 29, marked `(audit of 2026-11-13: …)`, with your decisions in `Suggested`.

## Decisions for the owner

Each point concerns many classes. The class files do not decide them.

| No. | Question | Where | My proposal |
| --- | --- | --- | --- |
| 1 | `ger` or `abs`: two tags for the same forms? | BPC keys: only `abs` (76). IPC keys: `abs` 55, `ger` 32 (classes 16, 17, 19, 20, 21, 23, 24, 25, 27, 29) | `abs` for the `-tvā` and `-ya` forms everywhere, unless you want `ger` for ongoing action as `abbreviations.md` describes it |
| 2 | First part of a dvanda: dictionary form with gender, or declined? The rule in `common.md` names only kammadhāraya for the dictionary form | 22 compounds, e.g. ipc_key 16:594 `jighacchā-`, 17:569, 19:244, 284, 562, 621, 20:11, 232, 513, 21:104, 23:131, 470, 899, 24:553, 27:388, 28:155, 194, 266, 294, 29:60, 122, 135 | Keep the dictionary form as it is now, and add dvanda to the rule |
| 3 | Gender of a stem part with a full stop (`masc.`) in BPC too? | 38 parts in the BPC keys have no full stop; IPC classes 24 to 29 always have it (rows for classes 16 to 23 are in the class files) | Yes, `masc.` everywhere |
| 4 | Opening quotation mark before a sentence that ends in `X'ti`: write it or not? | bpc_key 8:373, 9:413, 9:462, 10:311, 14:767, class 15; also some IPC classes | One way in all keys; I would leave the opening mark out, because `'ti` closes the quotation |
| 5 | `seyyathāpi`: grammar cell | BPC keys `ind`, `-`; IPC 18 and 19 `ind`, blank; IPC 19 to 26 `sandhi` with parts | `ind`, blank in BPC; see also rows 06-08, 10-13, 11-22 |
| 6 | `n'eva`: `ind`, `ind+neg` | bpc_key 5:493, 5:513, 10:525, 13:671; the IPC keys split it as a sandhi | `neg+emph` in BPC |
| 7 | `api`: `ind`, `ind` | 19 rows in the BPC keys | One real label, e.g. `emph` or `conj` |
| 8 | Labels of small words: some rows have one, some are blank | blank: `vā` 20 of 149, `kho` 18 of 72, `hi` 8 of 27, `pana` 14 of 27, `sace` 5 of 7 | `ca`, `vā`, `pana` = `conj`; `eva`, `kho`, `hi` = `emph`; `ce`, `sace` = `cond` |
| 9 | `sakkā`: grammar cell | bpc_key 9:267 `adv (+inf)`; 14:49 and ipc_key 21:322, 331 blank | `adv (+inf)` |
| 10 | `verb.caus` as part of speech | 25 lines in bpc_key class 14, 1 line in class 9; the IPC keys do not use it | Your choice: causative is the topic of class 14. If it stays, the row in class 9 is fine too |
| 11 | Sentences with the parts in round brackets, `(x + y)` | Class 14 has them only in the key, class 15 in key and exercise | Key only |
| 12 | Passive sign `ya` or `iya` | `√bhās 1 ya` bpc_key 13:311, `iya` ipc_key 18:65; `√dhā 1 ya` bpc_key 13:188, `iya` ipc_key 20:446 | One of the two in both courses |
| 13 | Name of the Anki decks | `Vocab Pāḷi Class` in BPC (16), `Vocab Pāli Class` in IPC (13) | The name the deck really has; not checked in Anki |
| 14 | `...` or `…` | BPC keys 8 / 62, IPC keys 37 / 28 | `…` |
| 15 | Root column (classes 16 to 22) or construction column (classes 23 to 29) | IPC keys | Keep both; no work |
| 16 | Labels of references (`UD45` / `UD5.10`, `DHP064`, `VIN1.1.2`), and Thag / Thig links that open the first poem of the nipāta | IPC keys and exercises | Leave the links; one style for labels when you next work on a class |

Subject and object marking waits for `kamma/drafts/key-syntax-underline.md`.

## Rows per class

| Class | Rows | Conf. 8 or more | From the earlier audit | A | B | C | D | E | F | G | H | I |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [1](class_01.md) | 2 | 0 |  |  |  |  | 2 |  |  |  |  |  |
| [2](class_02.md) | 14 | 3 |  |  |  | 3 | 7 |  | 2 | 1 |  | 1 |
| [3](class_03.md) | 17 | 7 |  | 1 | 2 | 2 | 7 | 1 | 4 |  |  |  |
| [4](class_04.md) | 16 | 3 |  | 2 |  | 1 | 5 |  | 8 |  |  |  |
| [5](class_05.md) | 22 | 10 |  | 1 | 2 | 3 | 13 |  | 3 |  |  |  |
| [6](class_06.md) | 29 | 10 |  |  | 5 | 4 | 10 |  | 10 |  |  |  |
| [7](class_07.md) | 33 | 14 |  |  | 11 | 5 | 9 |  | 8 |  |  |  |
| [8](class_08.md) | 39 | 21 |  | 1 | 6 | 4 | 21 | 1 | 6 |  |  |  |
| [9](class_09.md) | 42 | 11 |  | 1 | 9 | 3 | 19 |  | 10 |  |  |  |
| [10](class_10.md) | 44 | 14 |  |  | 11 | 5 | 18 |  | 10 |  |  |  |
| [11](class_11.md) | 44 | 21 |  | 2 | 7 | 8 | 20 |  | 7 |  |  |  |
| [12](class_12.md) | 38 | 13 |  | 5 | 3 | 4 | 17 |  | 9 |  |  |  |
| [13](class_13.md) | 36 | 13 |  | 1 | 3 | 2 | 22 |  | 8 |  |  |  |
| [14](class_14.md) | 45 | 14 |  |  | 4 | 4 | 19 |  | 18 |  |  |  |
| [15](class_15.md) | 19 | 7 |  |  | 2 |  | 9 |  | 8 |  |  |  |
| [16](class_16.md) | 29 | 21 |  | 9 | 5 | 2 | 6 | 1 | 6 |  |  |  |
| [17](class_17.md) | 25 | 16 |  | 4 | 8 |  | 6 | 2 | 5 |  |  |  |
| [18](class_18.md) | 22 | 13 |  | 8 | 7 |  | 2 | 1 | 4 |  |  |  |
| [19](class_19.md) | 23 | 13 |  | 10 | 4 | 1 | 5 |  | 3 |  |  |  |
| [20](class_20.md) | 21 | 10 |  | 8 | 3 | 2 | 3 | 2 | 3 |  |  |  |
| [21](class_21.md) | 25 | 15 |  | 8 | 6 |  | 7 | 1 | 3 |  |  |  |
| [22](class_22.md) | 21 | 12 |  |  | 9 | 4 | 1 |  | 7 |  |  |  |
| [23](class_23.md) | 65 | 30 | 26 | 2 | 22 | 12 | 7 | 3 | 15 |  | 4 |  |
| [24](class_24.md) | 39 | 22 | 14 | 1 | 17 | 6 | 3 | 2 | 10 |  |  |  |
| [25](class_25.md) | 41 | 20 | 14 | 3 | 12 | 5 | 6 | 4 | 10 |  | 1 |  |
| [26](class_26.md) | 51 | 30 | 13 | 5 | 18 | 13 | 4 |  | 11 |  |  |  |
| [27](class_27.md) | 36 | 17 | 13 | 4 | 8 | 7 | 6 |  | 11 |  |  |  |
| [28](class_28.md) | 40 | 15 | 12 | 11 | 7 | 7 | 3 | 3 | 8 |  | 1 |  |
| [29](class_29.md) | 42 | 20 | 14 | 4 | 8 | 8 | 11 |  | 8 |  | 1 | 2 |
| All | 920 | 415 | 106 | 91 | 199 | 115 | 268 | 21 | 215 | 1 | 7 | 3 |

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
