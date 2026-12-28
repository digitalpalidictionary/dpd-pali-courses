# Decisions: IPC grammar TSV sync, classes 23–28

Owner verdicts go under each `Verdict` line. A short reply works: **"all approve"** = the recommended option everywhere; **"approve all except …"** = name the items and give their verdict.

Recommended for "all approve": B1 yes, B2 yes, B3 yes, B4 yes, B5 yes, D1 a, D2 a, D3 a, D4 a, D5 a, D6 b, D7 a, D8 b, D9 b.

Every finding below was re-checked by the main agent against the TSV row (read with `csv`) and the lesson line (verbatim check `scratch/qcheck.py`: 0 bad quotes except whitespace findings, which quote nothing). Dropped findings and why: `scratch/verify.md`. Source reports: `scratch/group_1.md` … `group_5.md`.

## B — high confidence (≥ 8)

### B1 `upasagga` (confidence 9)

| id | column | old | new | why |
| --- | --- | --- | --- | --- |
| 6169 | meaning | `apart, seperately, division, dispersion` | `apart, separately, division, dispersion` | typo (lesson `18_vi.md`: separately); "division" → see D1 |
| 6137 | meaning | `alongside` | `along` | lesson `19_sam.md`: `with, along, **together**, …` (row has no example, no card) |
| 6005 | explanation | `comes back (to); returns (to)␠` | `comes back (to); returns (to)` | trailing space |
| 61461 | explanation | `shared (by); lit. holding together␠` | `shared (by); lit. holding together` | trailing space |

Verdict B1: yes (owner 2026-12-03)

### B2 `irr_base` class 24 rows (confidence 9)

| id | column | old | new | why |
| --- | --- | --- | --- | --- |
| 6208 | result | `diyya␠` | `diyya` | trailing space |
| 6285 | details | `having had placed; lit. having caused to stand␠` | same without trailing space | trailing space |
| 62762 | details | `blocks access; lit. obstructs all around␠` | same without trailing space | trailing space |
| 62623 | details | `causes to light; lit. causes to put together␠` | same without trailing space | trailing space |
| 6264 | details | `is lead` | `is led` | lesson `2_irreg_pass.md`: `niyyati \| is led` |
| 6262 | example | `√nas + e + ssa + ti` | `√nas + *e + ssa + ti` | lesson `4_irreg_caus.md`: `\| √nas \| … \| \*e \| nessa \| nessati \|`; every other causative row writes `*e` |

Verdict B2: yes (owner 2026-12-03)

### B3 `app` (confidence 8)

Lesson: `docs/ipc/class_24/6_app.md` links to the -ī adjective table in `docs/bpc/class_11/3_adj.md`.

| id | column | old | new | why |
| --- | --- | --- | --- | --- |
| 6300 | gramma | `masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc voc sg<br>nt voc pl` | `masc & fem nom sg<br>masc & nt nom pl<br>masc & nt acc pl<br>masc & fem voc sg<br>nt voc pl` | fem voc sg `ātāp**ī**` is in the table; `eng`/`native` unchanged (the voc sg line already exists) |
| 6308 | gramma | `masc loc sg` | `masc & nt loc sg` | nt loc sg is identical (`ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ**`); sister row 6309 says `masc & nt loc pl` |
| 6303 | related | (empty) | `bhuttāvissa` | asymmetric pair: 6307 `bhuttāvissa` lists `bhuttāvino` |

Verdict B3: yes (owner 2026-12-03)

### B4 `taddhita` (confidence 9)

| id | column | old | new | why (lesson line) |
| --- | --- | --- | --- | --- |
| 6452 | meeting | `khattuṃ` | `kkhattuṃ` | `class_26/4_ind.md`: `## kkhattuṃ (times)`; the row's own `details` has `kkhattuṃ` |
| 6436 | meeting | `vantu` | `vant` | `class_26/1_having.md`: `### vant (having, possessing, having quality)`; sister rows use `mant` |
| 6434 | result | `having, possessing` | `superlative adjectives` | `### tama (superlative adjectives)` |
| 6433 | result | `comparitive adjectives` | `comparative adjectives` | typo; `### tara (comparative adjectives)` |
| 6446 | details | `nt, abstr` | `araha + tta` | `\| araha \| + tta \| araha**tta** \|`; `details` holds the derivation in every other row |
| 6455 | details | `ind, adv of place` | `sabba + ttha` | `\| sabba \| + ttha \| sabba**ttha** \|` |
| 6455 | result | `in such a place` | `in such place` | lesson `## ttha (in such place)`; the 3 sister rows (tra, haṃ, hiṃ) say `in such place` |
| 64640 | details | `loṇa + ika` | `loṇa + *ika` | `\| loṇa \| + \*ika \| l**o**ṇ**ika** \|` (vuddhi needs the anubandha) |
| 64640 | meeting | `ika` | `*ika` | `## \*ika (mixed with)` |
| 6425 | details | `mano + maya` | `manas + maya` | `\| manas \| + maya \| mano**maya** \|` |
| 6429 | sandhi | `with a pot␠` | `with a pot` | trailing space |

Verdict B4: yes (owner 2026-12-03)

### B5 `samasa` derivative rows (confidence 9)

| id | column | old | new | why |
| --- | --- | --- | --- | --- |
| 55555 | pali | `lit. made` | `lit. done` | `class_27/1_kitaka.md`: `**Kita** (lit. done) include …` |
| 55556 | explanation | `affix added to roots to form potential particles e.g. -anīya, -tabba, etc. ` | `affix added to roots to form potential participles e.g. -anīya, -tabba, etc.` | typo "particles" + trailing space; lesson: `create the **potential** **participles**` |

Verdict B5: yes (owner 2026-12-03)

## D — doubtful, owner decides

### D1 `upasagga`: prefix meanings the lesson does not list (20 cells)

The `meaning` cell lists a sense that is not in the lesson's meaning line for that prefix (class 23 page of the prefix). Several are the example word's gloss copied into `meaning` ("true" from saddhamma, "wrong" from kummagga). Rows marked "no card" have an empty example.

| id | prefix | old | (a) new | note |
| --- | --- | --- | --- | --- |
| 61006 | ā- | `away; out` | `away` | |
| 60615 | adhi- | `upon, on, towards, up to` | `upon, on, to` | |
| 60617 | adhi- | `great, superiority, very` | `great, superiority` | no card |
| 60618 | adhi- | `completely; firmly` | `completely` | |
| 6046 | anu- | `according to; likewise, repeatedly` | `according to; repeatedly` | |
| 6130 | pi- | `on; in; over` | `on; over` | |
| 6069 | ava- | `inside; into` | `inside` | |
| 6070 | ava- | `less; lower` | `less` | no card |
| 6159 | ud- | `forth, towards` | `forth` | |
| 6087 | ni- | `off; away; out` | `off; out` | "away from" is nī- |
| 61613 | pati- | `back to; before; return` | `back to; return` | |
| 61603 | parā- | `through; over; beyond` | `beyond` | |
| 6169 | vi- | `apart, separately, division, dispersion` (after B1) | `apart, separately, dispersion` | |
| 61760 | vi- | `away, without, not, negatively` | `away, without` | |
| 6147 | sat- | `right; true` | `right` | |
| 6083 | ku- | `bad; wrong` | `bad` | |
| 6004 | ā- | `at, forward, ahead` | keep | lesson's own example gloss on `2_aa.md` says "looks forward" |
| 60614 | adhi- | `higher` | keep | adhicitta "higher mind"; nearest lesson words are "above, superiority" |
| 6170 | vi- | `very` | keep | vidūra "very far"; the lesson lists no intensive sense for vi- |
| 606097 | abhi- | `around; about` | keep | no card; no lesson sense fits |

- (a) Trim the 16 cells as listed; keep the last 4 (no lesson word replaces them). If wanted, add "very" (vi-, intensive) and "higher" (adhi-) to the lesson via `edit-all`, separately.
- (b) Keep all: prefix meanings are near-lexical, and the extra senses fit the examples.
- Recommended: (a). Confidence 6: the lesson is the source of truth, but the lesson lists are not obviously meant to be exhaustive.

Verdict D1: a (owner 2026-12-03)

### D2 `taddhita`: compound bases split vs the lesson's one-word base (5 rows)

| id | example | old `details` | (a) new (lesson base) |
| --- | --- | --- | --- |
| 6452 | dvattikkhattuṃ | `dvi + ti + kkhattuṃ` | `dvatti + kkhattuṃ` |
| 64642 | pothujjanika | `puthu + jana + *ika` | `puthujjana + *ika` |
| 64647 | bodhipakkhiya | `bodhi + pakkha + iya` | `bodhipakkha + iya` |
| 6442 | cātuddasī | `catu + dasa + *ī` | `catuddasa + *ī` |
| 6427 | tevijja | `ti + vijjā + *a` | `tivijja + *a` |

DPD gives both forms for each (e.g. `ti > te + vijjā + *a / tivijjā + *a`). The lesson tables write the base as one word, and the card's job is to show base + taddhita suffix.
- (a) Use the lesson base. (b) Keep the split.
- Recommended: (a). Confidence 6.

Verdict D2: a (owner 2026-12-03)

### D3 `irr_base`: the ṃa-kept passive pattern has no row

`class_24/2_irreg_pass.md`: `## Group 2 rudhādigaṇa roots sometimes keep their conjugational sign ṃa[^99]` (chindīya, muñcīya, rundhīya, yuñjiya; footnote 99: these bases mostly exist in participle forms). No TSV has any of them.
- (a) Add 1 row: `saṃ + anu + √yuj + ṃa + iya + māna` | `samanuyuñjiyamāna` | `being cross-questioned` | `yuñjiya` | `√yuj` | `Passive Base` (DPD headword: prp of pass of saṃ anu √yuj; mūla example checked before writing). New id `629nn`, checked unique across all 65 TSVs.
- (b) No row.
- Recommended: (a). Confidence 7.

Verdict D3: a (owner 2026-12-03)

### D4 `app`: neuter vocatives the -ī table does not show

- 6300 `bhuttāvī` has `nt voc pl`; the table gives nt voc pl only as `ātāp**īni**` (but nt nom/acc pl as `ātāp**īni** / ātāp**ī**`).
- 63063 `bhuttāviṃ` has `nt voc sg`; the table gives nt voc sg only as `ātāp**i**` (but nt nom/acc sg as `ātāp**i** / ātāp**iṃ**`).

Same kind of case as BPC D1 (neuter voc pl `-ā / -āni`): the voc row of the table is shorter than nom.
- (a) Keep both readings (the vocative follows the nominative; the table is incomplete).
- (b) Drop both readings and their `eng`/`native` voc lines.
- Recommended: (a). Confidence 7.

Verdict D4: a (owner re-decided 2026-12-03 after the i_adj check: drop the neuter vocatives; was "keep") (owner 2026-12-03)

### D5 `app` 6308: `dassāvine`

Row: `pali` `dassāvine`, `gramma` `masc loc sg` (→ `masc & nt loc sg` by B3), `related` `dassāvini<br>dassāvismiṃ<br>dassāvimhi`. The table's loc sg is `ātāp**ini** / ātāp**imhi** / ātāp**ismiṃ**`; `-ine` is not in it.
- (a) `pali` → `dassāvini`; `related` → `dassāvismiṃ<br>dassāvimhi`. `eng`/`native` unchanged.
- (b) Keep.
- Recommended: (a). Confidence 6 (I could not confirm whether `-ine` is attested; DPD lists headwords only).

Verdict D5: a (owner 2026-12-03)

### D6 `app`: slots of the -ī paradigm with no row

No row for: masc & nt pl inst/abl `-īhi`; nt nom/acc pl `-īni`; nt nom/acc/voc sg `-i`; fem acc sg `-iniṃ`; fem sg `-iniyā` / loc `-iniyaṃ`; fem pl `-inīhi`, `-inīnaṃ`, `-inīsu`.
- (a) Add rows for these slots (with bhuttāvī).
- (b) No rows: the app lesson teaches recognising the form and links to the BPC table, and the paradigm is already drilled in BPC `i_adj`; these app forms are rare.
- Recommended: (b). Confidence 7.

Verdict D6: b (owner 2026-12-03)

### D7 `kitaka`: two class 27 kicca suffixes with no row

`class_27/2_kicca.md` sections `## \*anīya (ptp)` and `## aniya (ptp)`; no TSV has a row for either. Every other kicca section has one.
- (a) Add 2 rows, same shape as the existing kicca rows (`ptp` | `can be, should be` | suffix | `kicca`):
  - `pāṭidesanīya` | `to be acknowledged` | `ptp` | `can be, should be` | `*anīya` | `kicca` (DPD: pati > pāṭi + dese + *anīya)
  - `pūjaniya` | `to be venerated` | `ptp` | `can be, should be` | `aniya` | `kicca` (DPD: √pūj + aniya)
  New ids `659nn`, checked unique across all 65 TSVs.
- (b) No rows.
- Recommended: (a). Confidence 8.

Verdict D7: a (owner 2026-12-03)

### D8 `kitaka`: class 28 kita suffixes (no rows)

Class 28 teaches about 23 kita suffix sections (`a`, `*a`, `ana`, `ti`, `aka`, `ī`, `aṇa`, `ā`, `anā`, `*ī`, `*aka`, `i`, `tar`, `ya`, `*ana`, `itar`, `u`, `ma`, …); only the participle suffixes (ta, ita, nta, māna, na, āna) have rows. This is the known "topic with no TSV" in `kamma/edits/grammar-tsv-map.md`.
- (a) Draft one row per class 28 suffix in this pass (about 17 rows).
- (b) Not in this pass; keep it listed as a topic with no rows (a separate request if wanted).
- Recommended: (b). Confidence 7.

Verdict D8: b (owner 2026-12-03)

### D9 `upasagga`: mixed-prefix pairs with no row

`class_23/20_mixed_pref.md` lists 24 verbs with two prefixes (23 distinct pairs). Only adhi + ā (60360), adhi + ava (60361) and pati + anu (6109) have a row. Other mixed rows (`abbho-`, `vūpa-`, `paccud-` …) show combinations that the table does not list.
- (a) Add a row for each uncovered pair (20 rows).
- (b) No rows: the table teaches that prefixes combine, not a closed list, and the combining sandhi is covered by the existing rows.
- Recommended: (b). Confidence 7.

Verdict D9: b (owner 2026-12-03)

## Placement warnings (no change; the owner moves cards by hand if wanted)

- `taddhita`: 41 of 66 rows teach a class 26 suffix; all sit in subdeck 25 (there is no subdeck 26).
- `irr_base`: the 60 passive/causative rows (class 24) sit in subdeck 22.
- `samasa` 55554–55557 (class 25/27 terms) sit in 01 Abbrev.
- `tā` is taught in both classes with different meanings: 6426 janatā (class 25, collection of) and 6445 suññatā (class 26, state of). Both rows are right.

## Suspected lesson-page issues (not fixed; `edit-all` if wanted)

- `class_23/7_api.md` and others: the lesson teaches `api-`, but the deck has only `pi-` (6130, note `(a)pi > pi`); the lesson does not state that note.
- `irr_base` holds rows for irregular bases that class 24 does not teach (pithīyati 62622, parajjati 6239, patiṭṭhīyati 6284, palibundheti 62762); DPD supports the first three. Not an error: the file is not limited to lesson examples.
- `6208 diyyamāna` (base `diyya`): the lesson's -ā > -ī table has `dīya`; DPD has both `dīyati` and `diyyati`. Kept.
