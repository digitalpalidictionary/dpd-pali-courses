# Handoff — 2026-12-07 — Phase 1 (Fast) complete

Thread: `kamma/threads/20261207_npc3_transcription/`
Next phase: **2 — Pilot transcription (Claude, Sonnet subagents)**. Start with task 2.1.

## State

Phase 1 is done and verified. No page has been transcribed yet: `sources/npc3/pages/` does not exist, and `npc3.md`, `resolved.tsv` and `open_flags.tsv` have not been produced. Phase 2 creates them for the pilot set only.

## What exists

- `scripts/npc3_check.py` — `fetch`, `report`, `assemble`, `pack` (single-use script, not in the README registry).
- `tests/test_npc3_check.py` — 7 tests, all passing (`tests/` is gitignored).
- `sources/npc3/pages.tsv` — 296 rows, header `file | leaf | pdf_page | printed_page | image` (gitignored).
- `temp/npc3/` (gitignored):
  - `img/leaf001.jpg` … `leaf294.jpg` (processed scans, mostly 1446–1470 wide);
  - `ocr/leaf001.txt` … `leaf294.txt` (EPUB OCR);
  - `pdf/pdf001.png` … `pdf296.png` (`pdftoppm -r 150 -png`);
  - `pdfocr/pdf001.txt` … `pdf296.txt` (Tesseract);
  - `page_numbers.json`, `npc3.epub`, `npc3_jp2.zip` (205 MB, kept for reruns);
  - `fetch_rerun.log` (the idempotency run);
  - `review_pack/` — currently the **3-page fixture** pack, not the real one.
- `kamma/threads/.../spec.md` and `plan.md` updated (see Deviations).

## Page map (verified)

- `f01` = PDF 1 (blue cover, no leaf; image is the PDF render).
- `f02` = PDF 2 (preface page 1, no leaf; EPUB OCRs it as `page_0`; image is the PDF render).
- `f03`–`f08` = leaves 1–6 (preface 2–3, contents 1–3, bibliography).
- `p001`–`p283` = leaves 7–289; `p285`–`p289` = leaves 290–294.
- Every leaf L maps to PDF page L + 2 (294/294, a strict bijection); PDF pages 1–2 are the only PDF-only rows.
- Leaf 18 → PDF 20 → `p012`; leaf 46 → PDF 48 → `p040` (both spot-checked against the images).
- **p.284 is absent from both the leaves and the PDF** (PDF 291 = p283, PDF 292 = p285). There is no `p284` row; the assembled book jumps from p283 to p285. Spec/plan were corrected.

## Pairing quality

`fetch` warns on 73 pairs below 0.5, two at 0.00 (leaves 127 and 133). These are **not** mispairings: the leaf+2 bijection is exact and the spot checks agree. Causes are the poor archive OCR (the reason for this thread), landscape/rotated tables (p.121 is 90° rotated on both the leaf and the PDF), and two faint PDF pages (`pdf129` jumbled by OCR; `pdf135` produced an empty OCR file). The `pdfocr` files are only used for pairing, so this does not affect transcription.

## Validation run

- `uv run python scripts/npc3_check.py fetch`: 294 JPGs, 294 OCR texts, 296 PNGs; `leaf018.jpg` is 1446×2190.
- Second `fetch`: **0 new files**, 0.5 s total; pairing produces 296 rows.
- `uv run pytest tests/test_npc3_check.py -v`: 7 passed.
- `ruff check --fix`, `ruff format`, `pyright`: clean; `pyrefly --min-severity warn`: 0 diagnostics (1 suppressed `untyped-import` for the `markdown` package, which ships no stubs).
- `pack` fixture (3 pages): `part_01.pdf` has 3 A4 landscape sheets, image left / text right, yellow highlights visible, headers `Book page N (PDF page M)` and `Front matter N (PDF page M)`; `HOW-TO-REVIEW.pdf` is 1 page; `corrections.csv` starts with a UTF-8 BOM and the five headers.
- Full test suite was **not** run: the thread spec says "Targeted tests only … Never run the full suite."

## Deviations recorded in spec/plan

1. Leaf JPGs are derived from the item's `_jp2.zip` once with Pillow (half size). The per-leaf `&ext=jpg&reduce=1` endpoint returns the same processed scan but took ~8 s per image even with six workers. Spec → Assumptions; plan 1.1.
2. p.284 is missing from both sources, not just the leaves. Spec → Overview/Assumptions; plan 1.2, 1.6.
3. WeasyPrint 68.1 fails to import in a bare shell because dyld cannot find Homebrew's `libgobject`; `load_weasyprint()` retries with `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib`. This is a machine quirk, no repo config changed.
4. `HOW-TO-REVIEW` includes one sentence stating that printed page 284 is missing from the scan.

## Next action (Phase 2, Claude)

1. Write `transcribe_prompt.md` and `resolve_prompt.md` (task 2.1). Name every output path.
2. **Rotated pages:** p.121 (leaf 127 / PDF 129) is a landscape table printed sideways. Tell the transcribers to rotate the image before reading; neighbouring analysis tables may be the same. This is the main practical finding to carry into the prompt.
3. Pilot set = 8 front-matter rows + `p001`–`p014` = 22 pages, in rounds of at most 5 agents × 5 pages.
4. Then `report` → resolver agents → `assemble` + `pack` for the pilot, and write the Phase 2 handoff.

## Notes

- `TEMP/review_pack/` is fixture output and will be overwritten in Phase 2/5.
- Pre-existing dirty files in the shared tree, not touched: `docs/ipc_key/29_class.md`, `kamma/audit/ipc-key-audit.md`, untracked `kamma/drafts/comp-parts-rules.md`.
- No commits were made.

---

## Phase 2 progress — 2026-12-07 (Claude session, Sonnet 5.5)

- 2.1 done: `transcribe_prompt.md`, `resolve_prompt.md` written in this thread (open_flags.tsv rows are 4 columns `file | kind | word | reason` so `report` reads the word from column 3).
- 2.2 done. **Round 1** (5 Sonnet agents): files written f01–f08, p001–p014 (22); missing: none. 22/22 non-empty, no HTML.
- Next: 2.3 (`report`, then resolver agents on pages they did not transcribe), then 2.4.

### Uncertain readings reported by transcribers (for Phase 3)

- **Preface date:** f04 transcribed as "20th November, 1950"; spec says 1956. Verify against the image in Phase 3 and fix the spec if the book prints 1950.
- **Bold:** every agent saw the body as uniformly heavy and marked only italics, so no bold anywhere. Check against the images whether any bold is truly printed (item numbers, headings).
- **ṁ vs ṃ:** p008–p010 use ṁ (dot above), p012 "saṃhi" uses ṃ. Scan too coarse; check the book's convention.
- **Headings:** p003–p007 use `##`/`###` headings; p014 uses plain-text lines for POTENTIAL/AORIST/IMPERFECT. Inconsistent; prompt should fix a convention.
- **Small caps:** SINGULAR/PLURAL and PREST./IMPER. written in normal case; root names (KarA, Gaha…) written with lowercase final a.
- f05 | *KarA*, *AsA*, *VadA*, *VacA*, *DisA* kept with capital A; f06 | "Enclictic", f07 | "antithethics", f08 | "Theragathā" printed without long ā (kept as book typos).
- f02 | "Cours:e" read as "Course" (blemish). f01 | library stickers omitted.
- p001 | "śvan"; footnote "suṇa" maybe "suna". p002 | "Atta" (maybe Aṭṭa), "brahmūhi" (maybe brahmūḥi). p003 | yuvānamhi, p004 | muddhanā rejoined. p007 | "Puññañ ce", "Kayirāth ’etaŋ" (maybe cut-off "tha").
- p008 | "pabbatamuddhani-ṭ-ṭhito", "mahānirayassa" rejoined. p009 | "vattatī" dot position. p010 | numbering 4 then 6 (kept). p011 | "life'" stray apostrophe. p012 | *Acc.* label may read "Aci.", "saṃhi".
- p013 | "Bhaddante"/"bhaddante" (maybe typo); mātugāma roman vs italic. p014 | "Ahuvū"/"Ahuvā" macrons; unclear whether the Imperfect table continues.
- No `[?]` used. No page mismatches.

## Phase 2 complete — 2026-12-07 (Claude session, Sonnet 5.5)

Next phase: **3 — Pilot evaluation (Pro tier, Opus)**. Start with 3.1. Needs a session that can read images.

### State
- 2.1–2.4 done. Pilot = f01–f08 + p001–p014 (22 pages), all in `sources/npc3/pages/`.
- `report` initial result on the pilot: **1372 flags (1176 `ocr`, 196 `unknown`)** over 21 pages (f01 has no leaf). OCR ratio per page 0.312–0.986 (worst: p003 0.31, p012 0.32, p004 0.46, p005 0.50; best: f03 0.99, f05 0.97, p011 0.89).
- Resolver rounds: 13 Sonnet resolvers in 3 rounds (5, 5, 3). Result: **1370 rows in `resolved.tsv`** (+2 I added for f06 GahA/HanA), **0 in `open_flags.tsv` (file does not exist)**, 0 flags left on rerun of `report`.
- Resolvers fixed **only f06**: GahA, HanA (flagged) and HarA, harA, PadA, LabhA (not flagged, neighbouring). I checked leaf004 myself: the book prints small-cap A, so the fixes are right, now consistent with f05. Note the unflagged edits went slightly beyond the resolver prompt.
- `assemble`: `sources/npc3/npc3.md` has 22 markers. `pack`: `temp/npc3/review_pack/part_01.pdf` opens (25 sheets, pilot pages in front); parts 02–12 and HOW-TO-REVIEW exist because `pack` covers all rows (missing pages are placeholders).

### Findings for Phase 3 (tuning)
- **Check (a) `ocr` is almost useless on Pāli pages:** 1176 flags and every one resolved as "OCR noise". The only real fix came from check (b)-style review, not (a). Consider restricting `ocr` to pages with ratio ≥ ~0.75 or to words that are not diacritic-folded Pāli, or dropping it as a flag source.
- **Check (b) `unknown` flags ordinary English** (students, compiled, sentences, nouns): `/usr/share/dict/words` lacks plurals and inflections. Add simple stemming (strip s/es/ed/ing) or a larger wordlist. Real Pāli forms and book typos made up the rest.
- **Resolver `as printed` column:** for OCR garbage the resolvers wrote either the page-file spelling or the garbage token itself; rows are not uniform. Nothing reads that column, so it is harmless.
- **Resolvers matched everything:** 0 page errors found in 21 pages by 13 independent resolvers. Either the transcriptions are very good, or resolvers confirm too easily. Phase 3 must judge this by reading the images independently (task 3.1).
- Running heads, `ṁ` vs `ṃ`, bold, headings and small caps conventions: see the uncertain-readings list in the previous section (needs a decision in the prompt).
- Preface date: f04 says 1950, spec says 1956. Check leaf002 and fix the spec if the book prints 1950.
- Subagent workflow note: agents wrote concurrently to `resolved.tsv` by Bash append with no corruption (file is well-formed, 1370 lines).

### Files touched
`kamma/threads/.../{transcribe_prompt,resolve_prompt,plan,handoff}.md`; `sources/npc3/pages/*.md` (22), `sources/npc3/resolved.tsv`, `sources/npc3/npc3.md`; `temp/npc3/{flags.tsv,ratios.tsv,review_pack/}`. No script or `docs/` changes. No commits.

### Validation
- All 22 files non-empty, no `<` in any file; `report` rerun leaves 0 flags; `assemble` has 22 markers; `part_01.pdf` opens (25 pages).
- Not run: full test suite (thread rule); script unchanged since Phase 1 (7 tests passed at start of this session).
- Not verified by me: the page text itself (only f06 against its image). That is Phase 3's job.

### Next decision
Phase 3 (Pro): judge the pilot against the images, then decide PASS or REVISED. Also decide the tuning changes above before Phase 4 (which will otherwise produce ~15,000 flags over 296 pages and make resolver rounds very expensive).

---

## Phase 3 complete — 2026-12-07 (Pro session, Opus 5.5)

Next: **Phase 3b.A — Script tuning (Fast tier)**. Start with task 3b.1. Then 3b.B (Claude, pilot redo), then 3b.C (Pro, second evaluation).

### Result
- Decision: **REVISED**. Full log and reasons: `pilot_errors.md`.
- 26 missed errors on 22 pages (1.18/page, pass limit 1.0). Three systematic errors:
  1. bold missing on 9 pages (the processed scans make everything look bold; only the PDF render shows weight; p006 is in a lighter typeface with no bold);
  2. invented table header text (`Singular | Plural`, `Page`) on 8 pages;
  3. Pāli words "corrected" or diacritics dropped: antithethics (book: antithetics), khilaŋ (khīlaŋ), vattatī (vatṭatī), saŋ (book prints *san*).
- **Resolver failure:** `report` flagged antithethics, khilaŋ and vattatī; the resolvers dismissed all three. The checks work; the resolvers rubber-stamp.
- Preface date: the book prints **20th November, 1950**. The spec and prompt said 1956; both are fixed.

### Files touched
- New: `kamma/threads/.../pilot_errors.md`.
- Rewritten: `transcribe_prompt.md` (PDF render required for bold, zoom crop command, conventions for small caps, headings, tables, quotes, punctuation spacing, verse; self-check list; rules section unchanged and still word-for-word the spec), `resolve_prompt.md` (zoom required, OCR near-miss presumes a transcription error, strict reasons).
- `spec.md`: date 1950; batch size 3; `ocr` near-miss tuning; HOW-TO ignore list and item-number rendering.
- `plan.md`: 3.1 and 3.2 done; new Phase 3b (3b.1–3b.5); batch size 3.
- No script, page-file or `docs/` changes. Pilot page files are **not** fixed (REVISED means a redo, not fixes). Zoom crops only in the session scratchpad.

### Validation
- Every pilot page read in full against its image, doubtful spots zoomed and checked in the PDF render.
- Rules section of `transcribe_prompt.md` diffed against spec step 3: identical.
- Baseline: `uv run pytest tests/test_npc3_check.py` 7 passed (script unchanged).
- The `ocr` near-miss numbers (1,176 → 396 flags at ≥ 0.6) come from a scratchpad prototype, not the final checker; 3b.1 must record the real count.

### Decisions the owner may want to veto
- Spaces the book sets before ; : ? and inside quotation marks are dropped (typesetting, like line breaks); HOW-TO-REVIEW will list them under "ignore" (3b.2).
- Small capitals are written as capitals (SINGULAR, PAGE, KarA).
- Batch size 3 pages per agent.
- p012 "sạmhi" (dot printed under the a) stays `saṃhi`, to go to `open_flags.tsv` for the human review in the redo.

### Found, out of the prompt's reach
- `pack` renumbers every ordered list from 1, so the review pack shows wrong item numbers (p010 4/6 → 1/2). Fix is task 3b.2.


---

## Phase 3b.A complete — 2026-12-07 (Sonnet 5.5, run on the owner's instruction although the phase is marked Fast tier)

Next: **3b.4 — pilot redo (Claude session, Sonnet subagents)**. Then 3b.5 (Pro).

### Done
- 3b.1 `report` `ocr` check now flags only near-misses (ratio >= 0.6 within a `replace` opcode, page word of 3+ letters, `context` starts `ocr: <ocr word> | ...`). Real count on the first-pilot pages: **343 `ocr` + 196 `unknown`** (prototype estimate was 396). `antithethics` (f07), `khilaŋ` (p008) and `vattatī` (p009) are still flagged.
- 3b.2 `pack`: `keep_item_numbers` escapes a leading `N.` so the book's item numbers show (checked in `part_01.pdf`: p010 items 4, 6; p011 items 9, 15-22). `HOW-TO-REVIEW` ignore list gained the spacing-before-punctuation line.
- 3b.3 `sources/npc3/pages` -> `sources/npc3/pilot1_pages` (22 files); `resolved.tsv` -> `pilot1_resolved.tsv` (1,372 lines). `sources/npc3/pages/` and `resolved.tsv` no longer exist; `pages` is recreated by the redo.

### Deviations
- The plan's example `Sānaŋ` vs OCR `Sinai` folds to `sanan`/`sinai`, ratio exactly 0.6, so under the specified rule it IS flagged. Threshold kept; test (b) uses `Xqz` (ratio 0) instead.

### Validation
- `uv run pytest tests/test_npc3_check.py -v`: 10 passed. `ruff check`, `ruff format`, `pyright` (0 errors), `pyrefly --min-severity warn` (0 diagnostics): clean.
- `pack` run over all rows; `npc3.md` and `review_pack/` are stale pilot-1 output until 3b.4 reruns `assemble` and `pack`.

### Files touched
`scripts/npc3_check.py`, `tests/test_npc3_check.py`, `plan.md`, `handoff.md`; data moves under `sources/npc3/`. No `docs/` changes, no commits. Dirty files from other sessions untouched.


---

## Phase 3b.B complete — 2026-12-07 (Sonnet 5.5 session with Sonnet subagents)

Next: **3b.5 — second evaluation (Pro tier, Opus)**. Read every redone page against its image, use `pilot_errors.md` as a checklist, append "Second evaluation" with a PASS or FAIL TWICE decision.

### State
- 3b.4 done. 22 pages in `sources/npc3/pages/` (f01-f08, p001-p014), all non-empty, no HTML. Old pilot kept in `sources/npc3/pilot1_pages/`.
- Transcription: 8 batches of up to 3 pages, 8 Sonnet agents. Deviation: on the owner's instruction the last 3 batches started before the other 5 had reported, so 7-8 agents ran at once (plan cap: 5 per round). No file was lost.
- `report`: **539 flags (197 unknown, 342 ocr)**, OCR ratio 0.317-0.986. After resolution: 0 flags left, 514 rows in `sources/npc3/resolved.tsv`, no `open_flags.tsv`.
- Resolution: 5 fresh Sonnet resolvers (f01-f08; p001-p003; p004-p007; p008-p010; p011-p014). **0 page fixes, 0 open.**
- `assemble`: `npc3.md` has 22 markers. `pack`: `review_pack/part_01.pdf` opens (25 pages); other parts and HOW-TO-REVIEW regenerated.

### Warnings for the evaluator (3b.5)
- **0 fixes in 539 flags is the same result as pilot 1, where Opus then found 26 missed errors.** Do not trust the resolvers. Check the three old flags first: `antithetics` (f07) and `vatṭatī` (p009) and `khīlaŋ` (p008) are now written correctly in the page files, so the prompt change worked for those.
- Resolver p008-p010 appended 113 rows in one batch from `flags.tsv` and zoomed only on lines with suspect marks, settling plain rows from the full-page image. Resolver f01-f08 and p011-p014 also skipped per-word zooms for plain English words. The `reason` column is generic ("OCR word garbled", "zoom matches") for many rows.
- Transcribers of p005-p007 and p014 reported they did **not zoom at all** (against the prompt). Resolvers were told to zoom every flag there and report they did, but unflagged words on those pages were never checked at pixel level.
- Bold: transcribers disagree. p001, p006, p011 and p013 prose: no bold; p005, p007, p012, p014: paradigm forms bold; p008-p010: only item numbers bold. Check each against the PDF render.

### Uncertain readings reported by transcribers
- f01 cover: heading level and bold are a judgement; sticker, logo and spine omitted. f02 "Cours?e" read as Course (damaged s). f02/f03 body not bold. f03 final full stop italic or roman; page ends "University of Ceylon" without full stop. f04 signature plain caps (could be bold). f05 "Some" speck over o; italic commas. f06 "I" root italic capital; "hnrA"/harA; page not bold. f07 CHAPTER lines `## **CHAPTER V**`; empty table headers. f08 `V.II.` as printed; Theragathā short a; ŋ vs ṅ in Buddhavaŋsa/Aṅguttara.
- p001 `*suvāna*` v vs w; `suṇa`; `puṇṇamā`; `Aco.`; `śvan` acute. p002 `Atta` (dot under last a), `brahmūhi` (dot under h): print blemishes, not transcribed. p003 no space after commas in yuvasmiŋ,yuvāne; `— bhi` vs `—bhi`. p004 stray mark after Muddhānesu omitted; bold on the two parenthetical lines.
- p005 Kubbetho t vs ṭ; p006 akaŋsu; p007 `Puññañ ce`, `Kayirāth ’etaŋ` (resolver: plain final h), `Akarissiŋsu`; example numbers `**1.**` bold or not.
- p008 `bṛahmāno` with dot; `brahmānaṁ` ṁ; p009 `dīghena` space, `. . .` spacing; p010 `Avāpurīyati` smudged; item numbering 4 then 6 as printed. p011 `vaṭṭati` (both t dotted?) vs plan note; ṁ in Yathābalaṁ/ittaraṁ/Gabbhaṁ; `life’` stray quote. p012 `samhi`/`saṃhi` blotchy; `Acc.` label smudged; bold labels. p014 `Ahuvivhaŋ`.
- No `[?]` anywhere. No page mismatches.
- p012 `saṃhi` dot: owner veto note from Phase 3 said it should go to `open_flags.tsv`; resolver instead settled it as printed. Evaluator: decide.

### Files touched
`sources/npc3/pages/*.md` (22), `sources/npc3/resolved.tsv`, `sources/npc3/npc3.md`, `temp/npc3/{flags.tsv,ratios.tsv,review_pack/,zoom/}`, `plan.md`, `handoff.md`. No script or `docs/` changes. No commits.

### Validation
22 files non-empty, no `<`; `report` rerun leaves 0 flags; `assemble` 22 markers; `part_01.pdf` 25 pages. Not run: the page text itself against images (3b.5's job); full test suite (thread rule).

---

## Phase 3b.C complete — 2026-12-07 (Pro session, Opus 5.5)

Next: **owner decision**. Phase 4 must not start until the owner answers.

### Result
- 3b.5 done. Decision: **FAIL TWICE** (by the plan's rule). Full tables in `pilot_errors.md` → "Second evaluation".
- 10 missed errors on 22 pages = **0.45/page** (round 1: 1.18). Only one is a word error (f02: "tracing the passages" → "the" missing; f02 has no OCR leaf, so no check could catch it). The other 9 are bold or italic.
- All round-1 word and diacritic errors are fixed (antithetics, khīlaŋ, vatṭatī, *san*, V.V., table headers). Still wrong from round 1: f05 italic *ā*, p001 no bold at all.
- **Systematic:** bold extent in numbered item headings on 4 pages (p002, p003, p004, p014). The book bolds only the number and "Declension of / Conjugation of"; the "(= gloss)." is regular. The prompt does not say where the bold stops. Near-systematic: TOC CHAPTER lines not bold (f05, f06).
- Resolvers: none of the 10 errors was flagged, so no resolver miss this round.

### Decision for the owner
The plan's rule says stop because one systematic error remains. **Recommendation:** accept the pilot with one prompt note, do not redo it a third time:
1. Add to `transcribe_prompt.md` → Bold and italic: in a numbered item heading only the number and the English words before the Pāli word are bold (`**4. Declension of** *Brahma* (= the Creator).`); check the bracketed gloss separately; TOC CHAPTER lines are bold.
2. Fix the 10 logged errors in the pilot page files (Claude or Pro session; each needs a look at the PDF render).
3. Go on to Phase 4.

Alternative: a third pilot redo. Not recommended: the remaining errors are formatting a side-by-side human review will see.

### Open items
- p012 "sạmhi" (dot under the a) is written `samhi`. It was never flagged, and `sources/npc3/open_flags.tsv` does not exist, so nothing carries it to the human review yet. Add it to `open_flags.tsv` when the errors are fixed.
- Bold on example/glossary item numbers is inconsistent (p007–p010 bold, p011 plain) and cannot be settled from the PDF render. Not counted; the owner may want a convention.

### Files touched
`kamma/threads/.../pilot_errors.md` (appended "Second evaluation"), `plan.md` (3b.5 marked done with result), `handoff.md`. Zoom crops only in the session scratchpad. No page files, scripts or `docs/` changed. No commits.

### Validation
- Baseline: `uv run pytest tests/test_npc3_check.py -q`: 10 passed (no code changed in this session, so no further run needed).
- Every pilot page was read in full against its scan; bold was checked against the PDF render; doubtful weights (p002 headings, p007/p008 item numbers) were zoomed.

---

## Owner accepted the pilot; 3b.6–3b.7 done — 2026-12-07 (Pro session, Opus 5.5)

Next: **Phase 4.1, full transcription** in a Sonnet session that launches Sonnet subagents: `/kamma:2-do 20261207_npc3_transcription`. Start with the `pages.tsv` rows after `p014` (the pilot is final; its 22 files exist, and "skip existing files" protects them). 3 pages per agent, at most 5 agents per round, waves of up to 50 pages, then `report` and resolvers per wave (plan → Architecture Decisions → Subagent rounds).

### Done
- 3b.6: `transcribe_prompt.md` → Bold and italic now covers bold extent in item headings (the Pāli word is italic and not bold; the gloss is usually regular, so check it), bold TOC CHAPTER lines, and bold person labels where printed. The Rules section still matches the spec word for word (diff run).
- 3b.7: the 10 logged errors are fixed in f02, f05, f06, p001, p002, p003, p004, p014 (each checked in a zoomed PDF render). `sources/npc3/open_flags.tsv` created with one row: p012 `samhi`.
- `report`: 0 flags. `assemble`: 22 markers. `pack`: 12 parts + HOW-TO-REVIEW + corrections.csv; `part_01.pdf` 25 pages.

### Notes for Phase 4
- The p001 page is printed in heavier ink overall; prose and headings look alike there. Expect transcribers to disagree on bold on such pages; the human review catches the rest.
- Bold on example/glossary item numbers is still unsettled (p007–p010 bold, p011 plain). Not fixed, not counted.
- Every `open_flags.tsv` row is 4 tab-separated columns (`file kind word reason`), no header.

### Files touched
`transcribe_prompt.md`, `plan.md`, `pilot_errors.md`, `handoff.md`; `sources/npc3/pages/{f02,f05,f06,p001,p002,p003,p004,p014}.md`, `sources/npc3/open_flags.tsv` (new), `sources/npc3/npc3.md`; `temp/npc3/{flags.tsv,ratios.tsv,review_pack/}`. No scripts or `docs/` changed. No commits.

### Phase 4.1 wave 1 — round 1 — 2026-12-07: files written p015–p029 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. Next: round 2 p030–p044.

### Phase 4.1 wave 1 — round 2 — 2026-12-07: files written p030–p044 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. Transcribers p042–p044 and p039–p041 reported little or no zooming. Next: round 3 p045–p059.

### Phase 4.1 wave 1 — round 3 — 2026-12-07: files written p045–p059 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. Wave 1 transcription done (p015–p059, 45 pages). Next: report + resolvers.

### Phase 4.1 wave 1 — resolver round 1 — 2026-12-07: resolvers for p015–p029 (5 agents, 15 pages). Fixes: p016 raññño→rañño and Séyyathā (acute kept, both images show it; resolver call, owner may veto), p024 injuring→injurying (book typo), p027 Pokkharaṇībhi→Pokkharanībhi (book typo). 0 open. Flags for p015–p029 cleared (resolved.tsv now has the 3 fix rows added by me). Note: resolver p018–p020 wrote generic reasons; zoom crops with shared names overwritten across agents (scratch only). Next: resolver round 2 p030–p044.

### Phase 4.1 wave 1 — resolver round 2 — 2026-12-07: resolvers for p030–p044 (5 agents; paused once by the 5-hour usage limit and resumed via SendMessage, no work lost). Fixes: p033 savanti→savantī (unflagged neighbour edit by resolver, zoom-certain), p034 Supatiṭṭha→Supatittha (flag row added by me). 0 open. p030–p044: 0 flags left. Watch: resolvers 0 fixes in ~680 of ~690 flags (as in pilot 1); the Phase 6 spot check is the real accuracy test. Claim 'pdf038 shows a different page' by resolver p030–p032 checked by me: wrong, pdf038 is printed p.30. Next: resolver round 3 p045–p059.

---

## Phase 4.1 wave 1 complete — 2026-12-07 (Sonnet 5.5 session with Sonnet subagents)

Next: **Phase 4.1 wave 2**, starting at `p060`. Run `/kamma:2-do 20261207_npc3_transcription` in a fresh session (this one is heavy). Work out what is left from `pages.tsv` rows with no page file (229 rows left, first `p060`), never from memory.

### State
- Wave 1 = p015–p059 (45 pages), transcribed in 3 rounds of 5 agents × 3 pages, resolved in 3 rounds of 5 resolvers × 3 pages. 67 page files exist (22 pilot + 45).
- `report`: **0 flags left**. Wave 1 raised 1,672 flags (1,185 `ocr`, 487 `unknown`) before resolution. `resolved.tsv` has 2,107 lines; `open_flags.tsv` still has only the p012 `samhi` row.
- Page fixes by resolvers (all in wave 1): p016 raññño→rañño and Séyyathā (acute kept, both images show it; owner may veto), p024 injuring→injurying (book typo), p027 Pokkharaṇībhi→Pokkharanībhi (book typo), p033 savanti→savantī (unflagged neighbour edit), p034 Supatiṭṭha→Supatittha. Total 6 fixes in ~1,670 flags; the rest were resolved as printed.
- Usage limit hit once (resolver round 2); all five agents were resumed with SendMessage, no work lost.

### Lessons for wave 2
- **Zero-fix pattern repeats.** Resolvers confirm almost everything, as in pilot 1. The Phase 6 spot check is the real accuracy test; do not read "0 flags" as "0 errors".
- **Transcribers skip zooming** unless the prompt says so; adding "State in your report whether you zoomed" to the agent prompt got p045–p059 transcribers to zoom. Keep that line in the transcriber prompt.
- **Resolvers share `temp/npc3/zoom/` and the scratchpad**; generic crop names (a1, s1) got overwritten. Tell each resolver to prefix crops with its file name and to name helper scripts uniquely, and to write a specific reason per row. Round-3 resolvers did.
- Resolver reports can be wrong: one claimed PDF 38 showed a different page; I checked, pdf038 is printed p.30. Verify such claims before acting.
- Bold calls are the main inconsistency (many transcribers could not tell bold from the heavy body type on uniformly heavy pages). The human review pack catches the rest.
- Flags raised by a fix (new spelling not in resolved.tsv) reappear on the next `report`: add a resolved row for them (I did for p016, p024, p027, p034).

### Files touched
`sources/npc3/pages/p015–p059.md` (45), `sources/npc3/resolved.tsv`, `temp/npc3/{flags.tsv,ratios.tsv,todo.txt,zoom/}`, `handoff.md`. No script, `docs/` or plan changes yet (plan 4.1 stays open). No commits.

### Validation
All 45 files non-empty, no `<`; `report` rerun leaves 0 flags; `uv run pytest tests/test_npc3_check.py -q` 10 passed at start. Not run: full test suite (thread rule); wave pages against images by me (Phase 6 does that).

### Phase 4.1 wave 2 — round 1 — 2026-12-07: files written p060–p074 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. All five transcribers zoomed. Bold: p063–p065, p069–p071 and p060–p061 judged uniformly heavy or light type, so no bold; p066–p068 person labels uncertain. Next: round 2 p075–p089.

### Phase 4.1 wave 2 — round 2 — 2026-12-07: files written p075–p089 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. All five transcribers zoomed. `[?]` used in p079 (gh[?]tayittha) and p081 (mam[?]). Bold calls uncertain on most pages (uniformly heavy type). Next: round 3 p090–p104.

### Phase 4.1 wave 2 — round 3 — 2026-12-07: files written p090–p104 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. All five transcribers zoomed. No `[?]` in this round. Wave 2 transcription done (p060–p104, 45 pages). Next: report + resolvers.

### Phase 4.1 wave 2 — resolver round 1 — 2026-12-07: resolvers for p060–p074 (5 agents, 15 pages, ~500 flags, all zoomed). Fixes: p066 Ṭhassāmi→Thassāmi and Tiṭṭheyyuŋ→Ṭiṭṭheyyuŋ; p071 anekarūpa-rājihi→rājīhi (unflagged neighbour, zoom-certain); p063 vatṭatī→vaṭṭatī, Varaṁ→Varam; p064 vatṭatī/vatṭati→vaṭṭ… (3); p065 vatṭati→vaṭṭati. 0 open. Rows I added to resolved.tsv for fix-raised flags (p063 Varam/varaṁ, p066 Thassāmi/Ṭiṭṭheyyuŋ). Duplicate rows in resolved.tsv from p074 are harmless.
- **Book is inconsistent on `vaṭṭ`:** I checked p009 myself: the first t has no dot, the second does, so `vatṭatī` is correct there and the pilot note stands. Resolver p063–p065 said the pilot note is wrong; it is only wrong for its own pages. Not checked: p078 `parivatṭaṁ` (transcriber's reading; an unflagged candidate for Phase 6 or the human review).
- Next: resolver round 2 p075–p089.

### Phase 4.1 wave 2 — resolver round 2 — 2026-12-07: resolvers for p075–p089 (5 agents, 15 pages, ~620 flags, all zoomed). Fixes: p076 pacaritvā→pacaritva (book typo, no macron), p078 Vipassī→Vipassi (unflagged neighbour), p083 pānīyadānaŋ/pānīyena→pāniyadānaŋ/pāniyena (no macron). p078 `parivatṭaṁ` checked at 8x by a resolver: plain t then ṭ, as transcribed. p079 `gh[?]tayittha` and p081 `mam[?]` kept as `[?]` (damaged glyphs). One resolver wrote ā + combining dot below in p083 `ṭhakathā`; I viewed the crop (`p083_thk.png`): the dot is a stray speck well below the baseline, so I reverted to plain ā. 0 open. Resolved rows for fix-raised flags added by me. Next: resolver round 3 p090–p104.

### Phase 4.1 wave 2 — resolver round 3 — 2026-12-07: resolvers for p090–p104 (5 agents, 15 pages, ~540 flags, all zoomed). Fixes: p091 Pamokkhaṁ→Pamokkham; p100 hariyati→harīyati (unflagged); p103 ādāya→adaya (unflagged neighbour). 0 open. I added resolved rows for Pamokkham and adaya. Open doubts for the human review: p094 `paccāhi` (possible dot under second c, resolver and transcriber both unsure), p104 `Cakkavattī` final mark, p092 `wonders` (damaged s).

## Phase 4.1 wave 2 complete — 2026-12-07 (Sonnet 5.5 session with Sonnet subagents)

Next: **Phase 4.1 wave 3**, starting at `p105`. Run `/kamma:2-do 20261207_npc3_transcription` in a fresh session (this one is heavy). Work out what is left from `pages.tsv` rows with no page file (184 rows left, first `p105`), never from memory.

### State
- Wave 2 = p060–p104 (45 pages), 3 transcriber rounds + 3 resolver rounds, 5 agents × 3 pages each. 112 page files exist (22 pilot + 45 + 45).
- `report`: **0 flags left** in p060–p104 (and overall). Wave 2 raised 1,467 flags (934 `ocr`, 532 `unknown`) before resolution. `open_flags.tsv` still has only the p012 `samhi` row.
- Page fixes by resolvers in wave 2: p063 vatṭatī→vaṭṭatī, Varaṁ→Varam; p064 vatṭatī/vatṭati→vaṭṭ… (3); p065 vatṭati→vaṭṭati; p066 Thassāmi, Ṭiṭṭheyyuŋ; p071 rājīhi; p076 pacaritva; p078 Vipassi; p083 pāniyadānaŋ/pāniyena; p091 Pamokkham; p100 harīyati; p103 adaya. About 15 fixes in ~1,470 flags (several unflagged neighbours), a little higher than wave 1.
- No usage limit was hit this wave.

### Lessons for wave 3
- Keep the extra rules in the agent prompts (zoom every flag; prefix crops with the file name; specific reasons; no `resolved.tsv` rows for fixed words; read each page on its own; ignore specks not tight against a letter). They worked: no overwritten crops this wave.
- The book is inconsistent on `vaṭṭ`/`vatṭ`: p009 prints one dot (second t), p063–p065 print both. Resolvers must read each page, not copy the pilot note.
- A resolver once wrote ā + combining dot below for a stray speck (p083); I reverted it. Check the Unicode of any new combining mark a resolver adds (`grep -P '\x{0323}\|\x{0307}'` on page files) and consider the "tight against the letter" rule.
- Flags raised by fixes need a manual `resolved.tsv` row (done for p063, p066, p079, p081, p083, p091, p103).
- Transcribers on uniformly heavy pages could not judge bold; they wrote no bold, except for item numbers. Expect the same in wave 3. Page 096 and p093–p095 render bold clearly.
- Duplicate and oddly worded rows in `resolved.tsv` are harmless (nothing reads the reason column).

### Files touched
`sources/npc3/pages/p060–p104.md` (45), `sources/npc3/resolved.tsv`, `temp/npc3/{flags.tsv,ratios.tsv,zoom/}`, `handoff.md`. No script, `docs/` or plan changes (plan 4.1 stays open). No commits.

### Validation
All 45 wave 2 files non-empty, no `<`; `report` rerun leaves 0 flags; `uv run pytest tests/test_npc3_check.py -q` 10 passed at the start of this session. Not run: full test suite (thread rule); wave pages against images by me (Phase 6 does that).

### Phase 4.1 wave 3 — round 1 — 2026-12-07: files written p105–p119 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. All five transcribers zoomed. No `[?]`. Bold uncertain on uniformly heavy pages (p108, p110 none; p109, p114 heading bold). Next: round 2 p120–p134 (p121 is the sideways table).

### Phase 4.1 wave 3 — round 2 — 2026-12-07: files written p120–p134 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. p120–p122 transcriber zoomed only on PDF renders, not scans (resolvers must zoom scans there). p129 has a `---` line for a printed short rule (p134's transcriber dropped its rule): decide in resolver round. Next: round 3 p135–p149.

### Phase 4.1 wave 3 — round 3 launched — 2026-12-07 (weekly usage limit near; last batch of this session)
Round 3 = 5 transcribers on p135–p149 (3 pages each) running when this was written. **Resume rule:** list `pages.tsv` rows with no non-empty page file; rerun only those (skip-existing protects finished files). If an agent was paused by the limit, resume it via SendMessage, never kill it.
- Wave 3 transcription state: p105–p134 done and checked (30 pages); p135–p149 pending confirmation (check files exist, non-empty, no `<`).
- **Not yet done for wave 3:** `report` and the resolver rounds for p105–p149 (3 rounds × 5 resolvers × 3 pages, same resolver rules as wave 2: zoom every flag, prefix crops with the file name, specific reasons, add `resolved.tsv` rows for flags raised by fixes). Then the wave 3 handoff entry. Plan 4.1 stays open; 139 rows remain after wave 3 (first p150).
- Notes from round 1–2 transcribers: p120–p122 transcriber zoomed only on PDF renders, so resolvers must zoom the scans there (p122 `pat ṭṭhāpesi`, `BhavaŋGotamo`, `-nd Sentence:`; p124 `tumhākaŋ`, `pasādāŋ`, `Ānandaseṭṭhi` p125, `katikā` p134). p121 was readable upright (not rotated). Short printed rules are `---` lines (p129, p131 have them; p134's transcriber dropped its rule: check in Phase 6/human review). Bold calls are uncertain on uniformly heavy pages (p108, p110, p120–p122, p126–p127 no bold).

### Phase 4.1 wave 3 — round 3 — 2026-12-07: files written p135–p149 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. Wave 3 transcription done (p105–p149, 45 pages). `[?]` used once: p142 `*S.V.* [?]9.` (smudged reference).

## Wave 3 transcription complete; resolvers pending — 2026-12-07 (Sonnet 5.5 session; stopped because of the weekly usage limit)

Next: **resolve wave 3 (p105–p149), then wave 4 from `p150`.** Run `/kamma:2-do 20261207_npc3_transcription` in a fresh session. Work out what is left from `pages.tsv` rows with no page file (139 rows left, first `p150`), never from memory.

### State
- 157 page files exist (22 pilot + 45 + 45 + 45). Wave 3 = p105–p149, transcribed in 3 rounds of 5 agents × 3 pages, all zoomed.
- **`report` has NOT been run for wave 3, and no resolver has run on p105–p149.** `resolved.tsv` and `open_flags.tsv` unchanged since wave 2 (open_flags has only the p012 `samhi` row). Step 1 next session: `uv run python scripts/npc3_check.py report`, then 3 resolver rounds (5 resolvers × 3 pages: p105–p119, p120–p134, p135–p149), same extra rules as wave 2.
- Plan 4.1 stays open. No plan or script changes. No commits.

### Resolver attention list (from transcriber reports)
- p120–p122: transcriber zoomed only the PDF render, not the scans. Check `pat ṭṭhāpesi`, `BhavaŋGotamo`, `-nd Sentence:` (p122), p121 `marenti`/`mārenti`.
- p124 `tumhākaŋ` (printed damaged), `pasādāŋ`; p125 `Ānandaseṭṭhi`; p134 `katikā` (maybe kaṭikā).
- p142 `[?]9.` in `*S.V.*`; p141 `Dhp. ṿ.`; p144 `D. i, 138` (maybe 136); p149 `sampajānakārī` (dot under s?).
- p108 `Anupubḅena`, `āroḣanīyaŋ`; p110 `Ēkagga`, `dhāriyamānāsu`/`saddhā` (bar over d?); p117 `upaṭṭhahi`.
- Short printed rules are `---` lines (p111, p112, p129, p131, p136, p137, p140, p144 have them); p134's transcriber dropped its rule. Check p134 in Phase 6 / human review.
- Bold calls uncertain on uniformly heavy pages (no bold on p108, p110, p120–p122, p126–p127, p135, p145); the human review catches the rest.

### Lessons for wave 4
- Keep the transcriber extras: zoom scan for Pāli and PDF for bold, crops prefixed with the file name, report whether zoomed, `---` for printed rules.
- Transcribers on p114, p130, p131, p135, p143 judged bold from the full PDF render only; acceptable but least reliable.

### Files touched
`sources/npc3/pages/p105–p149.md` (45), `temp/npc3/zoom/`, `handoff.md`. No script, `docs/` or plan changes. No commits.

### Validation
All 45 wave 3 files non-empty, no `<`. `uv run pytest tests/test_npc3_check.py -q`: 10 passed at the start of this session. Not run: `report`, resolvers, full test suite (thread rule), wave pages against images by me (Phase 6 does that).

---

## Wave 3 resolver round 1 complete (p105–p119) — 2026-12-07 (Sonnet 5.5 session)

Next: **resolver rounds 2 and 3 for wave 3 (p120–p134, p135–p149)**, then wave 4 from `p150`. Fresh session: `/kamma:2-do 20261207_npc3_transcription`. First `uv run python scripts/npc3_check.py report` (flags for p120–p149 are still unresolved), then resolve them.

### State
- 157 page files exist; p105–p149 transcribed. **p105–p119 resolved: 0 flags left.** p120–p149: transcribed, not resolved.
- Wave 3 flags before resolution (all 45 pages): 1,326 (504 `unknown`, 822 `ocr`).
- Page fixes by resolvers in p105–p119: p105 paharinsu→pahariŋsu, haninsu→haniŋsu, paccāsinsati→paccāsiŋsati (book prints ŋ); p107 Gayāsīse→Gayāsise; p108 Anupubḅena→Anupubbena (hairline, not a dot); p115 paṭigganheyya→paṭiggaṇheyya, caturāsiti-→caturāsīti-. 7 fixes in ~500 flags.
- Still doubtful for the human review: p108 `āroḣanīyaŋ` (overdot on h may be printer damage), p109 `rameti` (dot under r), p110 `one-pointed`, p117 `swamp`/p119 `vilepana` (smudged).

### Lessons
- **First resolver pass skipped `ocr` flags** for p108, p109, p114–p116 (it called them 'OCR garbage' with no zoom and no rows). A second, stricter pass ("every flag needs a resolved row or a fix; zoom each line") caught 2 real errors in p115. Put that wording in the first resolver prompt for p120–p149.
- Flags raised by fixes need a manual `resolved.tsv` row (done for p105, p107, p115).

### Files touched
`sources/npc3/pages/{p105,p107,p108,p115}.md`, `sources/npc3/resolved.tsv`, `temp/npc3/{flags.tsv,ratios.tsv,zoom/}`, `handoff.md`. No script, plan or `docs/` changes. No commits.

### Validation
`report` after resolution: 0 flags for p105–p119. All wave 3 files non-empty, no `<`. Not run: full test suite (thread rule); wave pages against images by me (Phase 6 does that).

### Agent prompt extras to reuse (not in the prompt files)
**Transcriber** (appended to the `transcribe_prompt.md` instruction): zoom the processed scan for every doubtful Pāli word and the PDF render for every bold call; prefix crop names with the page file name (e.g. `p150_a1.png`); write a short printed decorative rule as a `---` line; state in the report whether and how you zoomed; write each page file as soon as it is done.
**Resolver** (appended to the `resolve_prompt.md` instruction): get flags with `grep -P '^<file>\t' temp/npc3/flags.tsv`; zoom EVERY flag on the scan (PDF render when unclear), grouping flags on one line into one crop; **every flag needs a resolved.tsv row or a page fix; never skip `ocr` flags as "OCR garbage" without a zoom and a row**; prefix crops with the file name and name helper scripts uniquely; write a specific reason per row; do not add rows for words you fixed; ignore specks not tight against a letter; any combining mark you add must be certain from the zoom; append to `resolved.tsv` with Bash only. Report fixes as `file | was | now`.
**Rounds:** 5 agents × 3 pages per round; wait for all five before the next round; waves of 45 pages (3 transcriber rounds, then `report`, then 3 resolver rounds). Add a manual `resolved.tsv` row for any flag raised by a fix. Log a handoff line after every round.

### Wave 3 resolver round 2 — 2026-12-07: resolvers for p120–p134 (5 agents, ~330 flags, all zoomed). Fixes: p122 paṭiṭṭhāpesi→patiṭṭhāpesi; p123 pupphāni→pupphānī; p130 dutiyaṁ/tatiyaṁ→dutiyam/tatiyam. I added resolved rows for the fix-raised flags (p123, p130) and the missing `---` rule in p134 (before "Examples. Group 18"). 0 open; p120–p134: 0 flags left. Doubtful for human review: p133 `pacanti` (maybe dot under n), p124 `tumhākaŋ` (damaged u), p122 `pat ṭṭhāpesi` (book typo, kept). Next: resolver round 3 p135–p149.

## Phase 4.1 wave 3 complete — 2026-12-07 (Sonnet 5.5 session with Sonnet subagents)

Next: **Phase 4.1 wave 4**, starting at `p150`. Fresh session: `/kamma:2-do 20261207_npc3_transcription`. Work out what is left from `pages.tsv` rows with no page file (139 rows left, first `p150`), never from memory.

### State
- 157 page files exist (22 pilot + 45 × 3). Wave 3 = p105–p149, all resolved. `report`: **0 flags left**. `open_flags.tsv`: p012 `samhi`, p142 `[?]9` (smudged S.V. reference digit; 7 plausible).
- Wave 3 flags before resolution: 1,326. Fixes by resolvers: p105 (3), p107, p108, p115 (2), p122 paṭiṭṭhāpesi→patiṭṭhāpesi, p123 pupphāni→pupphānī, p130 dutiyaṁ/tatiyaṁ→dutiyam/tatiyam, p138 attanā→attaṇā. I added the `---` printed rule in p134 (before "Examples. Group 18") and resolved rows for fix-raised flags (p123, p130).
- Usage limit hit in resolver round 3; all five agents were resumed with SendMessage, no work lost. One resolver sent a "placeholder" report; its two leftover p138 flags were found by `report` and settled after a follow-up message. Always run `report` after a round rather than trusting reports.

### Doubtful for the human review
p133 `pacanti` (maybe dot under n), p124 `tumhākaŋ` (damaged u), p122 `pat ṭṭhāpesi` (book typo, kept), p144 `D. i, 138` (last digit could be 6), p146 stray mark above T of `Tesaŋ` 3(b), p144 `kho' so` quote direction, p141 `Dhp. ṿ.` (printed dot under v, kept), p149 `sampajānakārī` (speck, no mark added), plus the earlier list (p108 `āroḣanīyaŋ`, p109 `rameti`, p110, p117, p119).

### Files touched
`sources/npc3/pages/{p122,p123,p130,p134,p138}.md` (this session) and p120–p149 resolved; `sources/npc3/{resolved.tsv,open_flags.tsv}`, `temp/npc3/{flags.tsv,ratios.tsv,zoom/}`, `handoff.md`. No script, `docs/` or plan changes (plan 4.1 stays open). No commits.

### Validation
`uv run pytest tests/test_npc3_check.py -q`: 10 passed at start. `report` rerun: 0 flags. 157 files non-empty, no `<`. Not run: full test suite (thread rule); wave pages against images by me (Phase 6).

## Scope change: first half first — stopped before Phase 5 — 2026-12-07 (Sonnet 5.5 session)

Owner changed the order: Phase 4 stops after wave 3 (157 of 296 rows: f01–f08, p001–p149). Phases 5 and 6 run on these 157 pages only; if the owner is satisfied, Phase 4 resumes at `p150` (139 rows) and 5–6 are repeated on the full set. Recorded in `plan.md` → "Scope change". Owner then said: **stop before the model switch**, so nothing from Phase 5 has been run.

### Next: Phase 5 (Fast tier), partial run
Fresh session on the Fast model: `/kamma:2-do 20261207_npc3_transcription`.
1. `uv run python scripts/npc3_check.py report` (expect 0 flags), then `assemble`, then `pack`.
2. Verify with the partial numbers: `npc3.md` has 157 markers in `pages.tsv` order (f01–f08, p001–p149, no placeholder text for p150+); `temp/npc3/review_pack/` holds `part_01.pdf`…`part_07.pdf` (part 7 has 7 sheets), `HOW-TO-REVIEW.pdf`, `corrections.csv`; `pdfinfo` sheet total = 157; no stale `part_08`–`part_12`.
3. Phase check 5.2: open 3 random sheets, confirm image and text belong to the same page. Record in the handoff.
4. Then Phase 6 (Pro): spot check 5 non-pilot pages from printed pp. 1–92, then final handoff for the owner (folder to upload, instructions file, how to return `corrections.csv`).

### Done this session (outside the plan tasks, needed for the partial pack)
- `scripts/npc3_check.py`: new `finished_rows()`; `pack` now writes sheets only for rows whose page file exists and is non-empty, and deletes stale `part_*.pdf` before writing. Reason: before this, `pack` made placeholder sheets for pages without a file (12 parts for the 157-page set would have been wrong).
- `tests/test_npc3_check.py`: `test_finished_rows_drops_missing_and_empty_page_files`.
- Validation: ruff check/format, pyright (0 errors), pyrefly (0 diagnostics), `pytest tests/test_npc3_check.py` 11 passed.
- Existing `temp/npc3/review_pack/` is the old 12-part pilot-era output; the next `pack` replaces it.

### Notes
- Phase 5/6 independence: if run by a non-designated tier, say so in the handoff (Phase 6 should be Pro, independent of the Sonnet transcribers).
- Wave 3 state is in the previous handoff entry (0 flags, `open_flags.tsv` has p012 `samhi` and p142 `[?]9`). Plan 4.1 stays open. No commits.

### Files touched
`kamma/threads/.../{plan,handoff}.md`, `scripts/npc3_check.py`, `tests/test_npc3_check.py`, `sources/npc3/pages/p134.md` (earlier, the `---` rule).


## Phase 5 complete (partial run, 157 pages) — 2026-12-07 (Sonnet 5.5, on the owner's instruction although the phase is marked Fast tier)

Next: **Phase 6 (Pro tier)**: spot check 5 non-pilot pages from printed pp. 1–92, then the final handoff for the owner. The owner has not yet said whether Phase 6 also runs on Sonnet.

### Done
- `report`: 0 flags (`flags.tsv` has only the header). `assemble`: `sources/npc3/npc3.md` has 157 markers (`[f. 1]`–`[f. 8]`, `[p. 1]`–`[p. 149]`), no placeholder text for p150+ (`assemble` prints the expected missing-file warnings for the 139 unfinished rows).
- `pack`: `temp/npc3/review_pack/` holds `part_01`–`part_07` (25 × 6 + 7 = 157 sheets by `pdfinfo`), `HOW-TO-REVIEW.pdf` (1 page), `corrections.csv` (header only). No stale `part_08`–`part_12`.
- 5.2 sheet checks (image and text are the same page, header matches): part_02 sheet 3 = Book page 20 (PDF 28); part_04 sheet 14 = Book page 81 (PDF 89); part_07 sheet 2 = Book page 144 (PDF 152).

### Files touched
`plan.md` (5.1, 5.2 ticked), `handoff.md`; regenerated `sources/npc3/npc3.md`, `temp/npc3/{flags.tsv,ratios.tsv,review_pack/}`. No script, `docs/` or page-file changes. No commits.

### Validation
`report`, `assemble`, `pack` ran clean; counts above from `grep` and `pdfinfo`. Not run: the test file (no code changed this session), full suite (thread rule).

---

## Phase 6 complete (partial run, 157 pages) — 2026-12-07 (Pro session, Opus 5.5)

Next: **owner decision** (below), then the human review. Phase 7 starts when the filled CSV comes back. Phase 4.1 (wave 4 from `p150`) resumes only if the owner is satisfied with the first half.

### 6.1 Final spot check
- 10 pages (5 + 5, because the first 5 had 7 errors): p019, p028, p033, p034, p039, p054, p057, p066, p085, p088. Seeds and full tables: `pilot_errors.md` → "Final spot check".
- **13 errors = 1.3/page; 7 = 0.7/page without printed rules. No word, spelling or diacritic error on any of the 10 pages.** All 13 fixed in the page files.
- Pattern: (1) short printed rules (`---`) missing on p001–p071, because the convention was an agent-prompt extra added in wave 2 and is not in the spec or `transcribe_prompt.md`. About 18 more section starts there have no rule, plus some before numbered items. (2) Roman `(a)`/`(b)` labels where the book prints italic: 28 labels left in p084, p105, p106, p129, p130, p131. (3) Bold on paradigm pages is still the weakest point (p034 had none).
- Independence: Phase 6 ran on Opus (Pro), separate from the Sonnet transcribers and resolvers.

### Owner decision needed before upload
- **(a)** One image-checked pass (Claude session) adds the missing rules on p001–p071 and italicises the 28 labels, then `assemble` + `pack` again. **Recommended:** it is small, and rules are not on the reviewer's compare list, so the human review would likely miss them.
- **(b)** Upload as is and add "short printed lines between sections" to the compare list in `HOW-TO-REVIEW` (script change in `pack`).

### 6.2 For the owner: upload and return
1. **Upload** the whole folder `temp/npc3/review_pack/` to Google Drive: `part_01.pdf`–`part_07.pdf` (157 sheets: f01–f08, p001–p149), `HOW-TO-REVIEW.pdf`, `corrections.csv`.
2. **Reviewer's instructions:** `HOW-TO-REVIEW.pdf` in that folder (one page, with an example row).
3. **Return:** the reviewer fills `corrections.csv` (open it in Google Sheets; columns `book page | nearby words | book says | transcription says | note`) and downloads it as CSV. The owner saves it as `sources/npc3/corrections_returned.csv`, then runs `/kamma:2-do 20261207_npc3_transcription` in a Claude session (Phase 7).

### Files touched
`sources/npc3/pages/{p028,p033,p034,p039,p054,p066,p085}.md`; `kamma/threads/.../{pilot_errors,plan,handoff}.md`; regenerated `sources/npc3/npc3.md`, `temp/npc3/{flags.tsv,ratios.tsv,review_pack/}`. Zoom crops only in the session scratchpad. No scripts or `docs/` changed. No commits.

### Validation
- `report`: 0 flags. `assemble`: 157 markers. `pack`: 7 parts, 157 sheets (`pdfinfo`), HOW-TO-REVIEW, corrections.csv. Fixes are present in `npc3.md` (grep).
- `uv run pytest tests/test_npc3_check.py -q`: 11 passed (baseline and after; no code changed).
- Not run: the full test suite (thread rule).
- Pre-existing: OCR ratio 0.000 for p121 and 0.010 for p040. Their archive OCR is unusable (Phase 1 pairing notes), so these pages get no `ocr` check.

### Owner decision — 2026-12-07: option (a)
Owner chose (a): add the missing printed rules on p001–p071 and italicise the 28 roman labels before upload, in a **new Claude session** (Sonnet subagents). Task 6.3 in `plan.md` has the exact steps. Start with `/kamma:2-do 20261207_npc3_transcription`. Upload only after 6.3 is done and the pack has been rebuilt.

### 6.3 round 1 launched — 2026-12-07: 5 rule agents on p001–p009, p010–p018, p019–p027, p028–p036, p037–p045 (baseline: rules only in p028, p034, p039, p054, p066 = 6; 28 roman labels in 6 files; report 0 flags; tests 11 passed). Round 2 = p046–p054, p055–p063, p064–p071, labels agent.

### 6.3 round 1 done — 2026-12-07: all 5 agents reported; files edited, none missing. Rules added: p001–p009: 11 (p001 3, p002 2, p003 2, p004 2, p007 1, p009 1); p010–p018: 1 (p018); p019–p027: 9 (p020, p021, p022, p024 1 each, p026 2, p027 2); p028–p036: 4 (p029, p030, p032, p035; p028/p034 checked ok); p037–p045: 5 (p037, p041, p042, p043, p045; p039 checked ok). NOTICED — NOT TOUCHING: p045 `dakkhisśatha` may read `dakkhis-satha` on the scan (for the human review). Next: round 2 p046–p054, p055–p063, p064–p071, labels.

### 6.3 round 2 done; task 6.3 complete — 2026-12-07 (Sonnet 5.5 session with Sonnet subagents)
Round 2: rule agents p046–p054 (3 added: p046, p048, p052; p054 checked ok), p055–p063 (8: p056 2, p058 2, p060 1, p062 2, p063 1), p064–p071 (6: p064, p067, p068 ×2, p069, p070; p066 checked ok), plus a labels agent: **28 labels italicised** (p084 7, p105 2, p106 2, p129 10, p130 4, p131 3). The labels agent viewed full-page scans only (no zoom); I confirmed p129 on the scan: italic letters, so the change is right.

**Totals:** 46 rules added on p001–p071 (agent summary lines for p019–p027 and p064–p071 said 9 and 7; the per-page lists and the files give 8 and 6). Pages p001–p071 now hold 52 `---` lines (6 earlier + 46).

**Validation:** `grep -c '^---$'` per page matches the agents' per-page counts; the label `grep -P` finds 0 plain labels in the 6 files and 28 `(*x*)`; no `<` in page files; `report` 0 flags; `assemble` 157 markers; `pack` 7 parts, 157 sheets (`pdfinfo`), HOW-TO-REVIEW, corrections.csv. Spot check against scans: p026 (2 rules), p062 (2), p068 (2) match the printed rules. Rule positions on all other pages are the agents' reading of the scans, not re-checked by me. Not run: tests (no code changed), full suite (thread rule).

**NOTICED — NOT TOUCHING:** p045 `dakkhisśatha` may read `dakkhis-satha` on the scan (for the human review).

### Next: owner
Review pack is rebuilt and ready: upload the whole folder `temp/npc3/review_pack/` (part_01–part_07.pdf, HOW-TO-REVIEW.pdf, corrections.csv). Return: reviewer's filled CSV saved as `sources/npc3/corrections_returned.csv`, then Phase 7. Phase 4.1 (wave 4 from `p150`) resumes only if the owner is satisfied with the first half. No commits.

Files touched: `sources/npc3/pages/` (rules in 33 files p001–p070; labels in p084, p105, p106, p129, p130, p131), `plan.md`, `handoff.md`; regenerated `sources/npc3/npc3.md`, `temp/npc3/{flags.tsv,ratios.tsv,review_pack/}`.

### Header change — 2026-12-07 (Sonnet 5.5)
Owner decision: sheet headers no longer show the PDF page (`pack` in `scripts/npc3_check.py`: "Book page 12", "Front matter 1"). Spec step 7 and plan 1.5 updated. ruff, pyright, pyrefly clean; `pytest tests/test_npc3_check.py` 11 passed (no test checked the header string). `pack` rebuilt: 7 parts, 157 sheets, headers checked in part_01 (Front matter 1, Front matter 3, Book page 2), 0 occurrences of "PDF page" in the parts. Upload folder unchanged: `temp/npc3/review_pack/`. No commits.

### ASCII typing option — 2026-12-07 (Sonnet 5.5)
Owner decision: HOW-TO-REVIEW gained an optional section for reviewers without a Pāli keyboard (Velthuis-style codes; `m'` = ṁ and `{ng}` = ŋ are my additions, not standard). `pack` rebuilt; HOW-TO-REVIEW still 1 page (viewed). Spec step 7/9 and plan 7.1 updated: Phase 7 decodes the codes, image decides. ruff, pyright, pyrefly clean; 11 tests passed. No commits.

### ASCII option adjusted — 2026-12-07
Owner: the book prints no ṃ (the p012 `samhi` dot is the one doubtful case, in open_flags.tsv), so the `.m` code was removed; `m'` for ṁ (dot above) and `{ng}` for ŋ stay (ṁ appears 345 times in 92 page files). Spec and plan 7.1 updated, `pack` rebuilt (HOW-TO-REVIEW 1 page), checks clean, 11 tests passed.

### p012 samhi settled — 2026-12-07
Owner confirmed on the PDF: p012 and p039 read `samhi` (no ṃ). The page files already had `samhi` (my earlier remark of `saṃhi` was wrong). The p012 open_flags row is removed and a resolved.tsv row added; `open_flags.tsv` now holds only p142 `[?]9`. `report` 0 flags, `assemble` and `pack` rerun (157 sheets).


## Prompts updated, ready for wave 4 — 2026-12-08 (Sonnet 5.5)

Owner decision: continue Phase 4 now, no waiting for the human review (plan → Scope change 2).

### Done
- `transcribe_prompt.md`: added "Printed rules" (`---` for short printed rules, italic roman labels) and "Working method" (zoom, crop prefix, report zooming) under Notes. The Rules section is untouched, so it still matches the spec word for word.
- `resolve_prompt.md`: added "Extra rules (learned in waves 1–3)" (every flag needs a row or fix, zoom all, prefixed crops, specific reasons, no rows for fixed words, specks, Bash-only appends).
- `plan.md`: Scope change 2. No script, page or `docs/` changes. No commits.

### Next: wave 4 (p150–p194) — fresh session, `/kamma:2-do 20261207_npc3_transcription`
1. Work out what is left from `pages.tsv` rows with no non-empty page file (139 rows, first `p150`).
2. 3 transcriber rounds, 5 agents x 3 pages (p150–p164, p165–p179, p180–p194). Use the prompt files as they are; add to each agent instruction: file names to do, "skip existing files", "write each page when finished". Wait for all five before the next round. Log a handoff line per round.
3. `uv run python scripts/npc3_check.py report`, then 3 resolver rounds (pages they did not transcribe). Run `report` after each round rather than trusting reports. Add a `resolved.tsv` row for any flag a fix raised. Check the Unicode of combining marks resolvers add (`grep -P '\x{0323}|\x{0307}'`).
4. Wave 4 handoff entry; then waves 5 and 6 in fresh sessions.
5. Baseline: `uv run pytest tests/test_npc3_check.py -q` (11 tests); never the full suite. If a usage limit pauses agents, resume them with SendMessage, never kill.

### Phase 4.1 wave 4 — round 1 — 2026-12-08: files written p150–p164 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. One `[?]`: p157 item 6(a) before ṭhitass’eva. Resolver attention list: p159/p160 transcriber judged bold from the full PDF page only (no crop); p154 likewise; p162 "2." bold weak; p159 rājā, nissajjítvā (acute), unmarked dots in hatthagataŋ/gantukāmā/upagacchi; p161 āgamma (dot under final a?); p150 pūjitā/mātāpitunnaŋ (ṭ or speck); p152 "among" blotted; p163 V̄. M.; p164 "Iti .pi" and item 7 Mahāsupina-Jātaka line. Next: round 2 p165–p179.

### Phase 4.1 wave 4 — round 2 — 2026-12-08: files written p165–p179 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. `[?]` used once: p167 21(b)(2) `[?]kena` (likely ekena). Bold: p165–p167 and p171 none (uniformly heavy); p172–p173, p168–p170, p174–p179 item numbers bold; p176/p178/p179 bold judged without a viewed PDF crop. Resolver attention: p165 `Athạ`, p166 māluṅkyaputta/huraŋ/pāsādassa, p170 Vaṭṭaka J., p173 Natṭhi/c’ettha, p175 dahissas’āttanaŋ/Theg., p176 oren, p179 Kīva/gītaŋ/Kudācanaṁ/vāta. Next: round 3 p180–p194.

### Phase 4.1 wave 4 — round 3 — 2026-12-08: files written p180–p194 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. No `[?]`. Wave 4 transcription done (p150–p194, 45 pages). Resolver attention: p183–p185 transcriber wrote combining marks for specks (T́iro, nip̣ajji, Tatiỵam, atthụ, affirmatioṇ): resolvers must check each against the scan and remove if not tight against the letter; p192 Maṅku (printed ń + stray dot), VipassI vs Vipassī; p189 Imáni, yyagghusabho; p190 sitṭing, vāretuŋ; p182 Khadiraṅqāra. Next: report, then resolver rounds.

### Phase 4.1 wave 4 — resolver round 1 (partial) — 2026-12-08: p153–p155 done (1 fix: p154 Raṭṭhapāla. -> Raṭṭhapāla, ; ~7/10 confidence, for human review); p162–p164 done (2 fixes: p163 `V. M.` -> `V̄. M.` (U+0304), p163 hand -> band, book typo, checked by me). Waiting on p150–p152, p156–p158, p159–p161.

### Phase 4.1 wave 4 — resolver round 1 done — 2026-12-08: p150–p164, 15 pages, 5 resolvers, 0 flags left. Fixes: p154 Raṭṭhapāla. -> Raṭṭhapāla, (~7/10, human review); p159 paṭiṭṭhitaṭṭhāne -> patiṭṭhitaṭṭhāne; p160 karissanti -> karissantī (row added by me); p161 resolver added a dot under āgamma: I viewed the crop, it is a detached speck, reverted; p163 V. M. -> V̄. M. (U+0304) and hand -> band (book typo, I checked the crop). Open: p157 `[?]` before ṭhitass’eva (open_flags.tsv). p150–p152, p153–p155, p156–p158, p162–p164: no other fixes. Next: resolver round 2 p165–p179.

### Phase 4.1 wave 4 — resolver round 2 done — 2026-12-08: p165–p179, 5 resolvers, 0 flags left after I added rows for fix-raised flags (p167 ekena, p175 āttānaŋ). Fixes: p167 `[?]kena`->ekena, vematattatā->vemattatā; p170 `212-215`->`212 215` (PDF shows a gap, scan a speck; human review); p175 dahissas’āttanaŋ->dahissas’āttānaŋ; p177 sihasamo->sīhasamo; p179 vāta->vȧta (dot above the a, U+0307; I did NOT view the crop, check in human review). Doubtful for human review: p170 `Sakko ca` (prints like `oa`, worn c), p179 nārānaŋ (macron kept, stroke faint). No open flags added. Next: resolver round 3 p180–p194.

### Phase 4.1 wave 4 — resolver round 3 — 2026-12-08: resolvers for p180–p194 (5 agents). Fixes: p182 uṭṭhāsīti -> uṭṭhāsī ti; p183 T́iro -> Tiro and p185 affirmatioṇ -> affirmation (stray marks removed); p186 caranti ti -> carantī ti; p190 sitṭing -> sitting. 0 open. I added rows for fix-raised flags (p182 uṭṭhāsī, p186 carantī). One resolver ran `sed -i '$d'` on resolved.tsv (breaks append-only); file checked well-formed afterwards.

## Phase 4.1 wave 4 complete — 2026-12-08 (Sonnet 5.5 session with Sonnet subagents)

Next: **Phase 4.1 wave 5** (p195–p239). Fresh session: `/kamma:2-do 20261207_npc3_transcription`. Work out what is left from `pages.tsv` rows with no non-empty page file (94 rows left, first `p195`), never from memory.

### State
- 202 page files (22 pilot + 45 × 4). Wave 4 = p150–p194, transcribed in 3 rounds (5 agents × 3 pages) and resolved in 3 rounds. `report`: **0 flags left**. Wave 4 raised 1,376 flags (479 `unknown`, 897 `ocr`) before resolution.
- `open_flags.tsv`: p142 `[?]9`, p157 `ṭhitass` (the `[?]` before ṭhitass’eva in 6(a)).
- Fixes by resolvers (≈20 in ~1,376 flags): p154 Raṭṭhapāla. -> Raṭṭhapāla, (~7/10); p159 patiṭṭhitaṭṭhāne; p160 karissantī; p163 V̄. M. (U+0304) and hand -> band (book typo, I checked); p167 [?]kena -> ekena, vematattatā -> vemattatā; p170 `212-215` -> `212 215` (PDF shows a gap, scan a speck); p175 āttānaŋ; p177 sīhasamo; p179 vāta -> vȧta (dot above a, U+0307; I did not view the crop); p182 uṭṭhāsī ti; p183 T́iro -> Tiro; p185 affirmation; p186 carantī ti; p190 sitting. I reverted p161 āgammạ to āgamma (detached speck, I viewed the crop).

### Doubtful for the human review
p154 `Raṭṭhapāla,` (comma or full stop); p170 `212 215` (hyphen?) and `Sakko ca` (prints like `oa`); p179 `vȧta` and `nārānaŋ` (faint stroke); p183 `nip̣ajji`, `Tatiỵam` and p184 `atthụ` (dots kept as tight); p189 `Imáni` (acute kept); ṁ in p189 `Puratthaṁ`, p190 `Puretaraṁ`, p191 `Bhūtapubbaṁ`; p187–p188 line-end hyphens (`gāmanigama-rājadhāniyo`, `bhatta-vissagga-karaṇatthāya`); p188 `yad’ idaŋ` (space?); p157 and p142 `[?]`; p159 `hatthagataŋ`, `gantukāmā`, p161 `tidhā` (possible dots, left plain).

### Lessons for wave 5
- Resolvers again confirm almost everything; the Phase 6 spot check is the real accuracy test.
- Add "a dot well below the baseline or detached is a speck" to the resolver instruction (done in round 2/3; keep it), and tell resolvers to name the helper script and crops with their file prefix.
- Tell resolvers never to edit `resolved.tsv` except by append (one broke this once).
- Always check a resolver's combining-mark additions (grep U+0323/0301/0307/0304) and view the crop.
- Fix-raised flags need a coordinator row (p160, p167, p175, p182, p186 this wave).
- Transcribers: p159, p160, p154, p176, p178, p179 judged bold from the full PDF page only; bold is the weakest point.

### Files touched
`sources/npc3/pages/p150–p194.md` (45), `sources/npc3/{resolved.tsv,open_flags.tsv}`, `temp/npc3/{flags.tsv,ratios.tsv,todo.txt,zoom/}`, `handoff.md`. No script, `docs/` or plan changes (plan 4.1 stays open). No commits.

### Validation
All 45 wave 4 files non-empty, no `<`; `report` rerun leaves 0 flags; `uv run pytest tests/test_npc3_check.py -q` 11 passed at start. Not run: full test suite (thread rule); wave pages against images by me (Phase 6 does that).

### Phase 4.1 wave 5 — round 1 — 2026-12-08: files written p195–p209 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. No `[?]`. Bold: p207–p209 judged uniformly heavy (no bold; p208–p209 checked on full PDF render only); others item numbers bold. Resolver attention: p195 ṁ/ŋ; p196 pāṭikaṅkhā; p197 Āvī; p198–p200 o-like c (āgaccheyyāti, paccupaṭṭhitaŋ, gacchati), karisa/karīsa; p201 Vaṭṭaka/gāthaṭṭhakathā dots, Godhika- hyphen; p203 Setavyaŋ, saṅgamma; p205 aṭṭhā accent, Kicchena, niccaŋ; p207 Accasarā, accagamā; p208 taŋ dot; p209 saṃañchasi, Pācittiyapāḷi. Next: round 2 p210–p224.

### Phase 4.1 wave 5 — round 2 — 2026-12-08: files written p210–p224 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. No `[?]`. Bold: item numbers only; p211–p218 and p213–p215 bold judged from full PDF page only (no PDF crop). Resolver attention: p210 "Yan. nūnāhaŋ"; p211 ṁ forms, Pārājikapāli ḷ; p212 paṭisṇāti (no u), Pācittiyapāḷi; p213 nigacchasi, Pāṇīyathālakaŋ; p214 anattamanā accent, avatthāsi, ujjavimsu; p215 Ghaṭīkāra, āraññakaṅgaŋ; p216 ṇun, hadāmi; p217 bharīyāya, footnote bold?; p218 Etāñaŋ, Mahārāja; p220–p221 vuṭṭāpesi/vuṭṭhāpesi, Cakkasamārūḷha; p221 Aññatarasmiŋ; p222 Thambhaṁ, Theg. v.; p223 Dassukhila; p224 Paccāhāraṁ. Next: round 3 p225–p239.

### Phase 4.1 wave 5 — round 3 — 2026-12-08: files written p225–p239 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. No `[?]`. Wave 5 transcription done (p195–p239, 45 pages). Bold: item numbers bold on p228–p233; none on p225–p227, p234–p239 (uniformly heavy); p229, p232, p235–p236, p239 bold from full PDF page only. Resolver attention: p237 first letters of Codaka/Cheka/Jaya/Jala clipped by scan edge (PDF only); p225 Paṇo·paṇaviyā; p226 saddhiŋ/bhikkhuŋ; p227 māyākāro; p228 maccho; p230 Pārajikapāḷi, Poṭṭhapāda, gahapati; p231 puṭṭhā; p232 samodaḥitvā; p233 aññe; p234 bakuka, Patikkama; p235 disappearance; p236 Pāra; p238 ṁ forms; p239 Paticchanna, Vaḍḍhati. Next: report, then resolver rounds.

### Phase 4.1 wave 5 — resolver round 1 — 2026-12-08: resolvers for p195–p209 (5 agents, 509 flags, all zoomed; paused once by the 5-hour limit and resumed via SendMessage, no work lost). Fixes: p205 aṭṭhā→aṭṭhà (grave accent printed; I viewed crop p205_g, confirmed); p207 paṭigganhāti→paṭiggaṇhāti (not viewed by me). 0 open. I added rows for both fix-raised flags. p195–p209: 0 flags left. Doubtful for human review: p197 Āvī (macron on final i), p198–p200 o-like c (āgaccheyyāti, paccupaṭṭhitaŋ, gacchati kept as cc/cch, 6/10), p207 "unwilling" (resolver saw ŋ-like g), p203 vihariŋsu (bar over first i?), p201 Godhika- line-end hyphen joined. Next: resolver round 2 p210–p224.

### Phase 4.1 wave 5 — resolver round 2 — 2026-12-08: resolvers for p210–p224 (5 agents, 581 flags, all zoomed). Fixes: p210 olokeyyaṃ→olokeyya (unflagged neighbour; I viewed crop p210_c1: a dot tight under the a, no ṃ); p213 Pāṇīyathālakaŋ→Pānīyathālakaŋ (I viewed crop p213_c2: plain n); p214 ujjavimsu→ujjaviṁsu; p215 Uttiṇaṁ→Uttiṇam (heading and quote). 0 open. I added rows for the fix-raised flags (p213, p214, p215) and p221 vuṭṭhāsi. p210–p224: 0 flags left. Doubtful for human review: p210 "Yan. nūnāhaŋ" (stray dot or full stop), p217 bharīyāya (damaged macron on second i), p218 Mahārāja (bump at foot of M), p221 Aññatarasmiŋ (dot under ñ/a junction, not assigned), p223 Dassukhila (speck above a), p216 ṇun / completly (book typos kept). Resolvers left junk/duplicate rows in resolved.tsv (harmless). Next: resolver round 3 p225–p239.

### Phase 4.1 wave 5 — resolver round 3 — 2026-12-08: resolvers for p225–p239 (5 agents, 385 flags, all zoomed). Fix: p235 disappearance.→disappearanco. (unflagged word; I viewed the scan and PDF render: clear o, book typo). 0 open. I added rows for the fix-raised flag (p235) and a lost row (p227 tattaŋ, zoom checked). p225–p239: 0 flags left.

## Phase 4.1 wave 5 complete — 2026-12-08 (Sonnet 5.5 session with Sonnet subagents)

Next: **Phase 4.1 wave 6** (p240–p289, 49 pages; no p284), run in this same session on the owner's instruction (plan said one fresh session per wave). Work out what is left from `pages.tsv` rows with no non-empty page file (49 rows, first `p240`).

### State
- 247 page files (22 pilot + 45 x 5). Wave 5 = p195–p239. `report`: **0 flags left**. Wave 5 raised 1,475 flags (482 `unknown`, 993 `ocr`) before resolution. `open_flags.tsv`: p142 `[?]9`, p157 `ṭhitass`.
- Fixes by resolvers (about 8 in ~1,475 flags): p205 aṭṭhā→aṭṭhà (grave accent printed, I viewed the crop); p207 paṭigganhāti→paṭiggaṇhāti; p210 olokeyyaṃ→olokeyya (I viewed the crop); p213 Pāṇīyathālakaŋ→Pānīyathālakaŋ (I viewed the crop); p214 ujjavimsu→ujjaviṁsu; p215 Uttiṇaṁ→Uttiṇam (heading and quote); p235 disappearance→disappearanco (book typo, I viewed).
- Usage limit (5-hour) hit once in resolver round 1; all five agents resumed with SendMessage, no work lost.

### Doubtful for the human review
p210 "Yan. nūnāhaŋ" (stray dot or full stop); p197 Āvī (macron on final i); p198–p200 o-like c (āgaccheyyāti, paccupaṭṭhitaŋ, gacchati kept as cc/cch, 6/10); p201 Godhika- line-end hyphen joined; p203 vihariŋsu (bar over first i?); p207 "unwilling" (resolver saw ŋ-like g); p217 bharīyāya (damaged macron); p218 Mahārāja (bump at foot of M); p221 Aññatarasmiŋ (dot at ñ/a junction, not assigned); p223 Dassukhila (speck above a); p226 āmattikāpaṇa (tiny raised dot, maybe āmattikā·paṇa as in p225 Paṇo·paṇaviyā); p227 māyākāro (dot tight below r); p232 samodaḥitvā (dot at h/i junction); p236 Pāra (speck, 7/10); p237 Jīvanta macron not zoomed; p216 ṇun and completly (book typos kept).
- **Bold conflict on glossary pages:** the p237–p239 resolver says Pāli headwords on p237 are bold italic on the PDF render; the p234–p236 resolver found no bold, and I saw none on p235. Transcribers wrote no bold on p234–p239. Check p237–p239 in Phase 6 or the human review; a global change if needed.
- Item numbers: bold on p195–p224 and p228–p233; not bold on p225–p227 (resolver confirmed on the PDF render).

### Lessons for wave 6
- Resolvers left junk or duplicate rows in `resolved.tsv` when told to append only; harmless. Always run `report` after a round: one row was lost on p227 (denied append) and showed up only there.
- Tell resolvers explicitly: no junk or duplicate rows.

### Files touched
`sources/npc3/pages/p195–p239.md` (45), `sources/npc3/resolved.tsv`, `temp/npc3/{flags.tsv,ratios.tsv,zoom/}`, `handoff.md`, `plan.md`. No script or `docs/` changes. No commits.

### Validation
All 45 wave 5 files non-empty, no `<`; `report` leaves 0 flags; `uv run pytest tests/test_npc3_check.py -q` 11 passed. Not run: full test suite (thread rule); wave pages against images by me (Phase 6 does that).

### Phase 4.1 wave 6 — round 1 — 2026-12-08: files written p240–p254 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. No `[?]`. Wave 6 pages are the vocabulary glossary: p240–p242 are 2-column tables (empty header), p243–p254 plain entry paragraphs/lists (left column then right); no bold anywhere (uniformly heavy type; transcribers saw headwords italic at the weight of the glosses). Open questions for resolvers: p254 trust-worthy hyphen (line-end or real?); p251 Āhundarika/Isipabbajjā comma spacing normalised; p246 Anuṭhita, Anuparịvattati; p248 Amanāpa; p249 Avassaṁ/Avelā overprinted; p252 Uttariṁ; p243 bold may be needed (transcriber first wrote bold italic, then plain italic); layout inconsistency tables vs lists to settle. Next: round 2 p255–p269.

### Phase 4.1 wave 6 — round 2 — 2026-12-08: files written p255–p269 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. No `[?]`. Same vocabulary layout (one paragraph per entry, plain italic, no bold; extra consistency instruction given). Resolver attention: p254 trust-worthy hyphen; p257 "Ghamma,. nt." normalised and "butcher.—sūna" dash spacing; p261 "shame ! fie !" space kept before ! while spaces before ; dropped (check rule); p261 ill-thatched/river-mouth hyphens; p265 sub-division hyphen; p265–p266 pr.p. final stop normalised; p267 moon·stone/milk·rice raised dots written as hyphens; p258 Caṇḍāla swash first letter; p268 Parivāratthâya circumflex; p269 ¼ fraction. Next: round 3 p270–p283, p285 (15 pages), then round 4 p286–p289.

### Phase 4.1 wave 6 — round 3 — 2026-12-08: files written p270–p283, p285 (15); missing: none. 15/15 non-empty, no HTML. No page mismatches. No `[?]`. p285 is the INDEX OF IMPORTANT AND OBSCURE WORDS (bold roman entries, `# INDEX…`, `---`), not vocabulary; p286–p289 expected to be index pages. Resolver attention: p283 Hiraññā (long ā typed? print may read Hirañña); p280 right-hand line ends not zoomed; p276 Vāsaṁ u·pagacchati raised dot vs p278 Sakaṭa·mukha; p272 Mahabbhayı dotless ı, Mata,nt./Mattā,f. spacing, Phenuddehakaṁ,ad. spacing, naṭure/esṭeemed glyph flaws; p275 Lomakūpa ",, m."; p274 Rājagahaka dot under g; p277 removed.. double stop. Next: round 4 p286–p289 (index pages), then report and resolver rounds.

### Phase 4.1 wave 6 — round 4 — 2026-12-08: files written p286–p289 (4); missing: none. 4/4 non-empty, no HTML. Wave 6 transcription done (p240–p289, 49 pages; all 296 rows now have a page file). Index pages p285–p289 are bold entries, one paragraph each (p286–p287 67 entries, p288 68, p289 59); p289 ends with Hehiti 15., left column Sammati 232., rest blank, no colophon. Bold on index pages judged from full PDF view only. Resolver attention: p286 Upapajji 74. . stray stop, Ujjhati 215 / Okappaniya 218 / Timirāyati 86 digits, Uddhaŋmukha; p288 Pacchāliỵa, P̣ittaŋ bhindati, Maṅku; p289 Seỵyathīdaŋ, Vaṭṭatī bar, Sañjambhariŋ. Next: report, then resolver rounds for wave 6.

### Phase 4.1 wave 6 — resolver round 1 — 2026-12-08: resolvers for p240–p254 (5 agents, ~340 flags, all zoomed). Fixes: p241 distasteful.→distasteful.. (second smaller stop; resolver says revert if it is a speck); p244 Aṭṭiyati→Aṭṭīyati; p246 Anuṭhita→Anuṭṭhita; p248 Abhinippahajjati→Abhinipphajjati; p250 `Āgatāgama, a.`→`Āgatāgama,a.`, p251 `Āhundarika, a.`→`Āhundarika,a.` and `Isipabbajjā, f.`→`Isipabbajjā,f.` (print tight after the comma, restored on my instruction); p251 Āhāriyati→Āhārīyati; p252 `Upayāti, v.`→`Upayāti. v.` (book prints a stop); p254 trust-worthy→trustworthy (line-end split). 0 open. I added rows for fix-raised flags (p241 Asādu, p246, p250, p251 x2). p240–p254: 0 flags left.

- **BOLD DECISION NEEDED (vocabulary pages p240–p283):** resolvers disagree. The p243–p245 resolver, and my own crop of the p243 PDF render (temp/npc3/zoom/p243_coord_bold.png), show headwords (Akatattā, in. / Akari, akā, akāsi, v.) clearly darker and thicker than the roman glosses, i.e. bold italic. The p240–p242, p246–p248 and p252–p254 resolvers, and all transcribers, judged plain italic; the p249–p251 resolver could not tell. If the headwords are bold italic, every vocabulary page (p243–p283, plus the tables p240–p242) needs the headword span changed from `*...*` to `***...***`. Do not change page files one by one: one dedicated pass after the owner decides.
- **Spacing decision needed:** where the print has no space after the comma before the abbreviation, I told the p249–p251 resolver to restore the print (3 entries: p250 Āgatāgama, p251 Āhundarika, p251 Isipabbajjā). The pilot treats spacing before ; : ? as typesetting to drop; the owner may prefer one uniform rule.
- Other items for the human review: p248 Amanāpa stroke over m/a; p248 the m. after Ayyaputta roman or italic; p245 half vs another fraction (7/10); p244 star-va-tion tick; p252–p254 comma outside the italic vs p243–p251 inside; p241 distasteful.. second stop.

Next: resolver round 2 p255–p269.

## 2026-12-08 — Phase 4.1 wave 6 — resolver round 2 (p255–p269)
- 5 Sonnet resolvers on 3 pages each; `report` shows 0 flags for p255–p269; no combining marks left.
- Fixes: p257 Gūthakaḷala→Gūthakalala (7/10, human review), p257 `Ghamma,. nt. heat,` (printed punctuation restored); p258 Ciccitāyati→Cicciṭāyati; p260 Tāva/Tāvade/Tāvad eva/Tāva-mahanta/Timirāyitatta → breve ă (curved mark; Tāvatā, Tādisaka keep macron); p261 Dadamāna→Dadamāṇa; p263 Narasārathi→Narasārathī; p268 moon·stone, p269 milk·rice (raised dot).
- Coordinator rows added in resolved.tsv for fix-raised flags (Gūthakalala, Tăva, Tăvade, Tăvad, Timirăyitatta, Dadamāṇa, Narasārathī).
- Bold check: p255–p269 all plain italic (confidence ~6/10); only p243 shows bold-italic contrast. Owner decision still open.
- Human-review doubts: p257 Ghaṭanta may be Ghaṭaṇta (two dots); p260 book Tuṇhībhăva (curved breve on second ā) transcribed Tuṇhībhāva — unflagged, not changed; p259 resplendant kept as printed; p267 Pabbatāyati dot under y; p269 Pādaṅguṭṭha single dot.
- Next: round 3 (p270–p283, p285), round 4 (p286–p289).

## 2026-12-08 — Phase 4.1 wave 6 — resolver round 3 (p270–p283, p285)
- 5 Sonnet resolvers on p270–272, 273–275, 276–278, 279–281, 282/283/285; `report` leaves 0 flags for p270–p285 (flags remain only for p286–p289, round 4).
- Fixes: p276 `Vāsaṁ u·pagacchati` (raised dot printed); p279 Samirati→Samīrati, Sapatti→Sapattī; p283 Hiraññā→Hirañña, Heṭṭhābhāga→Heṭṭābhāga; p285 Aviciŋ→Avīciŋ. Coordinator rows added for Vāsaṁ, pagacchati, Heṭṭābhāga, Avīciŋ.
- Confirmed as printed: p277 `removed..`, p278 `Sakaṭa·mukha`, p272 dotless ı in Mahabbhayı, p275 Lomakūpa single comma (+speck), book typos (apithet, celebate, dissention, earthern, facinating, cyphers, cloude-like, crystles, ahs., imancipated, boggie).
- BOLD CHECK (vocabulary headwords): p270 plain (5/10), p271 leans bold (5/10), p272 bold (6/10), p273–p275 bold (6–7/10), p276–p278 plain (6–7/10), p279–p281 plain (6–8/10), p282–p283 plain (8/10). Split evidence, low confidence; owner decision open (see wave 6 round 1 note). p285 index entries bold (9/10).
- Tight comma (no space after comma) printed: p270 Phenuddehakaṁ,ad.; p272 Mata,nt., Mattā,f. — page files keep a space; part of the open spacing-rule decision (also p250, p251, p263).
- Human-review doubts: p278 faint stroke before `-organized`; p276/p277 mid-height dot in p.p./pr.p.; p285 `Alaṁ 169.—kammaniya ;` space before semicolon.
- Next: round 4 (p286–p289).

## 2026-12-08 — Phase 4.1 wave 6 complete; Phase 4 complete
- Round 4 (p286–p289, 2 resolvers): one fix, p287 Ciccitāyati→Cicciṭāyati (row added); all index entries bold on the print; digits checked.
- Phase 4.2 check: missing page files 0 (296 files for 296 rows); `report` 0 flags; open_flags.tsv holds only p142 `[?]9` and p157 `ṭhitass`; `uv run pytest tests/test_npc3_check.py -q` 11 passed. Combining marks left only where printed (p288 P̣ittaŋ).
- OWNER DECISIONS OPEN: (a) bold headwords on vocabulary pages p240–p283: evidence split (p243 clearly bold; p272–p275 bold-leaning; p255–p270, p276–p283 plain); one dedicated pass after the owner decides, e.g. from the Phase 6 sample. (b) uniform rule for tight spacing after commas (printed tight on p250, p251, p263, p270, p272; page files vary) and for space before "!". (c) hyphen/middle-dot conventions (moon·stone, milk·rice, u·pagacchati, Sakaṭa·mukha), comma outside/inside italics on p252–p254, p241 `distasteful..` and p277 `removed..` (kept as printed).
- Next: Phase 5 (assemble/pack on the full set), Phase 6 spot check, Phase 7.

## Phase 5 full-set repeat (5.3-5.4) complete - 2026-12-09 (Sonnet 5.5, on the owner's instruction; Phase 5 is Fast tier)

Next: **Phase 6 repeat (Pro tier, Opus)**: spot check 5 non-pilot pages from pp. 150-289 (more if >5 errors), fix and log under "Final spot check" in `pilot_errors.md`, then `assemble` and `pack`. Settle the open owner decisions first or alongside: (a) bold vocabulary headwords p240-p283, (b) tight spacing after commas, (c) hyphen/middle-dot conventions.

### State
- `report`: 0 flags. `assemble`: `sources/npc3/npc3.md` has 296 markers, same order as `pages.tsv` (diff checked). `pack`: part_01-part_12, HOW-TO-REVIEW.pdf (1 page), corrections.csv (header only) in `temp/npc3/review_pack/`.
- Sheet count: 316 by `pdfinfo` (parts 01-10: 25 each; part_11: 30; part_12: 36). The extra 20 are continuation sheets for dense glossary/index pages p243-p289 whose right-hand text overflows. Headed sheets: 296 (25 + 25 in part_11, 21 in part_12). Not a bug in content; the plan's "296 sheets" expectation was wrong for these pages. A reviewer sees a headerless continuation sheet after the page.
- Sheet checks (image vs text, same page): part_03 sheet 10 = Book page 52 ok; part_09 sheet 5 = Book page 197 ok; part_11 sheet 25 = Book page 262 ok.
- Tests: `uv run pytest tests/test_npc3_check.py -q` 11 passed (baseline). No code changed. Not run: full suite (thread rule).
- Upload not ready until Phase 6 repeat: part_08 onward is the new second upload.

### Files touched
`plan.md` (5.3, 5.4), `handoff.md`; regenerated `sources/npc3/npc3.md`, `temp/npc3/{flags.tsv,ratios.tsv,review_pack/}`. No scripts or `docs/` changes. No commits.

## Phase 6 repeat complete (second half) — 2026-12-09 (Pro session, Opus 5.5)

Next: **owner decisions (a)–(c)**, then upload of the second half; Phase 7 when corrections come back.

### 6.4 spot check
- 5 random pages from pp. 150–289 (seed 20261209): p220, p223, p245, p257, p289. **0 errors.** Full notes: `pilot_errors.md` → "Final spot check — second half". Phase 6 ran on Opus, independent of the Sonnet transcribers/resolvers.
- `report` 0 flags; `assemble` 296 markers. No page file changed, so `pack` was not rerun; `temp/npc3/review_pack/` from Phase 5.3 is current.

### Owner decisions, with evidence
- **(a) Bold vocabulary headwords (p240–p283): recommend no change (plain italic), 8/10.** On the PDF render of p245, p257 and the p243 crop, headwords have the same weight as the italic abbreviations (*in.*, *v.*, *nt.*, *pr.p.*). The italic face is darker than the roman, which is why resolvers split.
- **(b) Tight spacing after commas:** no new evidence (no case on the sampled pages). Still open.
- **(c) Raised dots:** p220 `city·belle` is written `city-belle`; wave 6 pages write `·` (moon·stone, milk·rice, u·pagacchati, Sakaṭa·mukha). If the owner wants `·` throughout, pp. 1–239 need a search pass; not done.
- New doubts for the human review: p245 `Addhagghanaka, a.` (mark over h, `a:`), p289 `Vaṭṭatī` (displaced bar).

### 6.5 For the owner: upload and return
1. **Upload** `temp/npc3/review_pack/` (second upload = `part_08.pdf` onward; parts 11–12 contain headerless continuation sheets for dense glossary/index pages), plus `HOW-TO-REVIEW.pdf` and `corrections.csv`.
2. **Instructions:** `HOW-TO-REVIEW.pdf`.
3. **Return:** filled CSV saved as `sources/npc3/corrections_returned.csv`, then `/kamma:2-do 20261207_npc3_transcription` (Phase 7, Claude session).

### Files touched
`pilot_errors.md`, `plan.md` (6.4, 6.5 added and done), `handoff.md`; regenerated `sources/npc3/npc3.md`, `temp/npc3/{flags.tsv,ratios.tsv}`. Zoom crops in the session scratchpad only. No page files, scripts or `docs/` changed. No commits.

### Validation
`uv run pytest tests/test_npc3_check.py -q`: 11 passed (baseline; no code changed). Full suite not run (thread rule).

---

## Side test saved: DeepSeek Flash vs Sonnet on 5 Pāli-heavy pages — 2026-12-08 (filed 2026-12-13)

Status: **complete, saved only.** No pipeline work done in this entry; nothing in `sources/npc3/`, `scripts/` or `docs/` changed. No commits.

- **Report:** `kamma/drafts/npc3-deepseek-vs-sonnet.md` (self-contained: method, sample, per-page errors, evidence, caveats, reproduce steps).
- **Sample:** p038, p048, p050, p082, p090 (seed `20261207`, top half by diacritic density from the 157 finished pages).
- **Artifacts:** DeepSeek transcriptions in `temp/npc3_deepseek/pages/`; 216 evidence crops in `temp/npc3_deepseek/zoom/` (both gitignored; page text not copied into the tracked report for copyright).
- **Result:** Sonnet's final files have 14 word/diacritic errors on these 5 pages (~1.6% of ~900 words; 9 are added macrons/dots the print lacks), 33 missed bold item numbers/quoted passages, 5 italic errors. All 14 were unflagged and the Phase 4 resolvers recorded 0 fixes on these pages.
- **DeepSeek first pass:** 13 errors, all caught and corrected by zoom before comparison; 0 known errors left. Model choice mattered less than the verification pass.
- **Recommendation carried in the report:** before Phase 6, a strict diacritic audit on Pāli-heavy pages (re-check *added* marks as well as missing ones) and a bold pass over item numbers against the PDF render.

No further action needed for this side test.
