# Spec: Grammar TSV sync, BPC (one-time pass)

## Overview

The Anki "Grammar Pali Class" deck is built from flashcard TSVs in dpd-db: `../dpd-db/shared_data/pali_class/grammar/*.tsv`. Each TSV declines or conjugates mostly common words (not course examples) to drill one pattern. This thread checks, once, that the TSVs behind the BPC subdecks (02–14) are **correct** against the BPC lesson pages (`docs/bpc/`, the source of truth) and **cover** everything those lessons teach for each pattern. Approved fixes are applied in English and Russian together.

The thread also fixes the Anki updater in dpd-db so new TSV rows become correct cards. IPC (subdecks 16–27) is a later pass, kept in `kamma/drafts/grammar-tsv-sync.md`; Phase 5 writes this thread's experience there.

Owner decisions (2026-11-29):
- one-time pass;
- the lesson page is the source of truth;
- BPC now, IPC later;
- source = tables plus stated rules;
- English and Russian move together;
- subdeck placement stays manual in Anki, and mismatches are a warning only;
- model splitting Fast/Pro.

## Current state (verified 2026-11-29)

- **TSVs:** 65 `.tsv` + `sheet_order.txt`; the dpd-db working tree for the folder is clean. Cells may hold `<br>` (multi-value) and `&`.
- **Column layouts:**
  - 51 files: `id pali gramma of eng related decl-con pattern native` (`native` = Russian);
  - 10 files: sandhi layout `id example sandhi details result meeting pattern`;
  - 4 files: abbreviation layout `id abbrev meaning pali example explanation type`.
- **Build:** `../dpd-db/scripts/work_with_csv/anki_class_grammar.py` writes four files to `../dpd-db/temp/anki_csvs/pali_class/grammar/`:
  - `cl_sum_gramm.csv` (its `native` column is cleared);
  - `ru_cl_sum_gramm.csv` (`id` + `native`; shipped by `scripts/bash/move_class.sh`, `stage_study_tools.sh` and `scripts/export/for_release.py`);
  - `cl_sum_abbr.csv` (abbreviations, `alph`, `samasa`, `upasagga` rows with an `example`, `roots`);
  - `cl_sum_sandhi.csv` (`v_sandhi`, `c_sandhi`, `m_sandhi`, `assim`, `mx_sandhi`, `change_s`, `irr_base`, `taddhita`, `kitaka`, `vuddhi`).

  Test: `../dpd-db/tests/test_anki_class_grammar.py` (includes a duplicate-id check).
- **Anki import:** `../dpd-db/scripts/export/sbs_anki_updater.py` (run by `scripts/bash/update_decks.sh` after the extractor).
  - It reads every `cl_*.csv` into the parent deck "Grammar Pali Class", keyed by the first field (`id`).
  - It updates matching notes, creates new ones (`creates_new_notes=True`) and deletes notes whose id is absent.
  - Subdecks are not set by code: they exist only in the Anki collection, so a new card lands in the parent deck and the owner moves it by hand.
- **Updater bugs (verified against the local Anki collection, profile `decks`, read from a copy):**
  1. **Wrong note type for new notes.** Grammar cards use three note types:
     - `pali class Grammar` (fields `id pali gramma of eng related decl-con pattern native feedback test marks`, 2642 cards);
     - `pali class Sandhi` (`id example sandhi details result meeting pattern feedback test marks`, 1424 cards);
     - `pali class abbrev` (`id abbrev meaning pali example explanation type feedback test marks`, 286 cards).

     `update_from_csv` creates every new note with the DeckSpec's single `model_name` = `pali class abbrev`, so a new grammar or sandhi row becomes an abbrev card and loses most of its fields.
  2. **Sandhi fields never sync.** The grammar `field_map` in `scripts/export/sbs_anki_deck_config.py` has no `sandhi`, `details`, `result` or `meeting`, so these fields of existing Sandhi cards are never updated from the TSVs.
  3. **Silent skip.** `update_from_csv` skips a new row without any message when the model is missing (`make_new_note` warns with `pr.red`).
- **Rows not in Anki:** 30 `upasagga` rows are absent from Anki because their `example` is empty, and the extractor filters them out on purpose. This is not a bug.
- **TSV → subdeck map** (note `id`s matched in the Anki collection copy; every BPC row matched exactly one subdeck):

| Subdeck | TSVs | BPC lesson pages (from filenames; confirmed in 2.1) |
| --- | --- | --- |
| 02 a-masc | a_masc | class_2/3_decl_nouns |
| 03 pr | pr (pr + imp rows) | class_3/2_conjug, 3_preset, 4_imper, 13_tricky_base |
| 04 aor be i-masc | pr_aor_be, aor, roots, vuddhi, i_masc | class_4/10_aor, 11_root_as, 12_root_huu, 13_atthi_hoti, 4_vuddhi, 9_masc_i; class_3/5_roots … 10_root_8 |
| 05 fut pers-pron ī-masc | ii_masc, pers_pron, fut | class_5/2_pers_pron, 3_future, 4_masc_ii |
| 06 subst u;ū;ar;ar2-masc | u_masc, ar_masc, ar2_masc, uu_masc, ant, adv_time | class_6/2_masc_u, 3_masc_uu, 4_subst, 6_adv_time |
| 07 opt be ā-fem | aa_fem, opt, opt_be, abs, ger, adv_place | class_7/2_fem_aa, 3_opt; class_8/2_abs_ger, 4_adv_place |
| 08 i-u-ar-fem | i_fem, u_fem, ar_fem, inf | class_8/3_fem; class_9/3_inf |
| 09 a-i-u-nt | a_nt, i_nt, u_nt, adv_interr | class_9/2_nt, 6_adv_inter |
| 10 ta-ima-a-pron mana-anta-prp | ta_pron, ima_pron, a_pron, mana_prp, anta_prp | class_10/2_prp, 3_pron |
| 11 pp adj | a_pp, a_adj, i_adj, u_adj | class_11/2_pp, 3_adj |
| 12 card ord | card, a_card, i_card, ordin | class_12/2_numb, 3_card, 4_ordin |
| 13 adv | adv | class_13/2_adv |
| 14 ptp | a_ptp | class_14/4_ptp |

  That is 44 TSVs. `alph` (subdeck 17) and `assim` (18) belong to the IPC pass, although BPC class 2 and class 4 touch these topics.
- **Placement mismatches (warning only, the owner fixes them in Anki):** `abs`, `ger`, `adv_place` (taught in class 8) sit in subdeck 07; `inf` (class 9) in 08; `roots` (class 3) in 04.

## What it should do

1. **Fix the updater (dpd-db):**
   - choose the note type per CSV: `cl_sum_gramm.csv` → `pali class Grammar`, `cl_sum_sandhi.csv` → `pali class Sandhi`, `cl_sum_abbr.csv` → `pali class abbrev`;
   - add `sandhi`, `details`, `result`, `meeting` to the grammar `field_map`;
   - warn with `pr.red` when the model is missing.
2. **Map:** confirm the lesson-page column per subdeck and list BPC grammar topics with no TSV.
3. **Correctness (read-only), per row:**
   - Is the `gramma` tag a correct reading of the `pali` form under the lesson's paradigm and stated rules (endings, alternates, syncretisms such as `dat sg<br>gen sg`)?
   - Do the `related` alternates match the lesson's alternate endings?
   - Does the case/person/number meaning in `eng` ("from …", "for …", "he …s") match the tag?
   - Are the `decl-con`/`pattern` labels consistent within the file?
   - Lexical glosses are not checked (the words are not course words).
4. **Coverage (read-only), per pattern:** every ending, case/number (or person/number/tense) and alternate form the lesson teaches for the pattern is marked covered (by a `gramma` tag or a `related` entry) or missing.
5. **Proposals:** write `kamma/threads/20261129_grammar_tsv_sync_bpc/proposals.md`, one section per TSV, with:
   - findings: `id`, column, old → new, lesson file + quoted lesson text, kind (`wrong` / `missing`);
   - a matching `native` change for every `eng` change;
   - a proposed new row for each `missing` item: a common word in that pattern, all columns including `native`, and a new `id` unique across all 65 TSVs;
   - owner notes: placement mismatches and suspected lesson-page errors.
6. **Owner review:** approve, reject or edit each finding.
7. **Apply:** edit the approved cells and append the approved rows, rebuild the deck CSVs, run the tests, and hand over the new ids (manual subdeck moves) and the placement warnings.
8. **IPC handoff:** write the thread's experience into `kamma/drafts/grammar-tsv-sync.md`.

## Assumptions & uncertainties

- The BPC audit fixes are already in `docs/bpc/` (owner, 2026-11-29); not re-checked.
- "Stated rules" = tables plus endings, tags and rules stated in lesson prose. Exercise sentences and `*_home_work.md` don't count.
- The Russian for changed and new rows is drafted by the agent; the owner checks it.
- The subdeck map is a snapshot of the local Anki collection (2026-11-29). Edited rows keep their `id`, so their placement holds.
- The updater fix is tested with fake note/collection objects only; the first real run is the owner's `update_decks.sh`.
- Some tag questions can't be settled from the lessons alone (an ending the course doesn't cover). They are listed with the reason, not guessed.

## Constraints

- `docs/` is read-only: no lesson page is changed.
- **TSV edits:**
  - only approved cells and rows are changed;
  - layout, existing `id`s, row order and `sheet_order.txt` are kept;
  - new rows are appended at the end of their file;
  - no row is deleted without explicit approval;
  - `<br>` format is kept, and the files stay tab-separated UTF-8.
- An approved `eng` change always comes with its `native` change.
- The Anki collection is never written by this thread; it is only read, from a copy in the session scratchpad.
- No commit in dpd-db: the owner commits. Follow `../dpd-db/AGENTS.md` for code there.
- Subagents run on Sonnet, fewer than 10.
- Rule source: `kamma/edits/guide.md` → Rules → Grammar TSV sync.

## How we'll know it's done

- Updater tests fail before the fix and pass after; ruff, pyright and pyrefly are clean on the changed dpd-db files.
- `proposals.md` has, for each of the 44 BPC TSVs, the rows checked, the coverage list and the findings, every one with an owner verdict.
- The dpd-db TSV diff matches the approved list one to one (cells and appended rows).
- The deck build completes, and `tests/test_anki_class_grammar.py` and `tests/test_sbs_anki_updater_values.py` pass.
- The new-id list and the placement warnings are handed to the owner.
- `kamma/drafts/grammar-tsv-sync.md` holds the IPC scope, method and gotchas.

## What's not included

- IPC subdecks 16–27 and their TSVs (`alph`, `assim`, sandhi, …).
- Lexical glosses of non-course words.
- Moving cards between subdecks (owner, by hand in Anki).
- Setting subdecks from code.
- Any change to `docs/`, the keys, the exercises or SBS.
- A reusable checker script.
- Committing in dpd-db.
