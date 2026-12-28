# Group 1 (Anki subdecks 02-04): TSV vs BPC lesson check

Read-only check. Lesson page is the source of truth. Quotes are copied from single lesson lines.

## a_masc.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 302 | related | kāyā<br>kayamhā | kāyā<br>kāyamhā | docs/bpc/class_2/3_decl_nouns.md | `\| 5.abl \| nar**ā** / nar**amhā** / nar**asmā** \| nar**ehi** \|` (stem is kāya, see `of` and pali kāyasmā) | wrong |
| 305 | eng | Brahman<br>from Brahman<br>o Brahman(s)! | Brahmans<br>from Brahman<br>o Brahman(s)! | docs/bpc/class_2/3_decl_nouns.md | `\| 1.nom \| nar**o** \| nar**ā** \|` (nom pl is plural; line 1 is singular) | wrong |
| 306 | eng | teaching<br>from teaching<br>o teaching(s)! | teachings<br>from teaching<br>o teaching(s)! | docs/bpc/class_2/3_decl_nouns.md | `\| 1.nom \| nar**o** \| nar**ā** \|` (same reason; rows 307-309 already have the plural) | wrong |

### Unsure

- 322, 3023, 324, 325, 326 (dat sg + gen sg): `related` is empty, but the lesson gives the dat sg alternate āya (`\| 4.dat \| nar**āya** / nar**assa** \| nar**ānaṃ** \|`). Rows 337-3309, 320, 323 (dat sg only) do list the alternate. Should the shared dat/gen rows carry `āya` forms (e.g. dhammāya)? The lesson does not say how to treat a two-reading cell where the alternate belongs to one reading only.
- 343, 342, 39943 (acc pl + loc sg): `related` empty, while loc sg rows 338-340 list the loc alternates (amhi, asmiṃ). Same question as above.
- 300 vs 301: all consistent with lesson; no issue.

## pr.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 457 | pattern | ati-pr | eti-pr | docs/bpc/class_3/10_root_8.md | `\| 2nd \| tvaṃ dhāre**si** \| you carry \| tumhe dhāre**tha** \| you all carry \|` (of = dhāreti; all other dhāreti/eti rows use eti-pr) | wrong |
| 4054 | pattern | ati-pr | eti-pr | docs/bpc/class_3/10_root_8.md | `\| 2nd \| tvaṃ dhāre**si** \| you carry \| tumhe dhāre**tha** \| you all carry \|` (of = āgameti) | wrong |
| new | row | | āti-pr, pr 3rd pl: jānanti (they know) | docs/bpc/class_3/8_root_5.md | `\| 3rd \| so jānā**ti** \| he knows \| te jāna**nti** \| they know \|` | missing |
| new | row | | āti-pr, pr 1st sg: jānāmi (I know) | docs/bpc/class_3/8_root_5.md | `\| 1st \| ahaṃ jānā**mi** \| I know \| mayaṃ jānā**ma** \| we know \|` | missing |
| new | row | | āti-pr, pr 1st pl: jānāma (we know) | docs/bpc/class_3/8_root_5.md | `\| 1st \| ahaṃ jānā**mi** \| I know \| mayaṃ jānā**ma** \| we know \|` | missing |
| new | row | | eti-pr, pr 1st sg: dhāremi (I carry) | docs/bpc/class_3/10_root_8.md | `\| 1st \| ahaṃ dhāre**mi** \| I carry \| mayaṃ dhāre**ma** \| we carry \|` | missing |
| new | row | | eti-pr, pr 1st pl: dhārema (we carry) | docs/bpc/class_3/10_root_8.md | `\| 1st \| ahaṃ dhāre**mi** \| I carry \| mayaṃ dhāre**ma** \| we carry \|` | missing |
| new | row | | -ayati pr 3rd sg dhārayati / 3rd pl dhārayanti | docs/bpc/class_3/10_root_8.md | `\| 3rd \| dhāraya**ti** \| he carries \| dhāraya**nti** \| they carry \|` | missing |
| new | row | | -ayati pr 2nd sg dhārayasi / 2nd pl dhārayatha | docs/bpc/class_3/10_root_8.md | `\| 2nd \| dhāraya**si** \| you carry \| dhāraya**tha** \| you all carry \|` | missing |
| new | row | | -ayati pr 1st sg dhārayāmi / 1st pl dhārayāma (lengthened ā) | docs/bpc/class_3/10_root_8.md | `\| 1st \| dhāray**āmi** \| I carry \| dhāray**āma** \| we carry \|` | missing |

### Unsure

- oti-pr rows (402, 408, 425, 428, 4034, 432, 436, 4045, 4048, 450, 453, 460, 463, 467, 472): no lesson in the listed set (nor class_4/8_root_7.md) gives a conjugation table for -oti verbs. Only the 3rd sg is taught (`karo + ti \> karoti (he does, makes)`, `suṇo + ti` in 7_root_4). The endings (karomi, karonti, karoma, karosi, karotha) and the imp 2nd sg -hi (karohi, suṇohi) are therefore drilled but not taught by these pages. `related` suṇa in 472 likewise has no lesson support.
- Imperatives of āti/eti verbs (445 suṇātu, 447 paṭibhātu, 448 paṭiggaṇhātu, 446 dhāretu, 420 desetu, 475 vadehi): the lessons give an imperative table only for -ati (`**Conjugation of -ati imp**`). Not taught for āti/eti. In 475 `related` vada (ati-form imp) is questionable for vadeti; the lesson does not settle it.
- 468 `related` vihara: the lesson gives the 2nd sg imperative as `vad**a** / vad**āhi**`, so vihara/viharāhi is consistent; no issue, listed only because 468 (āhi primary) and 470 (a primary) differ in which form is primary.
- The -ayati paradigm (6 slots above) has no row at all and no pattern label in the file. Whether it belongs in ati-pr or needs its own label is the owner's call.

## pr_aor_be.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | atthi-pr, imp 3rd pl: santu (they must be) | docs/bpc/class_4/11_root_as.md | `\| 3rd \| atthu \| he must be \| santu \| they must be \|` | missing |
| new | row | | atthi-pr, imp 2nd sg: āhi (you must be) | docs/bpc/class_4/11_root_as.md | `\| 2nd \| āhi \| you must be \| attha \| you all must be \|` | missing |
| new | row | | āsi-aor-irreg, aor 2nd pl: āsittha (you all were) | docs/bpc/class_4/11_root_as.md | `\| 2nd \| ās**i** \| you were \| ās**ittha** \| you all were \|` | missing |
| new | row | | āsi-aor-irreg, aor 1st pl: āsimha (we were), related āsimhā | docs/bpc/class_4/11_root_as.md | `\| 1st \| ās**iṃ** \| I was \| ās**imha** / ās**imhā** \| we were \|` | missing |

### Unsure

- 558 atthu and 527 hotu: `eng` is "may it be!"; the lesson tables give `he must be` for imp 3rd sg (`\| 3rd \| ho**tu** \| he must be \|`). "may it be!" is a valid sense but does not follow the lesson's person meaning; owner to decide.
- 5055 attha and 522 hotha list both pr 2nd pl and imp 2nd pl: matches the lesson tables (same form), no issue.

## aor.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 607 | related | (empty) | agamamha | docs/bpc/class_4/10_aor.md | `\| 1st \| aṭṭhā**siṃ** \| I stood \| aṭṭha**mha** / aṭṭha**mhā** \| we stood \|` (other 1st pl rows 603, 665, 627, 634 list the alternate) | wrong |
| 635 | pattern | āsi-aor | i-aor | docs/bpc/class_4/10_aor.md | `\| 2nd \| pac**i** / apac**i** / pac**o** / apac**o** \| you cooked \| pac**ittha** / apac**ittha** \| you all cooked \|` (viharittha = vihari + ttha; āsi-aor 2nd pl is -ttha without i) | wrong |
| 639 | pattern | āsi-aor | i-aor | docs/bpc/class_4/10_aor.md | `\| 2nd \| pac**i** / apac**i** / pac**o** / apac**o** \| you cooked \| pac**ittha** / apac**ittha** \| you all cooked \|` | wrong |
| 637 | pattern | i-aor | āsi-aor | docs/bpc/class_4/10_aor.md | `\| 1st \| aṭṭhā**siṃ** \| I stood \| aṭṭha**mha** / aṭṭha**mhā** \| we stood \|` (vihāsiṃ = vihā + siṃ, `of` vihāsi; same type as aṭṭhāsiṃ) | wrong |
| new | row | | i-aor, aor 2nd sg alternate -o (pac**o**), e.g. as related of an i-aor 2nd sg row | docs/bpc/class_4/10_aor.md | `\| 2nd \| pac**i** / apac**i** / pac**o** / apac**o** \| you cooked \| ...` | missing |
| new | row | | esi-aor, aor 2nd pl: ittha (desittha), you all taught | docs/bpc/class_4/10_aor.md | `\| 2nd \| dese**si** \| you taught \| des**ittha** \| you all taught \|` | missing |
| new | row | | esi-aor, aor 1st pl: imha / imhā (desimha / desimhā), we taught | docs/bpc/class_4/10_aor.md | `\| 1st \| dese**siṃ** \| I taught \| des**imha** / des**imhā** \| we taught \|` | missing |
| new | row | | āsi-aor, aor 2nd pl: ttha (aṭṭhattha), you all stood | docs/bpc/class_4/10_aor.md | `\| 2nd \| aṭṭhā**si** \| you stood \| aṭṭha**ttha** \| you all stood \|` | missing |

### Unsure

- 667 nisīdiṃsu `related` nisīdisuṃ: the i-aor 3rd pl alternates in the lesson are iṃsu / uṃ (`pac**iṃsu** / apac**iṃsu** / pac**uṃ** / apac**uṃ**`); -isuṃ is not taught, and DPD has no headword nisīdisuṃ or nisīduṃ (dpd_lookup). Remove or replace? Owner to decide.
- 626 pakkāmuṃ `related` pakkamiṃsu: stem spelling differs (pakkāmi vs pakkamiṃsu). DPD has both pakkāmi and pakkamiṃsu, so it is a real form, but the lesson alternate would be pakkāmiṃsu. Unsure whether the owner wants the DPD-attested form.
- 6036 vihariṃsu `related` vihāsuṃ and 638 vihāsuṃ (pattern i-aor, `related` vihariṃsu): vihāsuṃ (hā + suṃ) is not an ending the lesson teaches for either i-aor (iṃsu / uṃ) or āsi-aor (aṃsu). The pattern label for 638 is therefore unsettled; the lesson does not cover hā-aorists beyond aṭṭhāsi.
- i-aor 3pl rows with `related` empty (628 sammodiṃsu, 669 paccassosuṃ): the lesson gives both iṃsu and uṃ, but the other-ending form may not be attested; not reported as missing.
- 6006 adaṃsu (of adāsi), 601 abbhaññaṃsu: taught only via the aṭṭhaṃsu pattern; consistent.

## roots.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 6661 | explanation | √kar (do, make) 7 o (do, make) > kar + o > karo<br>\nkaro + ti > karoti (he does, makes) | √kar (do, make) > kar + o > karo<br>\nkaro + ti > karoti (he does, makes) | docs/bpc/class_4/8_root_7.md | `√kar (do) \> kar + o \> karo` (the stray "7 o (do, make)" is not in the lesson) | wrong |
| 6611 | explanation | √bhuj (eat) + ṃa > bhuṃja > bhuñja<br>\nbhunja + ti > bhuñjati (he eats, enjoys) | √bhuj (eat) + ṃa > bhujṃa > bhuṃja > bhuñja<br>\nbhuñja + ti > bhuñjati (he eats, enjoys) | docs/bpc/class_4/5_root_2.md | `√bhuj (eat) + ṃa \> bhujṃa \> bhuṃja \> bhuñja` and `bhuñja + ti \> bhuñjati (he eats, enjoys)` (row has typo "bhunja" and drops the bhujṃa step) | wrong |

### Unsure

- 6671 `abbrev` "cs. e, aya": the lesson writes the signs with the strengthening asterisk (`| 8 | \*e, \*aya | ...`); the row's own explanation uses `*e` / `*aya`. Asterisk dropped in `abbrev` deliberately? The lesson does not say.
- 6631 `abbrev` "cs. ṇā, uṇā, ṇo": lesson lists `ṇā (ṇo[^8]) (after vowel) / uṇā (after consonant)`; order differs but content matches. No change proposed.
- 6621 example `√div (shine) + ya > dibba`: matches class_3/5_roots.md; class_4/6_root_3.md adds the step divya. Not an error.

## vuddhi.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 7841 | details | √bhuj + ṃa > bhuṃja > bhuñja | √bhuj + ṃa > bhujṃa > bhuṃja > bhuñja | docs/bpc/class_4/5_root_2.md | `√bhuj (eat) + ṃa \> bhujṃa \> bhuṃja \> bhuñja` | wrong |
| 7861 | details | √yuj + ṃa > yuṃja > yuñja | √yuj + ṃa > yujṃa > yuṃja > yuñja | docs/bpc/class_4/5_root_2.md | `√yuj (join) + ṃa \> yujṃa \> yuṃja \> yuñja` | wrong |
| new | row | | guṇa_vuddhi, ī > ay: √nī + a + ti > nayati (details ī > ay) | docs/bpc/class_4/4_vuddhi.md | `√n**ī** 1 a (lead) \> nī + a \> n**ay**a` and `naya + ti \> nayati (he leads)` | missing |

### Unsure

- 7741 bhāyati (√bhī + a + ti, ī > āy): the vuddhi table gives `| **ī** | **e/ay** | **āy** |`, but no lesson page contains bhāyati or an ī > āy worked example. The rule is stated, the example is not taught.
- 7831 nibbindati (√vid + ṃa + ti > viṃda > vinda > binda): not in any listed lesson (grep of docs/bpc finds no nibbindati); the √vid ṃa-group example and the steps are not taught.
- 7771 / 7781: `example` uses `*a` (√bhū + *a) for both bhāva and bhava; the lesson writes `bhū + a \> bh**av**a \> bh**āv**a (state)` without the asterisk (the asterisk appears in `saṃ + √sar + \*a \> saṃs**ā**ra`). Whether `*` should mark the strengthening in these two rows is not settled by the lesson.
- 7711 `example` "i + a + ti" lacks the root sign (lesson: `**i** + a \> **e**`); other rows use √. Style only.

## i_masc.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 704 | eng | fires<br>o fires! | fires<br>fires<br>o fires! | docs/bpc/class_4/9_masc_i.md | `\| 1.nom \| agg**i** \| agg**ī** / agg**ayo** \|` (3 tags nom pl, acc pl, voc pl but 2 eng lines; a_masc rows 305-309 use one line per reading) | wrong |
| 727 | eng | relatives<br>o relatives! | relatives<br>relatives<br>o relatives! | docs/bpc/class_4/9_masc_i.md | `\| 2.acc \| agg**iṃ** \| agg**ī** / agg**ayo** \|` | wrong |
| 772 | eng | householders<br>o householders! | householders<br>householders<br>o householders! | docs/bpc/class_4/9_masc_i.md | `\| 2.acc \| agg**iṃ** \| agg**ī** / agg**ayo** \|` | wrong |
| 773 | eng | householders<br>o householders! | householders<br>householders<br>o householders! | docs/bpc/class_4/9_masc_i.md | `\| 8.voc \| agg**i** \| agg**ī** / agg**ayo** \|` | wrong |
| 778 | eng | seers<br>o seers! | seers<br>seers<br>o seers! | docs/bpc/class_4/9_masc_i.md | `\| 8.voc \| agg**i** \| agg**ī** / agg**ayo** \|` | wrong |
| new | row | | i-masc, loc pl: isu / īsu (e.g. aggisu / aggīsu, amongst fires) | docs/bpc/class_4/9_masc_i.md | `\| 7.loc \| agg**imhi** / agg**ismiṃ** \| agg**isu** / agg**īsu** \|` | missing |

### Unsure

- 704, 727, 772, 773, 778: the `eng` merge of nom pl and acc pl into one line is a deliberate-looking style (same in all five rows) but breaks the "one line per reading" rule; if the owner wants it kept, drop these five findings. The `native` column has the same two-line shape and would need the same change.
- 7007 añjalismiṃ, 722 maṇimhi, 732/733 samādhimhi/-smiṃ: loc sg alternates match the lesson; no issue.

---

# Main-agent verification (task 2.3)

Quote check: 35 of 36 verbatim (backtick segments). The aor "2nd sg -o" quote ends in `...`; its text up to there is verbatim. Each TSV row re-read.

## Kept

| TSV | id | column | change | native | note |
| --- | --- | --- | --- | --- | --- |
| a_masc | 302 | related | `kāyā<br>kayamhā` → `kāyā<br>kāyamhā` | — | spelling; stem `kāya` |
| a_masc | 305 | eng | line 1 `Brahman` → `Brahmans` | line 1 `Брахман` → `Брахманы` | line 1 is the nom pl reading; 307 has `bodies` |
| a_masc | 306 | eng | line 1 `teaching` → `teachings` | line 1 `преподавание` → `преподавания` | same |
| pr | 457, 4054 | pattern | `ati-pr` → `eti-pr` | — | `dhāretha`, `āgametha`: -e base (class_3/10_root_8.md) |
| pr | 405 | related | (empty) → `dhārayati` | — | lesson -aya table `dhāraya**ti**` |
| pr | 457 | related | (empty) → `dhārayatha` | — | lesson `dhāraya**tha**` |
| aor | 607 | related | (empty) → `agamamha` | — | lesson `aṭṭha**mha** / aṭṭha**mhā**`; sister 1st pl rows list it |
| aor | 635, 639 | pattern | `āsi-aor` → `i-aor` | — | `of` = vihari / vimucci; `-ittha` is the i-aor 2nd pl |
| aor | 637 | pattern | `i-aor` → `āsi-aor` | — | `vihāsiṃ`, `of` vihāsi; like `aṭṭhā**siṃ**` |
| aor | 638 | pattern | `i-aor` → `āsi-aor` | — | added by main agent: same `of` (`vihāsi`) as 637 |
| roots | 6611 | explanation | `√bhuj (eat) + ṃa > bhuṃja > bhuñja<br>\nbhunja + ti …` → `√bhuj (eat) + ṃa > bhujṃa > bhuṃja > bhuñja<br>\nbhuñja + ti …` | — | lesson class_4/5_root_2.md; typo `bhunja` |
| vuddhi | 7841 | details | `√bhuj + ṃa > bhuṃja > bhuñja` → `√bhuj + ṃa > bhujṃa > bhuṃja > bhuñja` | — | lesson step; sister row 7851 shows `hisṃa` |
| vuddhi | 7861 | details | `√yuj + ṃa > yuṃja > yuñja` → `√yuj + ṃa > yujṃa > yuṃja > yuñja` | — | same |

## New rows (drafted)

Grammar layout:

| TSV | id | pali | gramma | of | eng | related | decl-con | pattern | native |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| pr | 4991 | jānanti | pr 3rd pl | jānāti | they know | | conjugation | āti-pr | они знают |
| pr | 4992 | jānāmi | pr 1st sg<br>imp 1st sg | jānāti | I (must) know | | conjugation | āti-pr | Я (должен) знать |
| pr | 4993 | jānāma | pr 1st pl<br>imp 1st pl | jānāti | we (must) know | | conjugation | āti-pr | мы (должны) знать |
| pr | 4994 | dhāremi | pr 1st sg<br>imp 1st sg | dhāreti | I (must) hold up | dhārayāmi | conjugation | eti-pr | Я (должен) поднять |
| pr | 4995 | dhārema | pr 1st pl<br>imp 1st pl | dhāreti | we (must) hold up | dhārayāma | conjugation | eti-pr | мы (должны) поднять |
| pr | 4996 | dhārayanti | pr 3rd pl | dhāreti | they hold up | dhārenti | conjugation | eti-pr | они поднимают |
| pr | 4997 | dhārayasi | pr 2nd sg | dhāreti | you hold up | dhāresi | conjugation | eti-pr | ты поднимаешь |
| pr_aor_be | 5991 | santu | imp 3rd pl | atthi | they must be | | conjugation | atthi-pr | они должны быть |
| pr_aor_be | 5992 | āhi | imp 2nd sg | atthi | you must be | | conjugation | atthi-pr | ты должен быть |
| pr_aor_be | 5993 | āsittha | aor 2nd pl | āsi | you all were | | conjugation | āsi-aor-irreg | вы все были |
| pr_aor_be | 5994 | āsimha | aor 1st pl | āsi | we were | āsimhā | conjugation | āsi-aor-irreg | мы были |
| aor | 6901 | desittha | aor 2nd pl | desesi | you all taught | | conjugation | esi-aor | вы все учили |
| aor | 6902 | desimha | aor 1st pl | desesi | we taught | desimhā | conjugation | esi-aor | мы учили |
| aor | 6903 | aṭṭhattha | aor 2nd pl | aṭṭhāsi | you all stood | | conjugation | āsi-aor | вы все стояли |
| i_masc | 7992 | aggīsu | loc pl | aggi | amongst fires | aggisu | declension | i-masc | среди огней |

Sandhi layout:

| TSV | id | example | sandhi | details | result | meeting | pattern |
| --- | --- | --- | --- | --- | --- | --- | --- |
| vuddhi | 8071 | √nī + a + ti | nayati | ī > ay | ay | ī | guṇa_vuddhi |

- The six -ayati slots are covered by 2 `related` additions (405, 457) plus `related` on 4994, 4995 and two new -aya rows (4996, 4997), instead of six new rows.
- `i_masc` pattern label to be confirmed against the file at 2.3 verify.

## Dropped

- roots 6661 "garbled `7 o`": `√kar 7 o (do, make)` is DPD root notation (root, group, sign); the lesson uses the same notation (`√n**ī** 1 a (lead)` in class_4/4_vuddhi.md). Not an error.
- i_masc 704, 727, 772, 773, 778 (fewer `eng` lines than tags): file convention, identical meanings share one line (nom pl / acc pl both "fires").
- aor i-aor 2nd sg `-o`: no common attested `-o` form could be confirmed for a word in the file; listed in owner notes instead of guessing a form.

## Other errors / questions (owner notes)

- pr_aor_be 558 `atthu`, 527 `hotu`: `eng` "may it be!"; lesson imperative "he must be". Not changed (both are imperative senses).
- aor 667: `related` `nisīdisuṃ` is no lesson ending (`-iṃsu` / `-uṃ`) and not a DPD headword. Likely an error; owner to confirm removal.
- Map: `vuddhi` metathesis rows (bhuñjati, yuñjati, hiṃsati, nibbindati) are taught in `class_4/5_root_2.md`, which was not in the map's lesson list for `vuddhi`.
- Untaught forms (no change): `pr` imperatives of āti/eti/oti verbs (`suṇātu`, `dhāretu`, `karohi`, `suṇohi`, `vadehi`), oti 1st/3rd pl forms; `vuddhi` `bhāyati` (ī > āy) and `nibbindati`.
