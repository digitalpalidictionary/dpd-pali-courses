# Spec: Frequency and DPD-count checker/updater (GitHub #7)

**GitHub issue:** digitalpalidictionary/dpd-pali-courses#7 — "Frequency numbers outdated" (label: correction).
Issue body: "Create a script that checks every instance of frequency in the BPC and IPC against the DPD database. Also, prepare a script to update the numbers for course [= count, speech-to-text] and year in the footnotes."
Comment: "Update the frequency of each word in the EBT mūla materials across all courses."

## Overview

The BPC and IPC lessons quote two kinds of numbers:

- **Corpus frequencies**: how often a form occurs in the Mūla texts (pronoun tables, bhagavant forms, absolutive counts).
- **DPD counts**: how many DPD words fall into a category (nouns by ending, ptp, `-āna` prp, imperfect, kita suffixes).

These numbers date from 2023/2025. A new script, `scripts/check_frequencies.py`, recomputes every one of them from the local DPD data:

- **Default run:** read-only report.
- **`--write`:**
  - rewrites the numbers in place;
  - re-sorts the kita sections of IPC class 28 by count;
  - sets every data footnote's year to the **current calendar year** (`datetime.date.today().year`, the day the calculation runs);
  - renumbers footnotes.

A one-off edit in this thread gives every quoted frequency or count a year footnote, using one fixed sentence that the script then maintains. A second one-off step in this thread moves `kamma/audit/ipc-audit.md` to the new locations. **The script and its README entry never mention or touch audits.**

Every definition below was tested on 2026-11-17 against DPD `v0.4.20261105` and the CST frequency JSON. The executing agent makes no definitional decisions.

## Facts verified this session

- Hindi is out of scope. `docs/*_ex` and `docs/*_key` contain no frequency numbers (grep).
- **Corpus data:** `/Users/deva/Documents/dpd-db/shared_data/frequency/cst_file_freq.json` maps a CST file name to `{exact form: count}`. Counts are exact-form only: no sandhi or compound splitting.
- **DB:** `/Users/deva/Documents/dpd-db/dpd.db`.
  - `dpd_headwords` has the columns `id, lemma_1, pos, pattern, suffix, root_key, construction, meaning_1, source_1`.
  - `dpd_roots` has `root_group`.
  - `lookup(lookup_key, headwords)`: `headwords` is a JSON list of headword ids, or empty.
  - Both files live on this machine only, outside the repo.
  - Path: `$DPD_DB`, default as above. The JSON path is `<dir of DB>/shared_data/frequency/cst_file_freq.json`.
- **`scripts/renumber_footnotes.py`:**
  - Renumbers footnotes per course folder, in course order. References are numbered by appearance; definitions are matched by their old number.
  - `--dry-run` reported `ok` (0 files) on 2026-11-17.
  - Reusable functions: `get_ordered_files_for_folder(base_dir)` and `renumber_footnotes_in_files(files, warnings, dry_run)`. `scripts/__init__.py` exists, so `from scripts.renumber_footnotes import …` works.
- A footnote reference inside a table cell already exists (`docs/bpc/class_2/3_decl_nouns.md:179`).
- **Old kita method (verified):**
  - Each section's `total` equals the sum of its POS rows (e.g. `ta`: 1617+158+147+92 = 2014).
  - Only the POS labels `pp prp adj masc nt fem` appear in those tables.
  - The kicca suffixes (`tabba`, `itabba`, `anīya`, `eyya`) appear in neither kita page or suffix list.
- No file links to a section anchor in `docs/ipc/class_28/1_kita_1.md` or `2_kita_less.md`. The only links are the page links in `docs/ipc/index.md:134-135` and `docs/ipc/class_28/index.md`.

## Counting rule for DPD words (owner's rule)

Every DPD word count counts **unique words that have a meaning**: distinct `clean(lemma_1)` over rows with `meaning_1 != ''`, where `clean(l) = re.sub(r" \d.*$", "", l)` strips homonym numbers. Each claim adds its own filter on top. Roots (`dpd_roots`) are not words, so the rule does not apply to them.

## Fixed definitions

### Corpus section file sets

`re.fullmatch` on the CST file name:

| Set | Pattern |
| --- | --- |
| NIK4 | `s0[1-4]\d+m\d*\.mul\.xml` |
| VIN | `vin\d+m\d*\.mul\.xml` |
| DN | `s01\d+m\d*\.mul\.xml` |
| MN | `s02\d+m\d*\.mul\.xml` |
| SN | `s03\d+m\d*\.mul\.xml` |
| AN | `s04\d+m\d*\.mul\.xml` |
| KN | `s05\d+m\d*\.mul\.xml` (19 files; `.nrf` excluded) |

### Corpus counts

- **Form count:** sum of `freq[file].get(form, 0)` over the set.
- **Absolutive count for a suffix** (`tvā`, `tvāna`, `tūna`, `yāna`): sum over forms `w` in the set's files where `w.endswith(suffix)` and `w` is a DPD absolutive, meaning the `lookup` row for `w` has `headwords` ids that intersect the ids of `dpd_headwords` with `pos IN ('abs','ger')`.

### DB counts

Every count below is unique words with a meaning, as defined above.

| Name | Extra filter |
| --- | --- |
| MASC_A | `pos='masc' AND pattern IN ('a masc','a masc pl','a2 masc','a masc east')` |
| MASC_IU | `pos='masc' AND pattern IN ('i masc','i masc pl','ī masc','ī masc pl','u masc','u masc pl','ū masc')` |
| NT_A | `pos='nt' AND pattern IN ('a nt','a nt pl','a nt east','a nt irreg')` |
| NT_IU | `pos='nt' AND pattern IN ('i nt','u nt','u nt pl')` |
| MASC_I | `pos='masc' AND pattern IN ('i masc','i masc pl')` |
| NT_ALL | `pos='nt'` |
| NT_U | `pos='nt' AND pattern IN ('u nt','u nt pl')` |
| PRP_ANA | `pos='prp'`, and `clean(lemma_1)` ends with `āna` but not `māna` |
| PTP | `pos='ptp'` |
| IMPERF | `pos='imperf' AND source_1 NOT IN ('','kaccāyana')` |
| ROOTS_G1 / ROOTS_ALL | `count(*) FROM dpd_roots WHERE root_group=1` / `count(*) FROM dpd_roots` (no word rule) |

**KITA rows:** `meaning_1!='' AND suffix!='' AND root_key!='' AND instr(construction, char(10))=0 AND pos IN ('pp','prp','adj','masc','nt','fem')`. A one-line construction means a primary derivative; a second line marks a taddhita step.

| Value | Definition |
| --- | --- |
| `kpos(s, p)` | unique words in KITA rows with `suffix=s` and `pos=p` (the doc's `\*` is unescaped to `*`) |
| `ktotal(s)` | sum of `kpos(s, p)` over the six POS |
| Suffix count | number of distinct `suffix` values in KITA rows |
| Kita words | unique words over all KITA rows |
| Top-18 share | `pct(sum of ktotal over the 18 ranked suffixes, sum of ktotal over all KITA suffixes)` |

### Precision

| Rule | Formula |
| --- | --- |
| `exact` | v |
| `round10` | (v+5)//10*10 |
| `round100` | (v+50)//100*100 |
| `floor10` | v//10*10 |
| `floor1000` | v//1000*1000 |
| `pct(a, b)` | (100*a + b//2)//b |

A number after "about", "around" or "more than" is always rounded. An exact number is never preceded by those words.

## Claims and expected values (2026-11-17)

Each locator is a regex that must match **exactly one line** (or the first line after an anchor, where stated). Only the named group is replaced, so `**`, `\>`, `[^N]` and `/ (Including …)` survive. Expected values are a sanity check: the script computes live, and a DPD rebuild can cause small drift.

### BPC (`docs/bpc/`)

1. **`class_2/3_decl_nouns.md`**: 8 table rows.

   | Row | Count | Expected |
   | --- | --- | --- |
   | masc -a | MASC_A | 9223 |
   | masc -i -ī -u -ū | MASC_IU | 853 |
   | masc total | MASC_A+MASC_IU | 10076 |
   | share (first, after the masc-total line) | pct | 92 |
   | nt -a | NT_A | 10199 |
   | nt -i -u | NT_IU | 232 |
   | nt total | sum | 10431 |
   | share (first, after the nt-total line) | pct | 98 |

2. **`class_3/6_root_1.md:7`**: "66% … (around 500)" becomes pct(ROOTS_G1, ROOTS_ALL) = 67 and ROOTS_G1 round100 = 500 (503 / 753).
3. **`class_4/9_masc_i.md:3`**: "about 400" = MASC_I round100 = 400 (380).
4. **`class_5/2_pers_pron.md`**: 20 rows, NIK4 form counts, exact.

   | Form | Count | Form | Count |
   | --- | --- | --- | --- |
   | ahaṃ | 1554 | tvaṃ | 1290 |
   | maṃ | 1149 | taṃ | 6134 |
   | mayā | 576 | tuvaṃ | 29 |
   | me | 4258 | tayā | 44 |
   | mayhaṃ | 535 | te | 6020 |
   | mama | 589 | tava | 39 |
   | mamaṃ | 58 | tumhe | 423 |
   | mayi | 69 | tumhākaṃ | 137 |
   | mayaṃ | 840 | vo | 891 |
   | amhākaṃ | 195 | | |
   | no | 3524 | | |

5. **`class_6/4_subst.md`**: 4 lines, NIK4, exact: bhagavā 4614, bhagavantaṃ 2021, bhagavatā 1100, bhagavato 1934.
6. **`class_8/2_abs_ger.md`**:
   - **Six `tvā` lines**, round100: Vinaya 7700 (7716), Dīgha 1800 (1790), Majjhima 3300 (3298), Saṃyutta 2600 (2649), Aṅguttara 3100 (3074), Khuddaka 5600 (5596).
   - **Table** (`tvāna / tūna / yāna`), exact, except KN `tvāna` which is floor1000 behind `\>`:

     | Section | tvāna | tūna | yāna |
     | --- | --- | --- | --- |
     | VIN | 41 | 0 | 0 |
     | DN | 34 | 0 | 1 |
     | MN | 15 | 0 | 0 |
     | SN | 48 | 0 | 0 |
     | AN | 51 | 0 | 0 |
     | KN | `\>1000` (1586) | 3 | 6 |

7. **`class_9/2_nt.md`**: "more than 17000" = NT_ALL floor1000 = 10000 (10465); "about 400" = NT_U round100 = 200 (179).
8. **`class_10/2_prp.md:86`**: "about 40" = PRP_ANA round10 = 40.
9. **`class_14/4_ptp.md:130`**: "around 800" = PTP round100 = 800 (804). This matches the 804-word list under it.

### IPC (`docs/ipc/`)

10. **`class_21/8_imperf.md:11`**: "about **38**" becomes "**75**" (IMPERF, exact). The one-off edit drops "about".
11. **`class_28/1_kita_1.md` intro:**
    - "more than 150 suffixes" = suffix count floor10 = 160 (168);
    - "more than 14000" = kita words floor1000 = 9000 (9002);
    - "**83%**" = top-18 share = 89. "first 18" stays literal.
12. **Kita structure** (both class 28 files, handled in code rather than as listed claims):
    - **Sections:** each `## <suffix>` section runs from its heading to the next `## ` or to EOF. There are 45 sections: 18 in file 1 and 27 in file 2. The preamble (everything before the first `## `) stays in its own file.
    - **Ranking:** all 45 sections are ranked by `ktotal`, descending; ties keep their current order. Ranks 1-18 go to `1_kita_1.md` and the rest to `2_kita_less.md`, with section text moved verbatim.
    - **Expected order today:** ta 1442, a 1154, ita 979, nta 972, \*a 968, ana 862, māna 593, na 278, ti 206, aka 192, ī 182, aṇa 177, ā 171, anā 162, \*ī 133, \*aka 111, i 108, **tar 94** | ya 84, **\*ana 78**, itar 61, u 49, ma 37, ikā 37, iya 34, āna 32, ra 31, \*i 27, tha 21, \*aṇa 20, as 18, ū 16, ika 15, \*ā 15, \*ikā 14, \*anā 13, ara 13, yā 13, ala 11, \*u 11, tāvī 11, tta 9, \*tta 8, tī 8, \*ta 6. So `tar` moves to file 1 and `*ana` moves to file 2.
    - **POS table** (follow-up change requested by the owner after the first run: every one of the 45 sections has the same table and a total row):
      - The table is the two-column `| | |` table. It is rebuilt for every section as the six-POS rows with `kpos > 0`, sorted descending (ties in `pp prp adj masc nt fem` order), then `| **total** | **N** |`, with N = `ktotal(s)`. Labels are always bold and the total is always bold, whatever the old style.
      - A section whose table lacks a total row (`ā`) or has only a total row (all of file 2) is rebuilt the same way.
      - A section without a table (`māna`, `anā`) gets one, placed after the heading, or after its one-line description when the first line after the heading is not a table or a `**+ …**` caption.
      - Example: `ta` becomes pp 1114, adj 129, nt 122, masc 77, total 1442; `ana` gains a `prp` row (1).
    - **Ranking table in the file-1 preamble:** the 18 rows `| <rank> | **+ <suffix with * escaped as \*> | <ktotal> |` are rebuilt.
    - **Suffix lists in the file-1 preamble** (the two non-blank lines after "Here are most of *kita* suffixes in DPD"):
      - The bold line (the 45 sectioned suffixes) is re-sorted in ranking order.
      - The plain line is re-sorted by `ktotal` descending; zero counts and ties keep their current order, at the end.
      - Tokens and the `**` wrapping are preserved.
    - **Content guard, before writing:**
      - the same 45 headings exist across the two files;
      - every section's non-blank lines outside its POS table are identical, apart from position;
      - otherwise abort without writing.

## Footnotes

Every data footnote ends with the exact sentence `This data is relevant for the year YYYY.` On `--write`, the script sets `YYYY` to today's year in every claim file, using the regex `This data is relevant for the year \d{4}\.`

One-off edits in this thread write the year as 2026.

**Rewrite these existing footnotes in place.** The ids are as of 2026-11-17; locate each one by its current text:

| Footnote | New text |
| --- | --- |
| `[^3]` (class 2) | "All the frequency data in this document was collected from DPD. Each unique word is counted once, even when the dictionary lists several meanings under separate entries. This data is relevant for the year 2026." |
| `[^9]` (class 3) | "Statistical numbers are based on DPD root analysis. This data is relevant for the year 2026." |
| `[^12]` (class 4) | "This data is relevant for the year 2026." |
| `[^14] [^15]` (class 5), `[^18]` (class 6) | "In the Mūla part of the 4 Nikāyas. This data is relevant for the year 2026." |
| `[^19] [^20]` (class 8) | "In the Mūla part of the Vinaya and Sutta Piṭaka. This data is relevant for the year 2026." |
| `[^21] [^22]` (class 9), `[^24]` (class 10) | already standard; no edit |

**Add these new footnotes.** The temporary ids are replaced by renumbering. Each definition goes on its own line, separated by a blank line, directly below the paragraph or table that holds the reference:

| Id | Place | Edit | Definition |
| --- | --- | --- | --- |
| `[^901]` | BPC `class_14/4_ptp.md:130` | `DPD has around 800[^901] unique entries.[^30]` | "This data is relevant for the year 2026." The new definition goes before the existing `[^30]` definition |
| `[^902]` | IPC `class_21/8_imperf.md:11` | `In DPD there are **38**[^902] Tipiṭaka examples so far.` ("about" removed) | "This data is relevant for the year 2026." |
| `[^903]` | IPC `class_28/1_kita_1.md:3` | `…participles.[^903]` | "All counts on this page are from DPD. This data is relevant for the year 2026." |
| `[^904]` | IPC `class_28/2_kita_less.md` | a new line after the H1, separated by blank lines: `All counts on this page are from DPD.[^904]` (the first `## ` heading is unchanged) | "This data is relevant for the year 2026." |

After these edits, run `uv run python scripts/renumber_footnotes.py`. Expected effect:

- BPC footnotes from class 14 onward shift by 1.
- IPC footnotes after `class_21/8_imperf.md` shift by 1; the new imperfect footnote becomes `[^12]`.
- The class 28 footnotes come last.
- `--write` also runs renumbering at the end.

There are 15 year lines in total: 12 BPC (11 existing + `[^901]`) and 3 IPC.

## Script behaviour (`scripts/check_frequencies.py`)

- **`uv run python scripts/check_frequencies.py`** (read-only):
  - prints one line per claim: `file:line`, label, doc value, new value, and `OK`, `CHANGED` or `NOT FOUND`;
  - prints a `REORDER` line when the kita order or the file 1/2 membership differs;
  - prints changes over 25% in amber;
  - ends with counts per status;
  - exits 1 on any `NOT FOUND`, on a structural mismatch (not 45 sections, or not 45 total rows after the rebuild), or on a missing year sentence in a claim file. Otherwise it exits 0.
  - Output follows `tools/printer.py`: `pr.green_tmr("…")`, then `pr.yes`/`pr.no`, then per-item lines. No `print()`.
- **`--write`:**
  1. Computes everything and runs the kita content guard.
  2. Writes the number replacements, the kita reorder and rebuilt tables, and the footnote years.
  3. Renumbers footnotes in `docs/bpc` and `docs/ipc` via `scripts.renumber_footnotes`.
  4. Re-runs the check in memory and expects 0 `CHANGED` and no `REORDER`.
- **Code layout:**
  - The claim registry is data at the top of the script.
  - The counting rule and all definitions are in the module docstring.
  - The DB is opened `mode=ro`.
  - Standard library + `sqlite3` + `tools.printer` only.

## One-off thread step: `kamma/audit/ipc-audit.md`

This step is not part of the script.

1. **Baselines (before any `docs/` edit):**
   - record `uv run python kamma/audit/scripts/verify_rows.py docs/ipc kamma/audit/ipc-audit.md`, which currently gives OK 1019 / FAIL 18, together with the 18 failing lines;
   - record the same for `docs/ipc_key kamma/audit/ipc-key-audit.md` and `docs/bpc_key kamma/audit/bpc-key-audit.md`.
2. **Throwaway remap script** `temp/remap_ipc_audit.py` (`temp/` is git-ignored; never committed):
   - Builds a line map for `docs/ipc/class_21/8_imperf.md`, `docs/ipc/class_28/1_kita_1.md` and `docs/ipc/class_28/2_kita_less.md` from the old text (`git show HEAD:<path>`) to the new text.
   - Each old line is matched to the identical new line within the same `## ` section, across both class 28 files; the k-th duplicate maps to the k-th duplicate.
   - Lines whose numbers changed are matched after masking digits.
   - Unmatched lines are reported, not guessed.
3. **Rewriting `ipc-audit.md`:**
   - **Locations:** rewrite every `class_21/8_imperf.md:N…` and `class_28/(1_kita_1|2_kita_less).md:N…` reference anywhere in the file. When a reference's lines now fall in two files, split it as `class_28/1_kita_1.md:…; class_28/2_kita_less.md:…`.
   - **Bare line numbers** in the Problem/Fix text are remapped only in these rows (audit file line numbers as of 2026-11-17): 243, 246, 326, 330, 331, 332, 334, 413, 414, 417, 512, 521, 572, 575, 729, 732, 742, 798. Every rewrite is printed for review.
   - **Resolved by this thread:** remove the table rows at lines 321 (B53 ranking order), 322 (B54 sum), 323 (B55 sums), 789 (H26 imperf count) and 797 (H53 recompute). Add a section `## Resolved by #7 (2026-11-17)` before `## Mechanical detail`, with one bullet per removed row: its old location, its `(old …)` id, and "resolved by the frequency update".
   - **Excerpts with changed numbers** get the new numbers: rows 328 (`prp`), 329 (`fem`), 575 (totals), 740 (`tar` total), 747 (`masc`), and 798 (the re-sorted bold suffix list).
   - **Footnote markers shifted by renumbering:** row 480 `[^12]`→`[^13]`, row 557 `[^14]`→`[^15]`, row 562 `[^22]`→`[^23]`, in both the excerpt and the Problem text.
4. **Done when:**
   - `verify_rows.py` on `ipc-audit.md` gives FAIL with exactly the same 18 baseline lines (their line numbers may shift by the removed rows);
   - the two key audits give results identical to their baselines, with no edit to them;
   - if a key-audit result differs, stop and report.

`kamma/audit/bpc-audit.md` is out of scope (already applied by the owner).

## Assumptions and remaining uncertainties

- The old counting methods are unknown. Large changes are reported, not reconciled:
  - ahaṃ 14232→1554 and tvaṃ 16207→1290 (the old rows look like totals over all declensions; the new rows count the form itself);
  - KN tvā 9200→5600; all neuters 17000→10000; nt -u 400→200;
  - masc -a 11834→9223;
  - kita `ta` 2014→1442.
- Kita totals are sums of POS rows (the course's method), so a word with two POS counts twice. The kita word count (9002 unique) is smaller than the sum of the totals (9840). The top-18 share uses sums on both sides.
- Later runs can move kita sections between the two pages again; that is intended.

## Constraints

- **Data preservation:** the diff under `docs/` contains only:
  - number tokens;
  - the listed footnote texts and the 4 new footnotes;
  - the dropped "about" (class 21);
  - the new intro line in `2_kita_less.md`;
  - renumbered footnote ids;
  - kita section moves and rebuilt POS, ranking and suffix-list lines.

  No section text is lost; the content guard enforces this.
- Hindi untouched. No `_ex`/`_key` file is touched, so `verify_key.py` is not required.
- Do not commit.

## How we'll know it's done

- A plain run after `--write`: 0 `NOT FOUND`, 0 `CHANGED`, no `REORDER`, exit 0. The values match the expected tables, or any drift is explained by a DPD rebuild (`db_info.dpd_release_version`).
- `grep -rn "This data is relevant for the year" docs/bpc docs/ipc` gives 15 lines, all showing the current year.
- `uv run python scripts/renumber_footnotes.py --dry-run` prints `ok`.
- `git diff --stat docs/` lists only the claim files plus files whose diff is footnote ids only.
- The audit step's verification passes as described above.
- `tests/test_check_frequencies.py` (local, git-ignored) passes; ruff, pyright and pyrefly are clean on the script.
- README Script Registry has an entry; `kamma/tech.md` has a short "Frequency and DPD counts" section. Neither mentions audits.

## Not included

- Hindi; `kamma/audit/bpc-audit.md`.
- Non-DPD numbers: nipātā ~200, √cur ~100 roots, class 5 ~20 roots, kkhattuṃ meanings.
- Adding descriptions to sections that lack them (POS tables are added: see item 12).
- Rebuilding DPD frequency data.
- Any commit.
