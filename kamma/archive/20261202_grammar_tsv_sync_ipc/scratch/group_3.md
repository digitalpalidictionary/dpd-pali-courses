# Group 3 report

## assim.tsv

Lesson files: docs/ipc/class_18/1_phonetic.md, docs/ipc/class_18/2_as_ya.md, docs/ipc/class_18/3_as_ta.md, docs/ipc/class_18/4_as_na.md, docs/ipc/class_18/5_as_sa.md, docs/ipc/class_18/6_as_sum.md, docs/ipc/class_18/8_as_misc.md, docs/bpc/class_4/7_basic_assim.md
Rows checked: 118 (all)

### Coverage

Every pair in the lesson tables, the 6_as_sum.md summary and the BPC class-4 page has at least one row. The BPC class-4 pairs (c+y, j+y, d+y, dh+y, n+y, p+y, bh+y, m+y, v+y, s+y) are all covered by IPC-based rows, so nothing is missing here (BPC `vuddhi.tsv` also holds 20 `basic_assimilation` rows).

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| y | k+y>kk | sakka | covered | 4900 |
| y | c+y>cc | muccati, vivicca | covered | 49030 |
| y | j+y>jj | vibhajja, rajja | covered | 4910 |
| y | t+y>cc | sacca, nipacca | covered | 4904 |
| y | th+y>cch | kaccha, taccha, racchā | covered | 4906 |
| y | d+y>jj | majja, chijjati | covered | 49490 |
| y | dh+y>jjh | bujjhati | covered | 494949 |
| y | n+y>ññ | jañña, maññati, haññati | covered | 494920 |
| y | p+y>pp | ruppati, tappati, dippati | covered | 4932 |
| y | bh+y>bbh | ārabbha, labbhati | covered | 4935 |
| y | m+y>mm | āgamma, sammati | covered | 4937 |
| y | l+y>ll | kalla, jalla | covered | 49390 |
| y | v+y>bb | dibbati, sibbati | covered | 4934 |
| y | s+y>ss | dissati, mussati | covered | 4942 |
| y | h+y>yh | upanayhati, gayhati-type | covered | 49380 |
| t | c+t>tt / c+t>kk | vimutta / pakka | covered | 49249 / 49049 |
| t | ch+t>ṭṭh | puṭṭha | covered | 49494 |
| t | j+t>tt / j+t>bb | saṃyutta / tibba | covered | 4922 / 4933 |
| t | j / jj+t>gg | bhagga, nimugga | covered | 49450 |
| t | jj+t>ṭṭh | sammaṭṭha | covered | 494950 |
| t | t+t>tt; d+t>tt | paṭiyatta; matta | covered | 49251; 4923 |
| t | dh+t>ddh | buddha | covered | 4927 |
| t | n+t>t | hata | covered | 49497 |
| t | p+t>tt / p+t>pp | santatta / tippa | covered | 4924 / 49349 |
| t | bh+t>ddh | laddha | covered | 4928 |
| t | m+t>nt / m+t>t | danta / gata | covered | 49290 / 49498 |
| t | r+t>t / r+t>tt / r+t>ṭ | mata / kattabba / vivaṭa | covered | 49499 / 4925 / 49493 |
| t | s+t>ṭṭh / s+t>tth | diṭṭhi / sattha | covered | 49495 / 4926 |
| t | h+t>ḷh | mūḷha | covered | 419454 |
| n | d+n>nn; r+n>ṇṇ | bhinna; tiṇṇa | covered | 4930; 49496 |
| s | j+s>kkh; t+s>cch; p+s>cch; s+s>cch | titikkhati; tikicchati; jigucchati; jighacchati | covered | 4902; 49050; 4907; 4908 |
| misc | d+p, d+g, r+c, r+th, r+k, r+m | uppajjati, uggaṇhāti, duccarita, duṭṭhulla, nikkuha, nimmala | covered | 49322, 49453, 49042, 494954, 49051, 49372 |
| misc | Sanskrit-cluster roots after vowel-final prefix | pakkamati, upaṭṭhāpeti, paṭiggaheti, paṭissuṇāti | covered | 49454, 49455, 49456, 49457 |
| phonetic | progressive/regressive/reciprocal examples (damma, tatta, uppanna, buddha, laddha, jiṇṇa) | 1_phonetic.md | covered by the same pairs (m+y, p+t, d+n, dh+t, bh+t, r+n) | 4937, 4924, 4930, 4927, 4928, 494960 |

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 4939 | example | `√gal > jal ya` | `√jal ya` (lesson has root √jal; no √gal > jal change is taught; DPD also gives √jal) | docs/ipc/class_18/2_as_ya.md | `\| √jal + ya \| ja**ll**a \| nt. mud \|` | wrong |
| 4902 | example | `√tij > tijtij sa ti` | `√tij > titij sa ti` (lesson reduplicates to titij) | docs/ipc/class_18/5_as_sa.md | `\| √tij + tij \> titij + sa + ti \| titi**kkh**ati \| pr. endures \|` | wrong |
| 49452 | result | `bb<br>⏎gg` | `bb<br>gg` (stray newline after `<br>`; only row in the file with this) | docs/ipc/class_18/3_as_ta.md | `\| ud + √vij + ta \| ubbi**gg**a \| pp. startled \|` | wrong |
| 49452 | meeting | `d + v<br>⏎j + t` | `d + v<br>j + t` (same stray newline) | docs/ipc/class_18/3_as_ta.md | `\| ud + √vij + ta \| ubbi**gg**a \| pp. startled \|` | wrong |

### Unsure

- 4908 (jighacchati): lesson gives the fem. noun `| √ghas + ghas \> jighas + sa + ā | jigha**cch**ā | fem. hunger |`, not the verb jighacchati. The row's verb form is valid in DPD (jighacchati, desid of ghasati) and the change s+s>cch is the same, so I do not flag it.
- 49451 (nimugga, `meeting` `j + t`): the stem is mujj, so strictly jj + t; but the lesson heading is `**j / jj + t \> gg**` and 6_as_sum.md writes `| gg | j + t | ni √mu**jj t**a | nimu**gg**a |`. Lesson does not settle it; matches the summary.
- 49452 (ubbigga): the `d + v` > bb meeting is not a rule taught in class 18 (8_as_misc.md covers only ud + p and ud + g). The row is the only one carrying it; DPD gives `ud + √vij > bij + ta`. Decide whether the d+v line stays.
- 49250 (vicitta, `vi √cit ta`, t+t>tt): not a lesson word; the lesson has paṭiyatta (t+t>tt) and vivitta. The change is consistent with the t+t rule, so left as is.
- 4909 (nisajja, `ni √sad ya`): not a lesson word; d+y>jj rule fits. 4938 abhiruyha and 49381 avisayha likewise follow h+y>yh.
- Class-4 pairs: none missing, so vuddhi.tsv was not needed.
- `details` is empty in all 118 rows, which is the file convention; not checked further.
- The metathesis, epenthesis, aspiration and simplification examples in 1_phonetic.md are not assimilation and are not expected in this file (vuddhi.tsv has 4 `metathesis` rows).

## mx_sandhi.tsv

Lesson files: docs/ipc/class_18/7_mix_san.md
Rows checked: 22 (all)

### Coverage

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| mixed | di > dy > jj | yajjevaṃ, sajju | covered | 5000, 5001 |
| mixed | dhi > dhy > jjh | bojjhaṅga, ajjhāvasati | covered | 510050, 50051 |
| mixed | bhi > bhy > bbh | abbhuggacchati, abbhācikkhati | covered | 5002, 50020 |
| mixed | pi > py > pp | appekacce, appekadā | covered | 5003, 50030 |
| mixed | ri > li > ly > ll | pallaṅka, vipallāsa | covered | 5004, 50105 |
| mixed | ti > ty > cc | acceti, accuṇha | covered | 5006, 5007 |
| augment | -a- augment after ti/pati (ti+a) | accayāsi, paccalattha, paccaññāsi (also accaruci, accatari, paccabhāsi, paccapādi, paccassosi) | covered (rule) | 5008, 5009, 5010 |
| augment | bhi + a | abbhaññāsi | covered | 50021 |
| augment | dhi + a | ajjhabhāsi, addhabhavi | covered | 50052, 5011 |
| augment | ā + a | āpādi | covered | 5012 |
| augment | u + a | pātvākāsi | covered | 5013 |
| augment | ud + a + v > bb | udabbadhi, udabbahi | covered | 5014, 5015 |
| augment | na + abhi + a (nā-) | nābbhaññāsi | not in mx_sandhi; the form is in aor.tsv and upasagga.tsv only | see Unsure |

### Findings

None.

### Unsure

- Rows 5012–5015, `pattern` labels `vowel-sandhi` / `consonant-sandhi` (rows 5012 and 5013 are vowel changes: `ā + a > ā`, `u + a > vā`; rows 5014 and 5015 are a consonant change `v > bb`). All four are taught on the same lesson page, in the augment table `| udabbadhi | ud + a + √vadh \> badh + i | destroyed |` under the heading `# Mixed Sandhi (vomissaka-sandhi)`. The lesson page does not split them into vowel or consonant sandhi, so the labels are not contradicted. The labels match the content of each row (vowel-only or consonant-only change) and presumably route the cards to the subdecks 16 and 17. If the labels are meant to say "which lesson this belongs to", they would be `mixed-sandhi`. The lesson cannot decide this; owner choice.
- 5001 (sajju): `meeting` is `a + di` while every other di/dhi/bhi row has the form `Xi + vowel`. Lesson line `| **di \> dy \> jj** | sa √div \> dyu \> **jj**u | sa**jj**u |` does not say what met. Not a lesson contradiction.
- 5011 (addhabhavi): `result` is `adhi > adhy > addh` while the sibling dhi rows show `dhi > dhy > jjh`; the lesson only gives the word (`| addhabhavi | adhi + a + bhava + i | overwhelmed |`) and states no ddh rule, so the correct result string cannot be settled from the lesson.
- 5013 (pātvākāsi): `result` `vā` and `meeting` `u + a` are consistent with the lesson line `| pātvākāsi | pātu + a + kā + si | displayed |`; the lengthening is not explained in the lesson, so not a finding.
- Augment-table words with no row (accaruci, accatari, nābbhaññāsi, paccabhāsi, paccapādi, paccassosi): the rule of each is covered by a sibling row (ti+a, na+abhi is vowel sandhi). nābbhaññāsi, accaruci, accatari, paccabhāsi, paccapādi, paccassosi appear in aor.tsv/upasagga.tsv; none in other sandhi TSVs. Not reported as missing because coverage is by rule.

## as_masc.tsv

Lesson files: docs/ipc/class_18/10_irreg_masc.md
Rows checked: 17 (all)

### Coverage

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| as-masc | nom sg | mano | covered | 51516 |
| as-masc | nom pl | manā | covered | 51051 |
| as-masc | acc sg | manaṃ / mano | covered | 5102, 51516 |
| as-masc | acc pl | mane | covered | 51512 |
| as-masc | instr sg | manasā / manena | covered | 5106, 51514 |
| as-masc | instr pl | manehi | covered | 51513 |
| as-masc | dat sg | manaso / manassa | covered | 51510, 515151 |
| as-masc | dat pl | manānaṃ | covered | 5105 |
| as-masc | abl sg | manasā / manā / manamhā / manasmā | covered | 5106, 51051, 5103, 5108 |
| as-masc | abl pl | manehi | covered | 51513 |
| as-masc | gen sg / pl | manaso / manassa; manānaṃ | covered | 51510, 515151; 5105 |
| as-masc | loc sg | manasi / mane / manamhi / manasmiṃ | covered | 5107, 51512, 5104, 5109 |
| as-masc | loc pl | manesu | covered | 51515 |
| as-masc | voc sg | mana / manā | covered | 5100, 51051 |
| as-masc | voc pl | manā | covered | 51051 |

Row tags checked against the table: `manā` (nom pl, abl sg, voc sg & pl) is correct, `mane` (acc pl, loc sg) is correct, `manasā` (instr sg, abl sg) is correct, `manehi`, `manānaṃ`, `manaso`, `manassa`, `mano` are correct. English glosses match the tags.

### Findings

The only issues are asymmetric `related` pairs (convention (b)): the other row lists the form, but this row does not list it back.

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 51516 | related | (empty) | `manaṃ` (5102 `manaṃ` lists `mano`) | docs/ipc/class_18/10_irreg_masc.md | `\| 2.acc \| man**aṃ** / man**o** \| man**e** \|` | wrong |
| 5106 | related | (empty) | `manena<br>manā<br>manamhā<br>manasmā` (51514 `manena` and the four abl sg rows list `manasā`) | docs/ipc/class_18/10_irreg_masc.md | `\| 3.inst \| man**asā** / man**ena** \| man**ehi** \|` and `\| 5.abl \| man**asā** / man**ā** / man**amhā** / man**asmā** \| man**ehi** \|` | wrong |
| 51512 | related | (empty) | `manasi<br>manamhi<br>manasmiṃ` (5104, 5107, 5109 list `mane`) | docs/ipc/class_18/10_irreg_masc.md | `\| 7.loc \| man**asi** / man**e** / man**amhi** / man**asmiṃ** \| man**esu** \|` | wrong |
| 51051 | related | (empty) | `manamhā<br>manasmā<br>manasā<br>mana` (the abl rows and 5100 `mana` list `manā`) | docs/ipc/class_18/10_irreg_masc.md | `\| 8.voc \| man**a** / man**ā** \| man**ā** \|` and `\| 5.abl \| man**asā** / man**ā** / man**amhā** / man**asmā** \| man**ehi** \|` | wrong |

### Unsure

- Row 5100 `mana` lists `manā` as related while `manā` row lists `mana` only after the fix above; fine.
- Compound form in `-o` (manokamma) has no row; it is not a case slot, so not reported.

## go_masc.tsv

Lesson files: docs/ipc/class_18/10_irreg_masc.md
Rows checked: 18 (all)

### Coverage

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| go-masc | nom sg / voc sg | go | covered | 52523 |
| go-masc | nom pl / acc pl / voc pl | gāvo / gavo | covered | 525252, 52520 |
| go-masc | acc sg | gāvuṃ / gavaṃ | covered | 52522, 52052 |
| go-masc | instr sg | gāvena / gavena | covered | 5208 (gāvena only in `related`) |
| go-masc | instr pl / abl pl | gohi / gobhi | covered | 52525, 52524 |
| go-masc | dat / gen sg | gāvassa / gavassa | covered | 5206 (gāvassa only in `related`) |
| go-masc | dat / gen pl | gavaṃ / gunnaṃ | covered | 52052, 52527 |
| go-masc | abl sg | gāvā / gāvasmā / gāvamhā / gavā / gavasmā / gavamhā | covered | 5200, 5202, 5204 (others only in `related`) |
| go-masc | loc sg | gāve / gāvasmiṃ / gāvamhi / gave / gavasmiṃ / gavamhi | covered | 5207, 5205, 5203 (gāve, gāvasmiṃ, gāvamhi only in `related`) |
| go-masc | loc pl | gāvesu / gavesu / go**su** | covered | 5209, 52526 (gāvesu only in `related`) |

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 52527 | related | `gavaṃ␠` | `gavaṃ` (trailing space) | docs/ipc/class_18/10_irreg_masc.md | `\| 4.dat \| gāv**assa** / gav**assa** \| gav**aṃ** / gun**naṃ** \|` | wrong |
| 52052 | related | (empty) | `gunnaṃ<br>gāvuṃ` (52527 `gunnaṃ` lists `gavaṃ`; 52522 `gāvuṃ` lists `gavaṃ`) | docs/ipc/class_18/10_irreg_masc.md | `\| 2.acc \| gāv**uṃ** / gav**aṃ** \| gāv**o** / gav**o** \|` | wrong |

All tags and `eng` lines (singular vs plural, "o cow!", "o cows!") match the table. All `related` lists for the abl sg, loc sg and loc pl rows are complete and symmetric.

### Unsure

- `gāvā`, `gāvamhā`, `gavasmā` (abl sg), `gāvena`, `gāvassa`, `gāve`, `gāvamhi`, `gāvasmiṃ`, `gāvesu`, `gavesu` have no own rows, only appear in `related`. Per the fixed conventions the slots are covered; I did not report them as missing.

## a2_masc.tsv

Lesson files: docs/ipc/class_18/10_irreg_masc.md
Rows checked: 11 (all)

### Coverage

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| a2-masc | nom sg | attā | covered | 53053 |
| a2-masc | nom / acc / voc pl | attāno | covered | 5309 |
| a2-masc | acc sg | attānaṃ / attaṃ | covered | 5304, 5302 |
| a2-masc | instr sg | attanā / attena | covered | 5303, 53530 |
| a2-masc | instr / abl pl | attanehi | covered | 5305 |
| a2-masc | dat / gen sg | attano | covered | 5308 |
| a2-masc | dat / gen pl | attānaṃ | covered | 5304 |
| a2-masc | abl sg | attanā | covered | 5303 |
| a2-masc | loc sg | attani | covered | 5307 |
| a2-masc | loc pl | attanesu | covered | 5306 |
| a2-masc | voc sg | attā / atta | covered | 53053, 5300 |

### Findings

Only asymmetric `related` pairs.

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 5304 | related | (empty) | `attaṃ` (5302 `attaṃ` lists `attānaṃ`) | docs/ipc/class_18/10_irreg_masc.md | `\| 2.acc \| att**ānaṃ** / att**aṃ** \| att**āno** \|` | wrong |
| 5303 | related | (empty) | `attena` (53530 `attena` lists `attanā`) | docs/ipc/class_18/10_irreg_masc.md | `\| 3.inst \| att**anā** / att**ena** \| att**anehi** \|` | wrong |
| 53053 | related | (empty) | `atta` (5300 `atta` lists `attā`) | docs/ipc/class_18/10_irreg_masc.md | `\| 8.voc \| att**ā** / att**a** \| att**āno** \|` | wrong |

Tags and `eng` lines all match the table.

### Unsure

None.

## raja_masc.tsv

Lesson files: docs/ipc/class_18/10_irreg_masc.md
Rows checked: 21 (all)

### Coverage

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| raja-masc | nom sg | rājā | covered | 54054 |
| raja-masc | nom / acc / voc pl | rājāno | covered | 5406 |
| raja-masc | acc sg | rājānaṃ / rājaṃ | covered | 5405, 5402 |
| raja-masc | instr sg | raññā / rājena | covered | 54547, 54540 |
| raja-masc | instr pl | rājūhi / rājehi | covered | 54544, 5409 |
| raja-masc | dat / gen sg | rañño / rājino | covered | 5420, 54543 |
| raja-masc | dat / gen pl | raññaṃ / rājānaṃ / rājūnaṃ | covered | 54548, 5405, 54545 |
| raja-masc | abl sg | raññā / rājamhā / rājasmā | covered | 54547, 5403, 5407 |
| raja-masc | abl pl | rājūhi / rājehi | covered | 54544, 5409 |
| raja-masc | loc sg | rājini / raññe / rājamhi / rājasmiṃ | covered | 54542, 54549, 5404, 5408 |
| raja-masc | loc pl | rājūsu / rājesu | covered | 54546, 545454 |
| raja-masc | voc sg | rāja / rājā | covered | 5400, 54054 |

### Findings

Only asymmetric `related` pairs.

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 5405 | related | (empty) | `rājaṃ<br>raññaṃ<br>rājūnaṃ` (5402, 54548, 54545 list `rājānaṃ`) | docs/ipc/class_18/10_irreg_masc.md | `\| 2.acc \| rāj**ānaṃ** / rāj**aṃ** \| rāj**āno** \|` and `\| 4.dat \| ra**ñño** / rāj**ino** \| ra**ññaṃ** / rāj**ānaṃ** / rāj**ūnaṃ** \|` | wrong |
| 54547 | related | (empty) | `rājena<br>rājamhā<br>rājasmā` (54540, 5403, 5407 list `raññā`) | docs/ipc/class_18/10_irreg_masc.md | `\| 3.inst \| ra**ññā** / rāj**ena** \| rāj**ūhi** / rāj**ehi** \|` and `\| 5.abl \| ra**ññā** / rāj**amhā** / rāj**asmā** \| rāj**ūhi** / rāj**ehi** \|` | wrong |
| 54054 | related | (empty) | `rāja` (5400 `rāja` lists `rājā`) | docs/ipc/class_18/10_irreg_masc.md | `\| 8.voc \| rāj**a** / rāj**ā** \| rāj**āno** \|` | wrong |

Tags and `eng` lines all match the table (instr "with", abl "from", dat "for", gen "of", loc "in", voc "o …!").

### Unsure

None.
