# Spec: edit-all skill (guide in kamma/edits/ + project Claude skill)

Thread: 20261126_course_edit_skill · Type: chore (process/docs) · Source: `kamma/draft/course-edit-loop-draft.md` (deleted at the end of this thread)

## Overview

Outside the audits, the owner asks for single course changes: a key row, an exercise row, a translation, an item moved between main and Extra, a lesson-page fix. Each change must land in several places (key, exercise, lesson page, translation, SBS table in dpd-db, audit files). Today the rules for this are split across the GOLDEN RULE sections of three audit files, AGENTS.md and the audit guide.

This thread makes `kamma/edits/guide.md` the single home for all course-edit rules and the step-by-step procedure; the other places point to it. A project-only Claude skill `edit-all` exists only to send the agent to the guide, and AGENTS.md tells every agent to use the skill for this kind of work. The draft's shape (a standing kamma loop thread with `cycles/` and a thread `handoff.md`) is dropped.

Edits are expected to come in large numbers (hundreds, quickly). So a session never reads past edits: it reads only the guide, the handoff (unresolved state from the last session) and the learnings (broad lessons).

## What it should do

1. **`kamma/edits/guide.md`** (tracked) holds all course-edit rules in full:
   - **Scope:** English folders only (`docs/bpc*`, `docs/ipc*`); Hindi is always out of scope. One edit = one owner request (may touch several sentences). Also used when applying approved audit fixes.
   - **Start of session:** read only `kamma/edits/guide.md`, `kamma/edits/handoff.md`, `kamma/edits/learnings.md`. Never read `history/`.
   - **Places table:**
     - `docs/bpc_key/`, `docs/ipc_key/`: analysis row (POS, grammar, gloss, root), Pāli sentence line, bold translation.
     - `docs/bpc_ex/`: same sentence; prefilled cells only (empty cells stay empty; deliberate prefills for material not yet covered stay).
     - `docs/ipc_ex/`: no grammar prefills, but tables and sentences that must match the key.
     - `docs/bpc/`, `docs/ipc/` lesson pages: a fix there → check the matching ex and key. Key sentences are not quoted verbatim in lesson pages (verified 0/409 BPC, 0/258 IPC); change lesson pages for a key edit only if the request names them.
     - SBS table in dpd-db (`class_*` fields, `class_anki` = class number, `class_extra`).
     - `kamma/audit/*-audit.md`: remove finding rows the change resolves; log main ↔ Extra moves in that file's `Item moves (main ↔ Extra)` table.
     - `docs/generated/`: never edit by hand (exporter output).
   - **Rules moved here in full** from the three GOLDEN RULE sections: ex sync (BPC prefill wording and IPC ex/lesson wording both kept), SBS sync, word gloss vs sentence translation, moving an item between main and Extra (5 steps).
   - **Rules moved here** from AGENTS.md → Course Audits (lines 48–49): back up and re-check every row of the same class+source after an SBS write; search `class_example`/`class_source` in every class before calling a word "not in SBS".
   - **Rules copied here** (original stays): the DPD example owner rule from `kamma/audit/audit-guide.md:27` (that guide is shared with other projects); from AGENTS.md: Key Verification (`verify_key.py` exit 0), translation brackets, data preservation, clean Markdown, reserved ` / `, reserved `— `, sutta links via `s.dhamma.gift`, Concurrent Exports (`docs/generated/`). Each copy carries a sync link (see item 3).
   - **Owner gates:** the edit table before touching `docs/`; the SBS command table before any `--apply`.
   - **Steps 1–8** (Request → Locate → Proposal gate → Apply docs → Verify docs → SBS gate → Apply SBS → Record) with exact commands, from the draft.
   - **Record:** each edit writes `kamma/edits/history/YYYYMMDD_NN_slug.md` (request, proposal, approvals, pre-apply rev, commands run, results). History is a write-only log. Create `history/` if missing. SBS backups go to `kamma/audit/scratch/sbs_backup_edit_<id>.json`. Draft a commit message; the owner commits.
   - **Handoff:** `kamma/edits/handoff.md` holds only what is unresolved from the last session (open request, current step, pending gates, pre-apply rev). When a session ends with everything done, reset it to the empty template (the template is in the guide). If it is not empty at session start, resume from it.
   - **Learnings:** `kamma/edits/learnings.md` keeps only lessons that apply broadly and will change future decisions (a recurring trap, a check that catches a class of misses). One-off decisions stay in that edit's history record. When a lesson turns into a rule, move it into the guide and remove it from learnings.
2. **Files:** `kamma/edits/learnings.md` (tracked, header only); `kamma/edits/handoff.md` (empty template) and `kamma/edits/history/` are gitignored (new `.gitignore` lines).
3. **Sync links for duplicated rules:** every rule that exists in two places gets a short link next to each copy, `(also in <file> → <section>; keep in sync)`:
   - The DPD example rule: in the guide, and in `kamma/audit/audit-guide.md:27` as `(also in kamma/edits/guide.md → Rules; keep in sync)`. No repo name: other repos may have their own `kamma/edits/guide.md` (a unified skill may come later).
   - Each of the 8 rules copied from AGENTS.md: a link in the guide and a link next to the rule in AGENTS.md.
4. **Pointers replace the moved text:**
   - `kamma/audit/bpc-key-audit.md`, `ipc-key-audit.md`, `ipc-audit.md`: the body of each `## The GOLDEN RULE` section becomes one line pointing to `kamma/edits/guide.md` (heading kept so existing references still resolve). `Item moves` sections and rows stay byte-identical.
   - AGENTS.md → Course Audits: the two SBS bullets (lines 48–49) become one pointer bullet.
5. **AGENTS.md note** (new section `## Course Edits` after `## Course Audits`): any owner-requested change to course material (key, exercise, translation, lesson page, main ↔ Extra move, SBS sync of a change) or applying approved audit fixes → use the `edit-all` skill, i.e. follow `kamma/edits/guide.md`. AGENTS.md is symlinked as CLAUDE.md and GEMINI.md, so all agents see it.
6. **`.claude/skills/edit-all/SKILL.md`** (project-only; `.claude/` is gitignored, so it is local): frontmatter `name: edit-all` and a description that triggers on the cases in item 5. Body is one line: read `kamma/edits/guide.md` and follow it. The guide's Start of session section names the other files to read (handoff, learnings) and the resume rule. No rule text and no file list in the skill, so there is one place to edit.
7. **README.md:** one line next to the `kamma/audit/` entry describing `kamma/edits/` (guide, learnings; `handoff.md` and `history/` local).
8. **Last task:** delete `kamma/draft/course-edit-loop-draft.md` and the empty `kamma/draft/` (untracked, plain delete), after a coverage check that the guide covers every draft section.

## Assumptions & uncertainties

- Verified: `.claude/` gitignored (`.gitignore:4`); `kamma/audit/scratch/` gitignored (`.gitignore:35`); AGENTS.md is the real file, CLAUDE.md and GEMINI.md symlink to it; GOLDEN RULE sections at `kamma/audit/bpc-key-audit.md:91`, `kamma/audit/ipc-key-audit.md:95`, `kamma/audit/ipc-audit.md:171`; `kamma/audit/audit-guide.md:27` holds the DPD example rule; `sbs_sync.py` has show/find/set/replace/move/clear/check; `dpd_lookup.py` has `--sentence`; thread `20261126_dpd_example_match` is archived (the draft's precondition).
- Verified: lesson pages do not quote key sentence lines verbatim; paraphrased or partial quotes not checked.
- Assumption: `handoff.md` is gitignored (per-session state, like `kamma/audit/scratch/STATE.md`).
- Assumption: archived threads that mention "GOLDEN RULE" stay unchanged; the kept headings keep them resolvable.
- Assumption: history file naming `YYYYMMDD_NN_slug.md`.

## Constraints

- No edits to `docs/`. No new scripts.
- Moving rule text must lose no rule: every sentence of each GOLDEN RULE body and AGENTS.md lines 48–49 must appear in the guide (reworded only to merge BPC/IPC).
- Clean Markdown; no Hindi.

## Scope added during review (owner, 2026-11-26)

9. **Audit files are not edit places.** The guide no longer mentions `kamma/audit/*-audit.md` (audits are a one-time job; those files go once applied). `audit-guide.md` stays.
10. **Edit scripts move to `kamma/edits/scripts/`** (`git mv`, no symlink): `kamma/audit/scripts/sbs_sync.py`, `kamma/audit/scripts/dpd_lookup.py`, `scripts/verify_key.py`. SBS backups move to `kamma/edits/backups/` (gitignored). The guide relies on nothing under `kamma/audit/`. Every live reference in this repo is updated (guide, AGENTS.md, README.md, `kamma/tech.md`, `audit-guide.md`, `pyproject.toml`, script docstrings/comments, local tests). The 3 `*-audit.md` files are updated too (not yet applied; moved to `kamma/archive/audit/` once applied). Not updated: `kamma/archive/`, `kamma/lessons.md`.
11. **Cross-repo breakage is accepted:** `~/Documents/sasanarakkha/study-tools/kamma/audit/scripts` is a symlink to this repo's `kamma/audit/scripts/` and loses `dpd_lookup.py`. A later thread in that repo fixes its links; this thread only records the change (plan.md → Moved paths).

## How we'll know it's done

- Every rule sentence from the 3 GOLDEN RULE bodies and AGENTS.md lines 48–49 is found in the guide (side-by-side table recorded in plan.md).
- Every path and command in the guide resolves (files exist; script `--help` shows the flags used).
- Each duplicated rule has a sync link in both copies (9 in the guide, 8 in AGENTS.md, 1 in audit-guide.md).
- `git check-ignore` reports `kamma/edits/history/x.md` and `kamma/edits/handoff.md` ignored, `kamma/edits/guide.md` and `learnings.md` not.
- The skill file exists and its body is only a pointer to the guide; the owner confirms `edit-all` appears in a new session (manual).
- `git status --short` shows only `.gitignore`, AGENTS.md, README.md, the 3 audit files, `kamma/audit/audit-guide.md`, `kamma/edits/guide.md`, `kamma/edits/learnings.md` and this thread; `kamma/draft/` is gone.

## What's not included

- No kamma loop thread, no helper script, no real edit run through the guide.
- No changes to `docs/` or archived threads.
- No global (`~/.claude`) skill; no unified cross-repo skill.
