# Group 5

## reflx.tsv

Lesson files: docs/ipc/class_21/2_voices.md, docs/ipc/class_21/3_pass_refl.md, docs/ipc/class_21/4_pres.md, docs/ipc/class_21/5_imp.md, docs/ipc/class_21/6_opt.md, docs/ipc/class_21/10_sum.md
Rows checked: 17

### Coverage

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| pr | reflx 3rd sg | te | covered | 57574 |
| pr | reflx 3rd pl | ante / re | covered (re; ante only in `related`) | 57572 |
| pr | reflx 2nd sg | se | covered | 57570 |
| pr | reflx 2nd pl | vhe | missing | |
| pr | reflx 1st sg | e | missing | |
| pr | reflx 1st pl | mhe (summary) / āmhe (class table) | missing | |
| imp | reflx 3rd sg | taṃ | missing | |
| imp | reflx 3rd pl | antaṃ | missing | |
| imp | reflx 2nd sg | ssu | covered | 5703 |
| imp | reflx 2nd pl | vho / avho | covered | 5705 |
| imp | reflx 1st sg | e | missing | |
| imp | reflx 1st pl | āmase | covered | 5700 |
| opt | reflx 3rd sg | etha | covered | 5707 |
| opt | reflx 3rd pl | eraṃ | missing | |
| opt | reflx 2nd sg | etho | covered | 5709 |
| opt | reflx 2nd pl | eyyāvho | missing | |
| opt | reflx 1st sg | eyyaṃ | covered | 57577 |
| opt | reflx 1st pl | eyyāmhe | missing | |

Checked by grep: none of the missing forms (hanavhe, hane, sikkhataṃ, sikkhantaṃ, sikkhe, dameraṃ, dameyyāvho, dameyyāmhe etc.) is a `pali` value in any TSV. Note that missing forms are given as the lesson's endings; the main agent picks the words.

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | reflx pr 2nd pl, ending vhe | docs/ipc/class_21/4_pres.md | `\| 2 majjhima \| hana**se** \| hana**vhe** \|` | missing |
| new | row | | reflx pr 1st sg, ending e, and reflx pr 1st pl, ending āmhe (summary table gives mhe) | docs/ipc/class_21/4_pres.md | `\| 1 uttama \| han**e** \| han**āmhe** \|` | missing |
| new | row | | reflx imp 3rd sg, ending taṃ, and reflx imp 3rd pl, ending antaṃ | docs/ipc/class_21/5_imp.md | `\| 3 paṭhama \| sikkh**ataṃ** \| sikkh**antaṃ** \|` | missing |
| new | row | | reflx imp 1st sg, ending e | docs/ipc/class_21/5_imp.md | `\| 1 uttama \| sikkh**e** \| sikkh**āmase** \|` | missing |
| new | row | | reflx opt 3rd pl, ending eraṃ (lesson: only exists in grammar books) | docs/ipc/class_21/6_opt.md | `\| 3 paṭhama \| dam**etha** \| *dameraṃ*[^71] \|` | missing |
| new | row | | reflx opt 2nd pl, ending eyyāvho (lesson: only exists in grammar books) | docs/ipc/class_21/6_opt.md | `\| 2 majjhima \| dam**etho** \| *dameyyāvho* \|` | missing |
| new | row | | reflx opt 1st pl, ending eyyāmhe (lesson: only exists in grammar books) | docs/ipc/class_21/6_opt.md | `\| 1 uttama \| dam**eyyaṃ** \| *dameyyāmhe* \|` | missing |

Note: the three "grammar books only" optative slots (eraṃ, eyyāvho, eyyāmhe) are given in the lesson in italics with a footnote (`[^71]: The forms shown in italics here and further in the conjugation tables only exist in grammar books.`). The main agent may decide not to drill them.

### Unsure

- 5707 nīyetha, 5708 paññāyetha: the second reading `opt 2nd pl` is not in the lesson. The lesson gives opt 2nd pl as `eyyātha` (`| sattamī | eyya | eyyuṃ | eyyāsi | eyyātha | eyyāmi | eyyāma |` in docs/ipc/class_21/10_sum.md) and reflx 2nd pl as `eyyāvho`; `etha` is only given as reflx 3rd sg. No BPC TSV (opt, opt_be, pr_aor_be) has `etha`. Probably the 2nd pl reading should be dropped (with its `eng` line) unless the owner wants `etha` as an active 2nd pl poetic form; the lesson does not settle it.
- 57573 haññare, 57576 haññate, 57572 dissare, 575757 upapajjare: haññate, haññare, dissare, upapajjare are passive bases with attanopada endings (lesson 4_pres.md: `**Present Tense Passive Attanopada √han “is killed (by oneself)[^68]”**`). The tag `reflx pr` has no passive marker and the `eng` is passive ("is struck", "are seen"), consistent with the lesson's footnote that the reflexive pronoun is often dropped. No change proposed; mention only for tag-convention consistency.
- 57572 dissare, 57573 haññare, 575757 upapajjare: `related` lists the `ante` alternate (dissante, haññante, upapajjante) as the lesson's `ante / re`; none of those words has its own row, so no asymmetry.

## perf.tsv

Lesson files: docs/ipc/class_21/7_perf.md, docs/ipc/class_21/8_imperf.md, docs/ipc/class_21/9_aor.md, docs/ipc/class_21/10_sum.md
Rows checked: 15

### Coverage

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| perf | act 3rd sg | a | covered | 5800 |
| perf | act 3rd pl | u (and āhaṃsu) | covered | 58058, 5802 |
| perf | act 2nd sg | e | missing | |
| perf | act 2nd pl | ittha | missing | |
| perf | act 1st sg | aṃ | covered (pāvaṃ, see Unsure) | 5803 |
| perf | act 1st pl | imha | missing | |
| perf | reflx 3rd sg | ittha | missing | |
| perf | reflx 3rd pl | ire | missing | |
| perf | reflx 2nd sg | ittho | missing (see Unsure 58583, 58584) | |
| perf | reflx 2nd pl | ivho | missing | |
| perf | reflx 1st sg | iṃ | missing | |
| perf | reflx 1st pl | imhe | missing | |
| imperf | act 3rd sg | ā | covered | 5804, 5805, 5809, 58580 |
| imperf | act 3rd pl | u / ū / uṃ | covered | 5806, 5807, 585858 |
| imperf | act 2nd sg | o | missing | |
| imperf | act 2nd pl | attha | missing | |
| imperf | act 1st sg | a / aṃ | covered (aṃ; alternate a not in `related`) | 5808, 58582 |
| imperf | act 1st pl | amhā | missing (agamamhā is tagged `aor 1st pl` in aor.tsv) | |
| imperf | reflx 3rd sg | attha | missing | |
| imperf | reflx 3rd pl | atthuṃ | missing | |
| imperf | reflx 2nd sg | ase | missing | |
| imperf | reflx 2nd pl | avhaṃ | missing | |
| imperf | reflx 1st sg | iṃ | missing | |
| imperf | reflx 1st pl | amhase | missing | |
| aor | reflx 3rd sg | ā | covered | 5809, 58580 |
| aor | reflx 3rd pl | ū | covered | 585858 |
| aor | reflx 2nd sg | ise (class 21 table) / se (summary) | missing (58583, 58584 carry `ittho`, see Unsure) | |
| aor | reflx 2nd pl | ivhaṃ | missing | |
| aor | reflx 1st sg | aṃ | covered | 5808, 58582 |
| aor | reflx 1st pl | imhe | missing | |

None of the missing forms is a `pali` value in any TSV (grep over all TSVs; only agamamhā exists, in aor.tsv as `aor 1st pl`).

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | perf act 2nd sg, ending e | docs/ipc/class_21/7_perf.md | `\| 2 majjhima \| babhūv**e** \| babhūv**ittha** \|` | missing |
| new | row | | perf act 2nd pl, ending ittha | docs/ipc/class_21/7_perf.md | `\| 2 majjhima \| babhūv**e** \| babhūv**ittha** \|` | missing |
| new | row | | perf act 1st pl, ending imha | docs/ipc/class_21/7_perf.md | `\| 1 uttama \| babhūv**aṃ** \| babhūv**imha** \|` | missing |
| new | row | | reflx perf 3rd sg ittha and 3rd pl ire | docs/ipc/class_21/7_perf.md | `\| 3 paṭhama \| babhūv**ittha** \| babhūv**ire** \|` | missing |
| new | row | | reflx perf 2nd sg ittho and 2nd pl ivho | docs/ipc/class_21/7_perf.md | `\| 2 majjhima \| babhūv**ittho** \| babhūv**ivho** \|` | missing |
| new | row | | reflx perf 1st sg iṃ and 1st pl imhe | docs/ipc/class_21/7_perf.md | `\| 1 uttama \| babhūv**iṃ** \| babhūv**imhe** \|` | missing |
| new | row | | imperf 2nd sg o and imperf 2nd pl attha | docs/ipc/class_21/8_imperf.md | `\| 2 majjhima \| agam**o** \| agam**attha** \|` | missing |
| new | row | | imperf 1st pl, ending amhā | docs/ipc/class_21/8_imperf.md | `\| 1 uttama \| agam**a** / agam**aṃ** \| agam**amhā** \|` | missing |
| new | row | | reflx imperf 3rd sg attha and 3rd pl atthuṃ | docs/ipc/class_21/8_imperf.md | `\| 3 paṭhama \| agam**attha** \| agam**atthuṃ** \|` | missing |
| new | row | | reflx imperf 2nd sg ase and 2nd pl avhaṃ | docs/ipc/class_21/8_imperf.md | `\| 2 majjhima \| agam**ase** \| agam**avhaṃ** \|` | missing |
| new | row | | reflx imperf 1st sg iṃ and 1st pl amhase | docs/ipc/class_21/8_imperf.md | `\| 1 uttama \| agam**iṃ** \| agam**amhase** \|` | missing |
| new | row | | reflx aor 2nd sg ise and 2nd pl ivhaṃ | docs/ipc/class_21/9_aor.md | `\| 2 majjhima \| adad**ise** \| adad**ivhaṃ** \|` | missing |
| new | row | | reflx aor 1st pl, ending imhe | docs/ipc/class_21/9_aor.md | `\| 1 uttama \| adad**aṃ** \| adad**imhe** \|` | missing |

### Unsure

- 58583 maññittho, 58584 ḍayhittho (`reflx aor 2nd sg`): the lesson's reflexive aorist 2nd sg is `ise` (class table `| 2 majjhima | adad**ise** | adad**ivhaṃ** |`) or `se` (summary `| ajjatanī | ā | ū | se | vhaṃ | aṃ | mhe |`). `ittho` appears in the lesson only as the perfect reflexive 2nd sg (`| 2 majjhima | babhūv**ittho** | babhūv**ivho** |`). DPD does tag maññittho as `aor, reflx 2nd sg` (`mañña + ittho`), so the tag may be correct in the real language, but the lesson does not teach `ittho` as an aorist ending. Owner decision: keep (DPD-backed) or teach it.
- 5803 pāvaṃ (`perf 1st sg`, of vadati): the ending `aṃ` fits the lesson (`| 1 uttama | babhūv**aṃ** | babhūv**imha** |`), but DPD has only `pāva` (perf, 3rd sg, √vad), not `pāvaṃ`. Check that the form exists.
- 5808 agacchaṃ, 58582 agamaṃ: lesson gives imperf 1st sg as `a / aṃ` (`| 1 uttama | agam**a** / agam**aṃ** | agam**amhā** |`); `related` is empty. Under the file convention (empty `related`) this is not a finding; stated for the main agent in case the `a` alternate is wanted.
- agamamhā exists in aor.tsv tagged `aor 1st pl`; the lesson gives `agamamhā` as imperfect 1st pl (`mhā` is also the active aor 1st pl ending in the summary: `| ajjatanī | ā | ū | o | ttha | iṃ | mhā |`), so the form is ambiguous; if a new imperf 1st pl row is added there it may duplicate.

## cond.tsv

Lesson files: docs/ipc/class_22/2_cond.md, docs/ipc/class_22/1_fut.md
Rows checked: 12

### Coverage

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| cond | act 3rd sg | abhavissa / abhavissā | covered | 5900, 5902, 5908, 5909, 59590 |
| cond | act 3rd pl | abhavissaṃsu | covered | 59059 |
| cond | act 2nd sg | abhavissa / abhavisse | covered (abhavissa); `isse` alternate missing from `related` | 5900, 5909 |
| cond | act 2nd pl | abhavissatha | covered | 5904 |
| cond | act 1st sg | abhavissaṃ | covered only as unaugmented `bhavissaṃ`, `pabbajissaṃ` (see Unsure) | 5903, 5907 |
| cond | act 1st pl | abhavissamha / abhavissāmhā | missing | |
| cond | reflx 3rd sg | abhavissatha | covered | 5904 |
| cond | reflx 3rd pl | abhavissisu | missing | |
| cond | reflx 2nd sg | abhavissase | covered | 595959 |
| cond | reflx 2nd pl | abhavissavhe | missing | |
| cond | reflx 1st sg | abhavissiṃ | missing | |
| cond | reflx 1st pl | abhavissāmhase | missing | |
| fut | reflx 3rd sg | gamissate | covered | 5906 |
| fut | reflx 3rd pl | gamissante | missing | |
| fut | reflx 2nd sg | gamissase | covered | 5905 |
| fut | reflx 2nd pl | gamissavhe | missing | |
| fut | reflx 1st sg | gamissaṃ | covered | 5903, 5907 |
| fut | reflx 1st pl | gamissāmhe | missing | |

None of the missing forms is a `pali` value in any TSV (grep over all TSVs).

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 5900 | related | bhavissa | abhavissā<br>abhavisse<br>bhavissa (asymmetric pair: 5902 abhavissā lists abhavissa, and the lesson gives `abhavissā` as the 3rd sg alternate and `abhavisse` as the 2nd sg alternate of `abhavissa`) | docs/ipc/class_22/2_cond.md | `\| 3 paṭhama \| abhav**issa** / abhav**issā** \| abhav**issaṃsu** \|` | wrong |
| 5909 | related | agacchissa | agamissā<br>agacchissā<br>agacchissa (asymmetric pair: 5908 agamissā lists agamissa, 59590 agacchissā lists agamissa, but 5909 lists neither) | docs/ipc/class_22/2_cond.md | `\| 3 paṭhama \| abhav**issa** / abhav**issā** \| abhav**issaṃsu** \|` | wrong |
| new | row | | cond act 1st pl, endings issamha / issāmhā | docs/ipc/class_22/2_cond.md | `\| 1 uttama \| abhav**issaṃ** \| abhav**issamha** / abhav**issāmhā** \|` | missing |
| new | row | | reflx cond 3rd pl, ending issisu | docs/ipc/class_22/2_cond.md | `\| 3 paṭhama \| abhav**issatha** \| abhav**issisu** \|` | missing |
| new | row | | reflx cond 2nd pl, ending issavhe | docs/ipc/class_22/2_cond.md | `\| 2 majjhima \| abhav**issase** \| abhav**issavhe** \|` | missing |
| new | row | | reflx cond 1st sg issiṃ and 1st pl issāmhase | docs/ipc/class_22/2_cond.md | `\| 1 uttama \| abhav**issiṃ** \| abhav**issāmhase** \|` | missing |
| new | row | | reflx fut 3rd pl, ending issante | docs/ipc/class_22/1_fut.md | `\| 3 paṭhama \| gam**issate** \| gam**issante** \|` | missing |
| new | row | | reflx fut 2nd pl, ending issavhe | docs/ipc/class_22/1_fut.md | `\| 2 majjhima \| gam**issase** \| gam**issavhe** \|` | missing |
| new | row | | reflx fut 1st pl, ending issāmhe | docs/ipc/class_22/1_fut.md | `\| 1 uttama \| gam**issaṃ** \| gam**issāmhe** \|` | missing |

### Unsure

- 5903 bhavissaṃ (`cond 1st sg`), 5907 pabbajissaṃ (`cond 1st sg`): the lesson's cond forms all carry the `a-` augment (`abhav**issaṃ**`); bhavissaṃ and pabbajissaṃ have none, so the `cond 1st sg` reading is not shown by the lesson for these forms (they match the lesson's reflx fut 1st sg `gam**issaṃ**`). Also 5900/5902 `related` lists `bhavissa`, `bhavissā` (no augment). Possibly valid from DPD, but the lesson does not settle it. Also 5903/5907 have no augmented `cond 1st sg` counterpart (abhavissaṃ / apabbajissaṃ).
- 5908, 5909, 595959 `eng` "would have fallen into" for agamissā, agamissa, agamissase (√gam gacchati) is lexical (gloss), not checked; 59590 agacchissā has "would have gone". Mention only because the glosses differ between rows of the same base.
- 5904 bhavissatha: the `fut 2nd pl` reading matches the lesson summary (`| bhavissantī | ssati | ssanti | ssasi | ssatha | ssāmi | ssāma |` in docs/ipc/class_21/10_sum.md); active future endings are drilled in BPC `fut`, so no action. IPC page teaches no active ending absent from BPC for these slots (not checked against BPC `fut`/`opt` row by row).

## irr_base.tsv

Lesson files: docs/ipc/class_22/4_irreg_base.md
Rows checked: 52 (Present Base 26, Aorist Base 5, Future Base 20, Causative Future Base 1). Skipped, out of scope: 59 (Causative Base 36, Passive Base 20, Causative Passive Base 3).

### Coverage

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| Present Base | √as | sa, santi | covered | 62362 |
| Present Base | √chand | chāde, chādeti | covered | 6254 |
| Present Base | √ḍaṃs | ḍasa, ḍasati | covered | 62620 |
| Present Base | √dā | de, deti | covered | 6234 |
| Present Base | √dhā | daha, dahati | covered | 626262 |
| Present Base | √dis | passa, passati | covered | 62625 |
| Present Base | √dis | dakkha, dakkhati | covered | 62626 |
| Present Base | √gam | gaccha, gacchati | covered | 62262 |
| Present Base | √is | iccha, icchati | covered | 6236 |
| Present Base | √jan | jāya, jāyati | row exists with pattern Passive Base (6222, out of scope) | |
| Present Base | √kar | kubba, kubbati | covered | 62772 |
| Present Base | √kar | kuru, kurute | covered | 62462 |
| Present Base | √khī | khiyya, khiyyati | covered | 6256 |
| Present Base | √ñā | jānā, jānāti | covered | 6255 |
| Present Base | √pā | piva, pivati | covered | 6265 |
| Present Base | √rabh | rambha, ārambhati | covered | 6293 |
| Present Base | √sad | sīda, sīdati | covered | 6273 |
| Present Base | √ṭhā | tiṭṭha, tiṭṭhati | covered | 6283 |
| Present Base | √vad | vade, vadeti | covered | 62769 |
| Present Base | √var | pura, pāpurati | row 62862 pārupati, base rupa (see Unsure) | 62862 |
| Present Base | √vid | binda, nibbindati | covered | 6206 |
| Present Base | √yam | veccha, anuppavecchati | covered | 62770 |
| Aorist Base | √kus | koccha, akkocchi | covered | 6247 |
| Aorist Base | √labh | lattha, alatthuṃ | covered | 6248 |
| Aorist Base | √vac | voca, avocuṃ | covered | 6288 |
| Aorist Base | √su | so, assosi | covered | 6257 |
| Future Base | √bhā | bhāhi, bhāhiti | covered | 6202 |
| Future Base | √dā | dassa, dassati | covered | 6207 |
| Future Base | √gah | gahessa, gahessati | covered | 62629 |
| Future Base | √han | haṅkha, paṭihaṅkhati | covered | 6226 |
| Future Base | √har | hāhi, vihāhiti | covered | 6227 |
| Future Base | √har | hassa, vihassati | covered | 6228 |
| Future Base | √hā | hāssa, pahāssati | covered | 6223 |
| Future Base | √hū | hehi, hehiti | covered | 6230 |
| Future Base | √hū | hessa, hessati | covered | 6232 |
| Future Base | √hū | hohi, hohiti | covered | 6233 |
| Future Base | √i | ehi, ehiti | covered | 6235 |
| Future Base | √kar | kāha, kāhati | covered | 6243 |
| Future Base | √kar | kāhi, kāhiti | covered | 6244 |
| Future Base | √kar | kassa, kassāmi | covered (row form kassati, see Unsure) | 6245 |
| Future Base | √labh | laccha, lacchati | covered | 6249 |
| Future Base | √palā | palehi, palehiti | covered | 6267 |
| Future Base | √sak | sakkha, sakkhati | covered | 6276 |
| Future Base | √vac | vakkha, vakkhati | covered | 6289 |
| Future Base | √vas | vaccha, vacchati | covered | 6299 |
| Future Base | √vis | vekkha, pavekkhati | covered | 62767 |

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 62769 | example | √vad + a + ti | √vad + *e + ti (the lesson base is `vade`, which `√vad + a` cannot give; compare 6254 `√chand + *e + ti` for `chāde`) | docs/ipc/class_22/4_irreg_base.md | `\| **√vad** \| vade \| vadeti \| speaks \|` | wrong |

### Unsure

- 62862 pārupati (Present Base, `pa + ā + √var + a + ti`, base `rupa`): the lesson table gives `√var | pura | pāpurati | covers, wraps with`. Base and form differ from the lesson (pura / pāpurati vs rupa / pārupati). DPD supports the row (`pārupati: pa + ā + rupa + ti`), so the row may be right and the lesson may be wrong; owner decision. Related row 6298 pārupeti (Causative Base) is out of scope.
- 6245 kassati (√kar future base `kassa`): the lesson form is `kassāmi` (`| **√kar** | kassa | kassāmi | I will do |`). The base `kassa` is correct; the row gives a different form of the same base, 3rd sg `kassati`, which the lesson does not show.
- Present Base rows not in the lesson's present table: 6204 chinnanta (`chinna`), 62562 mināti (`minā`), 6205 pavicinati (`cina`), 6263 pariṇeti (`ṇe`), 6266 apeyyamāna (`peyya`, `na + √pā + ya + māna`; a `ya` passive base, so pattern `Present Base` is doubtful, and the lesson's √pā entry is `piva`). The lesson does not settle whether these should stay.
- 6242 akāsi (Aorist Base, `kā`): √kar is not in the lesson's aorist table (kus, labh, vac, su only).
- 6262 nessati (Causative Future Base, `nessa`): the lesson page has no causative future table; it is out of the lesson's tables, so not checkable here.
- 6248 alatthuṃ and 6288 avocuṃ: `example` (`a + √labh + a`, `a + √vac + a`) has no `uṃ` ending, while 6242 and 6257 show the ending (`a + √kar + si`, `a + √su + ṇā + si`). Derivation format inconsistency; the lesson shows no derivation.
- 6247 akkocchi: `example` starts with `ā + √kus` while the lesson shows plain `akkocchi`; not checked further (prefix ā + a-less aorist is plausible).
- 6222 jāyati (√jan, `jāya`) is in the lesson's present table but tagged Passive Base (out of scope).
