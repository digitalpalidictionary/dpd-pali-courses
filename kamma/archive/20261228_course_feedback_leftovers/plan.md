# Plan: leftovers of the feedback thread

- [ ] The owner runs `db/backup_tsv/backup_dps.py` in dpd-db before the next rebuild.
  → verify: `db/backup_tsv/sbs.tsv` contains "himself unadmonishable".
- [ ] Look at the report of the first weekly run of the notes task.
  → verify: every moved note has its rows and pictures; unclear notes are still in Notes.
- [ ] Apply one approved grammar TSV row through `edit-all`.
  → verify: the checks in the guide pass and the row is marked.
- [ ] Decide on the card id in the feedback link.
  → verify: the owner's answer is recorded; if yes, a test answer holds the id.
- [ ] Decide on the open rows in `update_decks.sh`.
  → verify: the owner's answer is recorded; if yes, the script shows them.
- [ ] Go through the Russian points with the owner.
  → verify: each point has a decision; `git diff` shows only the approved cells.

## Leftovers

Closed by the owner on 2026-12-30; no task above was run.

- Backup before a rebuild: dropped, the owner runs it anyway.
- First weekly run of the notes task: dropped, the agent is already set up for it.
- Grammar TSV route: dropped, the open rows stay in the feedback file with their notes for a later `edit-all` run.
- Card id in the feedback link: dropped.
- Open rows in `update_decks.sh`: dropped.
- Russian of the grammar TSVs: moved to `../dpd-db/kamma/drafts/10_20261230_russian_grammar_tsv/spec.md`.
