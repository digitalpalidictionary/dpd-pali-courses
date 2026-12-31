# Course edit guide

Read `kamma/edits/common.md` first; this file adds what is specific to this repo. Entry point for agents: the `edit-all` skill (`.claude/skills/edit-all/SKILL.md`, local) and AGENTS.md → Course Edits.

## Scope

- In `docs/` the English folders only: `docs/bpc*` and `docs/ipc*`.
- The two Pali class Anki decks in dpd-db: the grammar TSVs (grammar deck) and the `class_*` fields of the SBS table (vocabulary deck).
- Use this guide for: a key row, an exercise row, a translation, a lesson-page fix, an item moved between main and Extra, the SBS sync of any such change, a card of these decks, a feedback row (→ Feedback rows of this repo), and applying approved audit fixes.

## Places a change can touch

Check every place for every edit.

| Place | What must match |
| --- | --- |
| `docs/bpc_key/`, `docs/ipc_key/` | the analysis row (POS, grammar, gloss, root), the Pāli sentence line, the bold translation |
| `docs/bpc_ex/` | the same sentence; prefilled cells only. Empty cells stay empty; deliberate prefills for material not yet covered stay. |
| `docs/ipc_ex/` | no grammar prefills, but tables and sentences that must match the key |
| `docs/bpc/`, `docs/ipc/` (lesson pages) | a fix made there: check the matching ex and key. Key sentences are not quoted verbatim in lesson pages (verified 0/409 BPC, 0/258 IPC), so for a key edit change lesson pages only if the request names them. |
| SBS table in dpd-db | `class_*` fields (sentence, translation, the headword the example sits on), `class_anki` = class number, `class_extra` (Extra flag) |
| Grammar TSVs in dpd-db (`../dpd-db/shared_data/pali_class/grammar/*.tsv`) | source of the Anki grammar deck for the lesson pages in `docs/bpc/` and `docs/ipc/`: one file per grammar topic (e.g. `a_masc.tsv`, `pr.tsv`, `v_sandhi.tsv`); form, grammar tag, gloss, related forms, sandhi details |
| `docs/generated/` | never edit by hand: exporter output |
| `kamma/audit/decisions.md`, `kamma/audit/classes/` | the decision is recorded; open audit rows for the same place are removed or corrected |

## Rules

**Exercise sync.** Key and exercise must stay in sync: always correct the corresponding sentences and tables in the exercise folder (`docs/bpc_ex/` or `docs/ipc_ex/`), and in the key too when the change started in a lesson page.
- BPC: the exercise also has some prefilled values in the grammatical analysis. Keep the prefilled values that were deliberately chosen for material not yet covered at the time of that sentence. When you change some grammar in the key, double-check whether the exercise has that grammar prefilled too; if so, correct it and sync it with the key.
- IPC: the exercise has no grammatical analysis, but it still has tables, and something from the change may be relevant there.

**Sandhi apostrophes, IPC (owner rule).** For the keys see `common.md` → Rules, Sandhi apostrophes. The IPC exercise sentence has none: finding the sandhi is the student's task. `kamma/audit/scripts/key_vs_ex.py` ignores apostrophes. Sandhi drill tables (`tattha + ahaṃ | tatthāhaṃ`) show the joined form without an apostrophe.

**Words with `na`, exceptions (owner rule).** The rule is in `common.md` → Rules, Words with `na`. IPC classes 19 and 20 teach compounds: there such a word keeps its compound type and its part rows (`na-`, `prefix`, `neg`). BPC class 15 keeps the split of `nappaṭikaroti` and `nappaṭiggaṇhāti`, because the exercise asks for it.

**Apostrophe inside a compound (owner rule).** See `common.md` → Rules, Apostrophe inside a compound. The BPC exercises follow the key; the IPC exercises have no apostrophes.

**Part notation, footnotes.** The notation is in `common.md` → Rules, Parts of sandhi and compounds. Each course folder explains it once per depth, in a footnote at the first part of that depth (bpc: class 1 `sammā-`, key and exercise).

**SBS sync, courses.** Every key sentence is stored in the SBS table as `class_*` fields (`class_anki` = class number). The translation column is `class_example_translation`, the Pāli text `class_example`. `uv run python kamma/edits/scripts/sbs_sync.py check <key file> --since <rev>` lists what the edit put out of sync.

**Class 1 is left out of the SBS sync (owner rule).** Class 1 is vocabulary only: it has no exercise, and its cards (`class_anki` = 1) do not follow the example and translation pattern. Never change or report them in a sync; `sbs_sync.py check` leaves the class out.

**Grammar TSV sync, lesson pages.** The grammar tables of the lesson pages (`docs/bpc/`, `docs/ipc/`) and the grammar TSVs in `../dpd-db/shared_data/pali_class/grammar/` (the Anki grammar deck) must agree; they are "other synced data" in `common.md` → Owner gate. When an edit changes a grammar fact in a lesson page (an ending, a form, a grammar tag, a gloss, a sandhi rule), check the TSV of that topic (lesson page ↔ TSV: `grammar-tsv-map.md`) and propose the matching TSV change in the same proposal; when it changes a TSV row, check the lesson page. The TSVs live in dpd-db: change them as in Changing the grammar TSVs (below), keep the column layout, existing `id`s and row order of the file, and do not touch `sheet_order.txt` unless a file is added. An `eng` change comes with the matching Russian `native` change. A new row is appended with an `id` unique across all grammar TSVs; its card lands in the parent deck, so give the owner its id to move it into the subdeck by hand. Record every such card (date, TSV, id, example, subdeck from `grammar-tsv-map.md`) in `kamma/drafts/anki-moves.md` in the same edit, so no move is lost before the next deck update; the owner removes a line once the card is moved.

**Two sandhi symbols side by side (owner rule).** In the IPC lesson pages, where two sandhi images stand together between two letters, the first acts on the left letter and the second on the right (`a`, Pac-Man backward, blast, `a` > `ā`: the left `a` is eaten, the right one lengthened). If both changes affect the same letter, use one symbol: `taṃ`, turn, `eva` > `taññeva`, not turn + ×2.

**`verify_roots.py` known false report.** `ipc_key/18_class.md` `-soto` (`√su` hear is right; the lookup key `soto` gives only `sota 1`).

**Moving an item between main and Extra.** When an approved edit moves an exercise item from the main list to `## Class N Extra` or back (e.g. it turns out to be an irregular case):

1. Move the whole item (header line with its link, Pāli line, table, bold translation) byte for byte, in the key and in the matching exercise folder (`docs/bpc_ex/` or `docs/ipc_ex/`) together; no line may be lost.
2. Append it at the end of the target list, then renumber both lists in both files (only the leading `N.` of each item header).
3. SBS: set `class_extra=extra` on the item's rows when it moves to Extra, `class_extra=` (empty) when it moves to main: `uv run python kamma/edits/scripts/sbs_sync.py set <id> class_extra=extra` (dry run, then `--apply` after approval and a backup). `check` does not compare `class_extra`; confirm with a query on `class_anki` + `class_source`.
4. Run `uv run python kamma/edits/scripts/verify_key.py`; it must exit 0.

**Record of decisions, sections.** The rule is in `common.md` → Rules, Record of decisions. The sections of the courses in `kamma/audit/decisions.md` are `## Many classes` and `## Class 1` … `## Class 29`. Example: ``2026-11-29 | bpc_key + bpc_ex class 5, Raṭṭhapāla sentence, `aññadatthu` | changed: `aññadatthu`; not `añña'd'atthu` | DPD headword; bpc-key audit``

### Changing the grammar TSVs

For every change in `../dpd-db/shared_data/pali_class/grammar/`, whether it starts from a lesson page or from a card.

**How to change a cell**
- By script, never by hand or in a spreadsheet program. Only what the owner asked for or approved; no scan for other errors on the side.
- First a dry run: every match with file, row, column and context, so that the owner can strike out false ones. Then only the approved matches.
- Key: file + id + column + the full old value, with exactly one hit; the id alone is not enough.
- A cell with several parts (`<br>`): match the exact old part, never its position. `eng` and `native` often have fewer parts than `gramma`, because one part covers several labels. Align parts with labels only when the numbers are equal.
- Do not count or replace by a piece of text: an old part can be the beginning of its corrected form.
- Read the TSVs with the normal `csv` quoting: `opt`, `opt_be` and `adv` have cells with line breaks and tabs inside.
- When the owner approves "all", still leave out the unclear cells and show them on their own.

**Checks**
- `git diff` on the grammar folder shows exactly the approved cells; row and column counts of the touched files are unchanged, except for an approved new row.
- `(cd ../dpd-db && uv run python scripts/work_with_csv/anki_class_grammar.py)` ends without an amber or red line. It also writes field lists into study-tools: compare `git status --short` there before and after, and report a change without undoing it.
- `(cd ../dpd-db && uv run pytest tests/test_anki_class_grammar.py tests/test_anki_class_grammar_feedback.py)`. These tests do not read the real TSVs, so they do not replace the two checks above.
- Look a doubtful gloss up in DPD (`dpd_lookup.py`) before calling it wrong.

**Conventions of the `eng` and `native` columns**
- The order of the parts follows `gramma` (acc pl, then loc sg).
- Placeholder noun in the adjective files: feminine `(вещь)`, masculine and neuter `(предмет)`; a row for all genders keeps `(вещь)`. Adjective and relative pronoun agree with it; plural in the same way (`вещи`, `предметы`).
- Second person: `ты` for singular, `вы все` for plural.
- The accusative singular of living beings stays in the dictionary form in `native`.
- A participle in an oblique case is declined too (gen sg `возникшего`, gen pl `возникших`).

**Left as they are on purpose** (do not report as errors): plurals for feminine only (`великие (вещи)`), and shared parts for several genders in `a_adj` and `a_ptp`.

### Syntax marking in the IPC keys

In the sentences of `docs/ipc_key/` classes 23–29: subject is `**bold**`, object is `*italic*`, predicate is underlined (the reserved marker below). Bold that means "break this word up" goes only in the tables of these classes.

The marking follows the colours of the source `sources/IPC_Key_to_Exercises.docx` (the source showed the answer with colours, lost in the move to Markdown). Where the source's colour goes against the grammar row, the grammar row wins; a word that the source leaves without colour is marked by its grammar row too.

- **Predicate:** finite verbs, also where the source has them as subject or object; absolutives and participles of necessity.
- **Subject:** nominatives, also all of them in a sentence without a verb (`eso hi, bhikkhu, brahmā`), and the subject of a passive.
- **Object:** accusatives, datives with their verb (`gilānassa dānaṃ deti`, `na tassa hoti`; the lesson `docs/ipc/class_24/3_caus.md` teaches indirect objects) and cases the verb governs (`ramāma vane`, `ottappati kāyaduccaritena`).
- **Not marked:** vocatives; the genitive of the owner; the genitive absolute; place and time; a genitive or instrumental that only belongs to a noun (`idaṃ me kāyakammaṃ`, `idaṃ kāyena kammaṃ`).
- **Particles** (`ca`, `vā`, `na`, `pana`, `nu`, `ve`, `mā`, `nāma`, `eva`, `'pi`, `'ti`) are never marked, also where the source colours them inside a phrase (owner: "do not keep particles"). `n'atthi` marks only `atthi`. A negative written as one word (`nappaṭikkosiṃsu`, `nacchādesi`) is marked whole.
- The line-by-line copies in class 29 stay unmarked; the source does not colour them.

### Rules in AGENTS.md

AGENTS.md is always loaded; these rules apply to every edit. Read them there:

- **Data preservation**: AGENTS.md → Project: DPD Pāḷi Courses
- **Clean Markdown**: AGENTS.md → Project Principles → Clean Markdown Sources
- **Reserved ` / `**: AGENTS.md → Project Principles
- **Reserved `— `**: AGENTS.md → Project Principles
- **Reserved `^^`**: AGENTS.md → Project Principles
- **No line numbers in lasting documents**: AGENTS.md → Project Principles
- **Key verification**: AGENTS.md → Key Verification

## Feedback rows of this repo

The process is in `common.md` → Feedback from the forms; the own repo is `pali`. The start of the id says where a row comes from.

- **`courses-…`, a course page.** The place is the page: `docs/<place>.md`. Trust it, not the course named in the details, which can be wrong. `[no such page]` or free text: search for the words of the suggestion.
- **`sbs-…`, a grammar card.** The place is normally the front of the card, the second column of the grammar TSVs: `grep -n "<front>" ../dpd-db/shared_data/pali_class/grammar/*.tsv`. In older rows the front may stand in the correction and the suggestion in the place, and a row can name two cards. Several hits, or none: show what was found and ask. Then check the lesson page (`grammar-tsv-map.md`), the Russian `native` cell and the other TSV rows that name the same form, and follow Changing the grammar TSVs.
- **`vocab-…`, a vocabulary card.** The place is the headword: `uv run python kamma/edits/scripts/sbs_sync.py show "<headword>"`. The class is `class_anki`; the numbers after the type in the details (`CLASS-12-07`) are the date of the deck.
  - Example, translation, source or Extra: the key sentence and SBS change together, as in any edit.
  - Meaning, grammar, root or construction: check it with `dpd_lookup.py`, then hand the row over to `dpd`. If the meaning changes, check the gloss in the key too (`common.md` → Rules, Analysis and translation tell one story).
- **`note-…`, a quick note of the owner.** The place is what the note or its picture shows; go on as for a row of that kind. How to treat it: `common.md`.

## Steps, course commands

The steps are in `common.md` → Steps. Course specifics:

- **Step 1, Request.** List each affected sentence as file, class, item, source.
- **Step 2, Locate.** `uv run python kamma/edits/scripts/sbs_sync.py find "<text>" --class <N>` / `show <id>`; the text sentence is the key sentence. Find the exercise row too (`docs/bpc_ex/` or `docs/ipc_ex/`). Look for open audit rows on the same words in `kamma/audit/classes/class_NN.md`.
- **Step 3, Proposal.** Include the exercise row when it is prefilled, and `class_extra` for a main ↔ Extra move.
- **Step 5, Verify files.** `uv run python kamma/edits/scripts/verify_key.py` exits 0; `git diff docs/` shows only the approved lines. A new footnote takes the next free number of the whole folder, with one definition for each reference (two words never share one); then run `uv run python kamma/audit/scripts/mech_checks.py docs/<folder> --folder-footnotes`.
- **Step 6, Apply SBS.** Re-check with `uv run python kamma/edits/scripts/sbs_sync.py find "<old text>" --class <N> --source <source>` (must list nothing) and, for each touched key file, `uv run python kamma/edits/scripts/sbs_sync.py check <key file> --since <pre-apply rev>` (optionally `--class <N>`, `--only TRANS PALI POS ORPHAN NO-SBS`): no issue. `check` does not compare `class_extra`: confirm it with a query.
- **Step 8, Record.** The check of the open audit rows: `uv run python kamma/audit/scripts/verify_rows.py docs kamma/audit/classes/class_NN.md`.
