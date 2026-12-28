# Group 5 (Anki subdecks 12-14)

## card.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | eka fem loc sg: ekāyaṃ (alt of ekāya) | docs/bpc/class_12/3_card.md | \| 7.loc \| ek**amhi** / ek**asmiṃ** \| ek**āyaṃ** / ek**āya** \| ek**amhi** / ek**asmiṃ** \| | missing |
| new | row | | ti nt nom pl / nt acc pl: tīni | docs/bpc/class_12/3_card.md | \| 1.nom \| t**ayo** \| t**isso** \| t**īni** \| | missing |

### Unsure

- 4120 (ekāya): `related` is empty and ekāyaṃ is not a related entry either; if ekāyaṃ gets its own row, its `related` should be ekāya. No rule in the lesson on how `related` is used.
- ti nt: the lesson table spells `tīni` but the summary table in the same file lists `tīṇi` (`| 3 | ti / (tayo / tisso / tīṇi / te) |`). The lesson is inconsistent; I propose the table spelling `tīni`.
- Plural of eka ("some", `eke`) is mentioned in prose but no row drills it (none needed). No TSV row drills a form untaught by the lesson.

## a_card.tsv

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

### Unsure

- Related-column convention is loose: 4209 satāya lists related `satassa`, but 4208 satassa does not list `satāya`; 4200 satā has no `related` although 4202/4206 list `satā` as related. The lesson does not say how `related` should be used, so I report no change.

## i_card.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 43435 | related | (empty) | vīsā | docs/bpc/class_12/3_card.md | \| 1.nom \| vīsat**i** \| vīs**ā** / vīs**aṃ** \| | wrong |
| 4300 | pattern | ā card | i1-card (label inferred from i2-card for koṭi; vīsati follows bhūmi, not an ā paradigm) | docs/bpc/class_12/3_card.md | \| \| 20 (like bhūmi) \| 20 (like vedanā) \| | wrong |
| 4304 | pattern | ā card | i1-card | docs/bpc/class_12/3_card.md | \| \| 20 (like bhūmi) \| 20 (like vedanā) \| | wrong |
| 4308 | pattern | ā card | i1-card | docs/bpc/class_12/3_card.md | \| \| 20 (like bhūmi) \| 20 (like vedanā) \| | wrong |
| 43433 | pattern | ā card | i1-card | docs/bpc/class_12/3_card.md | \| \| 20 (like bhūmi) \| 20 (like vedanā) \| | wrong |
| new | row | | vīsā fem loc sg: vīsāyaṃ (alt of vīsāya) | docs/bpc/class_12/3_card.md | \| 7.loc \| vīsat**iyā** / vīsat**iyaṃ** \| vīs**āya** / vīs**āyaṃ** \| | missing |

### Unsure

- pattern of the vīsā rows (4305, 43432, 43435): `ā card` has a space while all other labels are hyphenated (`i2-card`, `a1-card`). Its only use in the repo's grammar TSVs is this file. Proposed `ā-card` but the lesson names no pattern labels; also the vīsati rows' label `i1-card` is inferred (not stated in the lesson). The `pattern` label would also be used by the Anki deck setup, so check there.
- 4304/4305 (vīsatiyā, vīsāya): lesson says "feminine; singular; agrees in case only", so only singular is covered; fine.
- 43435 (vīsaṃ): the lesson gives voc/other forms for vīsā only through the table (no voc column), so none are missing.

## ordin.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | masc & nt voc sg: paṭhama (alt of paṭhamā) | docs/bpc/class_12/4_ordin.md | \| 8.voc \| paṭham**a** / paṭham**ā** \| paṭham**e** \| catutth**i** / catutth**ī** \| paṭham**a** / paṭham**ā** \| | missing |
| new | row | | fem ī voc sg: catutthi (alt of catutthī) | docs/bpc/class_12/4_ordin.md | \| 8.voc \| paṭham**a** / paṭham**ā** \| paṭham**e** \| catutth**i** / catutth**ī** \| paṭham**a** / paṭham**ā** \| | missing |
| new | row | | fem ī inst pl, abl pl: catutthīhi | docs/bpc/class_12/4_ordin.md | \| 3.inst \| paṭham**ehi** \| paṭham**āhi** \| catutth**īhi** \| paṭham**ehi** \| | missing |

### Unsure

- 44442 (catutthī) and 44440 (pañcamiyo): the three tags map to two eng lines; the convention (consecutive readings with the same meaning share one eng line, as in 44443 with six tags and three lines) is consistent in this file, so no change proposed.
- `related` is incomplete in several rows where the lesson gives alternates (e.g. 44443 paṭhamā lacks paṭhamāyo for the fem nom/acc pl reading; 44442 catutthī lacks catutthiyo; 44447 paṭhamassa lacks paṭhamāya; 4405 paṭhamāya lacks paṭhamassa), but the file uses `related` only for some alternates, and several are covered by their own rows. No lesson rule on `related` use. Main agent to decide.
- The ordinal examples chaṭṭhīnaṃ / chaṭṭhīsu / soḷasāhi use stems other than paṭhama/catuttha; the lesson only says ordinals "are declined like regular **adjectives**" and shows tables for paṭhama and catutthī; endings match those tables, so no finding.

## adv.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 2139 | gramma | ind, adv<br>masc acc sg | ind, adv<br>acc sg | docs/bpc/class_13/2_adv.md | \| divasa \| noun \| day \| divas**aṃ** \| adv \| by day \| | wrong |
| new | row | | kathaṃ (ka + thaṃ), suffix -thaṃ | docs/bpc/class_13/2_adv.md | \| ka \| pron \| what \| ka**thaṃ** \| adv \| in what way? \| | missing |
| new | row | | paritō (pari + to), suffix -to | docs/bpc/class_13/2_adv.md | \| pari \| prep \| around \| pari**to** \| adv \| all around \| | missing |
| new | row | | sabbattha (sabba + ttha), suffix -ttha | docs/bpc/class_13/2_adv.md | \| sabba \| pron \| all \| sabba**ttha** \| adv \| everywhere \| | missing |
| new | row | | kuhiṃ (ka + hiṃ), suffix -hiṃ | docs/bpc/class_13/2_adv.md | \| ka \| pron \| which \| ku**hiṃ** \| adv \| where \| | missing |
| new | row | | dative adverb: svatanāya / ajjatanāya, dat sg -āya | docs/bpc/class_13/2_adv.md | \| svātana \| adj \| of tomorrow \| svātan**āya** \| adv \| for tomorrow’s (meal) \| | missing |
| new | row | | pure adverb hi | docs/bpc/class_13/2_adv.md | \| hi \| indeed, certainly \| | missing |
| new | row | | pure adverb tu | docs/bpc/class_13/2_adv.md | \| tu \| however; but; rather \| | missing |
| new | row | | pure adverb atha | docs/bpc/class_13/2_adv.md | \| atha \| now, then, and then \| | missing |
| new | row | | pure adverb kva | docs/bpc/class_13/2_adv.md | \| kva \| where? \| | missing |

Note: for the dative row the lesson spells the stem `svātana`, and the form `svātanāya` (not `svatanāya`).

### Unsure

- Rows tagged `abl sg` with the suffix -to / -so (2117 sabbaso, 2123 yoniso, 2135 antamaso, 2137 dūrato, 2143 piṭṭhito, 2149 ṭhānaso, 2150 ubhato, 2152 pacchato, 2155 mattaso, 2156 abhiṇhaso): the lesson classes -to and -so as derivative suffixes (`| piṭṭhi | noun | back | piṭṭhi**to** | adv | behind |`, `| pañca | card | five | pañca**so** | adv | five by five |`) and says "In all cases, adverbs are indeclinable", while the TSV tags them as ablative. The lesson never states an ablative reading for these, so the tag is not taught; main agent to decide whether to drop `abl sg`.
- Tags `emph` (2103 vata, 2126 addhā, 2130 khalu), `interr` (2127 sakkā, 2147 labbhā), `ptp` (2147 labbhā): not taught in the lesson (the lesson only lists pure adverbs, with no tags).
- Forms with formation not taught in the lesson: -thā (yathā, tathā, aññathā), itthaṃ, sayaṃ, adho, saṇikaṃ (only appears in the example sentence, no formation given), alaṃ (tagged acc sg), sammā, sādhu, vata, addhā, sakkā, labbhā, kallaṃ, tikkhattuṃ-type numerals with -kkhattuṃ other than bahukkhattuṃ (covered by the same suffix).
- 21213 sayaṃ `of` holds two lines (`sa + [y] + a + aṃ` and `saya + aṃ`); the lesson does not teach it.
- Row 2102/2108/21210 (dutiyaṃ "second time", tatiyaṃ "third time", catutthaṃ "for a fourth time"): the lesson gives `| tatiya | ordin | third | tatiy**aṃ** | adv | for the third time |`; the eng wording is inconsistent across the three (lexical, not checked).
- The lesson's examples are cases, not the exact words in the TSV; no TSV row contradicts a stated ending except as above.

## a_ptp.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | masc & nt abl sg: -amhā (e.g. karaṇīyamhā; alt -asmā, -ā, -to) | docs/bpc/class_14/4_ptp.md | \| 5.abl \| pac**itabbā** / pac**itabbamhā** / pac**itabbasmā** / pac**itabbato** \| | missing |
| new | row | | masc & nt abl sg: -asmā (e.g. karaṇīyasmā) | docs/bpc/class_14/4_ptp.md | \| 5.abl \| pac**itabbā** / pac**itabbamhā** / pac**itabbasmā** / pac**itabbato** \| | missing |
| new | row | | masc & nt abl sg: -ato (e.g. karaṇīyato) | docs/bpc/class_14/4_ptp.md | \| 5.abl \| pac**itabbā** / pac**itabbamhā** / pac**itabbasmā** / pac**itabbato** \| | missing |
| new | row | | masc & nt loc sg: -asmiṃ as own row (currently only in related of 4506) | docs/bpc/class_14/4_ptp.md | \| 7.loc \| pac**itabbe** / pac**itabbamhi** / pac**itabbasmiṃ** \| | missing |
| new | row | | fem nom pl, fem acc pl, fem voc pl: -āyo (e.g. karaṇīyāyo) | docs/bpc/class_14/4_ptp.md | \| 1.nom \| pac**itabbo** \| pac**itabbā** \| pac**itabbā** \| pac**itabbā** / pac**itabbāyo** \| | missing |
| new | row | | fem loc sg: -āyaṃ (e.g. kacchāyaṃ) | docs/bpc/class_14/4_ptp.md | \| 7.loc \| pac**itabbe** / pac**itabbamhi** / pac**itabbasmiṃ** \| pac**itabbāyaṃ** / pac**itabbāya** \| | missing |
| new | row | | fem inst pl, fem abl pl: -āhi (e.g. karaṇīyāhi) | docs/bpc/class_14/4_ptp.md | \| 3.inst \| pac**itabbena** \| pac**itabbehi** \| pac**itabbāya** \| pac**itabbāhi** \| | missing |
| new | row | | fem loc pl: -āsu (e.g. karaṇīyāsu) | docs/bpc/class_14/4_ptp.md | \| 7.loc \| pac**itabbe** / pac**itabbamhi** / pac**itabbasmiṃ** \| pac**itabbesu** \| pac**itabbāyaṃ** / pac**itabbāya** \| pac**itabbāsu** \| | missing |

### Unsure

- 4506 karaṇīyamhi: `related` karaṇīyasmiṃ, karaṇīye correct; no row drills karaṇīyasmiṃ itself (listed as missing above).
- 4500 gamanīyesu eng "among (places) to be gone to": `amongst` is used for loc pl in the numeral files; here "among" -- harmless variation, not reported.
- Related columns are empty for most rows although the lesson gives alternates (e.g. 4504 karaṇīyā, 45454 pahātabbassa lacks -āya); no rule in the lesson on `related` use. No change proposed.
- Pattern label a-ptp covers both -tabba and -anīya; lesson declensions are identical, so consistent. TSV drills only forms taught in the lesson; the "-ya / -iya" group (bhojja etc.) has no declension in the lesson and no row drills it (kappiya, kaccha rows decline like -anīya, which the lesson does not state for those stems).
- 2 `kacchāya` / `kacchehi` / `kappiye` (stems kaccha, kappiya): lesson tables are for -tabba/-anīya; the stems are class-3 type (ya-/a-stems) and follow the same endings, but the lesson does not name them.

---

# Main-agent verification (task 2.3)

Quote check: 28 of 29 verbatim. The a_ptp fem-loc-pl quote spliced two table columns; corrected to the real line `| 7.loc | pac**itabbe** / pac**itabbamhi** / pac**itabbasmiṃ** | pac**itabbesu** | pac**itabbāyaṃ** / pac**itabbāya** | pac**itabbāsu** | pac**itabbe** / pac**itabbamhi** / pac**itabbasmiṃ** | pac**itabbesu** |`. Each TSV row re-read.

## Kept

| TSV | id | column | change | native | note |
| --- | --- | --- | --- | --- | --- |
| i_card | 43435 | related | (empty) → `vīsā` | — | mirrors 43432 (`vīsā` → `vīsaṃ`); lesson nom sg `vīs**ā** / vīs**aṃ**` |
| i_card | 4300, 4304, 4308, 43433 | pattern | `ā card` → `i1-card` | — | lesson "20 (like bhūmi)"; label `i1-card` is the agent's coinage after `i2-card` (koṭi); owner may choose another |
| adv | 2139 | gramma | `ind, adv<br>masc acc sg` → `ind, adv<br>acc sg` | — | every other accusative adverb row reads `acc sg` |

## New rows (drafted)

| TSV | id | pali | gramma | of | eng | related | decl-con | pattern | native |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| card | 41901 | ekāyaṃ | fem loc sg | eka | in one | ekāya | declension | eka-card | в одной |
| card | 41902 | tīṇi | nt nom pl<br>nt acc pl | ti | three | | declension | ti-card | три |
| i_card | 43901 | vīsāyaṃ | fem loc sg | vīsā | in twenty | vīsāya | declension | ā card | в двадцати |
| ordin | 44901 | paṭhama | masc & nt voc sg | paṭhama | o first (one)! | paṭhamā | declension | a-ordin | о первый (один)! |
| ordin | 44902 | catutthi | fem voc sg | catuttha | o fourth (one)! | catutthī | declension | a-ordin | о четвертый (один)! |
| ordin | 44903 | catutthīhi | fem instr pl<br>fem abl pl | catuttha | with fourth (ones)<br>from fourth (ones) | | declension | a-ordin | с четвертыми (одними)<br>из четвертых (одних) |
| adv | 21901 | svātanāya | ind, adv<br>dat sg | svātana | for tomorrow's (meal) | | grammar | ind | на завтрашний (приём пищи) |
| adv | 21902 | ajjatanāya | ind, adv<br>dat sg | ajjatana | for today; today | | grammar | ind | на сегодня; сегодня |
| adv | 21903 | hi | ind, adv | | indeed, certainly | | grammar | ind | действительно, конечно |
| adv | 21904 | tu | ind, adv | | however; but; rather | | grammar | ind | однако; но; скорее |
| adv | 21905 | atha | ind, adv | | now, then, and then | | grammar | ind | теперь, затем, и тогда |
| a_ptp | 45901 | karaṇīyamhā | masc & nt abl sg | karaṇīya | from (thing that) should be done | karaṇīyā<br>karaṇīyasmā<br>karaṇīyato | declension | a-ptp | из (того, что) следует сделать |
| a_ptp | 45902 | karaṇīyāyo | fem nom pl<br>fem acc pl<br>fem voc pl | karaṇīya | (things that) should be done<br>o (things that) should be done! | karaṇīyā | declension | a-ptp | (то, что) следует сделать<br>о (то, что) следует сделать! |
| a_ptp | 45903 | kacchāyaṃ | fem loc sg | kaccha | in (one who) should be spoken to | kacchāya | declension | a-ptp | в (том, к кому) следует обратиться |
| a_ptp | 45904 | karaṇīyāhi | fem instr pl<br>fem abl pl | karaṇīya | with (things that) should be done<br>from (things that) should be done | | declension | a-ptp | с (тем, что) следует сделать<br>из (того, что) следует сделать |
| a_ptp | 45905 | karaṇīyāsu | fem loc pl | karaṇīya | among (things that) should be done | | declension | a-ptp | среди (того, что) следует сделать |

- `tīṇi`: the lesson's `ti` table has `t**īni**`, its summary table and DPD have `tīṇi` (`tīṇi | card | card, nt nom & acc pl of ti`). Drafted as `tīṇi`; lesson-page error → owner notes.
- `vīsāyaṃ` keeps the file's current `ā card` label (it is a vīsā row, not vīsati).
- One a_ptp abl row covers all three missing alternates (`-amhā` form, `-ā`, `-asmā`, `-ato` in `related`).
- adv `of` left empty for the three pure adverbs, as in the two existing rows with empty `of`.

## Dropped

- adv missing `kathaṃ`, `kuhiṃ`, `kva`: rows exist in `adv_interr.tsv` (22022, 22220, 222222). `sabbattha`, `parito`: rows in `adv_place.tsv` (1709, 17178). Covered in the deck; placement only.
- a_ptp loc sg `-asmiṃ` "own row": covered by `related` of 4506 (the coverage rule counts `related`).

## Other errors / questions (owner notes)

- Lesson `class_14/4_ptp.md` `-tabba` table, `8.voc` row: cells `pac**itabbā** /` and `pac**itabbāni** /` end in a dangling ` / ` (suspected lesson-page error; the `-anīya` table has no slash there).
- adv: ten `-so`/`-to` adverbs tagged `abl sg` (sabbaso, yoniso, …); the lesson calls them suffix formations. Not changed (no lesson line contradicts the tag).
