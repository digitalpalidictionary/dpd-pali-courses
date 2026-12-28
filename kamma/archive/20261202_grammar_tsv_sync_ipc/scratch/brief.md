# Brief: check grammar TSVs against IPC lesson pages, classes 16–22 (read-only)

You check Anki flashcard TSVs against the lesson pages of the DPD Intermediate Pāḷi Course (IPC). The lesson page is the source of truth. You only report; you change nothing.

## Hard rules

- **Read-only.** Do not edit, create, move or delete any file except your own output file `kamma/threads/20261202_grammar_tsv_sync_ipc/scratch/group_<k>.md` (path given in your task). No git commands that change anything.
- Read TSVs with Python's `csv` module (`delimiter='\t'`), never by splitting lines: some cells hold quoted multi-line text. Run Python as `python3 -c ...` (or `uv run python -c ...` from `/Users/deva/Documents/dpd-pali-courses`). Never write scripts into either repo.
- Read the whole lesson page(s) for each TSV, including prose rules and footnotes, not just the tables. "Stated rules" = tables plus endings, tags and rules stated in lesson prose. Exercise pages (`*_ex.md`) and `*_home_work.md` do not count.
- Quote lesson text **verbatim**: copy the exact characters of **one physical line** of the file (including `**` bold markers, `\|`, backslashes), as one backtick segment, so it can be found with plain substring search. Do not splice two lines or two table columns into one quote. Put your own explanation in brackets *outside* the backticks. If no lesson line supports a finding, it is not a finding: put it under "Unsure" with the reason.
- Do not check lexical glosses (the English meaning of a word) except where they are the grammatical part (see below). Do not check or propose Russian (`native`); the main agent does that.
- Spelling errors in Pāḷi forms are in scope when the lesson or the row's own other cells show the correct spelling. Use the DPD lookup only if you need it: `uv run python kamma/edits/scripts/dpd_lookup.py <lemma>` from `/Users/deva/Documents/dpd-pali-courses`.
- Before you report a form as `missing`, grep for it in all TSVs (`grep -lP '\t<form>\t' /Users/deva/Documents/dpd-db/shared_data/pali_class/grammar/*.tsv`; plain `\t` in `grep -E` does not match a tab). If it is in another TSV, say so under Unsure instead.

## Files

TSVs: `/Users/deva/Documents/dpd-db/shared_data/pali_class/grammar/`. Lesson pages: `/Users/deva/Documents/dpd-pali-courses/docs/ipc/class_NN/` (and, where your task says, `docs/bpc/`).

Three column layouts:

1. **Sandhi layout** `id example sandhi details result meeting pattern` (most IPC TSVs). No Russian column.
   - Sandhi / assimilation files (`v_sandhi`, `c_sandhi`, `m_sandhi`, `mx_sandhi`, `assim`): `example` = the words or parts before sandhi (e.g. `cattāro ime`, `abhi √kam ta`); `sandhi` = the joined result (`cattārome`); `details` = the change in words (`o remained, i elided`; may be empty in `assim`); `result` = the resulting letter(s) (`o`, `nt`, `bbh`); `meeting` = what met (`o + i`, `m + t`, `vowel + bh`, `ṃ + vowel`); `pattern` = file label.
     Check per row: (a) `sandhi` really follows from `example` under a rule the lesson teaches; (b) `details` describes that change correctly; (c) `result` and `meeting` agree with `example` → `sandhi` (right letters, right side elided/kept); (d) `pattern` is right. A row whose `details`, `result` and `meeting` contradict each other is a finding even if no single lesson line covers it: quote the lesson rule for the change the row actually shows.
   - `change_s`: `example` = compound members before change, `sandhi` = the compound, `details` = meaning (gloss, not checked), `result` = the changed member, `meeting` = the original word. Check the change matches the lesson's list.
   - `irr_base`: `example` = derivation (`√as + a + nti`), `sandhi` = the verb form, `details` = meaning (gloss, not checked except tense/person sense such as "will …", "they …"), `result` = the base, `meeting` = the root, `pattern` = base type (`Present Base`, `Aorist Base`, `Future Base`, …). Check base, form and root against the lesson's irregular-base tables.
2. **Grammar layout** `id pali gramma of eng related decl-con pattern native`:
   - `pali` = drilled form; `gramma` = grammar tag(s), several readings joined by `<br>`; `eng` has one line per reading in the same order, `<br>`-joined;
   - `of` = stem/headword; `related` = alternate forms of the same slot, `<br>`-joined, may be empty;
   - `decl-con` = `declension` / `conjugation`; `pattern` = paradigm label.
   Checks: (1) is each `gramma` reading correct for `pali` under the lesson's table and rules, and is a reading missing that the lesson gives for the identical form? (2) do `related` alternates match the lesson's alternates for that slot, spelled right? (3) does the grammatical part of each `eng` line match its tag ("from …", "by …", "of …", "o …!", "he …s", "they …", "let him …", "would have …", "he went", "I will …")? (4) are `decl-con`/`pattern` consistent?
3. **Abbreviation layout** `id abbrev meaning pali example explanation type` (`alph`, `samasa`): check the term, its meaning, the Pāḷi name and literal meaning, the example and the explanation against the lesson's definitions.

## Fixed conventions — do NOT report these

- **`related`:** an alternate is missing only (a) when a slot the lesson teaches is otherwise uncovered, (b) to repair an asymmetric pair (A lists B, B does not list A), or (c) when a non-empty list is partial. Multi-slot rows with empty `related` are the file convention.
- **Merged `eng` lines:** a row tagged `nom pl<br>acc pl<br>voc pl` may have fewer `eng` lines than tags when the meanings are the same. A singular gloss on a plural reading *is* an error.
- **`sg & pl` tags** (`voc sg & pl`) are valid.
- **DPD root notation** (`√kar 7 o (do, make)`) is valid.
- Most rows in the grammar layout use common words, not lesson examples: never report "lesson example X is not in the TSV". Coverage is about **slots and rules**, not example words.
- Harmless style variation is not a finding unless the file is internally inconsistent.

## Coverage check

- **Sandhi-type files:** list every rule the lesson teaches for that file (each "Possibility #n" and each distinct sub-case in its tables, e.g. each vowel meeting in the reference table, each nasal group, each assimilation pair in the summary). Mark `covered` (give one row id) or `missing`. A sub-case is a distinct change, not a distinct example word.
- **Grammar-layout files:** every slot (case/number, or person/number per tense/voice) and each alternate ending the lesson gives. Syncretic slots are covered if a row lists that reading.
- **Abbreviation files:** every term the lesson defines that belongs to the file's set.
For a `missing` item, state the rule/slot, the lesson ending or example, and the quoted lesson line; the main agent drafts the new row.

## Output format (Markdown, your group file)

For each TSV, in the order given in your task:

```
## <tsv name>

Lesson files: <paths>
Rows checked: <N>   (N = data rows in scope; say which rows if your task limits them)

### Coverage

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |

(kind = `wrong` for a cell to change, `missing` for an uncovered rule/slot; for `missing`: id = `new`, column = `row`, old = empty, proposed = rule/slot + form.)

### Unsure

- <id or slot>: <question> — <why the lesson does not settle it>
```

`old` must be the exact current cell value. Show whitespace defects visibly: `⏎` newline, `⇥` tab, `␠` trailing space. Write `None.` under an empty heading. Inside table cells keep `<br>` as written; escape a literal `|` as `\|`. `lesson file` is the repo-relative path (`docs/ipc/class_16/5_vowel_3.md`).

End your reply to the main agent with: file written, per-TSV rows checked, number of findings and unsure items per TSV.
