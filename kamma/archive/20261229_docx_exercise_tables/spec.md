# Spec: borders and width of the tables in the Word exercise files (#14)

GitHub issue: https://github.com/digitalpalidictionary/dpd-pali-courses/issues/14 (`ref #14`)

Status: **approved** (user, 2026-12-29).

## Overview

The Word exercise files have no full table borders and their tables are narrow. In Google Docs the cells do not widen by themselves, so the files are hard to fill in. The reporter shared a Word file showing how the tables should look.

## Request lines

- R1: "For pali make kamma plan for issue https://github.com/digitalpalidictionary/dpd-pali-courses/issues/14"
- R2: "also here is the doc which the same user shared with idea how things need to be"
- Issue #14, "exercise formating" (DiamondNg): "The exercises currently when downloaded into ms word format doesn't have all borders for the tables and the width of the tables are too narrow. It matters to have the right width for uploading to google docs, the docs doesn't auto expands the cell."
- R3 (2026-12-29): "one thing i noticed the licence in under every page - it is too much - it needs to be only once as i the webstie it is only in one place"

  Adds to the scope: all Word files and PDFs show the licence once, on the first page; no page footer with it. PDFs keep the page number. The website is unchanged.
- R4 (2026-12-29): "licence only once everywhere - in the about page"

  Replaces part of R3 ("on the first page"): course books (Word, PDF) show the licence only on the About page, with just the authors' names on the cover; the website footer no longer has it. Assumption: files without an About page (exercises, keys, vocabulary, abbreviations) keep their one notice on the first page.
- R5 (2026-12-29): "Actually on the website I think on the bottom we need to still have the link to the license because we we have it in the boat right and it’s OK on the website in the bottom to have it the link there the license is here or please read the license something like that and we don’t need to have the message that it’s built with some tool right now - mkdocs"

  Replaces the footer part of R4: every web page ends with a link "Please read the license" to the About page, without the "Made with Material for MkDocs" line.

## Verified facts (2026-12-29)

Reference file: `ipc_ex - Class 16 without answers.docx`, sent by the owner in chat (not in the repo; it holds all IPC exercise classes, last saved through Google Docs). Current output: `ipc_ex` built from today's `docs/` with `scripts/generate_docx.py` functions into a temp folder. Widths are in twips (1440 = 1 inch).

| Table kind | Count (ipc_ex) | Now | Reference file |
| --- | --- | --- | --- |
| 5 columns (Pāḷi, POS, Grammar, English, Root) | 333 | 5 × 1584 = 7920 | 1909, 917, 1303, 3916, 1183 = 9228 |
| 4 columns (no Root) | 1 | 4 × 1980, relative | 1909, 917, 1303, 5099 = 9228 |
| 2 columns, "Disjoin the sandhis" | 4 | 3960, 3960 = 7920 | 1963, 2116 = 4079 |
| 2 columns, "Join the following words" | 4 | 3960, 3960 = 7920 | 2520, 2265 = 4785 |

- **Borders:** current tables have none set (only the line under the first row, from the `Table` style). Reference: all six (top, left, bottom, right, inside horizontal, inside vertical) single, black, size 4.
- **Width type:** current tables are mostly `auto`; two have relative (percent) widths that pandoc sets for long lines. Reference: fixed layout, absolute widths, table indent -108.
- **Last row:** every table ends with a row merged across all columns, both now and in the reference (done by `post_process_docx`).
- **bpc_ex** has tables of 4 and 5 columns only (source survey), with the same headings.
- **Page:** reference is US Letter with 1 inch margins (text width 9360). The current output sets no page size.
- `scripts/generate_docx.py` and `tests/test_generate_docx.py` have no uncommitted changes.
- The release workflow builds the Word files with this script, so the fix reaches downloads with the next release.

## What it should do

In `bpc_ex.docx` and `ipc_ex.docx`, every table gets:

1. All borders, single thin black line.
2. Fixed absolute widths, total 9228, by column count:
   - 5 columns: 1909, 917, 1303, 3916, 1183
   - 4 columns: 1909, 917, 1303, 5099
   - 2 columns: see open question Q1; planned: 4614, 4614
   - any other count: equal parts
3. The same widths on every cell (Word reads the cell widths, the reference relies on the column grid), merged cells getting the sum.
4. Table indent -108, as in the reference.

The text of the files does not change.

## Decisions (owner, 2026-12-29)

Answer (user, 2026-12-29), to both questions with A recommended: "Yes for all"

## Questions as asked (both A)

- **Q1. Width of the two-column tables.** The reference makes them narrower than now (about half the page), though the issue asks for wider tables. A (recommended): full width, two equal columns. B: exactly as in the reference (1963/2116 and 2520/2265).
- **Q2. Other Word files.** A (recommended): exercises only, as the issue says. B: also answer keys and course books.

## Assumptions & uncertainties

- Only table widths and borders matter in the reference; its font (Aptos) and page settings are by-products of the editor and are not copied.
- The widths of the reference apply to BPC exercises too.
- On A4 paper 9228 is about 0.1 inch wider than the text area with 1 inch margins. Accepted as long as it prints well.
- How Google Docs renders the result can only be checked by uploading a file.
- The downloads the reporter means are the release files built by this script.

## Constraints

- This repo's `AGENTS.md`: parity (check web and PDF too), validation commands, no HTML in sources. `docs/` is not edited.
- `kamma/tech.md`, `AGENTS.md`, `README.md` and others hold uncommitted changes of other work. Only append to `tech.md`; do not touch the rest.
- `../sasanarakkha/study-tools/scripts/generate_docx.py` is a sibling: tell the owner and suggest the same change, do not edit it.

## How we'll know it's done

- A test on a freshly generated file fails before the change and passes after: borders, widths per column count, cell widths.
- Both exercise files have the planned widths and borders on every table.
- The owner uploads one file to Google Docs and confirms it looks right.

## What's not included

- Keys, course books, vocabulary and abbreviation files (unless Q2 = B).
- Fonts, page size, margins, headings, page breaks.
- Website and PDF layout changes.
- Changes in study-tools.
