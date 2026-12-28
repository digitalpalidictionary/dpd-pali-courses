# IPC grammar TSV sync, classes 16–22: owner triage

Thread: `kamma/archive/20261202_grammar_tsv_sync_ipc/` (archived 2026-12-03). Raw checker reports: `scratch/group_1.md` … `group_5.md`. Main-agent verification: `scratch/verify.md`. All verdicts were applied on 2026-12-03 (dpd-db `9c3a05666`); see `handoff.md` → State.

Sandhi-layout and abbreviation-layout TSVs have no Russian column; only new grammar-layout rows (D9) need Russian.

## Bulk (confidence ≥ 8)

### B1: typos, whitespace, broken cells

| TSV | id | column | old | new |
| --- | --- | --- | --- | --- |
| c_sandhi | 4630 | pattern | (empty) | consonant-sandhi |
| c_sandhi | 4630, 4629, 416290 | details | ī / ā shorted | ī / ā shortened |
| c_sandhi | 4629 | sandhi | `yaṃ kiñci yiṭṭhaṃ va hutaṃ va loke,␠` | no trailing space |
| c_sandhi | 416290 | sandhi | buddyadi va sāvake. | buddhe yadi va sāvake. |
| c_sandhi | 4628 | example | anupavāda anupaghāta | anupavādo anupaghāto |
| m_sandhi | 47347 | meeting | vovel + consonant (guttural) | vowel + consonant (guttural) |
| m_sandhi | 47348 | meeting | vovel + consonant (guttural) | vowel + consonant (s is not guttural) |
| m_sandhi | 47349 | meeting | vovel + consonant (guttural) | vowel + consonant (palatal) |
| m_sandhi | 4729 | sandhi | buddhānasāsanaṃ | buddhāna sāsanaṃ (lesson; as 47291) |
| m_sandhi | 47290 | sandhi | ariyasaccānadassanaṃ | ariyasaccāna dassanaṃ |
| alph | 48048 | meaning | … p ph b bh m<br> | no trailing `<br>` |
| assim | 4939 | example | √gal > jal ya | √jal ya (lesson, DPD) |
| assim | 4902 | example | √tij > tijtij sa ti | √tij > titij sa ti |
| assim | 49452 | result, meeting | `bb<br>⏎gg`, `d + v<br>⏎j + t` | no newline after `<br>` |
| go_masc | 52527 | related | `gavaṃ␠` | gavaṃ |
| samasa | 5508 | abbrev | sattāmī tappurisa | sattamī tappurisa |
| samasa | 5500 | pali, explanation | trailing space | removed |
| samasa | 55552 | pali | `rice;␠␠fig.` | single space |
| change_s | 56056 | sandhi, result | jaraggavo, gavo | jaraggava, gava (lesson table) |
| v_sandhi | 4662 | details | oa > vā | o > v and a lengthened (file wording) |

Verdict B1: yes (owner, 2026-12-03: all approve)

### B2: wrong rule, example or tag

| TSV | id | column | old | new | why |
| --- | --- | --- | --- | --- | --- |
| v_sandhi | 4636 | details | o elided, e remained | o remained, e elided | ekova keeps o |
| v_sandhi | 464699 | example, details, meeting | ubho anta; o elided, a remained; o + a | ubha anta; a elided, a remained; a + a | DPD ubhanta = ubha + anta |
| c_sandhi | 46463, 4620, 46468 | details | consonant is reduplicated | ī shortened and the consonant reduplicated | nī > ni (as 461261) |
| m_sandhi | 4705 | details | …of the guttural group | …of the palatal group | ṃ + c > ñ |
| m_sandhi | 47300 | details | …of the dental group, a elided | …of the labial group, a elided | dutiyampi: ṃ + p > m |
| m_sandhi | 47301 | details | ṃ become nasal of the dental group, a elided | ṃ remained, a elided | kaṃsi: no nasal change |
| samasa | 5505 | example | nibbānaninna | mukhodaka | DPD: nibbānaninna is dutiyā; mukhodaka is the lesson's catutthī example, DPD agrees |
| samasa | 555555 | example | tathāgata | yathābalaṃ | DPD: tathāgata is kammadhāraya; yathābalaṃ is the lesson's abyayībhāva |
| cond | 5900 | related | bhavissa | abhavissā<br>abhavisse<br>bhavissa | partial list; lesson 3sg / 2sg alternates |
| cond | 5909 | related | agacchissa | agamissā<br>agacchissā<br>agacchissa | partial list; 5908 / 59590 list agamissa |

Verdict B2: yes (owner, 2026-12-03: all approve)

## Decisions

**D1. v_sandhi 464609 `paṭi eka` → `pacceka`** is not vowel sandhi: it is class 17 Possibility #5 `ti > ty > cc`, already drilled by c_sandhi 4634, 411635, 411636 (DPD: pati > paty > pacc + eka).
(a) delete the row; (b) rewrite in place: `pati eka` / `ti > ty > cc` / `cc` / `ti + vowel` / `consonant-sandhi` (stays in subdeck 16).
Recommend (a). Confidence 7.
Verdict: a (owner, 2026-12-03: all approve)

**D2. alph 4802 `Semi-Vowels` / `antaṭṭha`** for `y r l v s h ḷ ṃ`. The IPC page says `**8 Ungrouped (avagga)**`, BPC says `**8 Other Consonants & Semi-vowels**`; `antaṭṭha` is on neither page.
(a) `Ungrouped` / `avagga` (IPC); (b) keep.
Recommend (a). Confidence 8.
Verdict: a (owner, 2026-12-03: all approve)

**D3. alph: 5 new rows** for terms the IPC alphabet page defines and no TSV has: Unvoiced `aghosa`, Voiced `ghosavant`, Unaspirates `sithila`, Aspirates `dhanita`, Nasals `nāsika` (meaning = their letters from the lesson table).
Recommend yes. Confidence 6 (the page defines them, but they are terminology, not a sandhi rule).
Verdict: yes (owner, 2026-12-03: all approve)

**D4. m_sandhi: 1 new row**, Possibility #10 ṃ inserted before a vowel. This sub-case has no row (the lesson has `| ek**a** | **ā**sīna | eka**m**āsīna | adj. sitting alone |`): `eka āsīna` / `ekamāsīna` / `ṃ insertion, ṃ become m` / `m` / `vowel + vowel` / `niggahita-sandhi`.
Recommend yes. Confidence 8.
Verdict: yes (owner, 2026-12-03: all approve)

**D5. c_sandhi 4632 `neso`**: the lesson's word is `n’eso`. Per the straight-apostrophe rule, the change is `n'eso` in `example` and `n'eso + consonant in verse` in `meeting`, `n'esa` in `result`, and `sampassataṃ brāhmaṇa n'esa dhammo` in `sandhi`.
Recommend yes. Confidence 7.
Verdict: yes (owner, 2026-12-03: all approve)

**D6. c_sandhi rows that show assimilation, not vowel + consonant reduplication:** 4622 `dur labha` > dullabha (`r + l`), 46221 `ava > o lujjati` > ullujjati (DPD: ud + lujja; `ava > o` would give `oll-`), 46200 `upa > opa + √mā + a + *ya` > opamma (m + y).
(a) fix only 46221: example `ud lujjati`, meeting `d + l`; (b) also move all three to `assim` (delete here + new ids there); (c) leave.
Recommend (a). Confidence 6.
Verdict: a (owner, 2026-12-03: all approve)

**D7. change_s 56563 `sama jāti` > `sajāti` (sama > sa).** Not in the lesson's change list, and no DPD headword.
(a) delete; (b) keep.
Recommend (a). Confidence 5: I could not confirm the word exists.
Verdict: a (owner, 2026-12-03: all approve)

**D8. samasa: 6 alutta sub-type rows** (alutta dutiyā … sattamī, lesson `###` headings in class_19/4_tap.md). The file already drills the plain tappurisa case sub-types and one general `alutta tappurisa` row (5509). The kammadhāraya, digu and dvanda sub-types are not rows either.
(a) add the 6; (b) no.
Recommend (b): one alutta card already teaches the concept, and the sub-types repeat the case list. Confidence 6.
Verdict: b (owner, 2026-12-03: all approve)

**D9. Verb coverage gaps (classes 21–22).** The lesson tables show about 38 verb slots that no TSV has (reflexive, perfect, imperfect, conditional).

(a) add all ~38; (b) only the active slots; (c) only those which exist in mūla — the 8 rows below.
Recommend (c). Confidence 9.

**Rows for (c)** (TSV order: id, pali, gramma, of, eng, related, decl-con, pattern, native):

| id | pali | gramma | of | eng | related | decl-con | pattern | native |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 57901 | gacche | reflx pr 1st sg | gacchati | I myself go | | conjugation | pr | я сам иду |
| 57902 | dadamhase | reflx pr 1st pl | dadāti | we ourselves give | | conjugation | pr | мы сами даём |
| 57903 | yajataṃ | reflx imp 3rd sg | yajati | he himself must sacrifice | | conjugation | imp | он сам должен принести жертву |
| 58901 | adamhā | imperf 1st pl | dadāti | we gave | | conjugation | imperf | мы дали |
| 58902 | agamhase | reflx imperf 1st pl | gacchati | we ourselves went | | conjugation | imperf | мы сами пошли |
| 58903 | agamimhase | reflx aor 1st pl | gacchati | we ourselves went | | conjugation | imperf-aor | мы сами пошли |
| 59901 | bhavissare | reflx fut 3rd pl | bhavati | they themselves will be | | conjugation | fut | они сами будут |
| 59902 | sikkhissāmase | reflx fut 1st pl | sikkhati | we ourselves will train | | conjugation | fut | мы сами будем учиться |

**Mūla examples:**
- 57901 `gacche` — Ja 533: `gacche vāhaṃ na vā gacche`.
- 57902 `dadamhase` — Pv 50: `dujjīvitamajīvamha, ye sante na dadamhase`.
- 57903 `yajataṃ` — DN 5: `te ārabbha yajataṃ bhavaṃ, sajjataṃ bhavaṃ, modataṃ bhavaṃ`.
- 58901 `adamhā` — Vinaya, Cūḷavagga: `adamhā kho mayaṃ, deva, ayyassa ānandassa pañca uttarāsaṅgasatāni`.
- 58902 `agamhase` — Tha-ap 536: `devalokaṃ agamhase`.
- 58903 `agamimhase` — Pv 15: `bhesajjahārī ubhayo, vanantaṃ agamimhase`.
- 59901 `bhavissare` — Thag 17.1: `kiṃchandā kimadhippāyā, kimākappā bhavissare`.
- 59902 `sikkhissāmase` — Sn 4.7: `sutvāna tava sāsanaṃ, viveke sikkhissāmase`.

Verdict: c (owner, 2026-12-03: all approve)

**D10. reflx 5707 `nīyetha`, 5708 `paññāyetha`** are tagged `reflx opt 3rd sg<br>opt 2nd pl`. DPD gives only reflx opt 3sg. The IPC lesson's opt 2pl is `eyyātha`. (BPC `opt` does tag the e-verb `bhāvetha` as opt 2nd pl, but these are passive -ya bases.)
(a) drop the `opt 2nd pl` reading and its `eng` / `native` line; (b) keep.
Recommend (a). Confidence 6.
Verdict: a (owner, 2026-12-03: all approve)

**D11. mx_sandhi 5012–5015** (āpādi, pātvākāsi, udabbadhi, udabbahi) are taught only in class_18/7_mix_san.md. Their pattern is `vowel-sandhi` / `consonant-sandhi`, and they sit in subdecks 16 and 17.
(a) relabel `mixed-sandhi` and move the 4 cards to subdeck 18 by hand; (b) keep as is.
Recommend (a). Confidence 6: the labels may have been chosen on purpose.
Verdict: a (owner, 2026-12-03: all approve)

## Placement warnings (Anki, by hand; no TSV change)

- mx_sandhi 5012, 5013 in 16 and 5014, 5015 in 17: lesson class 18 (see D11).
- v_sandhi 4635, 4636 in 17: lesson class 16 (Possibility #2).
- irr_base: the Causative, Passive and Causative Passive rows sit in 22, but are taught in class 24.

## Suspected lesson-page issues (not fixed; `edit-all` if wanted)

- class_19/4_tap.md, catutthī tappurisa: DPD classes `lokānukampā` as sattamī tappurisa (`lok<b>e</b> + anukampā`) and `rājāraha` as chaṭṭhī tappurisa (`ra<b>ñño</b> + araha`).
- The alphabet pages disagree: IPC class_17/1_alphabet_analys.md "8 Ungrouped (avagga)" vs BPC class_2/2_alphabet.md "8 Other Consonants & Semi-vowels".

## Checked, no change proposed

mx_sandhi (except D11), as_masc, a2_masc, raja_masc, irr_base (present, aorist and future rows; the class-24 rows are not checked yet).

Dropped after verification (reasons in `scratch/verify.md`):
- 13 `related` "asymmetries" on multi-slot rows (as_masc, go_masc, a2_masc, raja_masc), because empty `related` on multi-slot rows is the file convention;
- v_sandhi 46560 `vyanta (byanta)`, because it mirrors the lesson;
- irr_base 62769 `√vad + a + ti`, because the file style shows the expected derivation, and the irregular base is in `result`;
- perf 58583 / 58584 `maññittho`, `ḍayhittho` reflx aor 2sg, because DPD agrees;
- cond 5903 / 5907 unaugmented `cond 1st sg`, because DPD has unaugmented conditionals.
