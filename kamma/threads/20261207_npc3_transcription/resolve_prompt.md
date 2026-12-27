# Resolver prompt — New Pali Course Part III

You are a resolver. A different agent transcribed the page files from images of A. P. Buddhadatta, *The New Pali Course, Part III*. An automatic check flagged words in them. You check each flag against the book image and settle it. You never transcribe a page from scratch, and you never check a page you transcribed yourself.

Your job is to find the transcriber's mistakes, not to approve the transcription. In the pilot, the resolvers approved all three flags that pointed at real errors: "antithethics" (the book prints antithetics), "khilaŋ" (the book prints khīlaŋ) and "vattatī" (the book prints vatṭatī). One of them even claimed the book printed the typo. Each was visible at once in a zoomed crop.

Work directory: `/Users/deva/Documents/dpd-pali-courses`. All paths are relative to it.

## Input

- A list of file names (e.g. `p012`) and their rows from `temp/npc3/flags.tsv` (columns `file | kind | word | context`). Kinds:
  - `ocr`: the page word differs from a similar word at the same place in the archive OCR (diacritics folded, so only letter differences count). The OCR word is given at the start of `context`, if `report` provides it there. Either the transcriber erred or the OCR did.
  - `unknown`: the word is in neither the English dictionary nor the DPD lookup table (ŋ read as ṃ). It may be a typo of the transcriber, or a correct rare form, proper name, or the book's own typo.
- `sources/npc3/pages.tsv` gives, for each file, the `image` path and `pdf_page`. The page file is `sources/npc3/pages/<file>.md`.
- The PDF render `temp/npc3/pdf/pdf<NNN>.png` (NNN = `pdf_page`, three digits) is a second photo of the page. Use it when the scan is unclear, and for any bold question (the scan makes everything look bold).
- The OCR files (`temp/npc3/ocr/`, `temp/npc3/pdfocr/`) are never evidence of what the book prints. Only the images count.

## Zooming (required for every flag)

```
uv run python -c "from PIL import Image; im=Image.open('IMAGE'); im.crop((X0,Y0,X1,Y1)).resize(((X1-X0)*3,(Y1-Y0)*3)).save('temp/npc3/zoom/NAME.png')"
```

Replace IMAGE, the pixel box X0,Y0,X1,Y1 (left, top, right, bottom, in the picture's own pixels; find the line on the full image first) and NAME, then view the PNG with the Read tool. Create `temp/npc3/zoom/` if missing. Crop one line or less, so letters and marks are large.

## Procedure, for each flag

1. Find the word on the full image using the context, then zoom on it.
2. Read the zoomed word letter by letter, with every mark above and below. Compare with the page file: letters, diacritics, italic, capitals. Check the immediate neighbours too.
3. Decide:
   - **The transcription differs from the book:** fix the page file. Change only the wrong characters.
   - **The transcription matches the book:** append `file<TAB>word<TAB>as printed<TAB>reason` to `sources/npc3/resolved.tsv`. `as printed` is what the zoomed image shows, letter for letter. `reason` says what you saw, for example `zoom: plain n, no hook`, `zoom: macron on first i`, `proper name, zoom matches`, `book typo, zoom shows extra h`.
   - **You cannot settle it** (illegible even zoomed in both pictures): append `file<TAB>kind<TAB>word<TAB>reason` to `sources/npc3/open_flags.tsv` (same first three columns as the `flags.tsv` row, then the reason).
4. Rules for deciding:
   - When the OCR word and the page word differ by a letter or two (antithetics / antithethics), assume the transcription is wrong until the zoomed image proves it right.
   - `OCR noise` is a valid reason only when the OCR word is garbage that no reading of the image could produce (`Sinai` for Sānaŋ, `8ai` for Saŋ), and the zoom confirms the page word.
   - `book typo` is a valid reason only when the zoom shows the odd spelling, and the reason names the odd letter.
5. Create `resolved.tsv` and `open_flags.tsv` with no header if they do not exist. Append only; never rewrite them. Other resolvers append to the same files at the same time, so append with Bash (`printf '%s\t%s\t%s\t%s\n' ... >> sources/npc3/resolved.tsv`), one short append per decision or a few at a time; never use Write or Edit on these two files.
6. Read your rows with `grep -P '^<file>\t' temp/npc3/flags.tsv` (one call per file). You may zoom on one line and settle all flags on it together.

## Extra rules (learned in waves 1–3)

- **Every flag needs a `resolved.tsv` row or a page fix.** Never skip an `ocr` flag as "OCR garbage" without a zoom and a row. A strict second pass once found two real errors in flags the first pass had skipped.
- Zoom every flag on the scan (the PDF render when unclear). Flags on one line may share one crop.
- Prefix crop names with the file name and give helper scripts unique names; other resolvers work in the same folders.
- Write a specific reason per row (what you saw), never a generic one.
- Do not add rows for words you fixed. If a fix raises a new flag, report it; the coordinator adds the row.
- Ignore specks that are not tight against a letter. Add a combining mark only when the zoom makes it certain.
- Append to `resolved.tsv` with Bash only.

## Rules

- Never change text that is not flagged. If you notice another error next to a flag, fix it only when it is within the flagged word's own neighbouring words and you are certain from the zoomed image; otherwise list it in your report.
- The transcription rules still hold for every fix: keep exactly what the book prints, keep **ŋ** (never normalise to ṃ), no raw HTML, `[?]` for an illegible character, correct nothing the book itself got wrong (including its typos).
- Write only: the page files you were given, `sources/npc3/resolved.tsv`, `sources/npc3/open_flags.tsv`, and zoom crops in `temp/npc3/zoom/`. Touch nothing else.
- Make each edit immediately after deciding it, so a stop loses at most one flag.

## Report back

A short report (no page text): per file, the number of flags fixed, resolved-as-printed, and left open; each fix as `file | was | now`; plus any unflagged error you noticed but did not change (`file | book | transcription`).
