# Course audit guide

Read `kamma/audit/audit-guide.md` first; this file adds what is specific to this repo. Entry point for agents: the `course-audit` skill (`.claude/skills/course-audit/SKILL.md`, local) and AGENTS.md → Course Audits.

## Start of a run

Ask which mode (audit one unit, audit all, apply one unit, apply bulk) and which class, unless the request says so. Run `uv run python kamma/edits/scripts/decisions.py status`; if it prints a line, tell the owner (`kamma/edits/common.md` → Maintenance) and go on.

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
- Improvements: `kamma/edits/improvements.md`, one file for both skills.
- State of a run: `kamma/audit/scratch/STATE.md`.

## Course checks

- Edit guide: `kamma/edits/guide.md` (apply modes). What to record as a decision: `kamma/edits/common.md` → Rules, Record of decisions.
- Keys and exercises: `uv run python kamma/edits/scripts/verify_key.py` (must exit 0).
- SBS: `uv run python kamma/edits/scripts/sbs_sync.py check <key file> --since <pre-apply rev>`, and the steps of `kamma/edits/common.md`.
- Lesson pages: the grammar TSVs in `../dpd-db/shared_data/pali_class/grammar/` (`kamma/edits/guide.md` → Grammar TSV sync).

## English fixes need no approval (owner rule)

The owner does not review English fixes (category D: punctuation, capitals, British spelling, grammar, syntax), so nobody checks them after the model. Each one is yes or no. What counts as English, and how the row is written: `kamma/audit/audit-guide.md` → English rows (category D).

- **Audit:** list a fix only if you are sure it is right and an improvement. If you are not sure, or it is only a matter of taste, drop it: no row, no note, no question.
- **Apply:** look at the source again. Yes: apply it without asking. No: delete the row. Tell the owner only how many were applied. Nothing goes to the decisions file.
- **Older D rows with a confidence number:** ignore the number and decide yes or no in the same way.
- **Not an English fix:** anything that would change the meaning of a translation or a gloss, or touches Pāḷi, a grammar tag or a root. It goes under its own category with a confidence, and the owner is asked. English inside a gloss (articles, grammar, punctuation, capitals, spelling) is an English fix.

## Sure E, F and G rows need no approval (owner rule)

Markdown (E), one form in all places (F) and links (G): a sure row (`kamma/audit/audit-guide.md` → Sure row) that passes the second check is applied without asking, with its SBS and grammar TSV rows (back up first). Before the commit, list these rows for the owner in `kamma/audit/scratch/bulk/list_<date>.md` and give the path. The owner accepts that a few may be wrong and looks for them in the git diff.

- Sure rows of A, B, C, H and I: one list, one answer, as in `audit-guide.md` → Apply bulk.
