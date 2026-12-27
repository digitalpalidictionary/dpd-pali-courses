# Pilot errors — Phase 3 evaluation (Opus 5.5, 2026-12-07)

Every pilot page was read against its image (`temp/npc3/img/leafNNN.jpg`; cover and preface page 1 from the PDF render). Doubtful spots were cropped and zoomed, and checked in the PDF render (`temp/npc3/pdf/`) where the processed scan was not enough. Bold was checked only in the PDF render: the processed scans are thresholded and make all text look heavy.

Columns: `file | book | transcription | kind`. All of these errors had passed the resolver step.

## Errors the checks missed

| file | book | transcription | kind |
|---|---|---|---|
| f05 | sing. ends with *ā* | sing. ends with ā | italic missing |
| f05 | Conjugation of KarA (roman, small-cap A) | *KarA* | italic added |
| f06 | header PAGE printed once, above the first entries only | invented `Page` header rows for Ch. II, III, IV | invented text (table header) |
| f07 | (no header printed) | invented `Page` header rows for Ch. V, VI, VII, VIII; case differs from f05 `PAGE` | invented text (table header) |
| f07 | Some antithetics | Some antithethics | word (invented typo) |
| p001 | paradigm forms Sā … Sānesu and "1. Declension of" in **bold** | no bold | bold missing |
| p002 | no SINGULAR/PLURAL above table 4 | `Singular \| Plural` header | invented text (table header) |
| p002 | paradigm forms in **bold** | no bold | bold missing |
| p003 | no SINGULAR/PLURAL above tables 5, 6 | `Singular \| Plural` headers | invented text (table header) |
| p003 | paradigm forms in **bold** | no bold | bold missing |
| p004 | no SINGULAR/PLURAL above table 8 | `Singular \| Plural` header | invented text (table header) |
| p004 | 9. Conjugation of *Kar*A (small-cap A) | *Kara* | small cap lost (cf. f05/f06 `KarA`) |
| p004 | paradigm forms in **bold** | no bold | bold missing |
| p005 | no SINGULAR/PLURAL above 4 of the 5 tables | `Singular \| Plural` headers | invented text (table header) |
| p005 | paradigm forms in **bold** | no bold | bold missing |
| p006 | no SINGULAR/PLURAL above 4 of the 5 tables | `Singular \| Plural` headers | invented text (table header) |
| p007 | no SINGULAR/PLURAL above 2 of the 3 tables | `Singular \| Plural` headers | invented text (table header) |
| p007 | *V.V.* 51 | *V. V.* 51 | spacing changed |
| p007 | paradigm forms in **bold** | no bold | bold missing |
| p008 | tam eva khīlaŋ | tam eva khilaŋ | diacritic missing |
| p008 | *pabbatamuddhani*-ṭ-ṭhito | *pabbatamuddhani-ṭ-ṭhito* | italic extent |
| p009 | vatṭatī (dot under the second t only) | vattatī | diacritic missing |
| p012 | forms *san* and *sabbhi*; forms *san*, *sāni* (plain n, twice) | *saŋ* (twice) | word "corrected" |
| p012 | paradigm forms in **bold** | no bold | bold missing |
| p013 | paradigm forms in **bold** | no bold | bold missing |
| p014 | paradigm forms in **bold** | no bold | bold missing |

p006 is set in a lighter, reset typeface: its forms are not bold, so no bold error there.

## Pages checked

| file | errors | notes |
|---|---|---|
| f01 | 0 | cover; library stickers omitted (correct) |
| f02 | 0 | |
| f03 | 0 | |
| f04 | 0 | the book prints **20th November, 1950**; spec and prompt said 1956 (fixed) |
| f05 | 2 | |
| f06 | 1 | |
| f07 | 2 | |
| f08 | 0 | bold subtitle correct |
| p001 | 1 | |
| p002 | 2 | "Attạ": the dot under the final a is a print blemish, "Atta" is right |
| p003 | 2 | |
| p004 | 3 | |
| p005 | 2 | |
| p006 | 1 | |
| p007 | 3 | |
| p008 | 2 | |
| p009 | 1 | |
| p010 | 0 | book numbering 4 → 6 kept (correct) |
| p011 | 0 | |
| p012 | 2 | "sạmhi": the book's dot sits under the a, not the m. Transcribed `saṃhi`. Left as a doubtful item for the human review, not counted |
| p013 | 1 | |
| p014 | 1 | the only agent that used empty table headers (correct) |

**Total: 26 errors on 22 pages = 1.18 per page.** An error = one kind of mistake on one page; a repeated mistake on the same page counts once.

## Systematic errors (3 or more pages)

1. **Bold missing** on 9 pages (p001–p005, p007, p012–p014). Cause: the processed scans are thresholded and make all text look bold, so the transcribers marked none. Only the PDF render shows true weight.
2. **Invented table headers** on 8 pages (f06, f07, p002–p007). Markdown requires a header row; most agents filled it with `Singular | Plural` or `Page` where the book prints none.
3. **Pāli words "corrected" or diacritics dropped** on 4 pages (f07, p008, p009, p012): antithethics, khilaŋ, vattatī, saŋ.

## Resolver failure

The automatic checks *did* flag three of the word errors. The resolvers dismissed all three (`resolved.tsv`):
- `f07 | antithetics | antithethics | OCR corrected the book typo; book prints antithethics`: false; the book prints "antithetics", as the OCR read it.
- `p008 | khilaŋ | khilaŋ | OCR noise (page matches book)`: false; the book prints khīlaŋ.
- `p009 | vattatī | vattatī | OCR noise`: false; the book prints vatṭatī.

So the checks work and the resolver step is the weak link. With 1,372 mostly-noise flags, the resolvers confirmed the transcription by default (0 fixes out of 1,370 rows except f06).

## Convention gaps (inconsistent across agents, not counted as errors)

- Small caps: `PAGE` (f05) vs `Page` (f06); `Singular` vs printed SINGULAR; `Prest.`/`Imper.` vs PREST./IMPER.
- Headings: `#`, `##`, `###` or plain text for the same kind of line (p002 plain, p003 `##` for numbered items, p009 `#` vs p007 `##` for Glossary/Examples).
- Quotes: curly `“ ”` (p007) vs straight `"` (p008–p013); apostrophes `’` vs `'`.
- Space before `;` `:` `?` kept on some pages, removed on others.
- Verse lines: hard line breaks (p007, p008) vs separate paragraphs (p013).

## Review-pack defect found

`pack` renders the page Markdown with Python-Markdown, which renumbers ordered lists from 1. So the book's item numbers are wrong in the review pack (p010 "4, 6" shows as 1, 2; p011 "15 … 22, 9" shows as 1 … 9). The reviewer would see false numbering differences. The page files themselves are right.

## Prototype measure of a tighter `ocr` check (scratchpad estimate, not the final checker)

Keep an `ocr` flag only when a transcription word in a `replace` block has a near-miss OCR word (`difflib` ratio ≥ 0.6) that differs from it, and drop one-sided OCR garbage. On the pilot this keeps about 396 of 1,176 `ocr` flags and still catches antithethics, khilaŋ and vattatī. At ≥ 0.75 it keeps about 281 but loses vattatī.

Decision: REVISED

Reasons:
- 1.18 missed errors per page, above the pass limit of 1.0.
- Three systematic errors (bold, invented headers, "corrected" Pāli), each on 4 or more pages.
- The resolvers rubber-stamp flags, including the ones that pointed at real errors.

Changes made in this phase:
- `transcribe_prompt.md`: bold must be judged on the PDF render; tables never get invented header text (empty header row when none is printed); fixed conventions for small caps, headings, quotes, punctuation spacing and verse lines; a per-word diacritic check by zooming; a final self-check list; the preface date corrected to 1950.
- `resolve_prompt.md`: the resolver must crop and zoom each flagged word before deciding; when the OCR and the page differ, the OCR reading wins unless the zoomed image clearly shows otherwise; "OCR noise" is allowed only for OCR garbage; the reason must say what the zoomed image shows.
- `spec.md`: preface date 1950.

Still to do (owned by other tiers, see `plan.md` Phase 3b): the `report` near-miss filter and the `pack` numbering fix (Fast), then the pilot redo (Claude) and a second evaluation (Pro).

---

# Second evaluation — pilot redo (Opus 5.5, 2026-12-07)

Every redone page (`sources/npc3/pages/`, 22 files) was read in full against its processed scan and, for bold, against the PDF render (`temp/npc3/pdf/`). Doubtful weights were cropped and zoomed in the PDF render. The first-evaluation table above was used as a checklist.

## Checklist from the first evaluation

| first-round error | now |
|---|---|
| f05 *ā* italic missing | **still wrong** (`ends with ā`) |
| f05 KarA roman | fixed |
| f06, f07, p002–p007 invented table headers | fixed (empty header rows; SINGULAR/PLURAL only where printed) |
| f07 antithetics | fixed |
| p001 bold missing | **still wrong** (no bold on the page) |
| p002–p005, p007, p012–p014 bold missing | fixed (forms are bold) |
| p004 *Kar*A small cap | fixed (`*KarA*`; italic extent over the small-cap A, not counted) |
| p007 *V.V.* spacing | fixed |
| p008 khīlaŋ | fixed |
| p008 *pabbatamuddhani*-ṭ-ṭhito italic extent | fixed |
| p009 vatṭatī | fixed |
| p012 *san* (twice) | fixed |

## Errors the checks missed

| file | book | transcription | kind |
|---|---|---|---|
| f02 | labour in tracing **the** passages | labour in tracing passages | word missing |
| f05 | sing. ends with *ā* | sing. ends with ā | italic missing (repeat from round 1) |
| f05 | **CHAPTER I** (bold, as f07's CHAPTER V–VIII) | `## CHAPTER I` | bold missing |
| f06 | **CHAPTER II**, **III**, **IV** | `## CHAPTER II` etc. | bold missing |
| p001 | paradigm forms, "1. Declension of", *sā*, *mā* … in bold | no bold anywhere | bold missing (repeat from round 1) |
| p002 | **2.** Some masculine nouns …; **4. Declension of** *Brahma* (= the Creator). | `2.` plain; whole item-4 heading bold | bold extent |
| p003 | **5. Declension of** *Yuva* (= a youth).; same for item 6 (= friend). | whole headings bold | bold extent |
| p004 | **7. Declension of** *Addha* (= time or path).; (Conjugational sign of which is O).; *Active forms only are given here.* (regular) | all bold | bold extent |
| p014 | **14. Conjugation of** *hū* (= to be).; person labels **3rd 2nd 1st** bold | `(= to be).` bold; labels plain | bold extent |

Not counted (judgement calls the image cannot settle): bold item numbers in the examples and glossary (p007–p010 bold, p011 plain; the PDF render shows the digits slightly heavier than the text); italic full stop after *The New Pali Course.* (f03); a dot under the final a of "Atta" (p002, print blemish, as round 1).

## Pages checked

| file | errors | notes |
|---|---|---|
| f01 | 0 | |
| f02 | 1 | no OCR leaf, so no `ocr` check could catch the missing word |
| f03 | 0 | |
| f04 | 0 | |
| f05 | 2 | |
| f06 | 1 | |
| f07 | 0 | `## **CHAPTER V**` etc. correct |
| f08 | 0 | |
| p001 | 1 | |
| p002 | 1 | |
| p003 | 1 | |
| p004 | 1 | |
| p005 | 0 | |
| p006 | 0 | lighter typeface, no bold (correct) |
| p007 | 0 | |
| p008 | 0 | all diacritics correct, incl. bṛahmāno, daḷhe, ekapiṇḍitaŋ |
| p009 | 0 | |
| p010 | 0 | |
| p011 | 0 | |
| p012 | 0 | heading bold extent correct here; "sạmhi" written `samhi`, still a doubtful item for the human review; it was never flagged and is not in `open_flags.tsv` (the file does not exist) |
| p013 | 0 | |
| p014 | 1 | |

**Total: 10 errors on 22 pages = 0.45 per page** (round 1: 26 = 1.18). Same counting rule as round 1. Word and diacritic errors: 1 (f02). Everything else is bold or italic.

## Systematic errors (3 or more pages)

1. **Bold extent in numbered item headings** on 4 pages (p002, p003, p004, p014). The book sets the number and "Declension of / Conjugation of" in bold, the Pāli word in italic, and the "(= gloss)." in regular weight. Two transcribers bolded the whole line: the p002–p004 batch and the p014 batch (assuming the handoff's batches of 3 in `pages.tsv` order). The p011–p013 batch got it right on p012. The prompt says "numbered item headings … are often bold" but not where the bold stops.

Near-systematic: bold missing on CHAPTER lines of the table of contents (f05, f06: 2 pages, same batch).

## Resolvers

No resolver missed a flagged error this round: none of the 10 errors was flagged. The missing word is on a page without OCR (f02), and the checks cannot see bold or italic. So the resolver step neither helped nor failed here.

Decision: FAIL TWICE

Reasons:
- The error rate passes clearly (0.45 per page against a limit of 1.0), and the round-1 word and diacritic errors are all gone.
- But one systematic error remains: bold extent in item headings, on 4 pages. The plan's pass rule requires no systematic error, so the result is not PASS. The plan allows one redo only, so it stops here for the owner.
- No page file was changed (fixes are made only on PASS).

Recommendation for the owner: accept the pilot with one prompt note instead of a third redo. In `transcribe_prompt.md` → Bold and italic, add: "In a numbered item heading only the number and the English words before the Pāli word are bold, e.g. `**4. Declension of** *Brahma* (= the Creator).`; check the gloss in brackets separately. In the table of contents, CHAPTER lines are bold." Then fix the 10 logged errors and go on to Phase 4. Every remaining error is formatting the human reviewer can see side by side, apart from f02's missing "the", which only a full read catches.

## After the second evaluation

Owner decision (2026-12-07): accept the pilot with the recommendation. `transcribe_prompt.md` got the bold-extent note (plan 3b.6), and the 10 errors above were fixed in the page files (plan 3b.7). Zooms showed two glosses really are bold, "(= a male)." (p002) and "(= the top, the head)." (p004); they are written as separate bold spans. p012 `samhi` is now in `sources/npc3/open_flags.tsv` for the human review.

## Final spot check (Phase 6.1, Opus 5.5, 2026-12-07)

Partial run (scope change: first half, 157 pages). Pages drawn at random from printed pp. 15–92 (pp. 1–92 minus the pilot), `random.Random(20261207).sample(range(15,93),5)` → p028, p033, p034, p054, p057. That gave 7 errors (over the limit of 5), so 5 more were drawn with `random.Random(20261208)` from the rest → p019, p039, p066, p085, p088. Each page was read in full against its processed scan; doubtful letters were zoomed; bold was judged in the PDF render (zoomed for p034 and p066). Bold on pages set in uniformly heavy type (p028, p033, p057) is not counted, as in the pilot. Every error below is fixed in its page file.

| file | book | transcription | kind |
|---|---|---|---|
| p028 | short rule before item 25 | missing | printed rule missing |
| p033 | (*a*), (*b*) labels italic (6) | roman | italic missing |
| p034 | (*a*), (*b*), (*c*) labels italic (8) | roman | italic missing |
| p034 | short rule before item 27 | missing | printed rule missing |
| p034 | **27. Declension of the neuter noun** *Kamma* (= action …) | no bold | bold missing (heading) |
| p034 | paradigm forms in **bold** | no bold | bold missing (paradigm) |
| p039 | *Theg. v.* 468 (number roman) | *Theg. v. 468.* | italic extent |
| p039 | *J.V.* 60 (number roman) | *J.V. 60.* | italic extent |
| p039 | short rule before "Glossary. Group 5" | missing | printed rule missing |
| p054 | short rule before "Glossary. Group 7" | missing | printed rule missing |
| p066 | short rule before item 48 | missing | printed rule missing |
| p066 | short rule before item 49 | missing | printed rule missing |
| p085 | (*a*), (*b*) labels italic (5) | roman | italic missing |

| file | errors | note |
|---|---|---|
| p019 | 0 | |
| p028 | 1 | |
| p033 | 1 | |
| p034 | 4 | |
| p039 | 3 | |
| p054 | 1 | |
| p057 | 0 | uniformly heavy page; bold not judged |
| p066 | 2 | `Tiṭṭheyyātha`: the book's dot sits above the T (displaced), kept plain, as the resolver did for `Thassāmi` |
| p085 | 1 | |
| p088 | 0 | |

**Total: 13 errors on 10 pages = 1.3 per page. Without printed rules: 7 = 0.7 per page.** No word, spelling or diacritic error on any of the 10 pages.

### Error pattern (reported to the owner)

1. **Printed rules missing on the early pages (6 of 13).** The `---` line for a short printed rule is not in the spec's rules or in `transcribe_prompt.md`; it was an agent-prompt extra added during wave 2. So p001–p071 have no rules at all (apart from the 5 pages fixed here), while later pages have them. A grep finds 18 more section starts (Glossary/Examples) in p001–p071 with no rule, plus an unknown number before numbered items. `HOW-TO-REVIEW` does not mention rules, so the human review may not catch them.
2. **Roman `(a)`/`(b)` labels (3 pages).** The book sets the letter in italic on every page seen. Most files write `(*a*)` or `*(a)*`; after these fixes, 6 files still have roman labels: p084 (7), p105 (2), p106 (2), p129 (10), p130 (4), p131 (3) — 28 labels.
3. Bold on paradigm pages remains the weakest point (p034), as in the pilot.

Not systematic: italic extent in references (p039 only).

Decision for the owner: whether to (a) add the missing rules to p001–p071 in one image-checked pass and italicise the 28 remaining labels, before upload; or (b) upload as is and add "short printed lines between sections" to the reviewer's compare list.

## Final spot check — second half (Phase 6.4, Opus 5.5, 2026-12-09)

Full-set repeat (Scope change 2). Pages drawn at random from printed pp. 150–289 (no p284): `random.Random(20261209).sample([p for p in range(150,290) if p != 284], 5)` → p220, p223, p245, p257, p289. Each page was read in full against its processed scan; doubtful marks were zoomed on the scan; bold was judged on the PDF render (zoomed for p245, p257, p289; full page for p220, p223). Phase 6 ran on Opus (Pro), independent of the Sonnet transcribers and resolvers.

| file | errors | note |
|---|---|---|
| p220 | 0 | item numbers bold, as written. `city-belle`: the book prints a raised dot (`city·belle`), the file a hyphen; not counted, it is open decision (c) |
| p223 | 0 | item numbers bold, rest regular, as written |
| p245 | 0 | headwords plain italic on the PDF render (same weight as *Imp.*, *as*). Doubtful, not changed: `Addhagghanaka, a.` prints a mark over the second h and `a:`, both blemish-like; `Aṇiketa` dot sits at the n/i junction (kept, as resolved) |
| p257 | 0 | headwords plain italic (same weight as *nt.*, *pr.p.*). Printer's signature `220—J` at the foot dropped, as on every page |
| p289 | 0 | index entries in the same heavy roman as p285–p288 (bold as written). Doubtful, not changed: `Vaṭṭatī` (the bar sits over the t, between a and i; displaced macron), `Seỵyathīdaŋ` (dot at the e/y junction, kept as resolved) |

**Total: 0 errors on 5 pages.** Under the limit of 5, so no second sample.

### Evidence for the open owner decisions
- **(a) Bold vocabulary headwords p240–p283:** on p245, p257 and the earlier p243 crop (`temp/npc3/zoom/p243_coord_bold.png`), headwords have the same stroke weight as the italic abbreviations (*in.*, *v.*, *nt.*, *pr.p.*), which no one reads as bold. The italic face is simply darker than the roman glosses. This explains the split resolver calls. Recommendation: keep plain italic (no change), confidence 8/10.
- **(c) Raised dots:** p220 `city·belle` is a third example beside p268 moon·stone, p269 milk·rice, p276 u·pagacchati, p278 Sakaṭa·mukha, and is written as a hyphen. Pages p001–p239 were not searched for the pattern.
- (b) Tight spacing after commas: no case on the sampled pages.
