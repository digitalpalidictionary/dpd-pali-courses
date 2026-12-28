# Group 2 (Anki subdecks 05-06): TSV vs BPC lesson check

## ii_masc.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 800 | related | hatthinā<br>hatthismā | hatthinā | docs/bpc/class_5/4_masc_ii.md | \| 5.abl \| pakkh**inā** / pakkh**imhā** \| pakkh**īhi** \| | wrong |
| new | row | | dat pl: īnaṃ (e.g. hatthīnaṃ) | docs/bpc/class_5/4_masc_ii.md | \| 4.dat \| pakkh**ino** / pakkh**issa** \| pakkh**īnaṃ** \| | missing |
| new | row | | gen pl: īnaṃ (e.g. hatthīnaṃ; same form as dat pl, may be one row `dat pl<br>gen pl`) | docs/bpc/class_5/4_masc_ii.md | \| 6.gen \| pakkh**ino** / pakkh**issa** \| pakkh**īnaṃ** \| | missing |
| new | row | | voc sg: i (e.g. hatthi; ī is already covered by 823) | docs/bpc/class_5/4_masc_ii.md | \| 8.voc \| pakkh**i** / pakkh**ī** \| pakkh**ī** / pakkh**ino** \| | missing |

### Unsure

- 820, 828, 822: five tags (nom pl, acc pl, dat sg, gen sg, voc pl) but only four `eng` lines (nom/acc pl share "rich men"). Brief says one line per reading in order. Convention in the file (also in u_masc, uu_masc), lesson does not settle how `eng` lines map.
- 820, 828, 822 and 823-825: `related` empty although the lesson gives alternates for the slots (e.g. nom pl ī, dat/gen sg issa). Lesson does not say whether related must be complete for multi-slot rows.
- id 8088 (gihinā): id has an odd digit pattern; not a lesson matter.

## pers_pron.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 997 | pattern | ahaṃ-pron | tvaṃ-pron | docs/bpc/class_5/2_pers_pron.md | **2nd person tvaṃ** | wrong |
| 900 | related | no | amhe<br>amhaṃ<br>no | docs/bpc/class_5/2_pers_pron.md | \| 2.acc \| maṃ / mamaṃ / **me** \| amhe / amhākaṃ / **no** \| ; \| 4.dat \| mama / mayhaṃ / mamaṃ / **me** \| amhaṃ / amhākaṃ / **no** \| | wrong |
| 903 | related | me | maṃ<br>me<br>mama<br>mayhaṃ | docs/bpc/class_5/2_pers_pron.md | \| 2.acc \| maṃ / mamaṃ / **me** \| amhe / amhākaṃ / **no** \| ; \| 4.dat \| mama / mayhaṃ / mamaṃ / **me** \| amhaṃ / amhākaṃ / **no** \| | wrong |
| 995 | related | vo | tumhe<br>tumhaṃ<br>vo | docs/bpc/class_5/2_pers_pron.md | \| 2.acc \| taṃ / tuvaṃ / tavaṃ / **te** \| tumhe / tumhākaṃ / **vo** \| ; \| 4.dat \| tava / tuyhaṃ / **te** \| tumhaṃ / tumhākaṃ / **vo** \| | wrong |
| 903 | eng (line 3) | mine | my | docs/bpc/class_5/2_pers_pron.md | \| mamaṃ \| for me, my \| 58 \| | wrong |
| 904 | eng (line 4) | mine | my | docs/bpc/class_5/2_pers_pron.md | \| **me** \| **me, with me, for me, my** \| **4258** \| | wrong |
| 905 | eng (line 2) | mine | my | docs/bpc/class_5/2_pers_pron.md | \| mama \| for me, my \| 589 \| | wrong |
| 906 | eng (line 2) | mine | my | docs/bpc/class_5/2_pers_pron.md | \| mayhaṃ \| for me, my \| 535 \| | wrong |

### Unsure

- 903-906 "mine" vs "my": the lesson's frequency table glosses with "my", the plural rows use "our", the 2nd person rows "your". "mine" is reported as wrong for consistency, but it may be an accepted style.
- 901, 904, 993, 996, 999, 9029 (and 923-929): `related` empty although the lesson lists other forms for the same slots. Lesson does not say whether `related` must be complete for multi-slot rows; 900, 903, 995 are reported only because they are non-empty but partial.
- 901 and 997: `pali` is "no 2" and "taṃ 2" (DPD homonym numbers); lesson shows plain no / taṃ. Left as is.

## fut.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 101010 | pattern | ssati-fut | issati-fut | docs/bpc/class_5/3_future.md | Future verbs can be easily formed by inserting **-issa** between the base or root and the present tense verbal ending. | wrong |

### Unsure

- 1002, 1004: eng "could be (will be)". Lesson gives "he will be" in the table and "should be" in prose; "could" is not stated, though prose says "a condition, a possibility".
- Forms the lessons do not teach: gahessasi / gahessati / gahessāmi (base gahe- from gaṇhāti, group not stated; lesson only says -e bases of group 8 and causatives take -ssa), gaṇhissasi / gaṇhissati, gacchissanti (related of 10100). Rows 10102, 10103 also use pattern ssati-fut for a verb the lesson does not show as an -e base.
- 101010: no pure -essāmi row exists; coverage relies on related gahessāmi.

## u_masc.tsv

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

### Unsure

- 1109, 11110: voc pl tag, but `related` omits bhikkhave (lesson voc pl: ū / avo / ave); same for hetū (11119) and pasū (1126). Quote: "| 8.voc | bhikkh**u** | bhikkh**ū** / bhikkh**avo** / bhikkh**ave** |". Whether `related` must include voc-only alternates is not settled by the lesson.
- 1109, 11110, 11119, 1126: three tags (nom, acc, voc pl) but two `eng` lines; same convention question as in ii_masc.
- Several rows (11011, 1102, 1105, 1106 ...) have empty `related` although the lesson gives alternates; completeness convention not settled.

## ar_masc.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 1200 | related | āgantarā | āgantārā | docs/bpc/class_6/2_masc_u.md | \| 3.inst \| satth**ārā** / satth**unā** \| satth**ārehi** \| | wrong |
| new | row | | inst pl: ārehi (e.g. satthārehi) | docs/bpc/class_6/2_masc_u.md | \| 3.inst \| satth**ārā** / satth**unā** \| satth**ārehi** \| | missing |
| new | row | | abl pl: ārehi (same form as inst pl, may be one row `instr pl<br>abl pl`) | docs/bpc/class_6/2_masc_u.md | \| 5.abl \| satth**ārā** \| satth**ārehi** \| | missing |
| new | row | | loc pl: āresu (e.g. satthāresu) | docs/bpc/class_6/2_masc_u.md | \| 7.loc \| satth**ari** \| satth**āresu** \| | missing |
| new | row | | voc sg: a (e.g. satthā is covered as ā; add satthā / sattha) | docs/bpc/class_6/2_masc_u.md | \| 8.voc \| satth**a** / satth**ā** \| satth**āro** \| | missing |

### Unsure

- 12125 satthārā (instr sg, abl sg): `related` empty although the instr sg reading has the alternate satthunā (1204 bhattunā lists bhattārā the other way round). Lesson gives satthunā for inst only, so the row cannot list it as a single alternate for both readings.
- 12122, 12012, 12212: three tags, two `eng` lines (convention question as in ii_masc).
- 1207 brūhetānaṃ: lesson lists brūhetar only in the agent-noun table, not declined; the dat/gen pl forms are inferred from the satthar paradigm (fine).

## ar2_masc.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | inst pl: ūhi (e.g. bhātūhi) | docs/bpc/class_6/2_masc_u.md | \| 3.inst \| bhāt**arā** / bhāt**unā** \| bhāt**ūhi** \| | missing |
| new | row | | abl pl: ūhi (same form as inst pl, may be one row `instr pl<br>abl pl`) | docs/bpc/class_6/2_masc_u.md | \| 5.abl \| bhāt**arā** \| bhāt**ūhi** \| | missing |

### Unsure

- 1307 bhātarā (instr sg, abl sg): `related` empty although inst sg has bhātunā; same issue as 12125.
- 13130: three tags, two `eng` lines (convention question).

## uu_masc.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | nom pl / acc pl: ūno (e.g. viduno is covered; add vidūno) | docs/bpc/class_6/3_masc_uu.md | \| 1.nom \| vid**ū** \| vid**ū** / vid**uno** / vid**ūno** \| | missing |

### Unsure

- 1407: eng "those who has perfect knowledge" (lines 1 and 4) has a verb agreement error ("those who have"); no lesson line speaks to it, so reported here only.
- 1406, 1407, 14142: `related` empty; alternates vidūno (nom/acc pl) and vidussa (gen sg) exist in the lesson ("| 6.gen | vid**uno** / vid**ussa** | vid**ūnaṃ** |"). Completeness convention not settled.
- 1406, 1407, 14142: five tags, four `eng` lines (convention question).
- 1402 abhibhussa has only gen sg although the lesson gives ussa for gen only; consistent.

## ant.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | abl sg: antamhā (e.g. bhagavantamhā) | docs/bpc/class_6/4_subst.md | \| 5.abl \| bhagav**atā** / bhagav**antamhā** / bhagav**antasmā** \| bhagav**antehi** \| | missing |
| new | row | | abl sg: antasmā (e.g. bhagavantasmā) | docs/bpc/class_6/4_subst.md | \| 5.abl \| bhagav**atā** / bhagav**antamhā** / bhagav**antasmā** \| bhagav**antehi** \| | missing |

### Unsure

- 1530, 1532: eng "O Blessed Ones!" / "O Blessed One!" with capital O; every other vocative line in the file and brief format use lowercase "o". No lesson line settles it (may be intentional for the address to the Buddha).
- 15158, 15159, 1520: `related` empty; the abl sg alternates antamhā / antasmā could go there instead of new rows.

## adv_time.tsv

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

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| new | row | | ciraṃ (ind, adv of time; "for a long time") | docs/bpc/class_6/6_adv_time.md | \| ciraṃ \| for a long time \| | missing |
| 16168 | of | `ati + sāya ` (trailing space) | ati + sāya | docs/bpc/class_6/6_adv_time.md | \| atisāyaṃ \| too late (in the day); too late at night \| | wrong |

### Unsure

- Case tags (loc sg, acc sg, instr sg, abl sg, shortened, interr) and `of` etymologies (ima + dāni, ya + dā, saṃ + dā, na cira ...): the lesson gives only the word and a gloss, so none of these can be confirmed or refuted from the lesson. The same applies to pāto having an empty `of`.
- 16167 `of` "na cira" (vs. a + cira): not settled by the lesson.
- No TSV row drills a form that the lesson does not list.

---

# Main-agent verification (task 2.3)

All 25 quoted lesson lines found verbatim (script check). Each TSV row re-read.

## Kept

| TSV | id | column | change | native | note |
| --- | --- | --- | --- | --- | --- |
| ii_masc | 800 | related | `hatthinā<br>hatthismā` → `hatthinā` | — | lesson abl sg: `pakkh**inā** / pakkh**imhā**` only |
| pers_pron | 997 | pattern | `ahaṃ-pron` → `tvaṃ-pron` | — | `of` = tvaṃ, tag 2nd |
| pers_pron | 900 | related | `no` → `amhe<br>amhaṃ<br>no` | — | lesson acc/dat/gen pl alternates |
| pers_pron | 903 | related | `me` → `maṃ<br>me<br>mama<br>mayhaṃ` | — | lesson acc/dat/gen sg alternates |
| pers_pron | 995 | related | `vo` → `tumhe<br>tumhaṃ<br>vo` | — | lesson acc/dat/gen pl alternates |
| pers_pron | 903, 904, 905, 906 | eng | last line `mine` → `my` | unchanged (`мой` = my) | lesson gloss "my"; owner may prefer "mine" |
| fut | 101010 | pattern | `ssati-fut` → `issati-fut` | — | gaṇh(ā) + issa; `-ssa` rows are e-bases |
| fut | 1002 | eng | `we could be (will be)` → `we will be` | `мы могли бы быть (будем)` → `мы будем` | added by main agent: lesson "same meaning as in English – an action that will be done in the future"; "could" is not a future meaning |
| fut | 1004 | eng | `he could be (will be)` → `he will be (should be)` | `он мог бы быть (будет)` → `он будет (должен быть)` | added by main agent: lesson "“bhavissati” often expresses the idea of “should be”." |
| ar_masc | 1200 | related | `āgantarā` → `āgantārā` | — | lesson inst sg `satth**ārā**` |
| adv_time | 16168 | of | trailing space removed | — | whitespace defect |

## New rows (drafted)

Id rule: `<file's leading id digits>9<nn>`, checked for uniqueness across all 65 TSVs in 2.3 verify.

| TSV | id | pali | gramma | of | eng | related | decl-con | pattern | native |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ii_masc | 8901 | hatthīnaṃ | dat pl<br>gen pl | hatthī | for elephants<br>of elephants | | declension | ī-masc | для слонов<br>слонов |
| ii_masc | 8902 | gihi | voc sg | gihī | o householder! | gihī | declension | ī-masc | о домовладелец! |
| ar_masc | 12901 | satthārehi | instr pl<br>abl pl | satthar | with teachers<br>from teachers | | declension | ar-masc | с учителями<br>от учителей |
| ar_masc | 12902 | satthāresu | loc pl | satthar | amongst teachers | | declension | ar-masc | среди учителей |
| ar_masc | 12903 | sattha | voc sg | satthar | o teacher! | satthā | declension | ar-masc | о учитель! |
| ar2_masc | 13901 | bhātūhi | instr pl<br>abl pl | bhātar | with brothers<br>from brothers | | declension | ar2-masc | с братьями<br>от братьев |
| uu_masc | 14901 | viññūno | nom pl<br>acc pl | viññū | sages | viññū<br>viññuno | declension | ū-masc-ū-adj | мудрецы |
| ant | 15901 | bhagavantamhā | abl sg | bhagavant | from Blessed One | bhagavatā<br>bhagavantasmā | declension | ant-masc-ant-adj | от Благословенного |

One `ant` row covers both missing abl sg alternates (`antamhā` as the form, `antasmā` in `related`).

## Dropped

- adv_time `ciraṃ` (missing): already a row in `adv.tsv` (2136, subdeck 13). Only a placement question → owner notes.
- Merged `eng` lines (820, 828, 822 …): file convention, identical meanings share one line (e.g. `nom pl<br>acc pl` → one "householders" line). Not an error.
- Incomplete `related` on multi-slot rows with empty `related` (e.g. 904): convention unclear; only non-empty partial cells kept.

## Other errors (no lesson line; owner notes)

- uu_masc 1407: `those who has perfect knowledge` (2×) → `those who have perfect knowledge`.
- ant 1530, 1532: capital `O` in vocative `eng` (and `О` in `native`), all other rows lowercase `o`.
- ar2_masc 13132: `native` `О, брат!` vs file style `о брат!`.
- fut: `gahessasi`, `gahessati`, `gahessāmi` use an `-e` base of gaṇhāti that the lesson does not show (not wrong; untaught).
