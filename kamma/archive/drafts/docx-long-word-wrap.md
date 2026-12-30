# Draft: long Pāḷi words break in the Word exercise tables

- **Origin:** found while checking thread `20261229_docx_exercise_tables` (ref #14), 2026-12-29.
- **Status:** draft. Nothing is implemented.
- **Scope:** `scripts/generate_docx.py` → `EXERCISE_COLUMN_WIDTHS`, `tests/test_generate_docx.py`.

## Problem

The first column of the 4- and 5-column exercise tables is narrow (1909 twips, about 3.4 cm). Long words break in the middle. Seen in Google Docs: `sabrahmacārīsu` leaves its last letter on a second line, `brahmacariyapariyosānaṃ` takes two lines. A review also named `alamariyañāṇadassanaviseso`. How many words are affected: not counted. Microsoft Word: not checked.

The widths come from the reference file of the issue's reporter, so changing them needs the owner's yes.

## Possible fix

Widen the first column and take the space from "English", keeping the total at 9228.
