# Handoff: IPC grammar TSV sync, classes 23–28

Done 2026-12-03. Owner: "all approve", then "D4 a, approve 1–4" for the lesson edits.

## State

- dpd-db (not committed): 6 TSVs changed — 48 cells + 3 new rows (`scratch/changes.md`, `scratch/build_changes.py`), then D4 (a) in `app.tsv` (6 cells: 2 tags, 2 eng, 2 native; logged at the end of `scratch/changes.md`). Cell diff vs HEAD = exactly the approved list. Rebuild clean (1403 grammar, 710 sandhi, 291 abbrev rows); `tests/test_anki_class_grammar.py` + `tests/test_sbs_anki_updater_values.py`: 9 passed (re-run after D4).
- D4 note: the first recommendation (keep) was wrong; BPC `i_adj` follows the -ī table, so `app` was the outlier. Owner re-decided (a).
- dpd-pali-courses: lesson pages `class_23/2_aa.md`, `4_adhi.md`, `18_vi.md`, `class_24/2_irreg_pass.md` (edit 20261203_05); `kamma/drafts/grammar-tsv-sync.md` and `kamma/edits/grammar-tsv-map.md` updated. `verify_key.py` exit 0.
- Owner's open items (commit, update_decks, subdeck moves for 62901, 65901, 65902, placement warnings, app Russian): `kamma/drafts/grammar-tsv-sync.md` → "Owner's open items (from IPC 23–28)".
