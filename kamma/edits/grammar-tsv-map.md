# Grammar TSV map: lesson pages ↔ grammar TSVs

Which grammar TSV in `../dpd-db/shared_data/pali_class/grammar/` drills the grammar taught on which lesson page. Use it for the rule in `guide.md` → Rules → Grammar TSV sync: when an edit changes a grammar fact on a lesson page, check the TSV listed here (and the other way round).

- **BPC:** confirmed from the headings and tables of each page by thread `20261129_grammar_tsv_sync_bpc` (2026-11-29). The subdeck column is a snapshot of the Anki collection on that date; subdecks are set by hand in Anki, so they can change.
- **IPC:** not mapped yet. The IPC sync pass (`kamma/drafts/grammar-tsv-sync.md`) adds it.
- TSV order = `sheet_order.txt`: positions 1–45 are BPC, 46–65 are IPC.

## BPC (`docs/bpc/`)

| Subdeck | TSV | Lesson pages |
| --- | --- | --- |
| 02 | a_masc | class_2/3_decl_nouns.md |
| 03 | pr | class_3/2_conjug.md, class_3/3_preset.md, class_3/4_imper.md, class_3/13_tricky_base.md, class_3/8_root_5.md, class_3/10_root_8.md, class_4/8_root_7.md |
| 04 | pr_aor_be | class_4/11_root_as.md, class_4/12_root_huu.md |
| 04 | aor | class_4/10_aor.md |
| 04 | roots | class_3/5_roots.md, class_3/6_root_1.md, class_3/7_root_4.md, class_3/8_root_5.md, class_3/9_root_6.md, class_3/10_root_8.md, class_4/3_var_root_group.md, class_4/5_root_2.md, class_4/6_root_3.md, class_4/8_root_7.md |
| 04 | vuddhi | class_4/4_vuddhi.md, class_4/5_root_2.md, class_4/7_basic_assim.md |
| 04 | i_masc | class_4/9_masc_i.md |
| 05 | ii_masc | class_5/4_masc_ii.md |
| 05 | pers_pron | class_5/2_pers_pron.md |
| 05 | fut | class_5/3_future.md |
| 06 | u_masc | class_6/2_masc_u.md |
| 06 | ar_masc | class_6/2_masc_u.md |
| 06 | ar2_masc | class_6/2_masc_u.md |
| 06 | uu_masc | class_6/3_masc_uu.md |
| 06 | ant | class_6/4_subst.md |
| 06 | adv_time | class_6/6_adv_time.md |
| 07 | aa_fem | class_7/2_fem_aa.md |
| 07 | opt | class_7/3_opt.md |
| 07 | opt_be | class_7/3_opt.md |
| 07 | abs | class_8/2_abs_ger.md |
| 07 | ger | class_8/2_abs_ger.md |
| 07 | adv_place | class_8/4_adv_place.md |
| 08 | i_fem | class_8/3_fem.md |
| 08 | u_fem | class_8/3_fem.md |
| 08 | ar_fem | class_8/3_fem.md |
| 08 | inf | class_9/3_inf.md |
| 09 | a_nt | class_9/2_nt.md |
| 09 | i_nt | class_9/2_nt.md |
| 09 | u_nt | class_9/2_nt.md |
| 09 | adv_interr | class_9/6_adv_inter.md |
| 10 | ta_pron | class_10/3_pron.md |
| 10 | ima_pron | class_10/3_pron.md |
| 10 | a_pron | class_10/3_pron.md |
| 10 | mana_prp | class_10/2_prp.md, class_13/4_pprp.md |
| 10 | anta_prp | class_10/2_prp.md |
| 11 | a_pp | class_11/2_pp.md |
| 11 | a_adj | class_11/3_adj.md |
| 11 | i_adj | class_11/3_adj.md |
| 11 | u_adj | class_11/3_adj.md |
| 12 | card | class_12/2_numb.md, class_12/3_card.md |
| 12 | a_card | class_12/3_card.md |
| 12 | i_card | class_12/3_card.md |
| 12 | ordin | class_12/4_ordin.md |
| 13 | adv | class_13/2_adv.md |
| 14 | a_ptp | class_14/4_ptp.md |

Notes:

- `pr` also covers the root-group pages that teach the `-āti` (group 5), `-oti` (group 7) and `-eti` (group 8) patterns.
- `vuddhi` holds the `basic_assimilation` rows (`class_4/7_basic_assim.md`) and the metathesis rows (`class_4/5_root_2.md`: bhuñjati, hiṃsati, yuñjati, nibbindati).
- `opt_be` = "Optative of √as" in `class_7/3_opt.md`; `a_pron` = the pronoun `ya` in `class_10/3_pron.md`.
- `mana_prp` also holds passive `-māna` forms (`vuccamāna`, `haññamāna`), hence `class_13/4_pprp.md`.
- `i_fem` also holds a few `ī-fem` rows ("Feminine Nouns Ending in -ī" in `class_8/3_fem.md`).
- `class_4/13_atthi_hoti.md` teaches usage, not forms, and is not a source for `pr_aor_be`.
- Subdeck ≠ lesson class (warning only, the owner moves cards by hand): `abs`, `ger`, `adv_place` (class 8) are in 07; `inf` (class 9) is in 08; `roots` (class 3) is in 04.
- `alph` and `assim` are IPC-deck TSVs (subdecks 17, 18), but BPC `class_2/2_alphabet.md` and `class_4/7_basic_assim.md` also teach these topics: an edit there should check them too.

### BPC topics with no TSV

| Lesson page | Topic |
| --- | --- |
| class_8/3_fem.md | fem. nouns in -ikā, -inī, -unī (only -ī has a few rows, inside `i_fem`) |
| class_10/3_pron.md | `eta` "this" |
| class_11/3_adj.md | adjectives in -i (uttari) and -ū (vidū) |
| class_13/3_pass_verb.md | passive verbs |
| class_13/4_pprp.md | passive present participle (no own TSV; a few forms in `mana_prp`, `anta_prp`) |
| class_14/2_caus_verb.md | causative verbs |
| class_14/3_caus_pass.md | causative passive, causative pprp |
| class_12/5_kahap.md | kahāpaṇa (not a grammar pattern) |

## IPC (`docs/ipc/`)

Not mapped yet (see the IPC draft above).
