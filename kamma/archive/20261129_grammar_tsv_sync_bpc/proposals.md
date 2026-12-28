# Proposals: Grammar TSV sync, BPC

Source of truth: the BPC lesson pages (`docs/bpc/`). TSVs: `../dpd-db/shared_data/pali_class/grammar/`. Owner column: write `approve`, `reject` or `edit: <text>`.

## Subdeck map

Confirmed in task 2.1 from the headings and tables of each `docs/bpc/class_*/*.md` page. 45 TSVs (positions 1–45 of `sheet_order.txt`; the spec's "44" was a miscount of its own table). All paths are under `docs/bpc/`.

| Subdeck | TSV | Rows | Lesson pages |
| --- | --- | --- | --- |
| 02 | a_masc | 50 | class_2/3_decl_nouns.md |
| 03 | pr | 78 | class_3/2_conjug.md, class_3/3_preset.md, class_3/4_imper.md, class_3/13_tricky_base.md, class_3/8_root_5.md, class_3/10_root_8.md, class_4/8_root_7.md |
| 04 | pr_aor_be | 29 | class_4/11_root_as.md, class_4/12_root_huu.md |
| 04 | aor | 40 | class_4/10_aor.md |
| 04 | roots | 8 | class_3/5_roots.md, class_3/6_root_1.md, class_3/7_root_4.md, class_3/8_root_5.md, class_3/9_root_6.md, class_3/10_root_8.md, class_4/3_var_root_group.md, class_4/5_root_2.md, class_4/6_root_3.md, class_4/8_root_7.md |
| 04 | vuddhi | 37 | class_4/4_vuddhi.md, class_4/5_root_2.md, class_4/7_basic_assim.md |
| 04 | i_masc | 37 | class_4/9_masc_i.md |
| 05 | ii_masc | 25 | class_5/4_masc_ii.md |
| 05 | pers_pron | 30 | class_5/2_pers_pron.md |
| 05 | fut | 23 | class_5/3_future.md |
| 06 | u_masc | 28 | class_6/2_masc_u.md |
| 06 | ar_masc | 22 | class_6/2_masc_u.md |
| 06 | ar2_masc | 13 | class_6/2_masc_u.md |
| 06 | uu_masc | 20 | class_6/3_masc_uu.md |
| 06 | ant | 38 | class_6/4_subst.md |
| 06 | adv_time | 19 | class_6/6_adv_time.md |
| 07 | aa_fem | 26 | class_7/2_fem_aa.md |
| 07 | opt | 22 | class_7/3_opt.md |
| 07 | opt_be | 9 | class_7/3_opt.md |
| 07 | abs | 14 | class_8/2_abs_ger.md |
| 07 | ger | 21 | class_8/2_abs_ger.md |
| 07 | adv_place | 20 | class_8/4_adv_place.md |
| 08 | i_fem | 27 | class_8/3_fem.md |
| 08 | u_fem | 12 | class_8/3_fem.md |
| 08 | ar_fem | 12 | class_8/3_fem.md |
| 08 | inf | 14 | class_9/3_inf.md |
| 09 | a_nt | 38 | class_9/2_nt.md |
| 09 | i_nt | 21 | class_9/2_nt.md |
| 09 | u_nt | 29 | class_9/2_nt.md |
| 09 | adv_interr | 14 | class_9/6_adv_inter.md |
| 10 | ta_pron | 27 | class_10/3_pron.md |
| 10 | ima_pron | 25 | class_10/3_pron.md |
| 10 | a_pron | 21 | class_10/3_pron.md |
| 10 | mana_prp | 30 | class_10/2_prp.md, class_13/4_pprp.md |
| 10 | anta_prp | 55 | class_10/2_prp.md |
| 11 | a_pp | 39 | class_11/2_pp.md |
| 11 | a_adj | 36 | class_11/3_adj.md |
| 11 | i_adj | 25 | class_11/3_adj.md |
| 11 | u_adj | 23 | class_11/3_adj.md |
| 12 | card | 30 | class_12/2_numb.md, class_12/3_card.md |
| 12 | a_card | 18 | class_12/3_card.md |
| 12 | i_card | 16 | class_12/3_card.md |
| 12 | ordin | 25 | class_12/4_ordin.md |
| 13 | adv | 64 | class_13/2_adv.md |
| 14 | a_ptp | 33 | class_14/4_ptp.md |

Notes on the map:

- Changed from the spec's filename guesses: `pr` adds the root-group pages that teach the `-āti` (group 5), `-oti` (group 7) and `-eti` (group 8) patterns; `vuddhi` adds `class_4/7_basic_assim.md` (20 of its rows have pattern `basic_assimilation`) and `class_4/5_root_2.md` (the `metathesis` rows bhuñjati, hiṃsati, yuñjati, nibbindati); `roots` adds `class_4/3_var_root_group.md` and the class 4 root-group pages (2, 3, 7); `opt_be` is `class_7/3_opt.md` → "Optative of √as"; `a_pron` is the pronoun `ya` (`class_10/3_pron.md` → "ya 'whoever'"); `mana_prp` adds `class_13/4_pprp.md` (the file holds passive `-māna` forms such as `vuccamāna`, `haññamāna`); `card` adds `class_12/2_numb.md`; `i_fem` holds 3 `ī-fem` rows (`class_8/3_fem.md` → "Feminine Nouns Ending in -ī").
- `class_4/13_atthi_hoti.md` teaches usage, not forms; not a source for `pr_aor_be`.
- Not BPC: `a2_masc` (`atta`) and the other TSVs from position 46 of `sheet_order.txt` belong to IPC.

## BPC grammar topics with no TSV

| Lesson page | Topic | Note |
| --- | --- | --- |
| class_2/2_alphabet.md | alphabet, pronunciation | `alph` TSV is in IPC subdeck 17 |
| class_4/7_basic_assim.md | assimilation of y | partly in `vuddhi` (`basic_assimilation` rows); the `assim` TSV is in IPC subdeck 18 |
| class_8/3_fem.md | fem. nouns in -ikā, -inī, -unī | no TSV; `ī-fem` has only 3 rows inside `i_fem` |
| class_10/3_pron.md | `eta` "this" | no TSV |
| class_13/3_pass_verb.md | passive verbs (conjugation) | no TSV |
| class_13/4_pprp.md | passive present participle | no own TSV; a few passive-base forms sit untagged inside `mana_prp` (`vuccamāna`, `haññamāna`) and `anta_prp` (`khiyyanta`) |
| class_14/2_caus_verb.md | causative verbs | no TSV |
| class_14/3_caus_pass.md | causative passive, caus. pprp | no TSV |
| class_11/3_adj.md | adjectives in -i (uttari) and -ū (vidū) | no TSV; `i_adj` drills only -ī stems, `u_adj` only -u stems |
| class_12/5_kahap.md | kahāpaṇa | not a grammar pattern |

<!-- generated below by scratch/build_proposals.py -->

## How to read the findings

- Cell values are in code spans exactly as in the TSV: `<br>` is literal. `⏎` = a newline character inside the cell, `⇥` = a tab character, `␠` = a trailing space.
- `old` is read from the TSV at HEAD; `new` is the full new cell value. `native` gives the Russian cell for every `eng` change (old → new).
- kind: `wrong` = the cell contradicts the lesson; `missing` = the lesson teaches a slot or alternate the row lacks; `data defect` = a whitespace error with no lesson rule (the quote shows the lesson line for that slot).
- New rows are appended at the end of their TSV in the order listed. All ids were checked unique across all 65 TSVs.
- Owner column: write `approve`, `reject` or `edit: <text>`. Findings marked **depends on owner note 1** wait for that ruling.

## a_masc

Lesson files: docs/bpc/class_2/3_decl_nouns.md

Rows checked: 50

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| a-masc | nom sg | o | covered | 344 |
| a-masc | nom pl | ā | covered | 305 |
| a-masc | acc sg | aṃ | covered | 332 |
| a-masc | acc pl | e | covered | 343 |
| a-masc | instr sg | ena | covered | 335 |
| a-masc | instr pl | ehi | covered | 327 |
| a-masc | dat sg | āya / assa | covered | 337 (āya), 322 (assa) |
| a-masc | dat pl | ānaṃ | covered | 3305 |
| a-masc | abl sg | ā / amhā / asmā | covered | 305 (ā), 300 (amhā), 301 (asmā) |
| a-masc | abl pl | ehi | covered | 327 |
| a-masc | gen sg | assa | covered | 322 |
| a-masc | gen pl | ānaṃ | covered | 3305 |
| a-masc | loc sg | e / amhi / asmiṃ | covered | 343 (e), 338 (amhi), 339 (asmiṃ) |
| a-masc | loc pl | esu | covered | 3307 |
| a-masc | voc sg | a / ā | covered | 349 (a), 305 (ā) |
| a-masc | voc pl | ā | covered | 305 |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| a_masc-1 | 302 | related | `kāyā<br>kayamhā` | `kāyā<br>kāyamhā` | — | class_2/3_decl_nouns.md: `\| 5.abl \| nar**ā** / nar**amhā** / nar**asmā** \| nar**ehi** \|` | wrong | spelling; stem `kāya` | approve (B1) |
| a_masc-2 | 305 | eng | `Brahman<br>from Brahman<br>o Brahman(s)!` | `Brahmans<br>from Brahman<br>o Brahman(s)!` | `Брахман<br>от Брахмана<br>о Брахман(ы)!` → `Брахманы<br>от Брахмана<br>о Брахман(ы)!` | class_2/3_decl_nouns.md: `\| 1.nom \| nar**o** \| nar**ā** \|` | wrong | line 1 is the nom pl reading | approve (B1) |
| a_masc-3 | 306 | eng | `teaching<br>from teaching<br>o teaching(s)!` | `teachings<br>from teaching<br>o teaching(s)!` | `преподавание<br>от преподавания<br>о преподавание(я)!` → `преподавания<br>от преподавания<br>о преподавание(я)!` | class_2/3_decl_nouns.md: `\| 1.nom \| nar**o** \| nar**ā** \|` | wrong | same; rows 307–309 already have the plural | approve (B1) |

## pr

Lesson files: docs/bpc/class_3/2_conjug.md, class_3/3_preset.md, class_3/4_imper.md, class_3/13_tricky_base.md, class_3/8_root_5.md, class_3/10_root_8.md, class_4/8_root_7.md

Rows checked: 78

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ati-pr | pr 3rd sg | ti | covered | 403 |
| ati-pr | pr 3rd pl | nti | covered | 437 |
| ati-pr | pr 2nd sg | si | covered | 4064 |
| ati-pr | pr 2nd pl | tha | covered | 454 |
| ati-pr | pr 1st sg | āmi | covered | 426 |
| ati-pr | pr 1st pl | āma | covered | 4046 |
| ati-pr | imp 3rd sg | atu | covered | 49943 |
| ati-pr | imp 3rd pl | antu | covered | 440 |
| ati-pr | imp 2nd sg | a / āhi | covered | 470 (a), 4074 (āhi) |
| ati-pr | imp 2nd pl | atha | covered | 454 |
| ati-pr | imp 1st sg | āmi | covered | 426 |
| ati-pr | imp 1st pl | āma | covered | 4046 |
| āti-pr | pr 3rd sg | āti | covered | 4044 |
| āti-pr | pr 3rd pl | anti (jānanti) | missing | |
| āti-pr | pr 2nd sg | āsi | covered | 466 |
| āti-pr | pr 2nd pl | ātha | covered | 459 |
| āti-pr | pr 1st sg | āmi (jānāmi) | missing | |
| āti-pr | pr 1st pl | āma (jānāma) | missing | |
| eti-pr | pr 3rd sg | eti | covered | 405 |
| eti-pr | pr 3rd pl | enti | covered | 435 |
| eti-pr | pr 2nd sg | esi | covered | 477 |
| eti-pr | pr 2nd pl | etha | covered | 457 (labelled ati-pr, see findings) |
| eti-pr | pr 1st sg | emi (dhāremi) | missing | |
| eti-pr | pr 1st pl | ema (dhārema) | missing | |
| ayati (-ayati pr table) | pr 3rd sg | dhārayati | missing | |
| ayati | pr 3rd pl | dhārayanti | missing | |
| ayati | pr 2nd sg | dhārayasi | missing | |
| ayati | pr 2nd pl | dhārayatha | missing | |
| ayati | pr 1st sg | dhārayāmi | missing | |
| ayati | pr 1st pl | dhārayāma | missing | |
| oti-pr | all slots | no conjugation table in the lessons | n/a (see Unsure) | |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| pr-1 | 457 | pattern | `ati-pr` | `eti-pr` | — | class_3/10_root_8.md: `\| 2nd \| tvaṃ dhāre**si** \| you carry \| tumhe dhāre**tha** \| you all carry \|` | wrong | `dhāretha`: -e base | approve (B1) |
| pr-2 | 4054 | pattern | `ati-pr` | `eti-pr` | — | class_3/10_root_8.md: `\| 2nd \| tvaṃ dhāre**si** \| you carry \| tumhe dhāre**tha** \| you all carry \|` | wrong | `āgametha`, `of` āgameti: -e base | approve (B1) |
| pr-3 | 405 | related | (empty) | `dhārayati` | — | class_3/10_root_8.md: `\| 3rd \| dhāraya**ti** \| he carries \| dhāraya**nti** \| they carry \|` | missing | -aya alternate (lesson -ayati table) | approve (B1) |
| pr-4 | 457 | related | (empty) | `dhārayatha` | — | class_3/10_root_8.md: `\| 2nd \| dhāraya**si** \| you carry \| dhāraya**tha** \| you all carry \|` | missing | -aya alternate | approve (B1) |

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| pr-N1 | 4991 | `jānanti` | `pr 3rd pl` | `jānāti` | `they know` | (empty) | `conjugation` | `āti-pr` | `они знают` | class_3/8_root_5.md: `\| 3rd \| so jānā**ti** \| he knows \| te jāna**nti** \| they know \|` |  | approve (B1) |
| pr-N2 | 4992 | `jānāmi` | `pr 1st sg<br>imp 1st sg` | `jānāti` | `I (must) know` | (empty) | `conjugation` | `āti-pr` | `Я (должен) знать` | class_3/8_root_5.md: `\| 1st \| ahaṃ jānā**mi** \| I know \| mayaṃ jānā**ma** \| we know \|` |  | approve (B1) |
| pr-N3 | 4993 | `jānāma` | `pr 1st pl<br>imp 1st pl` | `jānāti` | `we (must) know` | (empty) | `conjugation` | `āti-pr` | `мы (должны) знать` | class_3/8_root_5.md: `\| 1st \| ahaṃ jānā**mi** \| I know \| mayaṃ jānā**ma** \| we know \|` |  | approve (B1) |
| pr-N4 | 4994 | `dhāremi` | `pr 1st sg<br>imp 1st sg` | `dhāreti` | `I (must) hold up` | `dhārayāmi` | `conjugation` | `eti-pr` | `Я (должен) поднять` | class_3/10_root_8.md: `\| 1st \| ahaṃ dhāre**mi** \| I carry \| mayaṃ dhāre**ma** \| we carry \|`<br>`\| 1st \| dhāray**āmi** \| I carry \| dhāray**āma** \| we carry \|` |  | approve (B1) |
| pr-N5 | 4995 | `dhārema` | `pr 1st pl<br>imp 1st pl` | `dhāreti` | `we (must) hold up` | `dhārayāma` | `conjugation` | `eti-pr` | `мы (должны) поднять` | class_3/10_root_8.md: `\| 1st \| ahaṃ dhāre**mi** \| I carry \| mayaṃ dhāre**ma** \| we carry \|`<br>`\| 1st \| dhāray**āmi** \| I carry \| dhāray**āma** \| we carry \|` |  | approve (B1) |
| pr-N6 | 4996 | `dhārayanti` | `pr 3rd pl` | `dhāreti` | `they hold up` | `dhārenti` | `conjugation` | `eti-pr` | `они поднимают` | class_3/10_root_8.md: `\| 3rd \| dhāraya**ti** \| he carries \| dhāraya**nti** \| they carry \|` | -aya form; the -e form dhārenti is row 435 | approve (D7) |
| pr-N7 | 4997 | `dhārayasi` | `pr 2nd sg` | `dhāreti` | `you hold up` | `dhāresi` | `conjugation` | `eti-pr` | `ты поднимаешь` | class_3/10_root_8.md: `\| 2nd \| dhāraya**si** \| you carry \| dhāraya**tha** \| you all carry \|` | -aya form; the -e form is row 477 | approve (D7) |

## pr_aor_be

Lesson files: docs/bpc/class_4/11_root_as.md, class_4/12_root_huu.md

Rows checked: 29

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| atthi-pr | pr 3rd sg | atthi | covered | 559 |
| atthi-pr | pr 3rd pl | santi | covered | 557 |
| atthi-pr | pr 2nd sg | asi | covered | 556 |
| atthi-pr | pr 2nd pl | attha | covered | 5055 |
| atthi-pr | pr 1st sg | amhi / asmi | covered | 553, 554 |
| atthi-pr | pr 1st pl | amha / amhā / asma | covered | 550, 555, 552 |
| atthi-pr | imp 3rd sg | atthu | covered | 558 |
| atthi-pr | imp 3rd pl | santu | missing | |
| atthi-pr | imp 2nd sg | āhi | missing | |
| atthi-pr | imp 2nd pl | attha | covered | 5055 |
| atthi-pr | imp 1st sg | amhi / asmi | covered | 553 |
| atthi-pr | imp 1st pl | amha / amhā / asma | covered | 550 |
| hoti-pr | pr 3rd sg / 3rd pl / 2nd sg / 2nd pl / 1st sg / 1st pl | hoti / honti / hosi / hotha / homi / homa | covered | 528 / 526 / 523 / 522 / 525 / 520 |
| hoti-pr | imp 3rd sg / 3rd pl / 2nd sg / 2nd pl / 1st sg / 1st pl | hotu / hontu / hohi / hotha / homi / homa | covered | 527 / 5025 / 524 / 522 / 525 / 520 |
| ahosi-aor | 3rd sg / 3rd pl / 2nd sg / 2nd pl / 1st sg / 1st pl | ahosi / ahesuṃ / ahosi / ahuvattha / ahosiṃ / ahumha, ahumhā | covered | 5005 / 504 / 5005 / 503 / 502 / 500, 501 |
| āsi-aor-irreg | 3rd sg | āsi | covered | 509 |
| āsi-aor-irreg | 3rd pl | āsiṃsu / āsuṃ | covered | 508, 507 |
| āsi-aor-irreg | 2nd sg | āsi | covered | 509 |
| āsi-aor-irreg | 2nd pl | āsittha | missing | |
| āsi-aor-irreg | 1st sg | āsiṃ | covered | 506 |
| āsi-aor-irreg | 1st pl | āsimha / āsimhā | missing | |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| pr_aor_be-N1 | 5991 | `santu` | `imp 3rd pl` | `atthi` | `they must be` | (empty) | `conjugation` | `atthi-pr` | `они должны быть` | class_4/11_root_as.md: `\| 3rd \| atthu \| he must be \| santu \| they must be \|` |  | approve (B1) |
| pr_aor_be-N2 | 5992 | `āhi` | `imp 2nd sg` | `atthi` | `you must be` | (empty) | `conjugation` | `atthi-pr` | `ты должен быть` | class_4/11_root_as.md: `\| 2nd \| āhi \| you must be \| attha \| you all must be \|` |  | approve (B1) |
| pr_aor_be-N3 | 5993 | `āsittha` | `aor 2nd pl` | `āsi` | `you all were` | (empty) | `conjugation` | `āsi-aor-irreg` | `вы все были` | class_4/11_root_as.md: `\| 2nd \| ās**i** \| you were \| ās**ittha** \| you all were \|` |  | approve (B1) |
| pr_aor_be-N4 | 5994 | `āsimha` | `aor 1st pl` | `āsi` | `we were` | `āsimhā` | `conjugation` | `āsi-aor-irreg` | `мы были` | class_4/11_root_as.md: `\| 1st \| ās**iṃ** \| I was \| ās**imha** / ās**imhā** \| we were \|` |  | approve (B1) |

## aor

Lesson files: docs/bpc/class_4/10_aor.md

Rows checked: 40

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| i-aor | 3rd sg | i | covered | 668 |
| i-aor | 3rd pl | iṃsu / uṃ | covered | 604 (iṃsu), 605 (uṃ) |
| i-aor | 2nd sg | i / o | i covered (668); o missing | |
| i-aor | 2nd pl | ittha | covered | 639, 635 (both labelled āsi-aor, see findings) |
| i-aor | 1st sg | iṃ | covered | 6066 |
| i-aor | 1st pl | imha / imhā | covered | 665, 603 |
| esi-aor | 3rd sg | esi | covered | 666 |
| esi-aor | 3rd pl | esuṃ | covered | 660 |
| esi-aor | 2nd sg | esi | covered | 666 |
| esi-aor | 2nd pl | ittha (desittha) | missing | |
| esi-aor | 1st sg | esiṃ | covered | 623 |
| esi-aor | 1st pl | imha / imhā (desimha) | missing | |
| āsi-aor | 3rd sg | āsi | covered | 663 |
| āsi-aor | 3rd pl | aṃsu | covered | 662 |
| āsi-aor | 2nd sg | āsi | covered | 663 |
| āsi-aor | 2nd pl | ttha (aṭṭhattha) | missing | |
| āsi-aor | 1st sg | āsiṃ | covered | 600 |
| āsi-aor | 1st pl | mha / mhā | covered | 607 |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aor-1 | 607 | related | (empty) | `agamamha` | — | class_4/10_aor.md: `\| 1st \| aṭṭhā**siṃ** \| I stood \| aṭṭha**mha** / aṭṭha**mhā** \| we stood \|` | missing | sister 1st pl rows list the alternate | approve (B1) |
| aor-2 | 635 | pattern | `āsi-aor` | `i-aor` | — | class_4/10_aor.md: `\| 2nd \| pac**i** / apac**i** / pac**o** / apac**o** \| you cooked \| pac**ittha** / apac**ittha** \| you all cooked \|` | wrong | `of` vihari; -ittha is the i-aor 2nd pl | approve (B1) |
| aor-3 | 639 | pattern | `āsi-aor` | `i-aor` | — | class_4/10_aor.md: `\| 2nd \| pac**i** / apac**i** / pac**o** / apac**o** \| you cooked \| pac**ittha** / apac**ittha** \| you all cooked \|` | wrong | `of` vimucci | approve (B1) |
| aor-4 | 637 | pattern | `i-aor` | `āsi-aor` | — | class_4/10_aor.md: `\| 1st \| aṭṭhā**siṃ** \| I stood \| aṭṭha**mha** / aṭṭha**mhā** \| we stood \|` | wrong | `vihāsiṃ`, `of` vihāsi, like aṭṭhāsiṃ | approve (B1) |
| aor-5 | 638 | pattern | `i-aor` | `āsi-aor` | — | class_4/10_aor.md: `\| 3rd \| aṭṭhā**si** \| he stood \| aṭṭha**ṃsu** \| they stood \|` | wrong | same `of` (vihāsi) as 637; -suṃ itself is not taught (owner notes) | approve (B1) |

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aor-N1 | 6901 | `desittha` | `aor 2nd pl` | `desesi` | `you all taught` | (empty) | `conjugation` | `esi-aor` | `вы все учили` | class_4/10_aor.md: `\| 2nd \| dese**si** \| you taught \| des**ittha** \| you all taught \|` |  | approve (B1) |
| aor-N2 | 6902 | `desimha` | `aor 1st pl` | `desesi` | `we taught` | `desimhā` | `conjugation` | `esi-aor` | `мы учили` | class_4/10_aor.md: `\| 1st \| dese**siṃ** \| I taught \| des**imha** / des**imhā** \| we taught \|` |  | approve (B1) |
| aor-N3 | 6903 | `aṭṭhattha` | `aor 2nd pl` | `aṭṭhāsi` | `you all stood` | (empty) | `conjugation` | `āsi-aor` | `вы все стояли` | class_4/10_aor.md: `\| 2nd \| aṭṭhā**si** \| you stood \| aṭṭha**ttha** \| you all stood \|` |  | approve (B1) |

## roots

Lesson files: docs/bpc/class_3/5_roots.md, class_3/6_root_1.md, class_3/7_root_4.md, class_3/8_root_5.md, class_3/9_root_6.md, class_3/10_root_8.md, class_4/3_var_root_group.md, class_4/5_root_2.md, class_4/6_root_3.md, class_4/8_root_7.md

Rows checked: 8

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| root-groups | group 1, a, bhūvādigaṇa | a | covered | 6601 |
| root-groups | group 2, ṃa, rudhādigaṇa | ṃa | covered | 6611 |
| root-groups | group 3, ya, divādigaṇa | ya | covered | 6621 |
| root-groups | group 4, ṇā (ṇo) / uṇā, svādigaṇa | ṇā, uṇā, ṇo | covered | 6631 |
| root-groups | group 5, nā, kiyādigaṇa | nā | covered | 6641 |
| root-groups | group 6, ṇhā, gahādigaṇa | ṇhā | covered | 6651 |
| root-groups | group 7, o, tanādigaṇa | o | covered | 6661 |
| root-groups | group 8, *e / *aya, curādigaṇa | *e, *aya | covered | 6671 |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| roots-1 | 6611 | explanation | `√bhuj (eat) + ṃa > bhuṃja > bhuñja<br>⏎bhunja + ti > bhuñjati (he eats, enjoys)` | `√bhuj (eat) + ṃa > bhujṃa > bhuṃja > bhuñja<br>⏎bhuñja + ti > bhuñjati (he eats, enjoys)` | — | class_4/5_root_2.md: `√bhuj (eat) + ṃa \> bhujṃa \> bhuṃja \> bhuñja`<br>`bhuñja + ti \> bhuñjati (he eats, enjoys)` | wrong | missing step `bhujṃa`; typo `bhunja` | approve (B1) |

## vuddhi

Lesson files: docs/bpc/class_4/4_vuddhi.md, class_4/7_basic_assim.md (metathesis rows checked against class_4/5_root_2.md)

Rows checked: 37

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| guṇa_vuddhi | a > ā | dhāreti | covered | 7701 |
| guṇa_vuddhi | i > e | eti, vedeti | covered | 7711, 7721 |
| guṇa_vuddhi | ī > e | seti | covered | 7731 |
| guṇa_vuddhi | ī > ay | nayati | missing | |
| guṇa_vuddhi | u > o | codeti, āroceti | covered | 7751, 7761 |
| guṇa_vuddhi | ū > av > āv | bhava, bhāva | covered | 7781, 7771 |
| guṇa_vuddhi | u > av / āv | savana, sāvaka | covered | 7801, 7791 |
| guṇa_vuddhi | ṛ > ar > ār | saṃsāra, karoti | covered | 7811, 7821 |
| metathesis | ṃa groups | bhuñjati, hiṃsati, yuñjati | covered | 7841, 7851, 7861 |
| basic_assimilation | c+y > cc | muccati | covered | 7871 |
| basic_assimilation | j+y > jj | virajjati, sajjati | covered | 7881, 7891 |
| basic_assimilation | d+y > jj | bhijjati, khajjati, chijjati | covered | 7901, 7911, 7921 |
| basic_assimilation | dh+y > jjh | bujjhati, gijjhati, ijjhati | covered | 7931, 7941, 7951 |
| basic_assimilation | n+y > ññ | haññati, maññati | covered | 7961, 7971 |
| basic_assimilation | p+y > pp | dippati, kuppati, ruppati | covered | 7981, 7991, 8001 |
| basic_assimilation | bh+y > bbh | lubbhati | covered | 8011 |
| basic_assimilation | m+y > mm | sammati | covered | 8021 |
| basic_assimilation | v+y > vv > bb | sibbati, dibbati | covered | 8031, 8041 |
| basic_assimilation | s+y > ss | dussati, kilissati | covered | 8051, 8061 |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| vuddhi-1 | 7841 | details | `√bhuj + ṃa > bhuṃja > bhuñja` | `√bhuj + ṃa > bhujṃa > bhuṃja > bhuñja` | — | class_4/5_root_2.md: `√bhuj (eat) + ṃa \> bhujṃa \> bhuṃja \> bhuñja` | wrong | missing step; sister row 7851 shows `hisṃa` | approve (B1) |
| vuddhi-2 | 7861 | details | `√yuj + ṃa > yuṃja > yuñja` | `√yuj + ṃa > yujṃa > yuṃja > yuñja` | — | class_4/5_root_2.md: `√yuj (join) + ṃa \> yujṃa \> yuṃja \> yuñja` | wrong | same | approve (B1) |

### New rows

| F | id | example | sandhi | details | result | meeting | pattern | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| vuddhi-N1 | 8071 | `√nī + a + ti` | `nayati` | `ī > ay` | `ay` | `ī` | `guṇa_vuddhi` | class_4/4_vuddhi.md: `√n**ī** 1 a (lead) \> nī + a \> n**ay**a`<br>`naya + ti \> nayati (he leads)` | vuddhi table ī > e/ay; layout as row 7731 | approve (B1) |

## i_masc

Lesson files: docs/bpc/class_4/9_masc_i.md

Rows checked: 37

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| i-masc | nom sg | i | covered | 705 |
| i-masc | nom pl | ī / ayo | covered | 704 (ī), 772 (ayo) |
| i-masc | acc sg | iṃ | covered | 702 |
| i-masc | acc pl | ī / ayo | covered | 704, 772 |
| i-masc | instr sg | inā | covered | 703 |
| i-masc | instr pl | īhi | covered | 726 |
| i-masc | dat sg | ino / issa | covered | 709, 770 |
| i-masc | dat pl | īnaṃ | covered | 725 |
| i-masc | abl sg | inā / imhā / ismā | covered | 703 (inā), 700 (imhā), 701 (ismā) |
| i-masc | abl pl | īhi | covered | 726 |
| i-masc | gen sg | ino / issa | covered | 709, 770 |
| i-masc | gen pl | īnaṃ | covered | 725 |
| i-masc | loc sg | imhi / ismiṃ | covered | 722 (imhi), 733 (ismiṃ) |
| i-masc | loc pl | isu / īsu | missing | |
| i-masc | voc sg | i | covered | 705 |
| i-masc | voc pl | ī / ayo | covered | 704, 772 |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| i_masc-N1 | 7992 | `aggīsu` | `loc pl` | `aggi` | `amongst fires` | `aggisu` | `declension` | `i-masc` | `среди огней` | class_4/9_masc_i.md: `\| 7.loc \| agg**imhi** / agg**ismiṃ** \| agg**isu** / agg**īsu** \|` | id 7992: 79xx clashes with vuddhi | approve (B1) |

## ii_masc

Lesson files: docs/bpc/class_5/4_masc_ii.md

Rows checked: 25

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ī-masc | nom sg | ī | covered | 823 |
| ī-masc | nom pl | ī / ino | covered | 823 (ī), 820 (ino) |
| ī-masc | acc sg | inaṃ / iṃ | covered | 802 (iṃ, related inaṃ) |
| ī-masc | acc pl | ī / ino | covered | 823 (ī), 820 (ino) |
| ī-masc | inst sg | inā | covered | 882 |
| ī-masc | inst pl | īhi | covered | 809 |
| ī-masc | dat sg | ino / issa | covered | 805 |
| ī-masc | dat pl | īnaṃ | missing | |
| ī-masc | abl sg | inā / imhā | covered | 882 (inā), 800 (imhā) |
| ī-masc | abl pl | īhi | covered | 809 |
| ī-masc | gen sg | ino / issa | covered | 805 |
| ī-masc | gen pl | īnaṃ | missing | |
| ī-masc | loc sg | ini / imhi / ismiṃ | covered | 886 (ismiṃ; related imhi, ini), 887 (ini) |
| ī-masc | loc pl | īsu | covered | 884 |
| ī-masc | voc sg | i / ī | partly: ī covered (823), i missing | 823 |
| ī-masc | voc pl | ī / ino | covered | 823 (ī), 820 (ino) |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ii_masc-1 | 800 | related | `hatthinā<br>hatthismā` | `hatthinā` | — | class_5/4_masc_ii.md: `\| 5.abl \| pakkh**inā** / pakkh**imhā** \| pakkh**īhi** \|` | wrong | lesson abl sg has no -ismā | approve (B1) |

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ii_masc-N1 | 8901 | `hatthīnaṃ` | `dat pl<br>gen pl` | `hatthī` | `for elephants<br>of elephants` | (empty) | `declension` | `ī-masc` | `для слонов<br>слонов` | class_5/4_masc_ii.md: `\| 4.dat \| pakkh**ino** / pakkh**issa** \| pakkh**īnaṃ** \|` |  | approve (B1) |
| ii_masc-N2 | 8902 | `gihi` | `voc sg` | `gihī` | `o householder!` | `gihī` | `declension` | `ī-masc` | `о домовладелец!` | class_5/4_masc_ii.md: `\| 8.voc \| pakkh**i** / pakkh**ī** \| pakkh**ī** / pakkh**ino** \|` |  | approve (B1) |

## pers_pron

Lesson files: docs/bpc/class_5/2_pers_pron.md

Rows checked: 30

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ahaṃ-pron | nom sg | ahaṃ | covered | 994 |
| ahaṃ-pron | nom pl | mayaṃ / amhe | covered | 992 (mayaṃ), 993 (amhe) |
| ahaṃ-pron | acc sg | maṃ / mamaṃ / me | covered | 902, 903, 904 |
| ahaṃ-pron | acc pl | amhe / amhākaṃ / no | covered | 993, 900, 901 |
| ahaṃ-pron | inst sg | mayā / me | covered | 909, 904 |
| ahaṃ-pron | inst pl | amhehi / no | covered | 908, 901 |
| ahaṃ-pron | dat sg | mama / mayhaṃ / mamaṃ / me | covered | 905, 906, 903, 904 |
| ahaṃ-pron | dat pl | amhaṃ / amhākaṃ / no | covered | 907, 900, 901 |
| ahaṃ-pron | abl sg | mayā | covered | 909 |
| ahaṃ-pron | abl pl | amhehi | covered | 908 |
| ahaṃ-pron | gen sg | mama / mayhaṃ / mamaṃ / me | covered | 905, 906, 903, 904 |
| ahaṃ-pron | gen pl | amhaṃ / amhākaṃ / no | covered | 907, 900, 901 |
| ahaṃ-pron | loc sg | mayi | covered | 9099 |
| ahaṃ-pron | loc pl | amhesu | covered | 990 |
| tvaṃ-pron | nom sg | tvaṃ / tuvaṃ | covered | 928, 9029 |
| tvaṃ-pron | nom pl | tumhe | covered | 927 |
| tvaṃ-pron | acc sg | taṃ / tuvaṃ / tavaṃ / te | covered | 997, 9029, 998, 999 |
| tvaṃ-pron | acc pl | tumhe / tumhākaṃ / vo | covered | 927, 995, 996 |
| tvaṃ-pron | inst sg | tayā / te | covered | 924, 999 |
| tvaṃ-pron | inst pl | tumhehi / vo | covered | 923, 996 |
| tvaṃ-pron | dat sg | tava / tuyhaṃ / te | covered | 922, 929, 999 |
| tvaṃ-pron | dat pl | tumhaṃ / tumhākaṃ / vo | covered | 920, 995, 996 |
| tvaṃ-pron | abl sg | tayā | covered | 924 |
| tvaṃ-pron | abl pl | tumhehi | covered | 923 |
| tvaṃ-pron | gen sg | tava / tuyhaṃ / te | covered | 922, 929, 999 |
| tvaṃ-pron | gen pl | tumhaṃ / tumhākaṃ / vo | covered | 920, 995, 996 |
| tvaṃ-pron | loc sg | tayi | covered | 926 |
| tvaṃ-pron | loc pl | tumhesu | covered | 925 |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| pers_pron-1 | 997 | pattern | `ahaṃ-pron` | `tvaṃ-pron` | — | class_5/2_pers_pron.md: `**2nd person tvaṃ**` | wrong | `of` tvaṃ, tag 2nd | approve (B1) |
| pers_pron-2 | 900 | related | `no` | `amhe<br>amhaṃ<br>no` | — | class_5/2_pers_pron.md: `\| 2.acc \| maṃ / mamaṃ / **me** \| amhe / amhākaṃ / **no** \|`<br>`\| 4.dat \| mama / mayhaṃ / mamaṃ / **me** \| amhaṃ / amhākaṃ / **no** \|` | missing | non-empty partial list completed | approve (B1) |
| pers_pron-3 | 903 | related | `me` | `maṃ<br>me<br>mama<br>mayhaṃ` | — | class_5/2_pers_pron.md: `\| 2.acc \| maṃ / mamaṃ / **me** \| amhe / amhākaṃ / **no** \|`<br>`\| 4.dat \| mama / mayhaṃ / mamaṃ / **me** \| amhaṃ / amhākaṃ / **no** \|` | missing | same | approve (B1) |
| pers_pron-4 | 995 | related | `vo` | `tumhe<br>tumhaṃ<br>vo` | — | class_5/2_pers_pron.md: `\| 2.acc \| taṃ / tuvaṃ / tavaṃ / **te** \| tumhe / tumhākaṃ / **vo** \|`<br>`\| 4.dat \| tava / tuyhaṃ / **te** \| tumhaṃ / tumhākaṃ / **vo** \|` | missing | same | approve (B1) |
| pers_pron-5 | 903 | eng | `me<br>for me<br>mine` | `me<br>for me<br>my` | unchanged (`мой` = my) | class_5/2_pers_pron.md: `\| mamaṃ \| for me, my \| 58 \|` | wrong | gen sg = "my"; owner may prefer "mine" | approve (D5) |
| pers_pron-6 | 904 | eng | `me<br>with me<br>for me<br>mine` | `me<br>with me<br>for me<br>my` | unchanged | class_5/2_pers_pron.md: `\| **me** \| **me, with me, for me, my** \| **4258** \|` | wrong | same | approve (D5) |
| pers_pron-7 | 905 | eng | `for me<br>mine` | `for me<br>my` | unchanged | class_5/2_pers_pron.md: `\| mama \| for me, my \| 589 \|` | wrong | same | approve (D5) |
| pers_pron-8 | 906 | eng | `for me<br>mine` | `for me<br>my` | unchanged | class_5/2_pers_pron.md: `\| mayhaṃ \| for me, my \| 535 \|` | wrong | same | approve (D5) |

## fut

Lesson files: docs/bpc/class_5/3_future.md

Rows checked: 23

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| issati-fut | 3rd sg | issati | covered | 10010 |
| issati-fut | 3rd pl | issanti | covered | 1003 |
| issati-fut | 2nd sg | issasi | covered | 10105 |
| issati-fut | 2nd pl | issatha | covered | 1005 |
| issati-fut | 1st sg | issāmi | covered | 1000 |
| issati-fut | 1st pl | issāma | covered | 1002 |
| ssati-fut | 3rd sg | essati | covered | 10103 |
| ssati-fut | 3rd pl | essanti | covered | 1009 |
| ssati-fut | 2nd sg | essasi | covered | 10102 |
| ssati-fut | 2nd pl | essatha | covered | 1008 |
| ssati-fut | 1st sg | essāmi | covered | 101010 (only as related gahessāmi; pali is gaṇhissāmi) |
| ssati-fut | 1st pl | essāma | covered | 1007 |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fut-1 | 101010 | pattern | `ssati-fut` | `issati-fut` | — | class_5/3_future.md: `Future verbs can be easily formed by inserting **-issa** between the base or root and the present tense verbal ending.` | wrong | gaṇh + issa; the -ssa rows are -e bases | approve (B1) |
| fut-2 | 1002 | eng | `we could be (will be)` | `we will be` | `мы могли бы быть (будем)` → `мы будем` | class_5/3_future.md: `The future tense in Pāḷi has the same meaning as in English – an action that will be done in the future.` | wrong | "could" is not a future meaning | approve (D6) |
| fut-3 | 1004 | eng | `he could be (will be)` | `he will be (should be)` | `он мог бы быть (будет)` → `он будет (должен быть)` | class_5/3_future.md: `“bhavissati” often expresses the idea of “should be”.` | wrong | lesson gives "should be" for bhavissati | approve (D6) |

## u_masc

Lesson files: docs/bpc/class_6/2_masc_u.md (section "Masculine Nouns Ending in -u like bhikkhu")

Rows checked: 28

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| u-masc | nom sg | u | covered | 111111 |
| u-masc | nom pl | ū / avo | covered | 11110, 1109 |
| u-masc | acc sg | uṃ | covered | 11011 |
| u-masc | acc pl | ū / avo | covered | 11110, 1109 |
| u-masc | inst sg | unā | covered | 1106 |
| u-masc | inst pl | ūhi | covered | 1105 |
| u-masc | dat sg | uno / ussa | covered | 1103, 1104 |
| u-masc | dat pl | ūnaṃ | covered | 1102 |
| u-masc | abl sg | unā / umhā / usmā | covered | 1106 (unā), 1127 (umhā; related usmā) |
| u-masc | abl pl | ūhi | covered | 1105 |
| u-masc | gen sg | uno / ussa | covered | 1103, 1104 |
| u-masc | gen pl | ūnaṃ | covered | 1102 |
| u-masc | loc sg | umhi / usmiṃ | covered | 11118 (umhi), 1108 (usmiṃ) |
| u-masc | loc pl | ūsu | covered | 1107 |
| u-masc | voc sg | u | covered | 111111 |
| u-masc | voc pl | ū / avo / ave | covered | 11110, 1109, 11112 |

### Findings

None.

No finding survived: `related` gaps on multi-slot rows follow the file convention (see Owner notes → Conventions).

## ar_masc

Lesson files: docs/bpc/class_6/2_masc_u.md (section "Masculine Nouns Ending in -u / -ar (1)" and comparison table)

Rows checked: 22

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ar-masc | nom sg | ā | covered | 1208 |
| ar-masc | nom pl | āro | covered | 12122 |
| ar-masc | acc sg | āraṃ | covered | 12123 |
| ar-masc | acc pl | āre / āro | covered | 12124 (āre), 12122 (āro) |
| ar-masc | inst sg | ārā / unā | covered | 12125 (ārā), 1204 (unā) |
| ar-masc | inst pl | ārehi | missing | |
| ar-masc | dat sg | u / uno / ussa | covered | 12126, 12127, 12128 |
| ar-masc | dat pl | ārānaṃ / ānaṃ | covered | 12129 |
| ar-masc | abl sg | ārā | covered | 12125 |
| ar-masc | abl pl | ārehi | missing | |
| ar-masc | gen sg | u / uno / ussa | covered | 12126, 12127, 12128 |
| ar-masc | gen pl | ārānaṃ / ānaṃ | covered | 12129 |
| ar-masc | loc sg | ari | covered | 1220 |
| ar-masc | loc pl | āresu | missing | |
| ar-masc | voc sg | a / ā | partly: ā covered (1208), a missing | 1208 |
| ar-masc | voc pl | āro | covered | 12122 |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ar_masc-1 | 1200 | related | `āgantarā` | `āgantārā` | — | class_6/2_masc_u.md: `\| 3.inst \| satth**ārā** / satth**unā** \| satth**ārehi** \|` | wrong | long ā: -ārā | approve (B1) |

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ar_masc-N1 | 12901 | `satthārehi` | `instr pl<br>abl pl` | `satthar` | `with teachers<br>from teachers` | (empty) | `declension` | `ar-masc` | `с учителями<br>от учителей` | class_6/2_masc_u.md: `\| 3.inst \| satth**ārā** / satth**unā** \| satth**ārehi** \|`<br>`\| 5.abl \| satth**ārā** \| satth**ārehi** \|` |  | approve (B1) |
| ar_masc-N2 | 12902 | `satthāresu` | `loc pl` | `satthar` | `amongst teachers` | (empty) | `declension` | `ar-masc` | `среди учителей` | class_6/2_masc_u.md: `\| 7.loc \| satth**ari** \| satth**āresu** \|` |  | approve (B1) |
| ar_masc-N3 | 12903 | `sattha` | `voc sg` | `satthar` | `o teacher!` | `satthā` | `declension` | `ar-masc` | `о учитель!` | class_6/2_masc_u.md: `\| 8.voc \| satth**a** / satth**ā** \| satth**āro** \|` |  | approve (B1) |

## ar2_masc

Lesson files: docs/bpc/class_6/2_masc_u.md (section "Masculine Nouns Ending in -u / -ar (2)" and comparison table)

Rows checked: 13

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ar2-masc | nom sg | ā | covered | 131313 |
| ar2-masc | nom pl | aro | covered | 13130 |
| ar2-masc | acc sg | araṃ | covered | 13013 |
| ar2-masc | acc pl | are / aro | covered | 1300 (are), 13130 (aro) |
| ar2-masc | inst sg | arā / unā | covered | 1307 (arā), 1306 (unā) |
| ar2-masc | inst pl | ūhi | missing | |
| ar2-masc | dat sg | u / uno / ussa | covered | 1303, 1304, 1305 |
| ar2-masc | dat pl | ūnaṃ | covered | 1302 |
| ar2-masc | abl sg | arā | covered | 1307 |
| ar2-masc | abl pl | ūhi | missing | |
| ar2-masc | gen sg | u / uno / ussa | covered | 1303, 1304, 1305 |
| ar2-masc | gen pl | ūnaṃ | covered | 1302 |
| ar2-masc | loc sg | ari | covered | 1309 |
| ar2-masc | loc pl | aresu / ūsu | covered | 1308 (aresu; related ūsu) |
| ar2-masc | voc sg | a / ā | covered | 13132 (a; related ā), 131313 (ā) |
| ar2-masc | voc pl | aro | covered | 13130 |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ar2_masc-N1 | 13901 | `bhātūhi` | `instr pl<br>abl pl` | `bhātar` | `with brothers<br>from brothers` | (empty) | `declension` | `ar2-masc` | `с братьями<br>от братьев` | class_6/2_masc_u.md: `\| 3.inst \| bhāt**arā** / bhāt**unā** \| bhāt**ūhi** \|`<br>`\| 5.abl \| bhāt**arā** \| bhāt**ūhi** \|` |  | approve (B1) |

## uu_masc

Lesson files: docs/bpc/class_6/3_masc_uu.md

Rows checked: 20

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ū-masc-ū-adj | nom sg | ū | covered | 141414 |
| ū-masc-ū-adj | nom pl | ū / uno / ūno | partly: ū (141414), uno (14142); ūno missing | 141414, 14142 |
| ū-masc-ū-adj | acc sg | uṃ | covered | 14014 |
| ū-masc-ū-adj | acc pl | ū / uno / ūno | partly: ū (141414), uno (14142); ūno missing | 141414, 14142 |
| ū-masc-ū-adj | inst sg | unā | covered | 1409 |
| ū-masc-ū-adj | inst pl | ūhi | covered | 14143 |
| ū-masc-ū-adj | dat sg | uno | covered | 14142 |
| ū-masc-ū-adj | dat pl | ūnaṃ | covered | 14147 |
| ū-masc-ū-adj | abl sg | unā | covered | 1409 |
| ū-masc-ū-adj | abl pl | ūhi | covered | 14143 |
| ū-masc-ū-adj | gen sg | uno / ussa | covered | 14142 (uno), 14148 (ussa) |
| ū-masc-ū-adj | gen pl | ūnaṃ | covered | 14147 |
| ū-masc-ū-adj | loc sg | umhi / usmiṃ | covered | 14140 (umhi), 1403 (usmiṃ) |
| ū-masc-ū-adj | loc pl | ūsu | covered | 14149 |
| ū-masc-ū-adj | voc sg | ū | covered | 141414 |
| ū-masc-ū-adj | voc pl | ū / uno | covered | 141414, 14142 |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| uu_masc-N1 | 14901 | `viññūno` | `nom pl<br>acc pl` | `viññū` | `sages` | `viññū<br>viññuno` | `declension` | `ū-masc-ū-adj` | `мудрецы` | class_6/3_masc_uu.md: `\| 1.nom \| vid**ū** \| vid**ū** / vid**uno** / vid**ūno** \|` |  | approve (B1) |

## ant

Lesson files: docs/bpc/class_6/4_subst.md (section "Declension of -ant masc")

Rows checked: 38

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ant-masc-ant-adj | nom sg | ā / anto | covered | 1532 (ā), 1529 (anto) |
| ant-masc-ant-adj | nom pl | anto / antā | covered | 1529 (anto), 1527 (antā) |
| ant-masc-ant-adj | acc sg | antaṃ | covered | 15015 |
| ant-masc-ant-adj | acc pl | ante | covered | 1525 |
| ant-masc-ant-adj | inst sg | atā | covered | 15159 |
| ant-masc-ant-adj | inst pl | antehi | covered | 15155 |
| ant-masc-ant-adj | dat sg | ato / antassa | covered | 1509 |
| ant-masc-ant-adj | dat pl | ataṃ / antānaṃ | covered | 1504, 1505 |
| ant-masc-ant-adj | abl sg | atā | covered | 15159 |
| ant-masc-ant-adj | abl sg | antamhā | missing | |
| ant-masc-ant-adj | abl sg | antasmā | missing | |
| ant-masc-ant-adj | abl pl | antehi | covered | 15155 |
| ant-masc-ant-adj | gen sg | ato / antassa | covered | 1509 |
| ant-masc-ant-adj | gen pl | ataṃ / antānaṃ | covered | 1504, 1505 |
| ant-masc-ant-adj | loc sg | ati / ante / antamhi / antasmiṃ | covered | 1523 (ati; related ante, antasmiṃ, antamhi), 1525 (ante) |
| ant-masc-ant-adj | loc pl | antesu | covered | 15215 |
| ant-masc-ant-adj | voc sg | aṃ / a / ā | covered | 1537 (a; related ā, aṃ), 1532 (ā) |
| ant-masc-ant-adj | voc pl | anto / antā | covered | 1529 (anto), 1527 (antā) |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ant-N1 | 15901 | `bhagavantamhā` | `abl sg` | `bhagavant` | `from Blessed One` | `bhagavatā<br>bhagavantasmā` | `declension` | `ant-masc-ant-adj` | `от Благословенного` | class_6/4_subst.md: `\| 5.abl \| bhagav**atā** / bhagav**antamhā** / bhagav**antasmā** \| bhagav**antehi** \|` | covers -antamhā and -antasmā | approve (B1) |

## adv_time

Lesson files: docs/bpc/class_6/6_adv_time.md

Rows checked: 19

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ind | pubbe | pubbe | covered | 1600 |
| ind | āyatiṃ | āyatiṃ | covered | 16016 |
| ind | dāni | dāni | covered | 1602 |
| ind | idāni | idāni | covered | 16160 |
| ind | yadā | yadā | covered | 1603 |
| ind | pacchā | pacchā | covered | 1605 |
| ind | ajja | ajja | covered | 1606 |
| ind | tadā | tadā | covered | 1607 |
| ind | sadā | sadā | covered | 1608 |
| ind | sāyaṃ | sāyaṃ | covered | 1609 |
| ind | kadā | kadā | covered | 161616 |
| ind | pāto | pāto | covered | 16162 |
| ind | ekadā | ekadā | covered | 16163 |
| ind | suve | suve | covered | 16164 |
| ind | purā | purā | covered | 16165 |
| ind | atippago | atippago | covered | 16166 |
| ind | aciraṃ | aciraṃ | covered | 16167 |
| ind | ciraṃ | ciraṃ | missing | |
| ind | atisāyaṃ | atisāyaṃ | covered | 16168 |
| ind | kālena | kālena | covered | 1604 |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| adv_time-1 | 16168 | of | `ati + sāya␠` | `ati + sāya` | — | class_6/6_adv_time.md: `\| atisāyaṃ \| too late (in the day); too late at night \|` | data defect | trailing space | approve (B1) |

Dropped: "missing `ciraṃ`". It is row 2136 in `adv.tsv` (subdeck 13); placement only (Owner notes → Placement).

## aa_fem

Lesson files: /Users/deva/Documents/dpd-pali-courses/docs/bpc/class_7/2_fem_aa.md

Rows checked: 26

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ā-fem | nom sg | -ā | covered | 23023 |
| ā-fem | nom pl | -ā / -āyo | covered | 23023 (ā), 2304 (āyo) |
| ā-fem | acc sg | -aṃ | covered | 2320 |
| ā-fem | acc pl | -ā / -āyo | covered | 23023, 2304 |
| ā-fem | inst sg | -āya | covered | 2302 |
| ā-fem | inst pl | -āhi | covered | 2322 |
| ā-fem | dat sg | -āya | covered | 2302 |
| ā-fem | dat pl | -ānaṃ | covered | 2323 |
| ā-fem | abl sg | -āya | covered | 2302 |
| ā-fem | abl pl | -āhi | covered | 2322 |
| ā-fem | gen sg | -āya | covered | 2302 |
| ā-fem | gen pl | -ānaṃ | covered | 2323 |
| ā-fem | loc sg | -āya / -āyaṃ | covered | 2302 (āya), 2303 (āyaṃ) |
| ā-fem | loc pl | -āsu | covered | 2324 |
| ā-fem | voc sg | -e | covered | 23232 |
| ā-fem | voc pl | -ā / -āyo | covered | 23023, 2304 |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aa_fem-1 | 2306 | related | (empty) | `devatāyo` | — | class_7/2_fem_aa.md: `\| 1.nom \| vedan**ā** \| vedan**ā** / vedan**āyo** \|` | missing | pair: 2307 `devatāyo` lists `devatā` | approve (B1) |

## opt

Lesson files: /Users/deva/Documents/dpd-pali-courses/docs/bpc/class_7/3_opt.md

Rows checked: 22

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| eyya-opt | 3rd sg | -eyya / -e | covered | 24249 (eyya), 24243 (e) |
| eyya-opt | 3rd pl | -eyyuṃ | covered | 24246 |
| eyya-opt | 2nd sg | -eyyāsi / -e | covered | 24240 (eyyāsi), 24243 (e) |
| eyya-opt | 2nd pl | -eyyātha | covered | 2406 |
| eyya-opt | 1st sg | -eyyāmi / -e | covered | 2403 (eyyāmi), 24243 (e) |
| eyya-opt | 1st pl | -eyyāma | covered | 2400 |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| opt-1 | 2404 | of | `karoti⏎` | `karoti` | — | class_7/3_opt.md: `\| 1st \| gacche**yyāmi** / gacche \| gacche**yyāma** \|` | data defect | newline inside the cell | approve (B1) |
| opt-2 | 24246 | gramma | `opt 3rd pl⇥` | `opt 3rd pl` | — | class_7/3_opt.md: `\| 3rd \| gacch**eyya** / gacche \| gacch**eyyuṃ** \|` | data defect | tab inside the cell | approve (B1) |
| opt-3 | 24247 | gramma | `opt 3rd pl⇥` | `opt 3rd pl` | — | class_7/3_opt.md: `\| 3rd \| gacch**eyya** / gacche \| gacch**eyyuṃ** \|` | data defect | tab inside the cell | approve (B1) |
| opt-4 | 24248 | gramma | `opt 3rd pl⇥` | `opt 3rd pl` | — | class_7/3_opt.md: `\| 3rd \| gacch**eyya** / gacche \| gacch**eyyuṃ** \|` | data defect | tab inside the cell | approve (B1) |

## opt_be

Lesson files: /Users/deva/Documents/dpd-pali-courses/docs/bpc/class_7/3_opt.md (section "Optative of √as")

Rows checked: 9

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ssa-opt / siyā-opt | 3rd sg | assa / siyā | covered | 2503, 2504 |
| ssa-opt / siyā-opt | 3rd pl | assu / siyaṃsu / siyuṃ | covered | 2506, 2508, 2507 |
| ssa-opt / siyā-opt | 2nd sg | assa / siyā | covered | 2503, 2504 |
| ssa-opt | 2nd pl | assatha / - | covered | 2505 |
| ssa-opt / siyā-opt | 1st sg | assaṃ / siyaṃ | covered | 25025, 2502 |
| ssa-opt | 1st pl | assāma / - | covered | 2500 |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| opt_be-1 | 2508 | gramma | `opt 3rd pl⇥` | `opt 3rd pl` | — | class_7/3_opt.md: `\| 3rd \| **assa** / **siyā** \| he could be \| **assu** / **siyaṃsu** / **siyuṃ** \| they could be \|` | data defect | tab inside the cell | approve (B1) |

## abs

Lesson files: /Users/deva/Documents/dpd-pali-courses/docs/bpc/class_8/2_abs_ger.md

Rows checked: 14

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ind (abs) | 1. tvā to root | -tvā (gantvā, katvā, sutvā) | covered | 19190 |
| ind (abs) | 2. itvā to root | -itvā (carituṃ type: taritvā, labhitvā) | covered | 1907 |
| ind (abs) | 3. tvā to base (-e) | -etvā | covered | 19192 |
| ind (abs) | 4. itvā to base | -itvā (bhuñjitvā, passitvā) | covered | 1900 |
| ind (abs) | 7. -tvāna | -tvāna (disvāna) | covered | 1909 |
| ind (abs) | 7. -tūna | -tūna (akātūna) | missing | new |
| ind (abs) | 7. -(i)yāna | -(i)yāna (ovariyāna) | missing | new |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| abs-N1 | 19901 | `akātūna` | `abs` | `karoti` | `having not done` | (empty) | `grammar` | `ind` | `не сделав` | class_8/2_abs_ger.md: `Examples: **disvāna; vatvāna; sutvāna; ovariyāna; akātūna**` | -tūna; DPD `abs`; the lesson's own (rare) example | reject (D8: owner removes the rare words) |

## ger

Lesson files: /Users/deva/Documents/dpd-pali-courses/docs/bpc/class_8/2_abs_ger.md

Rows checked: 21

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ind (ger) | 5. -ya (plain) | aññāya, ādāya, pahāya | covered | 1802 |
| ind (ger) | 5. -ya > -mma | āgamma, atikamma | covered | 181818 |
| ind (ger) | 5. -ya > -cca | vivicca | covered | 1809 |
| ind (ger) | 5. -ya > -jja | nisajja | covered | 1800 |
| ind (ger) | 5. -ya > -yha | abhiruyha | missing | new |
| ind (ger) | 6. -tya > -cca | abhisamecca, paṭicca, samecca, anuvicca | covered | 18018 |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ger-N1 | 18901 | `ovariyāna` | `ger` | `ovarati` | `obstructing; blocking` | (empty) | `grammar` | `ind` | `препятствуя; заграждая` | class_8/2_abs_ger.md: `Examples: **disvāna; vatvāna; sutvāna; ovariyāna; akātūna**` | -(i)yāna; in `ger`, not `abs`: DPD `ger of ava √var` | reject (D8: owner removes the rare words) |
| ger-N2 | 18902 | `abhiruyha` | `ger` | `abhiruhati` | `having climbed` | (empty) | `grammar` | `ind` | `взобравшись` | class_8/2_abs_ger.md: `\| √ruh \| to ascend \| abhi + √ruh + ya \| abhiru**yha** \| having climbed \|` | -ya > -yha; DPD `ger of abhiruhati` | approve (B1) |

## adv_place

Lesson files: /Users/deva/Documents/dpd-pali-courses/docs/bpc/class_8/4_adv_place.md

Rows checked: 20

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ind | -ttha: tattha (tatra) | ta + ttha | covered | 17017, 1702 |
| ind | -ttha: ettha | ima + ttha | covered | 1703 |
| ind | -ttha: yattha (yatra) | ya + ttha | covered (yattha 1705); yatra missing | 1705 / new |
| ind | -ttha: kattha | ka + ttha | covered | 17173 |
| ind | -ttha: sabbattha | sabba + ttha | covered | 1709 |
| ind | -ttha: ekattha | eka + ttha | missing | new |
| ind | -ttha: aññattha | añña + ttha | covered | 17179 |
| ind | -to: kuto | ka + to | covered | 1708 |
| ind | -to: tato | ta + to | covered | 1704 |
| ind | -to: ekato | eka + to | covered | 17174 |
| ind | -to: parito | pari + to | covered | 17178 |
| ind | -to: purato | pura + to | covered | 171717 |
| ind | -to: samantato | samanta + to | covered | 17175 |
| ind | -hiṃ: kuhiṃ | ka + hiṃ | missing here (exists in adv_interr.tsv as 22220) | new |
| ind | -hiṃ: tahiṃ | ta + hiṃ | covered | 17176 |
| ind | -hiṃ: yahiṃ | ya + hiṃ | covered | 17177 |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| adv_place-1 | 17179 | of | `aññā + ttha` | `añña + ttha` | — | class_8/4_adv_place.md: `\| añña \| another \| + ttha \| aññattha \| somewhere else \|` | wrong | stem añña | approve (B1) |
| adv_place-2 | 1705 | related | `yahiṃ` | `yatra<br>yahiṃ` | — | class_8/4_adv_place.md: `\| ya \| whatever \| + ttha \| yattha (yatra) \| wherever \|` | missing | lesson alternate yatra | approve (B1) |

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| adv_place-N1 | 17901 | `ekattha` | `ind, adv of place` | `eka + ttha` | `in one place` | (empty) | `grammar` | `ind` | `в одном месте` | class_8/4_adv_place.md: `\| eka \| one \| + ttha \| ekattha \| in one place \|` |  | approve (B1) |

## i_fem

Lesson files: /Users/deva/Documents/dpd-pali-courses/docs/bpc/class_8/3_fem.md

Rows checked: 27

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| i-fem | nom sg | -i | covered | 2600 |
| i-fem | nom pl | -ī / -iyo | covered | 2602 (iyo), 2607 (ī) |
| i-fem | acc sg | -iṃ | covered | 26026 |
| i-fem | acc pl | -ī / -iyo | covered | 2602, 2607 |
| i-fem | inst sg | -iyā | covered | 2603 |
| i-fem | inst pl | -īhi | covered | 2604 |
| i-fem | dat sg | -iyā | covered | 2603 |
| i-fem | dat pl | -īnaṃ | covered | 26263 |
| i-fem | abl sg | -iyā | covered | 2603 |
| i-fem | abl pl | -īhi | covered | 2604 |
| i-fem | gen sg | -iyā | covered | 2603 |
| i-fem | gen pl | -īnaṃ | covered | 26263 |
| i-fem | loc sg | -iyā / -iyaṃ | covered | 2603 (iyā), 2625 (iyaṃ) |
| i-fem | loc pl | -isu / -īsu | covered | 26269 (īsu; isu in related), 2626 |
| i-fem | voc sg | -i | covered | 2600 |
| i-fem | voc pl | -ī / -iyo | covered | 2602, 2607 |
| ī-fem | nom sg | -ī | covered | 2605 |
| ī-fem | nom pl | -ī / -iyo | covered (ī only) | 2605; -iyo alternate not in related |
| ī-fem | acc sg | -iṃ | covered by i-fem endings only (no ī-fem row) | 26026 |
| ī-fem | acc pl | -ī / -iyo | covered | 2605 |
| ī-fem | inst/dat/abl/gen sg | -iyā | covered by i-fem endings only (no ī-fem row) | 2603 |
| ī-fem | inst/abl pl | -īhi | covered by i-fem endings only (no ī-fem row) | 2604 |
| ī-fem | dat/gen pl | -īnaṃ | covered by i-fem endings only (no ī-fem row) | 26263 |
| ī-fem | loc sg | -iyā / -iyaṃ | covered by i-fem endings only (no ī-fem row) | 2603, 2625 |
| ī-fem | loc pl | -isu / -īsu | covered by i-fem endings only (no ī-fem row) | 26269 |
| ī-fem | voc sg | -i / -ī | covered (ī only); -i alternate missing | 2605 |
| ī-fem | voc pl | -ī / -iyo | covered | 2605 |

### Findings

None.

No finding kept: the 3 proposed `related` additions (2605, 26266, 26267) were dropped under the `related` rule (Owner notes → Conventions).

## u_fem

Lesson files: /Users/deva/Documents/dpd-pali-courses/docs/bpc/class_8/3_fem.md

Rows checked: 12

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| u-fem | nom sg | -u | covered | 2700 |
| u-fem | nom pl | -ū / -uyo | covered | 2703, 27027 |
| u-fem | acc sg | -uṃ | covered | 2702 |
| u-fem | acc pl | -ū / -uyo | covered | 2703, 27027 |
| u-fem | inst sg | -uyā | covered | 2704 |
| u-fem | inst pl | -ūhi | covered | 2705 |
| u-fem | dat sg | -uyā | covered | 2704 |
| u-fem | dat pl | -ūnaṃ | covered | 2706 |
| u-fem | abl sg | -uyā | covered | 2704 |
| u-fem | abl pl | -ūhi | covered | 2705 |
| u-fem | gen sg | -uyā | covered | 2704 |
| u-fem | gen pl | -ūnaṃ | covered | 2706 |
| u-fem | loc sg | -uyā / -uyaṃ | -uyā covered; -uyaṃ missing | 2704 / new |
| u-fem | loc pl | -usu / -ūsu | covered | 2707 (ūsu; usu in related) |
| u-fem | voc sg | -u | covered | 2700 |
| u-fem | voc pl | -ū / -uyo | covered | 2703, 27027 |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u_fem-N1 | 27901 | `dhātuyaṃ` | `loc sg` | `dhātu` | `in element` | `dhātuyā` | `declension` | `u-fem` | `в элементе` | class_8/3_fem.md: `\| 7.loc \| yāg**uyā** / yāg**uyaṃ** \| yāg**usu** / yāg**ūsu** \|` |  | approve (B1) |

## ar_fem

Lesson files: /Users/deva/Documents/dpd-pali-courses/docs/bpc/class_8/3_fem.md

Rows checked: 12

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ar-fem | nom sg | -ā | covered | 2800, 2807 |
| ar-fem | nom pl | -aro | covered | 2806, 2809 |
| ar-fem | acc sg | -araṃ | covered | 28028, 2808 |
| ar-fem | acc pl | -aro | covered | 2806, 2809 |
| ar-fem | inst sg | -arā / -uyā | covered | 2803, 2805 |
| ar-fem | inst pl | -ūhi / -arehi | missing | new |
| ar-fem | dat sg | -uyā / -u | covered | 2805, 2802 |
| ar-fem | dat pl | -arānaṃ / -ānaṃ / -ūnaṃ | missing | new |
| ar-fem | abl sg | -arā / -uyā | covered | 2803, 2805 |
| ar-fem | abl pl | -ūhi / -arehi | missing | new |
| ar-fem | gen sg | -uyā / -u | covered | 2805, 2802 |
| ar-fem | gen pl | -arānaṃ / -ānaṃ / -ūnaṃ | missing | new |
| ar-fem | loc sg | -ari / -uyā | covered | 2804, 2805 |
| ar-fem | loc pl | -aresu | missing | new |
| ar-fem | voc sg | -a / -ā | -ā covered; -a missing | 2800 / new |
| ar-fem | voc pl | -ā / -aro | covered | 2800 (ā), 2806 (aro) |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ar_fem-N1 | 28901 | `mātūhi` | `instr pl<br>abl pl` | `mātar` | `with mothers<br>from mothers` | `mātarehi` | `declension` | `ar-fem` | `с матерями<br>от матерей` | class_8/3_fem.md: `\| 3.inst \| māt**arā** / māt**uyā** \| māt**ūhi** / māt**arehi** \|` |  | approve (B1) |
| ar_fem-N2 | 28902 | `mātūnaṃ` | `dat pl<br>gen pl` | `mātar` | `for mothers<br>of mothers` | `mātarānaṃ<br>mātānaṃ` | `declension` | `ar-fem` | `для матерей<br>матерей` | class_8/3_fem.md: `\| 4.dat \| māt**uyā** / māt**u** \| māt**arānaṃ** / māt**ānaṃ** / māt**ūnaṃ** \|` |  | approve (B1) |
| ar_fem-N3 | 28903 | `mātaresu` | `loc pl` | `mātar` | `amongst mothers` | (empty) | `declension` | `ar-fem` | `среди матерей` | class_8/3_fem.md: `\| 7.loc \| māt**ari** / māt**uyā** \| māt**aresu** \|` |  | approve (B1) |
| ar_fem-N4 | 28904 | `māta` | `voc sg` | `mātar` | `o mother!` | `mātā` | `declension` | `ar-fem` | `о мать!` | class_8/3_fem.md: `\| 8.voc \| māt**a** / māt**ā** \| māt**ā** / māt**aro** \|` |  | approve (B1) |

## inf

Lesson files: /Users/deva/Documents/dpd-pali-courses/docs/bpc/class_9/3_inf.md

Rows checked: 14

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ind (inf) | 1. root + -tuṃ | dātuṃ, gantuṃ, kātuṃ | covered | 2009, 2006, 2000 |
| ind (inf) | 2. root + -ituṃ | carituṃ | covered | 2003 |
| ind (inf) | 3. base + -ituṃ | bhuñjituṃ, passituṃ | covered | 202020 |
| ind (inf) | 4. base in -e + -tuṃ | desetuṃ | covered | 2007 |

### Findings

None.

## a_nt

Lesson files: /Users/deva/Documents/dpd-pali-courses/docs/bpc/class_9/2_nt.md

Rows checked: 38

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| a-nt | nom sg | -aṃ | covered | 2906 |
| a-nt | nom pl | -ā / -āni | covered | 29029 (ā), 2907 (āni) |
| a-nt | acc sg | -aṃ | covered | 2906 |
| a-nt | acc pl | -e / -āni | covered | 2908 (e), 2907 (āni) |
| a-nt | inst sg | -ena | covered | 2909 |
| a-nt | inst pl | -ehi | covered | 29229 |
| a-nt | dat sg | -āya / -assa | covered | 29296 (āya), 29290 (assa) |
| a-nt | dat pl | -ānaṃ | covered | 2923 |
| a-nt | abl sg | -ā / -amhā / -asmā | covered | 29029 (ā), 2924 (amhā), 2925 (asmā) |
| a-nt | abl pl | -ehi | covered | 29229 |
| a-nt | gen sg | -assa | covered | 29290 |
| a-nt | gen pl | -ānaṃ | covered | 2923 |
| a-nt | loc sg | -e / -amhi / -asmiṃ | covered | 2908 (e), 292929 (amhi), 29292 (asmiṃ) |
| a-nt | loc pl | -esu | covered | 2905 |
| a-nt | voc sg | -a / -ā | -ā covered; -a missing | 29029 / new |
| a-nt | voc pl | -ā / -āni | -āni covered; -ā not listed as a reading | 2907 / see Findings |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| a_nt-1 | 29029 | gramma | `nom pl<br>abl sg<br>voc sg` | `nom pl<br>abl sg<br>voc sg & pl` | — | class_9/2_nt.md: `\| 8.voc \| citt**a** / citt**ā** \| citt**ā** / citt**āni** \|` | missing | **depends on owner note 1**; style as a_masc 305 | approve (D1 A) |
| a_nt-2 | 29294 | gramma | `nom pl<br>abl sg<br>voc sg` | `nom pl<br>abl sg<br>voc sg & pl` | — | class_9/2_nt.md: `\| 8.voc \| citt**a** / citt**ā** \| citt**ā** / citt**āni** \|` | missing | **depends on owner note 1**; style as a_masc 305 | approve (D1 A) |
| a_nt-3 | 29299 | gramma | `nom pl<br>abl sg<br>voc sg` | `nom pl<br>abl sg<br>voc sg & pl` | — | class_9/2_nt.md: `\| 8.voc \| citt**a** / citt**ā** \| citt**ā** / citt**āni** \|` | missing | **depends on owner note 1**; style as a_masc 305 | approve (D1 A) |
| a_nt-4 | 29029 | eng | `chairs<br>from chair<br>o chair!` | `chairs<br>from chair<br>o chair(s)!` | `стулья<br>из стула<br>о стул!` → `стулья<br>из стула<br>о стул(ья)!` | class_9/2_nt.md: `\| 8.voc \| citt**a** / citt**ā** \| citt**ā** / citt**āni** \|` | missing | goes with the gramma change | approve (D1 A) |
| a_nt-5 | 29294 | eng | `deaths<br>from death<br>o death!` | `deaths<br>from death<br>o death(s)!` | `смерти<br>от смерти<br>о смерть!` → `смерти<br>от смерти<br>о смерть(и)!` | class_9/2_nt.md: `\| 8.voc \| citt**a** / citt**ā** \| citt**ā** / citt**āni** \|` | missing | same | approve (D1 A) |
| a_nt-6 | 29299 | eng | `forms<br>from form<br>o form!` | `forms<br>from form<br>o form(s)!` | `формы<br>из формы<br>о форма!` → `формы<br>из формы<br>о форма(ы)!` | class_9/2_nt.md: `\| 8.voc \| citt**a** / citt**ā** \| citt**ā** / citt**āni** \|` | missing | same | approve (D1 A) |

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| a_nt-N1 | 29901 | `āsana` | `voc sg` | `āsana` | `o chair!` | `āsanā` | `declension` | `a-nt` | `о стул!` | class_9/2_nt.md: `\| 8.voc \| citt**a** / citt**ā** \| citt**ā** / citt**āni** \|` |  | approve (B1) |

## i_nt

Lesson files: /Users/deva/Documents/dpd-pali-courses/docs/bpc/class_9/2_nt.md

Rows checked: 21

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| i-nt | nom sg | -i | covered | 3006 |
| i-nt | nom pl | -ī / -īni | covered | 3004, 3005 |
| i-nt | acc sg | -iṃ | covered | 3002 |
| i-nt | acc pl | -ī / -īni | covered | 3004, 3005 |
| i-nt | inst sg | -inā | covered | 30300 |
| i-nt | inst pl | -īhi | covered | 3003 |
| i-nt | dat sg | -ino / -issa | covered | 30305 (issa; ino in related) |
| i-nt | dat pl | -īnaṃ | covered | 3007 |
| i-nt | abl sg | -inā / -imhā / -ismā | covered | 30300 (inā), 30030 (imhā; ismā in related) |
| i-nt | abl pl | -īhi | covered | 3003 |
| i-nt | gen sg | -ino / -issa | covered | 30305 |
| i-nt | gen pl | -īnaṃ | covered | 3007 |
| i-nt | loc sg | -ini / -imhi / -ismiṃ | covered | 30309 (imhi; ini, ismiṃ in related), 3020 (ismiṃ; imhi, ini in related) |
| i-nt | loc pl | -isu / -īsu | covered | 3000 (īsu; isu in related) |
| i-nt | voc sg | -i | covered | 3006 |
| i-nt | voc pl | -ī / -īni | covered | 3004, 3005 |

### Findings

None.

## u_nt

Lesson files: /Users/deva/Documents/dpd-pali-courses/docs/bpc/class_9/2_nt.md

Rows checked: 29

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| u-nt | nom sg | -u / -uṃ | covered | 3126 (u), 3123 (uṃ) |
| u-nt | nom pl | -ū / -ūni | covered | 31231 (ū), 3122 (ūni) |
| u-nt | acc sg | -uṃ | covered | 3123 |
| u-nt | acc pl | -ū / -ūni | covered | 31231, 3122 |
| u-nt | inst sg | -unā | covered | 313131 |
| u-nt | inst pl | -ūhi | covered | 3108 |
| u-nt | dat sg | -uno / -ussa | covered | 3105, 3106 |
| u-nt | dat pl | -ūnaṃ | covered | 3103 |
| u-nt | abl sg | -unā / -umhā / -usmā | covered | 313131 (unā), 31031 (usmā; unā, umhā in related) |
| u-nt | abl pl | -ūhi | covered | 3108 |
| u-nt | gen sg | -uno / -ussa | covered | 3105, 3106 |
| u-nt | gen pl | -ūnaṃ | covered | 3103 |
| u-nt | loc sg | -umhi / -usmiṃ | covered | 31315 (umhi), 31314 (usmiṃ) |
| u-nt | loc pl | -ūsu | missing | new |
| u-nt | voc sg | -u | covered | 3126 |
| u-nt | voc pl | -ū / -ūni | covered | 31231, 3122 |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u_nt-N1 | 31901 | `cakkhūsu` | `loc pl` | `cakkhu` | `amongst eyes` | (empty) | `declension` | `u-nt` | `среди глаз` | class_9/2_nt.md: `\| 7.loc \| āy**umhi** / āy**usmiṃ** \| āy**ūsu** \|` |  | approve (B1) |

## adv_interr

Lesson files: /Users/deva/Documents/dpd-pali-courses/docs/bpc/class_9/6_adv_inter.md

Rows checked: 14

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ind | api | api | covered | 2200 |
| ind | api nu | api nu | covered | 2204 |
| ind | nu | nu | covered | 2202 |
| ind | kahaṃ | kahaṃ | covered | 2209 |
| ind | katama | katama | missing | new |
| ind | kasmā | kasmā | covered | 2207 |
| ind | kathaṃ | kathaṃ | covered | 22022 |
| ind | kiṃ | kiṃ | missing | new |
| ind | kiñca | kiñca (kiṃ + ca) | missing | new |
| ind | kinti | kinti | covered | 2206 |
| ind | kīva | kīva | covered | 22222 |
| ind | kuhiṃ | kuhiṃ | covered | 22220 |
| ind | kuvaṃ | kuvaṃ | covered | 22223 |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| adv_interr-N1 | 22901 | `kiṃ` | `ind, interr adv` | `ka` | `what? which? why?` | (empty) | `grammar` | `ind` | `что? какой? почему?` | class_9/6_adv_inter.md: `\| kiṃ \| what? which? why? \|` |  | approve (B1) |
| adv_interr-N2 | 22902 | `kiñca` | `ind, interr adv` | `kiṃ + ca` | `and what? but why?` | (empty) | `grammar` | `ind` | `и что? но почему?` | class_9/6_adv_inter.md: `\| kiñca (kiṃ + ca) \| and what? but why? etc \|` |  | approve (B1) |
| adv_interr-N3 | 22903 | `katama` | `pron, interr` | `ka + tama` | `what?; which?` | (empty) | `grammar` | `ind` | `что?; который?` | class_9/6_adv_inter.md: `\| katama \| what?; which? \|` | `gramma` follows DPD (`pron, interr, from ka`) | reject (D9: owner: remove) |

## ta_pron

Lesson files: docs/bpc/class_10/3_pron.md

Rows checked: 27

### Coverage

Status is computed as if the `wrong` findings below were applied; `*` after a row id marks a slot that is covered only after that fix.

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ta-pron | masc nom sg | so | covered | 3200 |
| ta-pron | masc nom pl | te | covered | 32232 |
| ta-pron | masc acc sg | taṃ | covered | 3206 |
| ta-pron | masc acc pl | te | covered | 32232 |
| ta-pron | masc inst sg | tena | covered | 3223 |
| ta-pron | masc inst pl | tehi | covered | 3222 |
| ta-pron | masc dat sg | tassa | covered | 32324 |
| ta-pron | masc dat pl | tesaṃ | covered | 3224 |
| ta-pron | masc abl sg | tamhā / tasmā | covered | 3207 |
| ta-pron | masc abl pl | tehi | covered | 3222 |
| ta-pron | masc gen sg | tassa | covered | 32324 |
| ta-pron | masc gen pl | tesaṃ | covered | 3224 |
| ta-pron | masc loc sg | tamhi / tasmiṃ | covered | 3208 |
| ta-pron | masc loc pl | tesu | covered | 3225 |
| ta-pron | fem nom sg | sā | covered | 32032 |
| ta-pron | fem nom pl | tā / tāyo | covered | 3203 |
| ta-pron | fem acc sg | taṃ | covered | 3206 |
| ta-pron | fem acc pl | tā / tāyo | covered | 3203 |
| ta-pron | fem inst sg | tāya | covered | 32328 |
| ta-pron | fem inst pl | tāhi | covered | 3205 |
| ta-pron | fem dat sg | tassā | covered | 32325 |
| ta-pron | fem dat pl | tāsaṃ / tāsānaṃ | covered | 32320, 32320* |
| ta-pron | fem abl sg | tāya | covered | 32328 |
| ta-pron | fem abl pl | tāhi | covered | 3205 |
| ta-pron | fem gen sg | tassā | covered | 32325 |
| ta-pron | fem gen pl | tāsaṃ / tāsānaṃ | covered | 32320, 32320* |
| ta-pron | fem loc sg | tissaṃ / tassaṃ / tāyaṃ | covered | 32326 |
| ta-pron | fem loc pl | tāsu | covered | 32327 |
| ta-pron | nt nom sg | taṃ / tad | covered | 3206, 3204 |
| ta-pron | nt nom pl | te / tāni | covered | 32232, 3209 |
| ta-pron | nt acc sg | taṃ / tad | covered | 3206, 3204 |
| ta-pron | nt acc pl | te / tāni | covered | 32232, 3209 |
| ta-pron | nt inst sg | tena | covered | 3223 |
| ta-pron | nt inst pl | tehi | covered | 3222 |
| ta-pron | nt dat sg | tassa | covered | 32324 |
| ta-pron | nt dat pl | tesaṃ / tesānaṃ | covered | 3224 |
| ta-pron | nt abl sg | tamhā / tasmā | covered | 3207 |
| ta-pron | nt abl pl | tehi | covered | 3222 |
| ta-pron | nt gen sg | tassa | covered | 32324 |
| ta-pron | nt gen pl | tesaṃ / tesānaṃ | covered | 3224 |
| ta-pron | nt loc sg | tamhi / tasmiṃ | covered | 3208 |
| ta-pron | nt loc pl | tesu | covered | 3225 |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ta_pron-1 | 32320 | related | `tasānaṃ` | `tāsānaṃ` | — | class_10/3_pron.md: `4.dat \| t**assā** \| t**āsaṃ** / t**āsānaṃ**` | wrong | long ā | approve (B1) |
| ta_pron-2 | 323232 | pali | `tasānaṃ` | `tāsānaṃ` | — | class_10/3_pron.md: `4.dat \| t**assā** \| t**āsaṃ** / t**āsānaṃ**` | wrong | long ā | approve (B1) |

## ima_pron

Lesson files: docs/bpc/class_10/3_pron.md

Rows checked: 25

### Coverage

Status is computed as if the `wrong` findings below were applied; `*` after a row id marks a slot that is covered only after that fix.

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ima-pron | masc nom sg | ayaṃ | covered | 33903 |
| ima-pron | masc nom pl | ime | covered | 33338 |
| ima-pron | masc acc sg | imaṃ | covered | 33907 |
| ima-pron | masc acc pl | ime | covered | 33338 |
| ima-pron | masc inst sg | iminā | covered | 3322 |
| ima-pron | masc inst pl | imehi | covered | 33339 |
| ima-pron | masc dat sg | assa / imassa | covered | 33033 |
| ima-pron | masc dat pl | imesaṃ | covered | 3320 |
| ima-pron | masc abl sg | asmā / imamhā / imasmā | covered | 33908 |
| ima-pron | masc abl pl | imehi | covered | 33339 |
| ima-pron | masc gen sg | assa / imassa | covered | 33033 |
| ima-pron | masc gen pl | imesaṃ | covered | 3320 |
| ima-pron | masc loc sg | asmiṃ / imamhi / imasmiṃ | covered | 3300 |
| ima-pron | masc loc pl | imesu | covered | 33233 |
| ima-pron | fem nom sg | ayaṃ | covered | 33903 |
| ima-pron | fem nom pl | imā / imāyo | covered | 33905 |
| ima-pron | fem acc sg | imaṃ | covered | 33907 |
| ima-pron | fem acc pl | imā / imāyo | covered | 33905 |
| ima-pron | fem inst sg | imāya | covered | 33336 |
| ima-pron | fem inst pl | imāhi | covered | 33906 |
| ima-pron | fem dat sg | assā / imissā / imāya | covered | 33902 |
| ima-pron | fem dat pl | imāsaṃ | covered | 333333 |
| ima-pron | fem abl sg | imāya | covered | 33336 |
| ima-pron | fem abl pl | imāhi | covered | 33906 |
| ima-pron | fem gen sg | assā / imissā / imāya | covered | 33902 |
| ima-pron | fem gen pl | imāsaṃ | covered | 333333 |
| ima-pron | fem loc sg | imissaṃ / imāyaṃ | covered | 3324 |
| ima-pron | fem loc pl | imāsu | covered | 33335 |
| ima-pron | nt nom sg | idaṃ / imaṃ | covered | 33904, 33907 |
| ima-pron | nt nom pl | ime / imāni | covered | 33338, 33330 |
| ima-pron | nt acc sg | idaṃ / imaṃ | covered | 33904, 33907 |
| ima-pron | nt acc pl | ime / imāni | covered | 33338, 33330 |
| ima-pron | nt inst sg | iminā | covered | 3322 |
| ima-pron | nt inst pl | imehi | covered | 33339 |
| ima-pron | nt dat sg | assa / imassa | covered | 33033 |
| ima-pron | nt dat pl | imesaṃ | covered | 3320 |
| ima-pron | nt abl sg | asmā / imamhā / imasmā | covered | 33908 |
| ima-pron | nt abl pl | imehi | covered | 33339 |
| ima-pron | nt gen sg | assa / imassa | covered | 33033 |
| ima-pron | nt gen pl | imesaṃ | covered | 3320 |
| ima-pron | nt loc sg | asmiṃ / imamhi / imasmiṃ | covered | 3300 |
| ima-pron | nt loc pl | imesu | covered | 33233 |

### Findings

None.

## a_pron

Lesson files: docs/bpc/class_10/3_pron.md

Rows checked: 21

### Coverage

Status is computed as if the `wrong` findings below were applied; `*` after a row id marks a slot that is covered only after that fix.

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| a-pron | masc nom sg | yo | covered | 34349 |
| a-pron | masc nom pl | ye | covered | 34346 |
| a-pron | masc acc sg | yaṃ | covered | 3408 |
| a-pron | masc acc pl | ye | covered | 34346 |
| a-pron | masc inst sg | yena | covered | 34344 |
| a-pron | masc inst pl | yehi | covered | 34343 |
| a-pron | masc dat sg | yassa | covered | 34342 |
| a-pron | masc dat pl | yesaṃ / yesānaṃ | covered | 343434 |
| a-pron | masc abl sg | yamhā / yasmā | covered | 3409 |
| a-pron | masc abl pl | yehi | covered | 34343 |
| a-pron | masc gen sg | yassa | covered | 34342 |
| a-pron | masc gen pl | yesaṃ / yesānaṃ | covered | 343434 |
| a-pron | masc loc sg | yamhi / yasmiṃ | covered | 34345 |
| a-pron | masc loc pl | yesu | covered | 34347 |
| a-pron | fem nom sg | yā | covered | 3407 |
| a-pron | fem nom pl | yā | covered | 3407 |
| a-pron | fem nom pl | yāyo | missing | |
| a-pron | fem acc sg | yaṃ | covered | 3408 |
| a-pron | fem acc pl | yā | covered | 3407 |
| a-pron | fem acc pl | yāyo | missing | |
| a-pron | fem inst sg | yāya | covered | 3403 |
| a-pron | fem inst pl | yāhi | covered | 3402 |
| a-pron | fem dat sg | yassā / yāya | covered | 34034 |
| a-pron | fem dat pl | yāsaṃ / yāsānaṃ | covered | 3400 |
| a-pron | fem abl sg | yāya | covered | 3403 |
| a-pron | fem abl pl | yāhi | covered | 3402 |
| a-pron | fem gen sg | yassā / yāya | covered | 34034 |
| a-pron | fem gen pl | yāsaṃ / yāsānaṃ | covered | 3400 |
| a-pron | fem loc sg | yassaṃ / yāyaṃ / yāya | covered | 3405, 3403 |
| a-pron | fem loc pl | yāsu | covered | 3404 |
| a-pron | nt nom sg | yaṃ | covered | 3408 |
| a-pron | nt nom sg | yad | missing | |
| a-pron | nt nom pl | ye / yāni | covered | 34346, 3420 |
| a-pron | nt acc sg | yaṃ | covered | 3408 |
| a-pron | nt acc sg | yad | missing | |
| a-pron | nt acc pl | ye / yāni | covered | 34346, 3420 |
| a-pron | nt inst sg | yena | covered | 34344 |
| a-pron | nt inst pl | yehi | covered | 34343 |
| a-pron | nt dat sg | yassa | covered | 34342 |
| a-pron | nt dat pl | yesaṃ / yesānaṃ | covered | 343434 |
| a-pron | nt abl sg | yamhā / yasmā | covered | 3409 |
| a-pron | nt abl pl | yehi | covered | 34343 |
| a-pron | nt gen sg | yassa | covered | 34342 |
| a-pron | nt gen pl | yesaṃ / yesānaṃ | covered | 343434 |
| a-pron | nt loc sg | yamhi / yasmiṃ | covered | 34345 |
| a-pron | nt loc pl | yesu | covered | 34347 |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| a_pron-N1 | 34901 | `yāyo` | `fem nom pl<br>fem acc pl` | `ya` | `whichever` | `yā` | `declension` | `a-pron` | `какой бы` | class_10/3_pron.md: `1.nom \| y**ā** \| y**ā** / y**āyo**` |  | approve (B1) |
| a_pron-N2 | 34902 | `yad` | `nt nom sg<br>nt acc sg` | `ya` | `whichever` | `yaṃ` | `declension` | `a-pron` | `какой бы` | class_10/3_pron.md: `1.nom \| y**aṃ** / y**ad** \| y**e** / y**āni**` |  | approve (B1) |

## mana_prp

Lesson files: docs/bpc/class_10/2_prp.md, docs/bpc/class_13/4_pprp.md

Rows checked: 30

### Coverage

Status is computed as if the `wrong` findings below were applied; `*` after a row id marks a slot that is covered only after that fix.

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| māna-prp | masc nom sg | māno | covered | 3525 |
| māna-prp | masc nom pl | mānā | covered | 3506 |
| māna-prp | masc acc sg | mānaṃ | covered | 3529 |
| māna-prp | masc acc pl | māne | covered | 3522 |
| māna-prp | masc inst sg | mānena | covered | 35354 |
| māna-prp | masc inst pl | mānehi | covered | 35353 |
| māna-prp | masc dat sg | mānāya / mānassa | covered | 3500, 353535 |
| māna-prp | masc dat pl | mānānaṃ | covered | 3508 |
| māna-prp | masc abl sg | mānā | covered | 3506 |
| māna-prp | masc abl sg | mānamhā / mānasmā | missing | |
| māna-prp | masc abl pl | mānehi | covered | 35353 |
| māna-prp | masc gen sg | mānassa | covered | 353535 |
| māna-prp | masc gen pl | mānānaṃ | covered | 3508 |
| māna-prp | masc loc sg | māne / mānamhi / mānasmiṃ | covered | 35358 |
| māna-prp | masc loc pl | mānesu | missing | |
| māna-prp | masc voc sg | māna / mānā | covered | 3520 |
| māna-prp | masc voc pl | mānā | covered | 3506 |
| māna-prp | fem nom sg | mānā | covered | 3506 |
| māna-prp | fem nom pl | mānā / mānāyo | covered | 3504 |
| māna-prp | fem acc sg | mānaṃ | covered | 3529 |
| māna-prp | fem acc pl | mānā / mānāyo | covered | 3504 |
| māna-prp | fem inst sg | mānāya | covered | 3500 |
| māna-prp | fem inst pl | mānāhi | missing | |
| māna-prp | fem dat sg | mānāya | covered | 3500 |
| māna-prp | fem dat pl | mānānaṃ | covered | 3508 |
| māna-prp | fem abl sg | mānāya | covered | 3500 |
| māna-prp | fem abl pl | mānāhi | missing | |
| māna-prp | fem gen sg | mānāya | covered | 3500 |
| māna-prp | fem gen pl | mānānaṃ | covered | 3508 |
| māna-prp | fem loc sg | mānāya | covered | 3500 |
| māna-prp | fem loc sg | mānāyaṃ | missing | |
| māna-prp | fem loc pl | mānāsu | covered | 3502 |
| māna-prp | fem voc sg | māne | covered | 3522 |
| māna-prp | fem voc pl | mānā / mānāyo | covered | 3504 |
| māna-prp | nt nom sg | mānaṃ | covered | 3529 |
| māna-prp | nt nom pl | mānā / mānāni | covered | 3506, 3527 |
| māna-prp | nt acc sg | mānaṃ | covered | 3529 |
| māna-prp | nt acc pl | māne / mānāni | covered | 3522, 3527 |
| māna-prp | nt inst sg | mānena | covered | 35354 |
| māna-prp | nt inst pl | mānehi | covered | 35353 |
| māna-prp | nt dat sg | mānāya / mānassa | covered | 3500, 353535 |
| māna-prp | nt dat pl | mānānaṃ | covered | 3508 |
| māna-prp | nt abl sg | mānā | covered | 3506 |
| māna-prp | nt abl sg | mānamhā / mānasmā | missing | |
| māna-prp | nt abl pl | mānehi | covered | 35353 |
| māna-prp | nt gen sg | mānassa | covered | 353535 |
| māna-prp | nt gen pl | mānānaṃ | covered | 3508 |
| māna-prp | nt loc sg | māne / mānamhi / mānasmiṃ | covered | 35358 |
| māna-prp | nt loc pl | mānesu | missing | |
| māna-prp | nt voc sg | māna / mānā | covered | 3520 |
| māna-prp | nt voc pl | mānāni | covered | 3527 |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mana_prp-1 | 3505 | gramma | `fem nom sg<br>masc & fem & nt nom pl<br>fem acc pl<br>macs & nt abl sg<br>masc & nt voc sg<br>masc & fem voc pl` | `fem nom sg<br>masc & fem & nt nom pl<br>fem acc pl<br>masc & nt abl sg<br>masc & nt voc sg<br>masc & fem voc pl` | — | class_10/2_prp.md: `5.abl \| gaccha**mānā** / gaccha**mānamhā** / gaccha**mānasmā** \| gaccha**mānehi**` | wrong | typo `macs` | approve (B1) |
| mana_prp-2 | 3506 | gramma | `fem nom sg<br>masc & fem & nt nom pl<br>fem acc pl<br>macs & nt abl sg<br>masc & nt voc sg<br>masc & fem voc pl` | `fem nom sg<br>masc & fem & nt nom pl<br>fem acc pl<br>masc & nt abl sg<br>masc & nt voc sg<br>masc & fem voc pl` | — | class_10/2_prp.md: `5.abl \| gaccha**mānā** / gaccha**mānamhā** / gaccha**mānasmā** \| gaccha**mānehi**` | wrong | typo `macs` | approve (B1) |
| mana_prp-3 | 3507 | gramma | `fem nom sg<br>masc & fem & nt nom pl<br>fem acc pl<br>macs & nt abl sg<br>masc & nt voc sg<br>masc & fem voc pl` | `fem nom sg<br>masc & fem & nt nom pl<br>fem acc pl<br>masc & nt abl sg<br>masc & nt voc sg<br>masc & fem voc pl` | — | class_10/2_prp.md: `5.abl \| gaccha**mānā** / gaccha**mānamhā** / gaccha**mānasmā** \| gaccha**mānehi**` | wrong | typo `macs` | approve (B1) |

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mana_prp-N1 | 35901 | `bhāsamānamhā` | `masc & nt abl sg` | `bhāsamāna` | `from (one who is) speaking` | `bhāsamānā<br>bhāsamānasmā` | `declension` | `māna-prp` | `от (того, кто) говорит` | class_10/2_prp.md: `5.abl \| gaccha**mānā** / gaccha**mānamhā** / gaccha**mānasmā** \| gaccha**mānehi**` |  | approve (B1) |
| mana_prp-N2 | 35902 | `bhāsamānesu` | `masc & nt loc pl` | `bhāsamāna` | `among (those who are) speaking` | (empty) | `declension` | `māna-prp` | `среди (тех, кто) говорят` | class_10/2_prp.md: `7.loc \| gaccha**māne** / gaccha**mānamhi** / gaccha**mānasmiṃ** \| gaccha**mānesu**` |  | approve (B1) |
| mana_prp-N3 | 35903 | `bhāsamānāhi` | `fem instr pl<br>fem abl pl` | `bhāsamāna` | `with (those who are) speaking<br>from (those who are) speaking` | (empty) | `declension` | `māna-prp` | `с (теми, кто) говорят<br>от (тех, кто) говорят` | class_10/2_prp.md: `3.inst \| gaccha**mānāya** \| gaccha**mānāhi**` |  | approve (B1) |
| mana_prp-N4 | 35904 | `bhāsamānāyaṃ` | `fem loc sg` | `bhāsamāna` | `in (one who is) speaking` | `bhāsamānāya` | `declension` | `māna-prp` | `в (той, кто) говорит` | class_10/2_prp.md: `7.loc \| gaccha**mānāya** / gaccha**mānāyaṃ** \| gaccha**mānāsu**` |  | approve (B1) |

## anta_prp

Lesson files: docs/bpc/class_10/2_prp.md

Rows checked: 55

### Coverage

Status is computed as if the `wrong` findings below were applied; `*` after a row id marks a slot that is covered only after that fix.

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| anta-prp | masc nom sg | aṃ / anto | covered | 3600, 3608 |
| anta-prp | masc nom pl | anto / antā | covered | 3608, 3605 |
| anta-prp | masc acc sg | antaṃ | covered | 363636 |
| anta-prp | masc acc pl | ante | covered | 36363 |
| anta-prp | masc inst sg | atā / antena | covered | 3620, 36369 |
| anta-prp | masc inst pl | antehi | covered | 36236 |
| anta-prp | masc dat sg | ato / antassa | covered | 3624 |
| anta-prp | masc dat pl | ataṃ / antānaṃ | covered | 3630 |
| anta-prp | masc abl sg | atā | covered | 36367 |
| anta-prp | masc abl sg | antamhā / antasmā | missing | |
| anta-prp | masc abl pl | antehi | covered | 36236 |
| anta-prp | masc gen sg | ato / antassa | covered | 3624 |
| anta-prp | masc gen pl | ataṃ / antānaṃ | covered | 3630 |
| anta-prp | masc loc sg | ante | covered | 36363 |
| anta-prp | masc loc sg | antamhi / antasmiṃ | missing | |
| anta-prp | masc loc pl | antesu | covered | 3636 |
| anta-prp | masc voc sg | aṃ | covered | 3600 |
| anta-prp | masc voc sg | a / ā | missing | |
| anta-prp | masc voc pl | anto / antā | covered | 3608, 3605 |
| anta-prp | fem nom sg | ntī | covered | 3639 |
| anta-prp | fem nom pl | ntī / ntiyo | covered | 3642 |
| anta-prp | fem acc sg | ntiṃ | covered | 3645 |
| anta-prp | fem acc pl | ntī / ntiyo | covered | 3642 |
| anta-prp | fem inst sg | ntiyā | covered | 3647 |
| anta-prp | fem inst pl | ntīhi | covered | 3649* |
| anta-prp | fem dat sg | ntiyā | covered | 3647 |
| anta-prp | fem dat pl | ntīnaṃ | covered | 3652 |
| anta-prp | fem abl sg | ntiyā | covered | 3647 |
| anta-prp | fem abl pl | ntīhi | covered | 3649* |
| anta-prp | fem gen sg | ntiyā | covered | 3647 |
| anta-prp | fem gen pl | ntīnaṃ | covered | 3652 |
| anta-prp | fem loc sg | ntiyā | covered | 3647 |
| anta-prp | fem loc sg | ntiyaṃ | missing | |
| anta-prp | fem loc pl | ntīsu | covered | 3653 |
| anta-prp | fem voc sg | ntī | covered | 3639 |
| anta-prp | fem voc sg | nti | missing | |
| anta-prp | fem voc pl | ntī / ntiyo | covered | 3642 |
| anta-prp | nt nom sg | aṃ | covered | 3600 |
| anta-prp | nt nom pl | antā | covered | 3605 |
| anta-prp | nt nom pl | antāni | missing | |
| anta-prp | nt acc sg | antaṃ | covered | 363636 |
| anta-prp | nt acc pl | ante | covered | 36363 |
| anta-prp | nt acc pl | antāni | missing | |
| anta-prp | nt inst sg | atā / antena | covered | 3620, 36369 |
| anta-prp | nt inst pl | antehi | covered | 36236 |
| anta-prp | nt dat sg | ato / antassa | covered | 3624 |
| anta-prp | nt dat pl | ataṃ / antānaṃ | covered | 3630 |
| anta-prp | nt abl sg | atā | covered | 36367 |
| anta-prp | nt abl sg | antamhā / antasmā | missing | |
| anta-prp | nt abl pl | antehi | covered | 36236 |
| anta-prp | nt gen sg | ato / antassa | covered | 3624 |
| anta-prp | nt gen pl | ataṃ / antānaṃ | covered | 3630 |
| anta-prp | nt loc sg | ante | covered | 36363 |
| anta-prp | nt loc sg | antamhi / antasmiṃ | missing | |
| anta-prp | nt loc pl | antesu | covered | 3636 |
| anta-prp | nt voc sg | aṃ | covered | 3600 |
| anta-prp | nt voc sg | a / ā | missing | |
| anta-prp | nt voc pl | antāni | missing | |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| anta_prp-1 | 3620 | pali | `ājānantena` | `ajānantena` | — | class_10/2_prp.md: `3.inst \| gacch**atā** / gacch**antena** \| gacch**antehi**` | wrong | `of` ajānanta, `related` ajānatā | approve (B1) |
| anta_prp-2 | 3649 | pali | `ājānantīhi` | `ajānantīhi` | — | class_10/2_prp.md: `3.inst \| gaccha**ntiyā** \| gaccha**ntīhi**` | wrong | `of` ajānanta | approve (B1) |
| anta_prp-3 | 3603 | gramma | `masc & nt nom pl<br>masc & nt voc pl` | `masc & nt nom pl<br>masc voc pl` | — | class_10/2_prp.md: `8.voc \| gacch**aṃ** / gacch**a** / gacch**ā** \| gacch**antāni**` | wrong | **depends on owner note 1**: nt voc pl is only -antāni in this lesson | reject (D1 A: `masc & nt voc pl` stays) |
| anta_prp-4 | 3604 | gramma | `masc & nt nom pl<br>masc & nt voc pl` | `masc & nt nom pl<br>masc voc pl` | — | class_10/2_prp.md: `8.voc \| gacch**aṃ** / gacch**a** / gacch**ā** \| gacch**antāni**` | wrong | **depends on owner note 1**: nt voc pl is only -antāni in this lesson | reject (D1 A: `masc & nt voc pl` stays) |
| anta_prp-5 | 3605 | gramma | `masc & nt nom pl<br>masc & nt voc pl` | `masc & nt nom pl<br>masc voc pl` | — | class_10/2_prp.md: `8.voc \| gacch**aṃ** / gacch**a** / gacch**ā** \| gacch**antāni**` | wrong | **depends on owner note 1**: nt voc pl is only -antāni in this lesson | reject (D1 A: `masc & nt voc pl` stays) |
| anta_prp-6 | 3606 | gramma | `masc nom sg<br>masc nom pl<br>masc & nt voc pl` | `masc nom sg<br>masc nom pl<br>masc voc pl` | — | class_10/2_prp.md: `8.voc \| gacch**aṃ** / gacch**a** / gacch**ā** \| gacch**antāni**` | wrong | -anto is never neuter; independent of owner note 1 | approve (B1) |
| anta_prp-7 | 3607 | gramma | `masc nom sg<br>masc nom pl<br>masc & nt voc pl` | `masc nom sg<br>masc nom pl<br>masc voc pl` | — | class_10/2_prp.md: `8.voc \| gacch**aṃ** / gacch**a** / gacch**ā** \| gacch**antāni**` | wrong | -anto is never neuter; independent of owner note 1 | approve (B1) |
| anta_prp-8 | 3608 | gramma | `masc nom sg<br>masc nom pl<br>masc & nt voc pl` | `masc nom sg<br>masc nom pl<br>masc voc pl` | — | class_10/2_prp.md: `8.voc \| gacch**aṃ** / gacch**a** / gacch**ā** \| gacch**antāni**` | wrong | -anto is never neuter; independent of owner note 1 | approve (B1) |

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| anta_prp-N1 | 36901 | `gacchantamhā` | `masc & nt abl sg` | `gacchanta` | `from (one who is) going` | `gacchatā<br>gacchantasmā` | `declension` | `anta-prp` | `от (того, кто) идет` | class_10/2_prp.md: `5.abl \| gacch**atā** / gacch**antamhā** / gacch**antasmā** \| gacch**antehi**` |  | approve (B1) |
| anta_prp-N2 | 36902 | `gacchantamhi` | `masc & nt loc sg` | `gacchanta` | `in (one who is) going` | `gacchante<br>gacchantasmiṃ` | `declension` | `anta-prp` | `в (том, кто) идет` | class_10/2_prp.md: `7.loc \| gacch**ante** / gacch**antamhi** / gacch**antasmiṃ** \| gacch**antesu**` |  | approve (B1) |
| anta_prp-N3 | 36903 | `gaccha` | `masc & nt voc sg` | `gacchanta` | `o (one who is) going!` | `gacchaṃ<br>gacchā` | `declension` | `anta-prp` | `о (тот, кто) идет!` | class_10/2_prp.md: `8.voc \| gacch**aṃ** / gacch**a** / gacch**ā** \| gacch**antāni**` | same form as imp 2nd sg `gaccha` (owner note) | approve (D10: keep) |
| anta_prp-N4 | 36904 | `gacchantiyaṃ` | `fem loc sg` | `gacchanta` | `in (one who is) going` | `gacchantiyā` | `declension` | `anta-prp` | `в (той, кто) идет` | class_10/2_prp.md: `7.loc \| gaccha**ntiyā** / gaccha**ntiyaṃ** \| gaccha**ntīsu**` |  | approve (B1) |
| anta_prp-N5 | 36905 | `gacchanti` | `fem voc sg` | `gacchanta` | `o (one who is) going!` | `gacchantī` | `declension` | `anta-prp` | `о (та, кто) идет!` | class_10/2_prp.md: `8.voc \| gaccha**nti** / gaccha**ntī** \| gaccha**ntī** / gaccha**ntiyo**` | same form as pr 3rd pl `gacchanti` (owner note) | approve (D10: keep) |
| anta_prp-N6 | 36906 | `gacchantāni` | `nt nom pl<br>nt acc pl<br>nt voc pl` | `gacchanta` | `(those who are) going<br>o (those who are) going!` | `gacchantā` | `declension` | `anta-prp` | `(те, кто) идут<br>о (те, кто) идут!` | class_10/2_prp.md: `1.nom \| gacch**aṃ** \| gacch**antā** / gacch**antāni**` |  | approve (B1) |

## a_pp

Lesson files: docs/bpc/class_11/2_pp.md

Rows checked: 39

### Coverage

Status is computed as if the `wrong` findings below were applied; `*` after a row id marks a slot that is covered only after that fix.

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| a-pp | masc nom sg | o | covered | 3708 |
| a-pp | masc nom pl | ā | covered | 3702 |
| a-pp | masc acc sg | aṃ | covered | 3706 |
| a-pp | masc acc pl | e | covered | 37372 |
| a-pp | masc inst sg | ena | covered | 3723 |
| a-pp | masc inst pl | ehi | covered | 37378 |
| a-pp | masc dat sg | āya / assa | covered | 3707, 37377 |
| a-pp | masc dat pl | ānaṃ | covered | 37237 |
| a-pp | masc abl sg | ā | covered | 3702 |
| a-pp | masc abl sg | amhā / asmā | missing | |
| a-pp | masc abl pl | ehi | covered | 37378 |
| a-pp | masc gen sg | assa | covered | 37377 |
| a-pp | masc gen pl | ānaṃ | covered | 37237 |
| a-pp | masc loc sg | e / amhi / asmiṃ | covered | 3703 |
| a-pp | masc loc pl | esu | covered | 3736 |
| a-pp | masc voc sg | ā | covered | 3702 |
| a-pp | masc voc sg | a | missing | |
| a-pp | masc voc pl | ā | covered | 3702 |
| a-pp | fem nom sg | ā | covered | 3702 |
| a-pp | fem nom pl | ā / āyo | covered | 3702, 3725 |
| a-pp | fem acc sg | aṃ | covered | 3706 |
| a-pp | fem acc pl | ā / āyo | covered | 3702, 3725 |
| a-pp | fem inst sg | āya | covered | 3707 |
| a-pp | fem inst pl | āhi | covered | 37374 |
| a-pp | fem dat sg | āya | covered | 3707 |
| a-pp | fem dat pl | ānaṃ | covered | 37237 |
| a-pp | fem abl sg | āya | covered | 3707 |
| a-pp | fem abl pl | āhi | covered | 37374 |
| a-pp | fem gen sg | āya | covered | 3707 |
| a-pp | fem gen pl | ānaṃ | covered | 37237 |
| a-pp | fem loc sg | āya / āyaṃ | covered | 37037 |
| a-pp | fem loc pl | āsu | covered | 3700 |
| a-pp | fem voc sg | e | covered | 37372 |
| a-pp | fem voc pl | ā / āyo | covered | 3702, 3725 |
| a-pp | nt nom sg | aṃ | covered | 3706 |
| a-pp | nt nom pl | ā / āni | covered | 3702, 373737 |
| a-pp | nt acc sg | aṃ | covered | 3706 |
| a-pp | nt acc pl | e / āni | covered | 37372, 373737 |
| a-pp | nt inst sg | ena | covered | 3723 |
| a-pp | nt inst pl | ehi | covered | 37378 |
| a-pp | nt dat sg | āya / assa | covered | 3707, 37377 |
| a-pp | nt dat pl | ānaṃ | covered | 37237 |
| a-pp | nt abl sg | ā | covered | 3702 |
| a-pp | nt abl sg | amhā / asmā | missing | |
| a-pp | nt abl pl | ehi | covered | 37378 |
| a-pp | nt gen sg | assa | covered | 37377 |
| a-pp | nt gen pl | ānaṃ | covered | 37237 |
| a-pp | nt loc sg | e / amhi / asmiṃ | covered | 3703 |
| a-pp | nt loc pl | esu | covered | 3736 |
| a-pp | nt voc sg | ā | covered | 3702 |
| a-pp | nt voc sg | a | missing | |
| a-pp | nt voc pl | āni | covered | 373737 |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| a_pp-N1 | 37901 | `khīṇamhā` | `masc & nt abl sg` | `khīṇa` | `from (something) exhausted` | `khīṇā<br>khīṇasmā` | `declension` | `a-pp` | `из (чего-то) истощённого` | class_11/2_pp.md: `5.abl \| gat**ā** / gat**amhā** / gat**asmā** \| gat**ehi**` |  | approve (B1) |
| a_pp-N2 | 37902 | `khīṇa` | `masc & nt voc sg` | `khīṇa` | `o (something) exhausted!` | `khīṇā` | `declension` | `a-pp` | `о (что-то) истощенный!` | class_11/2_pp.md: `8.voc \| gat**a** / gat**ā** \| gat**ā**` |  | approve (B1) |

## a_adj

Lesson files: docs/bpc/class_11/3_adj.md

Rows checked: 36

### Coverage

Status is computed as if the `wrong` findings below were applied; `*` after a row id marks a slot that is covered only after that fix.

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| a-adj | masc nom sg | o | covered | 3809 |
| a-adj | masc nom pl | ā | covered | 38038 |
| a-adj | masc acc sg | aṃ | covered | 3802 |
| a-adj | masc acc pl | e | covered | 3806 |
| a-adj | masc inst sg | ena | covered | 3808 |
| a-adj | masc inst pl | ehi | covered | 3807 |
| a-adj | masc dat sg | āya / assa | covered | 3805, 38382 |
| a-adj | masc dat pl | ānaṃ | covered | 3823 |
| a-adj | masc abl sg | ā / amhā / asmā | covered | 38038, 38389 |
| a-adj | masc abl pl | ehi | covered | 3807 |
| a-adj | masc gen sg | assa | covered | 38382 |
| a-adj | masc gen pl | ānaṃ | covered | 3823 |
| a-adj | masc loc sg | e / amhi / asmiṃ | covered | 3806, 3803 |
| a-adj | masc loc pl | esu | covered | 38387 |
| a-adj | masc voc sg | a / ā | covered | 3800, 38038 |
| a-adj | masc voc pl | ā | covered | 38038 |
| a-adj | fem nom sg | ā | covered | 38038 |
| a-adj | fem nom pl | ā / āyo | covered | 38038, 3820 |
| a-adj | fem acc sg | aṃ | covered | 3802 |
| a-adj | fem acc pl | ā / āyo | covered | 38038, 3820 |
| a-adj | fem inst sg | āya | covered | 3805 |
| a-adj | fem inst pl | āhi | missing | |
| a-adj | fem dat sg | āya | covered | 3805 |
| a-adj | fem dat pl | ānaṃ | covered | 3823 |
| a-adj | fem abl sg | āya | covered | 3805 |
| a-adj | fem abl pl | āhi | missing | |
| a-adj | fem gen sg | āya | covered | 3805 |
| a-adj | fem gen pl | ānaṃ | covered | 3823 |
| a-adj | fem loc sg | āya / āyaṃ | covered | 3805, 38384 |
| a-adj | fem loc pl | āsu | missing | |
| a-adj | fem voc sg | e | covered | 3806 |
| a-adj | fem voc pl | ā / āyo | covered | 38038, 3820 |
| a-adj | nt nom sg | aṃ | covered | 3802 |
| a-adj | nt nom pl | ā / āni | covered | 38038, 3804 |
| a-adj | nt acc sg | aṃ | covered | 3802 |
| a-adj | nt acc pl | e / āni | covered | 3806, 3804 |
| a-adj | nt inst sg | ena | covered | 3808 |
| a-adj | nt inst pl | ehi | covered | 3807 |
| a-adj | nt dat sg | āya / assa | covered | 3805, 38382 |
| a-adj | nt dat pl | ānaṃ | covered | 3823 |
| a-adj | nt abl sg | ā / amhā / asmā | covered | 38038, 38389 |
| a-adj | nt abl pl | ehi | covered | 3807 |
| a-adj | nt gen sg | assa | covered | 38382 |
| a-adj | nt gen pl | ānaṃ | covered | 3823 |
| a-adj | nt loc sg | e / amhi / asmiṃ | covered | 3806, 3803 |
| a-adj | nt loc pl | esu | covered | 38387 |
| a-adj | nt voc sg | a / ā | covered | 3800, 38038 |
| a-adj | nt voc pl | āni | covered | 3804 |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| a_adj-N1 | 38901 | `aniccāhi` | `fem instr pl<br>fem abl pl` | `anicca` | `with impermanent (things)<br>from impermanent (things)` | (empty) | `declension` | `a-adj` | `с непостоянными (вещами)<br>от непостоянных (вещей)` | class_11/3_adj.md: `3.inst \| dīgh**ehi** \| dīgh**āhi** \| dīgh**ehi**` |  | approve (B1) |
| a_adj-N2 | 38902 | `aniccāsu` | `fem loc pl` | `anicca` | `among impermanent (things)` | (empty) | `declension` | `a-adj` | `среди непостоянных (вещей)` | class_11/3_adj.md: `7.loc \| dīgh**esu** \| dīgh**āsu** \| dīgh**esu**` |  | approve (B1) |

## i_adj

Lesson files: docs/bpc/class_11/3_adj.md

Rows checked: 25

### Coverage

Status is computed as if the `wrong` findings below were applied; `*` after a row id marks a slot that is covered only after that fix.

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ī-adj | masc nom sg | ī | covered | 39039 |
| ī-adj | masc nom pl | ī / ino | covered | 39039, 3907 |
| ī-adj | masc acc sg | inaṃ / iṃ | covered | 3922, 3902 |
| ī-adj | masc acc pl | ī / ino | covered | 39039, 3907 |
| ī-adj | masc inst sg | inā | covered | 3903 |
| ī-adj | masc inst pl | īhi | missing | |
| ī-adj | masc dat sg | ino | covered | 3907 |
| ī-adj | masc dat sg | issa | missing | |
| ī-adj | masc dat pl | īnaṃ | covered | 3904 |
| ī-adj | masc abl sg | inā / imhā | covered | 3920 |
| ī-adj | masc abl pl | īhi | missing | |
| ī-adj | masc gen sg | ino | covered | 3907 |
| ī-adj | masc gen sg | issa | missing | |
| ī-adj | masc gen pl | īnaṃ | covered | 3904 |
| ī-adj | masc loc sg | ini / imhi / ismiṃ | covered | 3924, 39394 |
| ī-adj | masc loc pl | īsu | covered | 39392 |
| ī-adj | masc voc sg | i / ī | covered | 3900*, 39039 |
| ī-adj | masc voc pl | ino | covered | 3907 |
| ī-adj | fem nom sg | ī / inī | covered | 39039, 3905 |
| ī-adj | fem nom pl | iniyo / inī | covered | 3906, 3905 |
| ī-adj | fem acc sg | iniṃ | missing | |
| ī-adj | fem acc pl | iniyo / inī | covered | 3906, 3905 |
| ī-adj | fem inst sg | iniyā | covered | 39393 |
| ī-adj | fem inst pl | inīhi | missing | |
| ī-adj | fem dat sg | iniyā | covered | 39393 |
| ī-adj | fem dat pl | inīnaṃ | missing | |
| ī-adj | fem abl sg | iniyā | covered | 39393 |
| ī-adj | fem abl pl | inīhi | missing | |
| ī-adj | fem gen sg | iniyā | covered | 39393 |
| ī-adj | fem gen pl | inīnaṃ | missing | |
| ī-adj | fem loc sg | iniyā | covered | 39393 |
| ī-adj | fem loc sg | iniyaṃ | missing | |
| ī-adj | fem loc pl | inīsu | missing | |
| ī-adj | fem voc sg | ī / inī | covered | 39039*, 3905 |
| ī-adj | fem voc pl | iniyo | covered | 3906 |
| ī-adj | nt nom sg | i / iṃ | covered | 3900, 3902 |
| ī-adj | nt nom pl | ī | covered | 39039 |
| ī-adj | nt nom pl | īni | missing | |
| ī-adj | nt acc sg | i / iṃ | covered | 3900, 3902 |
| ī-adj | nt acc pl | ī | covered | 39039 |
| ī-adj | nt acc pl | īni | missing | |
| ī-adj | nt inst sg | inā | covered | 3903 |
| ī-adj | nt inst pl | īhi | missing | |
| ī-adj | nt dat sg | ino | covered | 3907 |
| ī-adj | nt dat sg | issa | missing | |
| ī-adj | nt dat pl | īnaṃ / inaṃ | covered | 3904, 3922 |
| ī-adj | nt abl sg | inā / imhā / ismā | covered | 3920 |
| ī-adj | nt abl pl | īhi | missing | |
| ī-adj | nt gen sg | ino | covered | 3907 |
| ī-adj | nt gen sg | issa | missing | |
| ī-adj | nt gen pl | īnaṃ | covered | 3904 |
| ī-adj | nt loc sg | ini / imhi / ismiṃ | covered | 39394*, 39394 |
| ī-adj | nt loc pl | īsu | covered | 39392 |
| ī-adj | nt voc sg | i | covered | 3900 |
| ī-adj | nt voc pl | īni | missing | |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| i_adj-1 | 39039 | gramma | `masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc voc sg<br>nt voc pl` | `masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc & fem voc sg` | — | class_11/3_adj.md: `\| 8.voc \| ātāp**ino** \| ātāp**iniyo** \| ātāp**īni** \|`<br>`\| 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** \|` | wrong | voc pl is -ino / -iniyo / -īni, not -ī; fem voc sg is -ī | approve (B1) |
| i_adj-2 | 3909 | gramma | `masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc voc sg<br>nt voc pl` | `masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc & fem voc sg` | — | class_11/3_adj.md: `\| 8.voc \| ātāp**ino** \| ātāp**iniyo** \| ātāp**īni** \|`<br>`\| 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** \|` | wrong | voc pl is -ino / -iniyo / -īni, not -ī; fem voc sg is -ī | approve (B1) |
| i_adj-3 | 39395 | gramma | `masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc voc sg<br>nt voc pl` | `masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc & fem voc sg` | — | class_11/3_adj.md: `\| 8.voc \| ātāp**ino** \| ātāp**iniyo** \| ātāp**īni** \|`<br>`\| 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** \|` | wrong | voc pl is -ino / -iniyo / -īni, not -ī; fem voc sg is -ī | approve (B1) |
| i_adj-4 | 39039 | eng | `ardent (thing)<br>ardent (things)<br>o ardent (thing(s))!` | `ardent (thing)<br>ardent (things)<br>o ardent (thing)!` | `страстная (вещь)<br>страстные (вещи)<br>о страстный (вещь(и))!` → `пылкая (вещь)<br>пылкие (вещи)<br>о пылкая (вещь)!` | class_11/3_adj.md: `\| 8.voc \| ātāp**ino** \| ātāp**iniyo** \| ātāp**īni** \|` | wrong | goes with the gramma change | approve (B1) |
| i_adj-5 | 3909 | eng | `(one) of such view<br>(those) of such view<br>o (one) of such view!<br>o (those) of such view!` | `(one) of such view<br>(those) of such view<br>o (one) of such view!` | `(один) с таким мнением<br>(те) с таким мнением<br>о (один) с таким мнением!<br>о (те) с таким мнением!` → `(один) с таким мнением<br>(те) с таким мнением<br>о (один) с таким мнением!` | class_11/3_adj.md: `\| 8.voc \| ātāp**ino** \| ātāp**iniyo** \| ātāp**īni** \|` | wrong | drop the voc pl line | approve (B1) |
| i_adj-6 | 39395 | eng | `(one) who easily gets<br>(those) who easily get<br>o (one) who easily gets!<br>o (those) who easily get!` | `(one) who easily gets<br>(those) who easily get<br>o (one) who easily gets!` | `(тот), кто легко получает<br>(те), кто легко получают<br>о (тот), кто легко получает!<br>о (те), кто легко получают!` → `(тот), кто легко получает<br>(те), кто легко получают<br>о (тот), кто легко получает!` | class_11/3_adj.md: `\| 8.voc \| ātāp**ino** \| ātāp**iniyo** \| ātāp**īni** \|` | wrong | drop the voc pl line | approve (B1) |
| i_adj-7 | 3922 | gramma | `masc acc sg<br>masc & nt dat pl<br>masc & nt gen pl` | `masc acc sg<br>nt dat pl` | — | class_11/3_adj.md: `\| 4.dat \| ātāp**īnaṃ** \| ātāp**inīnaṃ** \| ātāp**īnaṃ** / ātāp**inaṃ** \|` | wrong | -inaṃ only in nt dat pl; **suspected lesson gap, owner note 2** | reject (D2: keep the row) |
| i_adj-8 | 3922 | eng | `(one) of such character<br>for (those) of such character<br>of (those) of such character` | `(one) of such character<br>for (those) of such character` | `(один) такого характера<br>для (тех) такого характера<br>(тех) такого характера` → `(один) такого характера<br>для (тех) такого характера` | class_11/3_adj.md: `\| 6.gen \| ātāp**īnaṃ** \| ātāp**inīnaṃ** \| ātāp**īnaṃ** \|` | wrong | goes with the gramma change | reject (D2: keep the row) |
| i_adj-9 | 3902 | gramma | `nt nom sg<br>masc & nt acc sg<br>nt voc sg` | `nt nom sg<br>masc & nt acc sg` | — | class_11/3_adj.md: `\| 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** \|` | wrong | nt voc sg is -i only, not -iṃ | approve (B1) |
| i_adj-10 | 39390 | gramma | `nt nom sg<br>masc & nt acc sg<br>nt voc sg` | `nt nom sg<br>masc & nt acc sg` | — | class_11/3_adj.md: `\| 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** \|` | wrong | nt voc sg is -i only, not -iṃ | approve (B1) |
| i_adj-11 | 39396 | gramma | `nt nom sg<br>masc & nt acc sg<br>nt voc sg` | `nt nom sg<br>masc & nt acc sg` | — | class_11/3_adj.md: `\| 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** \|` | wrong | nt voc sg is -i only, not -iṃ | approve (B1) |
| i_adj-12 | 3902 | eng | `ardent (thing)<br>o ardent (thing)!` | `ardent (thing)` | `страстный (предмет)<br>о страстный (предмет)!` → `пылкий (предмет)` | class_11/3_adj.md: `\| 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** \|` | wrong | drop the voc line | approve (B1) |
| i_adj-13 | 39390 | eng | `(one) of such view<br>o (one) of such view!` | `(one) of such view` | `(один) с таким взглядом<br>о (один) с таким взглядом!` → `(один) с таким взглядом` | class_11/3_adj.md: `\| 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** \|` | wrong | drop the voc line | approve (B1) |
| i_adj-14 | 39396 | eng | `(one) who easily gets<br>o (one) who easily gets!` | `(one) who easily gets` | `(тот), кто легко получает<br>о (тот), кто легко получает!` → `(тот), кто легко получает` | class_11/3_adj.md: `\| 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** \|` | wrong | drop the voc line | approve (B1) |
| i_adj-15 | 3900 | gramma | `nt nom sg<br>nt acc sg<br>nt voc sg` | `nt nom sg<br>nt acc sg<br>masc & nt voc sg` | — | class_11/3_adj.md: `\| 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** \|` | missing | masc voc sg is also -i | approve (B1) |
| i_adj-16 | 3908 | gramma | `nt nom sg<br>nt acc sg<br>nt voc sg` | `nt nom sg<br>nt acc sg<br>masc & nt voc sg` | — | class_11/3_adj.md: `\| 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** \|` | missing | masc voc sg is also -i | approve (B1) |
| i_adj-17 | 3924 | gramma | `nt nom pl<br>nt acc pl<br>masc loc sg<br>nt voc pl` | `masc & nt loc sg` | — | class_11/3_adj.md: `\| 7.loc \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \| ātāp**iniyā** / ātāp**iniyaṃ** \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \|` | wrong | -ini is loc sg; nt pl is -īni. Alternative: keep the tags and change `pali` to `yasassīni` (then drop `masc loc sg`) | approve (D3 A) |
| i_adj-18 | 3924 | eng | `famous (ones)<br>in famous (one)<br>o famous (ones)!` | `in famous (one)` | `знаменитые (те)<br>в знаменитом (одном)<br>о знаменитые (те)!` → `в знаменитом (одном)` | class_11/3_adj.md: `\| 1.nom \| ātāp**ī** / ātāp**ino** \| ātāp**iniyo** / ātāp**inī** \| ātāp**īni** / ātāp**ī** \|` | wrong | goes with the gramma change | approve (D3 A) |
| i_adj-19 | 3924 | related | (empty) | `yasassimhi<br>yasassismiṃ` | — | class_11/3_adj.md: `\| 7.loc \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \| ātāp**iniyā** / ātāp**iniyaṃ** \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \|` | missing | goes with the gramma change | approve (D3 A) |
| i_adj-20 | 39394 | related | `jegucchimhi` | `jegucchimhi<br>jegucchini` | — | class_11/3_adj.md: `\| 7.loc \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \| ātāp**iniyā** / ātāp**iniyaṃ** \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \|` | missing | non-empty partial list completed | approve (B1) |

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| i_adj-N1 | 39901 | `ātāpīhi` | `masc & nt instr pl<br>masc & nt abl pl` | `ātāpī` | `with ardent (things)<br>from ardent (things)` | (empty) | `declension` | `ī-adj` | `со пылкими (предметами)<br>от пылких (предметов)` | class_11/3_adj.md: `3.inst \| ātāp**īhi** \| ātāp**inīhi** \| ātāp**īhi**` |  | approve (B1) |
| i_adj-N2 | 39902 | `ātāpinīhi` | `fem instr pl<br>fem abl pl` | `ātāpī` | `with ardent (things)<br>from ardent (things)` | (empty) | `declension` | `ī-adj` | `со пылкими (вещами)<br>от пылких (вещей)` | class_11/3_adj.md: `3.inst \| ātāp**īhi** \| ātāp**inīhi** \| ātāp**īhi**` |  | approve (B1) |
| i_adj-N3 | 39903 | `ātāpissa` | `masc & nt dat sg<br>masc & nt gen sg` | `ātāpī` | `for ardent (thing)<br>of ardent (thing)` | `ātāpino` | `declension` | `ī-adj` | `для пылкого (предмета)<br>пылкого (предмета)` | class_11/3_adj.md: `4.dat \| ātāp**ino** / ātāp**issa** \| ātāp**iniyā** \| ātāp**ino** / ātāp**issa**` |  | approve (B1) |
| i_adj-N4 | 39904 | `ātāpiniṃ` | `fem acc sg` | `ātāpī` | `ardent (thing)` | (empty) | `declension` | `ī-adj` | `пылкую (вещь)` | class_11/3_adj.md: `2.acc \| ātāp**inaṃ** / ātāp**iṃ** \| ātāp**iniṃ** \| ātāp**i** / ātāp**iṃ**` |  | approve (B1) |
| i_adj-N5 | 39905 | `ātāpinīnaṃ` | `fem dat pl<br>fem gen pl` | `ātāpī` | `for ardent (things)<br>of ardent (things)` | (empty) | `declension` | `ī-adj` | `для пылких (вещей)<br>пылких (вещей)` | class_11/3_adj.md: `4.dat \| ātāp**īnaṃ** \| ātāp**inīnaṃ** \| ātāp**īnaṃ** / ātāp**inaṃ**` |  | approve (B1) |
| i_adj-N6 | 39906 | `ātāpiniyaṃ` | `fem loc sg` | `ātāpī` | `in ardent (thing)` | `ātāpiniyā` | `declension` | `ī-adj` | `в пылкой (вещи)` | class_11/3_adj.md: `7.loc \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \| ātāp**iniyā** / ātāp**iniyaṃ** \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ**` |  | approve (B1) |
| i_adj-N7 | 39907 | `ātāpinīsu` | `fem loc pl` | `ātāpī` | `among ardent (things)` | (empty) | `declension` | `ī-adj` | `среди пылких (вещей)` | class_11/3_adj.md: `7.loc \| ātāp**īsu** \| ātāp**inīsu** \| ātāp**īsu**` |  | approve (B1) |
| i_adj-N8 | 39908 | `ātāpīni` | `nt nom pl<br>nt acc pl<br>nt voc pl` | `ātāpī` | `ardent (things)<br>o ardent (things)!` | `ātāpī` | `declension` | `ī-adj` | `пылкие (предметы)<br>о пылкие (предметы)!` | class_11/3_adj.md: `1.nom \| ātāp**ī** / ātāp**ino** \| ātāp**iniyo** / ātāp**inī** \| ātāp**īni** / ātāp**ī**` | `related` ātāpī is nt nom/acc pl only, not voc | approve (B1) |

## u_adj

Lesson files: docs/bpc/class_11/3_adj.md

Rows checked: 23

### Coverage

Status is computed as if the `wrong` findings below were applied; `*` after a row id marks a slot that is covered only after that fix.

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| u-adj | masc nom sg | u | covered | 40404 |
| u-adj | masc nom pl | ū / avo | covered | 40406, 4008 |
| u-adj | masc acc sg | uṃ | covered | 40407 |
| u-adj | masc acc pl | ū / avo | covered | 40406, 4008 |
| u-adj | masc inst sg | unā | covered | 40400 |
| u-adj | masc inst pl | ūhi | covered | 40409 |
| u-adj | masc dat sg | uno / ussa | covered | 40405 |
| u-adj | masc dat pl | ūnaṃ / unnaṃ | covered | 4005, 4007 |
| u-adj | masc abl sg | unā / umhā / usmā | covered | 40403 |
| u-adj | masc abl pl | ūhi | covered | 40409 |
| u-adj | masc gen sg | uno / ussa | covered | 40405 |
| u-adj | masc gen pl | ūnaṃ / unnaṃ | covered | 4005, 4007* |
| u-adj | masc loc sg | umhi / usmiṃ | covered | 40402 |
| u-adj | masc loc pl | ūsu / usu | covered | 4003, 4022* |
| u-adj | masc voc sg | u | covered | 40404 |
| u-adj | masc voc pl | ū / avo | covered | 40406, 4008 |
| u-adj | fem nom sg | u | covered | 40404 |
| u-adj | fem nom pl | ū | covered | 40406 |
| u-adj | fem nom pl | uyo | missing | |
| u-adj | fem acc sg | uṃ | covered | 40407 |
| u-adj | fem acc pl | ū | covered | 40406 |
| u-adj | fem acc pl | uyo | missing | |
| u-adj | fem inst sg | uyā | covered | 4020 |
| u-adj | fem inst pl | ūhi | covered | 40409 |
| u-adj | fem dat sg | uyā | covered | 4020 |
| u-adj | fem dat pl | ūnaṃ | covered | 4005 |
| u-adj | fem abl sg | uyā | covered | 4020 |
| u-adj | fem abl pl | ūhi | covered | 40409 |
| u-adj | fem gen sg | uyā | covered | 4020 |
| u-adj | fem gen pl | ūnaṃ | covered | 4005 |
| u-adj | fem loc sg | uyā / uyaṃ | covered | 40240 |
| u-adj | fem loc pl | ūsu | covered | 4003 |
| u-adj | fem voc sg | u | covered | 40404 |
| u-adj | fem voc pl | ū | covered | 40406 |
| u-adj | fem voc pl | uyo | missing | |
| u-adj | nt nom sg | u / uṃ | covered | 40404, 40407* |
| u-adj | nt nom pl | ū / ūni | covered | 40406, 4006 |
| u-adj | nt acc sg | uṃ | covered | 40407 |
| u-adj | nt acc pl | ū / ūni | covered | 40406, 4006 |
| u-adj | nt inst sg | unā | covered | 40400 |
| u-adj | nt inst pl | ūhi | covered | 40409 |
| u-adj | nt dat sg | uno / ussa | covered | 40405 |
| u-adj | nt dat pl | ūnaṃ / unnaṃ | covered | 4005, 4007* |
| u-adj | nt abl sg | unā / umhā / usmā | covered | 40403 |
| u-adj | nt abl pl | ūhi | covered | 40409 |
| u-adj | nt gen sg | uno / ussa | covered | 40405 |
| u-adj | nt gen pl | ūnaṃ / unnaṃ | covered | 4005, 4007* |
| u-adj | nt loc sg | umhi / usmiṃ | covered | 40402 |
| u-adj | nt loc pl | ūsu | covered | 4003 |
| u-adj | nt voc sg | u | covered | 40404 |
| u-adj | nt voc pl | ū / ūni | covered | 40406, 4006 |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u_adj-1 | 40407 | gramma | `masc & fem & nt acc sg` | `nt nom sg<br>masc & fem & nt acc sg` | — | class_11/3_adj.md: `1.nom \| bah**u** \| bah**u** \| bah**u** / bah**uṃ**` | missing | nt nom sg is -u / -uṃ | approve (B1) |
| u_adj-2 | 400940 | gramma | `masc & fem & nt acc sg` | `nt nom sg<br>masc & fem & nt acc sg` | — | class_11/3_adj.md: `1.nom \| bah**u** \| bah**u** \| bah**u** / bah**uṃ**` | missing | nt nom sg is -u / -uṃ | approve (B1) |
| u_adj-3 | 4007 | gramma | `masc dat pl` | `masc & nt dat pl<br>masc & nt gen pl` | — | class_11/3_adj.md: `4.dat \| bah**ūnaṃ** / bah**unnaṃ** \| bah**ūnaṃ** \| bah**ūnaṃ** / bah**unnaṃ**` | missing | -unnaṃ is masc and nt, dat and gen | approve (B1) |
| u_adj-4 | 4007 | eng | `for large (things)` | `for large (things)<br>of large (things)` | `для больших (предметов)` → `для больших (предметов)<br>больших (предметов)` | class_11/3_adj.md: `6.gen \| bah**ūnaṃ** / bah**unnaṃ** \| bah**ūnaṃ** \| bah**ūnaṃ** / bah**unnaṃ**` | missing | goes with the gramma change | approve (B1) |
| u_adj-5 | 4022 | gramma | `fem loc pl` | `masc loc pl` | — | class_11/3_adj.md: `7.loc \| bah**ūsu** / bah**usu** \| bah**ūsu** \| bah**ūsu**` | wrong | -usu is masc only; fem loc pl is -ūsu | approve (B1) |

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u_adj-N1 | 40901 | `bahuyo` | `fem nom pl<br>fem acc pl<br>fem voc pl` | `bahu` | `large (things)<br>o large (things)!` | `bahū` | `declension` | `u-adj` | `большие (вещи)<br>о большие (вещи)!` | class_11/3_adj.md: `1.nom \| bah**ū** / bah**avo** \| bah**ū** / bah**uyo** \| bah**ū** / bah**ūni**` |  | approve (B1) |

## card

Lesson files: docs/bpc/class_12/2_numb.md, docs/bpc/class_12/3_card.md

Rows checked: 30

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| eka-card | masc nom sg | ek**o** | covered | 4123 |
| eka-card | fem nom sg | ek**ā** | covered | 41413 |
| eka-card | nt nom sg | ek**aṃ** | covered | 41414 |
| eka-card | acc sg (m/f/nt) | ek**aṃ** | covered | 41414 |
| eka-card | masc & nt inst sg | ek**ena** | covered | 41241 |
| eka-card | fem inst sg | ek**āya** | covered | 4120 |
| eka-card | masc & nt dat/gen sg | ek**assa** | covered | 41419 |
| eka-card | fem dat/gen sg | ek**issā** / ek**āya** | covered | 4122 |
| eka-card | fem dat/abl/gen sg | ek**āya** | covered | 4120 |
| eka-card | masc & nt abl sg | ek**amhā** / ek**asmā** | covered | 41415, 41417 |
| eka-card | masc & nt loc sg | ek**amhi** / ek**asmiṃ** | covered | 41416, 41418 |
| eka-card | fem loc sg | ek**āyaṃ** / ek**āya** | missing (ekāya covered in 4120; ekāyaṃ not in any row) | new |
| dvi-card | nom/acc | dv**e** / duv**e** | covered | 4109, 4108 |
| dvi-card | inst/abl | dv**īhi** | covered | 41410 |
| dvi-card | dat/gen | dv**innaṃ** | covered | 414141 |
| dvi-card | loc | dv**īsu** | covered | 41412 |
| ti-card | masc nom/acc pl | t**ayo** | covered | 4124 |
| ti-card | fem nom/acc pl | t**isso** | covered | 4128 |
| ti-card | nt nom/acc pl | t**īni** | missing | new |
| ti-card | inst/abl pl (all genders) | t**īhi** | covered | 4125 |
| ti-card | masc & nt dat/gen pl | t**iṇṇaṃ** / t**iṇṇannaṃ** | covered | 4126 |
| ti-card | fem dat/gen pl | t**issannaṃ** | covered | 4127 |
| ti-card | loc pl | t**īsu** | covered | 4129 |
| catu-card | masc nom/acc pl | catt**āro** / cat**uro** | covered | 4103, 4106 |
| catu-card | fem nom/acc pl | cat**asso** | covered | 41041 |
| catu-card | nt nom/acc pl | catt**āri** | covered | 4102 |
| catu-card | inst/abl pl | cat**ūhi** | covered | 4104 |
| catu-card | masc & nt dat/gen pl | cat**unnaṃ** | covered | 4105 |
| catu-card | fem dat/gen pl | cat**assannaṃ** | covered | 4100 |
| catu-card | loc pl | cat**usu** / cat**ūsu** | covered | 4107 |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| card-N1 | 41901 | `ekāyaṃ` | `fem loc sg` | `eka` | `in one` | `ekāya` | `declension` | `eka-card` | `в одной` | class_12/3_card.md: `\| 7.loc \| ek**amhi** / ek**asmiṃ** \| ek**āyaṃ** / ek**āya** \| ek**amhi** / ek**asmiṃ** \|` |  | approve (B1) |
| card-N2 | 41902 | `tīṇi` | `nt nom pl<br>nt acc pl` | `ti` | `three` | (empty) | `declension` | `ti-card` | `три` | class_12/3_card.md: `\| 1.nom \| t**ayo** \| t**isso** \| t**īni** \|`<br>`\| 3 \| ti / (tayo / tisso / tīṇi / te) \|` | spelled `tīṇi` (summary table, DPD), not the `ti` table's `tīni` (owner note 2) | approve (B1) |

## a_card

Lesson files: docs/bpc/class_12/3_card.md

Rows checked: 18

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| a1-card (pañca) | nom/acc | pañc**a** | covered | 42424 |
| a1-card | inst/abl | pañc**ahi** | covered | 42425 |
| a1-card | dat/gen | pañc**annaṃ** | covered | 42426 |
| a1-card | loc | pañc**asu** | covered | 42427 |
| a2-card (sata) | nom sg / acc sg | sat**aṃ** | covered | 42042 |
| a2-card | nom pl | sat**ā** / sat**āni** | covered | 4200, 4205 |
| a2-card | acc pl | sat**e** / sat**āni** | covered | 42420, 4205 |
| a2-card | inst sg | sat**ena** | covered | 42422 |
| a2-card | inst/abl pl | sat**ehi** | covered | 424242 |
| a2-card | dat sg | sat**āya** / sat**assa** | covered | 4209, 4208 |
| a2-card | dat/gen pl | sat**ānaṃ** | covered | 4204 |
| a2-card | abl sg | sat**ā** / sat**amhā** / sat**asmā** | covered | 4200, 4202, 4206 |
| a2-card | gen sg | sat**assa** | covered | 4208 |
| a2-card | loc sg | sat**e** / sat**amhi** / sat**asmiṃ** | covered | 42420, 4203, 4207 |
| a2-card | loc pl | sat**esu** | covered | 42423 |

### Findings

None.

## i_card

Lesson files: docs/bpc/class_12/3_card.md

Rows checked: 16

### Coverage

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| i2-card (koṭi) | nom sg | koṭ**i** | covered | 43434 |
| i2-card | acc sg | koṭ**iṃ** | covered | 43043 |
| i2-card | inst/dat/abl/gen sg, loc sg | koṭ**iyā** | covered | 4306 |
| i2-card | loc sg | koṭ**iyaṃ** | covered | 4309 |
| i2-card | nom/acc pl | koṭ**ī** / koṭ**iyo** | covered | 43430, 434343 |
| i2-card | inst/abl pl | koṭ**īhi** | covered | 4303 |
| i2-card | dat/gen pl | koṭ**īnaṃ** | covered | 4302 |
| i2-card | loc pl | koṭ**īsu** | covered | 4307 |
| vīsati (like bhūmi) | nom sg | vīsat**i** | covered | 43433 |
| vīsati | acc sg | vīsat**iṃ** | covered | 4300 |
| vīsati | inst/dat/abl/gen/loc sg | vīsat**iyā** | covered | 4304 |
| vīsati | loc sg | vīsat**iyaṃ** | covered | 4308 |
| vīsā (like vedanā) | nom sg | vīs**ā** / vīs**aṃ** | covered | 43432, 43435 |
| vīsā | acc sg | vīs**aṃ** | covered | 43435 |
| vīsā | inst/dat/abl/gen/loc sg | vīs**āya** | covered | 4305 |
| vīsā | loc sg | vīs**āyaṃ** | missing | new |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| i_card-1 | 43435 | related | (empty) | `vīsā` | — | class_12/3_card.md: `\| 1.nom \| vīsat**i** \| vīs**ā** / vīs**aṃ** \|` | missing | pair: 43432 `vīsā` lists `vīsaṃ` | approve (B1) |
| i_card-2 | 4300 | pattern | `ā card` | `i-card` | — | class_12/3_card.md: `\| \| 20 (like bhūmi) \| 20 (like vedanā) \|` | wrong | vīsati declines like bhūmi, not like an ā-stem; label `i-card` chosen by the owner (D4) | approve with label `i-card` (D4) |
| i_card-3 | 4304 | pattern | `ā card` | `i-card` | — | class_12/3_card.md: `\| \| 20 (like bhūmi) \| 20 (like vedanā) \|` | wrong | vīsati declines like bhūmi, not like an ā-stem; label `i-card` chosen by the owner (D4) | approve with label `i-card` (D4) |
| i_card-4 | 4308 | pattern | `ā card` | `i-card` | — | class_12/3_card.md: `\| \| 20 (like bhūmi) \| 20 (like vedanā) \|` | wrong | vīsati declines like bhūmi, not like an ā-stem; label `i-card` chosen by the owner (D4) | approve with label `i-card` (D4) |
| i_card-5 | 43433 | pattern | `ā card` | `i-card` | — | class_12/3_card.md: `\| \| 20 (like bhūmi) \| 20 (like vedanā) \|` | wrong | vīsati declines like bhūmi, not like an ā-stem; label `i-card` chosen by the owner (D4) | approve with label `i-card` (D4) |

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| i_card-N1 | 43901 | `vīsāyaṃ` | `fem loc sg` | `vīsā` | `in twenty` | `vīsāya` | `declension` | `ā-card` | `в двадцати` | class_12/3_card.md: `\| 7.loc \| vīsat**iyā** / vīsat**iyaṃ** \| vīs**āya** / vīs**āyaṃ** \|` | keeps the file's `ā card` label of the vīsā rows | edit: pattern `ā-card` instead of `ā card` (D4 / Q12) |

## ordin

Lesson files: docs/bpc/class_12/4_ordin.md

Rows checked: 25

### Coverage

Pattern for all: a-ordin (masc/nt paṭhama, fem ā paṭhamā, fem ī catutthī).

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| a-ordin | masc nom sg | paṭham**o** | covered | 4424 |
| a-ordin | nt nom/acc sg, masc & fem acc sg | paṭham**aṃ** | covered | 4426 |
| a-ordin | masc & nt inst sg | paṭham**ena** | covered | 44449 |
| a-ordin | masc & nt dat/gen sg | paṭham**āya** / paṭham**assa** | covered | 4405, 44447 |
| a-ordin | masc & nt abl sg | paṭham**ā** / **amhā** / **asmā** | covered | 44443, 44445 |
| a-ordin | masc & nt loc sg | paṭham**e** / **amhi** / **asmiṃ** | covered | 4423, 4420, 44244 |
| a-ordin | masc & nt voc sg | paṭham**a** / paṭham**ā** | missing (paṭhama; paṭhamā covered in 44443) | new |
| a-ordin | masc nom pl | paṭham**ā** | covered | 44443 |
| a-ordin | masc & nt acc pl | paṭham**e** | covered | 4423 |
| a-ordin | masc & nt inst/abl pl | paṭham**ehi** | covered | 44448 |
| a-ordin | dat/gen pl | paṭham**ānaṃ** | covered | 44444 |
| a-ordin | masc & nt loc pl | paṭham**esu** | covered | 4422 |
| a-ordin | masc voc pl | paṭham**ā** | covered | 44443 |
| a-ordin | nt nom/acc/voc pl | paṭham**ā** / paṭham**āni** | covered | 44443, 4425 |
| a-ordin | fem ā nom sg | paṭham**ā** | covered | 44443 |
| a-ordin | fem ā inst/dat/abl/gen/loc sg | paṭham**āya** | covered | 4405 |
| a-ordin | fem ā loc sg | paṭham**āyaṃ** | covered | 4409 |
| a-ordin | fem ā voc sg | paṭham**e** | covered | 4423 |
| a-ordin | fem ā nom/acc/voc pl | paṭham**ā** / paṭham**āyo** | covered | 44443, 444444 |
| a-ordin | fem ā inst/abl pl | paṭham**āhi** | covered | 4403 |
| a-ordin | fem ā loc pl | paṭham**āsu** | covered | 4407 |
| a-ordin | fem ī nom sg | catutth**ī** | covered | 44442 |
| a-ordin | fem ī acc sg | catutth**iṃ** | covered | 4400 |
| a-ordin | fem ī inst/dat/abl/gen/loc sg | catutth**iyā** | covered | 4404 |
| a-ordin | fem ī loc sg | catutth**iyaṃ** | covered | 4408 |
| a-ordin | fem ī voc sg | catutth**i** / catutth**ī** | missing (catutthi; catutthī covered in 44442) | new |
| a-ordin | fem ī nom/acc/voc pl | catutth**ī** / catutth**iyo** | covered | 44442, 44440 |
| a-ordin | fem ī inst/abl pl | catutth**īhi** | missing | new |
| a-ordin | fem ī dat/gen pl | catutth**īnaṃ** | covered | 44044 |
| a-ordin | fem ī loc pl | catutth**īsu** | covered | 4406 |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ordin-N1 | 44901 | `paṭhama` | `masc & nt voc sg` | `paṭhama` | `o first (one)!` | `paṭhamā` | `declension` | `a-ordin` | `о первый (один)!` | class_12/4_ordin.md: `\| 8.voc \| paṭham**a** / paṭham**ā** \| paṭham**e** \| catutth**i** / catutth**ī** \| paṭham**a** / paṭham**ā** \|` |  | approve (B1) |
| ordin-N2 | 44902 | `catutthi` | `fem voc sg` | `catuttha` | `o fourth (one)!` | `catutthī` | `declension` | `a-ordin` | `о четвёртая (одна)!` | class_12/4_ordin.md: `\| 8.voc \| paṭham**a** / paṭham**ā** \| paṭham**e** \| catutth**i** / catutth**ī** \| paṭham**a** / paṭham**ā** \|` |  | approve (B1) |
| ordin-N3 | 44903 | `catutthīhi` | `fem instr pl<br>fem abl pl` | `catuttha` | `with fourth (ones)<br>from fourth (ones)` | (empty) | `declension` | `a-ordin` | `с четвертыми (одними)<br>из четвертых (одних)` | class_12/4_ordin.md: `\| 3.inst \| paṭham**ehi** \| paṭham**āhi** \| catutth**īhi** \| paṭham**ehi** \|` |  | approve (B1) |

## adv

Lesson files: docs/bpc/class_13/2_adv.md

Rows checked: 64

### Coverage

Pattern: ind (all rows).

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| ind | derivative suffix -dhā | satta**dhā** | covered | 2153 |
| ind | derivative suffix -so | pañca**so** | covered | 2123 (yoniso; tagged abl sg, see Unsure) |
| ind | derivative suffix -kkhattuṃ | bahu**kkhattuṃ** | covered | 21521 |
| ind | derivative suffix -thaṃ | ka**thaṃ** | missing | new |
| ind | derivative suffix -to | piṭṭhi**to**, dūra**to**, pari**to** | covered (piṭṭhito, dūrato); paritō missing | 2143, 2137; new |
| ind | derivative suffix -tra | ta**tra**, añña**tra** | covered | 21214, 2132, 2144 |
| ind | derivative suffix -ttha | sabba**ttha** | missing | new |
| ind | derivative suffix -hiṃ | ku**hiṃ** | missing | new |
| ind | acc sg | -**aṃ** | covered | 2102 |
| ind | instr sg | -**ena** | covered | 21219 |
| ind | dat sg | svātan**āya** / ajjatan**āya** | missing | new |
| ind | gen sg | ta**ssa** | covered (as gen sg of another word) | 2154 |
| ind | loc sg | -**e** | covered | 21321 |
| ind | pure adverbs | kira, khalu | covered | 21213, 2130 |
| ind | pure adverb hi | hi | missing | new |
| ind | pure adverb tu | tu | missing | new |
| ind | pure adverb atha | atha | missing | new |
| ind | pure adverb kva | kva | missing | new |

### Findings

| F | id | column | old | new | native | lesson file: quoted text | kind | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| adv-1 | 2139 | gramma | `ind, adv<br>masc acc sg` | `ind, adv<br>acc sg` | — | class_13/2_adv.md: `\| divasa \| noun \| day \| divas**aṃ** \| adv \| by day \|` | wrong | every other accusative adverb row reads `acc sg` | approve (B1) |

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| adv-N1 | 21901 | `svātanāya` | `ind, adv<br>dat sg` | `svātana` | `for tomorrow's (meal)` | (empty) | `grammar` | `ind` | `на завтрашний (приём пищи)` | class_13/2_adv.md: `\| svātana \| adj \| of tomorrow \| svātan**āya** \| adv \| for tomorrow’s (meal) \|` |  | approve (B1) |
| adv-N2 | 21902 | `ajjatanāya` | `ind, adv<br>dat sg` | `ajjatana` | `for today; today` | (empty) | `grammar` | `ind` | `на сегодня; сегодня` | class_13/2_adv.md: `\| ajjatana \| adj \| of today \| ajjatan**āya** \| adv \| for today; today \|` |  | approve (B1) |
| adv-N3 | 21903 | `hi` | `ind, adv` | (empty) | `indeed, certainly` | (empty) | `grammar` | `ind` | `действительно, конечно` | class_13/2_adv.md: `\| hi \| indeed, certainly \|` |  | approve (B1) |
| adv-N4 | 21904 | `tu` | `ind, adv` | (empty) | `however; but; rather` | (empty) | `grammar` | `ind` | `однако; но; скорее` | class_13/2_adv.md: `\| tu \| however; but; rather \|` |  | approve (B1) |
| adv-N5 | 21905 | `atha` | `ind, adv` | (empty) | `now, then, and then` | (empty) | `grammar` | `ind` | `теперь, затем, и тогда` | class_13/2_adv.md: `\| atha \| now, then, and then \|` |  | approve (B1) |

## a_ptp

Lesson files: docs/bpc/class_14/4_ptp.md

Rows checked: 33

### Coverage

Pattern: a-ptp (-tabba/-itabba and -anīya share one paradigm in the lesson).

| Pattern | Slot | Lesson ending(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| a-ptp | masc nom sg | -**itabbo** / -**anīyo** | covered | 45450 |
| a-ptp | masc/fem/nt acc sg; nt nom sg | -**aṃ** | covered | 4505 |
| a-ptp | masc & nt inst sg | -**ena** | covered | 4509 |
| a-ptp | masc & fem & nt dat sg | -**āya** / -**assa** | covered | 45045, 45454 |
| a-ptp | masc & nt abl sg | -**ā** | covered | 4504 |
| a-ptp | masc & nt abl sg | -**amhā** | missing | new |
| a-ptp | masc & nt abl sg | -**asmā** | missing | new |
| a-ptp | masc & nt abl sg | -**to** | missing | new |
| a-ptp | masc & nt gen sg | -**assa** | covered | 45454 |
| a-ptp | masc & nt loc sg | -**e** / -**amhi** / -**asmiṃ** | covered | 4503, 4506 (asmiṃ as related only) |
| a-ptp | masc & nt voc sg | -**a** / -**ā** | covered | 45457, 4504 |
| a-ptp | masc nom pl, fem nom sg/pl, nt nom pl | -**ā** | covered | 4504 |
| a-ptp | masc & nt acc pl | -**e** | covered | 4503 |
| a-ptp | masc & nt inst/abl pl | -**ehi** | covered | 4502 |
| a-ptp | dat/gen pl | -**ānaṃ** | covered | 45454 (manasikaraṇīyānaṃ row 454545) |
| a-ptp | masc & nt loc pl | -**esu** | covered | 4500 |
| a-ptp | masc & fem voc pl | -**ā** | covered | 4504 |
| a-ptp | nt nom/acc/voc pl | -**āni** | covered | 4507 |
| a-ptp | fem nom/acc/voc pl | -**āyo** | missing | new |
| a-ptp | fem inst/dat/abl/gen/loc sg | -**āya** | covered | 45045 |
| a-ptp | fem loc sg | -**āyaṃ** | missing | new |
| a-ptp | fem voc sg | -**e** | covered | 4503 |
| a-ptp | fem inst/abl pl | -**āhi** | missing | new |
| a-ptp | fem loc pl | -**āsu** | missing | new |

### Findings

None.

### New rows

| F | id | pali | gramma | of | eng | related | decl-con | pattern | native | lesson file: quoted text | note | owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| a_ptp-N1 | 45901 | `karaṇīyamhā` | `masc & nt abl sg` | `karaṇīya` | `from (thing that) should be done` | `karaṇīyā<br>karaṇīyasmā<br>karaṇīyato` | `declension` | `a-ptp` | `из (того, что) следует сделать` | class_14/4_ptp.md: `\| 5.abl \| pac**itabbā** / pac**itabbamhā** / pac**itabbasmā** / pac**itabbato** \|` | covers -amhā, -asmā and -to | approve (B1) |
| a_ptp-N2 | 45902 | `karaṇīyāyo` | `fem nom pl<br>fem acc pl<br>fem voc pl` | `karaṇīya` | `(things that) should be done<br>o (things that) should be done!` | `karaṇīyā` | `declension` | `a-ptp` | `(то, что) следует сделать<br>о (то, что) следует сделать!` | class_14/4_ptp.md: `\| 1.nom \| pac**itabbo** \| pac**itabbā** \| pac**itabbā** \| pac**itabbā** / pac**itabbāyo** \|` |  | approve (B1) |
| a_ptp-N3 | 45903 | `kacchāyaṃ` | `fem loc sg` | `kaccha` | `in (one who) should be spoken to` | `kacchāya` | `declension` | `a-ptp` | `в (той, к которой) следует обратиться` | class_14/4_ptp.md: `\| 7.loc \| pac**itabbe** / pac**itabbamhi** / pac**itabbasmiṃ** \| pac**itabbesu** \| pac**itabbāyaṃ** / pac**itabbāya** \|` |  | approve (B1) |
| a_ptp-N4 | 45904 | `karaṇīyāhi` | `fem instr pl<br>fem abl pl` | `karaṇīya` | `with (things that) should be done<br>from (things that) should be done` | (empty) | `declension` | `a-ptp` | `с (тем, что) следует сделать<br>из (того, что) следует сделать` | class_14/4_ptp.md: `\| 3.inst \| pac**itabbena** \| pac**itabbehi** \| pac**itabbāya** \| pac**itabbāhi** \|` |  | approve (B1) |
| a_ptp-N5 | 45905 | `karaṇīyāsu` | `fem loc pl` | `karaṇīya` | `among (things that) should be done` | (empty) | `declension` | `a-ptp` | `среди (того, что) следует сделать` | class_14/4_ptp.md: `\| 7.loc \| pac**itabbe** / pac**itabbamhi** / pac**itabbasmiṃ** \| pac**itabbesu** \| pac**itabbāyaṃ** / pac**itabbāya** \| pac**itabbāsu** \| pac**itabbe** / pac**itabbamhi** / pac**itabbasmiṃ** \| pac**itabbesu** \|` |  | approve (B1) |

## Owner notes

### 1. Lesson conflict: neuter vocative plural (rule before Phase 4)

`class_9/2_nt.md` gives two forms for the -a neuter voc pl: `| 8.voc | citt**a** / citt**ā** | citt**ā** / citt**āni** |`. Every later -a neuter table gives only `-āni`:

- `class_10/2_prp.md`: `| 8.voc | gaccha**māna** / gaccha**mānā** | gaccha**mānāni** |` and `| 8.voc | gacch**aṃ** / gacch**a** / gacch**ā** | gacch**antāni** |`
- `class_11/2_pp.md`: `| 8.voc | gat**a** / gat**ā** | gat**āni** |`
- `class_11/3_adj.md`: `| 8.voc | dīgh**ā** | dīgh**ā** / dīgh**āyo** | dīgh**āni** |`
- `class_14/4_ptp.md`: the -anīya table has `pac**anīyāni**`; the -tabba table has `pac**itabbāni** /`, with a dangling ` / ` (see note 2), as if a second form was lost.

The findings that depend on this:

- a_nt-1 … a_nt-6 (29029, 29294, 29299 get `voc sg & pl`) follow `class_9/2_nt.md`;
- anta_prp-3 … anta_prp-5 (3603, 3604, 3605 lose `nt voc pl` on `-antā`) follow `class_10/2_prp.md`.

anta_prp 3606–3608 (`-anto` tagged `nt voc pl`) do **not** depend on this: `-anto` is never neuter. The other files (`a_pp`, `a_adj`, `a_ptp`, `ordin`, `mana_prp`) tag `nt voc pl` only on `-āni` forms, so they fit both readings.

Options:

- **A (recommended):** `-ā / -āni` is right (as in `class_9/2_nt.md`). Approve the a_nt findings, reject anta_prp-3 … -5, and treat the later tables as incomplete (a lesson fix, outside this thread). The dangling slash in the -tabba table points the same way. Confidence 6/10: the course is the source of truth, and its own tables disagree.
- **B:** only `-āni` is right. Reject the a_nt findings, approve anta_prp-3 … -5, and treat `citt**ā**` in `class_9/2_nt.md` as a lesson error.

Owner ruling: A (decisions.md D1).

### 2. Suspected lesson-page errors (no change in this thread; `docs/` is read-only here)

- `class_12/3_card.md`: the `ti` table has `t**īni**` (`| 1.nom | t**ayo** | t**isso** | t**īni** |`); the summary table in the same file and DPD have `tīṇi` (`| 3 | ti / (tayo / tisso / tīṇi / te) |`). New row card 41902 uses `tīṇi`.
- `class_8/2_abs_ger.md`: `atika**mma**` (one k). The TSV (18189 atikkamma, 18180 samatikkamma) and DPD have `atikkamma`.
- `class_14/4_ptp.md`, -tabba table, `8.voc` row: the cells `pac**itabbā** /` and `pac**itabbāni** /` end in a dangling ` / `; the -anīya table has no slash there.
- `class_11/3_adj.md`, -ī table: masc abl sg is `ātāp**inā** / ātāp**imhā**` (no `-ismā`, which the nt column has), and `-inaṃ` appears only in nt dat pl. The TSV follows the fuller paradigm in 3920 (`related` tādismā) and 3922 (`tādinaṃ` as masc & nt dat/gen pl). Finding i_adj-7/-8 (3922) follows the lesson as written; reject it if the lesson is the one that is incomplete.
- `class_8/3_fem.md` spells `paṭhavī`; the TSV has `pathavī` (26266). Both spellings exist; no change proposed.

### 3. Placement in Anki (warning only; you move cards by hand)

Whole TSVs whose subdeck is not their lesson's class:

- `abs`, `ger`, `adv_place`: taught in class 8, cards in subdeck 07;
- `inf`: taught in class 9, cards in subdeck 08;
- `roots`: taught in class 3, cards in subdeck 04.

Forms a subagent reported as missing that already have a row in another TSV (no new row drafted):

- `adv_time` `ciraṃ` → `adv.tsv` 2136 (subdeck 13);
- `adv` `kathaṃ`, `kuhiṃ`, `kva` → `adv_interr.tsv` 22022, 22220, 222222 (subdeck 09);
- `adv` `sabbattha`, `parito` → `adv_place.tsv` 1709, 17178 (subdeck 07);
- `adv_place` `kuhiṃ` → `adv_interr.tsv` 22220; `adv_place` `yatra` → `adv.tsv` 2144 (and `related` of 1705 after adv_place-2).

### 4. Questions without a lesson rule

These are not findings (no lesson line decides them). Write a verdict only if you want a change; empty means no change.

| Q | TSV | id | issue | proposed | owner |
| --- | --- | --- | --- | --- | --- |
| Q1 | uu_masc | 1407 | `eng` "those who has perfect knowledge" (lines 1 and 4) | "those who have perfect knowledge" (Russian unaffected) | approve (B2) |
| Q2 | ant | 1530, 1532 | capital `O` in vocative `eng` and `О` in `native`; every other row uses `o` / `о` | lowercase, unless the capital is meant for the address to the Buddha | no change (D11: keep the capital) |
| Q3 | aa_fem | 23234 | `eng` "O Ganges!" with capital O | "o Ganges!" | approve (B2) |
| Q4 | ar2_masc | 13132 | `native` `О, брат!`; file style is `о брат!` | `о брат!` | approve (B2) |
| Q5 | ar_fem | 2800, 2807 | `native` vocative line has no `о` (`мама(ы)!`, `дочь(и)!`) | add `о ` | approve (B2) |
| Q6 | aor | 667 | `related` `nisīdisuṃ`: no lesson ending (`-iṃsu` / `-uṃ`), not a DPD headword | remove it | approve (B2) |
| Q7 | aor | 638 (and 6036 `related`) | `vihāsuṃ`: the `-suṃ` ending is not taught for either aorist type | no change (pattern fixed in aor-5) | no change (B3) |
| Q8 | pr_aor_be | 558, 527 | `atthu`, `hotu` `eng` "may it be!"; lesson imp 3rd sg "he must be" | no change (both are imperative senses) | no change (B3) |
| Q9 | opt | 2409 | `bhāvetha` tagged `opt 2nd pl`; the lesson gives only `-eyyātha` | no change, or drop the `opt 2nd pl` reading | no change (B3) |
| Q10 | ta_pron | 3200, 3202 | `sa` (masc nom sg): the lesson gives only `so` | no change | no change (B3) |
| Q11 | i_adj | 3923 | `tādisu`: short `-isu` is only in the -i (uttari) table, not the -ī table | no change | no change (B3) |
| Q12 | i_card | 4305, 43432, 43435, new 43901 | pattern label `ā card` (with a space); all other labels are hyphenated | rename to `ā-card` in all four (with i_card-2 … -5 this gives `i1-card` / `ā-card`) | approve (D4: rename `ā card` to `ā-card` in 4305, 43432, 43435 and new 43901) |
| Q13 | adv, adv_place | 2117, 2123, 2135, 2137, 2143, 2149, 2150, 2152, 2155, 2156; 1704, 1706, 1708, 171717, 17174, 17175, 17178 | `-so` / `-to` adverbs tagged `abl sg`; the lessons call them suffix formations and give no case | no change | no change (B3) |
| Q14 | aor | i-aor 2nd sg | the alternate ending `-o` (`pac**o**`) has no row; no attested `-o` form was confirmed for a verb in the file | no new row | no change (B3) |
| Q15 | anta_prp | new 36903, 36905 | `gaccha` (voc sg) and `gacchanti` (fem voc sg) have the same form as imp 2nd sg and pr 3rd pl of gacchati | keep, or use another stem (any stem has the same clash) | approve (D10: keep) |
| Q16 | abs, ger | new 19901, 18901 | `akātūna`, `ovariyāna` are the lesson's own examples but rare words | keep | reject (D8: owner removes the rare words) |

### 5. Conventions applied (why some subagent findings were dropped)

- **`related`:** an alternate is added only (a) to cover a missing slot, (b) to repair an asymmetric pair (A lists B, B does not list A), or (c) to complete a non-empty partial list. Multi-slot rows with empty `related` are the file convention and are left empty (dropped: aa_fem 23023, 23239; i_fem 2605, 26266, 26267; 9 opt `-e` alternates; many "related incomplete" notes).
- **Merged `eng` lines:** a row tagged `nom pl<br>acc pl<br>voc pl` may have fewer `eng` lines than tags when the meanings are the same (dropped: i_masc 704, 727, 772, 773, 778; ii_masc 820, 822, 828). A singular gloss on a plural reading is an error (kept: a_masc 305, 306).
- **`sg & pl` tags** (`nom sg & pl`) are used in many files and are not an error (dropped: anta_prp 3637–3639, a_pron 3407).
- **DPD root notation** `√kar 7 o (do, make)` (root, group, sign) is valid (dropped: roots 6661).

### 6. Taught-but-not-drilled and drilled-but-not-taught (information only)

- Untaught forms in the deck (no change): `pr` imperatives of āti/eti/oti verbs (`suṇātu`, `dhāretu`, `karohi`, `suṇohi`, `vadehi`) and oti 1st/3rd pl forms; `vuddhi` `bhāyati` (ī > āy) and `nibbindati`; `fut` `gahessasi`, `gahessati`, `gahessāmi` (an -e base of gaṇhāti the lesson does not show); abs/ger `disvā`, `vineyya`, `abhibhuyya`; `adv_place` `idha`, `iha`, `ittha`, `yato`, `katthaci`; `adv_interr` `nūna`, `kittāvatā`, `kudā`, `kva`; `inf` `kattuṃ`, `vatthuṃ`.
- The -i (uttari) and -ū (vidū) adjective tables of `class_11/3_adj.md` have no TSV (added to "BPC grammar topics with no TSV").

### 7. New ids (79)

Each new row lands in the parent deck "Grammar Pali Class"; move it by hand into its TSV's subdeck after `update_decks.sh`.

- pr: 4991, 4992, 4993, 4994, 4995, 4996, 4997
- pr_aor_be: 5991, 5992, 5993, 5994
- aor: 6901, 6902, 6903
- vuddhi: 8071
- i_masc: 7992
- ii_masc: 8901, 8902
- ar_masc: 12901, 12902, 12903
- ar2_masc: 13901
- uu_masc: 14901
- ant: 15901
- abs: 19901
- ger: 18901, 18902
- adv_place: 17901
- u_fem: 27901
- ar_fem: 28901, 28902, 28903, 28904
- a_nt: 29901
- u_nt: 31901
- adv_interr: 22901, 22902, 22903
- a_pron: 34901, 34902
- mana_prp: 35901, 35902, 35903, 35904
- anta_prp: 36901, 36902, 36903, 36904, 36905, 36906
- a_pp: 37901, 37902
- a_adj: 38901, 38902
- i_adj: 39901, 39902, 39903, 39904, 39905, 39906, 39907, 39908
- u_adj: 40901
- card: 41901, 41902
- i_card: 43901
- ordin: 44901, 44902, 44903
- adv: 21901, 21902, 21903, 21904, 21905
- a_ptp: 45901, 45902, 45903, 45904, 45905


## Done (owner handover, task 4.3)

Applied 2026-11-30: 158 of 166 items (82 cell findings, 76 new rows); rejected by the owner: anta_prp-3…5, i_adj-7/-8, abs 19901, ger 18901, adv_interr 22903. Q1, Q3–Q6 and Q12 applied; all `страстн…` Russian in `i_adj.tsv` replaced by `пылк…` (D12, 14 cells). 38 TSVs changed in `../dpd-db/shared_data/pali_class/grammar/`.

1. **Back up the Anki collection** before the first import with the updater fix (new notes are now created with the right note type; the updater was changed).
2. Run `scripts/bash/update_decks.sh`, then **move these 76 new cards by hand** from the parent deck "Grammar Pali Class" into their TSV's subdeck:
- pr: 4991, 4992, 4993, 4994, 4995, 4996, 4997
- pr_aor_be: 5991, 5992, 5993, 5994
- aor: 6901, 6902, 6903
- vuddhi: 8071
- i_masc: 7992
- ii_masc: 8901, 8902
- ar_masc: 12901, 12902, 12903
- ar2_masc: 13901
- uu_masc: 14901
- ant: 15901
- ger: 18902
- adv_place: 17901
- u_fem: 27901
- ar_fem: 28901, 28902, 28903, 28904
- a_nt: 29901
- u_nt: 31901
- adv_interr: 22901, 22902
- a_pron: 34901, 34902
- mana_prp: 35901, 35902, 35903, 35904
- anta_prp: 36901, 36902, 36903, 36904, 36905, 36906
- a_pp: 37901, 37902
- a_adj: 38901, 38902
- i_adj: 39901, 39902, 39903, 39904, 39905, 39906, 39907, 39908
- u_adj: 40901
- card: 41901, 41902
- i_card: 43901
- ordin: 44901, 44902, 44903
- adv: 21901, 21902, 21903, 21904, 21905
- a_ptp: 45901, 45902, 45903, 45904, 45905
3. **Placement mismatches (warning only):** `abs`, `ger`, `adv_place` sit in subdeck 07 (taught in class 8); `inf` in 08 (class 9); `roots` in 04 (class 3).
4. **dpd-db files to commit (owner commits):**
   - code: `scripts/export/sbs_anki_deck_config.py`, `scripts/export/sbs_anki_updater.py`, `tests/test_sbs_anki_updater_values.py`;
   - data: the 38 changed files under `shared_data/pali_class/grammar/` (`git -C ../dpd-db status --short shared_data/pali_class/grammar`).
5. Suspected lesson-page errors (Owner notes → 2) are untouched; use `edit-all` if you want them fixed.
