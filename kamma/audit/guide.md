# Course audit guide

Read `kamma/audit/audit-guide.md` first; this file adds what is specific to this repo. Entry point for agents: the `course-audit` skill (`.claude/skills/course-audit/SKILL.md`, local) and AGENTS.md → Course Audits.

## Start of a run

Ask which mode (audit one unit, audit all, apply one unit, apply bulk) and which class, unless the request says so.

## Units and files

A unit is a class.

| Classes | Lesson pages | Exercise | Key |
| --- | --- | --- | --- |
| 1–14 | `docs/bpc/class_N/` | `docs/bpc_ex/N_class.md` | `docs/bpc_key/N_class.md` |
| 15 | none | `docs/bpc_ex/15_class.md` | `docs/bpc_key/15_class.md` |
| 16–28 | `docs/ipc/class_N/` | `docs/ipc_ex/N_class.md` | `docs/ipc_key/N_class.md` |
| 29 | none | `docs/ipc_ex/29_class.md` | `docs/ipc_key/29_class.md` |

- Unit file: `kamma/audit/classes/class_NN.md`. Class files are updated in place and never archived.
- Index: `kamma/audit/classes/index.md`.
- Decisions file: `kamma/audit/decisions.md`. Print what concerns class 17: `awk -v n=17 '/^## /{p=($2=="Many"||$3==n)} p' kamma/audit/decisions.md`
- Improvements: `kamma/audit/improvements.md`.
- State of a run: `kamma/audit/scratch/STATE.md`.

## Course checks

- Edit guide: `kamma/edits/guide.md` (apply modes). Its rules on what to record are in → Rules, Record of decisions.
- Keys and exercises: `uv run python kamma/edits/scripts/verify_key.py` (must exit 0).
- SBS: `uv run python kamma/edits/scripts/sbs_sync.py check <key file> --since <pre-apply rev>`, and the steps of `kamma/edits/common.md`.
- Lesson pages: the grammar TSVs in `../dpd-db/shared_data/pali_class/grammar/` (`kamma/edits/guide.md` → Grammar TSV sync).
