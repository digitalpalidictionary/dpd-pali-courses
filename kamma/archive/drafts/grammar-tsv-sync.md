# Draft — Sync the IPC lesson pages with the grammar TSVs (Anki grammar deck)

- **Origin:** owner request, 2026-11-29: the lesson pages in `docs/bpc/` and `docs/ipc/` have matching grammar TSVs that are the source of the Anki "Grammar Pali Class" deck; the two must be in sync.
- **Status:**
  - BPC is done (applied 2026-11-30) as thread `kamma/threads/20261129_grammar_tsv_sync_bpc/` (or its archived copy under `kamma/archive/`). **That thread is the reference for the IPC pass:** read its `spec.md`, `plan.md`, `handoff.md`, `decisions.md`, `scratch/brief.md` and the BPC map at the top of `proposals.md`.
  - IPC classes 16–22 (subdecks 16–22) are done (applied 2026-12-03) as thread `kamma/archive/20261202_grammar_tsv_sync_ipc/`: `decisions.md` (owner verdicts B1, B2, D1–D11), `scratch/build_changes.py` (checks every `old` value, then applies with `--apply`), `scratch/changes.md` (the applied list).
  - IPC classes 23–28 are done (applied 2026-12-03) as thread `kamma/archive/20261203_grammar_tsv_sync_ipc_23_28/`: `decisions.md` (B1–B5, D1–D9; D4 re-decided to a), `scratch/build_changes.py`, `scratch/changes.md`. Lesson pages changed to match (edit 20261203_05): ā-, adhi-, vi- meaning lines, √dā in the two-forms passive table.
  - **BPC and IPC are both synced.** No pass is left; new lesson edits follow the standing rule below.
- **Standing rule:** `kamma/edits/guide.md` → Rules → Grammar TSV sync.

## Owner decisions (2026-11-29, apply to IPC too)

- One-time pass, not a reusable checker script.
- The lesson page is the source of truth; `docs/` is never changed by the pass.
- Source = tables plus stated rules in the lesson pages (not exercises or homework).
- Most TSV words are common words, not course examples. Check the pattern (tag fits form, alternates, case/person meaning in `eng`) and coverage (everything the lesson teaches is in the deck). Lexical glosses are not checked.
- English and Russian (`native`) change together.
- New rows are allowed. Their cards land in the parent deck, and the owner moves them into subdecks by hand. Topic ↔ class mismatches are reported as a warning at the end.

## IPC scope

From the BPC thread's spec (2026-11-29 Anki snapshot). IPC = the 20 TSVs at positions 46–65 of `sheet_order.txt`; positions 1–45 are BPC.

Subdecks 16–27, with the TSVs whose note ids sit there:

| Subdeck | TSVs |
| --- | --- |
| 16 vowel sandhi | v_sandhi (165 rows; 2 in 17), mx_sandhi (2 rows) |
| 17 cons and ṃ sandhi | c_sandhi, m_sandhi, alph, + 2 v_sandhi and 2 mx_sandhi rows |
| 18 assim and mix sandhi | assim, mx_sandhi (18 rows), as_masc, go_masc, a2_masc, raja_masc |
| 19 samasa | samasa (14 rows; 4 in 01 Abbrev) |
| 20 samasa changes | change_s |
| 21 perf, imperf and reflx | perf, reflx |
| 22 cond, fut, irreg-bases | cond, irr_base |
| 23 prefix | upasagga (148; the 30 rows with an empty `example` are filtered out by the extractor on purpose: not a bug, no new cards) |
| 24 app | app |
| 25 taddhita | taddhita |
| 27 kitaka | kitaka |

- **Split TSVs:** `v_sandhi`, `mx_sandhi` and `samasa` have rows in more than one subdeck. Check each row against the lesson of its own subdeck, and list the split in the placement warnings.
- **BPC overlap:** `alph` (17) and `assim` (18) are IPC-deck TSVs, but BPC `class_2/2_alphabet.md` and `class_4/7_basic_assim.md` also teach these topics. Check them against both the BPC and the IPC lesson pages. `vuddhi` (BPC, subdeck 04) already holds the `basic_assimilation` rows of class 4.
- The lesson pages are in `docs/ipc/class_16` … `class_28`. Confirm the lesson-page column from the headings of each page (in BPC, the filename guesses for `pr`, `vuddhi`, `roots`, `mana_prp` and `card` needed more pages; see the map notes in the BPC `proposals.md`).
- Re-check the map against the Anki collection at the start (profile `decks`, read from a copy in the session scratchpad, never the live file): it may have changed. The BPC new rows (76 ids, list in the BPC `proposals.md` → Done) may still sit in the parent deck if the owner has not moved them yet.

## Method

What worked in BPC (5 phases: updater fix → compare and propose → owner review → apply → handoff).

- **Fan-out:** 5 Sonnet subagents in one message, one per subdeck group of about 9 TSVs. Each writes only its own `scratch/group_<k>.md`. The brief (`scratch/brief.md` in the BPC thread) can be reused with three changes: paths `docs/ipc/`, the IPC subdeck groups, and more detail for the sandhi layout (most IPC TSVs use it).
- **Brief essentials:**
  - read TSVs with Python `csv` (`delimiter='\t'`), never by splitting lines, since cells can hold quoted newlines;
  - read whole lesson pages, prose included;
  - quote one lesson line verbatim, or the item goes under "Unsure";
  - give per TSV a rows-checked count, a coverage table and a findings table;
  - no lexical gloss check.
- **Main agent (Pro model) verifies every finding** before it reaches the owner: re-read the quote and the row, check DPD (`kamma/edits/scripts/dpd_lookup.py`), and grep all 65 TSVs for "missing" forms. Log the reason for every dropped finding in the group file.
- **Generate the review file by script.** `scratch/build_proposals.py` read `old` from the TSVs (never typed by hand) and checked quotes verbatim in the lesson file, new-id uniqueness, `pattern` labels and eng/native line counts. It wrote `proposals.md` below a marker line. **Never re-run it once the owner has written verdicts:** it overwrites the owner column.
- **Owner review via a short triage file**, not the full proposals (owner request). In `decisions.md`, bulk verdicts B1–B3 cover high-confidence items (confidence ≥ 8: typos, whitespace defects, slots the lesson table shows directly), and D1–Dn list each doubtful item with options, a recommendation and a confidence. Then copy each verdict by script into every owner cell of `proposals.md`, and check that 0 are empty.
- **Apply by script** (`apply.py` in the BPC session scratchpad): a `csv` read + write round-trip with `delimiter='\t'` was byte-exact in BPC (check it again on an untouched copy first). Then run a cell diff of `HEAD` vs the working tree, keyed by `id`, which must list exactly the approved items. Rebuild with `scripts/work_with_csv/anki_class_grammar.py` and run `tests/test_anki_class_grammar.py` and `tests/test_sbs_anki_updater_values.py` (in dpd-db).
- **Fixed review-time conventions** (state them in the brief so subagents don't report them):
  - **`related`:** add an alternate only (a) to cover a missing slot, (b) to repair an asymmetric pair (A lists B, B does not list A), or (c) to complete a non-empty partial list. Multi-slot rows with empty `related` are the file convention.
  - **Merged `eng` lines:** a row tagged `nom pl<br>acc pl<br>voc pl` may have fewer `eng` lines than tags when the meanings are the same. A singular gloss on a plural reading is an error.
  - **`sg & pl` tags** (`nom sg & pl`) are valid.
  - **DPD root notation** `√kar 7 o (do, make)` (root, group, sign) is valid.
- **New-id rule:** `<the file's leading id digits>9<nn>`, or `…99<n>` where that clashes. Check every proposed id against all 65 TSVs, not only its own file: BPC first drafts clashed with `assim` (4902–4907), `cond` (5902–5904) and `vuddhi` (7901).
- **New rows the owner rejected:** rare words, even the lesson's own examples (`akātūna`, `ovariyāna`), and a word of another part of speech in a topic file (`katama`, a pronoun, in `adv_interr`). Draft new rows from common words, with a stem the file already has if possible.
- **Russian handling:** the agent drafts `native` for every changed `eng` and every new row, and the owner checks it. Check for:
  - grammatical gender (three feminine rows first had masculine Russian);
  - one Russian word per Pāli word across the whole file (owner: ātāpī = `пылкий` only, so all 14 `страстн…` cells in `i_adj` were replaced);
  - vocative style `о …!`, lowercase, no comma;
  - the same number of `<br>` lines as `eng`.

## Gotchas

- **Subagent false positives:**
  - quotes made of backtick segments plus notes, or table columns spliced into one "line" (check with `scratch/qcheck.py`, run from the repo root);
  - "missing" forms that live in another TSV, adverbs especially;
  - over-applied `related` completeness and multi-line `eng` "fixes" (see the conventions above);
  - missed sister rows: aor 638 has the same `of` as 637, but only 637 was flagged.
- **Grep for tabs** with `grep -P '\t<form>\t'`; plain `grep -E '\t'` does not match a tab.
- **Whitespace defects** (a tab, a newline or a trailing space inside a cell) exist in the TSVs (opt, opt_be, adv_time). Show them visibly in the review file (`⏎` newline, `⇥` tab, `␠` trailing space).
- **`native` notes are not values.** In the BPC pass, `pers_pron` rows 903–906 carried a *note* ("unchanged (`мой` = my)") in the `native` cell of some review rows, and `apply.py` copied it into the TSVs, so Russian cards showed the word "unchanged". Treat any `native` cell that is not Russian as a note and take the value from the TSV or `HEAD`.
- **Lesson tables contradict each other.** BPC case: neuter voc pl `-ā / -āni` in `class_9/2_nt.md` vs `-āni` only in every later table. Raise it as an owner decision before Phase 4, listing every finding that depends on it (owner chose: both forms right).
- **Lesson tables can be incomplete.** BPC case: the -ī adjective table lacks masc `-inaṃ` (dat/gen pl) and `-ismā`. The owner kept the fuller TSV row and rejected the finding that followed the lesson literally. Weigh "the lesson is the source of truth" against a table that only leaves a slot blank.
- **Updater fix (BPC Phase 1, dpd-db, uncommitted on 2026-11-30):** new notes now get their note type from the CSV (`GRAMMAR_CSV_MODELS` in `scripts/export/sbs_anki_deck_config.py`: `cl_sum_gramm.csv` → `pali class Grammar`, `cl_sum_sandhi.csv` → `pali class Sandhi`, `cl_sum_abbr.csv` → `pali class abbrev`), and a missing model is reported with `pr.red`. Before the fix, every new grammar or sandhi row became an abbrev card. **Correction to the old note here:** the Sandhi fields `sandhi`, `details`, `result` and `meeting` were already in the grammar `field_map` (since commit b06df5474, April 2026), so existing Sandhi cards did sync. Only *new* sandhi rows were broken. Before IPC, confirm that the owner has committed the fix and run `update_decks.sh` once.
- **Subdecks are manual.** New cards land in the parent deck "Grammar Pali Class"; hand the owner the new-id list grouped by TSV.
- The deck build drops `upasagga` rows with an empty `example` (30 rows). Don't count them as missing cards.
- **From IPC 16–22 (2026-12-03):**
  - Sandhi- and abbreviation-layout TSVs have no `native` column. `cond` has a `native` column, but it is empty in every old row; only the new rows have Russian.
  - `alph` cells hold quoted newlines after `<br>` (48048, 4808); the `csv` round-trip was still byte-exact.
  - Rare verb slots from the lesson tables (reflexive, perfect, imperfect, conditional): add a row only for a form attested in Sutta/Vinaya mūla, and record the mūla example (owner ruling D9).
  - DPD and the lesson can disagree (e.g. `lokānukampā`): the lesson is the source of truth, but report the conflict to the owner.
  - Subagents can hit the usage limit mid-run: resume them with SendMessage, never restart.
  - A short owner reply ("all approve") works when `decisions.md` lists the recommended option per item; then one script both asserts the `old` values and applies.

## Owner's open items (from BPC, 2026-11-30)

- Back up the Anki collection, run `scripts/bash/update_decks.sh`, and move the 76 BPC new cards into their subdecks (list in the BPC `proposals.md` → Done).
- Commit in dpd-db: the 3 updater files and the 38 changed TSVs.
- Placement mismatches (warning): `abs`, `ger`, `adv_place` in subdeck 07 (taught in class 8); `inf` in 08 (class 9); `roots` in 04 (class 3).
- **Open decision, `aa_fem.tsv` id 23234:** review finding 2 (2026-11-30) changed `eng` `O Ganges!` → `o Ganges!` but left `native` `О, Ганг!`, because the Russian change was not approved. Owner left it as is at finalize; the cell still needs a decision (`о Ганг!` for the Q4 vocative style, or keep it).
- Suspected BPC lesson-page errors, not fixed (use `edit-all` if wanted):
  - `class_12/3_card.md`: `tīni` should be `tīṇi`;
  - `class_8/2_abs_ger.md`: `atikamma` should be `atikkamma`;
  - `class_14/4_ptp.md`: a dangling ` / ` in the -tabba voc row;
  - the neuter voc pl tables in `class_10/2_prp.md`, `class_11/2_pp.md`, `class_11/3_adj.md` and `class_14/4_ptp.md` lack `-ā` (per the D1 ruling);
  - the -ī adjective table in `class_11/3_adj.md` is incomplete.
- BPC topics with no TSV (passive, causative, `eta`, -ikā/-inī/-unī feminines, -i/-ū adjectives): table in the BPC `proposals.md` → "BPC grammar topics with no TSV". New TSVs would be a separate request.

## Owner's open items (from IPC 16–22, 2026-12-03)

- Committed in dpd-db (`9c3a05666`, 2026-12-03).
- Run `update_decks.sh` (after an Anki backup), then move by hand (steps in `kamma/drafts/grammar-tsv-anki-rearrange.md`): the 14 new cards (`alph` 48901–48905 → 17; `m_sandhi` 47901 → 17; `reflx` 57901–57903 and `perf` 58901–58903 → 21; `cond` 59901–59902 → 22) and the 4 D11 cards (`mx_sandhi` 5012–5015 → 18).
- Placement warnings: `v_sandhi` 4635, 4636 in 17 (taught in class 16); `irr_base` Causative, Passive, Causative Passive rows in 22 (taught in class 24).
- Suspected lesson-page issues (not fixed): `class_19/4_tap.md` catutthī examples `lokānukampā` (DPD: sattamī) and `rājāraha` (DPD: chaṭṭhī); alphabet pages disagree ("8 Ungrouped (avagga)" in IPC `class_17/1_alphabet_analys.md` vs "8 Other Consonants & Semi-vowels" in BPC `class_2/2_alphabet.md`).

## Owner's open items (from IPC 23–28, 2026-12-03)

- Commit in dpd-db: the 6 changed TSVs (`upasagga`, `irr_base`, `app`, `taddhita`, `kitaka`, `samasa`).
- Run `update_decks.sh` (after an Anki backup), then move by hand: `irr_base` 62901 → 22; `kitaka` 65901, 65902 → 27.
- Placement warnings: 41 `taddhita` rows teach class 26 suffixes (subdeck 25; no subdeck 26); `irr_base` class 24 rows in 22; `samasa` 55554–55557 in 01 Abbrev.
- `app.tsv` Russian made consistent (owner, 2026-12-03): bhuttāvī = `поел` in every row; fem rows `(та), кто поела`; bracketed pronouns everywhere `(тот)`/`(того)`/`(тех)`; loc `в (том)` as in `i_adj`.

## Gotchas (from IPC 23–28)

- Before recommending "keep the fuller row" on a BPC paradigm (the "incomplete table" precedent), check the BPC TSV of that paradigm: `i_adj` follows the -ī table exactly, so the `app` neuter vocatives were the outlier (D4, re-decided).
- Two changes to one cell (a typo fix, then a trim): `build_changes.py` checks each `old` against the file, not against the earlier change; give both the file's value, and the later entry wins.
- `upasagga` meaning cells often carry the example's gloss ("true" from saddhamma): check the meaning against the prefix's meaning line, not the example.

## In the end

- Done 2026-12-03 (IPC section confirmed for classes 16–28). Originally: after the IPC thread is complete, fill the "IPC" section of `kamma/edits/grammar-tsv-map.md` (subdeck, TSV, lesson pages, notes, topics with no TSV), the same way as its BPC section. It is the lesson page ↔ TSV map that `kamma/edits/guide.md` → Rules → Grammar TSV sync points to.
