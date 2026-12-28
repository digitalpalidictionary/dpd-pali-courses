# Handoff: IPC grammar TSV sync, classes 16–22

Saved 2026-12-02. Done and archived 2026-12-03: all verdicts applied and committed (dpd-db `9c3a05666`). Only the manual Anki steps remain: `kamma/drafts/grammar-tsv-anki-rearrange.md`.

## How the owner will restart

The owner points a new session at this file and says one of:
- **"all approve"**: every B block and every D item takes the agent's recommended option;
- **"approve all except …"**: the recommended option everywhere except the named items, which get the verdict the owner gives (e.g. "D9 b", "D7 keep", "no D3").

The new session then:
1. writes that verdict under every `Verdict B1:`, `Verdict B2:` and `Verdict D1:` … `D11:` line in `decisions.md`;
2. checks that none is left empty;
3. continues with "Next steps" below.

The recommended options, for "all approve": B1 yes, B2 yes, D1 a, D2 a, D3 yes, D4 yes, D5 yes, D6 a, D7 a, D8 b, D9 c, D10 a, D11 a.

## Model and delegation (owner instruction)

- **Main agent: Pro model (Opus).** If the session is not on Opus, stop and say so.
- **Subagents: fast model (Sonnet)** for self-contained work, e.g. drafting the new rows of one TSV from a precise spec, or a mechanical cross-check. Fewer than 10 agents, one message.
- The main agent keeps for itself:
  - the final check of every value against `decisions.md`;
  - the Russian check (gender, one Russian word per Pāli word across the file, vocative `о …!` lowercase, the same `<br>` line count as `eng`);
  - the apply script and the diff check.

## State

- **Done:**
  - IPC map written in `kamma/edits/grammar-tsv-map.md`;
  - 16 IPC TSVs (classes 16–22) checked by 5 Sonnet agents (`scratch/group_1.md` … `group_5.md`);
  - every finding verified by the main agent (`scratch/verify.md`);
  - triage written (`decisions.md`: B1, B2, D1–D11, placement warnings, suspected lesson-page issues, dropped findings);
  - D9 rows settled (2026-12-03; verdict still open): only the 8 mūla-attested rows in `decisions.md` option (c); the IPC class tables now show the rare alternates (`4_pres.md`, `9_aor.md`, `1_fut.md`), and `10_sum.md` has the Kaccāyana sentence + `[^84]` footnote; index links and later IPC footnote numbers updated.
- **Done 2026-12-03 (owner: "all approve"):** verdicts in `decisions.md`; `scratch/build_changes.py --apply` (57 cells, 2 deletions, 14 new rows in 12 TSVs; list in `scratch/changes.md`); cell diff vs `HEAD` = exactly that list; rebuild clean (1403 grammar rows); 9 targeted tests pass; draft `kamma/drafts/grammar-tsv-sync.md` updated. `grammar-tsv-map.md` unchanged (no row moved between TSVs).
- **Committed** in dpd-db: `9c3a05666`. Anki steps: `kamma/drafts/grammar-tsv-anki-rearrange.md`.
- **Not done (owner):** `update_decks.sh`, manual subdeck moves (list in the draft → Owner's open items from IPC 16–22).
- **dpd-db:**
  - the updater fix (`0c40526c3`) and the BPC TSV sync (`9f3e8960e`) are committed;
  - `97f0fa4aa` (2026-12-02) already removed TSV rows for examples dropped from `docs/ipc` during the audit;
  - on 2026-12-02 the dpd-db working tree for `shared_data/pali_class/grammar/` was clean. Re-check with `git -C ../dpd-db status --short shared_data/pali_class/grammar` before applying; if it is dirty, ask the owner.
- **Anki:** the collection was last modified on 2026-11-29. `update_decks.sh` has apparently not run since the BPC pass, so the 76 BPC new cards may not be imported yet. This thread never writes Anki.
- **dpd-pali-courses working tree:** D9-related changes in `docs/ipc/class_21/4_pres.md`, `9_aor.md`, `10_sum.md`, `docs/ipc/class_22/1_fut.md`, the two `index.md` links, and the footnote renumbering in later IPC classes (22–28). Unrelated: `docs/ipc_key/*`, `docs/bpc_ex/*`, scripts. Don't touch or stage the unrelated ones.

## Next steps

1. **Verdicts** into `decisions.md` (see above).
2. **Build the change list by script** in `scratch/`, e.g. `scratch/build_changes.py`, adapted from `kamma/archive/20261129_grammar_tsv_sync_bpc/scratch/build_proposals.py`:
   - read every `old` value from the TSV with `csv` (`delimiter='\t'`), never by hand;
   - assert each `old` matches what `decisions.md` says;
   - produce the exact new value per approved cell, and the full rows for approved new rows and deletions.
   - New ids: `<file's leading id digits>9<nn>` (or `…99<n>` on a clash), checked unique across **all 65** TSVs.
   - Deletions (D1, D7, and D6 b if chosen) are explicitly owner-approved by the verdict.
3. **New rows (Sonnet subagents allowed, one per TSV):**
   - D4: 1 `m_sandhi` row;
   - D3: 5 `alph` rows (meaning = the letters from `docs/ipc/class_17/1_alphabet_analys.md`);
   - D9: only the 8 rows under option (c) in `decisions.md`, in `reflx`, `perf` and `cond`; the mūla examples are listed there. Do not add the other slots: they have no Sutta/Vinaya mūla example. The rows already carry id, `eng` and `native`; build them as written and check the Russian. The IPC class tables now show the rare alternates, so no further lesson-page change is needed. Use DPD (`uv run python kamma/edits/scripts/dpd_lookup.py <word>`) to re-check the base verbs.
   - Main agent reviews every row and every Russian cell.
4. **D10 / any `eng` change:** remove the same line from `native` (same `<br>` count).
5. **Apply by script:**
   - first prove that a `csv` read + write round-trip is byte-exact on an untouched copy of each target TSV;
   - then apply: changed cells in place, new rows appended at the end of their file, approved deletions removed;
   - keep `sheet_order.txt` and the row order.
6. **Verify:**
   - run a cell diff `HEAD` vs the working tree, keyed by `id`: it must list exactly the approved items;
   - grep for stray notes in `native` (BPC gotcha: the note "unchanged" was copied into cells);
   - rebuild with `uv run python scripts/work_with_csv/anki_class_grammar.py` (in `../dpd-db`);
   - run `uv run pytest tests/test_anki_class_grammar.py tests/test_sbs_anki_updater_values.py -v` (targeted files only; never a bare `pytest`).
7. **Report to the owner:**
   - the new ids grouped by TSV (cards land in the parent deck; the owner moves them into subdecks 16–22 by hand);
   - the D11 cards to move;
   - the placement warnings;
   - the suspected lesson-page issues from `decisions.md`.

   No commit: the owner commits in dpd-db.
8. **Update the docs:**
   - `kamma/drafts/grammar-tsv-sync.md`: IPC classes 16–22 done, next pass = classes 23–28 after their audit, plus the new gotchas;
   - `kamma/edits/grammar-tsv-map.md`, if a row moved between TSVs.

## Gotchas from this session

- Subagents hit the 5-hour usage limit mid-run. Resume them with SendMessage; never restart them.
- Multi-slot grammar rows with empty `related` are the file convention: don't "fix" them (13 findings were dropped for this).
- DPD and the lesson can disagree. The lesson is the source of truth, but a DPD conflict goes to the owner (e.g. `lokānukampā`).
- D9: only the 8 rows are proposed. The IPC tables show the rare alternates only in the second/passive table (`4_pres.md` 1pl `haññāmhe / haññamhase`, `9_aor.md` 1pl `adadimhe / adadimhase`, `1_fut.md` 3pl `gamissante / gamissare`, passive 1pl `haññissāmhe / haññissāmase`). The active forms `hanamhase` / `gamissāmase` do not exist in DPD; do not add them. `agamhase` is DPD `agā`, same √gam imperfect paradigm.
- Sandhi- and abbreviation-layout TSVs have no `native` column.
