# Spec: Faithful digital transcription of New Pali Course Part III

## Overview
Make an exact digital copy, in clean Markdown, of A. P. Buddhadatta, *The New Pali Course, Part III* (the "Higher Pali Course"; preface dated 20 Nov 1950, verified on the page image in Phase 3). No usable digital text exists. archive.org has only machine OCR, and in it the Pāli is wrecked ("Huveyyuq" for huveyyuŋ, "BrahmS" for brahmā).

This is stage 1 only: an untouched copy of the original. The later stages are out of scope:
- converting the course into repo format (`docs/apc*`);
- tracing `sources/3. Advanced Pāli Course/comm-final.docx` back to the book's exercises.

The final proofreading is done by a person with no repo access and no Pāli. They get a self-contained review pack on Google Drive and compare the book image with the transcription by eye.

## Terms
- **leaf:** one archive.org page image. Leaves are numbered 1–294.
- **PDF page:** one page of the owner's scan, `sources/New Pali Course Part 3 - Ven. A.P. Buddhadatta.pdf` (296 pages, camera photos, no text layer).
- **printed page:** the number printed in the book (1–289).

## What it should do
1. **Fetch and map** (`scripts/npc3_check.py fetch`). Download into `temp/npc3/` (gitignored), from archive.org item `the-new-pali-course-a.-p.-buddhadatta`, files named `The New Pali Course - Part III by A. P. Buddhadatta*`:
   - one processed JPG per leaf, `img/leaf<NNN>.jpg`: the JP2 archive is downloaded once and each leaf is reduced by half to the same size as archive.org's processed JPG;
   - the per-leaf OCR text, taken from the EPUB's `EPUB/page_<leaf>.html`;
   - `page_numbers.json`.

   Render every PDF page with `pdftoppm`. Pair leaves with PDF pages by comparing archive OCR text with Tesseract OCR of the PDF page, searching near the expected offset. Write `sources/npc3/pages.tsv` with the columns `file | leaf | pdf_page | printed_page | image`. A PDF page with no leaf (the cover, the preface's first page) gets its own row with the rendered PDF page as `image`.
2. **Transcription.** Claude Sonnet subagents read the images and write one Markdown file per page in `sources/npc3/pages/`:
   - `f01.md`, `f02.md`… for unnumbered front matter, in book order;
   - `p001.md`…`p289.md` for printed pages.

   Each agent takes a batch of 3 pages (5 in the first pilot; reduced in Phase 3 because each page now also needs the PDF render and zoom crops). All agents use one prompt file, `kamma/threads/20261207_npc3_transcription/transcribe_prompt.md`.
3. **Transcription rules: faithful text, reflowed.**
   - Keep exactly as printed: the words, spelling, capitals, numbering, bold and italic. Keep **ŋ** wherever the book prints it. Do not normalise it to ṃ.
   - Reflow paragraphs and rejoin words hyphenated across line ends.
   - Drop running heads such as "12 DECLENSION OF SANTA, ETC.".
   - Paradigms become Markdown tables. A brace grouping case labels (Dat./Gen.) becomes the label `Dat., Gen.`.
   - No raw HTML.
   - Write `[?]` for an illegible character.
   - Leave a sentence that runs onto the next page unfinished.
   - Invent nothing. Correct nothing, including the book's own typos.
4. **Automatic check** (`scripts/npc3_check.py report`). For each page file:
   - **(a) `ocr`:** a word-level comparison with the archive OCR. Both sides are folded to ASCII and lowercased, so the OCR's broken diacritics don't show up as differences.
   - **(b) `unknown`:** words found neither in `/usr/share/dict/words` nor in the DPD `lookup` table. Before looking up, map ŋ→ṃ, lowercase and strip punctuation. DB: `/Users/deva/Documents/dpd-db/dpd.db`, opened read-only.

   Output `temp/npc3/flags.tsv` with the columns `file | kind | word | context`, plus a per-page OCR similarity ratio.

   Tuned after the pilot (Phase 3): an `ocr` flag is kept only for a near-miss, i.e. a page word whose most similar OCR word in the same differing stretch has a `difflib` ratio ≥ 0.6 and differs from it. One-sided OCR garbage is no longer flagged. The pilot's 1,176 `ocr` flags were almost all garbage, and the resolvers rubber-stamped them, including three flags that pointed at real errors.
5. **Resolution.** A resolver subagent is a separate Sonnet agent, never the page's transcriber. It checks every flag against the image, and against the PDF page if the image is unclear. It then fixes the page file or records the word as printed in `sources/npc3/resolved.tsv`. Flags it cannot settle are listed in `sources/npc3/open_flags.tsv`.
6. **Assembly** (`scripts/npc3_check.py assemble`). Join the page files in `pages.tsv` order into `sources/npc3/npc3.md`. Put a plain marker line before each page: `[p. 12]` for printed pages, `[f. 1]` for front matter.
7. **Review pack** (`scripts/npc3_check.py pack`), written to `temp/npc3/review_pack/` for upload to Google Drive:
   - **`part_NN.pdf`:** up to 25 pages each, built with WeasyPrint. Each sheet shows one page: the book image on the left and the rendered transcription on the right, headed "Book page 12" (front matter: "Front matter 1"; no PDF page number, owner decision 2026-12-07). Flagged and open words are highlighted on the right. Every page is included.
   - **`HOW-TO-REVIEW.pdf`:** one page for someone with no Pāli. What to compare: marks above and below letters (ā ī ū ṭ ḍ ṇ ḷ ñ ṅ), the hooked ŋ, bold and italic, numbering, missing or extra words, table cells. An optional section lets a reviewer without a Pāḷi keyboard type plain-letter codes (Velthuis-style: `aa ii uu`, `.t .d .n .l`, `~n`, `"n`, plus `m'` for ṁ and `{ng}` for the hooked ŋ). What to ignore: line breaks, rejoined hyphenation, dropped running heads, the space the book sets before ; : ? and inside quotation marks (dropped in the transcription, see `transcribe_prompt.md`).
   - The rendered transcription shows the book's own item numbers (Markdown would otherwise renumber lists 1, 2, 3…).
   - **`corrections.csv`:** headers only: `book page | nearby words | book says | transcription says | note`. Opens in Google Sheets.
8. **Pilot first.** Run the pipeline on the front matter plus printed pages 1–14 (paradigm-heavy). Opus judges the result. The full run starts only if the pilot passes.
9. **Corrections** (after the human review). Apply the returned `corrections.csv`, checking each row against the image. Decode the optional ASCII codes from step 7 (never normalise ŋ to ṃ). Reassemble.

## Model tiers
- **Fast:** DeepSeek Flash, no subagents, no image reading. Scripts, downloads, checks, assembly, the review pack, applying corrections. Each Fast phase fits one fresh session and ends with a handoff note.
- **Claude:** a Claude session that launches Sonnet subagents. Transcription and resolution, because both need to read images.
- **Pro:** Opus. Pilot evaluation, prompt tuning, the final spot check. Analysis only.

## Assumptions & uncertainties
- **Verified (2026-12-07):**
  - The PDF has 296 pages and no text layer.
  - archive.org has 294 leaves. Leaf 7 = p.1, leaf 18 = p.12. The leaf set begins at the preface's second page (leaf 1); the PDF's page 2 is the preface's first page and has no leaf (the EPUB OCRs it as `page_0`). p.284 is missing from both the leaves and the PDF (PDF 291 = p.283, PDF 292 = p.285); the only leaf-less PDF pages are the cover and the preface's first page.
  - Leaf 18's processed JPG is the same photo as PDF page 20, cropped, straightened and black-and-white, without the facing page.
  - EPUB `page_20.html` = OCR of leaf 20 (p.14).
  - The book prints ŋ (p.12 "Saŋ, santaŋ").
  - DPD `lookup` keys use ṃ ("santaṃ" is found, "santaŋ" is not).
  - `sources/` and `temp/` are gitignored.
  - `/usr/share/dict/words` exists. The `weasyprint` and `markdown` packages are project dependencies. `pdftoppm` and `tesseract` (eng) are installed.
  - Leaf image source: the JP2 archive `…_jp2.zip` holds `_0000`–`_0294` (295 images; `_0000` is the cover). The archive.org per-leaf JPG endpoint (`…_jp2.zip/…_<NNNN>.jp2&ext=jpg&reduce=1`) returns the same processed scan at half size but is too slow to fetch 294 times (about 8 s each even with six workers), so `fetch` downloads the 205 MB zip once and reduces each JP2 locally with Pillow. Verified: leaf 18 from the zip is the same cropped, straightened, grayscale page as the endpoint's JPG, at 2891×4380 instead of 1446×2190.
- **Assumed, settled by `fetch`:**
  - the full leaf ↔ PDF page pairing (2 extra PDF pages expected: the cover plus p.284);
  - whether the processed JPG keeps macrons and the ŋ hook legible.
- **Uncertain:**
  - How noisy check (a) is on Pāli-heavy pages. The pilot sets the threshold.
  - Check (b) will flag correct proper names and rare forms. The resolver handles these.
  - Whether DeepSeek Flash can read images. The plan assumes not.
- **Copyright:** the author died in 1962. Keeping all output in gitignored `sources/npc3/` and `temp/npc3/` means nothing is published through the public repo.

## Constraints
- **Scope:** no changes to `docs/`, and no changes to existing files in `sources/`. The earlier trial `sources/New Pali Course Part 3 - Ven. A.P. Buddhadatta.md` (pp. 1–2) stays untouched.
- **Python and tests:**
  - New `.py` files start with a one-sentence purpose line and print through `tools/printer.py`.
  - Run `ruff check --fix`, `ruff format`, `pyright` and `pyrefly`.
  - Targeted tests only: `uv run pytest tests/test_npc3_check.py -v`. Never run the full suite.
- **Subagents:** Sonnet, each writing only its own page files, run in small rounds so a usage limit can't lose work. The rules are in plan → Architecture Decisions → Subagent rounds.
- **Network:** downloads go to archive.org only, without user details.

## How we'll know it's done
- Every row of `pages.tsv` has a non-empty page file.
- `report` has run on every page, and every flag is in `resolved.tsv` or `open_flags.tsv`.
- `sources/npc3/npc3.md` contains every marker, in `pages.tsv` order.
- The Opus spot check of 5 paradigm pages finds 0 errors, or the errors are fixed and logged.
- The review pack holds every page, `HOW-TO-REVIEW.pdf` and `corrections.csv`.

## What's not included
- Course pages in `docs/apc*`.
- `comm-final.docx` tracing.
- ŋ→ṃ normalisation, translation, annotation.
- Website publishing, committing the transcription.
- The human review itself.
