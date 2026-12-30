# Draft — A build-time underline convention for the syntax task in `ipc_key/`

- **Origin:** owner request, 2026-12-01: the keys cannot underline, although the original course asks the student to underline the subject, object(s) and predicate. Add a reserved plain-text marker, like the spaced ` / ` rule for `<br>`, and apply it in `ipc_key/` wherever the sentence "**Please pay attention to the syntax: identify the subject, object(s), and predicate of the sentences**" appears.
- **Status:** done 2026-12-30 by thread `20261222_key_syntax_underline`; its `spec.md` replaces this draft where they differ.
- **Scope:** the seven key files that carry the instruction (`docs/ipc_key/23_class.md` … `29_class.md`) and the build layer that has to render the marker in web, PDF and DOCX. The exercise files and lesson pages that carry the same instruction keep their current wording; changing them back to "underline" is a separate decision (see below).

## Requirement

1. Decide on one plain-text marker that means "underline" and record it as a reserved convention in `AGENTS.md` → Project Principles, in the same shape as the spaced ` / ` (stacked cell) and `— ` (attribution) rules.
2. Render that marker as a real underline in all three outputs: website, PDF, DOCX.
3. Apply it to the Pāli sentences in the seven keys so each sentence shows which word is the subject, which are the object(s) and which is the predicate.
4. Keep the sources clean Markdown: no raw `<u>`, no `attr_list`, no HTML. The marker stays readable in the `.md` itself.

## Current state (verified 2026-12-01)

### The instruction

- Every key from class 23 to class 29 has the line once, as its own bold line, immediately before the first exercise:
  - `docs/ipc_key/23_class.md`, `24_class.md`, `25_class.md`, `26_class.md`, `27_class.md`, `28_class.md`, `29_class.md`.
- The same instruction also appears eleven times in `docs/ipc_ex/23_class.md` … `29_class.md` (classes 23–26 have it twice each, once per half of the exercise) and once in `docs/ipc/class_24/7_home_work.md`. Not in scope here.
- The migrated Markdown says **identify**; the originals say **underline**. `sources/IPC_Key_to_Exercises.docx` and `sources/IPC_Exercises.docx` both read "underline the subject, object(s), and predicate of the sentences". The word was changed during migration because underline was not expressible.

### What the keys mark today

Nothing marks the three roles. Bold in the key sentences marks the word the class is about — the form to break up into prefix + root + sign + ending — and that is not the same set as the predicate:

- `docs/ipc_key/23_class.md`: `**pavisati**` (verb, predicate) but also `**purohitena**` (noun, not a predicate), because class 23 breaks up prefixes.
- `docs/ipc_key/24_class.md`: `**jāyetha**`, `**ajāyamāno**`, `**jīyissati**` … all verbs and participles.
- `docs/ipc_key/27_class.md`: `**sito**`, `**asampakampiyo**` — participles.

So bold is already overloaded: it means "this word needs a construct in the last column", not "this is the predicate". An underline marker must nest with it (one word can be both), or the two roles collide.

### Sentence inventory (see decisions)

| Key file | Sentences |
| --- | --- |
| `23_class.md` | 26 numbered items |
| `24_class.md` | 20 |
| `25_class.md` | 19 |
| `26_class.md` | 20 |
| `27_class.md` | 17 |
| `28_class.md` | 18 |
| `29_class.md` | 6 verses, each written twice: once as a stanza and again line by line after a `---` separator |

About 126 sentence groups, roughly 132 passages to mark once class 29's repeats are counted.

### The originals never demonstrated the marking either

- `sources/IPC_Key_to_Exercises.docx`: **0** underlined runs in the whole document, and only 26 bold runs.
- `sources/Intermediate_Pāli_Course.docx`: 23 underlined runs, all emphasis artifacts left over from Google Docs ("Class 16", "may be", "rare", "can"), none on Pāli.
- `sources/IPC_Exercises.docx`: 1 underlined run.

So there is no reference implementation to copy: the scheme has to be designed, not recovered.

### What the renderers can do

| Output | Renderer | Relevant capability |
| --- | --- | --- |
| Web | MkDocs Material, Python-Markdown | `attr_list`, `tables`, `md_in_html`, `nl2br`, `pymdownx` highlight / inlinehilite / snippets / superfences. **No `pymdownx.caret`.** |
| PDF | WeasyPrint, Python-Markdown | `toc`, `tables`, `fenced_code`, `attr_list`, `sane_lists`, `md_in_html`, `nl2br`. CSS `text-decoration` supported. |
| DOCX | Pandoc | `markdown+hard_line_breaks`; the `underline` span class maps to real Word underline. |

Consequences:

- `^^text^^` is **not** interpreted by either Python-Markdown build; today it prints literally. Pandoc's `markdown` reads `^…^` as superscript, so a raw `^^` must never reach Pandoc — it has to be rewritten before conversion.
- `[text]{.underline}` works through `attr_list` in web and PDF (as `<span class="underline">`) and natively in Pandoc DOCX, but `identity/` has **no `.underline` rule**: `identity/dpd.css` only has `.underlined`, a `border-bottom` style used by the dictionary, and that file must not be edited. It would also break the "no `attr_list` in the six course folders" rule.
- Raw `<u>` renders in web and PDF but is forbidden in sources and silently dropped by Pandoc.
- Nothing needs a new dependency if the marker is handled in the build layer.

## The ` / ` precedent (what "similar" means concretely)

- The rule is a sentence in `AGENTS.md` → Project Principles, describing how an author writes the source.
- One helper in `tools/clean_markup.py` (`stack_table_cells`, and `mark_attributions` for the `— ` rule) is called from all three pipelines: `tools/markup_hook.py` for web, `generate_pdfs.pre_process_content` for PDF, and `generate_docx.aggregate_markdown` for DOCX, which emits a real `<w:br/>` through an openxml snippet.
- `scripts/convert_br_markup.py` guards the sources against the old markup and runs with `--apply` in both preprocessing scripts.
- The full description of each convention lives in `kamma/tech.md` → Clean markup conventions, so a future agent knows where the rule is implemented.

An underline convention should copy exactly that shape: one authoring sentence, one helper, three call sites, one line in `tech.md`.

## Options — the marker

1. **Reserved `^^…^^`, converted at build time (recommended).** It reads as "underline" and matches the pymdownx caret convention, so it looks familiar. `clean_markup` rewrites it to `<u>…</u>` for web and PDF, and to `[text]{.underline}` for Pandoc. No dependency, no change to the six extension lists. The only other `^` in the six folders is the exponent in `docs/bpc/class_12/3_card.md` (`10^12`) and one escaped literal `\^` in `docs/ipc/class_16/12_vowel_ref_table.md`; a doubled caret does not collide with either, but the helper must require both carets on the same line.
2. **`[text]{.underline}` written in the sources.** No conversion needed and Pandoc handles it natively, but it breaks the clean-Markdown rule, needs a new CSS rule, and leaves `^^`-style shorthand unavailable later.
3. **Raw `<u>…</u>`.** Rejected: forbidden in sources, lost in DOCX.
4. **Enable `pymdownx.caret`.** Rejected: web-only. The PDF build uses plain Python-Markdown, so a second implementation would still be needed, plus DOCX handling.

## Options — the roles

The instruction names three roles. One underline cannot distinguish them, so the choice matters:

1. **One underline for subject, object(s) and predicate (recommended for a first pass).** Literal reading of the instruction, smallest mechanism, one marker to teach. The roles stay distinguishable from the grammar column (`masc.nom.sg` is the subject, `acc` the object) and from the verb/participle rows.
2. **Three distinct marks.** For example underline for the subject, a dotted or double underline for the object(s), and bold retained for the predicate. Needs three renderings in three outputs; double underline in DOCX needs post-processing; WeasyPrint and browsers both accept `text-decoration: underline double`.
3. **Underline subject and object only, keep bold for the predicate.** No new mark for the predicate, but bold is already taken by "break this word up", so the two meanings would be indistinguishable in classes 23–28.

## Implementation sketch (not started)

- New helper in `tools/clean_markup.py` beside `stack_table_cells` and `mark_attributions`, with a name that says what it does (for example `mark_underlines`).
- Call it from `tools/markup_hook.py`, `generate_pdfs.pre_process_content` and `generate_docx.aggregate_markdown`; the DOCX side writes `[text]{.underline}`, the other two write a span or `<u>`.
- Add `.underline { text-decoration: underline; }` (or the chosen class) to `identity/extra.css`. Never to `identity/dpd.css`, which mirrors upstream DPD.
- Extend `kamma/edits/scripts/verify_key.py` normalisation: `sentence_of` and `clean_word` strip `**` and `\#` today but not the new marker. The row-versus-sentence check splits the sentence on whitespace, so `^^jāyetha^^` would stop matching the row word `jāyetha`, and the same happens to "word not in sentence" diagnostics.
- Nested markup: the marker has to work around `**bold**` in both orders, and around `\#` escapes and footnote refs (`[^31]`), which sit inside table cells and sometimes inside sentences.
- Multi-line sentences: every newline is a hard break in all three outputs, and several key sentences span two or three lines. Either mark per line, or make the helper tolerate a newline inside the marker.
- Class 29 writes each verse twice (stanza, then line by line). Decide whether both copies are marked; an inconsistent key would look like an error.
- Data preservation: only markers are added; not one character of Pāli, gloss or translation changes.

## Acceptance checks

- No literal `^^` in the built website, PDF or DOCX; underline is visible in all three.
- Every sentence in the seven keys carries the marking agreed under "Options — the roles"; count the marker pairs with a search and compare against the inventory table.
- `uv run python kamma/edits/scripts/verify_key.py` exits 0.
- `uv run python scripts/convert_br_markup.py` (dry run, then `--apply` in the preprocessing scripts) reports no problems and no data loss.
- `rg '\^\^' docs/bpc docs/bpc_ex docs/bpc_key docs/ipc docs/ipc_ex` returns nothing: the marker is used only where this task puts it.
- No raw HTML and no `attr_list` in the six course folders.
- Worth a browser check after `./scripts/cl/pali-build-website` at desktop and narrow width, plus one key page in Word, because underline spans can cross a line break differently in each renderer.

## Decisions still needed

- **Marker:** `^^…^^` (recommended), `[text]{.underline}` written by hand, or something else. The chosen marker has to be free in the sources; `__` is bold and `~~` / `==` are unused but read as strikethrough / highlight in other tools.
- **Roles:** one underline for all three, or three visually distinct marks.
- **Wording:** once underline exists, do the seven keys, the nine exercise lines and `docs/ipc/class_24/7_home_work.md` go back to the original "**underline** the subject, object(s), and predicate"?
- **Class 29 duplicates:** mark both the stanza and the line-by-line repeat, or only the repeat that has tables under it?
- **Already-bold words:** for a predicate that is also a word to break up (most of classes 24–28), does the key show bold and underline together, or does one win?
- **Scope:** keys only, or also the exercise pages so the student sees the same marking they are asked to produce? The request says `ipc_key/` only; this is recorded as the default.

## Incidental findings (out of scope, not to be fixed here)

- `docs/ipc_ex/23_class.md` has two "extra task" lines. The first still carries stray escapes from the migration: `*object(s),*` and `\*predicate\*`.
- The phrase is "extra task" in class 23 and "Please pay attention to the syntax" in classes 24–29, so a search for one wording misses the other.
