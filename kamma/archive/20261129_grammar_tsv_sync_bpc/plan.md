# Plan: Grammar TSV sync, BPC

Spec: `kamma/threads/20261129_grammar_tsv_sync_bpc/spec.md`. Rule: `kamma/edits/guide.md` → Rules → Grammar TSV sync. IPC follow-up: `kamma/drafts/grammar-tsv-sync.md`.

## Architecture Decisions

- **Updater fix is minimal and in dpd-db:**
  - a `GRAMMAR_CSV_MODELS` dict (`cl_sum_gramm.csv` → `pali class Grammar`, `cl_sum_sandhi.csv` → `pali class Sandhi`, `cl_sum_abbr.csv` → `pali class abbrev`) in `scripts/export/sbs_anki_deck_config.py`;
  - an optional `model_name` argument on `update_from_csv` (default: `deck_config.model_name`), passed by the grammar loop in `sbs_anki_updater.py`;
  - `pr.red` when the model is missing;
  - `sandhi`, `details`, `result`, `meeting` added to the grammar `field_map`.

  No subdeck placement in code: subdecks stay manual (owner).
- **Comparison is done by agents, not a script** (one-time pass, owner decision). The output is `proposals.md`, the single file the owner reviews.
- **Fan-out:** 5 Sonnet subagents, one per subdeck group (02–04, 05–06, 07–09, 10–11, 12–14), each writing to `kamma/threads/20261129_grammar_tsv_sync_bpc/scratch/group_<k>.md`. The Pro model verifies each finding against the quoted lesson text before it enters `proposals.md`.
- **English and Russian change together;** new rows get all columns, including `native`.
- **The real Anki collection is never written by this thread.** The owner runs `scripts/bash/update_decks.sh` (back up the collection first).

## Model Strategy

| Phase | Tier | Reason |
| --- | --- | --- |
| 1 Fix updater | Fast | test-first code fix, validation |
| 2 Compare & propose | Pro | linguistic judgment, finding verification, Russian drafting |
| 3 Owner review | (owner) | owner marks verdicts; agent records them |
| 4 Apply | Fast | mechanical TSV edits, rebuild, tests |
| 5 IPC handoff | Pro | distil thread experience into the IPC draft |

## Phase 1 — Fix the Anki updater for new grammar rows — *Fast*

- [x] 1.1 Failing tests first, in `../dpd-db/tests/test_sbs_anki_updater_values.py`. Reuse `FakeNote`/`FakeCollection`; extend `FakeCollection` to record the model id passed to `new_note` if needed. (Owner-approved extra: fix the pre-existing red `test_csv_keys_are_normalized_before_matching_and_deleting`, which passes `str(csv_path)` to a `csv_path: Path` argument since 7a2ab929c.)
  - (a) `update_from_csv` with a `cl_sum_gramm.csv` row whose `id` is not in the collection creates a note with model `pali class Grammar` and fills `gramma` and `eng`;
  - (b) the same for `cl_sum_sandhi.csv` → `pali class Sandhi`, filling `details`;
  - (c) an existing Sandhi note gets an updated `details`.

  → verify: `uv run pytest tests/test_sbs_anki_updater_values.py -v` (in dpd-db) fails on (a), (b) and (c); paste the failure lines here before 1.2.

  Failure lines (before 1.2), all three new tests:
  ```
  E       TypeError: update_from_csv() got an unexpected keyword argument 'model_name'
  FAILED tests/test_sbs_anki_updater_values.py::test_update_from_csv_creates_grammar_note_with_grammar_model
  FAILED tests/test_sbs_anki_updater_values.py::test_update_from_csv_creates_sandhi_note_with_sandhi_model
  FAILED tests/test_sbs_anki_updater_values.py::test_update_from_csv_updates_existing_sandhi_details
  3 failed, 3 passed
  ```
  Note: (c) is a regression guard — its behaviour already worked at HEAD (probe: existing Sandhi `details` updates), so it can only fail on the missing argument before the fix.
- [x] 1.2 Implement the fix from Architecture Decisions in `scripts/export/sbs_anki_deck_config.py` and `scripts/export/sbs_anki_updater.py`. Read `../dpd-db/AGENTS.md` first.

  → verify: `uv run pytest tests/test_sbs_anki_updater_values.py tests/test_anki_class_grammar.py -v` (in dpd-db), all pass. — 9 passed.
- [x] 1.3 Phase check (in dpd-db, on the two changed files plus the test):
  - `uv run ruff check --fix <files>`
  - `uv run ruff format <files>`
  - `uv run pyright <files>`
  - `uv run --with pyrefly pyrefly check --min-severity warn <files>`

  → verify: all clean; `git -C ../dpd-db status --short` shows only those three files as changed by this thread (nothing under `shared_data/`).

  Done: ruff + format clean, pyright 0 errors on both source files, pyrefly 0 diagnostics, changed files exactly the three. Extra in-scope fix required by pyrefly: `make_data_dict` now skips a note whose `note_type()` is `None` (pre-existing `unsupported-operation` error that the pre-commit pyrefly hook would have blocked).

## Phase 2 — Compare and propose — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): linguistic checking and verification

- [x] 2.1 Confirm the lesson-page column of the spec's subdeck map by reading the headings of each `docs/bpc/class_*/*.md`. Write the final map at the top of `proposals.md`, plus BPC grammar topics with no TSV.

  → verify: all 45 BPC TSVs (spec's "44" miscounts its own table; see handoff) appear in the map with at least one lesson file; every listed lesson file exists (`ls`).

  Done: map in `proposals.md`; script check → 45 TSVs = `sheet_order.txt` positions 1–45, row counts match, 0 missing lesson files.
- [x] 2.2 Launch 5 Sonnet subagents, one per group, in one message. Brief each with:
  - its TSVs (full paths) and lesson files;
  - the correctness checks (tag fits form under the lesson paradigm/rules; `related` alternates; case/person meaning in `eng`; `decl-con`/`pattern` consistency; no lexical gloss check);
  - the coverage check (every ending, case/number or person/number and alternate the lesson teaches: covered or missing);
  - the output format (`id`, column, old, proposed, lesson file, quoted lesson text, kind, plus per TSV: rows checked and a coverage list);
  - read-only on everything except its own scratch file.

  → verify: 5 files `scratch/group_1..5.md` exist; each TSV of the group has a section with a rows-checked count equal to its data-row count (`wc -l` minus 1).

  Done: 45 TSV sections across the 5 files, 0 row-count mismatches (csv count). Brief: `scratch/brief.md`.
- [x] 2.3 Verify every subagent finding:
  - re-read the quoted lesson text and the TSV row; drop or correct unsupported findings, logging the reason in the group file;
  - for each kept `eng` change, write the matching `native` change;
  - for each `missing` item, draft a new row (a common word in that pattern, all columns, `native` included) with a new `id`.

  → verify: an id-uniqueness check across all 65 TSVs plus the proposed ids prints 0 duplicates; every finding in `proposals.md` has a quoted lesson line.

  Done: verdicts, drafted rows and drop reasons are in each `scratch/group_<k>.md` under "Main-agent verification (task 2.3)". Quote check (scratchpad `qcheck.py`): all quotes verbatim except 2 subagent splices, both corrected. Id check: 2246 existing + 79 proposed, 0 duplicates (10 first-draft ids clashed with `assim`/`cond`/`vuddhi` and were renumbered). The quoted-line check on `proposals.md` itself moves to 2.4, where the findings land.
- [x] 2.4 Finish `proposals.md`:
  - one section per TSV (counts, coverage list, findings table with an empty owner column);
  - an owner-notes section: placement mismatches (`abs`, `ger`, `adv_place` → 07; `inf` → 08; `roots` → 04, plus any found), suspected lesson-page errors, and a list of new ids.

  → verify: 45 TSV sections (`grep -c '^## '` minus the fixed sections); `git status --short docs/` is the same as at the thread start.

  Done: everything below the marker line in `proposals.md` is generated by `scratch/build_proposals.py` (finding data + checks) and `scratch/owner_notes.md` (notes text); re-run `python3 kamma/threads/20261129_grammar_tsv_sync_bpc/scratch/build_proposals.py` from the repo root after any edit to them; never hand-edit below the marker except the owner column. The script reads `old` from the TSVs, checks every quote verbatim in its lesson file, id uniqueness across all 65 TSVs, `pattern` labels and eng/native line counts → 45 sections, 87 finding rows, 79 new rows, 0 errors. `grep -c '^## '` = 49 − 4 fixed = 45. `docs/` and `../dpd-db/shared_data/pali_class/grammar` unchanged. Findings have ids `<tsv>-<n>`, new rows `<tsv>-N<n>`. The nt voc pl conflict turned out wider than in 2.3 (`class_11/2_pp.md`, `class_11/3_adj.md` and `class_14/4_ptp.md` also give only `-āni`), and anta_prp 3606–3608 (`-anto`) do not depend on it. Owner note 1 holds both. The map also gained `class_4/5_root_2.md` for `vuddhi`, and the topics table gained the `-i`/`-ū` adjective tables.

## Phase 3 — Owner review — *owner*

- [x] 3.1 Owner fills the verdicts in `decisions.md` (owner request 2026-11-29: a short triage file instead of reviewing all of `proposals.md`): B1–B3 cover the high-confidence findings in bulk, D1–D12 are the doubtful items. The agent then copies each verdict into the `owner` column of every finding and new row in `proposals.md` (bulk verdicts to every item they cover; edits verbatim) and into the Q table.

  → verify: no finding, new row or Q row in `proposals.md` has an empty owner verdict, and each verdict traces to a line in `decisions.md`.

  Done: 182 owner cells filled (87 findings, 79 new rows, 16 Q rows), 0 empty. Script (scratchpad `fill_owner.py`) mapped D1–D12 to ids; everything else = `approve (B1)`. Notable: D4 label is `i-card` (not `i1-card`) and `ā card` → `ā-card` also in 4305, 43432, 43435 (Q12, no finding row; Phase 4 must apply it); D8 abs-N1/ger-N1 and D9 adv_interr-N3 rejected; D12 ātāpī Russian uses `пылкий` in new/changed values; B3 verdict was blank → recorded as no change.

## Phase 4 — Apply — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes

- [x] 4.1 Confirm `git -C ../dpd-db status --short shared_data/pali_class/grammar` is empty; stop and ask if not. Edit the approved cells and append the approved rows at the end of each file: tabs and `<br>` kept, existing ids and row order untouched.

  → verify: a cell-level diff of `HEAD` vs the working tree (csv module, keyed by `id`) lists exactly the approved changes and new ids, nothing else.
- [x] 4.2 Rebuild and test in dpd-db:
  - `uv run python scripts/work_with_csv/anki_class_grammar.py`
  - `uv run pytest tests/test_anki_class_grammar.py tests/test_sbs_anki_updater_values.py -v`

  → verify: the build shows no manifest warnings; tests pass; `temp/anki_csvs/pali_class/grammar/cl_sum_gramm.csv` and `ru_cl_sum_gramm.csv` contain every new id and a sample of 5 changed values (grep).
- [x] 4.3 Write the owner handover in `proposals.md` → Done:
  - new ids to move by hand into their subdeck after `update_decks.sh`;
  - placement mismatches (warning);
  - a reminder to back up the Anki collection before the first import with the updater fix;
  - the dpd-db files to commit (owner commits).

  → verify: the section lists every new id from 4.1.

  Phase 4 done 2026-11-30 (Fast): 158 items applied via scratchpad `apply.py` (csv round-trip is byte-exact); cell diff vs HEAD: 38 files, 114 cells, 76 new rows, ids/order untouched; rebuild clean (1396 grammar rows); 9 tests pass; samples grep-confirmed in both csvs. Owner added after Phase 3: B3 agreed, all `страстн…` → `пылк…` in i_adj (14 cells). Handover is in `proposals.md` → Done.

## Phase 5 — IPC handoff — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): distil the thread experience

- [x] 5.1 Update `kamma/drafts/grammar-tsv-sync.md` for the IPC pass:
  - the subdeck map for 16–27, incl. `alph` → 17, `assim` → 18, split TSVs (`v_sandhi`, `mx_sandhi`, `samasa`) and the 30 `upasagga` rows without `example`;
  - the method that worked: subagent brief and grouping;
  - false-positive patterns found in 2.3;
  - the updater fix (Sandhi fields now sync);
  - Russian handling;
  - the id rule;
  - the owner's open items.

  → verify: the draft has sections "IPC scope", "Method" and "Gotchas", and names this thread as the reference.
- [x] 5.2 If a rule proved wrong or missing, update `kamma/edits/guide.md` → Rules → Grammar TSV sync (keep it short).

  → verify: `git diff kamma/edits/guide.md` shows only that rule, or no change with the reason noted in the draft.

  Phase 5 done 2026-11-30 (Pro): draft rewritten with sections IPC scope, Method, Gotchas, Owner's open items; it names this thread as the reference and corrects its old note that Sandhi fields never synced. Guide rule changed: the old text kept `native` untouched unless named, which contradicts "English and Russian move together"; it now says an `eng` change comes with its `native` change, and adds the cross-TSV new-id rule and the manual subdeck move. `git diff kamma/edits/guide.md` shows only the Grammar TSV sync rule and its Places-table row (both added by this thread's planning, uncommitted).
- [x] 5.3 (Owner follow-up, 2026-11-30) Write the BPC lesson page ↔ grammar TSV map as `kamma/edits/grammar-tsv-map.md` (IPC section left as "not mapped yet"), link it from the Grammar TSV sync rule in `kamma/edits/guide.md`, and record in `handoff.md` and the IPC draft that the IPC thread fills its IPC section.

  → verify: the 45 map rows equal the `proposals.md` map (subdeck, TSV, lesson pages) and every lesson file exists. Done: script compare 45 = 45, identical, 0 missing files.
