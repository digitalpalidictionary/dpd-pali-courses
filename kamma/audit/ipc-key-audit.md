# IPC key audit — `docs/ipc_key/`

Date: 2026-11-13 (light pass over the audit of 2026-11-12)
Scope: all 15 Markdown files under `docs/ipc_key/` (index + classes 16–29; 9 068 lines, 6 604 table rows, as counted by `mech_checks.py`).
No file in `docs/` was modified. This is a findings list only.

The audit of 2026-11-12 was close to `kamma/audit/audit-guide.md`, so the folder was not read again. This pass put the old rows into the guide's format, ran the shared scripts, sent every doubtful row through one DPD round, added category I and cross-checked the result with the new `ipc-audit.md`. Every row comes from the old audit and ends its `Problem` with `(old <id>)`; the ids were given by category and order (`A1`, `A2`, …) when the old file was frozen.

Related to #6 Course enhancement with AI when commit add refference to that issue!

Markup note (2026-11-29): the six course folders were converted to plain Markdown on 2026-11-14 — a stacked table cell uses ` / `, the sentence of a numbered item sits on an indented line under its header, an attribution starts with `— `, and attribute lists are gone (`kamma/tech.md` → Clean markup conventions). Rows that quoted the old markup are re-anchored to the current text; the rest of the file records the audit of 2026-11-13.

## Method and limits

| Check | How | Result |
| --- | --- | --- |
| Freeze of the old audit | `git show HEAD:kamma/audit/ipc-key-audit.md` into `kamma/audit/scratch/ipc-key/old-audit.md`, each row of sections A–H numbered | 703 ids: A 129, B 159, C 89, D 117, E 58, F 122, G 10, H 19 |
| Conversion of the old rows | One-off script: one slice file per class, `(old <id>)` appended, `\|` written as `¦`; then `uv run python kamma/audit/scripts/verify_rows.py docs/ipc_key kamma/audit/scratch/ipc-key/k*.md` | 703 rows in 14 slices; `OK 813  FAIL 0`, which proves the conversion |
| Mechanical checks | `uv run python kamma/audit/scripts/mech_checks.py docs/ipc_key --folder-footnotes --links-out kamma/audit/scratch/ipc-key/links.txt` | No column mismatch, no index/H1 difference, footnotes 55 refs / 55 defs with 8 out of order (classes 19, 27), no stray character. Nothing that the old rows or old M1 and M3 did not already hold |
| Key sentence vs exercise sentence | `uv run python kamma/audit/scripts/key_vs_ex.py docs/ipc_key docs/ipc_ex --glob "*_class.md"` | At the audit: the same 28 differing sentences as old M2, plus 31 label and line-break-spacing items, all covered — 68 script items, 0 new. Re-run 2026-11-29 after the fixes: 272 sentences, 21 differ, 6 label or break items |
| Non-sutta links | `curl -s -o /dev/null -w '%{http_code}' -L --max-time 15 <url>` for each link not on `s.dhamma.gift` | No such link: all 271 link occurrences (185 unique) are on `s.dhamma.gift` |
| DPD triage | Every row with confidence below 8, or with `verify` or `DPD lookup` in `Suggested`, re-read against its source line (254 rows) | 68 rows had a question DPD can answer; the others say `verify` (a reading, an inflection, a translation choice) or `owner decision`. 4 note-only rows moved to category I |
| DPD lookups | `uv run python kamma/edits/scripts/dpd_lookup.py <lemma> …`, run once over the 81 lemmas of those 68 rows | All 68 finalised against the DPD entry; none dropped. 1 lemma is not a DPD headword (`assādato`) |
| Old-id accounting | Shell loop over the 703 ids: `grep -qF "(old $id)"` in the slice files | 0 missing; no old row was dropped |
| Cross-check with the ipc audit | One-off token match of the A, B and C rows of `ipc-audit.md` against the rows here (3 199 candidate lines, 221 tokens), then a search of these rows for every form, root and gloss the ipc audit deals with | 2 overlaps aligned on the ipc side; no row here had to change (see "Cross-check with the ipc audit") |
| Excerpt check | `uv run python kamma/audit/scripts/verify_rows.py docs/ipc_key …` on every slice file and on this file: each backtick excerpt in `Current` searched in the cited file within 2 lines of the cited line | OK 813, FAIL 0 (slices and final); 0 rows with no source file |
| Merge | `uv run python kamma/audit/scripts/merge_audit.py kamma/audit/scratch/ipc-key/merge.toml` | This file |

Carried from the audit of 2026-11-12 and not run again:

- The full line-by-line read of every file, by the main session, one class per slice.
- `uv run python kamma/edits/scripts/verify_key.py --course ipc --warnings`: exit 0; 63 word-coverage warnings (Mechanical detail, M1).
- `uv run python kamma/edits/scripts/verify_key.py --course ipc --dpd` (advisory): 85 IMPOSSIBLE, 21 NOT-FOUND, 4 ROOT-MISMATCH, all looked at during the read (M4).
- `uv run python scripts/check_sutta_links.py docs/ipc_key`: 185 links / 79 pages, all pass.
- The targeted DPD lookups made during the read.

Not verified:

- The folder was not read again. A defect that the first read missed is still missing.
- Rows at confidence 8 or above were not looked at in this pass, apart from the cross-check.
- `dpd_lookup.py` prints headwords, not inflection tables. Rows whose doubt is an inflected form (`addasā`, `āgā`, `sakhā`, `sukhe`) say `verify` or `DPD lookup`.
- Canonical readings were not compared with a text edition. Rows that depend on a reading say `verify`.
- The link checker proves that the page and anchor exist, not that the sentence is in that sutta.
- The 2 345 "ambiguous" rows of the DPD form check were not reviewed one by one.
- `docs/ipc_ex/` was read only where it differs from the key (M2).
- Translation rewordings in section C are suggestions, not corrections.
- Rendered output (site, PDF, DOCX) was not built.

Paths below are relative to `docs/ipc_key/`. In `Current`, `\|` is a table pipe in the source. `ex NN` is a line number in the exercise file of the same class.

Overall confidence: 9/10 that the quoted text is where the row says (scripted). 8/10 for categories D, E, F and G (visible in the source). 7/10 for A, B, C and H as a group: DPD was consulted for the doubtful forms but no text edition was; use the per-row score.

## Decisions for the owner

These recur through the folder. The audit lists where they occur and does not decide them.

- Sandhi apostrophes: in classes 16–18 and 21–23 one part of the items marks sandhi with apostrophes in the sentence and the rows, the other part does not (first row: `16_class.md:316`).
- Empty cells: blank in one part of a class, `-` in the other (first row: `16_class.md:411`). Same drift in the grammar label of `iti` (`quote`, `quotation mark`, `-`, blank).
- Inserted consonants (`[d]`, `[r]`, `[y]`, `[m]`): shown in the sandhi tables, not in the word tables.
- Bahubbīhi notation: `kammadhāraya \> bahubbīhi`, unescaped `>`, ` - `, or a footnote.
- `lit:` (124) or `lit.` (80); round or square brackets for supplied words; `...` or `…`.
- Reference label styles: `UD45` / `UD5.10`, `SNP7` (running number) / anchors by vagga, `DHP064`, `VIN1.1.2`, `VIN PAT PC 68`; `DN2.4` (`25_class.md:143`) is volume.sutta and links to the wrong sutta.
- Thag / Thig anchors: the link rule sends every verse to the first poem of its nipāta (`#thagN.1`); the labels are verse numbers.
- Three references without links: `17_class.md:637` (`VV 52`), `27_class.md:42` (`VIN PAT NID`), `27_class.md:252` (`VIN PAT SA`).
- Editorial footnotes in the first person (classes 20, 24, 25, 27) and footnotes that argue against the analysis in their own row (53 and 55 in class 29).
- Reflexive forms translated literally ("I myself", "oneself") in class 21, and the tag for `-eyyaṃ` (`opt.1st.sg` or `opt.reflx.1st.sg`).
- UK or US spelling. - UK always!
- Bold target words and supplied verbs (`(passati)`, `(addasa)`) in the sentence: in the key, the exercise, or both.
- Class 23 extra example 10 repeats item 13 word for word (key and exercise).
- The old root column (classes 16–22) and the construction column (classes 23–29): keep both systems or bring one through.

Settled since the audit: stacked table cells and line breaks in a translation — a spaced ` / ` in a table cell is a line break, and a second translation line or an item's sentence starts on its own line (`AGENTS.md` → Project Principles; `kamma/tech.md` → Clean markup conventions). The six course folders were converted on 2026-11-14; no raw layout markup is left in `docs/`.

## What the DPD round changed

68 rows waited for the lookup. All were kept, and their `Suggested` now names the DPD entry. Three old claims were corrected on the way:

- `abyāpajjha` (`17_class.md:590`, old B14): DPD does have the masculine noun the key uses; the adjective is the better fit beside `cetasā`, so the row stays at confidence 6.
- `kiñci` (`21_class.md:252`, old A25): DPD lists `kiñci` as masc and nt acc sg, so the key's tag is sound. Only the reading of Kp 9 is left; the row moved from A to H.
- `evañcetaṃ` (`17_class.md:495`, old A11): DPD has both `evaṃ + ce + etaṃ` (the key's analysis) and `evaṃ + ca + etaṃ`; the row asks only which fits AN 10.61.

Compound types and roots now given from DPD: `catutthī tappurisa` for the `X-anusaya` compounds and `brahmacariyānuggaha`; `chaṭṭhī tappurisa` for `upādānakkhandha`, `iddhividhā`, `muttakarīsapuṇṇa`; `digu` for `aṭṭhaṅgika`; `dvanda` for `bhavūpapatti` and for the noun `pītisukha`; `kammadhāraya > bahubbīhi` for `kumbhūpama`, `tapparāyaṇa`, `vippariṇāmadhamma`; `√khandh`, `√jhā` for `ajjheti`, `√kup` for `asaṅkuppa`, `√bhū` for `bhante`; the prefix `nī` in `parinibbuta` and `niccheyya`; `card` for the numerals.

## Old rows dropped

None. All 703 old ids have a row here.

## Cross-check with the ipc audit

The rows here were compared with `ipc-audit.md` wherever both touch the same form, root or gloss. Two overlaps were aligned, both by changing the ipc row:

- `gahetvā` (`23_class.md:570`) and the lesson's `gahetabba` (`ipc/class_27/2_kicca.md:35`): both audits now say that `gahe` is an irregular base, which the sign `ṇhā` does not produce.
- `bhagavā` and `tathāgata` (`24_class.md:209`, `19_class.md:324`, and the C rows of classes 16 and 17): the ipc audit now names the same rendering, `the Blessed One`.

Agreeing without change: UK spelling is owner decisions in both audits; `pāva` is a perfect of `vadati` in both; the prefix is `nī` in `parinibbuta` and `niccheyya` here and in the verbs of ipc class 23; `veyaggha` is the derived adjective in both; `samādhiyati` is a passive in both; `√ādā` (in `anādiya`, `23_class.md:749`) is a DPD root, and the ipc audit no longer reports it.

## The GOLDEN RULE

Applying approved fixes follows kamma/edits/guide.md (all course-edit rules live there).

## Item moves (main ↔ Extra)

One row per move, kept after it is applied. Item numbers are the ones at the time of the move; the Source column identifies the item after later renumbering. Status: `proposed` → `approved` (owner) → `applied <commit>`; a rejected proposal is removed. Paths are relative to `docs/ipc_key/` and `docs/ipc_ex/`. No move recorded yet.

| Date | File | From | To | Source | Reason | SBS (`class_extra`) | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |

## A. Pāli and grammar content errors

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| 23_class.md:322 | `-āvuso \| noun \| masc.voc.sg \| friends, brothers` | Singular tag with plural glosses (flagged IMPOSSIBLE; DPD: `ind`, voc sg and pl) (old A63) | `ind` (DPD: ind, voc sg & pl), or `masc.voc.pl`; as in class 16 | 8 |
| 24_class.md:192 | `addasā \| verb \| imperf.2nd.sg \| you saw \| √dis + a \> disa \> dasa (irreg)` | DPD knows `addasā` only as imperf 3rd sg (flagged IMPOSSIBLE); the address `samaṇa` makes the sense second person (old A68) | verify; note the form | 6 |
| 25_class.md:553 | `**tevijjā + ka**` | DPD: `tevijja + ka`, adjective "related to the three Vedas"; row 514 tags `tevijjaka` as a noun, "master of three vedas" (old A86) | `tevijja + ka` (DPD); DPD has the word as an adjective, so check the `noun` tag at 514. Done 2026-11-25 in ipc_key/25_class.md; left: noun tag of tevijjaka; DPD has tevijjaka as adj (related to the three Vedas) | 7 |
| 25_class.md:191–192 | `aveccappasādena \| noun \| masc.instr.sg \| with perfect clarity; absolute faith \| syntactical compound` / `avecca- \| ind \| ger` | DPD: `kammadhāraya avecca + pasāda`, and `avecca` as `ind` (flagged IMPOSSIBLE). "syntactical compound" occurs only here (old A88) | owner decision | 6 |
| 26_class.md:103 | `anatthasañhito \| adj \| masc.nom.sg \| unprofitable; unbeneficial \| kammadhāraya` | Member gloss is "connected with" (100); DPD: `tatiyā tappurisa anatthena + saṃhita` (old A90) | `tatiyā tappurisa`. DPD: anatthasañhita (the key's spelling) is typed chaṭṭhī tappurisa anatthena + sañhita; anatthasaṃhita is tatiyā tappurisa. DPD is inconsistent, so not applied | 8 |
| 26_class.md:278 | `sat-- \| ind \| \| good; right; true` | `sat` in `sappurisa` is an adjective, not an indeclinable; `--purisaṃ \| noun \| masc.` (261) has an accusative ending with a stem tag (old A93) | `adj`; `--purisa` (DPD: `sappurisa` = kammadhāraya `sat + purisa`; `sat` itself was not looked up: DPD lookup). Done 2026-11-25 in ipc_key/26_class.md (--purisaṃ → --purisa); left: adj for sat. DPD: sat is ind (in comps, abbrev of santa) | 7 |
| 26_class.md:408 | `**vipanna + diṭṭhi + ī (taddhita)**` | The word in the verse is `vipannadiṭṭhi` with short `i`, and DPD gives no suffix (`kammadhāraya > bahubbīhi vipanna + diṭṭhi`) (old A95) | Remove the line, or `vipanna + diṭṭhi` (DPD) | 8 |
| 27_class.md:32 | `sat- \| ind \| \| true; good` | `sat` in `sappurisa` is an adjective (see 26_class.md:260) (old A98) | `adj` (see 26_class.md:260; `sat` itself was not looked up: DPD lookup). DPD: sat is ind (in comps, abbrev of santa), not adj; not applied | 7 |
| 27_class.md:485 | `pāva \| verb \| perf.3rd.sg \| revealed, told of \| √vad + a + a` | The construction shows no source for the `pā-`; DPD: `pāv + a` (old A106) | `pāv + a` (DPD; root `√vad`) | 7 |
| 28_class.md:33 | `**maṅgalam'uttamaṃ** \| sandhi \| \| highest blessing \| kammadhāraya` | Two inflected words joined by sandhi (members 30–31 are both `nt.nom.sg`) given a compound type (old A108) | Remove the type | 8 |
| 28_class.md:49 | `**jarā** \| noun \| fem.abl.sg \| from old age \| √jar + ā` | The feminine ablative singular is `jarāya` (flagged IMPOSSIBLE); `yāva jarā` is a set phrase (old A116) | verify; note the form | 6 |
| 29_class.md:32 | `ragaṃ- \| noun \| masc.acc.sg \| lust; passion (m.c. for rāgaṃ)` | The three accusatives are the names of Māra's daughters, as the translation (35) says; DPD: `ragā`, fem, "name of one of the three daughters of Death" (flagged IMPOSSIBLE as masc) (old A118) | `fem.acc.sg`; drop the m.c. note. Done 2026-11-25 in docs/ipc_key/29_class.md (fem.acc.sg); left: dropping the m.c. note (would delete a note) | 8 |
| 29_class.md:134 | `bhavūpapattiṃ- \| noun \| fem.acc.sg \| rebirth (or re-arising) into existence \| kammadhāraya` | DPD: `dvanda bhava ca upapatti ca`, "state of being and rebirth" (old A120) | `dvanda`, "state of being and rebirth" (DPD: `bhava ca upapatti ca`). Done 2026-11-25 in docs/ipc_key/29_class.md (type dvanda); left: gloss and translation (131, 141) would replace existing text | 7 |
| 29_class.md:233 | `te \| pron \| nt.acc.pl \| them` | `te` is masculine (it resumes `vinicchayā`, masc); the neuter is `tāni`. Same for `ete \| pron \| nt.acc.pl` at 336 (old A123) | `masc.acc.pl`; verify. DPD: te is listed as nt nom/acc pl of ta as well as masc; te can resume yāni (nt), so nt.acc.pl stands | 7 |
| 29_class.md:775 | `vedaṃ- \| noun \| nt.acc.sg \| knowledge; understanding` | `veda` is masculine in DPD (old A128) | `masc.acc.sg`. DPD: veda 3 is nt, 'knowledge; understanding' (the key's gloss); vedaṃ nt acc sg is valid | 8 |
| 29_class.md:478 | `-āgā \| verb \| imperf.2nd.sg \| you have come \| ā +√gam +ā` | DPD knows `āgā` only as imperf 3rd sg (flagged IMPOSSIBLE); spaces missing in the construction. Same question for `n'āddakkhi \| verb \| aor.2nd.sg` (486), where the translation adds "(lit: he did not see)" (old A129) | verify; `ā + √gam + ā` | 6 |

## B. Tables, paradigms and lists that disagree with each other or themselves

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| 23_class.md:47 | `**Please pay attention to the syntax: identify the subject, object(s), and predicate of the sentences**` | The key repeats the instruction but marks no subject, object or predicate anywhere; bold marks the prefixed words instead. No final full stop (27 has one) (old B93) | owner decision | 6 |
| 23_class.md:210 | `-kicco \| noun (ptp) \| masc.nom.sg \| obligation (for); duty (for); work (for)` | Neuter member nouns given the compound's masculine ending: `kicco` here, `-indriyo \| noun \| masc.nom.sg \| senses; mental faculties` at 206 (plural gloss too). `-vutti \| noun \| fem.nom.sg` (203) and `-sotaṃ` (355) keep their own gender (old B95) | One treatment | 8 |
| 23_class.md:301 | `**adhi + √kar + aṇa**` | In items 9–15 and extras 9–11 the constructions stand as bold lines under the table without naming the word they analyse; identical lines repeat (292 = 294) (old B98) | Name the word; verify | 7 |
| 23_class.md:699 | `ariyasāvako \| noun \| masc.nom.sg \| a noble disciple \| chaṭṭhī tappurisa / (or) / kammadhāraya` | Two types here, one (`chaṭṭhī tappurisa`) for the same word at 101; the member rows fit the tappurisa only. The type cell stacks three lines with ` / `, including an `(or)` line (old B103) | One treatment | 8 |
| 23_class.md:856, 857 | `10. [MN107](https://s.dhamma.gift/mn/mn107/index.html)` / `cakkhunā rūpaṃ disvā mā nimittaggāhino ahuvattha` | Extra example 10 (812–863) repeats exercise item 13 (406–457) word for word: sentence, table, constructions, translation. The exercise file has it twice as well (ex 267, 530) (old B104) | owner decision: replace or remove | 9 |
| 23_class.md:808, 828 | `gahetvā sahasā asaṅkhāditvā ajjhohari` / `asaṅkhāditvā \| verb \| abs \| having not chewed; without having chewed` | The exercise (ex 504) has `**saṅkhāditvā**`, the opposite meaning ("having chewed"). The key row and translation follow `asaṅkhāditvā`. DPD has both headwords (old B156) | verify the reading in the source edition; same word in key and exercise. CST (s0302m.mul.txt SN 20.10): main text saṅkhāditvā; asaṃkhāditvā only as variant (katthaci). Exercise follows CST; key follows the variant | 8 |
| 23_class.md:49 | `so navaṃ santh'āgāraṃ **pavisati**, saddhiṃ mahesiyā brāhmaṇena ca **purohitena**.` | The exercise (ex 51) gives the long sentence (`so puratthimena nagarassa navaṃ santhāgāraṃ kārāpetvā kesamassuṃ **ohāretvā** kharājinaṃ **nivāsetvā** …`) with three more bold target verbs; the key analyses only this shortened sentence, so about 15 exercise words have no key (old B158) | Same sentence in both | 9 |
| 23_class.md:171; 26_class.md:62 | `(passati) dukkhaṃ dukkha**samuppādaṃ**` / `(addasa) **āsītikaṃ** vā **nāvutikaṃ** vā` | The key adds a supplied verb in brackets to the Pāli sentence; the exercise (ex 127, ex 50) does not have it, and it has no table row (old B159) | owner decision: in both, or in the translation only | 7 |
| 24_class.md:49 | `kumbh'ūpamaṃ \| adj \| masc.acc.sg \| like a clay pot \| kammadhāraya` | Adjective compounds typed without the bahubbīhi step: 44, 51 (DPD: `kammadhāraya > bahubbīhi`); with it elsewhere in the key. `(as bahubbīhi)` at 354 is a third notation (old B105) | `kammadhāraya \> bahubbīhi` (DPD: `kumbhūpama`, `nagarūpama`). Done 2026-11-25 in ipc_key/24_class.md (lines 49, 56); left: (as bahubbīhi) notation at aññatitthiyānaṃ, owner decision | 8 |
| 24_class.md:111 | `anaññātaññassāmī't'indriyaṃ \| sandhi \| nt.nom.sg \| the faculty that senses "I will know the unknown" \| kammadhāraya` | Sandhi row carrying grammar and a compound type (old B106) | Blank; or tag as noun; verify | 7 |
| 24_class.md:169, 171 | `khādanīyaṃ \| ptp \| nt.acc.sg \| uncooked food; food to be chewed` / `bhojanīyaṃ \| noun \| nt.acc.sg \| cooked food (lit: to be savored)` | Parallel words, `ptp` and `noun` (old B108) | One tag | 8 |
| 24_class.md:252, 256 | `kiṃsu \| pron \| nt.acc.sg \| what?` / `kissassu \| - \| - \| of which?` | `kiṃsu` as a pronoun (flagged IMPOSSIBLE; DPD: `ind`), unsplit; `kiṃ'sū` at 22_class.md:9 is a sandhi with `kiṃ-` and `-sū`. `kissassu` has sub-rows but `-` for pos (old B110) | `sandhi` in both. Done 2026-11-25 in ipc_key/24_class.md (kissassu as sandhi); left: kiṃsu. DPD: kiṃsu is ind, adv, comp (kiṃ + su), not a sandhi | 8 |
| 24_class.md:673–676 | `asaddhammassavanantissa \| sandhi \| \| "not hearing the pure teaching"` / `-saddhamma- \| noun \| masc \| true, good teaching` | Compound members stand directly under the sandhi row with no compound row; "pure" in the sandhi gloss, "true, good" in the member, "true" in the translation (old B116) | Add `asaddhammassavanaṃ-`; one rendering; verify | 7 |
| 25_class.md:366, 367 | `13. [SN35.241](https://s.dhamma.gift/sn/sn35/index.html#sn35.241)` / `evam'eva kho, bhikkhave, sace tumhe'pi na orimaṃ tīraṃ upagacchatha` | The same sentence is analysed at 22_class.md:522–547 with other tags: `evameva kho \| idiom` with sub-rows (here `ind`), `tumhepi \| sandhi` (here `pron`), `majjhe \| adj` (here `noun`, 362); "veer to" at 356, "veer towards" at 360 (old B123) | Align the two | 8 |
| 25_class.md:448 | `pubbarattā'pararattaṃ \| sandhi \| adv \|` | Apostrophe after `ā` in the table, before it in the sentence (`pubbaratt'āpararattaṃ`, 402); `bhāvanā'nuyogam-` (432) ends in `m`, the other members in `ṃ` (old B124) | `pubbaratt'āpararattaṃ`. Done 2026-11-25 in ipc_key/25_class.md; left: bhāvanā'nuyogam- ending in m | 9 |
| 25_class.md:533–538 | `aho \| ind \| excl \| I say! Oh!` / `aho vata re \| ind \| excl \| oh!` | Three rows for the first `aho vata re`, one merged row for the second and third (507, 512) (old B125) | One treatment; verify | 7 |
| 26_class.md:207 | `ottappiyaṃ \| noun \| nt.nom.sg \| fear of wrongdoing` | Secondary derivatives left without bold or construction although the task is to find all of them: `ottappiyaṃ` (191), `pārivattakā` (126), `upanāhī` (363), `thenakehi` (506), `dukkhito` (216) (old B129) | Add or state the selection; verify | 6 |
| 26_class.md:241 | `nacchādesi \| verb \| aor.3rd.sg \| it did not please` | Unsplit sandhi rows tagged as words: `nacchādesi` (224), `ajjatanām'iva \| adj` (286, has sub-rows), `natthi \| verb` (303), `cā'ti \| ind` (329), `muhuttam'pi \| ind` (398), `seyyathāpi \| ind` (493), `kiñ'c'āpi \| ind` (520), `idam'pi \| pron` (539) (old B130) | `sandhi` with sub-rows. Done 2026-11-25 in ipc_key/26_class.md (sandhi + sub-rows for ajjatanām'iva, cā'ti, muhuttam'pi, seyyathāpi, kiñ'c'āpi, idam'pi); left: nacchādesi, natthi. DPD lists both as single words (aor, pr) | 9 |
| 26_class.md:315, 319 | `bahubhāṇinaṃ \| adj \| masc.acc.sg \| who talks a lot \| kammadhāraya` / `mitabhāṇiṃ- \| adj \| masc.acc.sg \| one who talks in measure \| dutiyā tappurisa` | Parallel compounds typed differently (DPD: kammadhāraya for both, with `> bahubbīhi` for the first); `-bhāṇinaṃ` (296) and `--bhāṇiṃ` (300) for the same stem (old B131) | One type | 8 |
| 26_class.md:490 | `ambilaggehi- \| adj \| masc.instr/abl.pl \| predominantly sour \| kammadhāraya` | Four parallel compounds: the first is `instr/abl` and not bold, the others `instr` and bold (460, 465, 470); the third has no type (465) (old B135) | Align | 8 |
| 27_class.md:109–111 | `ekam'antaṃ \| sandhi \| \| to one side` / `eka- \| card \| masc. \| one` | The first member of the sandhi is the inflected `ekaṃ`, given as a stem with a stem tag (old B137) | `ekaṃ- \| adj \| masc.acc.sg`; verify | 7 |
| 27_class.md:476 | `pajahāti \| verb \| pr.3rd.sg \| gives up; abandons \| pa + √hā + a + ti / with metrically lengthened ā` | The row has `pajahati`, the sentence (433) `pajahāti`. DPD lists `pajahāti` as an irregular form, not a metrical one. The construction cell stacks the note with ` / ` (old B139) | `pajahāti`; verify the note. Done 2026-11-25 in ipc_key/27_class.md (word → pajahāti); left: the metrical note. DPD: pajahāti is an irregular form, not metrical | 8 |
| 27_class.md:482 | `diṭṭhī[^50] \| noun \| masc.nom.sg \| who has a view; who has the opinion` | Footnote 50 says the masculine reading "leaves the following pāva without a subject"; the translation (458) makes exactly this word the subject: "the one with view revealed him" (old B140) | Reword the footnote; verify | 7 |
| 27_class.md:384–386 | `na'y'idaṃ \| sandhi \| \| not this` / `-idaṃ \| pron \| nt.nom.sg \| this` | Third treatment of `idaṃ` in `nayidaṃ` (see 22_class.md:255); the inserted `y` has no row, unlike `[r] inserted between vowels` at 427 (old B141) | One treatment; verify | 7 |
| 27_class.md:243, 259 | `kāmehi ritto **apurekkharāno**,` / `**apurekkharāno** \| prp \| masc.nom.sg` | The exercise (ex 180, 193) has `apurakkharāno`. The same verse in class 29 has `apurekkharāno` in key (650) and exercise. DPD has both headwords (old B157) | One spelling in key and exercise. CST: SN22.3 (s0303m) reads apurakkharāno (var. apurekkharāno sī.); the other copies of the verse read apurekkharāno | 8 |
| 28_class.md:417–418 | `tayo \| card \| masc.acc.pl \| three` / `sukhe \| noun \| nt.acc.pl \| comforts; pleasures` | Numeral masculine, its noun neuter (old B146) | One gender for numeral and noun; DPD has `sukha` as nt only, and `-e` is a masculine accusative plural ending: verify the form (inflection table: DPD lookup) | 6 |
| 29_class.md:91–93 | `etādisaṃ[^53] \| adj \| nt.acc.sg \| such as this; of this type \| kammadhāraya` / `-ādisaṃ \| adj \| nt.nom.sg \| kind; quality` | The table analyses `eta + ādisa`; footnote 53 calls `ādisa` "a ghost word in DPD" and gives `etad + disa` (DPD: `alutta dutiyā tappurisa etaṃ + disa`). Member tagged `nt.nom.sg` under an accusative; `nt.acc.sg` at 139. Same conflict at 217: footnote 55 argues against the `masc.nom.pl` tag in the row (old B147) | Follow the footnote or drop it | 8 |
| 29_class.md:73 | `naṃ \| pron \| nt.acc.sg \| her` | Neuter tag, "her" in the gloss, "it" in the translation (76) (old B149) | One reading | 8 |
| 29_class.md:325 | `asīlatā(ya) \| noun \| fem.instr.sg \| without moral conduct` | The same line is analysed again at 412 with `asīlatā` and no `(ya)`; `sīlabbaten'āpi` is "also by" at 297 and "even by" at 386 (old B151) | One analysis | 8 |
| 29_class.md:378–380 | `iti māgaṇḍiyo \| sandhi \| \| "...[said] Māgaṇḍiya"` / `iti \| ind \| quotation mark \| ""` | Two separate words tagged as sandhi; the member rows have no hyphens (the same words at 220–221 are plain rows) (old B152) | Remove the sandhi row | 9 |
| 29_class.md:662, 674 | `apurekkharāno \| prp \| masc.nom.sg \| … \| na + pure + √kar + o + āna` / `kayirā \| verb \| opt.3rd.sg \| he should do; he should make \| √kar + o + eyya` | The same verse is analysed at 27_class.md:226–248 with other constructions (`na + pure + √kar + āna`, `√kar + iya + ā`) and glosses (`kathaṃ` "speech; talk" there, "argument; debate" here) (old B154) | Align the two | 8 |
| 29_class.md:241 | `ajjhatta-santī'ti yam'etam'atthaṃ` | Repeated verse lines differ in punctuation from the stanza block: 239 (no comma; 208 has one), 480 (no comma; 448), 494 (no full stop; 449), 719 (comma; 675 full stop); `māgaṇḍiyāti` at 446, 453 against `māgaṇḍiyā'ti` at 147, 267 (old B155) | Same text in both places. Done 2026-11-25 in docs/ipc_key/29_class.md and docs/ipc_ex/29_class.md (commas at 239, 480; full stop at 494, per stanza and CST); left: 719 vs 675 (CST has ;) and māgaṇḍiyāti vs māgaṇḍiyā'ti (apostrophe owner decision) | 8 |

## C. Translation and gloss problems

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| 23_class.md:414, 419 | `tathāgatassa \| noun \| masc.gen.sg \| of the Thus-Become-One` / `cover the body of the Tathagata, in worship of the Tathagata.**` | Row gloss and translation differ; `Tathagata` without diacritics (old C51) | One rendering; verify | 7 |
| 23_class.md:464 | `akusalā \| adj \| masc.nom.pl \| unhealthy` | "unhealthy" in the row (also 841), "unwholesome" in the translation (457), "unskillful" for the same word at 247 (old C52) | One rendering; verify | 7 |
| 23_class.md:590 | `-api \| ind \| \| only; just` | In `attabyābādhāyapi` `api` is "also; even" ("could lead also to my own harm"); the translation (547) leaves it out. Same gloss in `seyyathā'pi` at 558 (old C54) | "also; even"; verify. Done 2026-11-25 in ipc_key/23_class.md (attabyābādhāyapi -api now also; even); left: seyyathā'pi -api (DPD seyyathāpi = just as) not changed | 7 |
| 23_class.md:978 | `the satisfaction as satisfaction, the danger as the danger, and the escape as the escape` | Article in two of three; "danger" for a word glossed "disadvantage" (884–887); "unsurpassed perfect enlightenment" against "the highest enlightenment" (904); `evaṃ` not translated (old C58) | Align; verify | 6 |
| 24_class.md:506 | `no \| pron \| 1st.dat.pl \| for us` | Plural "for us" / "we will have" (455) inside a first person singular reflection ("I will destroy … I will not cause"); the usual text of the formula has `me`. Key and exercise read `no` (old C64) | verify the reading. CST: MN107 reads yātrā ca me bhavissati (me, not no) | 6 |
| 24_class.md:681 | `And monks, lack of belief has a fuel, it is not fuel-less.` | `assaddhiyampāhaṃ … vadāmi` ("lack of faith too, I say, has …") loses "too" and "I say"; "lack of belief" for a word glossed "disbelief, lack of confidence" (old C65) | "Lack of faith too, monks, I say has a fuel"; verify | 7 |
| 25_class.md:30 | `the deities belonging to the (Heaven of the) Thirty Three proclaimed aloud.**` | `saddaṃ` (row 26) is not translated; comma missing after "Kings" (old C66) | "raised the cry"; verify | 6 |
| 25_class.md:273 | `bhavanti \| verb \| pr.3rd.pl \| there are, there will be` | "there are" at 249, "there are, there will be" at 259, future in the translation (264) (old C70) | One rendering; verify | 6 |
| 26_class.md:165 | `**And just as they would eat (or, were eating) the flesh of [their] son, they would beat their breasts` | `c'eva … ca` is "both … and" (row 140 "and just"), not "just as" (old C71) | "They would both eat the flesh of their son and beat their breasts"; verify | 7 |
| 26_class.md:603 | `by the truth of this statement, may you be well!**` | `suvatthi hotu` is "may there be well-being" (rows 545–546); commas missing in "by body speech or mind" (old C75) | "may there be well-being"; verify | 6 |
| 26_class.md:489, 509 | `**ambil**'aggehi'pi \| sandhi \| \| just predominantly sour` / `**khārikehi**'pi \| sandhi \| \| even hot` | `api` is "just" in the first four items and "even" in the last four, while every member row says "just"; the translation (487) has neither (old C76) | "also" throughout; verify | 6 |
| 27_class.md:121–123 | `oḷārikassa'pi \| sandhi \| \| even of gross` / `-api \| ind \| \| but` | "even" in the sandhi row, "but" in the member row and in the translation (138) (old C77) | One rendering; verify | 7 |
| 27_class.md:359, 365 | `te \| pron \| 2nd.dat.sg \| by you` / `that you do not feel and could not be felt by you?**` | `na ca te hoti 'phuseyyan'ti` is "nor does it occur to you: 'I might feel [them]'"; row 340 has "I would myself touch". Opening quotation mark of the translation never closed (old C79) | "and of which you do not think 'I might feel them'"; verify | 7 |
| 27_class.md:427 | `should sit down or lie down hard on a bench or on a bed with detachable legs` | Order reversed against `mañcaṃ vā pīṭhaṃ vā` (bed, bench) (old C80) | "on a bed or a bench"; verify | 6 |
| 28_class.md:120 | `**The trees laden with pollen exude a sweet smell all around by means of flower pollen; the first month of the season, spring, [is] pleasant` | "pollen" translated twice; `paṭhamavasanto sukho utu` is "early spring is a pleasant season" (row 97: "first month of spring; early spring") (old C82) | "The trees, covered with flower pollen, exude a sweet smell all around; early spring is a pleasant season"; verify | 7 |
| 28_class.md:140 | `**One gives to a newcomer, one gives to a traveller, one gives to one who is ill, one gives during a famine.**` | `dānaṃ` ("a gift", rows 114–123) is not translated (old C85) | "One gives a gift to …"; verify | 6 |
| 29_class.md:307, 309 | `-āha \| verb \| perf.3rd.sg \| it is said (i.e. I say; speak)` / `**also not by virtue and practice, do I speak of purity.**` | Third person tag, first person translation; the same line at 394–396 is "one speaks" (old C87) | One reading; verify | 7 |
| 29_class.md:735 | `**and unsullied by water and mud,**` | `ca` joins `jalena` and `paṅkena` ("by water and mud"); the first "and" is extra (old C88) | "unsullied by water and mud"; verify | 6 |
| 29_class.md:862 | `saññaṃ- \| noun \| fem.acc.sg \| label; concept; idea; notion` | "and perception" in the sandhi row (855), "notion(s)" in the translation (864), "perception" for the same word at 829 (old C89) | One rendering; verify | 7 |

## D. English typos and grammar

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| 23_class.md:335 | `jhāyinomhāti \| sandhi \| \| we are meditators" \|` | Closing quotation mark with no opening one; also `I will sit"` at 732 (old D64) | Remove or pair | 9 |
| 23_class.md:443, 448 | `focusing on prominent features` / `focussing on the secondary characteristics` | Two spellings five rows apart (again at 820, 825); `misbehavior` (667, 670, 673) beside `realised` (907) (old D68) | (UK) | 8 |
| 23_class.md:607 | `[and] torture [him]....**` | Four dots; translations without a final full stop at 600; `" ...` at 547 (old D69) | `…` | 8 |
| 23_class.md:915 | `and as long as I, lit. how long - that long – and - I` | Hyphens and an en dash mixed in one gloss (old D70) | One dash | 8 |
| 24_class.md:181 | `ima designates what is nearest, accantasamipa, either physically or in thought` | `accantasamipa` for `accantasamīpa`; first person editorial note ("I did not note this earlier") (old D74) | `accantasamīpa`; owner decision on the voice. Done 2026-11-25 in ipc_key/24_class.md (accantasamīpa); left: owner decision on the first-person voice | 8 |
| 25_class.md:578 | `brāhmaṇo \| noun \| masc.nom.sg \| Brahman` | "Brahman" here and at 549; "brahmin" at 536 and in class 24 (old D90) | One spelling; verify | 7 |
| 26_class.md:291 | `who has entered a unalterable fixed course, entered the level of the superior man` | "a unalterable"; "superior man" for a compound glossed "honourable man" (258) (old D94) | "an unalterable"; one rendering. Done 2026-11-25 in ipc_key/26_class.md (an unalterable); left: one rendering for superior / honourable man | 9 |
| 27_class.md:133, 135 | `when practiced (lit: like gone along)` / `for (those who are) practising; lit. gone along` | "practiced" and "practising" in adjacent rows; "practice" as a verb at 138 (old D98) | (UK) | 8 |
| 27_class.md:146 | `ko jaññā maraṇaṃ suve,` | Quotation ends with a comma (old D99) | Full stop or `?` | 8 |
| 27_class.md:238 | `should be made to do by one of three rules[^44]:` | Not English (footnote 44 gives the readable version); the third of three parallel phrases drops the brackets: `according to a case` (old D100) | Use the footnote wording; verify | 7 |
| 28_class.md:308 | `tirelessly throughout the day and night, – it is, indeed, he` | Comma followed by a dash (old D106) | One mark | 8 |
| 28_class.md:173 | `mahābrahmā \| noun \| masc.nom.sg \| great God almighty; supreme spirit` | "God" here, "god" at 156, 159 and in the translation (181); "you're" at 331 (old D109) | One form; verify | 7 |
| 29_class.md:382 | `nor by knowledge, ([said] Māgaṇḍiya")**` | Closing quotation mark inside the bracket, with no opening one for it; "nor even by virtue and observance(s) that one speaks of purity" (396) has a stray "that" (old D112) | Fix | 8 |
| 29_class.md:781, 798 | `**He who has perfect knowledge [does] not by view, nor by thought**` / `**go to conceit, he is not made-of-that` | Sentence split so that neither half reads; line translations start with a capital at 544, 607, 690, 717, 775, 849 and in lower case elsewhere (old D116) | Reword; one convention; verify | 7 |

## E. Markdown defects that affect rendering

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| 23_class.md:765 | `bhāsitaṃ \| noun or / pp \| nt.acc.sg \| utterance; saying / what is said` | Two readings stacked in the pos and gloss cells (`noun or / pp`, `utterance; saying / what is said`) (old E32) | Two rows, or keep the stacked cells; owner decision | 7 |
| 23_class.md:273, 274 | `9. [VIN5.4.7](https://s.dhamma.gift/vin/tv/pli-tv-kd14/index.html) tiṇavatthārakaṃ` / `yadi saṅghassa pattakallaṃ` | A topic word after the reference, on the item's header line; no other item has one (`verify_key.py`: "sentence word has no row") (old E58) | Remove, or put it in brackets; verify | 7 |
| 24_class.md:640 | `    **Cf. Syntax, p. 231: "The subjective Gen. can also be regarded` | A long quotation set wholly in bold, indented as a continuation of footnote 35. Footnotes 31–32 are defined after item 6, 33–35 after extra 4 (old E38) | Plain text; definitions after their items; verify | 7 |
| 24_class.md:629 | `√dis + a + **āvī**` | Bold inside the construction cell (not at 126); `bhuttāvī` (156) bold in the sentence, not in the table (old E39) | One way; verify | 7 |
| 25_class.md:91 | `***pema + anīya***` | Constructions are set in italics (15, 23, 98, 389, 406), partly in italics (44 `*tila* + \*a`), in bold italics (87, 89), in bold (166–172, 199–205) or plain (36, 60, 120, 391) (old E40) | One style | 8 |
| 25_class.md:143 | `    **Cf. Māgadhabhāsā, p. 128: "The future passive participle can also function as a verb` | Long quotations in bold, indented under footnotes 36 and 37 (137, 141); footnote 37 is in the first person ("which I have not seen elsewhere"); marker in the pos cell (`adj[^37]`, 115) (old E42) | Plain text; owner decision on the voice | 7 |
| 25_class.md:478 | `bhūta + pubba + aṃ[^38]` | A footnote in the construction cell whose whole text is "kammadhāraya" (496, defined after extra example 4) (old E43) | Put the type in the cell | 8 |
| 25_class.md:126 | `**dvayena** \| adj \| masc.instr.sg \| by twofold; dual; double \| dvi + \*a` | Target words are bold in the table here and in extra examples 3–4; not in items 1–4 (15, 23, 36, 65) or extras 1–2, though bold in the sentences (old E45) | One way; verify | 7 |
| 28_class.md:267 | `**-rattā (ca)** \| noun \| nt.nom.pl \| nights and \| ratti + a` | Bold covers `(ca)`; the old marker stood inside the bold at 140, 166, 168, 178, 353, 423, 435 and outside it at 94, 99, 169, 224, 246 (now a hyphen inside the bold everywhere). `vasī` (175) bold in the table, not in the sentence (old E54) | One way | 8 |
| 28_class.md:451 | `is obtained; is found / (used here in pl.)` | The gloss cell stacks a second line with ` / ` (old E55) | Two rows, or keep the stack; owner decision | 7 |

## F. Convention drift

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| 23_class.md:281 | `patta- \| pp \| nt \| reached \| √ap 4 uṇā (reach, attain)` | Three formats in one class: items 1–8 and extras 1–8 put the construction in column 5; items 9–15 and extras 9–11 put it in bold lines under the table; item 9 also has class 16–22 root cells (267, 275, 276, 280) (old F77) | One format | 9 |
| 23_class.md:315 | `idh'āvuso, dhammayogā bhikkhū jhāyī bhikkhū apasādenti, ime pana jhāyino'mhā, jhāyino'mhā'ti` | Sandhi apostrophes in the sentence but not in the rows (`idhāvuso` 304, `jhāyinomhā` 316). Same at 459 / 473, 508 / 532, 764 / 778, 865 / 869 (old F78) | alwasy apostrophes for sandhi! | 9 |
| 23_class.md:795 | `**anādiya** \| verb \| ger \| not taking up \| na + √ādā + ya` | `ger` at 719, 749, 753; `abs` at 276, 412, 570, 744, 782 in the same class (old F79) | owner decision (ger / abs) | 9 |
| 23_class.md:442 | `mā \| ind \| prohib \| do not` | `prohib` here (also 418, 819, 824); `neg (+aor)` at 73, 77 (old F80) | One form | 8 |
| 23_class.md:160 | `**samāhito** \| pp (as adj.) \| masc.nom.sg` | `pp (as adj.)` with a full stop; `pp (as adj)` at 105, 116; `adj (pp)` at 212, 590, 655; `adj, comparative` at 562 (old F81) | One notation | 8 |
| 23_class.md:929 | `assādato \| noun \| masc.abl.sg \| as the satisfaction, enjoyment` | `-to` forms meaning "as …" are `ind \| adv` in class 22 (`aniccato`, `dukkhato`, 22_class.md:108, 113) and ablative nouns here (883, 887, 891) (old F82) | One treatment: `ind \| adv` in both classes; `assādato` is not a DPD headword, but DPD tags such `-to` forms as `ind, adv` (e.g. `momuhato`): DPD lookup | 6 |
| 23_class.md:41 | `**e.g. viññāṇaṃ : vi + √ñā + aṇa**` | Space before the colon (not at 29); root meaning "(to grasp)" at 35, "(know)" at 45 (old F84) | One form; verify | 7 |
| 24_class.md:25 | `**jāyetha** \| verb \| opt.reflx.pass.3rd.sg` | Order of tense, voice and mood varies: `opt.reflx.pass` (24), `pass.opt.reflx` (22_class.md:261), `pass.pr` (304) against `pr.pass` (23_class.md:130), `caus.pr` (239), `caus.fut` (438), `opt.caus` (509), `abs (caus)` (57) (old F86) | One order | 9 |
| 24_class.md:255 | `seti \| verb \| pr.3rd.sg \| he sleeps \| √sī + a \> se` | Constructions change form within the class: `√root + sign + ending` in items 1–9; base only (229, 391, 396, 447) or `base + ending` without the root (233 `soca + ti`, 239, 286, 301, 304, 596) from item 10; old root cells at 290, 368, 369 (old F87) | One form | 8 |
| 24_class.md:238 | `na \> a + vi + √bhaj + ta` | Negative written `na \> a` (215, 262, 339, 365, 366, 448, 586) or `na` (25, 28, 31, 34, 67, 81, 158, 535, 554, 598) (old F88) | One form | 8 |
| 24_class.md:285 | `abhibhuyya \| verb \| ger \| overcoming` | `ger` here; `abs` at 50, 57, 227, 365, 402; `ind \| abs` at 368 (old F89) | owner decision (ger / abs) | 9 |
| 24_class.md:304 | `**Whoever monks, would say thus, "**` | Items 12–15 split the table into parts with a translation after each; all other items have one table and one translation (old F90) | One layout; verify | 7 |
| 25_class.md:66 | `kaṇṇasukhā \| adj \| fem.nom.sg \| easy on the ear; pleasant to hear \| catutthī (dat) tappurisa` | `(dat)` added to the type here and at 70, 75 only; `(upapada)` at 412 (old F93) | One form; verify | 7 |
| 25_class.md:241 | `jāti ca- \| noun \| fem. \| birth and` | Dvanda members marked `jāti ca` here (230–232), `(ca)` / `(+ca)` in classes 22–24; no `dvanda` label on 229 (old F95) | One form | 8 |
| 26_class.md:223, 224 | `10. [MN39](https://s.dhamma.gift/mn/mn39/index.html)` / `ahaṃ kho pubbe ābādhiko ahosiṃ dukkhito bāḷhagilāno, bhattañca me nacchādesi` | Two formats in one class: items 1–9 and extra 1 bold the derivatives and give the construction in column 5; items 10–17 and extras 2–3 have no bold, write `taddhita` in column 5 and put the construction in a bold line under the table. Sandhi apostrophes stop in the sentences from item 10 but stay in the rows (`bhattañ'ca` 220, `porāṇam'etaṃ` 279, `avitakko'mhi` 343) (old F98) | One format | 9 |
| 26_class.md:437 | `**muhu + tta + aṃ (taddhita)**` | `(taddhita)` added to some construction lines (380, 406, 408, 508, 510), not to the others (old F99) | One form; verify | 7 |
| 26_class.md:569 | `kamma (irreg) \| noun \| nt.acc.sg \| action, deed` | Note on the form inside the word cell; the metrical `abhabba` (530, flagged IMPOSSIBLE as `masc.nom.sg`) has no note (old F102) | Note both the same way; verify | 7 |
| 26_class.md:18 | `akuhako \| (agent) noun \| masc.nom.sg \| who is honest; not deceitful \| na + √kuh + aka` | `(agent) noun`; plain `noun` for the agent nouns `dātā` (33) and `āvikattā` (432) (old F103) | One notation; verify | 7 |
| 27_class.md:395 | `paññāyetha \| verb \| opt.pass.reflx.3rd.sg` | A fifth order for this form (see 24_class.md:24); `phuseyyaṃ \| verb \| opt.reflx.1st.sg` at 341 against `paccanubhaveyyaṃ \| verb \| opt.1st.sg` at 23_class.md:472 (old F104) | One order | 9 |
| 27_class.md:249 | `pahāya \| verb \| ger \| leaving behind` | `ger` at 231, 244; `abs` at 103 (old F105) | owner decision (ger / abs) | 9 |
| 27_class.md:36 | `ariyasaccāni \| noun \| nt.acc.pl \| noble truths \| kammadhāraya[^39]` | An alternative compound type given in a footnote ("OR chaṭṭhī tappurisa"); in the cell itself at 23_class.md:661 (`(or)`) (old F107) | One way; verify | 7 |
| 27_class.md:494 | `[^46]: Although Cone has not reached the letter s yet` | A dated editorial remark in a footnote (old F108) | owner decision | 6 |
| 27_class.md:100 | `**sammodanīyaṃ** kathaṃ **sāraṇīyaṃ** vītisāretvā` | Bold target words in the sentence differ between key and exercise: bold only in the key at 56 items (22:232, 24:92, classes 25–28), only in the exercise at 19 items (class 18 items 5–12; class 23 from item 9), different spans at 11 items (22:182 and class 23, e.g. `kāya**duccaritena**` against `**kāyaduccaritena**` at 23:636) (old F120) | owner decision: bold the same words in both | 8 |
| 28_class.md:153 | `dīyittha \| verb \| aor.pass.reflx.3rd.sg \| was offered` | Tense first here and in `pr.pass.reflx` (397), voice in the middle; other orders in 24_class.md:24 (old F110) | One order | 8 |
| 28_class.md:249 | `**-pasuto** \| pp (adj) \| masc.nom.sg (+loc)` | `pp (adj)`; `pp (as adj)` at 95, `adj (pp)` at 353, `noun (as adj)` at 270 (old F111) | One notation | 8 |
| 28_class.md:354 | `ubho \| pron \| nt.acc.dual \| both` | `dual` occurs only here (old F112) | `nt.acc.pl`; verify. DPD: inflection table tags ubho dual nom/acc (headword entry says nom & acc pl of ubha) | 7 |
| 29_class.md:504 | `momuhato \| ind \| adv (masc.abl.sg) \| as very foolish; as completely confused` | Third treatment of a `-to` form meaning "as …" (see 23_class.md:883) (old F115) | One treatment for the `-to` forms; this row agrees with DPD (`ind, adv, abl sg of momuha`), so use `ind \| adv` at 22_class.md:108, 113 and 23_class.md:883 as well | 7 |
| 29_class.md:179 | `niccheyya \| verb \| ger \| evaluating; discriminating` | `ger` throughout this class (177, 190, 235, 338, 339, 348, 460, 632, 666, 698); `abs` for `disvāna` at 28 (old F117) | owner decision (ger / abs) | 9 |

## H. Data to re-verify (forms, references, counts)

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| 23_class.md:120 | `**payata**pāṇi \| adj \| masc.nom.sg \| open-handed; freely giving (lit: stretched-out hand) \| kammadhāraya \> bahubbīhi` | DPD has the headword as `payatapāṇī` (nom.sg in `-ī`; flagged IMPOSSIBLE) and the type as plain kammadhāraya (old H12) | verify the reading (`payatapāṇi` / `payatapāṇī`); the DPD headword is `payatapāṇī`, type `kammadhāraya` | 6 |
| 23_class.md:198 | `**appagabbho** kulesu **ananugiddho**.` | The usual text of the verse has the sandhi `kulesvananugiddho`; here it is resolved (key and exercise) (old H13) | verify; note the resolution | 6 |
| 23_class.md:227 | `[TH257](https://s.dhamma.gift/kn/thag/index.html#thag16.1)` | The verse is from the tenth poem of the Twenties (Thag 16.10); `[TH251]` at 577 is from the fourth (16.4). Both anchors point to the start of the nipāta, as the link rule prescribes (old H14) | owner decision (see 22_class.md:182) | 6 |
| 23_class.md:434, 435 | `13. [MN107](https://s.dhamma.gift/mn/mn107/index.html)` / `cakkhunā rūpaṃ disvā mā nimittaggāhino ahuvattha` | MN 107 has the singular `mā nimittaggāhī hohi`; the plural wording `nimittaggāhino ahuvattha` is that of SN 35.127. Same label at 812 and in the exercise. Judged from memory (old H15) | verify label and link | 6 |
| 24_class.md:272 | `[AN3.91](https://s.dhamma.gift/an/an3/index.html#an3.90)` | Label and anchor differ by one, also `[AN3.101]` → `#an3.100` at 267 (same in the exercise). Other labels follow the numbering of the anchors (old H16) | One numbering in the label. DPD sutta_info: AN3.91 and AN3.101 are the DPD/CST codes (SC 3.90, 3.100); every AN label in the key uses the DPD code with the SC anchor, so the labels are consistent; no change | 8 |
| 25_class.md:32 | `[TH257](https://s.dhamma.gift/kn/thag/index.html#thag16.1)` | The verse is from Thag 16.10; anchor at the start of the nipāta by the link rule (old H17) | owner decision (see 22_class.md:182) | 6 |
| 28_class.md:494 | `aṭṭha**padakatā** kesā, **nettā** **añjanamakkhitā**.` | The usual reading is `aṭṭhāpadakatā` (DPD has both headwords). `[TH251]` and `[TH133]` (232) land on the first poem of their nipāta, by the link rule (old H18) | verify the reading; owner decision on the anchors | 6 |
| 29_class.md:145 | `so it seems this is a ghost word in DPD.` | A statement about DPD in a footnote; DPD does list `ādisa` (adj, in comps, from `ādisati`) but derives `etādisa` from `etaṃ + disa` (old H19) | owner decision: keep, reword or remove | 7 |

## Mechanical detail

Carried from the audit of 2026-11-12. In this pass `mech_checks.py docs/ipc_key --folder-footnotes` gave the same table, index, footnote and convention figures as M1 and M3 (6 604 table rows, no column mismatch, 55 footnote references and 55 definitions with 8 out of order in classes 19 and 27, identical convention counts), and `key_vs_ex.py` gave the same 28 differing sentences as M2. `mech_checks.py` counts footnote 44 correctly, so the false report mentioned in M1 came from the older one-off script. The `verify_key.py` figures in M1 and M4 were not run again.

### M1. Structure

| Check | Result |
| --- | --- |
| Table column counts | 6 604 table rows, no row with a column count different from its table |
| Characters | No `ṁ`, tab, non-breaking space, HTML entity, zero-width character, Cyrillic letter, trailing space, double space or odd number of `**` in any class file. All files are NFC and end with a newline |
| Raw HTML | None: the six course folders were converted to plain Markdown on 2026-11-14, and `mech_checks` reports no raw HTML. Class 29's stanza blocks use plain line breaks like the other classes; check the rendering when the site is built |
| Index | `index.md` lists all 14 classes in order; every link text equals the page H1 |
| Footnotes | Ids 1–55 run across the whole course; each is defined once and referenced once. The script reported `[^44]` as never referenced; that is false, the reference is at `27_class.md:224` (`rules[^44]:`, the marker is followed by a colon). Definitions are out of order in classes 19 and 27 and sit in blocks away from their items in most classes (rows in section E) |
| `verify_key.py` word coverage | 63 warnings. None is a new finding: footnote markers attached to a word, multi-word idiom rows such as `atha kho`, `kiṃ nu kho`, `tattha tattha`, reference labels read as words (`VV 52`, `VIN PAT NID`, `(Dhp 313)`), dashes and `…`, bracketed additions (`(passati)`, `(addasa)`, `(ca)`, `(ya)`), bold sub-rows written `**-word**`, and cells packed with stacked ` / ` lines. The real ones are rows: `16_class.md:374`, `23_class.md:260`, `26_class.md:174` |

### M2. Key sentences against `docs/ipc_ex/`

272 numbered sentences in classes 16–28 were compared after removing quotes, apostrophes, bold and line-break spelling. 21 differ now (28 at the audit of 2026-11-13):

| Kind | Items (key line) |
| --- | --- |
| Footnote marker in the key sentence only (no real difference) | 23:70, 23:198, 23:636, 23:673, 27:100, 28:39 |
| Different word | 22:150 `apabodheti` / `apabodhati`; 23:807 `asaṅkhāditvā` / `saṅkhāditvā`; 27:240 `apurekkharāno` / `apurakkharāno` |
| Different length | 23:49 (key shorter); 24:440 (exercise line 317 repeats the last clause, with `uppādessāma` for `uppādessāmi`) |
| Word added in the key | 23:171 `(passati)`; 26:62 `(addasa)` |
| Punctuation or sandhi mark inside the sentence | 25:97 (`vevaṇṇiy'amhi` / `vevaṇṇiyamhi`), 28:39 (`dūharan'ti` / `dūharanti`), 21:399 (`samajjhagā'ti` / `samajjhagāti`); final full stop 21:374, 26:554 |
| Reference label or link | 21:224 and 21:374 (`UD5.10` / `UD50`); 24:396 (`SN46.52/53` / `SN46.53`); 21:143 and 28:164 (reference alone on the header line in the key, after the sentence in the exercise) |

Class 29 has no numbered items, so the script skipped it. A separate diff of its verse lines and first-column words found only the hyphen and punctuation differences already listed under class 29.

Exercise-side defects seen on the way (the exercise folder is otherwise out of scope):

- `ṁ` instead of `ṃ`: `ipc_ex/17_class.md:93–103`, `22_class.md:27–37`, `25_class.md:285–301`.
- Curly apostrophe: `ipc_ex/17_class.md:435` (`icc’evaṃ`).
- Two spaces after the item number: `ipc_ex/18_class.md:196`, `246`. The sentence on the item line instead of the indented line below the header: `ipc_ex/21_class.md:102`, `24_class.md:466`, `28_class.md:140`.

Formatting drift between the two folders: bold target words only in the key at 56 items, only in the exercise at 19, different spans at 11; the sentence on the indented line in the key but on the item line in the exercise at 3 items (`ipc_ex/21_class.md:102`, `24_class.md:466`, `28_class.md:140`).

### M3. Convention counts (classes 16–29)

| Item | Count | Note |
| --- | --- | --- |
| Straight `'` | 976 | Mostly sandhi apostrophes in Pāli. One curly `’`: `27_class.md:458` (`a man’s purity`) |
| Straight `"` | 578 | No curly double quotes |
| `...` / `…` | 43 / 19 | Both in classes 17–19, 21, 23–26, 28; only `...` in 20, 22, 27, 29 |
| ` - ` / `–` / `—` | 245 / 14 / 2 | ` - ` is mostly the `-` placeholder in an empty cell; `—` only at `16_class.md:193` and `22_class.md:303` |
| `lit:` / `lit.` | 124 / 80 | Both in every class; class 27 has 25 / 1 |
| `\>` | 106 | No `→` |
| Root notation ` ` / `×` | 1 160 / 58 | Classes 16–22 give `√root group sign (gloss)` in column 5; from class 23 on the column holds constructions (`pa + √vis + a + ti`), with 10 leftovers of the old style in classes 23–25 and 28 |
| `ger` / `abs` in tag cells | 32 / 56 | Per class (ger/abs): 16 3/5, 17 1/5, 18 0/5, 19 4/5, 20 5/2, 21 2/6, 22 0/1, 23 3/11, 24 1/8, 25 1/5, 26 0/1, 27 2/1, 28 0/0, 29 10/1 |
| `Pāli` / `Pāḷi` | 0 / 0 | The word is not used in the key |
| Translation lines without final punctuation | 8 of 326 | `17:256`, `19:462`, `19:626`, `22:230`, `22:386`, `23:600`, `24:440`, `28:467`. Not counted: class 29 verse lines and the part-translations of split tables (`18_class.md:452–479`, class 24 items 12–15) |

### M4. Advisory DPD form check (`verify_key.py --course ipc --dpd`)

5 717 rows: 1 294 confirmed, 2 345 ambiguous, 1 972 skipped, 85 IMPOSSIBLE, 21 NOT-FOUND, 4 ROOT-MISMATCH. The 110 flagged rows were looked at during the read. Those that are real are rows in sections A and B and say "flagged" in `Problem`. The others are metrical or sandhi forms, stems in compound sub-rows, and tags where the key follows the sentence and DPD lists only the headword's usual use. The 2 345 ambiguous rows were not reviewed one by one.
