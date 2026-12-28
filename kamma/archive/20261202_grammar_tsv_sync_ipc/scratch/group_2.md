# Group 2: c_sandhi, m_sandhi, alph

## c_sandhi.tsv

Lesson files: docs/ipc/class_17/2_cons.md, docs/ipc/class_17/3_cons_1.md, docs/ipc/class_17/4_cons_2.md, docs/ipc/class_17/5_cons_3.md, docs/ipc/class_17/6_cons_4.md, docs/ipc/class_17/7_cons_5.md
Rows checked: 89 (all; every row has pattern `consonant-sandhi` except 4630, which is empty)

### Coverage

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| Poss 1 | vowel + k | apa+kanta | covered | 4600 |
| Poss 1 | vowel + kh | pañca+khandha | covered | 46047 |
| Poss 1 | vowel + g | a+gahesi | covered | 46020 |
| Poss 1 | vowel + gh | pa+gharanta | covered | 46030 |
| Poss 1 | vowel + c | na>a+cuta | covered | 4604 |
| Poss 1 | vowel + ch | vigata+chanda | covered | 46051 |
| Poss 1 | vowel + j | pa+jalati | covered | 460060 |
| Poss 1 | vowel + jh | pa+jhāyati | covered | 4607 |
| Poss 1 | vowel + ñ | sabba+ñū | covered | 4608 |
| Poss 1 | vowel + ṭh | anu+ṭhita | covered | 460090 |
| Poss 1 | vowel + ḍ | ni+ḍeti | covered | 46460 |
| Poss 1 | vowel + t | cha+tiṃsati | covered | 464646 |
| Poss 1 | vowel + th | vi+thāra | covered | 46462 |
| Poss 1 | vowel + d | a+dasā | covered | 464630 |
| Poss 1 | vowel + dh | anu+dhaṃseti | covered | 464640 |
| Poss 1 | vowel + n | ku+nadī | covered | 4614650 |
| Poss 1 | vowel + p | na>a+pamāda | covered | 4164660 |
| Poss 1 | vowel + ph | pa+phoṭetvā | covered | 4164671 |
| Poss 1 | vowel + v > bb | giri+vaja | covered | 464680 |
| Poss 1 | vowel + bh | na>a+bhaya | covered | 4614690 |
| Poss 1 | vowel + m | ku+magga | covered | 46201 |
| Poss 1 | vowel + y | se+yathā'pi | covered | 46246 |
| Poss 1 | vowel + l | vijju+latā | covered | 46220 |
| Poss 1 | vowel + s | pa+sasati | covered | 4623 |
| Poss 2 | long vowel shortened + k | ā+kosa | covered | 4624 |
| Poss 2 | + kh | ā+khāyati | covered | 46241 |
| Poss 2 | + g | sammā+gata | covered | 4625 |
| Poss 2 | + ñ | ā+ñāya | covered | 461260 |
| Poss 2 | + th | ā+tharati | covered | 46262 |
| Poss 2 | + ph | mahā+phala | covered | 4626 |
| Poss 2 | + b | mahā+bala | covered | 46264 |
| Poss 2 | + l | ā+līyati | covered | 46265 |
| Poss 2 | + s | ā+sasati | covered | 46266 |
| Poss 3 | metri causa lengthening | anūpavādo, yadattanī, nāsiṃsatī, satīmato | covered | 4628, 416280, 4627, 416270 |
| Poss 3 | metri causa shortening | v**a** | covered | 4629, 416290 |
| Poss 4 | so > sa | sa maccudheyyassa, sa munī, sa mānam'eti | covered | 416330, 4633, 46331 |
| Poss 4 | eso > esa | esa maggo | covered | 46346 |
| Poss 4 | n'eso > n'esa | n'esa dhammo | covered | 4632 |
| Poss 5 | ti + vowel > cc (ati, iti, pati) | accanta, iccetaṃ, paccatta | covered | 4634, 411635, 411636 |

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 4630 | pattern | (empty) | consonant-sandhi | docs/ipc/class_17/5_cons_3.md | `can be **lengthened** or **shortened**` [Possibility #3, the rule the row illustrates; same label as the other metri causa rows] | wrong |
| 4630 | details | ī shorted | ī shortened | docs/ipc/class_17/5_cons_3.md | `can be **lengthened** or **shortened**` | wrong |
| 4629 | details | ā shorted | ā shortened | docs/ipc/class_17/5_cons_3.md | `yaṃ kiñci yiṭṭhaṃ v**a** hutaṃ v**a** loke,` | wrong |
| 4629 | sandhi | yaṃ kiñci yiṭṭhaṃ va hutaṃ va loke,␠␠ | yaṃ kiñci yiṭṭhaṃ va hutaṃ va loke, (trailing spaces removed) | docs/ipc/class_17/5_cons_3.md | `yaṃ kiñci yiṭṭhaṃ v**a** hutaṃ v**a** loke,` | wrong |
| 416290 | details | ā shorted | ā shortened | docs/ipc/class_17/5_cons_3.md | `pūj’ārahe pūjayato, buddhe yadi v**a** sāvake.` | wrong |
| 416290 | sandhi | buddyadi va sāvake. | buddhe yadi va sāvake. [corrupted: "buddyadi"] | docs/ipc/class_17/5_cons_3.md | `pūj’ārahe pūjayato, buddhe yadi v**a** sāvake.` | wrong |
| 46463 | details | consonant is reduplicated | ī shortened, consonant reduplicated [row shows nī > ni + dd; meeting `long vowel + consonant` and result `idd` already say so; matches the Poss 2 wording of the other long-vowel rows] | docs/ipc/class_17/4_cons_2.md | `the vowel can be **shortened**` | wrong |
| 4620 | details | consonant is reduplicated | ī shortened, consonant reduplicated [nī mita > nimmita; same defect] | docs/ipc/class_17/4_cons_2.md | `the vowel can be **shortened**` | wrong |
| 46468 | details | consonant is reduplicated | ī shortened, consonant reduplicated [nī vāna > nibbāna; same defect] | docs/ipc/class_17/4_cons_2.md | `the vowel can be **shortened**` | wrong |
| 4628 | example | anupavāda anupaghāta | anupavādo anupaghāto [sandhi cell has the -o endings; only the length changes] | docs/ipc/class_17/5_cons_3.md | `an**ū**pavādo an**ū**paghāto,` | wrong |
| 4632 | example | neso | n'eso [lesson names the word n'eso; row 4632 `meeting` is `neso + consonant in verse`, which needs the same change] | docs/ipc/class_17/6_cons_4.md | `The **o** in **so,** **eso & n’eso** may be changed to **a**` | wrong |
| 4632 | sandhi | sampassataṃ brāhmaṇa nesa dhammo | sampassataṃ brāhmaṇa n'esa dhammo [straight apostrophe per owner rule in kamma/edits/common.md; lesson page itself writes the curly `’`] | docs/ipc/class_17/6_cons_4.md | `sampassataṃ brāhmaṇa **n’esa d**hammo.` | wrong |
| 4632 | result | nesa | n'esa | docs/ipc/class_17/6_cons_4.md | `sampassataṃ brāhmaṇa **n’esa d**hammo.` | wrong |
| 4632 | meeting | neso + consonant in verse | n'eso + consonant in verse | docs/ipc/class_17/6_cons_4.md | `The **o** in **so,** **eso & n’eso** may be changed to **a**` | wrong |

### Unsure

- 4622 (dur labha > dullabha): meeting `r + l` and details `consonant is reduplicated` describe r assimilating to l, not Possibility #1 (vowel + consonant). The lesson teaches only vowel-final words. Probably belongs in `assim.tsv`; the lesson does not settle it.
- 46221 (ava > o lujjati > ullujjati): the example says `ava > o`, which would give `ollujjati`, but the sandhi has `ull`. DPD (`ullujjati`) gives `ud + lujja + ti`, so the change is d + l > ll, not vowel + l. Neither the lesson nor `okkanti` supports the example. Needs an owner decision (fix the example and move to `assim.tsv`, or drop the row).
- 46200 (opamma): DPD gives `upa > opa + √mā + a + *ya`; the change is m + y > mm, not a vowel + m reduplication. `meeting` `vowel + m` and `details` do not fit; the lesson has no m + y rule here (m + y > ññ is in the niggahita pages and is not the same). Not settled by the lesson.
- 4630 (bhovādī > bhovādi nāma so hoti): the example is not in the lesson. Row is plausible as Possibility #3 shortening (the pattern fix above assumes this).
- 4627 (nāsiṃsati > n'āsiṃsatī lokam'imaṃ): lesson line is `nāsiṃsat**ī** lokamimaṃ parañ’cā’ti.`, with no apostrophes after `nāsiṃsatī` or inside `lokamimaṃ`. The TSV adds `n'` and `m'`. Straight/curly rule and sandhi marking are owner decisions.
- 46246 (se yathā’pi) and 46331 (sa mānam’eti): these cells use the curly `’` like the lesson page; kamma/edits/common.md says Pāḷi sandhi apostrophes are straight `'`. Not changed here because the lesson page itself is curly.
- 46465 (ittha nāma > itthannāma): not a lesson example. Fits Possibility #1 (vowel + n) so no finding.
- Poss 5 table row i**ti** + **ā**si > i**cc**āsi has no row; it is the same change as 411635, so not reported as missing.

## m_sandhi.tsv

Lesson files: docs/ipc/class_17/8_nig_1.md, 9_nig_2.md, 10_nig_3.md, 11_nig_4.md, 12_nig_5.md, 13_nig_6.md, 14_nig_7.md, 15_nig_8.md, 16_nig_9.md, 17_nig_10.md
Rows checked: 61 (all; pattern is `niggahita-sandhi` on every row)

### Coverage

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| Poss 1 | ṃ stays before consonant | evaṃ vutte, saṃ khitta, saṃ sandati, evaṃ diṭṭhī | covered | 4700 (47001, 47002, 47000) |
| Poss 2 | ṃ + guttural > ṅ | kālaṅkata, ahaṅkāra, saṅkhāra, atthaṅgata, saṅgha | covered | 47047, 47048, 4702, 4703, 4704 |
| Poss 2 | ṃ + palatal > ñ | dhammañca, sañchavī, sañjāti, sañjhā, saññā | covered | 4705, 47060, 4707, 4708, 4709 |
| Poss 2 | ṃ + retroflex > ṇ | saṇṭhāna, saṇṭhahati, saṇḍāsa | covered | 47470, 474700, 474747 |
| Poss 2 | ṃ + dental > n | santāpeti, santhata, sandasseti, sandhāvita, sannicaya | covered | 474720, 47473, 474740, 47475, 47476 |
| Poss 2 | ṃ + labial > m | upasampadā, samphassa, abhisambuddha, paṭisambhidā, sammajjati | covered | 47477, 47478, 47479, 4720, 472470 |
| Poss 3 | ṃ + l > ll | sallapati, sallekha, paṭisallīna, pulliṅga | covered | 4722, 47221 |
| Poss 4 | ṃ + e > ññ | taññeva, ahaññeva, paccattaññeva | covered | 4723, 47230, 47231 |
| Poss 4 | ṃ + h > ñ | ayañhi, evañhi, kiñhi | covered | 47240, 47241, 4724 |
| Poss 5 | ṃ + y > ññ | yaññadeva, saññata, saññoga, visaññutta | covered | 47251, 4725, 47250 |
| Poss 6 | ṃ + vowel > m | tamahaṃ, etamahaṃ, tamatthaṃ, yamāhu, kimassa | covered | 4726, 47260, 47261 |
| Poss 6 | ṃ + vowel > d | etadavoca, yadidaṃ, etadeva, yaññadeva | covered | 4727, 47270, 47271 |
| Poss 7 | ṃ elided, vowel lengthened | imāhaṃ, ekamidāhaṃ, evāhaṃ | covered | 47280, 47281, 4728 |
| Poss 8 | ṃ elided before consonant (verse) | buddhāna sāsanaṃ, ariyasaccāna dassanaṃ, paresa pāva, vanasmi vānaro, pajaheyyu dukkhaṃ | covered | 4729, 47290, 47291 |
| Poss 9 | vowel elided, ṃ > nasal | abhinandunti, ahanti, appampi, ayampi, dutiyampi, evampi | covered | 4730, 47300 |
| Poss 9 | vowel elided, ṃ stays | kaṃsi, cakkaṃva, rukkhaṃva | covered | 47301 |
| Poss 10 | ṃ inserted before consonant | avaṃsiro, aṇuṃ thūlāni, yāvañc'idha | covered | 47348, 47349 |
| Poss 10 | ṃ inserted before vowel (then ṃ > m) | ek**a** + **ā**sīna > eka**m**āsīna | missing | new |

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 4705 | details | ṃ become nasal of the guttural group | ṃ become nasal of the palatal group | docs/ipc/class_17/9_nig_2.md | `**ṃ + palatal (c ch j jh ñ) \> ñ**` | wrong |
| 47300 | details | ṃ become nasal of the dental group, a elided | ṃ become nasal of the labial group, a elided [dutiyaṃ api > dutiyampi: ṃ + p, labial m] | docs/ipc/class_17/16_nig_9.md | `| dutiya**ṃ** | **a**pi | dutiya**m**pi | for the second time |` | wrong |
| 47301 | details | ṃ become nasal of the dental group, a elided | ṃ remained, a elided [result is `ṃ`; no nasal change] | docs/ipc/class_17/16_nig_9.md | `| ka**ṃ** | **a**si | ka**ṃ**si | (under) whom are you (ordained)? |` | wrong |
| 47348 | meeting | vovel + consonant (guttural) | vowel + consonant [s is not guttural; also typo "vovel"] | docs/ipc/class_17/17_nig_10.md | `A **ṃ** may be inserted **before** a **vowel** or a **consonant**.` | wrong |
| 47349 | meeting | vovel + consonant (guttural) | vowel + consonant (palatal) [c is palatal; also typo "vovel"] | docs/ipc/class_17/17_nig_10.md | `| yāv**a** | **c**a idha | yāva**ñ**c’idha | and as long as |` | wrong |
| 47347 | meeting | vovel + consonant (guttural) | vowel + consonant (guttural) [typo "vovel" only; g is guttural] | docs/ipc/class_17/17_nig_10.md | `A **ṃ** may be inserted **before** a **vowel** or a **consonant**.` | wrong |
| 4729 | sandhi | buddhānasāsanaṃ | buddhāna sāsanaṃ [lesson keeps the word break; row 47291 already does] | docs/ipc/class_17/15_nig_8.md | `| buddhāna**ṃ** | **s**āsanaṃ | buddhān**a** sāsanaṃ | teaching of the Buddhas |` | wrong |
| 47290 | sandhi | ariyasaccānadassanaṃ | ariyasaccāna dassanaṃ | docs/ipc/class_17/15_nig_8.md | `| ariyasaccāna**ṃ** | **d**assanaṃ | ariyasaccān**a** dassanaṃ | seeing the noble truths |` | wrong |
| new | row | | Poss 10, ṃ inserted before a vowel: example `eka āsīna`, sandhi `ekamāsīna`, details `ṃ insertion, ṃ become m`, result `m`, meeting `vowel + vowel`, pattern `niggahita-sandhi` | docs/ipc/class_17/17_nig_10.md | `| ek**a** | **ā**sīna | eka**m**āsīna | adj. sitting alone |` | missing |

### Unsure

- 47271 (yaṃ yad eva > yaññadeva, `ṃ become d`, result `d`): the sandhi `yaññadeva` also contains the ṃ + y > ññ change (row 47250 has the same example and sandhi). The lesson lists it under `ṃ + vowel > d` (`| yaṃ ya**d** | **e**va | ya**ññ**a**d**eva | whatsoever |`), so the row follows the lesson, but the example/sandhi are identical to 47250 and only the d part is described.
- 47281 (ekaṃ idaṃ ahaṃ > ekamidāhaṃ): `details` and `result` cover only the second change (ṃ elided, a lengthened); the first change (ekaṃ + idaṃ, ṃ > m) is not described. The lesson row has both. Whether to extend `details` is a style call.
- 47290, 4729, 47291 (Poss 8): `result` is empty, while the lesson bolds the final vowel (`buddhān**a**`, `vanasm**i**`). Other elision rows (Poss 7) give the vowel in `result`. Lesson does not say what `result` should hold.
- Poss 10 `aṇuṃ thūlāni` (ṃ inserted before th, left unchanged): same sub-case as `avaṃsiro`, so not reported missing.
- Poss 2 retroflex ṭ, ḍh, ṇ and Poss 2 palatal ch/ñ: no lesson example, groups covered by other rows.
- 47349 sandhi `yāvañc'idha` uses the straight apostrophe; lesson page writes `’`. Matches the owner rule, no change.

## alph.tsv

Lesson files: docs/ipc/class_17/1_alphabet_analys.md, docs/bpc/class_2/2_alphabet.md
Rows checked: 9 (all)

### Coverage

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| alphabet | Vowels (sara), 8 | a ā i ī u ū e o | covered | 4800 |
| alphabet | Consonants (vyañjana), 25 | k kh ... m | covered | 48048 |
| alphabet | Ungrouped (avagga), 8 | y r l v s h ḷ ṃ | covered (wrong name, see Findings) | 4802 |
| alphabet | Guttural (kaṇṭhaja, kavagga) | k kh g gh ṅ | covered | 4803 |
| alphabet | Palatal (tāluja, cavagga) | c ch j jh ñ | covered | 4804 |
| alphabet | Cerebral or Retroflex (muddhaja, ṭavagga) | ṭ ṭh ḍ ḍh ṇ | covered | 4805 |
| alphabet | Dental (dantaja, tavagga) | t th d dh n | covered | 4806 |
| alphabet | Labial (oṭṭhaja, pavagga) | p ph b bh m | covered | 4807 |
| alphabet | Alphabetical order, 41 letters | a ... ṃ | covered | 4808 |
| alphabet | Unvoiced (aghosa) | k kh c ch ṭ ṭh t th p ph | missing | new |
| alphabet | Voiced (ghosavant) | g gh ṅ ... | missing | new |
| alphabet | Unaspirates (sithila) | k g c j ṭ ḍ t d p b | missing | new |
| alphabet | Aspirates (dhanita) | kh gh ch jh ṭh ḍh th dh ph bh | missing | new |
| alphabet | Nasals (nāsika) | ṅ ñ ṇ n m | missing | new |

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 4802 | abbrev | Semi-Vowels | Ungrouped | docs/ipc/class_17/1_alphabet_analys.md | `**8 Ungrouped (avagga)**` | wrong |
| 4802 | pali | antaṭṭha | avagga [`antaṭṭha` is on neither the IPC nor the BPC page; see Unsure for the BPC wording] | docs/ipc/class_17/1_alphabet_analys.md | `**8 Ungrouped (avagga)**` | wrong |
| 48048 | meaning | (last line ends) `p ph b bh m<br>` | remove the trailing `<br>` after `p ph b bh m` [row 4808 ends its last line without `<br>`; same table in lesson has no trailing break] | docs/ipc/class_17/1_alphabet_analys.md | `| **p** | **ph** | **b** | **bh** | **m** |` | wrong |
| new | row | | Unvoiced / Voiced: abbrev `Unvoiced`, pali `aghosa`; abbrev `Voiced`, pali `ghosavant` (two rows; meaning = letters, type `alphabet`) | docs/ipc/class_17/1_alphabet_analys.md | `| Unvoiced / (*aghosa*) | | Voiced / (*ghosavant*) | | |` | missing |
| new | row | | Unaspirates (sithila), Aspirates (dhanita), Nasals (nāsika): three rows, pali = the term in brackets | docs/ipc/class_17/1_alphabet_analys.md | `| Unaspirates / (*sithila*) | Aspirates / (*dhanita*) | Unaspirates / (*sithila*) | Aspirates / (*dhanita*) | Nasals[^28] / (*nāsika*) |` | missing |

(The five terms are not in any TSV; grep of all grammar TSVs for aghosa, ghosavant, sithila, dhanita, nāsika found nothing. Whether they belong in `alph.tsv` is an owner call; all five are defined on the IPC page.)

### Unsure

- 4802: BPC page says `**8 Other Consonants & Semi-vowels**` (`docs/bpc/class_2/2_alphabet.md`), the IPC page says `**8 Ungrouped (avagga)**`. The two pages name the same 8 letters differently; the current TSV `Semi-Vowels` matches BPC only in part and neither gives `antaṭṭha`. Which name the card should use is an owner decision. The IPC proposal above follows the IPC page.
- 48048: explanation `25 letters` matches IPC (`**25 Consonants (vyañjana)**`); BPC says `There are 8 vowels and 33 consonants in the Pāḷi alphabet.` (25 + 8 ungrouped). A page conflict, not a TSV error.
- 4800 and BPC: BPC's vowel list is `**8 Vowels (sara) a ā i ī u ū e o**`, consistent with the TSV.
- 4808: abbrev `pali order` has no diacritics; BPC writes `Pāḷi alphabetical order is from a to ṃ.` Style only; lesson does not name the card.
- 4803 to 4807: BPC gives the group names and Pāḷi terms (kaṇṭhaja, tāluja, muddhaja, dantaja, oṭṭhaja) but no vagga names; IPC gives both. No conflict.
