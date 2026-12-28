# Spec: DPD checks find DPD's own example sentences

Source: `kamma/draft/dpd-example-match-handoff.md`, split from `kamma/draft/sbs-sync-preexisting-handoff.md` (its former task 6). This thread must finish before that handoff's task 2 (POS).

## Overview

Owner rule (2026-11-26): if a DPD headword quotes the key sentence (or a near-identical one) in `example_1` or `example_2`, that is strong evidence for the key's reading of the word under that headword (POS, grammar, gloss). Change that reading only for a real grammatical error, not for a different but valid interpretation. The course often took DPD's examples in the first place, so the material should match DPD. In rare cases this means suggesting a change to DPD.

The case that set the rule is `kallaṃ` in SN22.59 (`docs/bpc_key/9_class.md:90`, item 5). The audit fix in `d35b4299` changed it from `ind` "is it suitable?" to `adj nt.nom.sg`. DPD id 20715 `kallaṃ` (ind) quotes this sentence in `example_1`, so the owner had the key row and the exercise row reverted to `ind`.

This thread:
1. Makes three read-only checkers apply the rule.
2. Calibrates the match threshold on real data.
3. Re-evaluates the audit fixes already applied and the audit suggestions still pending.
4. Applies the verdicts the owner approves.

## Current behaviour (verified 2026-11-26 by reading the source and querying the DB)

- `scripts/verify_key.py --dpd`:
  - `DpdDb.lookup` reads `lookup.headwords` (ids) and `lookup.grammar` (JSON `[lemma, pos, grammar]` triples) for a form, trying the form variants `word`, `word.lower()`, and final `m`→`ṃ`.
  - `classify_row` gives IMPOSSIBLE / NOT-FOUND / AMBIGUOUS / ROOT-MISMATCH. It never reads `example_1`/`example_2`.
  - `Row.sentence` is the key's Pāli sentence: the item line plus its indented continuation, with links and `**` stripped.
  - The TSV report has no code consumer. Only `README.md`, `kamma/tech.md` and the script docstring describe it.
- `kamma/audit/scripts/dpd_lookup.py`: a 25-line stdlib script. For each argv word it prints one line per headword (lemma match or `lookup`-table headwords). It has no options.
  - `kamma/audit/scripts/` and `kamma/audit/audit-guide.md` are symlinked into other projects, so the kit must stay self-contained: stdlib plus sibling imports only, no `tools/` or `scripts/` imports.
- `kamma/audit/scripts/sbs_sync.py check`:
  - `check_key` emits `POS` issues as `"{loc} id {hid} {lemma} | dpd {pos} vs key '{key_pos}' ({bold})"`, comparing the SBS headword's POS with the key table cell. It does not look at the headword's DPD examples.
  - `norm()` strips tags and `[^n]` footnote markers, applies NFC and lowercase, strips punctuation including apostrophes, and collapses spaces.
- Packaging: `pyproject.toml` packages only `tools` and `scripts`. `tests/`, `temp/` and `kamma/audit/scratch/` are git-ignored.
- **Matching facts:**
  - Plain containment either way, which the handoff proposed, does **not** match the `kallaṃ` case. Key `yaṃ aniccaṃ dukkhaṃ …` and DPD `yaṃ pan'āniccaṃ dukkhaṃ … no h'etaṃ, bhante` share no substring that covers either side.
  - Word coverage of the shorter side is 0.93.
  - Calibration over all 9,055 eligible BPC+IPC key rows:
    - word coverage ≥ 0.85 with a 4-word floor matches 2,103 rows;
    - plain substring matches 1,628 rows, misses `kallaṃ`, and accepts 2–3-word DPD phrases such as `kāyassa bhedā`.
  - Coverage-only matches spot-checked as genuine: `saṅkhāra 3` (bpc 5), `kata 1` (bpc 6), `ajesi` (bpc 5).
- **Applied fixes:**
  - `d35b4299` changed `docs/bpc_key` + `docs/bpc_ex` (30 files).
  - `b4df24ea` changed `docs/ipc_key` + `docs/ipc_ex`.
  - `a70fb0af` applied the IPC lesson audit fixes (`docs/ipc`).
  - The apply commits removed applied rows from the audit files ("remove the applied rows from the audit"). The owner also removes rejected rows. So the rows still in the audit files are not yet applied.
- **Audit files:** `kamma/audit/bpc-key-audit.md`, `kamma/audit/ipc-key-audit.md`, `kamma/audit/ipc-audit.md`.
  - Finding rows are in sections A–I, with columns location | `Current` excerpt | problem | `Suggested` | confidence.
  - Each file has a GOLDEN RULE section for applying fixes:
    - sync the prefilled cells in `docs/*_ex`;
    - make the translation match a changed reading;
    - sync the SBS table with `sbs_sync.py`, with owner approval before any DB write.

## What it should do

1. **Match rule.**
   - `example_coverage(a, b) -> float`: normalise both with `norm` and split into words. Return the share of the shorter side's words that occur in the longer side. Return 0.0 if the shorter side has fewer than `EXAMPLE_MIN_WORDS` (4) words.
   - `example_matches(a, b) -> bool`: `example_coverage(a, b) >= EXAMPLE_COVERAGE` (0.80, owner decision 2026-11-26; built at 0.85).
   - Containment either way is the 1.0 case.
   - Before normalising, `example_coverage` strips item-line marks from the start of each side: a parenthesised mark (`(simpl)`, `(modif)`, `(Dhp 313)`) and a bare citation (`UD-a 43`, `DNa2.3`, `VV 52`, `APA 3`). Added after the Phase 3 review: these tokens cost short sentences 0.12–0.25 coverage.
   - "Near-identical" includes a parallel passage with the same wording around the word (owner decision 2026-11-26).
2. **verify_key `--dpd`:** new bucket `EXAMPLE-CONFLICT` (check `example`).
   - **Which headwords:** for each eligible row with a sentence, take the form's `lookup` headword ids and keep those whose `example_1`/`example_2` matches `row.sentence`.
   - **When to report:** if any such headword exists and the key agrees with none of them, report the row.
   - **Agreement:**
     - the key POS agrees with the headword POS (`pos_agrees`);
     - and, when the key grammar parses (`parse_key_tag`), at least one `lookup.grammar` reading for that headword's lemma matches it (`reading_matches`).
   - **Reported readings:** `dpd_readings` holds the matched headwords' readings. These are the preferred readings.
   - **Output:** the console summary gains the bucket count, and the docstring bucket list gains one line. Existing buckets, the TSV columns and `row_key` are unchanged.
3. **dpd_lookup.py:** optional `--sentence "<pāli>"`. Prefix every headword line whose `example_1`/`example_2` matches with `EXAMPLE `. Without the flag, output is byte-identical to today.
4. **sbs_sync check:** append ` | DPD example = this sentence: question the key` to a `POS` issue whose SBS headword has a DPD `example_1`/`example_2` matching the key sentence. No new issue kinds.
5. **Docs:**
   - `kamma/audit/audit-guide.md`: the owner rule and `--sentence` in step 2, plus the Scripts list.
   - `README.md`: the `verify_key.py` entry gets the new bucket; the `dpd_lookup.py` entry gets the flag.
   - `kamma/tech.md` → Key verification: the bucket list.
6. **Threshold calibration (owner gate).**
   - Write `kamma/audit/scratch/example-match-calibration.md` with:
     - match counts for 0.80 / 0.85 / 0.90 coverage, and min words 3 / 4 / 5;
     - all matches with coverage in [0.80, 0.90);
     - all matches with a 4–5-word shorter side;
     - 30 random matches above 0.90;
     - possible misses: non-matches in [0.70, 0.85) whose example bolds the row word.
   - A Pro-tier review marks each listed row as a true or false match and proposes the constants.
   - The owner signs off before the re-evaluation starts.
7. **Re-evaluation (read-only).** Write `kamma/audit/scratch/example-match-reeval.md`:
   - **a. Applied fixes:**
     - Scope: every table row whose POS, grammar or gloss `d35b4299`, `b4df24ea` or `a70fb0af` changed, where a DPD headword quotes that sentence.
     - Columns: old reading, new reading, DPD id/lemma/pos with the matching example, coverage.
     - Flag `moved away from DPD example` when the old reading agreed with the example headword and the new one does not.
     - Rows that cannot be paired are listed as `unpaired`. Lesson rows with no key sentence are counted as n/a.
     - `kallaṃ` is the reference row.
   - **b. Pending suggestions:**
     - Scope: rows still in the three audit files whose `Current` excerpt is still found within 2 lines of the cited line (the `verify_rows.py` test). Rows that fail the test are listed as `stale`.
     - Keep the rows whose `Suggested` changes a word's POS, grammar or gloss in a sentence DPD quotes under that word's headword.
     - Rule-based verdicts:
       - `drop` when the current reading agrees with the example headword and the suggestion does not;
       - `keep` when the suggestion agrees with it;
       - `owner` otherwise.
8. **Verdict review (Pro tier, owner gate).**
   - **Which rows:** every flagged row in section a and every `owner` row in section b.
   - **Final verdict:** one of `revert`, `keep fix`, `drop suggestion`, `keep suggestion` or `suggest DPD change`. The last one only produces a list; nothing is written to DPD.
   - **Added in Phase 5 (2026-11-26):** the Phase 4 heuristic also kept notation/consistency findings. Two more verdicts:
     - `out of scope`: the suggestion changes nothing the DPD example decides (DPD decides the headword's POS, its own grammar note and its gloss, not a choice between valid `lookup` readings, notation, compound type, roots, layout or translation wording). The row stays in the audit, untouched.
     - `partial`: the verdict covers only the matched word's part of a multi-part finding; the row stays in the audit for its other parts.
   - **Replacement text:** exact new cells (key row, prefilled `docs/*_ex` row, translation line).
   - **Rule-based rows:** each gets a confirm or an overturn.
   - **Gate:** the owner approves or rejects each row.
9. **Apply approved verdicts:**
   - write the approved text to `docs/*_key`, `docs/*_ex` and the translation lines, and run `verify_key.py`;
   - remove the applied and approved-`drop` rows from the audit files;
   - sync SBS with `sbs_sync.py`, behind its own owner gate and a backup.

## Assumptions & uncertainties

- **Code placement (decision).**
  - `example_coverage`, `example_matches` and their constants live in `sbs_sync.py` next to `norm`. `dpd_lookup.py` imports them as a sibling.
  - `verify_key.py` carries a byte-identical copy of `norm`, both functions and both constants, with a comment naming the twin. Each copy is tested on the same cases.
  - The alternatives (packaging `kamma`, or `tools/` plus a copy in the kit) duplicate just as much or need config changes.
  - If pyright cannot resolve the sibling import in `dpd_lookup.py`, execution stops and reports. No `sys.path` hacks.
- **Lemma strings:** the `lookup.grammar` lemma strings are assumed to equal `dpd_headwords.lemma_1`, possibly without the homonym number. Plan task 1.1 verifies this and fixes the filter rule.
- **Thresholds:** settled in Phase 3 at 0.80 / 4 (review in `kamma/audit/scratch/example-match-calibration.md`: 0 false pairs at ≥ 0.85, 4 in [0.80, 0.85), all with the same POS). Calibrated on today's data only.
- **Pending rows:** "pending" relies on the apply commits removing applied rows, plus the excerpt test. A row applied in other words shows up as `stale`, not as pending.
- **Pairing commit rows:** diff rows are paired with key items by file + word + nearest item header. A commit that also renumbered items can leave rows `unpaired`.
- **`a70fb0af`:** it probably gives few or no matches, because lesson tables mostly have no key sentence. This was verified only from its file list.
- **Unknown in advance:** how many EXAMPLE-CONFLICT rows, flagged fixes and pending matches there will be.

## Constraints

- **Read-only (Phases 1–5):** dpd-db and `docs/` are read-only. dpd-db's own uncommitted work (`AGENTS.md`, `gui2/data/*`, …) is never touched. Only `dpd.db` may be written, and only in task 6.3 after approval.
- **Never drop data** from `docs/`. Edits replace cells only as approved.
- **Audit kit:** stays stdlib-only and keeps its plain `print` style. `verify_key.py` uses `tools/printer.py`. `--dpd` stays advisory; the structural layer and exit code are unchanged.
- **Tests:** in the git-ignored `tests/`, run by file path (`uv run pytest tests/test_x.py`), never the bare suite.
- **Before reporting Python complete:** ruff check --fix, ruff format, pyright, and pyrefly `--min-severity warn`, all clean.
- **Before any commit touching `docs/*_key`/`docs/*_ex`:** `uv run python scripts/verify_key.py` must exit 0.
- **Owner gates:** threshold (task 3.2), verdict table (task 5.2), SBS writes (task 6.3).
- **Hindi** is out of scope.

## How we'll know it's done

- **Fixture tests:**
  - `example_matches` in both copies: the kallaṃ pair is true; a 3-word phrase is false; unrelated sentences are false.
  - verify_key: `kallaṃ | adj | nt.nom.sg` with SN22.59 gives EXAMPLE-CONFLICT; `kallaṃ | ind | -` gives none; the same adj row with an unrelated sentence gives none.
  - dpd_lookup: `--sentence` marks only the matching headword, and the no-flag output is unchanged.
  - sbs_sync: the POS suffix appears only when the example matches.
- **Real DB:**
  - `dpd_lookup.py kallaṃ --sentence "<SN22.59 key sentence>"` marks `kallaṃ` (ind) only.
  - `verify_key.py --course all --dpd` prints an EXAMPLE-CONFLICT count, and the current bpc 9 kallaṃ row is not in it.
  - `verify_key.py` exits 0.
- **Calibration file:** records the owner's threshold decision, and the constants equal it in both copies.
- **Re-evaluation file:** has sections a and b with counts and kallaṃ as the reference row. Every flagged row has a final, owner-marked verdict.
- **Approved verdicts applied:**
  - `git diff docs/` touches only the approved locations, with exactly the approved text;
  - the audit files lose only the applied and approved-`drop` rows;
  - `sbs_sync.py check <file> --since <pre-apply rev>` shows no new issue for the touched files.
- **Lint and types:** clean on the three scripts.

## What's not included

- Writing DPD headwords (the `suggest DPD change` rows are a list for the owner).
- Gloss comparison inside `verify_key` (gloss is judged by hand in Phase 5 only).
- Making AMBIGUOUS rows count as settled when an example matches.
- Rows with no DPD example match. The other pending audit rows stay with the normal audit application.
- The other sbs-sync-preexisting handoff tasks (TRANS/PALI/ORPHAN/NO-SBS, pre-existing POS).
- Packaging changes, or a shared module across `tools/` and the audit kit.
- Hindi.
