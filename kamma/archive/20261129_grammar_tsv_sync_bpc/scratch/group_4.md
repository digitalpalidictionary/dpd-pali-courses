# Group 4: grammar TSV check (read-only report)

## ta_pron.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 32320 | related | tasānaṃ | tāsānaṃ | docs/bpc/class_10/3_pron.md | 4.dat \| t**assā** \| t**āsaṃ** / t**āsānaṃ** | wrong |
| 323232 | pali | tasānaṃ | tāsānaṃ | docs/bpc/class_10/3_pron.md | 4.dat \| t**assā** \| t**āsaṃ** / t**āsānaṃ** | wrong |

### Unsure

- 3200 / 3202 (sa, so related): the form `sa` is not taught — the lesson gives only `s**o**` for masc nom sg; see the masc table line `1.nom | s**o** | t**e**`. Drilled form with no lesson support; keep or drop is an owner decision.
- 3224 (tesaṃ, related tesānaṃ): the lesson gives `tesānaṃ` only in the neuter table (`4.dat | t**assa** | t**esaṃ** / t**esānaṃ**`), not in the masc table (`4.dat | t**assa** | t**esaṃ**`), yet the row is tagged `masc & nt`. Valid for nt only — the lesson does not say whether `related` must hold for every reading of a multi-reading row.
- Many rows (e.g. 3206, 32324, 3223): `eng` has more lines than `gramma` has readings because the gender-specific renderings (him/her/that) are listed per gender. The lesson does not settle this layout; checked as a convention, not as an error.

## ima_pron.tsv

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

### Unsure

- 33333 imāsaṃ: `eng` says `to these` for fem dat pl, while the other dat rows say `for` (e.g. 3320 `for these`); both are valid renderings of the dative, so I did not report it, but the file is not uniform.

## a_pron.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 3407 | gramma | fem nom sg & pl<br>fem acc pl | fem nom sg<br>fem nom pl<br>fem acc pl | docs/bpc/class_10/3_pron.md | 1.nom \| y**ā** \| y**ā** / y**āyo** | wrong |
| new | row |  | fem nom pl, fem acc pl: yāyo (alt yā) | docs/bpc/class_10/3_pron.md | 1.nom \| y**ā** \| y**ā** / y**āyo** | missing |
| new | row |  | nt nom sg, nt acc sg: yad (alt yaṃ) | docs/bpc/class_10/3_pron.md | 1.nom \| y**aṃ** / y**ad** \| y**e** / y**āni** | missing |

### Unsure

- 3407 yā: single `eng` line `whichever` serves three readings (nom sg, nom pl, acc pl); consistent with the file's convention of merging equal lines, so no change proposed beyond the tag style.

## mana_prp.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 3506 | gramma | fem nom sg<br>masc & fem & nt nom pl<br>fem acc pl<br>macs & nt abl sg<br>masc & nt voc sg<br>masc & fem voc pl | fem nom sg<br>masc & fem & nt nom pl<br>fem acc pl<br>masc & nt abl sg<br>masc & nt voc sg<br>masc & fem voc pl | docs/bpc/class_10/2_prp.md | 5.abl \| gaccha**mānā** / gaccha**mānamhā** / gaccha**mānasmā** \| gaccha**mānehi** | wrong |
| 3507 | gramma | fem nom sg<br>masc & fem & nt nom pl<br>fem acc pl<br>macs & nt abl sg<br>masc & nt voc sg<br>masc & fem voc pl | fem nom sg<br>masc & fem & nt nom pl<br>fem acc pl<br>masc & nt abl sg<br>masc & nt voc sg<br>masc & fem voc pl | docs/bpc/class_10/2_prp.md | 5.abl \| gaccha**mānā** / gaccha**mānamhā** / gaccha**mānasmā** \| gaccha**mānehi** | wrong |
| 3505 | gramma | fem nom sg<br>masc & fem & nt nom pl<br>fem acc pl<br>macs & nt abl sg<br>masc & nt voc sg<br>masc & fem voc pl | fem nom sg<br>masc & fem & nt nom pl<br>fem acc pl<br>masc & nt abl sg<br>masc & nt voc sg<br>masc & fem voc pl | docs/bpc/class_10/2_prp.md | 5.abl \| gaccha**mānā** / gaccha**mānamhā** / gaccha**mānasmā** \| gaccha**mānehi** | wrong |
| new | row |  | masc & nt abl sg: mānamhā, mānasmā (alt mānā) | docs/bpc/class_10/2_prp.md | 5.abl \| gaccha**mānā** / gaccha**mānamhā** / gaccha**mānasmā** \| gaccha**mānehi** | missing |
| new | row |  | masc & nt loc pl: mānesu | docs/bpc/class_10/2_prp.md | 7.loc \| gaccha**māne** / gaccha**mānamhi** / gaccha**mānasmiṃ** \| gaccha**mānesu** | missing |
| new | row |  | fem inst pl, fem abl pl: mānāhi | docs/bpc/class_10/2_prp.md | 3.inst \| gaccha**mānāya** \| gaccha**mānāhi** | missing |
| new | row |  | fem loc sg: mānāyaṃ (alt mānāya) | docs/bpc/class_10/2_prp.md | 7.loc \| gaccha**mānāya** / gaccha**mānāyaṃ** \| gaccha**mānāsu** | missing |

### Unsure

- 3525 caramāno: `eng` says `falling away` but the stem is `caramāna` (lesson: `cara**māna**` walking); lexical gloss, not checked per the brief — likely a copy from 3522 cavamāne.
- Passive -māna rows (ḍayhamāna, haññamāna, samanubhāsiyamāna, samanuggāhiyamāna, vuccamāna): taught in class_13/4_pprp.md only as formation (`passive base + māna / nta > passive present participle`); the declension is taken from the -māna tables of class_10/2_prp.md, which the pprp page does not repeat. All such rows match those tables.

## anta_prp.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 3620 | pali | ājānantena | ajānantena | docs/bpc/class_10/2_prp.md | 3.inst \| gacch**atā** / gacch**antena** \| gacch**antehi** | wrong |
| 3649 | pali | ājānantīhi | ajānantīhi | docs/bpc/class_10/2_prp.md | 3.inst \| gaccha**ntiyā** \| gaccha**ntīhi** | wrong |
| 3605 | gramma | masc & nt nom pl<br>masc & nt voc pl | masc & nt nom pl<br>masc voc pl | docs/bpc/class_10/2_prp.md | 8.voc \| gacch**aṃ** / gacch**a** / gacch**ā** \| gacch**anto** / gacch**antā** | wrong |
| 3604 | gramma | masc & nt nom pl<br>masc & nt voc pl | masc & nt nom pl<br>masc voc pl | docs/bpc/class_10/2_prp.md | 8.voc \| gacch**aṃ** / gacch**a** / gacch**ā** \| gacch**anto** / gacch**antā** | wrong |
| 3603 | gramma | masc & nt nom pl<br>masc & nt voc pl | masc & nt nom pl<br>masc voc pl | docs/bpc/class_10/2_prp.md | 8.voc \| gacch**aṃ** / gacch**a** / gacch**ā** \| gacch**anto** / gacch**antā** | wrong |
| 3608 | gramma | masc nom sg<br>masc nom pl<br>masc & nt voc pl | masc nom sg<br>masc nom pl<br>masc voc pl | docs/bpc/class_10/2_prp.md | 8.voc \| gacch**aṃ** / gacch**a** / gacch**ā** \| gacch**anto** / gacch**antā** | wrong |
| 3607 | gramma | masc nom sg<br>masc nom pl<br>masc & nt voc pl | masc nom sg<br>masc nom pl<br>masc voc pl | docs/bpc/class_10/2_prp.md | 8.voc \| gacch**aṃ** / gacch**a** / gacch**ā** \| gacch**anto** / gacch**antā** | wrong |
| 3606 | gramma | masc nom sg<br>masc nom pl<br>masc & nt voc pl | masc nom sg<br>masc nom pl<br>masc voc pl | docs/bpc/class_10/2_prp.md | 8.voc \| gacch**aṃ** / gacch**a** / gacch**ā** \| gacch**anto** / gacch**antā** | wrong |
| 3639 | gramma | fem nom sg & pl<br>fem acc pl<br>fem voc sg & pl | fem nom sg<br>fem nom pl<br>fem acc pl<br>fem voc sg<br>fem voc pl | docs/bpc/class_10/2_prp.md | 1.nom \| gaccha**ntī** \| gaccha**ntī** / gaccha**ntiyo** | wrong |
| 3637 | gramma | fem nom sg & pl<br>fem acc pl<br>fem voc sg & pl | fem nom sg<br>fem nom pl<br>fem acc pl<br>fem voc sg<br>fem voc pl | docs/bpc/class_10/2_prp.md | 1.nom \| gaccha**ntī** \| gaccha**ntī** / gaccha**ntiyo** | wrong |
| 3638 | gramma | fem nom sg & pl<br>fem acc pl<br>fem voc sg & pl | fem nom sg<br>fem nom pl<br>fem acc pl<br>fem voc sg<br>fem voc pl | docs/bpc/class_10/2_prp.md | 1.nom \| gaccha**ntī** \| gaccha**ntī** / gaccha**ntiyo** | wrong |
| new | row |  | masc & nt abl sg: antamhā, antasmā (alt atā) | docs/bpc/class_10/2_prp.md | 5.abl \| gacch**atā** / gacch**antamhā** / gacch**antasmā** \| gacch**antehi** | missing |
| new | row |  | masc & nt loc sg: antamhi, antasmiṃ (alt ante) | docs/bpc/class_10/2_prp.md | 7.loc \| gacch**ante** / gacch**antamhi** / gacch**antasmiṃ** \| gacch**antesu** | missing |
| new | row |  | masc & nt voc sg: a, ā (alt aṃ) | docs/bpc/class_10/2_prp.md | 8.voc \| gacch**aṃ** / gacch**a** / gacch**ā** \| gacch**antāni** | missing |
| new | row |  | fem loc sg: ntiyaṃ (alt ntiyā) | docs/bpc/class_10/2_prp.md | 7.loc \| gaccha**ntiyā** / gaccha**ntiyaṃ** \| gaccha**ntīsu** | missing |
| new | row |  | fem voc sg: nti (alt ntī) | docs/bpc/class_10/2_prp.md | 8.voc \| gaccha**nti** / gaccha**ntī** \| gaccha**ntī** / gaccha**ntiyo** | missing |
| new | row |  | nt nom pl, nt acc pl, nt voc pl: antāni (alt antā / ante) | docs/bpc/class_10/2_prp.md | 1.nom \| gacch**aṃ** \| gacch**antā** / gacch**antāni** | missing |

### Unsure

- 3639 / 3637 / 3638: the `nom sg & pl` style is also used in a_pron.tsv (3407); changing it to separate readings is proposed in Findings only because the same file lists separate readings elsewhere (e.g. 36436 `fem nom pl<br>fem acc pl<br>fem voc pl`).
- Paradigm cited: class_10/2_prp.md tables for masc/fem/nt -anta and -ntī; no earlier paradigm needed (the page gives full tables).

## a_pp.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row |  | masc & nt abl sg: amhā, asmā (alt ā) | docs/bpc/class_11/2_pp.md | 5.abl \| gat**ā** / gat**amhā** / gat**asmā** \| gat**ehi** | missing |
| new | row |  | masc & nt voc sg: a (alt ā) | docs/bpc/class_11/2_pp.md | 8.voc \| gat**a** / gat**ā** \| gat**ā** | missing |

### Unsure

- 3738 vimuttasmiṃ: `eng` is `in liberated` without a noun placeholder, unlike the other rows (`in (something) exhausted`); a style gap, not a grammatical error.
- Paradigm: class_11/2_pp.md gives the three full -a / -ā / -aṃ tables itself (it says `just like nouns ending in -a`); no other file used.

## a_adj.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row |  | fem inst pl, fem abl pl: āhi | docs/bpc/class_11/3_adj.md | 3.inst \| dīgh**ehi** \| dīgh**āhi** \| dīgh**ehi** | missing |
| new | row |  | fem loc pl: āsu | docs/bpc/class_11/3_adj.md | 7.loc \| dīgh**esu** \| dīgh**āsu** \| dīgh**esu** | missing |

### Unsure

- Paradigm: class_11/3_adj.md `Adjectives ending in -a` singular and plural tables (links to class_2/3_decl_nouns.md, class_7/2_fem_aa.md, class_9/2_nt.md; the page tables were used and match).

## i_adj.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 39039 | gramma | masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc voc sg<br>nt voc pl | masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc & fem voc sg | docs/bpc/class_11/3_adj.md | 8.voc \| ātāp**ino** \| ātāp**iniyo** \| ātāp**īni** | wrong |
| 39039 | eng | ardent (thing)<br>ardent (things)<br>o ardent (thing(s))! | ardent (thing)<br>ardent (things)<br>o ardent (thing)! | docs/bpc/class_11/3_adj.md | 8.voc \| ātāp**ino** \| ātāp**iniyo** \| ātāp**īni** | wrong |
| 3909 | gramma | masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc voc sg<br>nt voc pl | masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc & fem voc sg | docs/bpc/class_11/3_adj.md | 8.voc \| ātāp**ino** \| ātāp**iniyo** \| ātāp**īni** | wrong |
| 3909 | eng | (one) of such view<br>(those) of such view<br>o (one) of such view!<br>o (those) of such view! | (one) of such view<br>(those) of such view<br>o (one) of such view! | docs/bpc/class_11/3_adj.md | 8.voc \| ātāp**ino** \| ātāp**iniyo** \| ātāp**īni** | wrong |
| 39395 | gramma | masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc voc sg<br>nt voc pl | masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc & fem voc sg | docs/bpc/class_11/3_adj.md | 8.voc \| ātāp**ino** \| ātāp**iniyo** \| ātāp**īni** | wrong |
| 39395 | eng | (one) who easily gets<br>(those) who easily get<br>o (one) who easily gets!<br>o (those) who easily get! | (one) who easily gets<br>(those) who easily get<br>o (one) who easily gets! | docs/bpc/class_11/3_adj.md | 8.voc \| ātāp**ino** \| ātāp**iniyo** \| ātāp**īni** | wrong |
| 3922 | gramma | masc acc sg<br>masc & nt dat pl<br>masc & nt gen pl | masc acc sg<br>nt dat pl | docs/bpc/class_11/3_adj.md | 4.dat \| ātāp**īnaṃ** \| ātāp**inīnaṃ** \| ātāp**īnaṃ** / ātāp**inaṃ** | wrong |
| 3922 | eng | (one) of such character<br>for (those) of such character<br>of (those) of such character | (one) of such character<br>for (those) of such character | docs/bpc/class_11/3_adj.md | 6.gen \| ātāp**īnaṃ** \| ātāp**inīnaṃ** \| ātāp**īnaṃ** | wrong |
| 3902 | gramma | nt nom sg<br>masc & nt acc sg<br>nt voc sg | nt nom sg<br>masc & nt acc sg | docs/bpc/class_11/3_adj.md | 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** | wrong |
| 3902 | eng | ardent (thing)<br>o ardent (thing)! | ardent (thing) | docs/bpc/class_11/3_adj.md | 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** | wrong |
| 39390 | gramma | nt nom sg<br>masc & nt acc sg<br>nt voc sg | nt nom sg<br>masc & nt acc sg | docs/bpc/class_11/3_adj.md | 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** | wrong |
| 39390 | eng | (one) of such view<br>o (one) of such view! | (one) of such view | docs/bpc/class_11/3_adj.md | 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** | wrong |
| 39396 | gramma | nt nom sg<br>masc & nt acc sg<br>nt voc sg | nt nom sg<br>masc & nt acc sg | docs/bpc/class_11/3_adj.md | 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** | wrong |
| 39396 | eng | (one) who easily gets<br>o (one) who easily gets! | (one) who easily gets | docs/bpc/class_11/3_adj.md | 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** | wrong |
| 3900 | gramma | nt nom sg<br>nt acc sg<br>nt voc sg | nt nom sg<br>nt acc sg<br>masc & nt voc sg | docs/bpc/class_11/3_adj.md | 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** | wrong |
| 3908 | gramma | nt nom sg<br>nt acc sg<br>nt voc sg | nt nom sg<br>nt acc sg<br>masc & nt voc sg | docs/bpc/class_11/3_adj.md | 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** | wrong |
| 3924 | gramma | nt nom pl<br>nt acc pl<br>masc loc sg<br>nt voc pl | masc & nt loc sg | docs/bpc/class_11/3_adj.md | 7.loc \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \| ātāp**iniyā** / ātāp**iniyaṃ** \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** | wrong |
| 3924 | eng | famous (ones)<br>in famous (one)<br>o famous (ones)! | in famous (one) | docs/bpc/class_11/3_adj.md | 7.loc \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \| ātāp**iniyā** / ātāp**iniyaṃ** \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** | wrong |
| 3924 | related |  | yasassimhi<br>yasassismiṃ | docs/bpc/class_11/3_adj.md | 7.loc \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \| ātāp**iniyā** / ātāp**iniyaṃ** \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** | wrong |
| 39394 | related | jegucchimhi | jegucchimhi<br>jegucchini | docs/bpc/class_11/3_adj.md | 7.loc \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \| ātāp**iniyā** / ātāp**iniyaṃ** \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** | wrong |
| new | row |  | masc & nt inst pl, masc & nt abl pl: īhi | docs/bpc/class_11/3_adj.md | 3.inst \| ātāp**īhi** \| ātāp**inīhi** \| ātāp**īhi** | missing |
| new | row |  | fem inst pl, fem abl pl: inīhi | docs/bpc/class_11/3_adj.md | 3.inst \| ātāp**īhi** \| ātāp**inīhi** \| ātāp**īhi** | missing |
| new | row |  | masc & nt dat sg, masc & nt gen sg: issa (alt ino) | docs/bpc/class_11/3_adj.md | 4.dat \| ātāp**ino** / ātāp**issa** \| ātāp**iniyā** \| ātāp**ino** / ātāp**issa** | missing |
| new | row |  | fem acc sg: iniṃ | docs/bpc/class_11/3_adj.md | 2.acc \| ātāp**inaṃ** / ātāp**iṃ** \| ātāp**iniṃ** \| ātāp**i** / ātāp**iṃ** | missing |
| new | row |  | fem dat pl, fem gen pl: inīnaṃ | docs/bpc/class_11/3_adj.md | 4.dat \| ātāp**īnaṃ** \| ātāp**inīnaṃ** \| ātāp**īnaṃ** / ātāp**inaṃ** | missing |
| new | row |  | fem loc sg: iniyaṃ (alt iniyā) | docs/bpc/class_11/3_adj.md | 7.loc \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \| ātāp**iniyā** / ātāp**iniyaṃ** \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** | missing |
| new | row |  | fem loc pl: inīsu | docs/bpc/class_11/3_adj.md | 7.loc \| ātāp**īsu** \| ātāp**inīsu** \| ātāp**īsu** | missing |
| new | row |  | nt nom pl, nt acc pl, nt voc pl: īni (alt ī) | docs/bpc/class_11/3_adj.md | 1.nom \| ātāp**ī** / ātāp**ino** \| ātāp**iniyo** / ātāp**inī** \| ātāp**īni** / ātāp**ī** | missing |

### Unsure

- 3923 tādisu (masc & nt loc pl): the ī-adjective table gives only `7.loc | ātāp**īsu** | ātāp**inīsu** | ātāp**īsu** |`; the short form `isu` appears only in the -i (uttari) table (`7.loc | uttar**isu** / uttar**īsu** | uttar**isu** / uttar**īsu** | uttar**isu** / uttar**īsu**`). The row has no related `tādīsu`. The lesson does not say whether short -isu is valid for -ī stems (class_4/9_masc_i.md `agg**isu** / agg**īsu**` is an -i noun).
- 3920 tādimhā (masc & nt abl sg, related tādinā, tādismā): `ismā` is given in the lesson only for neuter (`5.abl | ātāp**inā** / ātāp**imhā** | ātāp**iniyā** | ātāp**inā** / ātāp**imhā** / ātāp**ismā** |`), not for masc. Valid for the nt reading; the lesson does not say whether `related` must hold for every reading.
- 3900 / 3908 (ātāpi, evaṃdiṭṭhi, related ātāpiṃ / evaṃdiṭṭhiṃ): if `masc & nt voc sg` is adopted, the related form `-iṃ` is valid for nom/acc sg but not for voc sg (voc is only `i` / `ī`); the lesson does not say how `related` should behave across mixed readings.
- The -i (uttari) table and the -ū (vidū) table of class_11/3_adj.md are not drilled by i_adj.tsv or u_adj.tsv (all rows have stems -ī or -u). Not reported as missing because the pattern labels are `ī-adj` and `u-adj`; confirm that no other TSV drills them.
- Paradigm: class_11/3_adj.md `Adjectives ending in -ī` singular and plural tables (links to class_5/4_masc_ii.md, class_8/3_fem.md, class_9/2_nt.md).

## u_adj.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 40407 | gramma | masc & fem & nt acc sg | nt nom sg<br>masc & fem & nt acc sg | docs/bpc/class_11/3_adj.md | 1.nom \| bah**u** \| bah**u** \| bah**u** / bah**uṃ** | wrong |
| 400940 | gramma | masc & fem & nt acc sg | nt nom sg<br>masc & fem & nt acc sg | docs/bpc/class_11/3_adj.md | 1.nom \| bah**u** \| bah**u** \| bah**u** / bah**uṃ** | wrong |
| 4007 | gramma | masc dat pl | masc & nt dat pl<br>masc & nt gen pl | docs/bpc/class_11/3_adj.md | 4.dat \| bah**ūnaṃ** / bah**unnaṃ** \| bah**ūnaṃ** \| bah**ūnaṃ** / bah**unnaṃ** | wrong |
| 4007 | eng | for large (things) | for large (things)<br>of large (things) | docs/bpc/class_11/3_adj.md | 6.gen \| bah**ūnaṃ** / bah**unnaṃ** \| bah**ūnaṃ** \| bah**ūnaṃ** / bah**unnaṃ** | wrong |
| 4022 | gramma | fem loc pl | masc loc pl | docs/bpc/class_11/3_adj.md | 7.loc \| bah**ūsu** / bah**usu** \| bah**ūsu** \| bah**ūsu** | wrong |
| new | row |  | fem nom pl, fem acc pl, fem voc pl: uyo (alt ū) | docs/bpc/class_11/3_adj.md | 1.nom \| bah**ū** / bah**avo** \| bah**ū** / bah**uyo** \| bah**ū** / bah**ūni** | missing |

### Unsure

- 4022 vaggusu: `eng` uses `amongst` while all other loc pl rows use `among`; harmless.
- The -ū (vidū) table is not drilled; see i_adj.tsv note.
- Paradigm: class_11/3_adj.md `Adjectives ending in -u` singular and plural tables (links to class_6/2_masc_u.md, class_8/3_fem.md, class_9/2_nt.md).

---

# Main-agent verification (task 2.3)

Quote check: 67 of 67 verbatim. Each TSV row re-read against the class_10/2_prp.md and class_11/3_adj.md tables.

## Kept

| TSV | id | column | change | native | note |
| --- | --- | --- | --- | --- | --- |
| ta_pron | 32320 | related | `tasānaṃ` → `tāsānaṃ` | — | lesson `t**āsaṃ** / t**āsānaṃ**` |
| ta_pron | 323232 | pali | `tasānaṃ` → `tāsānaṃ` | — | same |
| mana_prp | 3505, 3506, 3507 | gramma | `macs & nt abl sg` → `masc & nt abl sg` | — | typo |
| anta_prp | 3620 | pali | `ājānantena` → `ajānantena` | — | `of` = ajānanta |
| anta_prp | 3649 | pali | `ājānantīhi` → `ajānantīhi` | — | same |
| anta_prp | 3603, 3604, 3605 | gramma | `masc & nt voc pl` → `masc voc pl` | — | lesson nt voc pl `gacch**antāni**` only; **conflict:** see owner notes |
| anta_prp | 3606, 3607, 3608 | gramma | `masc & nt voc pl` → `masc voc pl` | — | same |
| i_adj | 39039 | gramma / eng | tags → `masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc & fem voc sg`; line 3 `o ardent (thing(s))!` → `o ardent (thing)!` | line 3 `о страстный (вещь(и))!` → `о страстная (вещь)!` | lesson nt voc pl `ātāp**īni**` only; fem voc sg `ātāp**ī** / ātāp**inī**` |
| i_adj | 3909 | gramma / eng | tags as 39039; drop eng line 4 `o (those) of such view!` | drop line 4 `о (те) с таким мнением!` | same |
| i_adj | 39395 | gramma / eng | tags as 39039; drop eng line 4 `o (those) who easily get!` | drop line 4 `о (те), кто легко получают!` | same |
| i_adj | 3922 | gramma / eng | `masc acc sg<br>masc & nt dat pl<br>masc & nt gen pl` → `masc acc sg<br>nt dat pl`; drop eng line 3 | drop native line 3 | lesson `-inaṃ` only in nt dat pl (`ātāp**īnaṃ** / ātāp**inaṃ**`); **suspected lesson gap**, see owner notes |
| i_adj | 3902, 39390, 39396 | gramma / eng | drop `<br>nt voc sg` and eng line 2 (`o … !`) | drop native line 2 | lesson nt voc sg `ātāp**i**` only |
| i_adj | 3900, 3908 | gramma | `nt voc sg` → `masc & nt voc sg` | — | lesson masc voc sg `ātāp**i** / ātāp**ī**` |
| i_adj | 3924 | gramma / eng / related | → `masc & nt loc sg` / `in famous (one)` / `yasassimhi<br>yasassismiṃ` | → `в знаменитом (одном)` | `-ini` is loc sg; nt pl is `-īni`. Alternative: keep tags, change `pali` to `yasassīni` (then drop `masc loc sg`) |
| i_adj | 39394 | related | `jegucchimhi` → `jegucchimhi<br>jegucchini` | — | lesson loc sg `ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ**` |
| u_adj | 40407, 400940 | gramma | `masc & fem & nt acc sg` → `nt nom sg<br>masc & fem & nt acc sg` | — | lesson nt nom `bah**u** / bah**uṃ**` |
| u_adj | 4007 | gramma / eng | `masc dat pl` → `masc & nt dat pl<br>masc & nt gen pl`; eng + `<br>of large (things)` | + `<br>больших (предметов)` | lesson dat/gen `bah**ūnaṃ** / bah**unnaṃ**` (masc, nt) |
| u_adj | 4022 | gramma | `fem loc pl` → `masc loc pl` | — | lesson fem loc pl `bah**ūsu**` only; masc `bah**ūsu** / bah**usu**` |

## New rows (drafted)

| TSV | id | pali | gramma | of | eng | related | decl-con | pattern | native |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| a_pron | 34901 | yāyo | fem nom pl<br>fem acc pl | ya | whichever | yā | declension | a-pron | какой бы |
| a_pron | 34902 | yad | nt nom sg<br>nt acc sg | ya | whichever | yaṃ | declension | a-pron | какой бы |
| mana_prp | 35901 | bhāsamānamhā | masc & nt abl sg | bhāsamāna | from (one who is) speaking | bhāsamānā<br>bhāsamānasmā | declension | māna-prp | от (того, кто) говорит |
| mana_prp | 35902 | bhāsamānesu | masc & nt loc pl | bhāsamāna | among (those who are) speaking | | declension | māna-prp | среди (тех, кто) говорят |
| mana_prp | 35903 | bhāsamānāhi | fem instr pl<br>fem abl pl | bhāsamāna | with (those who are) speaking<br>from (those who are) speaking | | declension | māna-prp | с (теми, кто) говорят<br>от (тех, кто) говорят |
| mana_prp | 35904 | bhāsamānāyaṃ | fem loc sg | bhāsamāna | in (one who is) speaking | bhāsamānāya | declension | māna-prp | в (том, кто) говорит |
| anta_prp | 36901 | gacchantamhā | masc & nt abl sg | gacchanta | from (one who is) going | gacchatā<br>gacchantasmā | declension | anta-prp | от (того, кто) идет |
| anta_prp | 36902 | gacchantamhi | masc & nt loc sg | gacchanta | in (one who is) going | gacchante<br>gacchantasmiṃ | declension | anta-prp | в (том, кто) идет |
| anta_prp | 36903 | gaccha | masc & nt voc sg | gacchanta | o (one who is) going! | gacchaṃ<br>gacchā | declension | anta-prp | о (тот, кто) идет! |
| anta_prp | 36904 | gacchantiyaṃ | fem loc sg | gacchanta | in (one who is) going | gacchantiyā | declension | anta-prp | в (той, кто) идет |
| anta_prp | 36905 | gacchanti | fem voc sg | gacchanta | o (one who is) going! | gacchantī | declension | anta-prp | о (та, кто) идет! |
| anta_prp | 36906 | gacchantāni | nt nom pl<br>nt acc pl<br>nt voc pl | gacchanta | (those who are) going<br>o (those who are) going! | gacchantā | declension | anta-prp | (те, кто) идут<br>о (те, кто) идут! |
| a_pp | 37901 | khīṇamhā | masc & nt abl sg | khīṇa | from (something) exhausted | khīṇā<br>khīṇasmā | declension | a-pp | из (чего-то) истощённого |
| a_pp | 37902 | khīṇa | masc & nt voc sg | khīṇa | o (something) exhausted! | khīṇā | declension | a-pp | о (что-то) истощенный! |
| a_adj | 38901 | aniccāhi | fem instr pl<br>fem abl pl | anicca | with impermanent (things)<br>from impermanent (things) | | declension | a-adj | с непостоянными (вещами)<br>от непостоянных (вещей) |
| a_adj | 38902 | aniccāsu | fem loc pl | anicca | among impermanent (things) | | declension | a-adj | среди непостоянных (вещей) |
| i_adj | 39901 | ātāpīhi | masc & nt instr pl<br>masc & nt abl pl | ātāpī | with ardent (things)<br>from ardent (things) | | declension | ī-adj | с пылкими (предметами)<br>от пылких (предметов) |
| i_adj | 39902 | ātāpinīhi | fem instr pl<br>fem abl pl | ātāpī | with ardent (things)<br>from ardent (things) | | declension | ī-adj | с пылкими (вещами)<br>от пылких (вещей) |
| i_adj | 39903 | ātāpissa | masc & nt dat sg<br>masc & nt gen sg | ātāpī | for ardent (thing)<br>of ardent (thing) | ātāpino | declension | ī-adj | для страстного (предмета)<br>страстного (предмета) |
| i_adj | 39904 | ātāpiniṃ | fem acc sg | ātāpī | ardent (thing) | | declension | ī-adj | страстную (вещь) |
| i_adj | 39905 | ātāpinīnaṃ | fem dat pl<br>fem gen pl | ātāpī | for ardent (things)<br>of ardent (things) | | declension | ī-adj | для пылких (вещей)<br>пылких (вещей) |
| i_adj | 39906 | ātāpiniyaṃ | fem loc sg | ātāpī | in ardent (thing) | ātāpiniyā | declension | ī-adj | в пылкой (вещи) |
| i_adj | 39907 | ātāpinīsu | fem loc pl | ātāpī | among ardent (things) | | declension | ī-adj | среди пылких (вещей) |
| i_adj | 39908 | ātāpīni | nt nom pl<br>nt acc pl<br>nt voc pl | ātāpī | ardent (things)<br>o ardent (things)! | ātāpī | declension | ī-adj | страстные (предметы)<br>о страстные (предметы)! |
| u_adj | 40901 | bahuyo | fem nom pl<br>fem acc pl<br>fem voc pl | bahu | large (things)<br>o large (things)! | bahū | declension | u-adj | большие (вещи)<br>о большие (вещи)! |

- anta_prp `gaccha` (voc sg) and `gacchanti` (fem voc sg) are identical to the imperative 2nd sg / present 3rd pl of gacchati; the owner may prefer `viharanta` or another stem, which has the same clash.
- mana_prp pattern label `māna-prp` and anta_prp `anta-prp` are the files' own.

## Dropped

- anta_prp 3637, 3638, 3639 and a_pron 3407 `sg & pl` tag style: the same style is used across many files (aa_fem, i_fem, ii_masc, ordin); not an error, not internally inconsistent.

## Other errors / questions (owner notes)

- **Lesson conflict, neuter voc pl:** `class_9/2_nt.md` gives `citt**ā** / citt**āni**` (so a_nt rows get `voc pl`, group 3), but `class_10/2_prp.md` gives only `gacch**antāni**` / `gaccha**mānāni**` (so anta_prp loses `nt voc pl`). One of the lesson tables is likely incomplete; the owner should decide which is right before both fixes are applied.
- **Suspected lesson gaps, class_11/3_adj.md `-ī` table:** masc abl sg `ātāp**inā** / ātāp**imhā**` (no `-ismā`, which the nt column has); `-inaṃ` only in nt dat pl. TSV rows `tādismā` (3920 related), `tādinaṃ` (3922) follow the fuller paradigm.
- i_adj 3923 `tādisu`: `-isu` is in the `-i` (uttari) table only, not the `-ī` table.
- ta_pron 3200, 3202 `sa`: not taught (lesson gives only `so`).
- The `-i` (uttari) and `-ū` (vidū) adjective tables have no TSV.
