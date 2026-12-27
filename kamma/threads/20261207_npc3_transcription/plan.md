# Plan: Faithful digital transcription of New Pali Course Part III

Spec: `kamma/threads/20261207_npc3_transcription/spec.md`. Read it first. It defines the terms (leaf, PDF page, printed page), the transcription rules and every output path.

## Scope change (owner, 2026-12-07): first half first

After wave 3 (157 of 296 rows: f01–f08, p001–p149) the owner changed the order. Phase 4 stops here for now. Phases 5 and 6 run on the 157 finished pages only, to get a complete, verified end result for the first half. If the owner is satisfied with it, Phase 4 resumes at `p150` (139 rows left), and Phases 5–6 are repeated on the full set. Consequences:
- **4.1 and 4.2 done (2026-12-08):** all 296 `pages.tsv` rows have page files; `report` 0 flags (open_flags.tsv: p142, p157). Phases 5–6 now run on the full set (296 markers, 12 parts); Phase 7 applies the human corrections.
- The review pack for the partial run must contain only finished pages (no placeholder sheets for p150+).
- Phase 6 spot check samples from the finished pages (printed pp. 1–92 rule unchanged, not in the pilot).
- Phase 7 (human corrections) applies to the partial pack as well; corrections go to `sources/npc3/corrections_returned.csv` as planned.
- Tier note: the owner asked for this run in a Sonnet session, so Phase 5 (Fast) and Phase 6 (Pro) are run by Sonnet 5.5 on the owner's instruction, as in 3b.1. Phase 6's independence is weaker for that reason; the handoff says so.

## Scope change 2 (owner, 2026-12-08): resume Phase 4 now

The owner will not wait for the human review of the first half. Phase 4.1 resumes at `p150` (139 rows left, no p284) in three waves of up to 45 pages: wave 4 = p150–p194, wave 5 = p195–p239, wave 6 = p240–p289 (49 pages). Each wave: 3 transcriber rounds, `report`, 3 resolver rounds, handoff entry; one fresh session per wave (owner, 2026-12-08: waves 5 and 6 run in the same session; wave 5 done, wave 6 follows). The agent-prompt extras from the handoff are now in `transcribe_prompt.md` (Printed rules, Working method) and `resolve_prompt.md` (Extra rules). If the human review of the first half finds a systematic error, fix the prompt and redo the affected pages of waves already done. Afterwards Phases 5–6 are repeated on the full set (Phase 6 spot check: 5 non-pilot pages from pp. 150–289; second upload part_08 onward). Phase 7 applies the corrections from both halves.

## Architecture Decisions
- **One script, four subcommands.** `scripts/npc3_check.py` provides `fetch`, `report`, `assemble` and `pack`. It is single-use for this book, so it is not added to the README script registry. There is no shared-module extraction: nothing else uses this code.
- **One file per page.** `sources/npc3/pages/*.md` is the working unit, so a page can be redone or reviewed alone. `pages.tsv` is the single source of order and image paths, and every subcommand reads it.
- **Gitignored output only** (`sources/npc3/`, `temp/npc3/`). The book is likely still under copyright and the repo is public.
- **archive.org processed images first.** They are cropped and straightened, with no facing-page spill. PDF renders are used only for pages archive.org lacks, or when the image is unclear.
- **Two independent automatic checks plus a separate resolver.** No agent checks its own transcription.
- **Review pack rendered with WeasyPrint** (an existing dependency), from HTML built in the script. Nothing new is installed.
- **Subagent rounds (usage-limit safety)** apply to transcriber and resolver agents alike. Never launch all agents at once.
  - A **round** is at most 5 Sonnet subagents running together, each with up to 3 pages (set in Phase 3; Phase 2 used 5). The next round starts only after every agent of the current round has reported back.
  - An agent writes each page file as soon as that page is finished, in a single write, never at the end of its batch. So a stopped round loses at most one unfinished page per agent (5 pages at worst).
  - **Resume = skip existing files.** Work out what's left from which `pages.tsv` rows have no page file, never from memory.
  - After every round, append one line to `handoff.md`: round number, files written, files still missing.
  - If a usage limit pauses an agent, never kill it. Resume it via SendMessage in the same session, or in a new session rerun only the missing files.
- **Prompts are files in this thread** (`transcribe_prompt.md`, `resolve_prompt.md`), so every batch gets identical rules and the Pro phase can tune them in one place.

## Model Strategy
| Phase | Tier | Reason |
|---|---|---|
| 1 Scripts and page map | Fast | Code, downloads, tests. No image reading |
| 2 Pilot transcription | Claude | Sonnet subagents must read page images |
| 3 Pilot evaluation | Pro | Judge accuracy against images, tune the prompts and thresholds |
| 4 Full transcription | Claude | Sonnet subagents read about 275 images |
| 5 Assemble and review pack | Fast | Run the scripts, mechanical checks |
| 6 Final spot check | Pro | Independent accuracy judgement before human review |
| 7 Apply human corrections | Claude | Each correction is confirmed against the image |

The tiers are defined in spec → Model tiers. Fast phases run on DeepSeek Flash: no subagents, no images, one session per phase. Every phase ends by appending a handoff entry to `kamma/threads/20261207_npc3_transcription/handoff.md` covering state, files touched, validation, what's next and problems.

---

## Phase 1 — Scripts and page map — *Fast*

- [x] 1.1 Create `scripts/npc3_check.py` with a one-sentence purpose docstring, an argparse with four subcommands and `tools/printer.py` output.
  - `fetch` downloads into `temp/npc3/`:
    - `page_numbers.json`;
    - the EPUB, with each `EPUB/page_<leaf>.html` extracted as tag-stripped text to `ocr/leaf<NNN>.txt`;
    - one JPG per leaf, `img/leaf<NNN>.jpg`: download the item's `_jp2.zip` once and reduce each JP2 by half with Pillow (spec → Assumptions records why the per-leaf JPG endpoint is not used).

    It skips files already present, so a rerun is cheap. It renders every PDF page with `pdftoppm -r 150 -png` to `pdf/pdf<NNN>.png` and runs `tesseract … eng` to `pdfocr/pdf<NNN>.txt`.
  → verify: `uv run python scripts/npc3_check.py fetch`. Expect 294 JPGs, 294 OCR texts, 296 PNGs. Leaf 18's JPG opens and is 1446×2190.
- [x] 1.2 Add the pairing to `fetch` and write `sources/npc3/pages.tsv`.
  - For each leaf, pick the PDF page within ±4 of `leaf + 2` with the highest `difflib` ratio between ASCII-folded, lowercased word lists. Each PDF page may be used once.
  - Unmatched PDF pages get their own rows. The two expected are the cover (PDF 1) and the preface's first page (PDF 2); both go before leaf 1 and get `f01`, `f02`.
  - File naming: `pNNN` when there is a printed number (from `page_numbers.json`). Otherwise `fNN`, numbered in book order, with PDF-only pages placed in that order.
  - p.284 is missing from both sources, so no `p284` row exists. The assembled book jumps from p.283 to p.285.
  - Print every pairing whose ratio is below 0.5 as a warning.
  → verify: `pages.tsv` has 296 rows. Leaf 18 → PDF 20, file `p012`. `f01` is PDF 1 (cover), `f02` is PDF 2 (preface 1), and no `p284` row exists. Warnings are listed in the handoff.
- [x] 1.3 Add `report`. For every file in `pages.tsv` that exists in `sources/npc3/pages/`:
  - **(a) `ocr` flags:** words present on one side only, from a `difflib.SequenceMatcher` comparison of the ASCII-folded, lowercased, punctuation-stripped word lists of the page file and `ocr/leaf<NNN>.txt`. Also record the per-page ratio. Pages without a leaf get no OCR check.
  - **(b) `unknown` flags:** tokens not in `/usr/share/dict/words` (case-insensitive) and not a DPD `lookup.lookup_key`, after ŋ→ṃ and lowercasing. Open the DB read-only via `file:…?mode=ro`, path from `$DPD_DB` or `/Users/deva/Documents/dpd-db/dpd.db`. Skip numbers and Markdown syntax.

  Write `temp/npc3/flags.tsv` (`file | kind | word | context`, context = ±5 words) and `temp/npc3/ratios.tsv` (`file | ratio`). Ignore flags that already appear in `sources/npc3/resolved.tsv`, so reruns stay short.
  → verify: on a fixture page with `Saŋ, santaŋ` and an invented `santaŋx`, `santaŋx` is flagged `unknown` and `santaŋ` is not.
- [x] 1.4 Add `assemble`. Join the page files in `pages.tsv` order into `sources/npc3/npc3.md`, each preceded by a line `[p. 12]` or `[f. 1]` and a blank line. A missing page file prints a `pr.no` warning naming the file.
  → verify: with 3 fixture pages, the output has 3 markers in order and the text of each page verbatim.
- [x] 1.5 Add `pack`. Write `temp/npc3/review_pack/`:
  - **`part_NN.pdf`:** 25 pages per part, A4 landscape, one sheet per page. Left: the image scaled to the page height. Right: the page Markdown rendered with the `markdown` package (`tables` extension), with every word from `flags.tsv` or `sources/npc3/open_flags.tsv` for that file wrapped in `<mark>`. Header: "Book page 12", or "Front matter 1" (the PDF page number was dropped, owner decision 2026-12-07).
  - **`HOW-TO-REVIEW.pdf`:** the content from spec → What it should do, step 7. Include a short example of a correctly filled CSV row.
  - **`corrections.csv`:** UTF-8 with BOM, so Google Sheets and Excel show diacritics correctly. Header only.
  → verify: run on the 3 fixture pages. Open `part_01.pdf`: the image is on the left, the text on the right, highlights visible, header correct. Check that `corrections.csv` opens with its header.
- [x] 1.6 Create `tests/test_npc3_check.py` covering: ASCII folding and the ŋ→ṃ lookup normalisation (applied the same way to the key and the probe), the `unknown` flag on the fixture, `assemble` order and markers, and front-matter placement of PDF-only pages on a synthetic `pages.tsv`. Each test must fail for a distinct reason.
  → verify: `uv run pytest tests/test_npc3_check.py -v` all pass. Then `uv run ruff check --fix scripts/npc3_check.py`, `uv run ruff format scripts/npc3_check.py`, `uv run pyright scripts/npc3_check.py` and `uv run --with pyrefly pyrefly check --min-severity warn scripts/npc3_check.py`, all clean.
- [x] 1.7 Phase check: rerun `fetch` (it must skip everything already downloaded) and the tests. Write the handoff entry.
  → verify: the second `fetch` downloads 0 files and the tests pass.

## Phase 2 — Pilot transcription — *Claude*

⚠️ MODEL SWITCH REQUIRED: this phase needs a Claude session that can launch Sonnet subagents and read images.

- [x] 2.1 Write `kamma/threads/20261207_npc3_transcription/transcribe_prompt.md`. It must contain:
  - the rules from spec → What it should do, step 3, word for word;
  - the input: rows of `pages.tsv` (file, image path, PDF render path for a fallback look);
  - the output: write only `sources/npc3/pages/<file>.md`;
  - the report back: a list of uncertain readings, plus any page whose image does not match its expected printed number.

  Write `resolve_prompt.md`. Its input is the `flags.tsv` rows for given files. For each flag, view the image (and the PDF render if unclear), then either fix the page file or append `file | word | as printed | reason` to `sources/npc3/resolved.tsv`. Append anything it cannot settle to `sources/npc3/open_flags.tsv`. It must never change text that is not flagged.
  → verify: both files exist and name every output path. The rules section matches the spec text.
- [x] 2.2 Transcribe the pilot set: every `f*` row plus `p001`–`p014` from `pages.tsv`, in batches of up to 5 rows per Sonnet subagent, in rounds (Architecture Decisions → Subagent rounds).
  → verify: every pilot file exists and is non-empty, and none contains HTML (`grep -l '<' sources/npc3/pages/*.md` finds nothing). Uncertain readings are collected into the handoff.
- [x] 2.3 Run `uv run python scripts/npc3_check.py report`, then resolve the pilot flags with Sonnet subagents. Each resolver gets pages it did not transcribe.
  → verify: rerunning `report` leaves pilot flags only for entries in `open_flags.tsv`.
- [x] 2.4 Phase check: `assemble` and `pack` run on the pilot set. Write the handoff entry with flag counts per kind and the OCR ratio range.
  → verify: `sources/npc3/npc3.md` holds every pilot marker, and `review_pack/part_01.pdf` opens.

## Phase 3 — Pilot evaluation — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): accuracy judgement and prompt tuning.

- [x] 3.1 Compare every pilot page file with its image, word by word, including tables and formatting. Log each error the checks missed to `kamma/threads/20261207_npc3_transcription/pilot_errors.md` (`file | book | transcription | kind`).
  → verify: every pilot page is listed as checked. Errors per page are computed.
- [x] 3.2 Decide:
  - **Pass:** at most 1 missed error per page on average, and no systematic error (the same mistake on 3 or more pages). Fix the logged errors and record the decision.
  - **Fail:** revise `transcribe_prompt.md`, and if needed the batch size (minimum 2) or the `report` thresholds. Redo Phase 2 for the pilot once, then evaluate again.
  - **Fails twice:** stop and write a handoff that asks the owner for a decision.
  → verify: `pilot_errors.md` ends with "Decision: PASS" or "Decision: REVISED", with reasons. On pass, every logged error is fixed in its page file.
  - **Result: REVISED** (1.18 errors/page; 3 systematic errors; resolvers rubber-stamped real flags). `transcribe_prompt.md` and `resolve_prompt.md` rewritten, spec date fixed to 1950. **Batch size set to 3 pages per agent** (each page now needs the PDF render and zoom crops, so 5 pages would overload one agent). The script changes and the redo follow in Phase 3b.

## Phase 3b — Pilot redo after REVISED

### 3b.A Script tuning — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): script changes and tests.

- [x] 3b.1 `report`, `ocr` check: keep a flag only for a near-miss. In each `replace` opcode, for every page word of 3+ letters, find the most similar OCR word in that opcode's OCR span (`difflib.SequenceMatcher(None, a, b).ratio()` on the folded forms); flag the page word when that ratio is ≥ 0.6 and the folded forms differ. Drop `insert`/`delete` flags and one-sided OCR words. Put the OCR word at the start of `context`: `ocr: <ocr word> | <±5 words>`. Keep the per-page ratio unchanged. Add tests: (a) `antithethics` against OCR `antithetics` is flagged; (b) OCR garbage `Sinai` against `Sānaŋ` is not flagged (ratio < 0.6); (c) an OCR-only word with no page counterpart is not flagged.
  → verify: `uv run pytest tests/test_npc3_check.py -v` passes; ruff, pyright and pyrefly clean on `scripts/npc3_check.py` (Pre-Completion Validation). **Done (Sonnet 5.5, on owner's instruction, not Fast tier):** real count 343 `ocr` flags (+196 `unknown`); the spec's `Sānaŋ`/`Sinai` example scores exactly 0.6 so it IS flagged, and the test uses `Xqz` instead; threshold unchanged. First archive the old resolutions so they do not hide flags: `mv sources/npc3/resolved.tsv sources/npc3/pilot1_resolved.tsv`. Then `report` on the first-pilot pages gives roughly 400 `ocr` flags (the Phase 3 prototype estimated 396; record the real count) and still flags `antithethics` (f07), `khilaŋ` (p008) and `vattatī` (p009).
- [x] 3b.2 `pack`: (a) render the book's own item numbers. Before `markdown.markdown`, escape a leading `N.` at the start of a line or after list indentation (`9.` → `9\.`) so it is not turned into an auto-numbered list; the page files stay unchanged. (b) In `HOW-TO-REVIEW`, add to "What to ignore": the space the book sets before ; : ? and inside quotation marks. Add a test that a page text `4. a\n\n6. b` renders with `4.` and `6.` visible.
  → verify: tests pass, all four checks clean. `pack` on the pilot shows p010 items 4 and 6 and p011 items 15–22 and 9 with the book's numbers (open `part_01.pdf`).
- [x] 3b.3 Archive the first pilot pages so the redo starts clean, without deleting anything: `mv sources/npc3/pages sources/npc3/pilot1_pages` (gitignored data, kept for comparison; `resolved.tsv` was already moved in 3b.1). Write the handoff entry.
  → verify: `sources/npc3/pages/` and `sources/npc3/resolved.tsv` no longer exist; `pilot1_pages/` holds 22 files and `pilot1_resolved.tsv` 1,372 lines.

### 3b.B Pilot redo — *Claude*

⚠️ MODEL SWITCH REQUIRED: a Claude session that launches Sonnet subagents.

- [x] 3b.4 Transcribe the pilot set again (f01–f08, p001–p014) with the revised `transcribe_prompt.md`: 3 pages per Sonnet agent, rounds of at most 5 agents (Architecture Decisions → Subagent rounds). Then `report`, then resolvers with the revised `resolve_prompt.md` on pages they did not transcribe. Then `assemble` and `pack`. Write the handoff entry with flag counts, fixes made by resolvers, and the uncertain readings.
  → verify: 22 non-empty page files, no HTML; rerun of `report` leaves flags only for `open_flags.tsv` entries; `part_01.pdf` opens.

### 3b.C Second evaluation — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier).

- [x] 3b.5 Repeat 3.1 on the redone pilot, using the errors in `pilot_errors.md` as a checklist as well as reading each page in full. Append a section "Second evaluation" with the same tables and a decision line: PASS (then fix every logged error and go on to Phase 4) or FAIL TWICE (then stop and write a handoff asking the owner for a decision).
  → verify: the section ends with "Decision: PASS" or "Decision: FAIL TWICE", with reasons; on PASS every logged error is fixed in its page file.
  - **Result: FAIL TWICE** (0.45 errors/page, down from 1.18; one systematic error remains: bold extent in numbered item headings on p002, p003, p004, p014). No page file changed. **Owner decision needed before Phase 4** (see handoff); recommendation: add one prompt note, fix the 10 logged errors, proceed.
  - **Owner decision (2026-12-07): accept the pilot** with the recommendation (3b.6, 3b.7), then Phase 4.
- [x] 3b.6 Add to `transcribe_prompt.md` → Bold and italic: the bold extent of numbered item headings, and bold CHAPTER lines in the table of contents. *(Pro)*
  → verify: the note is in the prompt; the Rules section is still word for word the spec.
- [x] 3b.7 Fix the 10 errors logged in `pilot_errors.md` → Second evaluation in the pilot page files, each checked against the PDF render. Create `sources/npc3/open_flags.tsv` with the p012 `samhi` row (book prints a dot under the a). Rerun `assemble` and `pack`. *(Pro)*
  → verify: each logged error is fixed (grep), `report` leaves no flag outside `resolved.tsv`/`open_flags.tsv`, `npc3.md` has 22 markers.
  - Done: all 10 fixed (p001 also got bold forms; p002 heading 3 and p004 heading 8 keep a bold gloss, as printed; p014 person labels bold). `report`: 0 flags. `npc3.md`: 22 markers. `part_01.pdf`: 25 pages.

## Phase 4 — Full transcription — *Claude*

⚠️ MODEL SWITCH REQUIRED: Claude session with Sonnet subagents.

- [x] 4.1 Transcribe every remaining `pages.tsv` row with the final `transcribe_prompt.md`. Batches of up to 5 (or the size Phase 3 set), in rounds (Architecture Decisions → Subagent rounds). In waves of up to 50 pages, run `report` and resolve that wave's flags before starting the next wave. Write a handoff entry after each wave, so an interrupted run can resume.
  → verify: after each wave, its files exist and are non-empty, and its flags are cleared to `resolved.tsv` or `open_flags.tsv`.
- [x] 4.2 Phase check: every `pages.tsv` row has a page file, and the final `report` leaves no unresolved flags.
  → verify: a script check (a count of missing files) prints 0. Every remaining `flags.tsv` row is in `open_flags.tsv`.

## Phase 5 — Assemble and review pack — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes.

- [x] 5.1 Run `assemble` and `pack` on the full set.
  → verify: `npc3.md` has 296 markers in `pages.tsv` order. `review_pack/` holds `part_01.pdf`…`part_12.pdf` (296 pages / 25 per part), `HOW-TO-REVIEW.pdf` and `corrections.csv`. Total sheets in the parts = 296 (count with `pdfinfo`).
- [x] 5.2 Phase check: open 3 random sheets and confirm the image and text belong to the same page (header page number matches the text's content per `pages.tsv`). Write the handoff entry.
  → verify: the 3 sheet checks are recorded in the handoff.

- [x] 5.3 Full-set repeat (Scope change 2; run by Sonnet 5.5 on the owner's instruction, 2026-12-09): run `report`, `assemble` and `pack` on all 296 pages.
  → verify: `report` 0 flags; `npc3.md` has 296 markers in `pages.tsv` order; `review_pack/` holds `part_01.pdf`…`part_12.pdf`, `HOW-TO-REVIEW.pdf`, `corrections.csv`; total sheets across the parts = 296 (`pdfinfo`).
  - **Result (2026-12-09):** `report` 0 flags, `npc3.md` 296 markers in order, 12 parts + HOW-TO-REVIEW + corrections.csv. Deviation: `pdfinfo` counts 316 sheets, not 296: parts 01–10 have 25 each, part_11 has 30 and part_12 has 36, because 20 dense glossary/index pages (p243–p289) overflow the right column onto a continuation sheet (no header). Every page still has its own headed sheet (296 headers).
- [x] 5.4 Open 3 random sheets (at least one from pp. 150–289) and confirm image and text belong to the same page. Write the handoff entry.
  → verify: the 3 sheet checks are recorded in the handoff.

## Phase 6 — Final spot check — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): independent accuracy check.

- [x] 6.1 Pick 5 random pages from printed pp. 1–92 (Chapters I–III, the paradigm-heavy part) that were not in the pilot. Compare each with its image word by word. Fix and log any error in `pilot_errors.md` under "Final spot check". If there are more than 5 errors in total, check 5 more pages and report the error pattern to the owner.
  → verify: the log lists the 5 (or 10) pages checked, with an error count. Fixed pages are reassembled and re-packed (`assemble`, `pack`).
  - **Result (partial run, Opus 5.5):** 10 pages checked (p019, p028, p033, p034, p039, p054, p057, p066, p085, p088). 13 errors (1.3/page), 7 without printed rules; no word or diacritic errors. All fixed; `report` 0 flags, `npc3.md` 157 markers, pack 7 parts / 157 sheets. Pattern reported to the owner (`pilot_errors.md` → Final spot check): printed rules missing on p001–p071, roman `(a)` labels left in 6 files. **Owner decision pending** before upload.
- [x] 6.2 Phase check: write the final handoff for the owner. It names the review-pack folder to upload, the reviewer's instructions file, and how to return `corrections.csv`.
  → verify: the handoff entry exists and lists those three items.
- [x] 6.3 Owner decision (2026-12-07): option (a), in a new Claude session with Sonnet subagents, before upload. *(Claude)*
  - **Rules:** for each of `p001`–`p071`, view the processed scan (rules are visible at full-page size, so no zoom is needed) and insert a `---` line, with a blank line before and after, wherever the book prints a short horizontal rule between sections. The footnote separator line is not a rule. The 5 pages fixed in 6.1 (p028, p034, p039, p054, p066) are already done; check them only. Change nothing else.
  - **Labels:** in p084, p105, p106, p129, p130, p131, write each roman `(a)`/`(b)`/`(c)`/`(d)` label as `(*a*)` after confirming the italic letter on the scan (28 labels).
  - Batches of about 10 pages per agent, rounds of at most 5 agents (Architecture Decisions → Subagent rounds). Each agent reports per page: rules added (count and position) and labels changed.
  - Then `report`, `assemble`, `pack`. Append the result to the handoff.
  → verify: `grep -c '^---$'` per page matches the agents' counts; `grep -P '(?<!\*)\((a|b|c|d)\)(?!\*)'` finds nothing in the 6 files; `report` 0 flags; `npc3.md` 157 markers; pack 157 sheets. Spot-check 3 pages with added rules against their scans.
- [x] 6.4 Full-set repeat (Scope change 2; Opus 5.5, 2026-12-09): pick 5 random pages from printed pp. 150–289 (seeded, logged). Compare each with its image word by word; judge bold in the PDF render. Fix and log errors in `pilot_errors.md` under "Final spot check — second half". If more than 5 errors, check 5 more and report the pattern. Gather evidence on the open owner decisions (bold vocabulary headwords p240–p283; tight spacing after commas; middle dots) from the sampled pages, but change no convention without the owner.
  → verify: the log lists the pages checked with an error count; `report` 0 flags; `assemble` 296 markers; `pack` rebuilt if any page changed.
  - **Result (Opus 5.5):** p220, p223, p245, p257, p289: **0 errors**, no second sample. No page changed, so `pack` was not rerun (Phase 5.3 pack is current). Evidence for decisions (a) and (c) in `pilot_errors.md` → Final spot check — second half.
- [x] 6.5 Phase check: handoff for the owner (second upload part_08 onward, open decisions with evidence).
  → verify: the handoff entry exists.

## Phase 7 — Apply human corrections — *Claude*

Starts only when the owner places the reviewer's filled `corrections.csv` at `sources/npc3/corrections_returned.csv`. Until then this phase stays open.

⚠️ MODEL SWITCH REQUIRED: a Claude session that can read images (each correction is confirmed against the image).

- [ ] 7.1 For each row: find the page via `book page`, locate the text via `nearby words`, confirm against the image, then apply it. Reviewers may have typed ASCII codes (HOW-TO-REVIEW: `aa ii uu`, `.t .d .n .l`, `~n`, `"n`, `m'` = ṁ, `{ng}` = ŋ); decode them, with the image deciding the final letter. Rows that cannot be located, or that the image contradicts, go to `sources/npc3/corrections_unapplied.tsv` with a reason.
  → verify: every CSV row is either applied (as a diff in the handoff) or listed in `corrections_unapplied.tsv`.
- [ ] 7.2 Phase check: run `assemble` and `pack`. Write the handoff entry.
  → verify: `npc3.md` is rebuilt, and a spot check of 3 applied corrections shows them in `npc3.md`.
