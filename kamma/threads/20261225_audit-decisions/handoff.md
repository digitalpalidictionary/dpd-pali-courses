# Handoff (2026-12-25)

## State

- Phases 1 and 2 done and ticked in `plan.md`. **Next: Phase 3, task 3.1, in a new session on Sonnet** (with the owner).
- Committed on `main` at the owner's request. Files of this thread: `AGENTS.md`, `README.md`, `kamma/audit/audit-guide.md`, `kamma/audit/decisions.md` (new), `kamma/audit/guide.md` (new), `kamma/audit/improvements.md` (new), `kamma/edits/common.md`, `kamma/edits/guide.md`, this thread folder.
- Not in git: `.claude/skills/course-audit/`, `.claude/agents/audit-{reader,checker}.md`, `.opencode/` pointers, `kamma/audit/scratch/decisions/`.
- Dirty before the thread, not ours: `kamma/drafts/npc3-deepseek-vs-sonnet.md`, `kamma/drafts/project-audit-fix-plan.md`, `scripts/npc3_check.py`. Leave them.
- `audit-guide.md`, `common.md` and `improvements.md` are shared; the first two are already linked into study-tools, so the change is live there.

## Read first

`plan.md` (Rules for the agent, Phase 3), `spec.md`, `kamma/audit/guide.md`, `kamma/audit/audit-guide.md`, `kamma/edits/guide.md`, `kamma/edits/common.md`, `kamma/audit/scratch/decisions/STATE.md`.

## For 3.1

- Start the `course-audit` skill, mode "apply one unit", class 17.
- Index questions that touch class 17: 1, 2, 3, 13, 14, 16.
- All 25 rows of class 17 are still open; none goes against a recorded decision. `verify_rows.py` on `class_17.md`: FAIL 0.
- Baseline before the thread: `verify_key.py` exit 0; `verify_rows.py` on all class files OK 1581, FAIL 0.

## For 3.4

- `kamma/audit/scratch/STATE.md` (named by the guides for the state of a run) does not exist yet; a run creates it.

## For Phase 4

- Added after Phase 2 (owner): Phase 4b, Opus checks all of `decisions.md` against `docs/` and the sources, before Phase 5.

- `collect.py` and `old-decisions.tsv` are built; run as `uv run python -m kamma.audit.scratch.decisions.collect`. Columns: class (0 = none or several), folder, location, current, first, last, removed, state.
- Old audit tables are split by blank lines the owner added; the parser handles it.
- `REWORDED` mostly means the audit's own later wording, and most such rows were removed by apply commits: check today's text before recording.
- Carried points not yet recorded are listed in `STATE.md` (class 13 footnote question, `mā pamādattha` split refused, class 25/26 forms, `manas` gender, class 22 bolding, single-row rulings in history `20261202_01`).
- `decisions.md` rows are sorted by date inside each section; a pipe inside a cell is written `\|`.

## Findings

- `e44bf98d` really removed only 1 audit row, not about 35 as the plan said.
- New agent types load only at session start. Tested in a headless session at effort high: both ran at medium on the right model.
