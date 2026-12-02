# IPC audit — `docs/ipc/`

Date: 2026-11-13
Scope: all Markdown files under `docs/ipc/` (index + classes 16–28; 136 files, 8 437 lines, 3 694 table rows, as counted by `mech_checks.py`).
No file in `docs/` was modified. This is a findings list only.

This file replaces the audit of 2026-11-12 (started 2026-11-10), which was written before `kamma/audit/audit-guide.md` existed and without any DPD lookup. It is the result of two passes over every slice: a fresh read by the guide's full checklist, and a re-check of every row of the old audit. A row that comes from the old audit ends its `Problem` with `(old <id>)`; the ids were given to the old rows by category and order (`A1`, `A2`, …) when the old file was frozen.

Related to #6 Course enhancement with AI when commit add refference to that issue!

Markup note (2026-11-29): the six course folders were converted to plain Markdown on 2026-11-14 — a stacked table cell uses ` / `, the sentence of a numbered item sits on an indented line under its header, an attribution starts with `— `, and attribute lists are gone (`kamma/tech.md` → Clean markup conventions). Rows that quoted the old markup are re-anchored to the current text; the rest of the file records the audit of 2026-11-13.

## Method and limits

| Check | How | Result |
| --- | --- | --- |
| Freeze of the old audit | `git show HEAD:kamma/audit/ipc-audit.md` into `kamma/audit/scratch/ipc/old-audit.md`, each row of sections A–H numbered | 492 ids: A 72, B 61, C 60, D 82, E 41, F 121, G 0, H 55 |
| Mechanical checks | `uv run python kamma/audit/scripts/mech_checks.py docs/ipc --folder-footnotes --links-out kamma/audit/scratch/ipc/links.txt` | 2 table column mismatches, 0 index/H1 differences, footnotes 23 refs / 23 defs, 5 "raw HTML" lines (false positives), 1 file without a final newline (Mechanical detail, M1–M4) |
| Non-sutta links | `curl -s -o /dev/null -w '%{http_code}' -L --max-time 15 <url>` for each link not on `s.dhamma.gift` | 2 links: 1 returns 404 (row in G), 1 Google Form skipped (M5) |
| Sutta links | `uv run python scripts/check_sutta_links.py docs/ipc` | 37 links / 23 pages, all pass |
| Full read of every file | Line by line, by the main session, 10 class slices and 1 cross-file slice; the guide's "What to look for" list and categories A–I applied to each | Done; every slice file ends with its checklist note. 727 rows before the DPD round |
| Re-check of the old audit | Every old row kept, corrected or dropped, slice by slice | 415 old ids are carried by a row here; 77 were dropped, each with its reason (see "Old rows dropped") |
| DPD lookups | `uv run python kamma/edits/scripts/dpd_lookup.py <lemma> …`, run once over the 436 lemmas the reader had listed as suspicious | 217 rows waited for it: 123 dropped because DPD agrees with the text, 94 finalised against the DPD entry. 8 more rows that had not been marked as waiting were dropped for the same reason, and 1 was restored by the cross-check. 18 lemmas are not DPD headwords (M6) |
| Old-id accounting | Shell loop over the 492 ids: `grep -qF "(old $id)"` in the slice files, or `grep -q "^- $id "` in the dropped list | 0 missing, after the read and again after the DPD round |
| Cross-check with the key audit | One-off token match of the A, B and C rows against the rows of `ipc-key-audit.md` (3 199 candidate lines, 221 tokens), then a search of the key rows for every form, root and gloss that a row here deals with | 2 overlaps aligned (see "Cross-check with the key audit"); no other conflict found |
| Excerpt check | `uv run python kamma/audit/scripts/verify_rows.py docs/ipc …` on every slice file and on this file: each backtick excerpt in `Current` searched in the cited file within 2 lines of the cited line | OK 1037, FAIL 0 (slices and final); 0 rows with no source file |
| Merge | `uv run python kamma/audit/scripts/merge_audit.py kamma/audit/scratch/ipc/merge.toml` | This file |

Fresh-pass checklist (items the old audit had not applied): root spelling against DPD; `pati`/`paṭi` in analysis vs result; examples that do not illustrate their own heading; summary and reference tables against the lesson tables; paradigm cells; quoted verses (spelling, label vs link anchor); number statements against a count of the items; one word glossed in different ways; bold cutting a cluster or spanning a ` / ` line break, quotes or full stops; `(*term)*`; list numbering; heading drift; hard wraps; lower-case sentence starts; the new mechanical items (footnotes, NBSP, zero-width and non-NFC characters, heading levels, convention counts); category I.

Not verified:

- The DPD lookups were deferred to one run: the reader listed what looked suspicious, and only those 436 lemmas were looked up. A form that did not look suspicious rests on the reader's knowledge of the language. That knowledge proved weak here: DPD agreed with the course text in more than half of the doubts. Each row carries a confidence score (1–10). Below 8, check DPD or the text before changing anything.
- `dpd_lookup.py` prints headwords: no inflection tables and no root meanings. Rows that say `DPD lookup` name a form, an inflection or a root gloss that the run could not settle.
- The number after a root in the lookup output is DPD's homonym number, not the root group.
- Where DPD and the course agree, the row was dropped even if another grammar analyses the word differently (`√ādā` as a root, `vaṇṇa` from `√var`, `manda` from `√mad`). DPD is the course's reference.
- Canonical wording was not compared with a text edition, and no Kaccāyana edition was consulted. Rows that depend on a reading say `verify`.
- The link checker proves that the page and anchor exist, not that the sentence is in that sutta. The Google Form link was not opened.
- The cross-check with the key audit works on shared words. A conflict that uses different words for the same form may have been missed.
- Rendered output (site, PDF, DOCX) was not built.

Paths below are relative to `docs/ipc/`. In `Current`, `\|` is a table pipe in the source, and ` / ` separates excerpts from different lines.

Overall confidence: 9/10 that the quoted text is where the row says (scripted). 8/10 for categories D, E, F and G (visible in the source). 7/10 for A, B, C and H as a group: DPD was consulted for every form that looked doubtful, but no text edition was. Use the per-row score.

## Decisions for the owner

These are not decided in the audit; the rows say `owner decision`, or give both options:

- `# Homeless work` as the title of all 13 home-work pages: intended or not.
- `Pāli` (53 times) or `Pāḷi` (once, class 18) in running text.
- One term for the `-tvā` / `-ya` form: `ger.` / gerund or `abs.` / absolutive. The key has the same drift (`ipc-key-audit.md`), so one decision serves both.
- Kaccāyana citation style (three styles; counts in the F row of the cross slice).
- UK or US spelling.
- The right address for the dead link in `class_28/3_home_work.md:17`.
- The two numbering series in `class_17/index.md`.
- One fixed English rendering per sense for the terms that recur with several (`āsava`, `hirottappa`, `domanassa`, `bhagavā`, `tathāgata`); a short course glossary would hold them. The key audit asks the same for `bhagavā` and `tathāgata`.

Settled since the audit: stacked table cells and right-aligned attributions — a spaced ` / ` in a table cell is a line break and an attribution starts with `— ` (`AGENTS.md` → Project Principles; `kamma/tech.md` → Clean markup conventions). The six course folders were converted on 2026-11-14; no raw layout markup is left in `docs/`.

## What the DPD round changed

The old audit and the fresh read both judged Pāli forms from memory. The lookup of 436 lemmas showed how often that fails:

- 123 of the 217 waiting rows were dropped: DPD has the form, root, construction or gloss that the course gives.
- 8 rows that had not been marked as waiting were dropped as well, when the lookup of a neighbouring form contradicted them. The main ones: `√ādā` is a DPD root (old A33 and A56, confidence 8 and 9); the course's split of `nī` (with verbs and their derivatives) and `nir` (in negative compounds) is DPD's own (old B35, F117).
- Roots that the reader took for spelling drift are separate roots in DPD: `√khan` (hurt) / `√khaṇ` (dig), `√saj` / `√sajj`, `√dah` / `√ḍah`, `√kas` / `√kass`, `√cit` / `√citt`, `√vaddh` / `√vaḍḍh`.
- Root spellings that do differ from DPD (12, listed in the B row of the cross slice): `√dhu`, `√veth`, `√bruh`, `√saṃk`, `√sikh`, `√bhu`, `√thamb`, `√tir`, `√path`, `√pal`, `√ghaṇḍ`, and `√sajj` in `visaṃsaṭṭha`.

Note for the BPC audit: the old IPC row A56 said "`√ādā` is not a root … same defect as BPC audit A20". DPD lists `√ādā` as a root (`ādāna` = `√ādā + ana`, `upādi` = `upa + √ādā + i`), so that BPC row deserves a second look before it is applied.

## Old rows dropped

77 of the 492 old ids have no row here. The first 11 were refuted by the DPD sample taken while planning (Phase 0); the other 66 by the DPD round.

- A8 — DPD supports the text: `abbhaya` is a DPD headword (Phase 0 lookup)
- A9 — DPD supports the text: `ekagghana` is a DPD headword (Phase 0 lookup)
- A16 — DPD supports the text: `nissaṭa` is `nī + √sar` in DPD (Phase 0 lookup)
- A19 — DPD supports the text for `dubbaṇṇa` (Phase 0 lookup)
- A35 — DPD supports the text: `nīyati` "departs" is a DPD headword (Phase 0 lookup)
- A36 — DPD supports the text: `anupekkhati` is `anu + pa + √ikkh` in DPD (Phase 0 lookup)
- A37 — DPD supports the text for `dubbaṇṇa` (Phase 0 lookup)
- A39 — DPD supports the text: `nessati` under `√nas` (Phase 0 lookup)
- A41 — DPD supports the text: `apihālu` (Phase 0 lookup)
- A47 — DPD supports the text: `satīmant` is a DPD headword (Phase 0 lookup)
- A51 — DPD supports the text: `sāraṇīya` under `√raj` (Phase 0 lookup)
- H4 — DPD supports the text: vocchijjati = vi + ud + chijja + ti
- C8 — DPD supports the text: sāttha = in meaning; in spirit; (or) with meaning
- C13 — DPD supports the text: suvuṭṭhita / suhuṭṭhita = good wake up; pleasant rising; uṭṭhita = stood up, got up
- H1 — DPD supports the text: nusi = nu + asi, nuttha = nu + ettha (sandhi headwords)
- H2 — DPD supports the text: vāpi 2 = ve + api
- A13 — DPD supports the text: pulliṅga is masc
- B12 — DPD supports the text: sañchavī = saṃ + chavi + ī
- C14 — DPD supports the text: abhikkamati 3 = comes; comes out; approaches
- H8 — DPD supports the text: purakkhata = pura + khata
- H9 — DPD supports the text: pariccaja masc, rejection; disapproval
- H10 — DPD supports the text: addasā is labelled imperf
- A14 — DPD supports the text: vicikicchati is from √cit (desid of vi √cit); only tikicchati is from √kit
- A18 — DPD supports the text: paṭiggaheti is a headword, and DPD constructions also write pati + …
- C21 — DPD supports the text: dibbati 1 = shines; radiates
- C23 — DPD supports the text: ciṇṇa 2 = completed; fulfilled
- F41 — DPD supports the text: the DPD constructions have the same stems without √ (bhava, lattha, so, akāsi)
- H12 — DPD supports the text: acapala = na > a + pa + √cal > capal + a
- H13 — DPD supports the text: visajja is a headword, ger of vissajjati, √sajj
- H16 — DPD supports the text: sajju = sa + √div > dyu > jju + u
- A21 — DPD supports the text: kathina is a headword beside kaṭhina
- C29 — DPD supports the text: sīlabbata = precepts and practices; ethics and observances; rites and rituals
- C33 — DPD supports the text: adhi 1 = towards; up to; above
- H18 — DPD supports the text: samāsa = saṃ + √ās + a
- H19 — DPD supports the text: rukkhamūlika is typed kammadhāraya > bahubbīhi
- H21 — DPD supports the text: rāgadosa 2.1 = rāga eva dosa, ruined by desire
- A32 — DPD supports the text: ghāteti is from √ghaṭ 1
- H25 — DPD supports the text: chindīyati is a headword, pass of chindati
- H29 — DPD supports the text: vacati is a headword
- H30 — DPD supports the text: ārambhati is a headword
- B33 — DPD supports the text: two roots, √khaṇ (dig; palikhaṇati) and √khan (hurt; khata 1.1)
- B34 — DPD supports the text: purakkhatvā = pura + khatvā, purakkhata = pura + khata
- C36 — DPD supports the text: avajānāti 1 = denies; disagrees; does not accept
- C37 — DPD supports the text: okappeti = suspects (of); has a hunch (about)
- C40 — DPD supports the text: nigghosa 1.1 adj = silent; soundless; quiet
- H31 — DPD supports the text: accayati is a headword
- H32 — DPD supports the text: adhiggaṇhāti 1 = acquires; gains; possesses
- H34 — DPD supports the text: sadattha 1.1 = sat + attha, highest good
- B39 — DPD supports the text: both bhāviyati and bhāvīyati are headwords
- H39 — DPD supports the text: pavutta 2.1 = pp of pavapati, shed; cast off
- H40 — DPD supports the text: jāpeti is caus of hāyati (√hā), vipāceti is from √vac
- H41 — DPD supports the text: ṭhapiyyati is a headword
- A52 — DPD supports the text: ghacca and ghātetāya are from √ghaṭ 1, saṅghātaniya = saṃ + √ghaṭ > ghāt + *aniya
- B46 — DPD supports the text: kosajja is from kusīta and is constructed ku > ko + √sad + *ya, so both derivations stand
- B52 — DPD supports the text: √gal 1, base gaḷa
- H46 — DPD supports the text: āyasmant = āyas + mant; venerable; respectable
- H47 — DPD supports the text: daṇḍapāṇī and hirīmant are headwords
- H48 — DPD supports the text: bahutthika is a headword
- H49 — DPD supports the text: nirāsā + sa, tapas + sī
- H50 — DPD supports the text: damatha = dama + tha
- H52 — DPD supports the text: pesiya is from √pis 1
- A59 — DPD supports the text: viyārabbha = vi + [y] + ā + √rabh + ta
- A65 — DPD supports the text: hita = √dhā > (da)h + ita
- A66 — DPD supports the text: manda = √mad + na
- A67 — DPD supports the text: vaṇṇa = √var + na
- A68 — DPD supports the text: √bil > vil
- A69 — DPD supports the text: paṭibhāna 1.1 = pati + √bhaṇ > bhāṇ + *a
- A70 — DPD supports the text: atthi 2.1 and jhāyi 1.1 are masc agent headwords
- C56 — DPD supports the text: sugata 1 = faring well; going well
- A63 — DPD supports the text: sukhī, bhāgī and rajja are built on the root; dussīlya = dur + √sīl + a + ya / dussīla + ya
- A71 — DPD supports the text: āhāraṇa is a headword (ā + √har > hār + *aṇa)
- A72 — DPD supports the text: aratī, tuṭṭhī and ussoḷhī are headwords
- B35 — DPD supports the text: nī with verbs and their derivatives (nibbindati, nikkhamati, nissaraṇa, nissaṭa), nir in negative compounds (nikkuha, nicchāta, nibbhoga, nirupadhi)
- F117 — DPD supports the text: nī with verbs and their derivatives (nibbindati, nikkhamati, nissaraṇa, nissaṭa), nir in negative compounds (nikkuha, nicchāta, nibbhoga, nirupadhi)
- A33 — DPD supports the text: √ādā is a DPD root (ādāna = √ādā + ana, upādi = upa + √ādā + i)
- A56 — DPD supports the text: √ādā is a DPD root (ādāna = √ādā + ana, upādi = upa + √ādā + i)
- F118 — DPD supports the text: vyākaraṇa and byādhi are the DPD headword spellings

## Fresh findings dropped after the DPD lookup

Fresh rows (no old id) that were written as "to confirm" during the read and dropped when DPD agreed with the text. They are listed so that the same doubts are not raised again:

- Sandhi and insertions as the lessons give them: `ajjatagge`, `tasmātiha`, `caturaṅgī`, `pāturahosi` (inserted `t`, `r`), `ajjaṇho`, `avijjākkhandha` (beside `avijjākhandha`), `punappunaṃ` (`punaṃ ca punaṃ ca`).
- Forms that are DPD headwords: `paṭiggaheti`, `vacati`, `ārambhati`, `chindīyati`, `samādhiyati`, `juhati`, `accayati`, `ṭhapiyyati`, `bhāviyati` and `bhāvīyati`, `paññapeti` and `paññāpeti`, `pāpurati` and `pārupeti`, `upaṭṭhapeti` and `upaṭṭhāpeti`, `veyaggha` and `veyyaggha`, `pahantvāna`, `visajja`, `pariccaja`, `patilīna`, `māraṇiya`, `āhāraṇa`, `aratī`, `tuṭṭhī`, `ussoḷhī`, `atthi` and `jhāyi` (masc agent nouns), `daṇḍapāṇī`, `hirīmant`, `bahutthika`, `āpas`, `thāmas`, `vāyas`, `bhūma`, `kathina` (beside `kaṭhina`).
- Roots and constructions that agree with DPD: `√ādā`; `√ghaṭ` for `ghāteti`, `ghacca`, `ghātetāya`; `√his` for `vihiṃsati` and `viheseti`; `√nadh`; `√badh`; `√dhū`; `√ḍaṃs` for `saṇḍāsa`; `√cit` for `vicikicchati`; `√vad` for `vattuṃ`; `√dah` for `daḷha`; `√mun` for `muta`; `√tij` for `tibba` and `tippa`; `√var` for `vaṇṇa`; `√mad` for `manda`; `√bil` for `āvila`; `√bhaṇ` for `paṭibhāna`; `√kat` for `kaṇṭaka`; `√buh` for `abbuhati`; `√kas` for `ukkaṃseti`; `√ās` for `samāsa`; `√yam` for `anuppavecchati`; `√chand` for `chādeti` "pleases"; `√dā` for `niddāyati`; `√dhā > (da)h + ita` for `hita`; `pura + khata` for `purakkhata`; `sat + attha` for `sadattha`; `abhi + pa + √atth` for `abhipatthayati`; `ni` in `nissayati`; `acapala` by metathesis; `sajju` from `√div`; `āyas + mant`; `dama + tha`; `tapas + sī`; `kati + yāyana`.
- Genders, parts of speech and compound types that agree with DPD: `pulliṅga` masc; `addasā` imperf; `āgāḷha` pp; `taccha` adj and nt; `kathika` as both a primary and a secondary derivative; `sukhī`, `bhāgī` and `rajja` built on the root; `rukkhamūlika` as `kammadhāraya > bahubbīhi`; `rāgadosa` as `rāga eva dosa`.
- Glosses that are DPD senses: `sāttha` "in meaning", `suvuṭṭhita` "good wake up", `svāgata` "mastered", `bhabba` "possible", `abhikkamati` "comes out", `nikkhitta` "discarded", `catugguṇa` "folded four times", `anuṭṭhita` "established", `anuddhaṃseti` "attacks", `accāyata`, `accāraddha`, `dibbati` "shines", `ciṇṇa` "completed", `dussati` "misbehaves", `āraddha` "aroused", `sīlabbata` "rites and rituals", `adhi` "up, towards", `thunāti` "praises", `khiyyati` "criticises", `avajānāti` "denies", `okappeti` "suspects", `nigghosa` "silent", `adhiggaṇhāti` "possesses", `parāmasati` "strokes", `sampayojeti` "quarrels", `vuṭṭha` "lived", `pavutta` "cast off", `jāpeti` "confiscates", `pasāda` "brightness", `sati` "memory", `sādhu` "goodness", `sugata` "going well", `kāra` "smith", `karaṇa` "helpful", `dhāraka` "remembering", `ratha` "pleasure".

## Cross-check with the key audit

The rows of this audit were compared with `ipc-key-audit.md` wherever both touch the same form, root or gloss. Two overlaps were aligned:

- `gahetabba` (`class_27/2_kicca.md:35`) and the key's `gahetvā` (`ipc_key/23_class.md:570`): both now say that `gahe` is an irregular base, which the sign `ṇhā` does not produce. The row here (old B51) had been dropped in the DPD round and was restored at confidence 6.
- `bhagavā` and `tathāgata`: the cross-slice C row here now names the key audit's rendering (`the Blessed One`, `ipc_key/24_class.md:209`).

Agreeing without change: `ger` / `abs` and UK / US spelling are owner decisions in both audits; `pāva` is a perfect of `vadati` in both; the prefix is `nī` in `parinibbuta` and `niccheyya` (key) and in the verbs of class 23 (here); `veyaggha` is the derived adjective in both; `samādhiyati` is a passive in both.

## The GOLDEN RULE

Applying approved fixes follows kamma/edits/guide.md (all course-edit rules live there).


## B. Tables, paradigms and lists that disagree with each other or themselves

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| class_23/4_adhi.md:14; class_23/15_pati.md:17 | `\| atta \| self \| ajjhattaṃ \| internally \|` / `\| √rūp \| to form \| patirūpaka \| resembling \|` | An adverb and an adjective in tables whose other rows are all `root \| meaning \| verb` | Move them below the tables as extra examples | 6 |
| class_23/21_nipata.md:61, 80 | `## pura- puro-` / `## tiro- tero-` | The heading names two forms; no example has `puro-` (lines 67–68), and `antarā-` (line 14) has none either | Add examples, or drop the form | 6 |
| class_23/21_nipata.md:101 | `## sat-` | `sat` is the participle stem of `santa` (class_19/2_kamm.md:143), not an adverb (*nipāta*); the page title is "Some Adverbs (nipāta) used as Prefixes" | Move to class 19/20, or widen the title | 6 |
| class_24/6_app.md:50, 51, 52 | `dass**āvito**` / `dass**āvissa**` / `dass**āvini**` | The masculine and neuter columns should match in the oblique cases, but each lists a different set (`-āvito` only nt. abl., `-āvissa` only nt. gen., `-āvini` only masc. loc.); no voc. row (the class 18 tables have `8.voc`) (old B37) | Align the two columns. DPD 2026-11-25: the `ī adj` pattern has the same masc/nt gaps, so the course matches DPD; only the missing voc row remains (masc -ī/-ino, fem -inī/-iniyo, nt -i/-iṃ/-ini) | 8 |
| class_24/2_irreg_pass.md:25, 27 | `\| √ci \| to gather \| (ī)ya \|` / `\| √lu \| to reap \| (i)ya \|` | The same lengthening in two notations; `√su` appears again on lines 51–52 with plain `ya` (old B38) | One notation | 7 |
| class_24/2_irreg_pass.md:93, 94 | `\| √**ph**ar \| to pervade \| pp \| **phu**ṭa \|` / `\| √**bha**r \| to support \| adj \| pa**bhu**ti \|` | Listed under `va \> vu`, but they are `pha > phu` and `bha > bhu` (old B41) | A separate heading, or a note | 6 |
| class_25/5_taddh_2.md:1 | `# *a (dyed with)` | The page that holds all the taddhita suffixes has the first suffix as its H1, so the indexes list the page as `*a (dyed with)` (index.md:121, class_25/index.md:7) (old B44) | Give the page a title; make the suffix an H2 | 9 |
| class_25/1_deriv.md:7 | `These suffixes are called **Derivatives,**` | Derivatives are the resulting words, not the suffixes (line 9 uses the word that way; 4_taddh.md:19 again says "Secondary derivatives are suffixes") (old B45) | Reword | 6 |
| class_24/1_pass.md:53 | `\| √dhar+ \*e \| to carry \| iya \| dh**ā**riya \| dhāriyati[^21] \| is carried \|` | A causative passive in the plain `Root + iya` table, before causative passives are taught (5_caus_pass.md) | Move it, or add a note | 6 |
| class_26/1_having.md:27, 31 | `### ila (having, possessing)` / `kumbh**īla**` | Suffix `ila`, result `īla` (old B48) | A note, or a separate suffix | 7 |
| class_26/1_having.md:45, 66, 80 | `### tana (belonging to) adjectives` / `### tara (comparative adjectives)` / `### tama (superlative adjectives)` | Not possession, but placed under `## Having & Possessing` (old B49) | Their own H2 | 6 |
| class_26/3_state.md:95, 100; class_25/5_taddh_2.md:41, 42 | `\| dvi \| + \*a \| dv**aya** \| two state, duality \|` / `\| ti \| + \*a \| t**aya** \| three state, triad \|` / `dv**aya** \| pair, couple` / `t**aya** \| group of three, triad` | `dvaya` and `taya` are listed under "state of" in class 26 and under "group of, collection" in class 25 | Keep them in one category | 6 |
| class_27/3_kita.md:39, 44 | `\| √dā \| dadā \| **+ māna** \| dada**māna** \|` / `\| √ñā \| jānā \| **+ māna** \| jāna**māna** \|` | The base ends in `ā`, the result has `a`; the shortening is not marked | Bold the changed vowel, or give the bases as `dada`, `jāna` | 6 |
| class_27/2_kicca.md:35 | `\| √gah \| ṇhā \| gahe \| + tabba \| gahe**tabba** \|` | The sign `ṇhā` does not itself give the base `gahe`. DPD has the same data (root sign `ṇhā`, construction `gahe + tabba`), and the key audit corrects `√gah + ṇhā + tvā` to `√gah \> gahe + tvā` (23_class.md:570) (old B51) | Mark `gahe` as an irregular base, as the key does at 23_class.md:802 (`gahe (irreg base)`) | 6 |
| class_28/1_kita_1.md:334, 563, 619 | `## māna` / `## anā` / `## \*aka` | Every other top-18 section has a description and examples. `māna` has no examples; `anā` has no description; `\*aka` has no description (old B56) | Complete to the common pattern | 8 |
| class_28/1_kita_1.md:196, 200 | `a tiny group of **passive present participles**, **nouns** and **adjectives**` / `\| **prp** \| 958 \|` | "Passive present participles" has no row in the count table and no example (old B60) | Add or drop | 6 |
| class_28/1_kita_1.md:587, 593 | `is used to form a large group of **adjectives** and some **masculine agent nouns**` / `\| **fem** \| 3 \|` | The description leaves out the feminine nouns that the count table lists | Add `and a few feminine nouns` | 6 |
| class_28/2_kita_less.md:347; class_18/10_irreg_masc.md:7 | `**+ as mano group masculine nouns**` / `**Declension of manas (mano) (masc & nt[^6])**` | The mano group is "masculine" here and "masc & nt" in class 18 | One statement | 6 |
| class_28/2_kita_less.md:532 | `suffix **tāvī** is used to form **active past participles**` | The only table in the two files without a bold caption line (`**+ tāvī …**`); only three sections of file 2 have a description sentence (164, 221, 525) | Add the caption | 6 |
| class_23/9_ava.md:11; class_27/3_kita.md:101 | `\| √dhu \| to shake \| odhunāti \|` / `\| √tir \| **+ na** \| nitthi**ṇṇa** \|` | Course-wide list of root spellings that differ from DPD; each has its own row in the class slices: `√dhu` (DPD `√dhū`), `√veth` (`√veṭh`), `√bruh` (`√brūh`), `√saṃk` (`√saṅk`), `√sikh` (`√sikkh`), `√bhu` (`√bhū`), `√thamb` (`√thambh`), `√tir` (`√tar`), `√path` (`√puth`), `√pal` (`√palā`), `√ghaṇḍ` (`√ganth`), and `√sajj` in `visaṃsaṭṭha` (`√saj`). DPD has two separate roots for `√khan` / `√khaṇ`, `√saj` / `√sajj`, `√dah` / `√ḍah`, `√kas` / `√kass`, `√cit` / `√citt` and `√vaddh` / `√vaḍḍh`, and it confirms `√his`, `√ghaṭ` (for `ghāteti`), `√nadh`, `√badh`, `√ādā` and the split of `nī` (verbs) and `nir` (negative compounds): those stand | Correct the twelve in one pass. Done 2026-11-25 in classes 22, 23, 27, 28 (√dhū, √veṭh, √brūh, √palā, √saṅk, √sikkh, √bhū, √tar, √thambh, √puth, √ganth); left: `√sajj` in `visaṃsaṭṭha` (class_18/3_as_ta.md, row above at conf 7) | 8 |

## C. Translation and gloss problems

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| class_23/4_adhi.md:10; class_23/5_anu.md:14; class_23/2_aa.md:14; class_23/15_pati.md:13; class_23/9_ava.md:10; class_23/20_mixed_pref.md:10 | `√sī \| to lie down` / `√sī \| to sleep` / `√mant \| to invite` / `√mant \| to counsel` / `√ikkh \| to see` / `√ikkh \| to look` | The same root has different meanings from file to file (also `√vatt` to go on / to proceed, `√gah` to grasp / to take, `√pucch` to ask / to question, `√var` to cover / to obstruct, `√sad` to sink / to sit, `√lok` to look / to see, `√vid` to feel, like / to sense) (old F90) | one root meaning each in all files; the headword lookup does not print root meanings: DPD lookup (roots table) for the wording | 6 |
| class_23/22_dur_su_nir.md:11; class_19/5_dvanda.md:54 | `domanassa \| mental suffering` / `dukkhadomanassaṃ \| pain and stress` | `domanassa` is glossed two ways across classes | One gloss | 6 |
| class_25/2_nouns.md:45 | `māra \| death` | In the agent-noun table ("a person who does the action") (old C46) | `killer; Māra`. DPD 2026-11-25: `māra` = death; Death; death personified (no "killer") | 7 |
| class_25/5_taddh_2.md:19 | `from God Vishnu` | The gloss column gives "from" + the base word; the base is `vasudeva`, and Vishnu is the derivative `vāsudeva` (old C47) | `from Vasudeva; God Vishnu` (DPD: `vāsudeva` "God Vishnu", from `vasudeva`) | 6 |
| class_24/5_caus_pass.md:65; class_20/2_bahub.md:245 | `the destruction of the defilements` / `whose effluents are destroyed` | `āsava` again glossed two ways (see the p01 and p04 rows) | One gloss | 7 |
| class_24/1_pass.md:68 | `\| √tur \| to hurt \| īya \| turīya \| āturīyati \| is hurt \|` | The form is in DPD, with the meaning "becomes sick", not "is hurt" (old H38) | `becomes sick` (DPD: `āturīyati`, pass of `āturati`, "becomes sick; becomes hoarse") | 6 |
| class_26/3_state.md:62 | `brahman state, celibacy` | `brahmañña` is brahmin-hood; celibacy is `brahmacariya` (old C49) | `brahmin state, holy life` (DPD: Brahmanhood; spiritual life; holy life) | 6 |
| class_26/3_state.md:99 | `t**ā**pas**a** \| austere state, ascetic` | `tāpasa` is a person, listed under "state of" (old C50) | regloss as `ascetic` and move it out of the "state" table (DPD: masc, "ascetic; hermit", from `tapas`) | 7 |
| class_26/3_state.md:64; class_23/22_dur_su_nir.md:11 | `d**o**mana**ssa** \| bad mind state, distress` / `domanassa \| mental suffering` | A further gloss of `domanassa` (see the p04 and p06 rows) | One gloss | 6 |
| class_26/4_ind.md:111 | `atta**to** \| as oneself` | In the texts `attato` is "as self" (doctrinal), not "as oneself" | `as self` | 6 |
| class_26/3_state.md:98 | `s**o**rat**a** \| mild state, politeness` | `sorata` is an adjective; the state is `soracca` (old H51) | regloss as `gentle, polite`, or replace the row with `sorata \| + \*ya \| soracca` (DPD: `sorata` adj; the state is `soracca`) | 7 |
| class_28/2_kita_less.md:64, 75 | `\| √i \| to come \| **+ \*ana** \| **ayana** \| way \|` / `\| parā √i \| to go \| + **\*ana** \| par**āyana** \|` | The same root is glossed two ways (file 2: see p10) (old C55) | `to go` throughout | 7 |
| class_28/1_kita_1.md:669, 671, 672 | `\| ni √dhā \| to place \|` / `\| pa ni √dhā \| to support \|` / `\| upa √dhā \| to support \|` | The same root has two glosses in adjacent rows (also line 170 `to support`, 670 `to place`) (old C59) | One gloss | 7 |
| class_28/1_kita_1.md:52, 401 | `\| √budh \| to wake up \| **+ ta** \| bud**dha** \|` / `\| √budh \| to know \| **+ ti** \| bud**dhi** \|` | Root gloss drift inside the file (also `√dis` to see / to point out, lines 403, 553; `√kuṭ` to be crooked / to be bent, 284, 687; `√pu` to purify / to cleanse, 636, 649; `√gaṇ` to add here, to calculate in class_25/2_nouns.md:46) | one gloss per root; root meanings are not in the headword lookup: DPD lookup (roots table) for the wording | 6 |
| class_28/1_kita_1.md:260; class_25/2_nouns.md:45 | `m**ā**r**a** \| Death` / `māra \| death` | The agent noun is glossed `Death` here and `death` in class 25 (see the p07 row) | `Māra; lit. killer` in both | 6 |
| class_28/1_kita_1.md:514; class_16/8_vowel_6.md:35 | `vyākar**aṇa** \| answer` / `grammar *(byākaraṇa)*` | Two glosses of `vyākaraṇa` across classes (both are meanings of the word) | Give both, or cross-reference | 5 |
| class_28/2_kita_less.md:540 | `\| √i \| to come \| **+ tāvī** \| abhisame**tāvī** \| has realised \|` | `√i` is "to go" in file 2 line 75 and in class 23 (file 1: see p09) (old C55) | `to go` | 7 |
| class_28/2_kita_less.md:412 | `m**e**tt**ā** \| lit. friendliness` | Only a "lit." gloss, with no primary meaning (compare `fire; lit. purifier`) (old C60) | `loving-kindness; lit. friendliness`. DPD 2026-11-25: `mettā` = goodwill; friendliness; benevolence (no "loving-kindness") | 7 |
| class_28/1_kita_1.md:724; class_28/2_kita_less.md:279 | `\| √ghaṭ \| to strike, kill \|` / `\| √ghaṭ \| to harm \| **+ \*i** \| nigh**ā**t**i** \| defeat, loss \|` | The same root is glossed two ways in one file (class_22/3_root_groups.md:157 has `kills, slays` for the verb) | one gloss for `√ghaṭ` in the file (DPD confirms the same root, `√ghaṭ` 1, for `ghātetar` and `nighāti`; root meanings are not in the headword lookup) | 6 |
| class_28/2_kita_less.md:43; class_27/2_kicca.md:125 | `dam**ma** \| young bull` / `da**mma** \| to be tamed, tamable` | Two meanings of `damma` with no cross-reference; the bold split also differs | Add `lit. to be tamed` | 5 |
| class_16/3_vowel_1.md:47; class_19/4_tap.md:89; class_16/9_vowel_7.md:64 | `sensual pleasure \| effluent \| effluent of sensual pleasure` / `(destruction **of** the defilements)` / `honey \| extract \| honey liquor` | Course-wide list of words with more than one gloss; each has its own row in the class slices: `āsava` (effluent, defilement, extract), `hirottappa` (three glosses), `domanassa` (four), `senāsana`, `buddha`, `pajjhāyati`, `ruppati`, `eva`, `nu`, `māra`, `vyākaraṇa`, `damma`, and the root meanings of class 23 and class 28 | One fixed gloss per sense, not per word (`āsava` "effluent" vs "extract" in `madhvāsava`; the two senses of `vyākaraṇa`); a short course glossary would hold them | 7 |
| class_21/9_aor.md:45; class_24/5_caus_pass.md:29; class_20/2_bahub.md:257 | `**addressed** the Blessed One in verse` / `in the community of monks by the Buddha”` / `Form is abandoned by the Realised One` | `bhagavā` is "the Blessed One" in class 21 and "the Buddha" in class 24; `tathāgata` is "Realised One" (twice) | One rendering each, the same as in the key: the key audit asks for `the Blessed One` (ipc_key 24_class.md:209) and one rendering of `tathāgata` (19_class.md:324). Checked 2026-11-25: class 21 already has `the Blessed One`; left: class_24/5_caus_pass.md:29 and class_20/2_bahub.md (owner decision) | 7 |


## F. Convention drift

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| class_23/1_prefix.md:25 | `e.g. √raj 3 ya (desire)` | The notation differs from lines 13 and 37 (`√bhā (to shine)`) (old F86) | `√raj (to desire)` | 7 |
| class_23/21_nipata.md:34 | `**in full view, in sight, in view, manifestly, visibly.**` | The only meaning line with a full stop; in files 2–19 only the main meanings are bold, here every line is fully bold (old F88) | Align. Done 2026-11-25: full stop removed; left: which senses to bold | 8 |
| class_23/1_prefix.md:7, 19 | `**1. dhātv’atth’ānuvattaka**` / `**2. dhātv’atthabādhaka**` | Elision apostrophe before `ānuvattaka`, none before `bādhaka` / `visesaka` (correct as sandhi marks, but the three names look unlike) | Accept, or write all three without apostrophes | 5 |
| class_23/21_nipata.md:1 | `# Some Adverbs (nipāta) used as Prefixes` | `used as` is lower case | `Used as`, or accept | 6 |
| class_23/8_abhi.md:9; class_23/2_aa.md:7 | `offers; presents` / `plucks out, uproots` | Synonyms are separated by `;` in some rows and `,` in others (all files 2–20) | One separator | 6 |
| class_23/15_pati.md:14; class_23/19_sam.md:11; class_23/22_dur_su_nir.md:14 | `practices` / `recognizes` / `discolored` | US spellings (UK elsewhere: class_18/2_as_ya.md:64 `analysing`) (old F91) | owner decision | 6 |
| class_23/3_ati.md:3; class_23/18_vi.md:3 | `**beyond**, across, **over**` / `apart, away, without, separately` | Files 2–19 bold the commonest meanings; 18_vi.md (and 7_api.md apart from one word) has no bold | Bold the main meanings of `vi-` | 6 |
| class_24/3_caus.md:3; class_24/2_irreg_pass.md:11, 64 | `Kacc 438, 540.` / `Kacc 502, 493` / `Kacc 487, 478.` | Abbreviated here, and with two numbers; classes 19–22 have `Kaccāyana 414.` (old F95) | owner decision (Kaccāyana citation style) | 8 |
| class_24/2_irreg_pass.md:19; class_24/1_pass.md:58 | `Commentary example` / `These bases mostly exist in participle forms.` | A third wording for "commentary example" (class 17: `(commentary example)`, `comm word`) (old F96) | One wording | 8 |
| class_24/1_pass.md:27; class_24/6_app.md:23, 40 | `## How to form Passive Verbs` / `## How To Construct Active Past Participle` / `## How to Decline Active Past Participle` | Heading case drift (`form`, `To`) (old F97) | One style | 8 |
| class_24/6_app.md:46, 48; class_18/10_irreg_masc.md:11, 13 | `\| nom \|` / `\| instr \|` / `\| 1.nom \|` / `\| 3.inst \|` | The case labels differ between the declension tables (old F98) | One set | 8 |
| class_24/2_irreg_pass.md:5; class_24/4_irreg_caus.md:5 | `\| √jan \| to produce \|` / `\| √jan \| to be born \|` | Root gloss drift (old F101) | one gloss in both files (root meanings are not in the headword lookup: DPD lookup for the wording) | 7 |
| class_25/5_taddh_2.md:48, 54 | `ka**ccāyana**` / `k**accāna**` | The bold split differs (old F102) | One split | 8 |
| class_25/5_taddh_2.md:11, 181, 100, 146 | `from family of Gotama` / `son of ascetic` / `belonging to community` / `belonging to a sect` | Articles are dropped in most glosses and kept in some (old F103) | One style | 6 |
| class_25/2_nouns.md:3, 39 | `1.  **concrete nouns** describe` / `4.  **agent noun** is a person` | Plural and singular mixed; lower-case list items (also lines 15, 26) (old F104) | One form | 7 |
| class_24/1_pass.md:29, 31 | `1\. Root + ya \> Passive Base` / `2\. Root + iya \> Passive Base` | Escaped pseudo-list (also 3_caus.md:21, 31, 45); 7_home_work.md has a real list | One form | 7 |
| class_24/6_app.md:38; class_25/5_taddh_2.md:79 | `has realized` / `traveler` | US spellings (see the p03 and p06 rows) | owner decision | 6 |
| class_24/6_app.md:60; class_24/5_caus_pass.md:51 | `[SN3.13](https://s.dhamma.gift/sn/sn3/index.html#sn3.13) doṇapākasuttaṃ` / `([AN3.36](https://s.dhamma.gift/an/an3/index.html#an3.36) devadūtasuttaṃ)` | The reference stands before the text and without brackets in 6_app.md | One form | 7 |
| class_25/5_taddh_2.md:234 | `## tā (multitude of, collection of) feminine nouns` | The only suffix heading with extra words after the bracket | `## tā (multitude of, collection of)` | 6 |
| class_26/1_having.md:3, 5; class_25/4_taddh.md:29 | `(atthyattha)` / `(atthyatthataddhita)` / `atthy’attha` | Apostrophe drift (old F108) | One form. Checked 2026-11-25: class 26 already has the DPD headword `atthyattha`; left: class_25/4_taddh.md:29 `atthy’attha` | 7 |
| class_26/3_state.md:3; class_26/1_having.md:34 | `## tā (state of) abstract feminine nouns` / `### ī (having, possessing) agent nouns` | Headings with a word class after the bracket in classes 26 (all of 3_state.md, 4_ind.md) and 25 (one); the other suffix headings stop at the bracket | One pattern | 6 |
| class_26/4_ind.md:7, 8; class_26/2_numer.md:40 | `many 100’s of times` / `6 times` / `consisting of two` | Numbers as digits in 4_ind.md, as words in 2_numer.md | One style | 6 |
| class_27/2_kicca.md:21, 22 | `ka**ttabba**` / `k**ātabba**` | The bold starts at the changed consonant in one row and at the vowel in the next | One split | 7 |
| class_28/1_kita_1.md:38, 80 | `suffix **ta** is the most common kita suffix.` / `suffix **a** is used to form a large group` | File 1 gives each suffix a description sentence; file 2 has the same POS table for each suffix (since #7) but a description for three suffixes only, and has no intro paragraph (old F119) | Accept as design, or level up | 6 |
| class_28/1_kita_1.md:216, 217, 168 | `great, large, big` / `big; huge; large` / `heaven; lit. satisfied` | The gloss separators mix `,` and `;` (file 2: see p10) (old F121) | Uniform | 6 |
| class_28/1_kita_1.md:52, 364; class_27/3_kita.md:59 | `bud**dha**` / `jiṇ**ṇa**` / `ka**ṭṭha**` | Class 28 bolds only the second half of an assimilated cluster throughout (suffix part); class 27 bolds the whole cluster (see the p08 row on 3_kita.md:64) | One convention for both classes | 6 |
| class_28/2_kita_less.md:522 | `\| √dar \| to split \| + \*u \| d**ā**r**u** \| m \| wood, timber \|` | The only table with a sixth (POS) column; it has `m` where the count tables have `masc` (old F116) | Split into two five-column tables, or `masc` | 8 |
| class_28/1_kita_1.md:713; class_28/2_kita_less.md:171 | `\| **total** \| **94** \|` / `suffix **ikā** is used to form feminine nouns and feminine agent nouns` | File 2 has the POS table per suffix (since #7) but a description for three suffixes only; no intro paragraph (file 1: see p09) (old F119) | Accept as design, or level up | 6 |
| class_28/2_kita_less.md:178, 321 | `fly (smearer)` / `bank; shore` | A literal meaning in brackets (elsewhere `; lit. …`); `;` beside `,` as gloss separator (file 1: see p09) (old F121) | Uniform | 6 |
| class_28/2_kita_less.md:540; class_24/6_app.md:38 | `has realised` / `has realized` | The same gloss of `abhisametāvī` in UK and US spelling (also line 98 `memorizer`) | owner decision | 7 |
| class_28/3_home_work.md:15; class_16/13_home_work.md:9 | `## How to progress with Pāli from here` / `## How to do the Homeless work` | Sentence-case headings beside `## Extra Reading` | Title Case | 6 |
| class_16/3_vowel_1.md:27; class_21/4_pres.md:3; class_24/3_caus.md:3 | `In Kaccāyana this is called (12) **sarā sare lopaṃ**` / `Kaccāyana 414. vattamānā paccuppanne.` / `Kacc 438, 540.` | Kaccāyana is cited three ways across the course: `In Kaccāyana this is called (n)` 23 times (classes 16–17), `Kaccāyana n.` 13 times (classes 19–22, in italic, bold and plain variants), `Kacc n, n.` 3 times (class 24). Classes 18, 23, 25–28 cite no sutta | owner decision (Kaccāyana citation style) | 8 |
| class_24/3_caus.md:53; class_18/1_phonetic.md:47 | `\| abs \| **bhāve**tvā \| having developed \|` / `(ger. descending)` | The `-tvā` / `-ya` form has two names across the course: `ger.` 11 times (class 18: 10, class 17: 1) and `gerund` 4 times; `abs.` twice (classes 17, 18), `abs` once (class 24), `absolutive` once (class 18) | owner decision (one term) | 8 |
| class_17/3_cons_1.md:21; class_24/2_irreg_pass.md:81; class_28/1_kita_1.md:45 | `masc. impurity` / `\| f \| **vu**ddhi \|` / `\| **masc** \| 77 \|` | Gender labels across the course: `masc.` 16 and `m.` 11, `fem.` 8 and `f.` 13 (class 17), bare `m` / `f` / `nt` (class 24), `masc` / `fem` / `nt` (class 28), `m.n.s` (class 16 homework) | One set of abbreviations | 7 |
| class_20/2_bahub.md:135; class_25/5_taddh_2.md:79; class_27/3_kita.md:78; class_17/8_nig_1.md:35 | `(a traveller)` / `traveler` / `trained, practised` / `often practiced in this way` | UK and US spellings side by side. US: `practiced` (2), `practices` (verb), `recognize(s)` (5), `analyze`, `discolored`, `traveler`, `realized`, `memorizer`. UK: `practised` (4), `recognise`, `analysing`, `traveller` (2), `realised`, `criticises`, `organised`, `honour`, `flavour`, `skilful` | owner decision (UK or US) | 8 |
| class_16/1_sandhi.md:13; class_21/2_voices.md:85; class_25/3_anub.md:15 | `**euphonic combination** — sounds merging` / `reflexive meaning - sometimes` / `Please note - when` | Sentence dashes are `—` in classes 16–18 (60 with the index titles), ` - ` in 37 places (classes 16–25) and `–` in 27 (classes 20, 21, 23) | One dash for each use | 7 |
| class_23/23_home_work.md:24; class_24/7_home_work.md:19; class_16/13_home_work.md:40 | `Verbal Prefixes 514 - 522 (p118-122)` / `Passive Voice (481-490) / Causative Verbs (491-497)` / `Vowel Sandhi p6-12` | The Extra Reading tables give references seven ways (page, paragraph, chapter; `p6-12`, `p12 - 14`, `(para 405 - 438)`, `(481-490)`, `Chapter 12`); the Perniola and Māgadhabhāsā rows stop after classes 22 and 18 | One reference style; state page or paragraph | 6 |

## H. Data to re-verify (forms, references, counts)

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| class_23/22_dur_su_nir.md:3 | `**dur-** **su- nir-** as well as **sa- kā- kad- ku-** are not used with verbs` | `dur` and `su` are in the list of 20 upasagga (1_prefix.md:51); for `nir` the statement agrees with DPD (verbs take `nī`); split bold (old H36) | verify the statement | 6 |
| class_24/1_pass.md:79 | `\| pp \| vi**mucc**ita \| freed \|` | The usual pp is `vimutta` (old H37) | `vi**mutt**a` (DPD: pp of `vimuccati`; `vimuccita` is not in DPD) | 7 |
| class_25/3_anub.md:21 | `there is an aspirate consonant, e.g. ka**th**ā + \*ika \> ka**th**ika` | The rule is doubtful (`ratha > rathika` fits; `magadha > māgadha` has `dh` later in the word and still lengthens) (old H42) | verify the rule | 5 |
| class_25/5_taddh_2.md:94 | `v**e**nay**ika** \| vinaya student` | In the suttas `venayika` is "one who leads astray" (old H43) | `expert in Vinaya` (DPD sense 6); the other DPD senses are "annihilationist", "destroyer of tradition", "who should be taught a lesson" | 6 |
| class_24/6_app.md:62 | `doṇapākaṃ sudaṃ bhuñjati.` | Editions differ here (`doṇapākakuraṃ bhuñjati`); not checked against SN 3.13 | verify | 4 |
| class_27/2_kicca.md:68, 76, 85, 93, 101, 110 | `## \*anīya (ptp) \~17` / `## anīya (ptp) \~73` / `## \*aniya (ptp) \~3` / `## aniya (ptp) \~25` / `## aṇīya (ptp) \~28` / `## aṇiya (ptp) \~2` | Unexplained numbers in the headings (frequency counts?) (old H45) | Explain or remove | 7 |
| class_28/1_kita_1.md:32 | `**ta a ita nta \*a ana māna na ti aka ī aṇa ā anā \*ī \*aka i tar ya \*ana itar u ma ikā iya āna ra \*i tha \*aṇa as ū ika \*ā \*ikā \*anā ara yā ala \*u tāvī tta \*tta tī \*ta**` | The bold marks the 45 suffixes covered in the two files (18 + 27); it matches the headings and their order. The meaning of the bold, and of `\*`, is not stated in this class (old H55) | Add one line of explanation, or point to class_25/3_anub.md | 7 |
| class_28/3_home_work.md:13 | `\| Duroiselle \| Primary Derivatives (574-578) \|` | The paragraph range is not confirmed against Duroiselle (the same range is given in class_27/4_home_work.md:14) (old H54) | verify | 5 |
| class_16/10_vowel_8.md:15; class_19/5_dvanda.md:5 | `(35) **ya va ma da na ta ra lā c’āgamā**` / `Kaccāyana 329. nāmānaṃ samuccayo dvando.` | All Kaccāyana numbers and wordings in the course (12–22, 25–35, 37–40, 319, 324–329, 414–419, 421–430, 438, 487, 502) agree with the reader's memory except `asarūpo` (p01) and possibly `niggahitaṃ` (p02); none was checked against an edition | verify against a Kaccāyana edition | 6 |

## I. Further details on the material under review

| Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- |
| class_23/22_dur_su_nir.md:43 | `\| √van \| to desire \| nibbana \| without craving \|` | Short `nibbana` (adjective) is easily read as a typo for `nibbāna` | form confirmed by DPD (`nibbana` adj, `nir + √van + a`); add `(adj.)` so that it is not read as a typo for `nibbāna` | 5 |
| class_23/13_nii.md:16; class_23/20_mixed_pref.md:10; class_23/22_dur_su_nir.md:14 | `\| √yā \| to go \| nīyati \| departs, leaves \|` / `\| anu + pa \| √ikkh \| to look \| anupekkhati \| inspects \|` / `\| √var \| to cover \| dubbaṇṇa \|` | The old audit called these three wrong; DPD supports the text in all three (Phase 0), so they are dropped | None | 9 |
| class_24/2_irreg_pass.md:11; class_21/10_sum.md:5 | `Kacc 502, 493` / `423, 426.` | The double numbers look like Kaccāyana + Rūpasiddhi numbers (class_17/10_nig_3.md:9 names Rūpasiddhi once). If so, the p05 row on 10_sum.md is only a labelling problem | Name the second source once | 5 |
| class_25/5_taddh_2.md:13; class_20/4_change_comp.md:15 | `\| jambu + nadī \| + \*a \| jamb**o**nad**a** \|` / `\| nadī \| river \| nada \| jambonada \|` | `jambonada` is explained as a taddhita in class 25 and as a change of `nadī` in compounds in class 20; both can stand, but neither refers to the other | Cross-reference | 5 |
| class_24/4_irreg_caus.md:22; class_25/5_taddh_2.md:62 | `\| √nas \| to be lost \| \*e \| nessa \| nessati \| will destroy \|` / `\| apihā \| + ālu \| apih**ālu** \| not full of envy \|` | The old audit called these two wrong; DPD supports the text (Phase 0), so they are dropped | None | 9 |
| class_26/1_having.md:95; class_27/2_kicca.md:108 | `\| sati \| + mant \| satī**mant** \| mindful \|` / `\| √raj \| + aṇīya \| sār**aṇīya** \| to be desired \|` | The old audit called these two wrong; DPD supports the text (Phase 0), so they are dropped | None | 9 |
| class_28/1_kita_1.md:670; class_16/1_sandhi.md:3 | `\| saṃ √dhā \| to place \| **+ i** \| sandh**i** \| sandhi; conjunction \|` / `saṃ + √dhā + i \> sandhi` | The two places agree; noted as a consistency check that passed | None | 9 |
| class_28/3_home_work.md:21 | `[feedback form](https://docs.google.com/forms/d/e/1FAIpQLSeCZ01pgGSYZDO7c1p7L5ciQfg1gEPIEx1g0RgPaCxSY_fQcg/viewform)` | Google Forms link: not checked by script (skipped in links-status.tsv) | Open it once by hand | 5 |
| class_17/5_cons_3.md:23; class_20/2_bahub.md:77; class_21/2_voices.md:73 | `([SNP43](https://s.dhamma.gift/kn/snp/index.html#snp4.5))` / `([TH261](https://s.dhamma.gift/kn/thag/index.html#thag18.1))` / `[DHP131](https://s.dhamma.gift/kn/dhp/index.html#dhp129)` | The labels use running numbers (`SNP43`, `TH261`, verse `DHP131`) and the anchors chapter numbers; this follows the link rules in `kamma/tech.md` and all 37 links pass `check_sutta_links.py`. A reader cannot tell from `SNP43` that Snp 4.5 is meant | None, or labels like `Snp 4.5` | 5 |
| index.md:135; class_28/index.md:5 | `- [Less Frequent kita](class_28/2_kita_less.md)` / `- [Homeless work](3_home_work.md)` | The root index leaves out the homework page of all 13 classes, so that is by design; the one page missing by mistake is `class_21/1_review_verbs.md` (p01) | None for the homework pages | 7 |
| class_16/12_vowel_ref_table.md:6 | `a\<i` | mech_checks reports "RAW HTML" on lines 6, 7, 10, 13, 14 of this file; these are escaped `\<` arrows, not HTML (false positive) | None | 9 |
| class_16/7_vowel_5.md:67; class_17/1_alphabet_analys.md:51 | `udak**o**mi[^1]` / `Nasals[^3] / (*nāsika*)` | Footnote ids run across the whole course (1–23, 23 references and 23 definitions, checked with `--folder-footnotes`), so a file that starts at `[^3]` is by design | None | 9 |
| everywhere in docs/ | every pali sentences | some time not very consistent in turms of apostrophy symbol | For consistency in every pali sentences in the course we do not use curved appostrophy `’`, we are using simple one `'`. | 10 |
| everywhere in bpc/ and ipc/ | every time when we have a refference to count some words in DPD we mention year in footnote | | make only one footnote at the first occurance and make it clear that the year relevant for each startstic from DPD, one footnote for bpc/ and one footnote for ipc/ | 10 |

## Mechanical detail

Counts from `mech_checks.py docs/ipc --folder-footnotes`, the link checks and the DPD run. Items that are also rows in the tables above are marked.

### M1. Tables

- 3 694 table rows. 2 column mismatches: `class_18/11_ex.md:11` and `:24` (1 cell where the table has 4). Rows above.

### M2. Index link text vs page H1

No difference: every index link text equals its page H1.

### M3. Footnotes

- 23 references, 23 definitions, numbered across the whole folder (ids 1–23). No reference without a definition and no definition without a reference. A file that starts at `[^3]` is therefore by design.

### M4. Stray characters, headings, whitespace

- "RAW HTML" is reported on lines 6, 7, 10, 13 and 14 of `class_16/12_vowel_ref_table.md`. These are escaped `\<` and `\>` arrows, not HTML: false positives (row in I).
- No final newline: `class_20/6_ex.md` (row in E).
- Lines with a double space: 165.
- No tab, NBSP, zero-width, Cyrillic or non-NFC character, no heading-level defect and no odd `**` count was reported.

### M5. Links

- 44 external link occurrences, 39 unique. 37 are on `s.dhamma.gift` (23 pages); all pass `check_sutta_links.py`.
- `https://sasanarakkha.github.io/study-tools/pali-class/pali-class-adv.html` (`class_28/3_home_work.md:17`) returns 404. Row in G.
- The Google Form link in `class_28/3_home_work.md:21` was skipped.

### M6. DPD run

- 436 lemmas looked up in one run; output in 837 lines.
- 18 are not DPD headwords: `ajjaṇhe`, `ajjhabhāsatha`, `antaṭṭha`, `āpo`, `bhuvādigaṇa`, `daṇḍapāṇi`, `duppativijjha`, `iddhika`, `jānipati`, `kāmāni`, `koti`, `mātāpitu`, `nvajja`, `samādhīyati`, `sañchavi`, `thāma`, `tiṭṭhāti`, `vimuccita`. Most are inflected forms or the variant that was being compared with a headword; those that are course spellings (`bhuvādigaṇa`, `duppativijjha`, `koti`, `tiṭṭhāti`, `vimuccita`, `nvajja`, `jānipatī`, `antaṭṭha`) have rows.

### M7. Convention counts (re-measured 2026-11-29)

| Item | Total | Where |
| --- | --- | --- |
| `ṁ` | 5 | class 16 |
| straight `'` | 1 | class 20 |
| curly `’` | 110 | classes 16–26 |
| straight `"` | 0 | none |
| curly `“”` | 206 | all classes and the index |
| ` / ` | 145 | 120 inside a table cell (a line break in a stacked cell), in every class but 16 and 26, and the index; the rest is prose punctuation |
| `{:` | 0 | none |
| `...` / `…` | 0 / 20 | `…` classes 16, 20, 21, 24, 25 |
| ` - ` / `–` / `—` | 13 / 51 / 64 | ` - ` classes 16, 18–20, 23, 25; `–` classes 17, 20–23; `—` classes 16–18, 20 and the index |
| `Pāli` / `Pāḷi` | 54 / 1 | `Pāḷi` once, class 18 |
| `\>` | 532 | classes 16–27; no `→` |
| `lit.` / `lit:` | 41 / 0 | |

The Kaccāyana citation styles, the `ger.` / `abs.` terms, the gender abbreviations and the UK / US spellings are counted in the F rows of the cross slice.

### M8. Conventions of class 28 (carried from the old audit)

- Five-column tables with an empty header row: root, root gloss, `**+ suffix**`, result, gloss. Prefixes stand before the root without `+` (`pati ud √pad`).
- Strengthening suffixes carry an escaped asterisk (`\*a`, `\*ana`, `\*ī`); the asterisk is not explained in this class.
- In the result the suffix and any changed root vowel are bold (`bh**e**d**a**`).
- No Kaccāyana citations, sutta links or footnotes in class 28.
