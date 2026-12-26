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

Each point concerns many classes and is still open; the numbers do not change. Answered questions are in `kamma/audit/decisions.md` → Many classes.

| No. | Question | Where | My proposal |
| --- | --- | --- | --- |
| 4 | Opening quotation mark before a sentence that ends in `X'ti`: write it or not? | bpc_key 8:373, 9:413, 9:462, 10:311, 14:767, class 15; also some IPC classes | One way in all keys; I would leave the opening mark out, because `'ti` closes the quotation |
| 5 | `seyyathāpi`: part of speech in the IPC keys (the BPC grammar cell is decided: `-`) | IPC 18 and 19 `ind`; IPC 19 to 26 `sandhi` with parts | `ind` everywhere, unless the parts are wanted |
| 6 | `n'eva`: `ind`, `ind+neg` | bpc_key 5:493, 5:513, 10:525, 13:671; the IPC keys split it as a sandhi | `neg+emph` in BPC |
| 7 | `api`: `ind`, `ind` | 19 rows in the BPC keys | One real label, e.g. `emph` or `conj` |
| 8 | Labels of small words: some rows have one, some are blank | blank: `vā` 20 of 149, `kho` 18 of 72, `hi` 8 of 27, `pana` 14 of 27, `sace` 5 of 7 | `ca`, `vā`, `pana` = `conj`; `eva`, `kho`, `hi` = `emph`; `ce`, `sace` = `cond` |
| 9 | `sakkā`: grammar cell | bpc_key 9:267 `adv (+inf)`; 14:49 and ipc_key 21:322, 331 blank | `adv (+inf)` |
| 10 | `verb.caus` as part of speech | 25 lines in bpc_key class 14, 1 line in class 9; the IPC keys do not use it | Your choice: causative is the topic of class 14. If it stays, the row in class 9 is fine too |
| 11 | Sentences with the parts in round brackets, `(x + y)` | Class 14 has them only in the key, class 15 in key and exercise | Key only |
| 12 | Passive sign in the IPC keys: `ya` or `iya` (BPC is decided: `ya`) | `√bhās 1 iya` ipc_key 18, `√dhā 1 iya` ipc_key 20 | `ya`, as in BPC |
| 15 | Root column (classes 16 to 22) or construction column (classes 23 to 29) | IPC keys | Keep both; no work |
| 17 | Negative compounds (`na` > `a-`, `an-`): always with compound type and the rows `na-` + second part, or may the word stay whole? | IPC keys: 26 `na-` rows, all in classes 16 to 21, 23 and 24 (class 17: `adinnaṃ`, `averena` …); whole: class 17 `alobho`, `aluddho`, `ajānanto`, `appamattā`, `anatīto`, `avijjā`, class 18 and 22 `anattani`, class 22 `aniccaṃ` | Leave both as they are, and write no audit rows for it |
| 18 | Last member of a dvanda in the IPC keys: `[ca]` there too, and `[and]` in its gloss? (Decided on 2026-12-02 for "dvanda members".) | About 33 dvandas: last member with `[ca]` only 17, with `[ca]` and `[and]` 6, with neither 10 | `[ca]` on every member; `[and]` in every gloss but the last, so that it reads "happiness [and]", "sorrow" |
| 19 | Copula in brackets, `[is]`, `[are]`, `[was]`: the rule wants none in a "this is that" sentence | About 50 places in the bold translations of 20 classes, BPC and IPC; not judged one by one | One sweep over all keys with the `edit-all` skill |

Subject and object marking waits for `kamma/drafts/key-syntax-underline.md`.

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
| [16](class_16.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [17](class_17.md) | 2026-12-26, Opus 5.6, adf4f81d + uncommitted changes of the bulk round | 2026-12-26 |
| [18](class_18.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [19](class_19.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [20](class_20.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [21](class_21.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [22](class_22.md) | 2026-12-25, model not recorded, 4bb9bf97 | 2026-12-26 |
| [23](class_23.md) | 2026-12-25, model not recorded, 4bb9bf97 | — |
| [24](class_24.md) | 2026-12-25, model not recorded, 4bb9bf97 | — |
| [25](class_25.md) | 2026-12-25, model not recorded, 4bb9bf97 | — |
| [26](class_26.md) | 2026-12-25, model not recorded, 4bb9bf97 | — |
| [27](class_27.md) | 2026-12-25, model not recorded, 4bb9bf97 | — |
| [28](class_28.md) | 2026-12-25, model not recorded, 4bb9bf97 | — |
| [29](class_29.md) | 2026-12-25, model not recorded, 4bb9bf97 | — |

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
