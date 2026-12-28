# Group 4

## samasa.tsv

Lesson files: docs/ipc/class_19/1_comp.md, docs/ipc/class_19/2_kamm.md, docs/ipc/class_19/3_digu.md, docs/ipc/class_19/4_tap.md, docs/ipc/class_19/5_dvanda.md, docs/ipc/class_19/6_comp_rules.md, docs/ipc/class_20/1_abya.md, docs/ipc/class_20/2_bahub.md, docs/ipc/class_20/3_mis.md
Rows checked: 14 (all `type` = `compounds`: 5500, 55055, 5502, 5503, 5504, 5505, 5506, 5507, 5508, 5509, 55550, 555555, 55552, 55553). Skipped as out of scope (`type` = `derivatives`, classes 25/27): 55554 (kitaka), 55555 (kita), 55556 (kicca), 55557 (taddhita).

### Coverage

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| compounds | kammadhāraya | adjectival | covered | 5500 |
| compounds | digu | numerical | covered | 55055 |
| compounds | tappurisa | case compound | covered | 5502 |
| compounds | dutiyā tappurisa | accusative | covered | 5503 |
| compounds | tatiyā tappurisa | instrumental | covered | 5504 |
| compounds | catutthī tappurisa | dative | covered | 5505 |
| compounds | pañcamī tappurisa | ablative | covered | 5506 |
| compounds | chaṭṭhī tappurisa | genitive | covered | 5507 |
| compounds | sattamī tappurisa | locative | covered | 5508 |
| compounds | alutta tappurisa | not elided case | covered | 5509 |
| compounds | alutta dutiyā tappurisa | accusative, unelided: atthaṅgama, pabhaṅkara | missing | new |
| compounds | alutta tatiyā tappurisa | instrumental, unelided: vaḷavābhiratha | missing | new |
| compounds | alutta catutthī tappurisa | dative, unelided: parassapadaṃ | missing | new |
| compounds | alutta pañcamī tappurisa | ablative, unelided: bandhanāmokkha | missing | new |
| compounds | alutta chaṭṭhī tappurisa | genitive, unelided: devānamindo | missing | new |
| compounds | alutta sattamī tappurisa | locative, unelided: manasikāro | missing | new |
| compounds | dvanda | copulative | covered | 55550 |
| compounds | abyayībhāva | adverbial | covered | 555555 |
| compounds | bahubbīhi | attributive | covered | 55552 |
| compounds | missaka | complex | covered | 55553 |

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 5505 | example | nibbānaninna | a lesson dative example, e.g. lokānukampā (DPD: nibbānaninna is `dutiyā tappurisa nibbānaṃ + ninna`, not dative) | docs/ipc/class_19/4_tap.md | `lok**assa** + anukampā \> lokānukampā (compassion **for** the world)` | wrong |
| 5508 | abbrev | sattāmī tappurisa | sattamī tappurisa | docs/ipc/class_19/4_tap.md | `## sattamī tappurisa (locative case)` | wrong |
| 555555 | example | tathāgata | yathābalaṃ (DPD: tathāgata is `kammadhāraya tathā + gata`, not abyayībhāva; yathābalaṃ is the lesson's example, indeclinable first member) | docs/ipc/class_20/1_abya.md | `\| **yathā** \| like, as \| **bala** \| power \| **yathābalaṃ** \| adv \| according to one’s strength \|` | wrong |
| 5500 | pali | lit. bearing the object␠ | lit. bearing the object (trailing space removed) | docs/ipc/class_19/2_kamm.md | `(lit. kamma “object” + dhāraya “bearer”)` | wrong |
| 5500 | explanation | (ends with trailing space) `...an adjective or an adverb.␠` | trailing space removed | docs/ipc/class_19/2_kamm.md | `Kammadhāraya compounds normally consist of two members in the **same case** which modify the meaning of each other. The resulting samāsa can be a **noun**, an **adjective** or an **adverb**.` | wrong |
| 55552 | pali | lit. (an area with) lots of rice;␠␠fig. wealthy country | single space after the semicolon (double space) | docs/ipc/class_20/2_bahub.md | `(much-paddy-compound)` | wrong |
| new | row | | alutta dutiyā tappurisa (accusative case, unelided): atthaṅgama (lit. going home), pabhaṅkara | docs/ipc/class_19/4_tap.md | `### alutta dutiyā tappurisa (accusative case)` | missing |
| new | row | | alutta tatiyā tappurisa (instrumental case): vaḷavābhiratha, antakenādhipanna | docs/ipc/class_19/4_tap.md | `### alutta tatiyā tappurisa (instrumental case)` | missing |
| new | row | | alutta catutthī tappurisa (dative case): parassapadaṃ, attanopada, satthugārava | docs/ipc/class_19/4_tap.md | `### alutta catutthī tappurisa (dative case)` | missing |
| new | row | | alutta pañcamī tappurisa (ablative case): bandhanāmokkha | docs/ipc/class_19/4_tap.md | `### alutta pañcamī tappurisa (ablative case)` | missing |
| new | row | | alutta chaṭṭhī tappurisa (genitive case): devānamindo, buddhānamuppāda, dukkhassanta | docs/ipc/class_19/4_tap.md | `### alutta chaṭṭhī tappurisa (genitive case)` | missing |
| new | row | | alutta sattamī tappurisa (locative case): manasikāro, majjhekalyāṇaṃ | docs/ipc/class_19/4_tap.md | `### alutta sattamī tappurisa (locative case)` | missing |

### Unsure

- 5509 / six alutta sub-types: they are marked `missing` because the file drills the six case sub-types of tappurisa; whether the owner wants the alutta sub-types as separate cards is a scope call. The lesson headings are `###` under `## alutta tappurisa (not elided case)`.
- Kammadhāraya (9 kinds, e.g. visesana-pubba-pada), digu (samāhāra / asamāhāra), dvanda (asamāhāra / samāhāra): the file has no rows for these sub-types, so not marked missing; the owner may want them.
- 55550 pali `lit. two and two`: the lesson gives only `“twin compounds” or “copulative compounds”`; it does not give a literal meaning of dvanda. Not settled by the lesson.
- 555555 pali `lit. unchangeable state`: lesson has `(indeclinable-nature-compounds)`; close enough, not settled.
- 5502 example gahapati, 5507 bhikkhusaṅgha, 5503 pāṇātipāta, 5504 paññāvimutti, 5508 ādikalyāṇa, 55552 vītarāga, 55553 sabbapāṇabhūtahitānukampī: not lesson examples; DPD confirms gahapati (chaṭṭhī tappurisa), pāṇātipāta (dutiyā), paññāvimutti (tatiyā), ādikalyāṇa (sattamī), vītarāga (kammadhāraya > bahubbīhi), sabbapāṇabhūtahitānukampī (catutthī tappurisa inside; fine as a missaka). No finding.
- 55055 example pañcindriya: lesson only has the plural `pañcindriyāni` (asamāhāra digu); the stem is fine.
- 5509 example atthaṅgama is a lesson example of alutta dutiyā; fine for the general alutta row.

## change_s.tsv

Lesson files: docs/ipc/class_20/4_change_comp.md (also docs/ipc/class_19/2_kamm.md for santa → sat)
Rows checked: 19

### Coverage

| Pattern | Rule / slot | Lesson form(s) | Status | Row id |
| --- | --- | --- | --- | --- |
| change-in-comp | aha > ahu | tadahu | covered | 5602 |
| change-in-comp | akkhi > akkha | akkhadassa | covered | 5607 |
| change-in-comp | aṅguli > aṅgula | caturaṅgula | covered | 5605 |
| change-in-comp | attā > atta | pahitatto | covered | 5609 |
| change-in-comp | bhūmi > bhūma | bhūmaṭṭha | covered | 5603 |
| change-in-comp | go > gu | pañcagu | covered | 5600 |
| change-in-comp | go > gava | jaraggava | covered | 56056 |
| change-in-comp | jāyā > jayaṃ | jayampatikā | covered | 56566 |
| change-in-comp | jāyā > jāni | jānipatayo | covered | 56567 |
| change-in-comp | mahanta > mahā | mahāsamudda | covered | 56565 |
| change-in-comp | nadī > nada | jambonada | covered | 5604 |
| change-in-comp | paññā > pañña | mahāpañño | covered | 56568 |
| change-in-comp | puma > puṃ | pulliṅgaṃ | covered | 56560 |
| change-in-comp | ratti > ratta | dīgharattaṃ | covered | 5606 |
| change-in-comp | saha > sa | sadevako | covered | 56562 |
| change-in-comp | saka > sa | samātar | covered | 56564 |
| change-in-comp | saka > saya | sayasaṃvuta | covered | 5608 |

### Findings

| id | column | old | proposed | lesson file | quoted lesson text | kind |
| --- | --- | --- | --- | --- | --- | --- |
| 56056 | result | gavo | gava | docs/ipc/class_20/4_change_comp.md | `\| go \| cow, cattle \| gava \| jaraggava \| old bull \|` | wrong |
| 56056 | sandhi | jaraggavo | jaraggava (lesson gives the stem form, matching the stem-form `result`) | docs/ipc/class_20/4_change_comp.md | `\| go \| cow, cattle \| gava \| jaraggava \| old bull \|` | wrong |

### Unsure

- 56563 (`sama jāti` > `sajāti`, result `sa`, meeting `sama`): not in the lesson's list in 4_change_comp.md and `sajāti` appears nowhere in docs/ipc or docs/bpc. The lesson lists only `saha > sa` and `saka > sa`. Not settled by the lesson; owner decides whether to keep it as an extra row.
- 565656 (`santa purisa` > `sappurisa`, result `sat`, meeting `santa`): not in 4_change_comp.md; taught in docs/ipc/class_19/2_kamm.md (`2.  **santa** “good, virtuous” becomes **sat**`). Row is correct against that line.
- Other rows' `sandhi` carry case endings the lesson table does not show (`pahitatto`, `sadevako`, `mahāpañño`, `jambonada` is stem); the lesson table lists the same forms, so no finding. 56056 is flagged only because its `result` disagrees with the lesson.
- 5609 and 56568 `details` glosses differ slightly from the lesson (`resolute` vs `resolute; lit. applied self`); glosses not checked.
