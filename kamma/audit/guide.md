# Course audit guide

Read `kamma/audit/audit-guide.md` first; this file adds what is specific to this repo. Entry point for agents: the `audit` skill (`.claude/skills/audit/SKILL.md`, local) and AGENTS.md → Course Audits.

## Start of a run

See `kamma/audit/audit-guide.md` → Modes, Start of a run. A unit is a class.

## Units and files

| Classes | Lesson pages | Exercise | Key |
| --- | --- | --- | --- |
| 1–14 | `docs/bpc/class_N/` | `docs/bpc_ex/N_class.md` | `docs/bpc_key/N_class.md` |
| 15 | none | `docs/bpc_ex/15_class.md` | `docs/bpc_key/15_class.md` |
| 16–28 | `docs/ipc/class_N/` | `docs/ipc_ex/N_class.md` | `docs/ipc_key/N_class.md` |
| 29 | none | `docs/ipc_ex/29_class.md` | `docs/ipc_key/29_class.md` |

- Unit file: `kamma/audit/classes/class_NN.md`. Class files are updated in place and never archived.
- Index: `kamma/audit/classes/index.md`.
- Decisions file: `kamma/audit/decisions.md`. Print what concerns class 17: `awk -v n=17 '/^## /{p=($2=="Many"||$3==n)} p' kamma/audit/decisions.md`
- Improvements: `kamma/edits/improvements.md`, one file for both skills.
- State of a run: `kamma/audit/scratch/STATE.md`.
- Order of the tables in a class file: lesson pages; key (and the same sentence in the exercise); exercise only; one change in many lines. An Opus subagent gets the lesson pages first, then key and exercise.
- Source root of the locations: `docs/`.

## Course checks

- Edit guide: `kamma/edits/guide.md` (apply modes). What to record as a decision: `kamma/edits/common.md` → Rules, Record of decisions.
- Keys and exercises: `uv run python kamma/edits/scripts/verify_key.py` (must exit 0). For keys also the advisory report `uv run python kamma/edits/scripts/verify_key.py --course <course> --dpd --report <path>` (IMPOSSIBLE, NOT-FOUND, ROOT-MISMATCH rows).
- Key against exercise: `uv run python kamma/audit/scripts/key_vs_ex.py <key folder> <exercise folder> [--glob "*_class.md"]` compares the numbered sentences of a key with the same-named exercise files.
- Root meanings: `uv run python kamma/edits/scripts/verify_roots.py` (all six course folders; `--folder docs/<course>` for one). Known false report: `kamma/edits/guide.md`.
- Sutta links: `uv run python scripts/check_sutta_links.py docs/<course>`.
- SBS: `uv run python kamma/edits/scripts/sbs_sync.py check <key file> --since <pre-apply rev>`, and the steps of `kamma/edits/common.md`.
- Lesson pages: the grammar TSVs in `../dpd-db/shared_data/pali_class/grammar/` (`kamma/edits/guide.md` → Grammar TSV sync).

## English fixes need no approval (owner rule)

See `kamma/audit/audit-guide.md` → English fixes need no approval.

## Sure E, F and G rows need no approval (owner rule)

See `kamma/audit/audit-guide.md` → Sure E, F and G rows need no approval. Here the synced data are the SBS table and the grammar TSVs.
