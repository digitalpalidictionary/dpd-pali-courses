# Grammar TSV map: lesson pages ↔ grammar TSVs

Which grammar TSV in `../dpd-db/shared_data/pali_class/grammar/` drills the grammar taught on which lesson page. Use it for `guide.md` → Rules → Grammar TSV sync: when an edit changes a grammar fact on a lesson page, check the TSV listed here, and the other way round.

- Subdeck = the subdeck of "Grammar Pali Class" in Anki where the TSV's cards belong. A new row's card lands in the parent deck; `../dpd-db/scripts/export/sbs_anki_move_grammar.py` (run by `update_decks.sh`) moves it to this subdeck.
- **This file is the only source of the TSV → subdeck routing.** The script reads every table row whose first cell is a subdeck number and whose second cell is a TSV name. Keep that shape: number, bare TSV name, one row per TSV. Rows in the "no TSV" tables are ignored. The **Row overrides** table (header `Subdeck | TSV | Column | Value`) sends single rows of a TSV elsewhere: a row whose `Column` equals `Value` goes to that subdeck instead of the TSV's own. `Column` is a column name of the TSV (`id` works). The pseudo-TSV `abbrev` (last table) routes abbreviation cards, whose ids are in no TSV.
- TSV order = `sheet_order.txt`: positions 1–45 are BPC, 46–65 are IPC.

## BPC (`docs/bpc/`)

| Subdeck | TSV | Lesson pages |
| --- | --- | --- |
| 02 | a_masc | class_2/3_decl_nouns.md |
| 03 | pr | class_3/2_conjug.md, class_3/3_preset.md, class_3/4_imper.md, class_3/13_tricky_base.md, class_3/8_root_5.md, class_3/10_root_8.md, class_4/8_root_7.md |
| 04 | pr_aor_be | class_4/11_root_as.md, class_4/12_root_huu.md |
| 04 | aor | class_4/10_aor.md |
| 03 | roots | class_3/5_roots.md, class_3/6_root_1.md, class_3/7_root_4.md, class_3/8_root_5.md, class_3/9_root_6.md, class_3/10_root_8.md, class_4/3_var_root_group.md, class_4/5_root_2.md, class_4/6_root_3.md, class_4/8_root_7.md |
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
| 08 | abs | class_8/2_abs_ger.md |
| 08 | ger | class_8/2_abs_ger.md |
| 08 | adv_place | class_8/4_adv_place.md |
| 08 | i_fem | class_8/3_fem.md |
| 08 | u_fem | class_8/3_fem.md |
| 08 | ar_fem | class_8/3_fem.md |
| 09 | inf | class_9/3_inf.md |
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

### Notes:

- `pr` also covers the root-group pages that teach the `-āti` (group 5), `-oti` (group 7) and `-eti` (group 8) patterns.
- `vuddhi` holds the `basic_assimilation` rows (`class_4/7_basic_assim.md`) and the metathesis rows (`class_4/5_root_2.md`: bhuñjati, hiṃsati, yuñjati, nibbindati).
- `opt_be` = "Optative of √as" in `class_7/3_opt.md`; `a_pron` = the pronoun `ya` in `class_10/3_pron.md`.
- `mana_prp` also holds passive `-māna` forms (`vuccamāna`, `haññamāna`), hence `class_13/4_pprp.md`.
- `i_fem` also holds a few `ī-fem` rows ("Feminine Nouns Ending in -ī" in `class_8/3_fem.md`).
- `i_adj` follows the -ī adjective table of `class_11/3_adj.md` exactly; IPC `app` uses the same table.
- `class_4/13_atthi_hoti.md` teaches usage, not forms, and is not a source for `pr_aor_be`.
- `alph` and `assim` are IPC TSVs (subdecks 17, 18), but `class_2/2_alphabet.md` and `class_4/7_basic_assim.md` also teach these topics: an edit there checks them too.
- A new row goes to the TSV's subdeck.

### BPC topics with no TSV

| Lesson page | Topic |
| --- | --- |
| class_8/3_fem.md | fem. nouns in -ikā, -inī, -unī (only -ī has a few rows, inside `i_fem`) |
| class_10/3_pron.md | `eta` "this" |
| class_11/3_adj.md | adjectives in -i (uttari) and -ū (vidū) |
| class_13/3_pass_verb.md | passive verbs |
| class_13/4_pprp.md | passive present participle (a few forms in `mana_prp`, `anta_prp`) |
| class_14/2_caus_verb.md | causative verbs |
| class_14/3_caus_pass.md | causative passive, causative pprp |
| class_12/5_kahap.md | kahāpaṇa (not a grammar pattern) |

## IPC (`docs/ipc/`)

| Subdeck | TSV | Lesson pages |
| --- | --- | --- |
| 16 | v_sandhi | class_16/2_vowel.md … class_16/11_vowel_9.md, class_16/12_vowel_ref_table.md |
| 17 | c_sandhi | class_17/2_cons.md … class_17/7_cons_5.md |
| 17 | m_sandhi | class_17/8_nig_1.md … class_17/17_nig_10.md |
| 17 | alph | class_17/1_alphabet_analys.md; BPC class_2/2_alphabet.md |
| 18 | assim | class_18/1_phonetic.md … class_18/6_as_sum.md, class_18/8_as_misc.md; BPC class_4/7_basic_assim.md |
| 18 | mx_sandhi | class_18/7_mix_san.md |
| 18 | as_masc | class_18/10_irreg_masc.md (manas) |
| 18 | go_masc | class_18/10_irreg_masc.md (go) |
| 18 | a2_masc | class_18/10_irreg_masc.md (atta) |
| 18 | raja_masc | class_18/10_irreg_masc.md (rāja) |
| 19 | samasa | compound rows: class_19/1_comp.md … class_19/5_dvanda.md, class_20/1_abya.md, class_20/2_bahub.md, class_20/3_mis.md; derivative rows: class_25/1_deriv.md, class_27/1_kitaka.md |
| 20 | change_s | class_20/4_change_comp.md |
| 21 | reflx | class_21/2_voices.md, class_21/4_pres.md, class_21/5_imp.md, class_21/6_opt.md, class_21/10_sum.md |
| 21 | perf | class_21/7_perf.md, class_21/8_imperf.md, class_21/9_aor.md (reflexive aorist) |
| 22 | cond | class_22/2_cond.md, class_22/1_fut.md (reflexive future) |
| 22 | irr_base | present, aorist and future rows: class_22/4_irreg_base.md; passive, causative and causative passive rows: class_24/2_irreg_pass.md, class_24/4_irreg_caus.md, class_24/5_caus_pass.md |
| 23 | upasagga | class_23/1_prefix.md … class_23/22_dur_su_nir.md |
| 24 | app | class_24/6_app.md; paradigm: the -ī adjective table in BPC class_11/3_adj.md |
| 25 | taddhita | class_25/4_taddh.md, class_25/5_taddh_2.md, class_26/1_having.md … class_26/4_ind.md |
| 27 | kitaka | class_27/1_kitaka.md, class_27/2_kicca.md, class_27/3_kita.md; the prp/pp suffixes also in class_28/2_kita_less.md |

### Notes:

- **Split TSVs:** every card of `v_sandhi` (incl. 4635, 4636) is in 16. `samasa` is split by "Row overrides" at the end: compound rows in 19, `kitaka`, `kita`, `kicca` (55554–55556) in 27, `taddhita` (55557) in 25.
- **Subdeck ≠ lesson class:** `taddhita` rows of class 26 are in 25 (there is no subdeck 26). Rows taught in another class than their TSV's are routed by "Row overrides" at the end. A new row goes to its TSV's subdeck unless an override matches it.
- **BPC TSVs for IPC review pages:** class_21 reviews the present, imperative, optative and aorist, and class_22/1_fut.md teaches the future; their active forms are in BPC `pr`, `opt`, `aor`, `fut`. `reflx`, `perf` and `cond` hold only the reflexive, imperfect, perfect and conditional forms.
- **`irr_base`** holds irregular bases only (no regular passive or causative rows). Its `pattern` names the base type: `Present Base`, `Aorist Base`, `Future Base`, `Passive Base`, `Causative Base`, `Causative Passive Base`, `Causative Future Base`.
- **`upasagga`:** a row with an empty `example` makes no card (the deck build drops it on purpose). `meaning` gives senses from the prefix's meaning line on its class 23 page, not the example's gloss.
- **Column layouts (both courses):** `upasagga`, `alph`, `samasa`, `roots` use the abbreviation layout (`id abbrev meaning pali example explanation type`); `v_sandhi`, `c_sandhi`, `m_sandhi`, `mx_sandhi`, `assim`, `change_s`, `irr_base`, `taddhita`, `kitaka`, `vuddhi` use the sandhi layout (`id example sandhi details result meeting pattern`); neither has a Russian column. All other TSVs use the grammar layout (`id pali gramma of eng related decl-con pattern native`), where an `eng` change needs the matching `native` change.

### IPC topics with no TSV

| Lesson page | Topic |
| --- | --- |
| class_16/1_sandhi.md, class_18/1_phonetic.md | introductions (no pattern) |
| class_19/6_comp_rules.md | general rules for compounds |
| class_20/5_comp_vb.md | compound verbs |
| class_21/3_pass_refl.md | passive reflexive |
| class_22/3_root_groups.md | the 8 root groups (BPC `roots` covers the BPC root groups) |
| class_23/20_mixed_pref.md | two-prefix verbs (only adhi + ā, adhi + ava, pati + anu have `upasagga` rows) |
| class_24/1_pass.md, class_24/3_caus.md | regular passive and causative verbs (only irregular bases are in `irr_base`) |
| class_24/6_app.md | the full app paradigm (`app` drills a few forms; the paradigm is in BPC `i_adj`) |
| class_25/2_nouns.md, class_25/3_anub.md | types of nouns, anubandha |
| class_28/1_kita_1.md, class_28/2_kita_less.md | kita noun and adjective suffixes (`kitaka` has only the kicca and prp/pp suffixes) |

## Abbreviation cards

| Subdeck | TSV | Lesson pages |
| --- | --- | --- |
| 01 | abbrev | cards made from the abbreviations list (ids not in any TSV) |

## Row overrides

Rows that belong in another subdeck than their TSV's, because the lesson that teaches them is in another class. The script applies them to new cards; the first matching row wins, so list a specific row before a general rule. `taddhita` rows of class 26 have no override: there is no subdeck 26.

- `irr_base`: present, aorist and future rows stay in 22 (class 22); every passive, causative, causative passive and causative future row goes to 24 (class 24).
- `samasa`: compound rows (`type` = `compounds`) stay in 19. Derivative rows (`type` = `derivatives`) go to 27 (kitaka, kita, kicca), except `taddhita` (55557), which goes to 25. A new derivative row lands in 27 by default: add a row above if it belongs to class 25.

| Subdeck | TSV | Column | Value |
| --- | --- | --- | --- |
| 24 | irr_base | pattern | Passive Base |
| 24 | irr_base | pattern | Causative Base |
| 24 | irr_base | pattern | Causative Passive Base |
| 24 | irr_base | pattern | Causative Future Base |
| 25 | samasa | id | 55557 |
| 27 | samasa | type | derivatives |
