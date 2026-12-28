# Spec: Regenerate DPD-derived word lists (GitHub #12)

**GitHub issue:** digitalpalidictionary/dpd-pali-courses#12 — "Lists of words from DPD are outdated" (label: correction).
Issue body: "The course includes word lists marked with 'These are the … that have been actually covered by DPD so far,' a note that may shift as DPD evolves. Right now lists are not up to date. A script is needed to extract and populate these lists. Example `class_12/3_card.md:186`. Conditions - meaning_1 is not empty."

## Overview

A new re-runnable script, `scripts/update_dpd_lists.py`, rebuilds five DPD-derived word lists in the BPC from the local DPD database.

- **Default run:** read-only. Per list it prints "up to date" or the counts of words added and removed.
- **`--write`:** replaces each outdated list in place. Nothing else in the files changes.

Owner rules (decided 2026-11-17):

- `meaning_1 != ''` is the filter everywhere, except the very-large-numbers table (L2), which has no meaning filter.
- The `soḷasī` row is dropped.
- The lists in scope are the five below, chosen by the owner after a full BPC and IPC sweep.
- Every word list is in Pāḷi alphabetical order.
- Nothing may depend on footnote numbers, which change whenever footnotes are renumbered.

## The five lists (verified 2026-11-17, DPD `v0.4.20261105`)

`clean(l) = re.sub(r" \d.*$", "", l)` strips homonym numbers from `lemma_1`.

### L1. Cardinals: `docs/bpc/class_12/3_card.md`

**Marker:** "have been *actually* covered by DPD so far". The full line is "These are the only numbers encountered in the Tipiṭaka that have been *actually* covered by DPD so far."

**List:** the pipe table after the marker line, past one blank line: `| | |`, `| --- | --- |`, then rows, ending at the next blank line.

**Rules:**

1. Select `pos='card' AND meaning_1 != ''`.
2. Keep a row only if `re.findall(r"\((\d[\d ]*)\)", meaning_1)` returns exactly one match. Value = `int(match.replace(" ", ""))`. This rejects `(5 or 6)`, `(90+)`, `(7.5)`, `10⁵⁶` and meanings with no number such as "of eight".
3. Word = `clean(lemma_1)`, deduped per value.
4. Irregular forms:
   - A row is irregular if `stem.startswith("!")`.
   - Drop an irregular row if `meaning_1` matches `^(by|with|in|of|for|to|from|when|among|at|on)\b`. This drops e.g. `pañcabhi` "by five; with five (5)" and `sattatimhi` "in seventy (70)".
5. A word that gets more than one value (DPD homonyms, e.g. `ekasata 1` = 100 and `ekasata 2` = 101) is kept only at its lowest value. A value left with no words gets no row.
6. Rows are sorted by value.
   - The number column shows plain digits under 1000.
   - From 1000 up, digits are in groups of three separated by spaces (`1 000`, `10 000 000`), matching the current table.
7. Word cell:
   - regular words in Pāḷi order, joined by ` / `;
   - if the value has irregular forms, append ` / (` + those forms in Pāḷi order joined by ` / ` + `)`.
   - Example: `| 4 | catu / (catasso / caturo / cattāri / cattāro) |`.
8. Header lines stay `| | |` and `| --- | --- |`.

**Expected:** 93 rows (39 now).

- Irregular forms appear for 2, 3, 4, 20, 30 and 100.
- `ekasata` appears only at 100 and `aṭṭhasata` only at 108, so there are no rows for 101 or 800.
- Removed from the current table:
  - `soḷasī` (1/16; DPD pos `fem`), dropped with the owner's approval;
  - the typo `cattārīsa`, which becomes `cattārīsā`;
  - the typo `tīni`, which becomes `tīṇi`.
- Gaps such as 17, 23 and 35 are expected. DPD has those numbers only in `meaning_2` (with `meaning_1` empty), so the owner's `meaning_1` rule excludes them.

### L2. Very large numbers: same file

**Marker:** "excludes all the “amazing” numbers". Note the curly quotes. The full line is "That, of course, excludes all the “amazing” numbers which you’ll come across in some parts of the Tipiṭaka."

**List:** the 3-column pipe table after it: `| | | |`, `| --- | --- | --- |`, then rows, ending at a blank line or the end of the file.

**Rules:**

1. Any `pos`, no `meaning_1` filter. Select rows where `meaning_1` or `meaning_2` contains `10[⁰¹²³⁴⁵⁶⁷⁸⁹]+`. The exponent is the first such match, read over `meaning_1 + " " + meaning_2`.
2. Word = `clean(lemma_1)`. Exclude any word that appears in L1.
3. Words sharing an exponent go in one cell, in Pāḷi order joined by ` / `.
4. Rows are sorted by exponent. Row format: `| words | 10^N | <1 followed by N zeros, grouped by three from the right with spaces> |`. Example: `| pakoṭi | 10^14 | 100 000 000 000 000 |`, matching the current rows.

**Expected:** 17 rows (6 now).

- The whole-DB scan found 19 matching entries and no false matches (e.g. `akkhobhinī 2` "army of…" does not match).
- `nahuta` is excluded because it is in L1 at 10 000.
- `akkhobhinī / akkhohinī` share 10⁴².
- The first row is `padma` 10¹², as DPD states. That is smaller than pakoṭi, and `padma` is pos `nt`, not `card`. It looks like a DPD data issue; it is not corrected here.
- The last row is `mahākathāna` 10¹³⁴.

### L3 and L4. Root families: `docs/bpc/class_3/5_roots.md`

**Markers:** "derived from **√bandh**" and "derived from **√bhū**". The full lines are "Some words which are derived from **√bandh** (bind)" and "Some words which are derived from **√bhū** (be)".

**List:** the next non-blank line after the marker, with words separated by single spaces.

**Rules:**

- Select `root_key = '√bandh'` (or `'√bhū'`) `AND meaning_1 != ''`. The match is exact, so `√bhūs` is not included.
- Word = `clean(lemma_1)`, deduped, in Pāḷi order.

**Expected:** √bandh goes from 77 to 70 words and √bhū from 253 to 243.

- The old lists use old DPD lemma spellings such as `bandho`, `bhavanaṃ` and `abhibhūto`. They become today's lemmas (`bandha`, `bhavana`, …).
- The new lists add the missing words: 15 for √bandh and 34 for √bhū.
- Both current lists are already exactly in Pāḷi order under the key below (verified).

### L5. Potential participles: `docs/bpc/class_14/4_ptp.md`

**Marker:** the text `ptp - `. It must occur exactly once in the file. It is verified unique across `docs/bpc` and `docs/ipc`.

**List:** everything after the marker up to the end of that same line, with words separated by `, `.

- The line is a footnote definition (today `[^31]: ptp - karaṇīya, …`).
- The footnote label in front is never read or changed, so footnote renumbering cannot affect the script.

**Rules:** select `pos='ptp' AND meaning_1 != ''`; word = `clean(lemma_1)`, deduped, in Pāḷi order.

**Expected:** the same 804 words as today (verified identical set). They move from frequency order to Pāḷi order.

The count sentence above the list ("DPD has around 800[^n] unique entries") belongs to thread `20261117_frequency_update` (#7) and is not touched.

## Shared behaviour

- **Pāḷi order:**
  - Alphabet: a ā i ī u ū e o k kh g gh ṅ c ch j jh ñ ṭ ṭh ḍ ḍh ṇ t th d dh n p ph b bh m y r l v s h ḷ ṃ.
  - The aspirates (kh, gh, ch, jh, ṭh, ḍh, th, dh, ph, bh) are single letters. Any other character sorts after all letters.
  - The key is a small function in the script; no such helper exists in the repo.
  - The key was verified by reproducing the existing L3 and L4 order exactly.
- **Ordering:** the L3, L4 and L5 word lists are in Pāḷi order. L1 and L2 rows are in numeric order, with the words inside each cell in Pāḷi order.
- **Markers:** every list is found by a fixed text phrase (substring match), never by a line number or a footnote number. A marker that is missing or found more than once is an error.
- **Replacement kinds:**
  - "table" (L1, L2): the pipe-table block after the marker line, past one blank line.
  - "line" (L3, L4): the next non-blank line after the marker line.
  - "inline" (L5): the rest of the marker's own line after the marker.
- **DB:** path from `$DPD_DB`, default `/Users/deva/Documents/dpd-db/dpd.db`, the same default as `kamma/audit/scripts/dpd_lookup.py`. It is opened read-only.
  - Table `dpd_headwords`. Columns used: `id, lemma_1, pos, stem, root_key, meaning_1, meaning_2`.
  - The DB is machine-local and outside the repo.
- **Errors:** the script exits 1 and writes nothing in any of these cases:
  - missing DB;
  - missing or duplicate marker;
  - no list after a marker.

  It prints `pr.no` with the file and the reason. All five lists are resolved before any file is written.
- **Output:** via `tools/printer.py` (`pr.green_tmr` → `pr.yes`/`pr.no`, details after the result). No bare `print()`.
- **README:** an entry under "Content Cleanup & Maintenance": `uv run python scripts/update_dpd_lists.py [--write]`.
- One `--write` run in this thread.

## Sweep results (why only these five)

All non-Hindi `docs/bpc*` and `docs/ipc*` files were swept. The sweep used wording-variant greps (DPD, covered, so far, the only, these are, here are, list of, most common, attested, found in, all the, there are, N words…) and read the lesson files.

- **Out of scope (owner decision):** hand-picked sample tables. These are:
  - in IPC: the prefix, taddhita, irregular-base, root-group and compound tables;
  - in BPC: the noun tables by ending, including the neuter -i table in `bpc/class_9/2_nt.md` (DPD has 53 such entries, mostly compounds).
- **Counts owned by thread #7:** the IPC class 28 kita pages, class 21 imperfect, class 27 kicca, the "around 800" ptp count, and the other BPC "about N in DPD" counts.

## Assumptions & uncertainties

- The irregular-case regex (L1 rule 4) and the superscript scan (L2) were checked against today's data only. A future DPD meaning like "against four (4)" would slip through.
- `padma` 10¹² is kept as DPD states it (see L2).
- The L1 marker sentence says "encountered in the Tipiṭaka", but `source_1` is not required (issue rule). The sentence is unchanged.
- The expected counts hold for DPD `v0.4.20261105` (`select value from db_info`). After a DPD re-export the counts may differ while the rules stay correct.

## Constraints

- **Owner-approved removals only:** `soḷasī`, the L1 rows for 101 and 800, the L2 `nahuta` row, the typos, and the outdated words and spellings in L3 and L4. Nothing outside the five lists changes.
- `docs/bpc/class_14/4_ptp.md` contains the owner's uncommitted footnote edit (2026-11-17), which moved the list onto the footnote line after `ptp - `. Do not revert it; the script only rewrites the text after `ptp - `.
- Clean Markdown: plain pipe tables and plain lines, no HTML.
- Hindi is out of scope.
- The new `.py` file starts with a one-sentence purpose docstring.
- Validation: ruff check/format, pyright, pyrefly, targeted pytest.

## How we'll know it's done

- `tests/test_update_dpd_lists.py` passes. It uses fixture rows and text, not the DB, and covers:
  - L1 value extraction, the irregular-form filter, and homonyms keeping the lowest value;
  - L2 superscript parsing, digit grouping, and the exclusion of L1 words;
  - Pāḷi sort, including aspirates;
  - all three replacement kinds touching only the list;
  - the L5 marker working with any or no footnote label;
  - missing and duplicate markers → error;
  - a second run producing no change.
- After `--write`, `git diff docs/` changes only:
  - the L1 table (93 rows) and the L2 table (17 rows) in `class_12/3_card.md`;
  - the two list lines in `class_3/5_roots.md` (70 and 243 words);
  - the text after `ptp - ` in `class_14/4_ptp.md` (804 words, same set, Pāḷi order).
- A second default run reports all five lists "up to date".
- README entry present.

## What's not included

- The gender/number summary table in class 12.
- The marker sentences.
- Year footnotes and all counts (thread #7).
- Any list not named above.
- Hooking the script into the build pipelines.
