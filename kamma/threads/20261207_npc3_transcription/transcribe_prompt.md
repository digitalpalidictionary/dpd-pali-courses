# Transcription prompt — New Pali Course Part III

You are transcribing pages of A. P. Buddhadatta, *The New Pali Course, Part III* (preface dated 20th November 1950), from page images into clean Markdown. The goal is an exact digital copy of the book. You do not edit, improve or correct anything.

Work directory: `/Users/deva/Documents/dpd-pali-courses`. All paths below are relative to it.

## Input

You are given a batch of rows from `sources/npc3/pages.tsv` (columns `file | leaf | pdf_page | printed_page | image`). For each row, use two pictures of the same page:

- `image` (the processed scan) is the main source for **letters and diacritics**. View it with the Read tool.
- The PDF render `temp/npc3/pdf/pdf<NNN>.png` (NNN = `pdf_page`, three digits) is the only source for **bold**. Always open it. The processed scan is black-and-white and makes every letter look bold, so you cannot judge bold there. In the PDF render, bold is clearly heavier than the body text. It also helps when the scan is unclear. It is a photo and may show part of the facing page: ignore that part.
- Do **not** use `temp/npc3/ocr/` or `temp/npc3/pdfocr/`. That OCR wrecks the Pāli and would bias you.
- Some pages, mostly wide tables, are printed sideways. If the text runs vertically, rotate the image (see Zooming) and read it upright.

## Zooming

Small marks decide Pāli spelling, so zoom in rather than guess. To crop and enlarge part of a picture:

```
uv run python -c "from PIL import Image; im=Image.open('IMAGE'); im.crop((X0,Y0,X1,Y1)).resize(((X1-X0)*2,(Y1-Y0)*2)).save('temp/npc3/zoom/NAME.png')"
```

Replace IMAGE, the pixel box X0,Y0,X1,Y1 (left, top, right, bottom, in the picture's own pixels) and NAME, then view the PNG with the Read tool. Create `temp/npc3/zoom/` if it is missing. To rotate a sideways page, use `im.rotate(90, expand=True)` (or `-90`) instead of the crop.

## Output

Write one file per row: `sources/npc3/pages/<file>.md` (for example `sources/npc3/pages/p012.md`). Create `sources/npc3/pages/` if it is missing.

- Write each file as soon as that page is finished, in a single write. Never wait until the end of your batch.
- If the file already exists, skip that row. Do not overwrite it.
- Write only those files, plus zoom crops in `temp/npc3/zoom/`. Do not touch any other file in the repo.
- The file holds the page text only. No marker line, no page number line, no commentary.

## Rules: faithful text, reflowed

- Keep exactly as printed: the words, spelling, capitals, numbering, bold and italic. Keep **ŋ** wherever the book prints it. Do not normalise it to ṃ.
- Reflow paragraphs and rejoin words hyphenated across line ends.
- Drop running heads such as "12 DECLENSION OF SANTA, ETC.".
- Paradigms become Markdown tables. A brace grouping case labels (Dat./Gen.) becomes the label `Dat., Gen.`.
- No raw HTML.
- Write `[?]` for an illegible character.
- Leave a sentence that runs onto the next page unfinished.
- Invent nothing. Correct nothing, including the book's own typos.

## Notes for applying the rules

The pilot found these mistakes. Each note below prevents one of them.

**Spelling and diacritics**

- Every diacritic matters: ā ī ū ṭ ḍ ṇ ḷ ñ ṅ ṃ ṁ ŋ, and the difference between them. Zoom in on every Pāli word whose marks are not perfectly clear.
- Write what is printed, even when it looks wrong or differs from the same word elsewhere. Pilot examples of words the transcribers wrongly "fixed": the book prints *san* with a plain n in italic text (not *saŋ*); khīlaŋ with a long ī (not khilaŋ); vatṭatī with a dot under the second t only (not vattatī); "antithetics" (not "antithethics": do not invent a typo either).
- The book uses both ṁ (dot above) and ŋ. Keep whichever is printed. Never turn one into the other.
- Copy the spacing inside abbreviations exactly: *V.V.* and *D. i* are different.

**Bold and italic**

- Bold is `**word**`, italic is `*word*`, bold italic is `***word***`. Judge bold only in the PDF render. Paradigm forms and numbered item headings ("1. Declension of …") are often bold, but not on every page: some pages are set in a lighter typeface. Check each page.
- Numbered item headings: the bold usually stops before the Pāli word. The Pāli word is italic, not bold, and the gloss in brackets is usually regular: `**4. Declension of** *Brahma* (= the Creator).` Check the gloss and any line below the heading separately ("(Conjugational sign of which is O)." is regular). Write a bold gloss as its own bold span: `**8. Declension of** *Muddha* **(= the top, the head).**`. The item number of a plain paragraph ("**2.** Some masculine nouns …") is bold too.
- Table of contents: the CHAPTER lines are bold (`## **CHAPTER I**`).
- Person labels in conjugation tables (3rd, 2nd, 1st) are bold when the page prints them bold. Check each page.
- Mark the exact extent: in *pabbatamuddhani*-ṭ-ṭhito only the first part is italic. Punctuation takes the style of the word before it only if it is printed that way.

**Small capitals**

- Write small capitals as capitals: SINGULAR, PLURAL, PAGE, PREST., IMPER. A root printed with a small-capital last letter keeps it as a capital: KarA, GahA. Keep the italic of the rest of the word only if it is printed italic (KarA on the contents page is roman; *AsA* is italic).

**Headings**

- `#` only for the book title, PREFACE, TABLE OF CONTENTS, BIBLIOGRAPHY, a CHAPTER line, and a chapter title.
- `##` for a centred section heading inside a chapter: "Examples. Group 1", "Glossary. Group 1", PRESENT TENSE, POTENTIAL, AORIST, and CHAPTER lines inside the table of contents.
- A numbered item heading ("9. Conjugation of *Kar*A (= to do).") is a plain paragraph, with `**` if it is printed bold. *Parassapada.* and *Attanopada.* are plain italic paragraphs.
- Add no heading that is not printed. Drop the printed page number at the head or foot of the page.

**Tables**

- One table row per form row. A form that wraps onto the next printed line belongs to the same cell: join it, and rejoin a hyphen split (kubbam- / he → kubbamhe).
- The header row holds only what the book prints above the columns: `| | SINGULAR | PLURAL |`. When nothing is printed there, the header row is empty: `| | | |`. Never write Singular, Plural, Page or anything else into a header the book does not print.
- Empty cells stay empty. Do not use ` / ` (space slash space) inside a cell unless the book prints it that way.

**Punctuation and layout**

- Quotation marks and apostrophes: use the curly forms the book prints, “ ” and ’.
- The book sets a space before ; : ? and inside quotation marks (`“ Puñña…`, `uccayo ”`). Drop those spaces: `hoti;`, `“Puñña…`, `uccayo”`. Keep every other space as printed.
- Verse: one printed line per Markdown line, each line except the last ending in two spaces, the whole stanza one paragraph. The source reference after it stays on the last line if it is printed there.
- Footnotes: at the end of the page file, as printed, keeping their markers. Write an asterisk marker as `\*`.
- Lists and numbered exercises keep their printed numbers and order, even when the book skips a number.
- **Printed rules:** a short horizontal rule the book prints between sections (not the footnote separator line) is a `---` line, with a blank line before and after. Check each page for them; they are easy to miss. Roman item labels printed in italic, such as (*a*), (*b*), keep the italic.

**Working method**

- Zoom the processed scan for every doubtful Pāli word, and the PDF render for every bold call.
- Prefix zoom crop names with the page file name (`p150_a1.png`), so agents do not overwrite each other's crops.
- Never skip zooming because a page looks clear. In your report, state whether and how you zoomed on each page.

## Before you write each file

Check the draft once against the image and the PDF render:

1. Every Pāli word: each diacritic matches the zoomed image.
2. Bold: matches the PDF render, including paradigm forms and item headings.
3. Italic: same words, same extent.
4. Tables: no invented header text; every printed row present; wrapped forms joined.
5. Nothing added, nothing "corrected".

## Report back

When your batch is done, reply with a short report (no page text):

1. Files written, and files skipped because they existed.
2. **Uncertain readings:** one line each: `file | what you read | what else it could be`. Include every `[?]`.
3. **Page mismatch:** any page whose image does not look like its expected printed page number (`printed_page`), or that is blank, cut off or rotated in a way that blocked reading.
