# Brief: check grammar TSVs against BPC lesson pages (read-only)

You check Anki flashcard TSVs against the lesson pages of the DPD Beginner Pāḷi Course. The lesson page is the source of truth. You only report; you change nothing.

## Hard rules

- **Read-only.** Do not edit, create, move or delete any file except your own output file `kamma/threads/20261129_grammar_tsv_sync_bpc/scratch/group_<k>.md` (path given in your task). No git commands that change anything.
- Read TSVs with Python's `csv` module (`delimiter='\t'`), never by splitting lines: some cells hold quoted multi-line text. Run Python as `python3 -c ...` or a script in the session scratchpad (never in the repo).
- Read the whole lesson page(s) for each TSV, including prose rules and footnotes, not just the tables. "Stated rules" = tables plus endings, tags and rules stated in lesson prose. Exercise sentences and `*_home_work.md` do not count.
- Quote lesson text **verbatim** (copy the exact characters, including `**` bold markers, from one line of the file) so it can be found with grep. If no lesson line supports a finding, it is not a finding: put it under "Unsure" with the reason.
- Do not check lexical glosses (the English meaning of the word itself): the words are not course words. Do check the grammatical part of `eng` ("from …", "for …", "of …", "o …!", "he …s", "they …", "you all …", "let him …", plural "(those who are) …" etc.).
- Spelling errors in Pāli forms (`pali`, `related`) are in scope, e.g. a missing long vowel in an alternate form (`kayamhā` for `kāyamhā`), but only when the stem in `of` or the other rows show the correct spelling.

## Files

TSVs are in `/Users/deva/Documents/dpd-db/shared_data/pali_class/grammar/`. Lesson pages are in `/Users/deva/Documents/dpd-pali-courses/docs/bpc/`.

Three column layouts:

1. **Grammar layout** `id pali gramma of eng related decl-con pattern native`:
   - `pali` = the drilled form; `gramma` = its grammar tag(s); several readings are joined by `<br>` (e.g. `dat sg<br>gen sg`), and `eng` has one line per reading, in the same order, also joined by `<br>`;
   - `of` = the stem/headword; `related` = alternate forms of the same slot (other endings for the same case/number), `<br>`-joined; may be empty;
   - `decl-con` = `declension` / `conjugation` / `grammar`; `pattern` = paradigm label (e.g. `a-masc`, `ati-pr`);
   - `native` = Russian translation of `eng` (do not check or propose Russian; the main agent does that).
2. **Sandhi layout** `id example sandhi details result meeting pattern` (e.g. `vuddhi`): `example` = the input (e.g. `√dhar + *e + ti`), `sandhi` = the result word, `details` = the change (e.g. `a > ā`), `result`/`meeting` = the resulting / original vowel or letter. Check that the rule shown matches the lesson's stated rule and that `sandhi` follows from `example` under it.
3. **Abbreviation layout** `id abbrev meaning pali example explanation type` (e.g. `roots`): check group number, conjugational sign, Pāḷi group name and the worked example against the lesson's root-group table and pages.

## Correctness checks (per row)

1. Is the `gramma` tag a correct reading of the `pali` form under the lesson's paradigm and stated rules (endings, alternates, syncretisms)? Is a reading missing from a multi-reading cell when the lesson table gives the same form for another slot (e.g. lesson shows the same ending for nom pl and acc pl, but the row lists only one)? Is a reading listed that the lesson does not give?
2. Do the `related` alternates match the alternate endings the lesson gives for that slot (none missing, none extra, correctly spelled)?
3. Does the grammatical meaning in each `eng` line match the tag on the same line, using the lesson's own case/person meanings (look at how the lesson translates each case/person)?
4. Are `decl-con` and `pattern` consistent within the file (same label for the same paradigm; nothing obviously mislabelled)?
5. Tag style: report a tag only if it is wrong, not for harmless style variation, unless the file is internally inconsistent (e.g. `instr sg` vs `ins sg` in the same file).

## Coverage check (per pattern)

For each paradigm the lesson teaches that this TSV drills, list every slot the lesson's table gives (case/number for nouns, pronouns, participles, numerals; person/number per tense/mood for verbs; each formation type for absolutives/infinitives/participles/adverbs; each rule for sandhi), and each alternate ending. Mark each as `covered` (by some row's `gramma` tag or `related` entry — give one id) or `missing`. For a slot whose form is identical to another (syncretism), it is covered if a row lists that reading.

For a `missing` slot, the main agent will draft a new row; you just state the slot, the ending(s) from the lesson, and the quoted lesson line.

## Output format (Markdown, your group file)

For each TSV, in the order given in your task:

```
## <tsv name>

Lesson files: <paths>
Rows checked: <N>   (N must equal the number of data rows, i.e. records minus the header)

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |

(kind = `wrong` for a cell to change, `missing` for an uncovered slot; for `missing`, id = `new`, column = `row`, old = empty, proposed = slot + ending.)

### Unsure

- <id or slot>: <question> — <why the lesson does not settle it>
```

Write `None.` under a heading that has no entries. Inside table cells keep `<br>` as written in the TSV; escape a literal `|` as `\|`.

End your reply to the main agent with: file written, per-TSV rows checked, number of findings and unsure items per TSV.
