# Handoff — Anki rearrangement left after the grammar TSV syncs

Three passes are applied in dpd-db, but none is imported into Anki yet. A check on a copy of the collection (modified 2026-12-03 10:18) found none of the new ids, and the parent deck "Grammar Pali Class" empty:

- **BPC:** thread `kamma/archive/20261129_grammar_tsv_sync_bpc` (applied 2026-11-30, reviewed PASSED, finalised). Full list: `proposals.md` → Done (in the thread folder or its archived copy under `kamma/archive/`).
- **IPC classes 16–22:** thread `kamma/archive/20261202_grammar_tsv_sync_ipc/` (applied 2026-12-03, dpd-db commit `9c3a05666`). Full list: `scratch/changes.md`.
- **IPC classes 23–28:** thread `kamma/archive/20261203_grammar_tsv_sync_ipc_23_28/` (applied 2026-12-03; commit the 6 TSVs in dpd-db first). Full list: `scratch/changes.md`.

One import covers all three.

## Before you start

1. Back up the Anki collection (the updater now creates new notes with the right note type; its first real run is this one).
2. Run `scripts/bash/update_decks.sh`.

## 1. Move the 76 BPC new cards by hand

After the import, every new card sits in the parent deck "Grammar Pali Class". Move each into its TSV's subdeck (filter by `id:` in the Anki browser).

| Subdeck | New ids |
| --- | --- |
| 03 pr | 4991–4997 |
| 04 aor be i-masc | pr_aor_be 5991–5994; aor 6901–6903; vuddhi 8071; i_masc 7992 |
| 05 fut pers-pron ī-masc | ii_masc 8901, 8902 |
| 06 subst u;ū;ar;ar2-masc | ar_masc 12901–12903; ar2_masc 13901; uu_masc 14901; ant 15901 |
| 07 opt be ā-fem | ger 18902; adv_place 17901 |
| 08 i-u-ar-fem | u_fem 27901; ar_fem 28901–28904 |
| 09 a-i-u-nt | a_nt 29901; u_nt 31901; adv_interr 22901, 22902 |
| 10 ta-ima-a-pron mana-anta-prp | a_pron 34901, 34902; mana_prp 35901–35904; anta_prp 36901–36906 |
| 11 pp adj | a_pp 37901, 37902; a_adj 38901, 38902; i_adj 39901–39908; u_adj 40901 |
| 12 card ord | card 41901, 41902; i_card 43901; ordin 44901–44903 |
| 13 adv | adv 21901–21905 |
| 14 ptp | a_ptp 45901–45905 |

Subdeck names come from the thread's map, made from the Anki collection on 2026-11-29: check them against what Anki shows. The TSV → lesson map is `kamma/edits/grammar-tsv-map.md`.

## 2. Move the 14 IPC new cards and 4 relabelled cards by hand

Same method: new cards sit in the parent deck "Grammar Pali Class".

| Subdeck | New ids |
| --- | --- |
| 17 cons and ṃ sandhi | alph 48901–48905; m_sandhi 47901 |
| 21 perf, imperf and reflx | reflx 57901–57903; perf 58901–58903 |
| 22 cond, fut, irreg-bases | cond 59901, 59902 |

Existing cards to move (D11: relabelled `mixed-sandhi`, taught only in class 18): `mx_sandhi` 5012, 5013 (now in 16) and 5014, 5015 (now in 17) → **18 assim and mix sandhi**.

Deleted rows: the updater removes their cards itself (`delete_stale_csv_notes` in dpd-db `scripts/export/sbs_anki_updater.py`) and prints `deleted '<id>'` in amber. Expect exactly these 8 deletions (the 23–28 pass deleted none) in "Grammar Pali Class":

- `9c3a05666` (IPC 16–22 sync): v_sandhi 464609, change_s 56563;
- `97f0fa4aa` (2026-12-02, examples dropped from `docs/ipc` in the audit): assim 49282, 4936; c_sandhi 46291; reflx 5706; v_sandhi 46720, 46721.

The BPC commit `9f3e8960e` deleted no rows. Any other deletion means a key mismatch: stop and check before syncing Anki.

## 3. Move the 3 IPC 23–28 new cards by hand

| Subdeck | New ids |
| --- | --- |
| 22 cond, fut, irreg-bases | irr_base 62901 |
| 27 kitaka | kitaka 65901, 65902 |

The other changes of this pass are edits to existing cards (they stay in their subdecks) and no deletions. The 30 `upasagga` rows with an empty `example` still make no card, on purpose.

## 4. Optional: placement mismatches (warning only)

Whole TSVs whose subdeck differs from the lesson class that teaches them:

- `abs`, `ger`, `adv_place`: taught in class 8, cards in subdeck 07;
- `inf`: taught in class 9, cards in subdeck 08;
- `roots`: taught in class 3, cards in subdeck 04.

If you move them, move their new cards too (ger 18902, adv_place 17901).

IPC:

- `v_sandhi` 4635, 4636: cards in 17, taught in class 16;
- `irr_base` Causative, Passive and Causative Passive rows (and the new 62901): cards in 22, taught in class 24;
- `taddhita`: 41 of 66 rows teach class 26 suffixes; all cards are in 25 (there is no subdeck 26);
- `samasa` 55554–55557 (kitaka, kita, kicca, taddhita): cards in 01 Abbrev, taught in classes 25 and 27.

## Status update (appended 2026-12-04; the text above is kept as written)

All the manual moves above were done by a script instead of by hand, with Anki closed and a backup before each step. Backups are in `~/Library/Application Support/Anki2/decks/local_backup/` (`collection_20261203234956`, `…235532`, `…235738`, `…20261204000035`; `…234938` is from a failed attempt while Anki was open).

- **Sections 1–3 done:** the 76 BPC, 14 IPC and 3 IPC 23–28 new cards are in their subdecks, and `mx_sandhi` 5012–5015 are in 18 (189 cards in total). All 8 expected deletions were confirmed absent; the only TSV ids without a note are the 30 `upasagga` rows with an empty `example`, as intended.
- **Section 4 done (owner asked for the "proper place" = the class that teaches them):** `abs`, `ger`, `adv_place` 07 → 08; `inf` 08 → 09; `roots` 04 → 03; `v_sandhi` 4635, 4636 17 → 16; `irr_base` Passive, Causative, Causative Passive and Causative Future rows (including 62901 and 6262) 22 → 24; `samasa` 55554–55556 → 27, 55557 → 25 (my split by lesson page). Not moved: `taddhita` class-26 rows (there is no subdeck 26; they stay in 25).
- **Check after the last move** (on a copy of the live collection): 0 cards in the parent deck; 4,517 of 4,517 grammar cards are in the subdeck the map assigns. Not checked: review history after the moves, card contents, counts in the Anki app, and the edits to existing cards from the three passes (done by the updater).
- **For next time:** `update_decks.sh` now runs `../dpd-db/scripts/export/sbs_anki_move_grammar.py` after the updater, so new cards need no hand move. It routes by `kamma/edits/grammar-tsv-map.md` (main tables plus the "Row overrides" table at the end); that file is the only place to change routing. Details and open points: `../dpd-db/kamma/archive/20261204_grammar-subdeck-routing/handoff.md`, "Update log".
- The placements stated in sections 2 and 4 above (for example "`v_sandhi` 4635, 4636: cards in 17", "`samasa` 55554–55557: cards in 01", "cards in 07") describe the state before these moves.
