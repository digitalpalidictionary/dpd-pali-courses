# Spec: IPC C-10 + BPC shared-format hygiene

Sources: temp/ipc_review.md item C-10 ("Hygiene, optional, apply last"); BPC parity check
(temp/bpc_review.md C-06 already applied, verified 2026-11-05). Chore. No GitHub issue.

## Overview
The IPC and BPC courses should share format and hygiene. This thread applies the IPC C-10
cleanups and the matching BPC instances of the same patterns. Data preservation is absolute:
nothing in docs/ is deleted, only rearranged or corrected.

## What it should do
1. **Split mid-table sub-header rows.** A row `| **label** | | ... |` (bold first cell, ≥2 empty
   cells) inside a data table becomes: blank line, `**label**`, blank line, a new table that
   starts with an empty header row of the same column count and a `| --- |` separator. The
   precedent is docs/ipc/class_17/3_cons_1.md (`**vowel + gh**`).
   Special case: if the sub-header is the first body row directly after an empty header row
   (bpc/class_2/2_alphabet.md:94), the bold line goes ABOVE the existing table and the row is
   removed from it. No empty one-row table is created.
   Targets (32 rows, verified by grep with `^\| \*\*[^|]*\*\* *(\| *){2,}$`):
   - ipc/class_16/3_vowel_1.md (4), 4_vowel_2.md (2), 5_vowel_3.md (1), 10_vowel_8.md (2)
   - ipc/class_17/3_cons_1.md (1); ipc/class_18/4_as_na.md (1)
   - ipc/class_28/1_kita_1.md (16, lines 56–657); ipc/class_28/2_kita_less.md (2)
   - bpc/class_2/2_alphabet.md (3: `2 more vowels` [special case], `2 diphthongs`, `2 more sibilants`)
2. **ipc/class_27/2_kicca.md:149**: `become **eyya**` → `becomes **eyya**`.
3. **vuḍḍhi → vuddhi in both courses (D1).** Edit:
   - ipc/class_25/3_anub.md:5
   - bpc/class_4/4_vuddhi.md:1 (heading) and :88 (`avuḍḍhika`, `vuḍḍhi` → `avuddhika`, `vuddhi`)
   - bpc/index.md:27 and bpc/class_4/index.md:6 (the nav lines generated from that heading)
   The exercise rows `vuddhi + eva` (ipc_ex/16_class.md:56, ipc_key/16_class.md:55) already match.
4. **Grammar-deck Anki line in ipc class_26/28 (D2):** leave unchanged.

## Decisions
- D1 = vuddhi everywhere in bpc/ and ipc/. Decided by the user, 2026-11-05.
- D2 = leave. The review said class_26/5_home_work.md and class_28/3_home_work.md lack the
  "Learn the … using Anki Deck “Grammar Pāli Class”" line. That is correct; both have the
  vocab-deck line. Add a grammar line only if the deck has cards for those topics, which cannot
  be verified from the repo. All 14 BPC homeworks already have a grammar-deck line.

## Assumptions & uncertainties
- VERIFIED (grep/read, 2026-11-05): the row list and counts above; the kicca wording; every
  vuḍḍhi/vuddhi occurrence in docs/bpc, docs/ipc, docs/*_ex, docs/*_key; the Anki lines; BPC C-06
  (index.md trailing newlines, `satth**ar**` bolding) already applied; nav labels come from
  headings via scripts/generate_indexes.py (index.md, tracked) and scripts/generate_mkdocs_yaml.py
  (mkdocs.yaml, gitignored).
- NOT VERIFIED: that unsplit rows render badly on web/PDF/DOCX (the review asserts it). Phase 3
  compares rendering.
- ASSUMED: `| **total** | **2014** |` rows are not sub-headers (they don't match the regex: bold 2nd cell).
- ASSUMED: images inside bold (`**a![](...)ā \> ā**`) render fine as a bold paragraph line.
- scripts/fixing_tables.py is NOT extended (as the review proposed). It runs over all of docs/ on
  every build, and look-alike non-sub-header rows exist: ipc_ex/23_class.md (49),
  ipc_ex/24_class.md (19), ipc/class_18/11_ex.md (3), ipc/class_16/13_home_work.md:28,
  bpc/class_2/4_home_work.md:7, bpc_ex/2_class.md (8).

## Constraints
- No raw HTML, no deletions, keep `\*` and `\>` escapes verbatim; Pāḷi cell text untouched.
- Do not modify scripts/, the build, docs/*_ex, docs/*_key, docs/bpc_hi* (unpublished Hindi
  translation; it will diverge on the vuddhi heading, which is expected), or the false-positive
  rows above.

## How we'll know it's done
- The detection regex over the 9 target files finds no sub-header rows.
- For each split file, the text before and after (with `*`, `|`, `-` and whitespace stripped) is
  identical.
- `grep -rn "vuḍḍhi" docs/bpc docs/ipc` is empty; running generate_indexes.py after the manual
  edits produces no further diff in tracked files.
- `git diff --stat` lists only the 14 target files (9 tables + kicca + anub + 4_vuddhi + 2 BPC index files;
  corrected from 13 during implementation: the original count omitted 4_vuddhi.md).
- `uv run mkdocs build` succeeds with no new warnings for docs/bpc or docs/ipc.
- The user visually checks one split page on the web and in the PDF.

## What's not included
- Harmonising homework Anki wording between BPC ("from class N “Grammar Pāli Class”") and IPC
  ("using Anki Deck “Grammar Pāli Class”").
- bpc_hi*, *_ex, *_key tables; scripts/build changes; other review items.
