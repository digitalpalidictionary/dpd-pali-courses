> **Not approved:** confirm with the user before you start.

# Leftovers of the feedback thread

From thread `20261228_course_feedback` (archived 2026-12-29). No GitHub issue. Paths are in `../dpd-db/` unless named.

1. **Backup before a rebuild.** SBS rows 2569, 10188 (`class_example_translation`) and 9450 (`class_sutta`) are corrected only in `dpd.db`. Without `db/backup_tsv/backup_dps.py` a rebuild loses them. Sure. The owner runs it.
2. **First weekly run of the notes task.** An OpenBot task of the Pāli Dev agent moves Apple notes named "DPD" or similar into the feedback file, Sundays 19:00, first on 2027-01-03. The steps were tried by hand, the scheduled run not yet.
3. **Grammar TSV route.** `kamma/edits/guide.md` → Changing the grammar TSVs was tried only up to the proposal. The open rows `bhuttāvinī`, "fem nom sg" and `ta aha` will use it first.
4. **Card id in the feedback link** of the grammar cards (`make_feedback_link` in `scripts/work_with_csv/anki_class_grammar.py`). The link gives only the front, which can fit several cards. An idea.
5. **`scripts/bash/update_decks.sh`** asks whether all suggestions are applied; it could show the open rows of `feedback.py list`. An idea.
6. **Russian of the grammar TSVs** (`shared_data/pali_class/grammar/`), from the closed thread `loop_grammar_tsv_fixes`, checked 2026-12-28:
   - `cond.tsv`: 12 of 14 rows have no `native`. A job for the `translate` skill.
   - `anta_prp.tsv` mixes `(те, кто) живут` with `(тех, кто) не знает`; `е` and `ё` are mixed, e.g. `a_pp` 3707. Two choices of style for the owner.
   - `a_pp` 3707 and 37375, `a_masc` 342, 343, 39943, `as_masc` 51512: wording chosen by an agent, a person should look.
   - `a_adj` 3833 `ранее (вещи)`: an adverb for the adjective "earlier".
   - The 8 cells of cycle 5 had no second reader.
