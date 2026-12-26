# Edit skill: shared rules

Shared by the `edit-all` skill in two repos: dpd-pali-courses (courses) and study-tools (pali-class). These live in dpd-pali-courses and are symlinked into study-tools (edit them here): `kamma/edits/common.md` (this file), `learnings.md`, `improvements.md` and the whole `kamma/edits/scripts/` folder. Local to each repo: `kamma/edits/guide.md` (scope, places, commands; it says "Read `common.md` first"), `handoff.md`, `history/`, `backups/` and the `edit-all` skill.

**Sibling-skill note.** The skill exists in two repos. When you improve either skill (its local `guide.md` too, not only this file), consider whether the sibling needs the same change, and log it in `kamma/edits/improvements.md`.

One edit = one owner request. It may touch several sentences. Never write DPD headwords: a needed DPD change is only a suggestion listed for the owner. The SBS table is the only part of dpd-db an edit writes.

## Start of session

Edits come in large numbers. Never read past edits; read only the files named in item 1.

1. Read `kamma/edits/guide.md`, `kamma/edits/common.md` (this file), `kamma/edits/handoff.md`, `kamma/edits/learnings.md` and `kamma/edits/improvements.md`. Nothing else. Never read `kamma/edits/history/`: it is a write-only log.
2. **Warn first.** Start your first reply with a short warning, one line each, naming: the open request in `handoff.md` if there is one (the first non-title line is not "Nothing open."), the lines under "Postponed" and "Noticed in docs/", and the open points in `improvements.md`. If the open request or a postponed one was partly applied (files or SBS already written), say so.
3. **The owner decides.** If there is an open request, ask the owner: resume, postpone or drop. Resume only when the owner says so.
   - Postpone: move it to `handoff.md` → "Postponed" as one line (date, request, step reached, approval, pre-apply rev, backup if any), reset the top block to "Nothing open." and start the new request at Step 1.
   - Drop: remove only the open request: reset the top block to "Nothing open." (the rest of `handoff.md` stays as it is) and start the new request at Step 1.
   - With no open request, start at Step 1. A postponed request is resumed only when the owner says so: move its line back into the top block. If a postponed request was partly applied, ask the owner before the new edit touches the same files or SBS rows.
   - Noticed lines and improvements never stop the edit; work on one only when the owner says so.
4. Clean old backups (skip if `kamma/edits/backups/` does not exist, or if the handoff names a backup): delete SBS backups a month (30 days) old or older: `find kamma/edits/backups -name 'sbs_backup_edit_*.json' -mtime +29 -print -delete`.

## Rules

**SBS sync.** Every sentence of the text is also stored in the SBS table of dpd-db (the SBS group of the text), which feeds Anki and the other exports, so the SBS table must correspond to the text. When an edit changes a sentence's translation, its Pāli text, or the POS/headword of a word (e.g. noun → adj/pp, a separate DPD row), find and update the SBS rows with `uv run python kamma/edits/scripts/sbs_sync.py` (`find`, `show`; `replace`, `set`, `move`, `clear` change the DB and are a dry run until `--apply`). Get the owner's approval before writing to the DB. `find`, `show`, `move` and `clear` take `--group`; without it they act on the courses' `class` group, so outside the courses always pass the group named in `guide.md`.

**SBS write safety.** Back up the touched rows first. After writing to the SBS table, re-check every row of the same group and source for the old value (spelling variants and `<b>`-split rows are not grouped together).

**Not in SBS.** SBS may card a word of the text with a different inflected form, in a different sentence, under the word's DPD headword. A search for the text's exact form then finds nothing although the word is carded. So before calling a word "not in SBS", search the SBS example and source fields of every SBS group of the text for its other forms (`sbs_sync.py find "<stem>" --group <group>`) and look up its headword (`sbs_sync.py show "<headword>" --group <group>`), not only the exact bold form. Example of the principle (courses): the key form `abhinanduṃ` (`docs/bpc_key/4_class.md`) gives 0 rows with `find abhinanduṃ`, but the word is carded under the headword `abhinandi 1` with the form `abhinandi` ("āyasmā rāhulo bhagavato bhāsitaṃ abhinandi", class 4).

**Removed sentence (owner rule).** When an edit removes a whole sentence from the text, every word carded with that sentence would lose its example. Before clearing such a word's SBS row, search the rest of the text for another sentence with the word (any inflected form, as in Not in SBS) and re-card the word with it (`set`). Clear the row (`clear`) only when no other sentence in the text has the word. List both outcomes per word in the proposal table.

**Analysis and translation tell one story.** The table gloss follows DPD (the meaning of the chosen headword) and always carries the word's declension or conjugation (e.g. gen "of you; your"). The bold translation may be freer (synonyms, figurative wording). What must agree is the reading: the chosen headword and meaning, and the grammar (case, number, tense, person, construction).
- When an edit changes the reading in the table (another headword or meaning, or other grammar, e.g. dat → gen), change the gloss to carry it and change the translation to match.
- When an edit changes the translation so that it implies a different reading, change the table rows to match, using the DPD gloss of the new headword in the new grammar.
- A change of wording alone (a synonym within the same headword and grammar), on either side, needs no change on the other side.

A changed translation then goes to SBS too (see SBS sync). Past case that led to this rule (courses): in `docs/ipc_key/27_class.md` `vo` was re-read as the pronoun "your" (2nd.gen.pl) instead of "surely", but the translation kept "surely".

**DPD example (owner rule).** If a DPD headword quotes the text sentence (or a near-identical one) in `example_1`/`example_2`, that is strong evidence for the text's reading of the word under that headword (POS, grammar, gloss). Change that reading only for a real grammatical error, not for a different but valid interpretation; at most suggest a change to DPD. Check with `uv run python kamma/edits/scripts/dpd_lookup.py <word> --sentence "<text sentence>"`: matching headwords are prefixed `EXAMPLE`.

**Quotative `ti` (owner rule).** `ti` is always the sandhi `iti > ti`, written `X'ti` (`paramatāyā'ti`), never `X ti` or `X' ti`. A table never has its own `| ti |` row: `'ti` joins the cell of the word before it (`| paramatāyā'ti |`, as `| phāsuvihāro cā'ti |`). Merging deletes the `ti` row, so a fix is an owner-approved edit. SBS examples follow the same rule.

**Straight apostrophe in Pāḷi (owner rule).** For consistency, every Pāḷi sentence writes its sandhi apostrophe as the straight `'` (`attā'ti`, `ekam'antaṃ`, `n'eva`), never the curved `’`; the same form in a table row or an SBS example follows the sentence.

**Parts of sandhi and compounds (owner rule).** In the first cell of a row, a part of a sandhi or compound is marked with hyphens on the joining side, never `\#` (ipc lists the whole word in the row above its parts; bpc lists only the parts: `sammā-` / `-sambuddhassa`): the hyphen count is the depth (`na-`, `-ahaṃ`; parts of a part `brahma--`, `--cariyassa`; third level `x---`, `---y`). The first part is `x-`, the last `-x`, a middle part `-x-`; siblings are the consecutive rows of the same depth under one parent (deeper rows may sit between them). The hyphen sits next to the Pāḷi word: inside bold (`**-phuseyyaṃ**`), before an annotation or footnote ref (`**samaṇa-** [ca]`, `sutā-[^14]`); no bold is added. Each course folder explains the notation once per depth, in a footnote at the first part of that depth (bpc: class 1 `sammā-`, key and exercise). The one-off conversion is `kamma/archive/20261202_sandhi-comp-parts-marking/convert_parts.py`.

**Form of the parts (owner rule).** In a kammadhāraya (also `kammadhāraya > bahubbīhi`) and in a dvanda the first part is given in its dictionary form, with no case or number; a noun or pronoun also has its gender (`masc`, `fem`, `nt`, no full stop), a participle or adjective has none; every other part keeps its declined form, tagged in full. In all other compounds and in sandhi, every part keeps its declined form, the first one too. Indeclinables and prefixes stay as they are. Where the gender of the last part does not match the gender of the whole word, give that part in its dictionary form with no grammar tag (`pahitattā` fem: `| -atta | noun | | self |`, `atta` being masc). Examples (`docs/ipc_key/20_class.md`):
- kammadhāraya: `vītarāgesu` → `vīta-` (no gender: it is a `pp`) / `-rāgesu` (`masc.loc.pl`), not `vītesu-`.
- other compound (catutthī tappurisa): `sabbapāṇabhūtahit'ānukampī` → first part `sabbapāṇabhūtānaṃ-` (`masc.dat.pl`), not `sabbapāṇabhūta-`.
- sandhi: `visuddham'attānaṃ` → `visuddhaṃ-` (`masc.acc.sg`) / `-attānaṃ` (`masc.acc.sg`), not `visuddha-`.

**Supplied words in square brackets (owner rule).** In an English translation, words added for the English that are not in the Pāḷi go in square brackets (`[he speaks words that are] reasoned`), in every key of every course (`bpc_key`, `ipc_key`). Round brackets are only for notes and alternatives (`(lit.)`, `(thus said …)`). The copula of a "this is that" sentence (implied `hoti`) takes no brackets.

**Grammar abbreviations (owner rule).** Grammar labels (gender, case, POS, verb forms) use the abbreviations of `docs/generated/abbreviations.md` (`masc`, `fem`, `nt`, `instr`, …) from dpd-pali-courses (courses).

**Literal marker (owner rule).** Write `lit.`, never `lit:` or `lit.:`; before a literal or figurative translation write `(lit.)` / `(fig.)`.

**UK spelling (owner rule).** All English is UK spelling (`tranquillity`, `quarrelled`, `skilful`, `realised`), never US.

**Fixed renderings (owner rule).** `bhagavā` is always "the Blessed One" and `tathāgata` always "Realised One", in glosses and translations.

**Root meanings (owner rule).** Wherever the text gives a root with a meaning (a table cell `√sad | sink, sit, settle`, a bracketed gloss `√gam (go)`, a key analysis, prose, a footnote), the meaning is that root's `root_meaning` in the `dpd_roots` table of dpd-db, character for character: no leading `to`, no sense left out, no synonym, the same order. A root given without a meaning needs none. Look up a root with `uv run python kamma/edits/scripts/dpd_lookup.py --root <root>` (with or without `√`); it prints every homonym row with its group, sign and meaning. Check the whole text with `uv run python kamma/edits/scripts/verify_roots.py` (default: the six course folders; `--folder <dir>` for another): it writes a TSV report (`temp/root_meanings_report.tsv`) with a suggested text per difference. Its suggestions are not final: a row it picked by gloss rather than by word (column `how` not `BY-WORD`) must be checked against the word in DPD, and it does not see a bracketed gloss that starts with `see`, `seek`, `lit` or `from` (`√dis (see)`); check those by hand.
- **Which row (homonyms).** `dpd_roots` has separate rows for roots of the same spelling (`√har 1` carry, `√har 2` take, seize, `√har 3` live, `√har 4` be ashamed). When the root is linked to a word (the word in the same table row, key analysis or sentence), take the row from the word: `dpd_lookup.py <word>` prints the headword's root with its number (`vihāra 1` → `√har 3`). Never pick the row because its meaning resembles the gloss already in the text; the word decides (`kalla` "proper" is `√kal 2` accomplish, not `√kal 3` calculate, add). Only when DPD gives the word two possible roots does the context decide; ask the owner if it is not clear.
- **Root group is not the homonym number.** The number written after a root in the text (`√har 1 a`) is the root group; with the sign it may narrow the rows, but it never names the homonym.
- **Spelling.** Write the root exactly as `dpd_roots` spells it (`√dhū`, not `√dhu`).
- **Literal and figurative sense.** When the word is in DPD under that root, use DPD's root meaning even if the word's sense differs from it (`√kas` drag, draw for `kasī` farming). Tell the owner only when the word is not in DPD, or when DPD's root for the word looks wrong (a DPD change is only a suggestion, see top of this file).

**Reference labels (owner rule).** References to SNP, UD, TH, THI and ITI use the running number of the text (`SNP7`, `UD45`, `TH206`), never vagga.sutta (`UD5.10`). The link target keeps its own form (`#ud5.5`).

**AN3 sutta link shift (owner rule).** `s.dhamma.gift` follows SuttaCentral numbering, which is one lower than DPD/CST from AN3.48 onward. For AN3 links:
- `AN3.1`–`AN3.47`: use the same number.
- `AN3.48`–`AN3.184`: use `AN3.(n−1)`; e.g. `AN3.49` → `an3.48`, `AN3.50` → `an3.49`, `AN3.156` → `an3.155`.
- `AN3.48` itself has no separate SC page: link it to `#an3.47`, the second sutta on that page.
- Tail groups: `AN3.157-163` → `an3.156-162`, `AN3.164-183` → `an3.163-182`, `AN3.184` → `an3.183-352`.
- Never compute this number from the last part of `cst_code` (local vagga numbering); use `dpd_code` or `cst_paranum`.
- Verify with `uv run python scripts/check_sutta_links.py`.

## Owner gate

One approval per edit: the proposal table (Step 3) covers both the file changes and the SBS commands. Wait for explicit approval before touching the files or the DB.

Approval of a change covers the database (SBS, grammar TSV) write of the same text, also where the question showed only the text: do not ask again after the dry run; back up first and show what was written.

If anything turns up that goes beyond the approved text (a different value, a dry run that differs from it, another file to change), stop and ask again before doing it.

## Model

The skill runs on the fast model (Sonnet). When a grammatical point needs discussion, something is unclear, or the owner's proposed edit does not make sense grammatically, suggest switching to the Pro model.

- If the owner agrees: write the progress to `handoff.md` (open request, current step, approval, and the question under "Decision for Pro"), so the request stays open, and stop.
- The Pro session resumes the request only to decide that question with the owner. It writes the decision under "Decision for Pro", changes no other files and no SBS rows, and suggests switching back to the fast model.
- The fast session resumes the request with the decision and does the work.

A question the owner keeps for Pro without stopping the current work goes to `handoff.md` → "For the Pro model (owner)", one line each (date, place, question, what was found, recommendation). Name these lines at the start of a Pro session; when the owner has decided it, also when the answer is to keep things as they are, record it in the record of decisions, remove or correct the open audit row, and remove the line (see `guide.md` for where these are). The section is kept when the top block is reset.

## Steps

Each local `guide.md` fills in the commands.

1. **Request.** Restate the owner's change in one line; list every affected sentence (file, item, source). Create the history file (see Record).
2. **Locate.** For each sentence find the table row, the Pāli line, the translation line, and the SBS rows: `uv run python kamma/edits/scripts/sbs_sync.py find "<text>" --group <group>` / `show <id> --group <group>`. Run `uv run python kamma/edits/scripts/dpd_lookup.py <word> --sentence "<text sentence>"` for every word whose reading changes. Draft the exact `set` / `replace` / `move` / `clear` commands for the SBS rows and run them as a dry run (no `--apply`: reads only).
3. **Proposal (owner gate).** One table: place | current → exact new text | reason, with the file rows first and then the SBS commands with their dry-run output. Include the translation line whenever a reading changes. Wait for approval.
4. **Apply to the files.** Exactly the approved text. Record the pre-apply revision (`git rev-parse HEAD`) in the history file and in the handoff.
5. **Verify files.** Run the local verification command (see `guide.md`); `git diff` shows only the approved lines.
6. **Apply SBS.** Back up the full touched rows as JSON (`show` is a lossy summary, not a backup): `test -e kamma/edits/backups/sbs_backup_edit_<id>.json && echo "BACKUP EXISTS" || sqlite3 -json /Users/deva/Documents/dpd-db/dpd.db "select * from sbs where id in (<id>, …)" > kamma/edits/backups/sbs_backup_edit_<id>.json` (use `$DPD_DB` instead of the path if it is set; the `test -e` guard never overwrites an existing backup: if the file exists, stop and ask). Include the target id of every `move`; if a target has no sbs row yet, note that in the history file (`move` creates it, and the backup cannot hold a row that did not exist). Run the approved commands with `--apply`. Then re-check every row of the same group and source for the old value: `sbs_sync.py find "<old text>" --group <group>` must list nothing; run the local comparison command (see `guide.md`). Anything outside the approved table: stop and ask (Owner gate).
7. **Test consistency.** Use script which check consistency in SBS table `/Users/deva/Documents/dpd-db/db_tests/sbs_consistency_tests.py`. If test is FAILED correct issues. If something unclear ask.
8. **Record.** Finish the history file; update or reset `handoff.md`; add a lesson to `learnings.md` only if it qualifies; add any improvement to the skill (guide, folder, scripts) found but not done now to `improvements.md`. Draft a commit message; the owner commits.

## Record

- Each edit writes `kamma/edits/history/YYYYMMDD_NN_slug.md` (NN = running number of the day). Create `history/` if missing. Content: request, proposal, approvals, pre-apply rev, commands run, results.
- History is a write-only log and gitignored. Do not read it at session start.
- A local `guide.md` may name a record of decisions. That file is read and updated during an edit; `history/` stays unread.
- SBS backups: `kamma/edits/backups/sbs_backup_edit_<id>.json` (`<id>` = the history file's `YYYYMMDD_NN`; gitignored). Create `backups/` if missing. Only the touched rows of the `sbs` table, every column, as JSON (a few KB), never the whole database. Kept for a month (see Start of session).
- Restore from a backup (owner approval first, like any DB write): `uv run python kamma/edits/scripts/sbs_sync.py restore kamma/edits/backups/sbs_backup_edit_<id>.json` lists every field that differs from the backup (dry run); add `--apply` to write. It puts every column of each backed-up row back, and inserts a row the backup holds that is now missing. A row that a `move` created (noted in the history file) is not in the backup: empty it with `sbs_sync.py clear <id> --group <group> --apply` (the group of the move).

## Handoff

`kamma/edits/handoff.md` (gitignored) holds only what is unresolved from the last session. When a session ends with the request done, reset the file to this template, but keep the lines under "Postponed" and "Noticed in docs/" that the owner has not dealt with yet:

```
# Handoff

Nothing open.

- Open request:
- Current step:
- Approval (pending / given):
- Pre-apply rev:
- Decision for Pro (question / decision):

## For the Pro model (owner)

## Postponed (owner)

## Noticed in docs/ (outside a request, for the owner)
```

"Nothing open." is the marker for the request: if the first non-title line is anything else, there is an open request, and the owner decides whether to resume, postpone or drop it (Start of session). A "Postponed" line is removed when the owner resumes or drops it. The "Noticed in docs/" list does not count as open work: it is shown to the owner (Start of session), and a line is removed when the owner turns it into a request or drops it. One line each: date, what, where (file and item; no line numbers).

## Learnings

`kamma/edits/learnings.md` keeps only lessons that apply broadly and will change future decisions (a recurring trap, a check that catches a class of misses). One-off decisions stay in that edit's history record. Each entry names its repo. When a lesson turns into a rule, move it into this file or the local guide and remove it from learnings.

## Improvements

`kamma/edits/improvements.md` lists improvements to this skill found during an edit that are not for now: the guides (an unclear or missing step or rule), the structure of `kamma/edits/`, and the scripts in `kamma/edits/scripts/` (a bug, a gap, a missing check). Not content of the texts: a problem in `docs/` outside the request is told to the owner and written to `handoff.md` → Noticed in docs/, not listed here. One line each: date, repo, what, where (file, and item if needed; no line numbers). An improvement that may affect both skills says "both" (see the sibling-skill note). Do not stop the edit to do them. Every session starts with a warning that names the open points (Start of session). When a point is done or the owner drops it, remove its line.

Learnings change how future edits are decided; improvements are work still to do.
