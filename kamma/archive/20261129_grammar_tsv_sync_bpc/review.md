## Thread
- **ID:** 20261129_grammar_tsv_sync_bpc
- **Objective:** One-time check of the BPC grammar TSVs (subdecks 02–14) against `docs/bpc/`, apply the approved fixes in English and Russian, and fix the Anki updater's note type for new grammar/sandhi rows.

## Files Changed
- `../dpd-db/scripts/export/sbs_anki_deck_config.py`: `GRAMMAR_CSV_MODELS` (CSV → note type)
- `../dpd-db/scripts/export/sbs_anki_updater.py`: `model_name` override on `update_from_csv`, `pr.red` when the model is missing, skips a note with no note type in `make_data_dict`
- `../dpd-db/tests/test_sbs_anki_updater_values.py`: 3 new tests, the fake collection records the model, a pre-existing red test fixed
- `../dpd-db/shared_data/pali_class/grammar/*.tsv`: 38 files, 110 cells, 76 appended rows
- `kamma/edits/guide.md`: Places row and the "Grammar TSV sync" rule
- `kamma/edits/grammar-tsv-map.md` (new): BPC lesson page ↔ TSV map
- `kamma/drafts/grammar-tsv-sync.md`: IPC handoff (IPC scope / Method / Gotchas / open items)

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | blocking | `pers_pron.tsv` ids 903–906, `native` | Phase 4 wrote the proposals note text into the cells: `unchanged (`мой` = my)` / `unchanged` | Russian cards would show the word "unchanged"; it had already reached `ru_cl_sum_gramm.csv` | Restore the HEAD Russian (D5: `мой` stays) |
| 2 | minor | `aa_fem.tsv` id 23234, `native` | Q3 changed `eng` `O Ganges!` → `o Ganges!`, but `native` stays `О, Ганг!` | The spec says an `eng` change comes with its `native` change, and Q4 set the style `о брат!` | Owner decides: `о Ганг!`, or leave it (the Russian change was not approved, so it is not applied) |
| 3 | nit | `../dpd-db/scripts/export/sbs_anki_updater.py` (grammar loop in `run_pipeline`) | CodeRabbit: notes are matched by `id` alone, so the same id in two grammar CSVs would mix them | Refuted: 2395 ids across the 3 generated CSVs, 0 overlaps; this behaviour is older than the thread | None |

## Fixes Applied
- Finding 1: restored `native` of pers_pron 903–906 to the HEAD values (`меня<br>для меня<br>мой`, `меня<br>со мной<br>для меня<br>мой`, `для меня<br>мой` ×2); deck CSVs rebuilt. Root cause: the `native` column of the D5 rows in `proposals.md` holds a note, not a value, and `apply.py` copied it. Recommendation for finalize: add to the IPC draft Gotchas that `native` notes like "unchanged" are not values.

## Test Evidence
- Independent checker (scratchpad `rcheck.py`; scope: every changed TSV in `shared_data/pali_class/grammar`, every cell vs HEAD, keyed by `id`, against every approve/edit finding and new row parsed from `proposals.md`) → after the fix, all differences are explained: the leftovers are exactly Q1, Q3–Q6, Q12 (4305, 43432, 43435) and the D12 `пылк…` cells, each checked against HEAD. Headers, id order and row lengths are unchanged; 0 duplicate ids across all 65 TSVs; 0 `страстн` left in `i_adj.tsv`.
- Scan of all added diff lines for leaked markup (backticks, `→`, `⏎`, `(empty)`, `unchanged`, `**`) → only finding 1 (now fixed).
- `uv run python scripts/work_with_csv/anki_class_grammar.py` (full rebuild) → clean; 1396 grammar rows; 903–906 show the right Russian in `ru_cl_sum_gramm.csv`.
- `uv run pytest tests/test_anki_class_grammar.py tests/test_sbs_anki_updater_values.py -q` (the 2 thread test files) → 9 passed.
- ruff check, ruff format --check, pyright, pyrefly `--min-severity warn` (the 3 changed dpd-db Python files) → all clean.
- `coderabbit review --agent --type uncommitted --base-commit HEAD` (whole dpd-db working tree) → 1 finding (#3), refuted.
- `git status --short docs/` → empty.

## Not Verified
- The linguistic correctness of the 158 approved items was not re-judged; the owner approved them and the checker confirms they were applied as approved.
- The Russian of the new rows was not checked by a native speaker (owner accepted, D12).
- The updater fix is tested only with fake objects; the `run_pipeline` line that passes `GRAMMAR_CSV_MODELS` has no test. The first real run is the owner's `update_decks.sh`, after a collection backup.
- The dpd-db branch is `sbs-ru`, not `main`; the owner commits there.
- Not from this thread, left untouched: `kamma/audit/ipc-audit.md` (modified) and `kamma/drafts/ex-tables-left-align.md` (untracked) in this repo, plus the unrelated dpd-db edits listed in `handoff.md`.

## Verdict
PASSED
- Review date: 2026-11-30
- Reviewer: Claude Opus 5.5 (fresh session, independent of the implementation sessions)
