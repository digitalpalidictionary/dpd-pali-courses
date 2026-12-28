# Brief: check grammar TSVs against IPC lesson pages, classes 23–28 (read-only)

You check Anki flashcard TSVs against the lesson pages of the DPD Intermediate Pāḷi Course (IPC). The lesson page is the source of truth. You only report; you change nothing.

## Hard rules

- **Read-only.** Do not edit, create, move or delete any file except your own output file `kamma/threads/20261203_grammar_tsv_sync_ipc_23_28/scratch/group_<k>.md` (path given in your task). No git commands that change anything.
- Read TSVs with Python's `csv` module (`delimiter='\t'`), never by splitting lines: some cells hold quoted multi-line text. Run Python as `python3 -c ...` from `/Users/deva/Documents/dpd-pali-courses`. Never write scripts into either repo.
- Read the whole lesson page(s) for each TSV, including prose rules and footnotes, not just the tables. "Stated rules" = tables plus suffixes, meanings and rules stated in lesson prose. `*_home_work.md` and exercise pages do not count.
- Quote lesson text **verbatim**: copy the exact characters of **one physical line** of the file (including `**` bold markers, `\*`, `\|`, `\>` backslashes), as one backtick segment, so it can be found with plain substring search. Do not splice two lines or two table columns into one quote. Put your own explanation in brackets *outside* the backticks. If no lesson line supports a finding, it is not a finding: put it under "Unsure" with the reason.
- Do not check lexical glosses (the English meaning of a word) except where they are the grammatical part (see below).
- Spelling errors in Pāḷi forms are in scope when the lesson or the row's own other cells show the correct spelling. To check a word, root or derivation: `uv run python kamma/edits/scripts/dpd_lookup.py <lemma>` from `/Users/deva/Documents/dpd-pali-courses`. If DPD and the lesson disagree, report it under Unsure (the lesson wins, but the owner wants to know).
- Before you report a form as `missing`, grep for it in all TSVs (`grep -lP '\t<form>\t' /Users/deva/Documents/dpd-db/shared_data/pali_class/grammar/*.tsv`; plain `\t` in `grep -E` does not match a tab). If it is in another TSV, say so under Unsure instead.

## Files

TSVs: `/Users/deva/Documents/dpd-db/shared_data/pali_class/grammar/`. Lesson pages: `/Users/deva/Documents/dpd-pali-courses/docs/ipc/class_NN/` (and, where your task says, `docs/bpc/`).

Column layouts in scope:

1. **Prefix layout** (`upasagga`) `id abbrev meaning pali example explanation type`: `abbrev` = the prefix (`anu-`); `meaning` = the prefix's meaning(s); `pali` = its derivation or combination note (`vi + ava > vo`, may be empty); `example` = a word with the prefix (rows with an empty `example` are dropped by the deck build on purpose: check them, but they make no card); `explanation` = gloss of the example (lexical, not checked); `type` = `prefix`.
   Checks: (a) the prefix form matches the lesson; (b) `meaning` agrees with the meanings the lesson lists for that prefix (a meaning in the row that the lesson does not list, or a clear contradiction, is a finding; a row giving only some of the lesson's meanings is not); (c) `pali` combination notes match the lesson (e.g. the mixed-prefix table, sandhi forms such as `adhi + ā > ajjhā`); (d) the `example` really contains that prefix (check in DPD if unsure).
2. **Sandhi layout** `id example sandhi details result meeting pattern`, used here with different meanings per file:
   - `irr_base`: `example` = derivation (`√nas + e + ssa + ti`), `sandhi` = the verb form, `details` = meaning (gloss not checked, except the voice/tense sense: "is …ed", "causes to …", "will …"), `result` = the base, `meeting` = the root, `pattern` = base type (`Passive Base`, `Causative Base`, `Causative Passive Base`, `Causative Future Base`). Check base, form, root, derivation and pattern against the lesson's irregular-base tables.
   - `taddhita`: `example` = the derived word, `sandhi` = its meaning (gloss not checked), `details` = derivation (`yoni + so`), `result` = the suffix's meaning ("according to"), `meeting` = the suffix (`so`), `pattern` = `taddhita`. Check derivation, suffix, suffix meaning and vowel strengthening (vuddhi, shown bold in the lesson) against the lesson's suffix sections.
   - `kitaka`: `example` = the derived word, `sandhi` = its meaning (gloss not checked), `details` = type (`prp`, `pp`, `ptp`, …), `result` = sense ("ongoing action", "finished action"), `meeting` = the suffix (`māna`), `pattern` = `kita` / `kicca`. Check suffix, type, sense and pattern (kita vs kicca) against the lesson.
3. **Grammar layout** (`app`) `id pali gramma of eng related decl-con pattern native`: `pali` = drilled form; `gramma` = grammar tag(s), several readings joined by `<br>`; `eng` has one line per reading in the same order; `of` = stem; `related` = alternate forms of the same slot; `native` = Russian (do not check it). Checks: (1) each `gramma` reading is correct for `pali` under the lesson's table, and no reading the lesson gives for the identical form is missing; (2) `related` alternates match the lesson's alternates; (3) the grammatical part of each `eng` line matches its tag ("o …!" for voc, "(those) who …" for pl, "by …", "to …", "of …"); (4) `decl-con`/`pattern` are consistent.
4. **Abbreviation layout** (`samasa`) `id abbrev meaning pali example explanation type`: check the term, its meaning, Pāḷi literal meaning, example and explanation against the lesson's definitions.

## Fixed conventions — do NOT report these

- **`related`:** an alternate is missing only (a) when a slot the lesson teaches is otherwise uncovered, (b) to repair an asymmetric pair (A lists B, B does not list A), or (c) when a non-empty list is partial. Multi-slot rows with empty `related` are the file convention.
- **Merged `eng` lines:** a row tagged `nom pl<br>acc pl` may have fewer `eng` lines than tags when the meanings are the same. A singular gloss on a plural reading *is* an error.
- **`sg & pl` tags** and `masc & fem` tags are valid.
- **DPD root notation** (`√kar 7 o (do, make)`) is valid.
- Most rows use common words, not lesson examples: never report "lesson example X is not in the TSV". Coverage is about **prefixes, suffixes, base types and slots**, not example words.
- Lexical glosses (`explanation`, the gloss in `sandhi`/`details`) are not checked.
- Harmless style variation is not a finding unless the file is internally inconsistent.

## Coverage check

- `upasagga`: every prefix the lesson teaches (its own page, the mixed-prefix table, the nipāta/dur/su/nir pages): `covered` (one row id) or `missing`.
- `irr_base`: every base type and each irregular base the lesson's tables list as a distinct pattern (not every example word).
- `taddhita` / `kitaka`: every suffix section heading (suffix + meaning, e.g. `\*a (from, belonging to)`).
- `app`: every case/number slot of the paradigm the lesson gives (or links to).
- `samasa` derivative rows: every term the lesson defines (kitaka, kita, kicca, taddhita).
For a `missing` item, state the prefix/suffix/slot, the lesson example, and the quoted lesson line; the main agent drafts the new row.

## Output format (Markdown, your group file)

For each TSV, in the order given in your task:

```
## <tsv name>

Lesson files: <paths>
Rows checked: <N>   (say which rows if your task limits them)

### Coverage

| Pattern | Prefix / suffix / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |

(kind = `wrong` for a cell to change, `missing` for an uncovered item; for `missing`: id = `new`, column = `row`, old = empty, proposed = item + form.)

### Unsure

- <id or item>: <question> — <why the lesson does not settle it>
```

`old` must be the exact current cell value. Show whitespace defects visibly: `⏎` newline, `⇥` tab, `␠` trailing space (also report every such defect as a `wrong` finding). Write `None.` under an empty heading. Inside table cells keep `<br>` as written; escape a literal `|` as `\|`. `lesson file` is the repo-relative path (`docs/ipc/class_23/5_anu.md`).

End your reply to the main agent with: file written, per-TSV rows checked, number of findings and unsure items per TSV.
