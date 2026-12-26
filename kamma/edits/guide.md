# Course edit guide

Read `kamma/edits/common.md` first; this file adds what is specific to this repo. Entry point for agents: the `edit-all` skill (`.claude/skills/edit-all/SKILL.md`, local) and AGENTS.md → Course Edits.

## Scope

- English folders only: `docs/bpc*` and `docs/ipc*`.
- Use this guide for: a key row, an exercise row, a translation, a lesson-page fix, an item moved between main and Extra, the SBS sync of any such change, and applying approved audit fixes.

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

**Sandhi apostrophes, IPC (owner rule).** The IPC key marks every sandhi with an apostrophe, in the sentence and in its table rows (`n'eso`, `c'āhaṃ`, `evañ'ca`, `seyyathā'pi`). The IPC exercise sentence has none: finding the sandhi is the student's task. `key_vs_ex.py` ignores apostrophes. Sandhi drill tables (`tattha + ahaṃ | tatthāhaṃ`) show the joined form without an apostrophe.

**SBS sync, courses.** Every key sentence is stored in the SBS table as `class_*` fields (`class_anki` = class number). The translation column is `class_example_translation`, the Pāli text `class_example`. `uv run python kamma/edits/scripts/sbs_sync.py check <key file> --since <rev>` lists what the edit put out of sync.

**Grammar TSV sync, lesson pages.** The grammar tables of the lesson pages (`docs/bpc/`, `docs/ipc/`) and the grammar TSVs in `../dpd-db/shared_data/pali_class/grammar/` (the Anki grammar deck) must agree. When an edit changes a grammar fact in a lesson page (an ending, a form, a grammar tag, a gloss, a sandhi rule), check the TSV of that topic (lesson page ↔ TSV: `grammar-tsv-map.md`) and propose the matching TSV change in the same proposal; when it changes a TSV row, check the lesson page. The TSVs live in dpd-db: edit them only after approval, keep the column layout, existing `id`s and row order of the file, and do not touch `sheet_order.txt` unless a file is added. An `eng` change comes with the matching Russian `native` change. A new row is appended with an `id` unique across all grammar TSVs; its card lands in the parent deck, so give the owner its id to move it into the subdeck by hand. Record every such card (date, TSV, id, example, subdeck from `grammar-tsv-map.md`) in `kamma/drafts/anki-moves.md` in the same edit, so no move is lost before the next deck update; the owner removes a line once the card is moved.

**Two sandhi symbols side by side (owner rule).** In the IPC lesson pages, where two sandhi images stand together between two letters, the first acts on the left letter and the second on the right (`a`, Pac-Man backward, blast, `a` > `ā`: the left `a` is eaten, the right one lengthened). If both changes affect the same letter, use one symbol: `taṃ`, turn, `eva` > `taññeva`, not turn + ×2.

**Prefix + root cells (owner rule).** A table cell that gives a prefix with the root (`pa √as`, `ā + √nī`) follows the root-meaning rule (`kamma/edits/common.md` → Rules, Root meanings): the gloss is the `root_meaning` of the word's homonym, even when the prefix is there. Exception, kept rare: where the prefix gives a sense the root meaning lacks and the row's translation depends on it, give the prefixed verb's meaning, without a leading `to` (`vi + ā + √kar | answer`, `abhi + √nand | approve`, `abhi + √vad | welcome`). `verify_roots.py` checks prefix + root cells; such an exception shares no word with the root meaning, so it is not reported.

**`verify_roots.py` known false report.** `ipc_key/18_class.md` `-soto` (`√su` hear is right; the lookup key `soto` gives only `sota 1`).

**Moving an item between main and Extra.** When an approved edit moves an exercise item from the main list to `## Class N Extra` or back (e.g. it turns out to be an irregular case):

1. Move the whole item (header line with its link, Pāli line, table, bold translation) byte for byte, in the key and in the matching exercise folder (`docs/bpc_ex/` or `docs/ipc_ex/`) together; no line may be lost.
2. Append it at the end of the target list, then renumber both lists in both files (only the leading `N.` of each item header).
3. SBS: set `class_extra=extra` on the item's rows when it moves to Extra, `class_extra=` (empty) when it moves to main: `uv run python kamma/edits/scripts/sbs_sync.py set <id> class_extra=extra` (dry run, then `--apply` after approval and a backup). `check` does not compare `class_extra`; confirm with a query on `class_anki` + `class_source`.
4. Run `uv run python kamma/edits/scripts/verify_key.py`; it must exit 0.

**Record of decisions (owner rule).** `kamma/audit/decisions.md` holds the owner's decisions on course material. Audits and edits read it, so a later run does not ask again or go against it.
- Sections: `## Many classes`, `## Class 1` … `## Class 29`. Columns: `Date | Place | Decision | Why / source`.
  - Place: file, item and word. Never a line number.
  - Decision: starts with `kept`, `changed` or `refused`, then the exact form that stands and the form that was refused. The owner's own words in quotes where they exist.
  - Why / source: the reason, or `not recorded`; then the audit row, history file or commit.
  - Example: `2026-11-29 | bpc_key + bpc_ex class 5, Raṭṭhapāla sentence, aññadatthu | changed: aññadatthu; not añña'd'atthu | DPD headword; bpc-key audit`
- Record a choice that a later audit could question (spelling, tag, gloss, root, compound type, translation, layout), and every refusal. Not typos, links or footnote numbers. A decision that is already a rule in `common.md`, `guide.md` or `AGENTS.md` is not repeated.
- Only clear decisions go in: it stands in a history file, or the owner reworded the audit row, or the owner removed the row and the text is unchanged. Leave out anything else.
- **What counts as a decision (owner rule):**
  - Recorded: a point discussed with the owner one by one; a change the owner asked for with the edit skill; a general principle discussed with the owner (e.g. how to mark `ger` and `abs`). A principle is one point, even if it changes many places: it goes to `## Many classes`.
  - Not recorded: a row approved in bulk (one answer for a whole list) or applied without asking, because the owner has not read it. Only a row that the owner names in the answer (refused, or with other wording) is. Owner: "none of that should go to the decisions because I didn't read them, I just trust you".
- Never invent a reason, a date or the owner's words.

### Rules in AGENTS.md

AGENTS.md is always loaded; these rules apply to every edit. Read them there:

- **Data preservation**: AGENTS.md → Project: DPD Pāḷi Courses
- **Clean Markdown**: AGENTS.md → Project Principles → Clean Markdown Sources
- **Reserved ` / `**: AGENTS.md → Project Principles
- **Reserved `— `**: AGENTS.md → Project Principles
- **No line numbers in lasting documents**: AGENTS.md → Project Principles
- **Key verification**: AGENTS.md → Key Verification
- **Translation brackets**: AGENTS.md → Course Audits
- **Sutta links**: AGENTS.md → Sutta Links

## Steps, course commands

The steps are in `common.md` → Steps. Course specifics:

- **Step 1, Request.** List each affected sentence as file, class, item, source.
- **Step 2, Locate.** `uv run python kamma/edits/scripts/sbs_sync.py find "<text>" --class <N>` / `show <id>`; the text sentence is the key sentence. Find the exercise row too (`docs/bpc_ex/` or `docs/ipc_ex/`). Print the class's decisions: `awk -v n=<N> '/^## /{p=($2=="Many"||$3==n)} p' kamma/audit/decisions.md`. Look for open audit rows on the same words in `kamma/audit/classes/class_NN.md`.
- **Step 3, Proposal.** Include the exercise row when it is prefilled, and `class_extra` for a main ↔ Extra move. If the request reverses a decision, name it (date, place). The owner's new decision wins and replaces the old row.
- **Step 5, Verify files.** `uv run python kamma/edits/scripts/verify_key.py` exits 0; `git diff docs/` shows only the approved lines.
- **Step 6, Apply SBS.** Re-check with `uv run python kamma/edits/scripts/sbs_sync.py find "<old text>" --class <N> --source <source>` (must list nothing) and, for each touched key file, `uv run python kamma/edits/scripts/sbs_sync.py check <key file> --since <pre-apply rev>` (optionally `--class <N>`, `--only TRANS PALI POS ORPHAN NO-SBS`): no issue. `check` does not compare `class_extra`: confirm it with a query.
- **Step 8, Record.** Write the decision to `kamma/audit/decisions.md` (Rules → Record of decisions), then remove or correct the open audit rows for the same place.
