# Group 3

## irr_base.tsv

Lesson files: docs/ipc/class_24/1_pass.md, docs/ipc/class_24/2_irreg_pass.md, docs/ipc/class_24/3_caus.md, docs/ipc/class_24/4_irreg_caus.md, docs/ipc/class_24/5_caus_pass.md
Rows checked: 60 (only pattern = Passive Base, Causative Base, Causative Passive Base, Causative Future Base; 112 data rows in file)

### Coverage

| Pattern | Prefix / suffix / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| Causative Base | all 36 lines of the irregular causative table (jan, ādā, ar, car, dā, dhā, dīp, dis x2, gah, hā, har, kam, kar, ñā, nadh, nam, nas, phus, plu, ram, ruh, sad, sam, siv, snih, ṭhā, vā, vac, vaj x2, var, vatt, vij, vīj, yat) | `\| √jan \| be born, produce \| \*e \| jane \| janeti \| generates \|` etc. | covered | 6238, 6200, 62062, 6203, 6209, 62623, 62624, 62627, 62628, 6220, 6225, 6229, 6240, 6246, 6258, 6260, 62662, 6262 (future), 6268, 6269, 6270, 6272, 6274, 6277, 6278, 6279, 6285, 6287, 6292, 6295, 6296, 6298, 62764, 62765, 62766, 62771 |
| Causative Future Base | √nas nessa | `\| √nas \| be lost, disappear \| \*e \| nessa \| nessati \| will destroy \|` | covered | 6262 |
| Passive Base | √jan > jāya, √kar > kayira | `\| √jan \| be born, produce \| ya \| janya \> jāya \| jāyati \| is born \|` | covered | 6222, 62265 |
| Passive Base | roots in -ā change to -ī (dā, dhā, pā) | `\| √dhā \| place, support \| (ī)ya \| dh**ī**ya \| dhīyati[^98] \| is held \|` | covered for dhā (pithīyati) and dā (diyyamāna, see Unsure); √pā: no row | 62622, 6208 |
| Passive Base | short vowel lengthened (ci, ji, lu, su) | `\| √lu \| cut, reap, mow \| ya \| l**ū**ya \| lūyati \| is reaped \|` | covered for lu, su; √ci and √ji (jīya): no row | 6250, 6280 |
| Passive Base | rudhādi roots keep ṃa (chid, muc, rudh, yuj) | `\| √rudh + ṃa \| to obstruct \| īya \| ru**n**dhīya \| rundhīyati\* \| is obstructed \|` | missing (see Findings) | new |
| Passive Base | two forms hā, mar, nī, su | `\| √hā \| decrease \| īya \| h**iyy**a \| hiyyati\* \| is decreased \|` | covered (hīya, hiyya, mīya, miyya, nīya missing, niyya, sūya, suyya) | 6224, 6252, 6253, 6264, 6280, 6282 (√nī nīya and √hā hīyati: hiyya 6224; see Unsure for √hā hīya) |
| Passive Base | √yaj ijja | `\| √yaj \| honour, sacrifice \| ya \| ijja \| ijjati[^100] \| is sacrificed \|` | covered | 62768 |
| Passive Base | va > vu / u (vac x2, vah, var, vas) | `\| √vac \| say, speak \| ya \| **u**cca \| uccati \| is said \|` | covered | 62962, 6290, 62264, 6297, 62763 |
| Passive Base | regular -ya / -iya / -īya (dis, khād ... / pūj, cud, add / har, jīr, kar, mah, tur, add) | e.g. `\| √har \| carry \| īya \| harīya \| harīyati \| is carried \|` | not in file (see Unsure) | - |
| Causative Passive Base | √ṭhā ṭhapiyya, √sad sīdāpīya, √ñā ñapiya, √dis dassiya | the four rows of "Irregular Causative Passive Bases" | covered | 6286, 6275, 6259, 62266 |
| Causative Passive Base | √dhar dhāriya (\*e + iya) | `\| √dhar \| wear, hold, carry \| \*e + iya \| dh**ā**riya \| dhāriyati[^104] \| is carried \|` | missing | new |

Note on √nī: the lesson has two forms (nīya, niyya); only niyya (6264) is in the file. Row ids in the √hā/mar/nī/su coverage cell: hīya/hiyya 6224 (hiyya), mīya 6252, miyya 6253, niyya 6264, sūya 6280, suyya 6282. Missing forms: hīyati, nīyati (see Findings).

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 6208 | result | `diyya␠` | `diyya` | docs/ipc/class_24/2_irreg_pass.md | `\| √dā \| give \| (ī)ya \| d**ī**ya \| dīyati \| is given \|` [trailing space only; the base itself is queried under Unsure] | wrong |
| 6285 | details | `having had placed; lit. having caused to stand␠` | `having had placed; lit. having caused to stand` | docs/ipc/class_24/4_irreg_caus.md | `\| √ṭhā \| stand \| \*āpe \| ṭhapāpe \| ṭhapāpetvā \| having caused to stand \|` [trailing space] | wrong |
| 62762 | details | `blocks access; lit. obstructs all around␠` | `blocks access; lit. obstructs all around` | docs/ipc/class_24/2_irreg_pass.md | `\| √rudh + ṃa \| to obstruct \| īya \| ru**n**dhīya \| rundhīyati\* \| is obstructed \|` [trailing space; whole row queried under Unsure] | wrong |
| 62623 | details | `causes to light; lit. causes to put together␠` | `causes to light; lit. causes to put together` | docs/ipc/class_24/4_irreg_caus.md | `\| √dhā \| place, support \| \*āpe \| dahāpe \| samādahāpeti \| causes to light \|` [trailing space] | wrong |
| 6264 | details | `is lead` | `is led` | docs/ipc/class_24/2_irreg_pass.md | `\| √nī \| lead, carry \| ya \| n**iyy**a \| niyyati \| is led \|` [spelling: past participle of "lead" is "led"] | wrong |
| 6262 | example | `√nas + e + ssa + ti` | `√nas + *e + ssa + ti` | docs/ipc/class_24/4_irreg_caus.md | `\| √nas \| be lost, disappear \| \*e \| nessa \| nessati \| will destroy \|` [every other causative row in the file writes the suffix with `*`: `*e`, `*āpe`; this one does not] | wrong |
| new | row | | Causative Passive Base: √dhar + *e + iya + ti, dhāriyati, "is carried", base dhāriya, root √dhar (checked: dhāriyati is in no other TSV) | docs/ipc/class_24/5_caus_pass.md | `\| √dhar \| wear, hold, carry \| \*e + iya \| dh**ā**riya \| dhāriyati[^104] \| is carried \|` | missing |
| new | row | | Passive Base: √rudh/√chid/√muc/√yuj + ṃa + īya (ṃa kept), e.g. rundhīyati, base rundhīya, root √rudh (not in any TSV). The lesson lists four such bases (chindīya, muñcīya, rundhīya, samanuyuñjiya) as a distinct pattern | docs/ipc/class_24/2_irreg_pass.md | `\| √rudh + ṃa \| to obstruct \| īya \| ru**n**dhīya \| rundhīyati\* \| is obstructed \|` | missing |
| new | row | | Passive Base: √nī nīya (nīyati, "is led") and √hā hīya (hīyati, "is decreased"), the first of each "two forms" pair. Only the second form is in the file (niyyati 6264, hiyyati 6224). Not in any TSV | docs/ipc/class_24/2_irreg_pass.md | `\| √nī \| lead, carry \| ya \| n**īy**a \| nīyati \| is led \|` and `\| √hā \| decrease \| īya \| h**īy**a \| hīyati \| is decreased \|` | missing |
| new | row | | Passive Base: √pā + (ī)ya > pīya (pīyati, "is drunk"); √ci cīya (cīyati); √ji jīya (jīyati). Lesson tables list them under the -ā > -ī and short-vowel-lengthening patterns. None is in any TSV | docs/ipc/class_24/2_irreg_pass.md | `\| √pā \| drink \| (ī)ya \| p**ī**ya \| pīyati \| is drunk \|` | missing |

### Unsure

- File scope: judging by its rows, irr_base holds only irregular bases (kayira, jāya, vuccati, ṭhapiyya, etc.) plus prefixed examples of them; no regular -ya/-iya/-īya passive (dissati, pūjiyati, harīyati, karīyati) and no regular causative (cāreti, bhāveti) row exists. So the regular formation tables were not treated as missing. If the file is meant to be irregular-only, the "missing" rows above for the -ā > -ī, short-vowel and ṃa groups stand because the lesson places them under irregular headings; the owner may prefer to drop them.
- 6208 diyyamāna (√dā + īya, base diyya): the lesson gives only √dā (ī)ya dīya, dīyati; the base diyya and its derivation "īya" are not in the lesson (it shows two-form pairs only for hā, mar, nī, su). DPD agrees with the row (diyyamāna: diyya + māna, √dā 1 īya). Lesson would give dīya.
- 62622 pithīyati (√dhā īya, base thīya), 6239 parajjati (√ji ya, base ja), 6284 patiṭṭhīyati (√thī ya, base ṭhīya), 62762 palibundheti (√rudh + ṃa + *e, base bundhe), 62771 paṭiyādāpetvā etc.: pithīyati, parajjati, patiṭṭhīyati and palibundheti are not in class 24 lessons at all (grep finds none). DPD agrees with the roots and derivations of the first three (pithīyati √dhā īya, parajjati √ji ya, patiṭṭhīyati √thī ya); palibundheti root/base not verified against the lesson. The lesson gives √ji as jīya (j**ī**ya, jīyati "is defeated"), whereas 6239 has base ja (parā + ja + ti), per DPD. For √dhā the lesson gives dhīya, the file thīya (from api + dhā, DPD).
- 62768 ijjati*: sandhi has an asterisk; in the lesson the form is `ijjati[^100]` (footnote 100 "Not a textual example"), while the asterisk footnote 99 ("Bases marked with \* mostly exist in participle forms") is attached to chindīyati, muñcīyati, rundhīyati, samanuyuñjiyati, hiyyati. Likely a stray asterisk; confirm whether it is deliberate (the file also has hiyyati without asterisk in 6224, whereas the lesson gives hiyyati\*).
- 62266 sandassiyamāna: details "being seen together" vs lesson "being taught; being instructed" (lexical, not checked). The derivation `saṃ + √dis + *e + iya + māna` and pattern Causative Passive Base match the lesson row `\| √dis \| see \| \*e + iya \| dassiya \| sandassiyamāna \| being taught; being instructed \|`.
- 6262 nessati: pattern "Causative Future Base" is not a lesson term; the lesson lists nessa in the causative table (`*e`). Derivation `√nas + e + ssa + ti` is consistent with future ssa; fine.
- 6286 ṭhapiyyati / 6275 nisīdāpīyati: derivation `*āpe + īya` matches the lesson; the lesson table gives the bases ṭhapiyya and sīdāpīya, matching `result`.
- Pattern check after the audit moves: dhāriyati is in the "More Causative Passive Bases" table (not present in the file); sandassiyamāna (62266) and ṭhapiyyati (6286) sit in "Irregular Causative Passive Bases" and are labelled Causative Passive Base: OK. All 60 rows' patterns agree with their lesson tables; all roots and `*`-derivations in `example` agree with the lesson (no disagreement found for the others).

## app.tsv

Lesson files: docs/ipc/class_24/6_app.md; docs/bpc/class_11/3_adj.md (section "Adjectives ending in -ī", singular and plural tables, paradigm ātāpī)
Rows checked: 11 (all)

### Coverage

Paradigm from `docs/bpc/class_11/3_adj.md` (masc / fem / nt). Slots covered: forms in file listed. Existing rows are keyed by form.

| Pattern | Prefix / suffix / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| masc sg | nom ī | `\| 1.nom \| ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** / ātāp**iṃ** \|` | covered | 6300 |
| masc sg | acc inaṃ / iṃ | `\| 2.acc \| ātāp**inaṃ** / ātāp**iṃ** \| ātāp**iniṃ** \| ātāp**i** / ātāp**iṃ** \|` | covered (iṃ); inaṃ form has no row | 63063 |
| masc & nt sg | inst inā, abl inā | | covered | 6302 |
| masc & nt sg | dat/gen ino, issa | | covered | 6303, 6307 |
| masc & nt sg | abl imhā (ismā nt) | | slot covered by 6302; no imhā row | 6302 |
| masc sg | loc ini / imhi / ismiṃ | | covered (row 6308, but see Findings) | 6308 |
| masc sg | voc i / ī | | covered by ī (6300); `-i` form no row | 6300 |
| masc pl | nom/acc ī, ino; voc ino | | covered | 6300, 6303 |
| masc & nt pl | inst īhi, abl īhi | `\| 3.inst \| ātāp**īhi** \| ātāp**inīhi** \| ātāp**īhi** \|` | missing | new |
| masc & nt pl | dat/gen īnaṃ | | covered | 6304 |
| masc & nt pl | loc īsu | | covered | 6309 |
| fem sg | nom ī / inī | | covered (inī) | 6305 |
| fem sg | acc iniṃ | `\| 2.acc \| ātāp**inaṃ** / ātāp**iṃ** \| ātāp**iniṃ** \| ātāp**i** / ātāp**iṃ** \|` | missing | new |
| fem sg | inst/dat/abl/gen iniyā; loc iniyā / iniyaṃ | `\| 3.inst \| ātāp**inā** \| ātāp**iniyā** \| ātāp**inā** \|` | missing | new |
| fem sg | voc ī / inī | | covered (inī 6305; ī 6300 after fix) | 6305 |
| fem pl | nom/acc/voc iniyo, inī | | covered | 6306, 6305 |
| fem pl | inst/abl inīhi; dat/gen inīnaṃ; loc inīsu | `\| 4.dat \| ātāp**īnaṃ** \| ātāp**inīnaṃ** \| ātāp**īnaṃ** / ātāp**inaṃ** \|` | missing | new |
| nt sg | nom/acc i / iṃ | | covered (iṃ); `-i` form no row | 63063 |
| nt sg | voc i | | missing form `-i` (see Findings: 63063 tags iṃ as nt voc) | new |
| nt pl | nom/acc īni / ī; voc īni | `\| 1.nom \| ātāp**ī** / ātāp**ino** \| ātāp**iniyo** / ātāp**inī** \| ātāp**īni** / ātāp**ī** \|` | missing `-īni` form (the nt reading ī is covered by 6300) | new |

(The file is a selection of 11 rows, not a full paradigm; the missing slots above are those with no row at all. The brief rule is slot coverage, so these are listed as missing in Findings only for slots with no form at all: masc & nt pl inst/abl, fem sg acc / inst-dat-abl-gen / loc, fem pl inst-abl / dat-gen / loc, nt pl nom/acc/voc īni, nt sg voc.)

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 6300 | gramma | `masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc voc sg<br>nt voc pl` | `masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc & fem voc sg` (drop `nt voc pl`: the lesson gives nt voc pl only as -īni; add `fem voc sg`, lesson gives fem voc sg `ātāpī`) | docs/bpc/class_11/3_adj.md | `\| 8.voc \| ātāp**ino** \| ātāp**iniyo** \| ātāp**īni** \|` and `\| 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** \|` | wrong |
| 6300 | eng | `(one) who has eaten<br>(those) who have eaten<br>o (one) who has eaten!<br>o (those) who have eaten!` | `(one) who has eaten<br>(those) who have eaten<br>o (one) who has eaten!` (the last line "o (those) who have eaten!" belongs to nt voc pl, which is dropped; masc voc pl is -ino, in 6303) | docs/bpc/class_11/3_adj.md | `\| 8.voc \| ātāp**ino** \| ātāp**iniyo** \| ātāp**īni** \|` | wrong |
| 63063 | gramma | `nt nom sg<br>masc & nt acc sg<br>nt voc sg` | `nt nom sg<br>masc & nt acc sg` (nt voc sg is -i only; -iṃ is not given there) | docs/bpc/class_11/3_adj.md | `\| 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** \|` | wrong |
| 63063 | eng | `(one) who has eaten<br>o (one) who has eaten!` | `(one) who has eaten` | docs/bpc/class_11/3_adj.md | `\| 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** \|` | wrong |
| 6308 | pali | `dassāvine` | `dassāvini` (loc sg ends in -ini; `-ine` is not in the paradigm; the row's own `related` lists dassāvini) | docs/bpc/class_11/3_adj.md | `\| 7.loc \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \| ātāp**iniyā** / ātāp**iniyaṃ** \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \|` | wrong |
| 6308 | related | `dassāvini<br>dassāvismiṃ<br>dassāvimhi` | `dassāvismiṃ<br>dassāvimhi` (if pali becomes dassāvini; otherwise unchanged) | docs/bpc/class_11/3_adj.md | same loc line as above | wrong |
| 6308 | gramma | `masc loc sg` | `masc & nt loc sg` (nt loc sg is identical: ini / imhi / ismiṃ; sibling 6309 already uses `masc & nt loc pl`) | docs/bpc/class_11/3_adj.md | `\| 7.loc \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \| ātāp**iniyā** / ātāp**iniyaṃ** \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \|` | wrong |
| 63630 | gramma | `masc acc sg<br>masc & nt dat pl<br>masc & nt gen pl` | `masc acc sg<br>nt dat pl` (the form vijitāvinaṃ is only masc/nt dat pl as nt dat pl `-inaṃ`; masc dat pl and all gen pl are `-īnaṃ` only) | docs/bpc/class_11/3_adj.md | `\| 4.dat \| ātāp**īnaṃ** \| ātāp**inīnaṃ** \| ātāp**īnaṃ** / ātāp**inaṃ** \|` and `\| 6.gen \| ātāp**īnaṃ** \| ātāp**inīnaṃ** \| ātāp**īnaṃ** \|` | wrong |
| 63630 | eng | `(one) who has conquered<br>for (those) who have conquered<br>of (those) who have conquered` | `(one) who has conquered<br>for (those) who have conquered` | docs/bpc/class_11/3_adj.md | same dat/gen pl lines as above | wrong |
| 6303 | related | (empty) | `bhuttāvissa` (asymmetric pair: 6307 bhuttāvissa lists bhuttāvino, 6303 does not list bhuttāvissa) | docs/bpc/class_11/3_adj.md | `\| 4.dat \| ātāp**ino** / ātāp**issa** \| ātāp**iniyā** \| ātāp**ino** / ātāp**issa** \|` | wrong |
| new | row | | masc & nt pl inst, abl: `-īhi` (e.g. bhuttāvīhi); fem pl inst/abl `-inīhi` | docs/bpc/class_11/3_adj.md | `\| 3.inst \| ātāp**īhi** \| ātāp**inīhi** \| ātāp**īhi** \|` | missing |
| new | row | | fem sg acc `-iniṃ` (bhuttāviniṃ) | docs/bpc/class_11/3_adj.md | `\| 2.acc \| ātāp**inaṃ** / ātāp**iṃ** \| ātāp**iniṃ** \| ātāp**i** / ātāp**iṃ** \|` | missing |
| new | row | | fem sg inst/dat/abl/gen `-iniyā`; fem sg loc `-iniyā / -iniyaṃ` | docs/bpc/class_11/3_adj.md | `\| 3.inst \| ātāp**inā** \| ātāp**iniyā** \| ātāp**inā** \|` and `\| 7.loc \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \| ātāp**iniyā** / ātāp**iniyaṃ** \| ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ** \|` | missing |
| new | row | | fem pl dat/gen `-inīnaṃ`; fem pl loc `-inīsu` | docs/bpc/class_11/3_adj.md | `\| 7.loc \| ātāp**īsu** \| ātāp**inīsu** \| ātāp**īsu** \|` | missing |
| new | row | | nt pl nom/acc/voc `-īni` (bhuttāvīni) | docs/bpc/class_11/3_adj.md | `\| 1.nom \| ātāp**ī** / ātāp**ino** \| ātāp**iniyo** / ātāp**inī** \| ātāp**īni** / ātāp**ī** \|` | missing |
| new | row | | nt sg nom/acc/voc `-i` (bhuttāvi) (voc sg masc/nt `-i`) | docs/bpc/class_11/3_adj.md | `\| 8.voc \| ātāp**i** / ātāp**ī** \| ātāp**ī** / ātāp**inī** \| ātāp**i** \|` | missing |

### Unsure

- 6300 bhuttāvī "masc & fem nom sg": per lesson fem nom sg is `ātāp**ī** / ātāp**inī**`, so fem nom sg ī is right; also in 6305 (inī). OK.
- 6309 aññātāvīsu related `aññātāvisu`: the -ī adjective table in the BPC gives only `-īsu` for loc pl (the `isu / īsu` pair appears only in the -ī/-ī noun table for uttarī). The lesson does not give `-isu` here; keep only if the owner accepts it from the other paradigm.
- 6304 bhuttāvīnaṃ related `bhuttāvinaṃ`: valid only for nt dat pl (the tag also says masc); and masc acc sg `-inaṃ` (bhuttāvinaṃ) has no row of its own; the file's slot is covered by bhuttāviṃ (63063) and vijitāvinaṃ (63630). The BPC table also lacks masc `-inaṃ` dat/gen pl and `-ismā` (known gotcha); not an error either way.
- 6302 bhuttāvinā: tag "masc & nt instr sg / masc & nt abl sg" is right; alternates imhā (and nt ismā) are not listed in `related` (empty). Partial-list rule (c) does not apply since the list is empty; multi-slot rows with empty related are the file convention.
- 6307 bhuttāvissa / 6303 bhuttāvino: related convention covered by the 6303 finding above.
- Form validity: none of dassāvini, bhuttāvīhi, bhuttāvīni, bhuttāviniṃ, bhuttāvi is in any TSV (grep). dassāvine is only in app.tsv; DPD gives no hit for it (lookup returned no entry), supporting the typo reading.
- The file holds only 11 rows (a partial paradigm), so the "missing" items above may be intentional; the owner decides how complete app.tsv should be.
