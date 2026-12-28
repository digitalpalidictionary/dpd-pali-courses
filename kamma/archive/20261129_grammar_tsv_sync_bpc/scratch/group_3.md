# Group 3 (Anki subdecks 07-09): grammar TSV vs BPC lesson check

Global notes (apply to several TSVs, listed once here):

- Lesson abbreviation is `inst`; every TSV in this group uses `instr` consistently. No finding.
- Many multi-reading rows (e.g. `nom pl<br>acc pl<br>voc pl`) have fewer `eng` lines than tags (nom and acc merged when the English is identical). This looks like a deliberate convention across the group, so it is not reported per row. The brief says one line per reading; the main agent should decide.
- Multi-slot rows (e.g. `instr sg<br>dat sg<br>abl sg<br>gen sg<br>loc sg`) never carry `related` alternates for the individual slots (e.g. loc sg `-iyaṃ`, `-āyaṃ`); only single-slot rows do. Treated as convention, not reported.

## aa_fem.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 23023 | related | (empty) | avijjāyo | class_7/2_fem_aa.md | `\| 1.nom \| vedan**ā** \| vedan**ā** / vedan**āyo** \|` | wrong |
| 2306 | related | (empty) | devatāyo | class_7/2_fem_aa.md | `\| 1.nom \| vedan**ā** \| vedan**ā** / vedan**āyo** \|` | wrong |
| 23239 | related | (empty) | vedanāyo | class_7/2_fem_aa.md | `\| 1.nom \| vedan**ā** \| vedan**ā** / vedan**āyo** \|` | wrong |

(Sister rows 2304 bhariyāyo, 2307 devatāyo, 23235 gāthāyo already carry the `-ā` alternate, so the `-ā` rows are inconsistent with them.)

### Unsure

- 23234 eng `O Ganges!`: capital O, all other voc lines in the file use lowercase `o …!`. Style only; lesson does not settle it.
- 23023, 2306, 23239 (`nom sg & pl` / `acc pl` / `voc pl`): the first eng line is singular only (`feeling`), so nom pl is not rendered; convention, lesson does not settle it.

## opt.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 2404 | of | `karoti` + newline (stray `\n` in cell) | karoti | class_7/3_opt.md | `\| 1st \| gacche**yyāmi** / gacche \| gacche**yyāma** \|` (data defect, not a lesson rule) | wrong |
| 24246, 24247, 24248 | gramma | `opt 3rd pl` + trailing tab | opt 3rd pl | class_7/3_opt.md | `\| 3rd \| gacch**eyya** / gacche \| gacch**eyyuṃ** \|` (data defect, not a lesson rule) | wrong |
| 2403, 2404, 2405 | related | (empty) | the `-e` alternate: gacche, kare, tiṭṭhe | class_7/3_opt.md | `\| 1st \| gacche**yyāmi** / gacche \| gacche**yyāma** \|` | wrong |
| 24240, 242424, 24242 | related | (empty) | the `-e` alternate: bhāve, jāne, passe | class_7/3_opt.md | `\| 2nd \| gacche**yyāsi** / gacche \| gacche**yyātha** \|` | wrong |
| 24249, 2420, 24224 | related | (empty) | the `-e` alternate: āgacche, vade, vihare | class_7/3_opt.md | `\| 3rd \| gacch**eyya** / gacche \| gacch**eyyuṃ** \|` | wrong |

(The `-e` related finding is a consistency point: the lesson gives `-e` as an alternate for every singular slot, but no singular `-eyya*` row lists it, and `-e` rows 24243-24245 do not list the `-eyya*` forms either. If the convention is to leave `related` empty here, drop these.)

### Unsure

- 2409 bhāvetha: lists `opt 2nd pl`, `pr 2nd pl`, `imp 2nd pl`. The lesson gives only `-eyyātha` for opt 2nd pl, so `bhāvetha` as an opt reading is not taught here. The pr/imp readings belong to other lessons. This row drills a form the lesson does not teach.
- 24243-24245 (bhuñje, icche, jappe): `-e` forms for 3rd, 2nd and 1st sg are as the lesson table says; fine.

## opt_be.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 2508 | gramma | `opt 3rd pl` + trailing tab | opt 3rd pl | class_7/3_opt.md | `\| 3rd \| **assa** / **siyā** \| he could be \| **assu** / **siyaṃsu** / **siyuṃ** \| they could be \|` (data defect) | wrong |

### Unsure

- 2503 pali `assa 1`: homonym number inside `pali`; DPD convention, lesson does not show it.
- The `of` is `atthi` everywhere; the lesson heading says "Optative of √as". Consistent with the other rows, so left.

## abs.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | `-tūna` absolutive: akātūna (abs) | class_8/2_abs_ger.md | `Examples: **disvāna; vatvāna; sutvāna; ovariyāna; akātūna**` and `\| | **-tvāna** | **-tūna** | **-(i)yāna** \|` | missing |
| new | row | | `-(i)yāna` absolutive: ovariyāna (abs) | class_8/2_abs_ger.md | `Examples: **disvāna; vatvāna; sutvāna; ovariyāna; akātūna**` and `\| | **-tvāna** | **-tūna** | **-(i)yāna** \|` | missing |

### Unsure

- 1905 sutvā: the lesson example line also gives `sutvāna`; the row has no `related`. Could add `sutvāna`, lesson does not say it is an alternate of `sutvā` for the slot.
- 1902 disvā: lesson teaches `passitvā` for √dis and shows only `disvāna` as an example; `disvā` itself is not taught. Row drills a form the lesson does not teach (same for 1909 disvāna being only an example).
- 1906 viditvā, 19193 pharitvā: shape `-itvā` to root is taught; these words are not.
- 1908 gahetvā: lesson shows `gaṇhitvā / (=gahetvā)` only as an equivalent.

## ger.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | `-ya > -yha` gerund: abhiruyha (ger; of abhiruhati) | class_8/2_abs_ger.md | `\| √ruh \| to ascend \| abhi + √ruh + ya \| abhiru**yha** \| having climbed \|` | missing |

### Unsure

- 18189 atikkamma and 18180 samatikkamma (double k): the lesson spells `atika**mma**` (single k) in `\| √kam \| to go \| ati + √kam + ya \| atika**mma** \| having surpassed \|`. The TSV double-k is the usual Pāli spelling (likely a lesson typo, to be checked in DPD); not changed.
- 1808 vineyya and 18187 abhibhuyya: `-eyya` / `-uyya` endings are not shown in the lesson (it refers to the Class 4 assimilation of y only). Forms not taught as such.
- 1800 upasampajja: `-jja` shown only via nisajja.

## adv_place.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 17179 | of | aññā + ttha | añña + ttha | class_8/4_adv_place.md | `\| añña \| another \| + ttha \| aññattha \| somewhere else \|` | wrong |
| 1705 | related | yahiṃ | yatra<br>yahiṃ | class_8/4_adv_place.md | `\| ya \| whatever \| + ttha \| yattha (yatra) \| wherever \|` | wrong |
| new | row | | yatra (adv of place; ya + tra; related yattha<br>yahiṃ) | class_8/4_adv_place.md | `\| ya \| whatever \| + ttha \| yattha (yatra) \| wherever \|` | missing |
| new | row | | ekattha (eka + ttha) "in one place" | class_8/4_adv_place.md | `\| eka \| one \| + ttha \| ekattha \| in one place \|` | missing |
| new | row | | kuhiṃ (ka + hiṃ) "where?" (only if the adv_place deck should hold it too) | class_8/4_adv_place.md | `\| ka \| what? \| + hiṃ \| k**u**hiṃ \| where? \|` | missing |

### Unsure

- 1704, 1706, 1708, 171717, 17174, 17175, 17178: second tag `abl sg`. The lesson calls all these forms indeclinable ("from a place") and gives no case tag. Not settled by the lesson.
- Not taught by this lesson at all: idha, iha, ittha (1700, 1707, 17170), yato (1706), katthaci (17172). Their `related` alternates (ida, idha, ittha) are likewise not in the lesson.
- The `of` column mixes formats (`ima + dha`, bare `ta`, `ka`); lesson does not settle the style.

## i_fem.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 2605 | related | (empty) | bhikkhuniyo<br>bhikkhuni | class_8/3_fem.md | `\| 8.voc \| kumār**i** / kumār**ī** \| kumār**ī** / kumār**iyo** \|` | wrong |
| 26266 | related | (empty) | pathaviyo<br>pathavi | class_8/3_fem.md | `\| 8.voc \| kumār**i** / kumār**ī** \| kumār**ī** / kumār**iyo** \|` | wrong |
| 26267 | related | (empty) | sāvatthiyo<br>sāvatthi | class_8/3_fem.md | `\| 8.voc \| kumār**i** / kumār**ī** \| kumār**ī** / kumār**iyo** \|` | wrong |

### Unsure

- 26266 pathavī: lesson spells `**paṭhavī** (earth)` with ṭ; the TSV has `pathavī` (th) in `pali`, `of`, `eng`. Lesson line: `**itthī** (woman), **paṭhavī** (earth), **bhaginī** (sister) etc.` Possibly the DPD headword spelling; stem is consistent inside the TSV.
- 26267 sāvatthī: 3 tags but 2 eng lines (global note); eng also carries `(name of a city)` in the voc line.
- ī-fem has only 3 rows (2605, 26266, 26267), all nom/acc/voc; the other slots use the same endings as i-fem, so no new rows are strictly needed, but no ī-fem-labelled row exists for them.
- 3 ī-fem rows, 2 `related` gaps: voc sg `-i` and nom pl `-iyo` alternates (proposed above) assume the convention is to list alternates for ī-fem as for i-fem.

## u_fem.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | dhātuyaṃ (loc sg, -uyaṃ; related dhātuyā), "in element" | class_8/3_fem.md | `\| 7.loc \| yāg**uyā** / yāg**uyaṃ** \| yāg**usu** / yāg**ūsu** \|` | missing |

### Unsure

None.

## ar_fem.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | inst pl + abl pl: mātūhi (related mātarehi) | class_8/3_fem.md | `\| 3.inst \| māt**arā** / māt**uyā** \| māt**ūhi** / māt**arehi** \|` | missing |
| new | row | | dat pl + gen pl: mātūnaṃ (related mātarānaṃ, mātānaṃ) | class_8/3_fem.md | `\| 4.dat \| māt**uyā** / māt**u** \| māt**arānaṃ** / māt**ānaṃ** / māt**ūnaṃ** \|` | missing |
| new | row | | loc pl: mātaresu | class_8/3_fem.md | `\| 7.loc \| māt**ari** / māt**uyā** \| māt**aresu** \|` | missing |
| new | row | | voc sg: māta (related mātā) | class_8/3_fem.md | `\| 8.voc \| māt**a** / māt**ā** \| māt**ā** / māt**aro** \|` | missing |

### Unsure

- The plural slots (inst/dat/abl/gen/loc pl) have no row for either mātar or dhītar; the lesson table is for mātar and says only "mātu (mātar) and dhītu (dhītar)... irregular in form", so the dhītar plural forms are assumed from the same paradigm.
- dhītu (dat/gen sg) and dhītari (loc sg) have no dhītar row (2802, 2804 exist for mātar only); not stated separately in the lesson.
- 2800 mātā, 2807 dhītā: `voc sg & pl` ā; `related` could list the voc sg `-a` alternate; convention unclear.

## inf.tsv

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

### Unsure

- 2000 kātuṃ / 2008 kattuṃ (each other's `related`): lesson teaches only `k**ā**tuṃ`; `kattuṃ` is not in the lesson.
- 20200 vatthuṃ (vasati): not taught; assimilation not shown in the lesson.
- 20020 pahātuṃ, 2005 samanupassituṃ, 20202 vibhajituṃ, 20203 sacchikātuṃ: words not in the lesson; their formation types are.

## a_nt.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 29029 | gramma, eng | `nom pl<br>abl sg<br>voc sg` / `chairs<br>from chair<br>o chair!` | `nom pl<br>abl sg<br>voc sg<br>voc pl` / `chairs<br>from chair<br>o chair!<br>o chairs!` | class_9/2_nt.md | `\| 8.voc \| citt**a** / citt**ā** \| citt**ā** / citt**āni** \|` | wrong |
| 29294 | gramma, eng | `nom pl<br>abl sg<br>voc sg` / `deaths<br>from death<br>o death!` | `nom pl<br>abl sg<br>voc sg<br>voc pl` / `deaths<br>from death<br>o death!<br>o deaths!` | class_9/2_nt.md | `\| 8.voc \| citt**a** / citt**ā** \| citt**ā** / citt**āni** \|` | wrong |
| 29299 | gramma, eng | `nom pl<br>abl sg<br>voc sg` / `forms<br>from form<br>o form!` | `nom pl<br>abl sg<br>voc sg<br>voc pl` / `forms<br>from form<br>o form!<br>o forms!` | class_9/2_nt.md | `\| 8.voc \| citt**a** / citt**ā** \| citt**ā** / citt**āni** \|` | wrong |
| new | row | | voc sg -a: e.g. citta "o mind!" (of citta) | class_9/2_nt.md | `\| 8.voc \| citt**a** / citt**ā** \| citt**ā** / citt**āni** \|` | missing |

### Unsure

- 29290 cittassa, 29297 maraṇassa, 2922 rūpassa (dat sg + gen sg): the lesson's dat sg alternate `-āya` (`\| 4.dat \| citt**āya** / citt**assa** \| citt**ānaṃ** \|`) is not in `related`; follows the global multi-slot convention.
- 2903 āsane, 2908 citte, 2934 viññāṇe (acc pl + loc sg): loc sg alternates `-amhi` / `-asmiṃ` not in `related`, same convention.
- Words drilled that are not in the lesson's noun list (ṭhāna, sikkhāpada, āsana is): pattern only; no finding.

## i_nt.tsv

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

### Unsure

- 30300 dadhinā, 30306 sappinā (instr sg + abl sg): abl alternates `-imhā` / `-ismā` not in `related`; follows the global multi-slot convention.
- 30309 sucimhi: `suci` is not in the lesson's i-nt word list; paradigm is the same.

## u_nt.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | loc pl -ūsu: e.g. cakkhūsu (of cakkhu) "amongst eyes" | class_9/2_nt.md | `\| 7.loc \| āy**umhi** / āy**usmiṃ** \| āy**ūsu** \|` | missing |

### Unsure

- 3123 āyuṃ, 3124 cakkhuṃ, 3125 kesamassuṃ (nom sg + acc sg) and 3126-3128 (nom sg + voc sg): the lesson's nom sg alternate (`\| 1.nom \| āy**u** / āy**uṃ** \| āy**ū** / āy**ūni** \|`) is not in `related`; global convention.
- 31310 āyunā, 313131 cakkhunā, 31312 pheggunā: abl alternates `-umhā` / `-usmā` not in `related`; same convention.
- 31315 utumhi: `utu`, 3120 `tadahu`, 3125 `kesamassu` are not in the lesson's u-nt word list; the paradigm is taught.
- 3120 tadahū eng `same day (pl)` is lexical.

## adv_interr.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | kiṃ "what? which? why?" | class_9/6_adv_inter.md | `\| kiṃ \| what? which? why? \|` | missing |
| new | row | | kiñca (kiṃ + ca) "and what? but why? etc" | class_9/6_adv_inter.md | `\| kiñca (kiṃ + ca) \| and what? but why? etc \|` | missing |
| new | row | | katama "what?; which?" (word class unclear: lesson does not tag it) | class_9/6_adv_inter.md | `\| katama \| what?; which? \|` | missing |

### Unsure

- 2207 kasmā: second tag `abl sg` has no eng line (one line `why?`); the lesson gives no case tag.
- Not taught by the lesson at all: nūna (2203), kittāvatā (2205), kudā (2208), kva (222222). The `related` of kahaṃ/kuhiṃ/kuvaṃ includes `kva`, which the lesson does not list.
- 2203 nūna: `of` is `nūnam`; 222222 kva: `of` is `kuva`; 2205 `kittāva + tā`. Not checkable against the lesson.

---

# Main-agent verification (task 2.3)

Quote check: 33 of 33 verbatim. Each TSV row re-read.

**`related` rule applied to all groups:** add an alternate only to repair an asymmetric pair (A lists B, B does not list A) or a non-empty partial list. Multi-slot rows with empty `related` follow the file convention and are not changed.

## Kept

| TSV | id | column | change | native | note |
| --- | --- | --- | --- | --- | --- |
| aa_fem | 2306 | related | (empty) → `devatāyo` | — | pair: 2307 `devatāyo` lists `devatā` |
| opt | 2404 | of | `karoti` + newline → `karoti` | — | data defect |
| opt | 24246, 24247, 24248 | gramma | `opt 3rd pl` + tab → `opt 3rd pl` | — | data defect (tab inside the cell) |
| opt_be | 2508 | gramma | `opt 3rd pl` + tab → `opt 3rd pl` | — | data defect |
| adv_place | 17179 | of | `aññā + ttha` → `añña + ttha` | — | lesson `\| añña \| another \| + ttha \| aññattha \|` |
| adv_place | 1705 | related | `yahiṃ` → `yatra<br>yahiṃ` | — | lesson `yattha (yatra)`; non-empty partial list |
| a_nt | 29029 | gramma / eng | `voc sg` → `voc sg & pl`; line 3 `o chair!` → `o chair(s)!` | line 3 `о стул!` → `о стул(ья)!` | lesson voc pl `citt**ā** / citt**āni**`; style as a_masc 307 |
| a_nt | 29294 | gramma / eng | `voc sg` → `voc sg & pl`; line 3 `o death!` → `o death(s)!` | line 3 `о смерть!` → `о смерть(и)!` | same |
| a_nt | 29299 | gramma / eng | `voc sg` → `voc sg & pl`; line 3 `o form!` → `o form(s)!` | line 3 `о форма!` → `о форма(ы)!` | same |

## New rows (drafted)

| TSV | id | pali | gramma | of | eng | related | decl-con | pattern | native |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| abs | 19901 | akātūna | abs | karoti | having not done | | grammar | ind | не сделав |
| ger | 18901 | ovariyāna | ger | ovarati | obstructing; blocking | | grammar | ind | препятствуя; заграждая |
| ger | 18902 | abhiruyha | ger | abhiruhati | having climbed | | grammar | ind | взобравшись |
| adv_place | 17901 | ekattha | ind, adv of place | eka + ttha | in one place | | grammar | ind | в одном месте |
| u_fem | 27901 | dhātuyaṃ | loc sg | dhātu | in element | dhātuyā | declension | u-fem | в элементе |
| ar_fem | 28901 | mātūhi | instr pl<br>abl pl | mātar | with mothers<br>from mothers | mātarehi | declension | ar-fem | с матерями<br>от матерей |
| ar_fem | 28902 | mātūnaṃ | dat pl<br>gen pl | mātar | for mothers<br>of mothers | mātarānaṃ<br>mātānaṃ | declension | ar-fem | для матерей<br>матерей |
| ar_fem | 28903 | mātaresu | loc pl | mātar | amongst mothers | | declension | ar-fem | среди матерей |
| ar_fem | 28904 | māta | voc sg | mātar | o mother! | mātā | declension | ar-fem | о мать! |
| a_nt | 29901 | āsana | voc sg | āsana | o chair! | āsanā | declension | a-nt | о стул! |
| u_nt | 31901 | cakkhūsu | loc pl | cakkhu | amongst eyes | | declension | u-nt | среди глаз |
| adv_interr | 22901 | kiṃ | ind, interr adv | ka | what? which? why? | | grammar | ind | что? какой? почему? |
| adv_interr | 22902 | kiñca | ind, interr adv | kiṃ + ca | and what? but why? | | grammar | ind | и что? но почему? |
| adv_interr | 22903 | katama | pron, interr | ka + tama | what?; which? | | grammar | ind | что?; который? |

- `ovariyāna`: lesson lists `-(i)yāna` with the absolutives, but DPD tags it `ger of ava √var`, so it goes to `ger.tsv`. `akātūna`: DPD `abs`. Both are the lesson's own examples (rare words; owner may prefer others).
- `abhiruyha`: DPD `ger of abhiruhati`.
- `katama` is a pronoun in DPD (`pron, interr, from ka`); its `gramma` follows DPD, the file has no pronoun row yet.

## Dropped

- aa_fem 23023, 23239; i_fem 2605, 26266, 26267; opt -e alternates on 9 singular rows: `related` rule above (multi-slot or single rows with empty `related`, no asymmetric pair).
- adv_place new `yatra` row: covered by the `related` fix on 1705 and by `adv.tsv` 2144. New `kuhiṃ`: exists in `adv_interr.tsv` 22220.

## Other errors / questions (owner notes)

- ar_fem 2800, 2807: `native` vocative line lacks `о` (`мама(ы)!`, `дочь(и)!`).
- Lesson `class_8/2_abs_ger.md` has `atikamma`; TSV and DPD have `atikkamma` (suspected lesson typo). Lesson `paṭhavī` vs TSV `pathavī` (both spellings exist; no change).
- opt 2409 `bhāvetha` tagged opt 2nd pl: the lesson gives only `-eyyātha`.
- Untaught forms in the deck (no change): abs/ger `disvā`, `vineyya`, `abhibhuyya`; adv_place `idha`, `iha`, `ittha`, `yato`, `katthaci`; adv_interr `nūna`, `kittāvatā`, `kudā`, `kva`; inf `kattuṃ`, `vatthuṃ`; `abl sg` tags on `tato`, `kuto`.
