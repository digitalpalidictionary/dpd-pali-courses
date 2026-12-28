# Plan: edit-all skill

Thread: 20261126_course_edit_skill · Spec: ./spec.md

## Architecture Decisions

- **Guide = single home for course-edit rules.** Rule text moves out of the 3 GOLDEN RULE sections and AGENTS.md lines 48–49 into `kamma/edits/guide.md`; the old places keep a one-line pointer (headings stay so existing references still resolve).
- **Copied, not moved:** the DPD example rule stays in `kamma/audit/audit-guide.md` (shared with other projects); Key Verification and the repo-wide markup/link rules stay in AGENTS.md (they apply beyond edits). Every duplicated rule carries a sync link in each copy, `(also in <file> → <section>; keep in sync)`. The audit-guide link names no repo.
- **Session reads stay small:** each session reads only guide + `handoff.md` + `learnings.md`. `history/` is a write-only log (gitignored). `handoff.md` is the only resume state (gitignored) and is reset to the empty template when a session finishes with nothing open. Learnings keep only broad, decision-changing lessons.
- **Records stay where they are:** the `Item moves (main ↔ Extra)` tables remain in the audit files.
- **Skill is a pointer only**, project-local at `.claude/skills/edit-all/SKILL.md` (`.claude/` is gitignored, so untracked).
- **No scripts, no `docs/` edits.** No Python changes, so ruff/pyright/pytest do not apply.

## Phase 1 — Guide and folder

- [x] 1.1 Write `kamma/edits/guide.md` from `kamma/draft/course-edit-loop-draft.md` plus the full rule text of `kamma/audit/bpc-key-audit.md:91–106`, `kamma/audit/ipc-key-audit.md:95–110`, `kamma/audit/ipc-audit.md:171–179`, AGENTS.md lines 48–49, and copies of: the DPD example rule (`kamma/audit/audit-guide.md:27`) and from AGENTS.md Key Verification, translation brackets, data preservation, clean Markdown, reserved ` / `, reserved `— `, sutta links, Concurrent Exports. Sections: Scope · Start of session (read guide, handoff, learnings; never history) · Places (table per spec item 1) · Rules (each copied rule with its sync link) · Owner gates · Steps 1–8 with exact commands (from the draft) · Record (`history/YYYYMMDD_NN_slug.md`, fields, create `history/` if missing, backups to `kamma/audit/scratch/sbs_backup_edit_<id>.json`) · Handoff (empty template; reset when done; resume when not empty) · Learnings (what qualifies; promote to guide and remove). Clean Markdown, no Hindi.
  → verify: for each source sentence above, `grep -F` a distinctive phrase in `kamma/edits/guide.md`; paste a table `source:line | phrase | found` here, every row `found` (reworded merges noted). `grep -c 'keep in sync' kamma/edits/guide.md` = 9.
- [x] 1.2 Create `kamma/edits/learnings.md` (title + one line: broad, decision-changing lessons only) and `kamma/edits/handoff.md` (empty template from the guide). Add `kamma/edits/history/` and `kamma/edits/handoff.md` to `.gitignore` next to `kamma/audit/scratch/` (line 35).
  → verify: `git check-ignore -v kamma/edits/history/x.md kamma/edits/handoff.md` prints both new lines; `git check-ignore kamma/edits/guide.md kamma/edits/learnings.md` prints nothing.
- [x] 1.3 Phase check: every path and command in the guide resolves.
  → verify: each file path named in the guide exists (`ls`); `uv run python kamma/audit/scripts/sbs_sync.py <sub> --help` for each subcommand used and `uv run python kamma/audit/scripts/dpd_lookup.py --help` show the flags the guide uses (`--since`, `--class`, `--apply`, `--only`, `--sentence`); `uv run python scripts/verify_key.py` exits 0 (baseline, docs untouched).

## Phase 2 — Pointers, sync links, AGENTS note, skill, README

- [x] 2.1 Replace the body of `## The GOLDEN RULE` in `kamma/audit/bpc-key-audit.md`, `ipc-key-audit.md`, `ipc-audit.md` with one line: `Applying approved fixes follows kamma/edits/guide.md (all course-edit rules live there).` Keep the heading; leave `Item moves` sections and rows byte-identical.
  → verify: `git diff kamma/audit/*-audit.md` shows only removed lines inside the 3 GOLDEN RULE bodies plus 3 pointer lines; `git diff kamma/audit/ | grep '^-.*Item moves'` is empty; every removed line is ticked `found` in 1.1.
- [x] 2.2 AGENTS.md: replace the two SBS bullets (lines 48–49) with one pointer bullet to `kamma/edits/guide.md`; add `## Course Edits` after `## Course Audits` (owner-requested changes to course material — key, exercise, translation, lesson page, main ↔ Extra move, SBS sync of a change — and applying approved audit fixes → use the `edit-all` skill, i.e. follow `kamma/edits/guide.md`); add a sync link `(also in kamma/edits/guide.md → Rules; keep in sync)` next to each of the 8 copied rules.
  → verify: `git diff AGENTS.md` shows only those changes; `grep -c 'kamma/edits/guide.md' AGENTS.md` = 10; `readlink CLAUDE.md GEMINI.md` still prints `AGENTS.md` twice.
- [x] 2.3 `kamma/audit/audit-guide.md:27`: add `(also in kamma/edits/guide.md → Rules; keep in sync)` after the owner rule. No repo name.
  → verify: `git diff kamma/audit/audit-guide.md` shows only that change.
- [x] 2.4 Create `.claude/skills/edit-all/SKILL.md`: frontmatter `name: edit-all` and a `description` naming the trigger cases from 2.2; body: one line, read `kamma/edits/guide.md` and follow it (the guide names the other files and the resume rule). Nothing else.
  → verify: `cat` the file; frontmatter parses (`uv run --with pyyaml python -c "import yaml,sys; print(yaml.safe_load(open(sys.argv[1]).read().split('---')[1]))" .claude/skills/edit-all/SKILL.md`); body has no rule text and no `history/` read.
- [x] 2.5 README.md: add one line under the `kamma/audit/` entry (line 17): `kamma/edits/`: guide for owner-requested course edits (rules, steps, SBS sync) and broad learnings; `handoff.md` and `history/` are local (gitignored).
  → verify: `git diff README.md` shows the single added line.

## Phase 3 — Final check and draft removal

- [x] 3.1 Coverage check of the draft: for each draft section (Why, Thread shape, Places, Rules, Cycle steps, Open questions) name where the guide covers it, or why it was dropped (loop-thread shape → skill + handoff + history; lesson-page question → answered 0/409, 0/258; helper script → deferred).
  → verify: table pasted here with no uncovered row.
- [x] 3.2 Delete `kamma/draft/course-edit-loop-draft.md` and the empty `kamma/draft/` (untracked: `rm` + `rmdir`).
  → verify: `ls kamma/draft` reports no such directory.
- [x] 3.3 Final state check.
  → verify: `uv run python scripts/verify_key.py` exits 0; `git status --short` shows only `.gitignore`, `AGENTS.md`, `README.md`, the 3 audit files, `kamma/audit/audit-guide.md`, `kamma/edits/` (guide.md, learnings.md) and the thread folder — no `handoff.md`, no `history/`; `git status --short docs/` empty (any `docs/generated/` change is not this thread's and stays out of the commit). Draft a commit message; the owner commits. Manual (owner): `edit-all` appears in a new session's skill list.

## Phase 4 — Scripts into kamma/edits/ (added during review, spec items 9–11)

- [x] 4.1 Drop all `*-audit.md` mentions from the guide (Places row, Step 3, Step 8, Move step 5).
- [x] 4.2 `git mv` `kamma/audit/scripts/sbs_sync.py`, `kamma/audit/scripts/dpd_lookup.py`, `scripts/verify_key.py` → `kamma/edits/scripts/`. Add `kamma/edits/backups/` to `.gitignore`.
  → verify: `git status` shows renames (R), not delete + add.
- [x] 4.3 Update every live reference (spec item 10 list); backups path → `kamma/edits/backups/sbs_backup_edit_<id>.json`.
  → verify: `git grep -nE 'kamma/audit/scripts/(sbs_sync|dpd_lookup)|scripts/verify_key|audit/scratch/sbs_backup'` outside `kamma/archive/`, `kamma/lessons.md` and this thread finds nothing (bare `scripts/verify_key` inside `kamma/edits/scripts/verify_key` excluded).
- [x] 4.4 Run the moved scripts and their tests.
  → verify: `uv run python kamma/edits/scripts/verify_key.py` exit 0; `sbs_sync.py --help`, `dpd_lookup.py <word> --sentence …` run from the new path; `uv run pytest tests/test_verify_key.py -v`, `tests/test_sbs_sync.py`, `tests/test_dpd_lookup.py` pass (one file per call); ruff, pyright, pyrefly on the three files.

### Moved paths (for the next thread in other repos)

| Old path | New path |
| --- | --- |
| `kamma/audit/scripts/sbs_sync.py` | `kamma/edits/scripts/sbs_sync.py` |
| `kamma/audit/scripts/dpd_lookup.py` | `kamma/edits/scripts/dpd_lookup.py` |
| `scripts/verify_key.py` | `kamma/edits/scripts/verify_key.py` |
| `kamma/audit/scratch/sbs_backup_edit_<id>.json` (guide only) | `kamma/edits/backups/sbs_backup_edit_<id>.json` |

Known external breakage: `~/Documents/sasanarakkha/study-tools/kamma/audit/scripts` → this repo's `kamma/audit/scripts/` no longer contains `dpd_lookup.py` (its `audit-guide.md` symlink now points to the new path). Fix in that repo's thread.

## Verification record

Coverage (1.1): every sentence of the 3 GOLDEN RULE bodies and AGENTS.md lines 48–49 was matched with `grep -F` on a distinctive phrase in `kamma/edits/guide.md` (exercise prefills, SBS sync, gloss vs translation, 5 move steps, backup/re-check, "not in SBS"): all found (BPC + IPC ex wording kept as two rules; later merged into one "Exercise sync" rule with BPC/IPC sub-points, owner request, all sentences kept). `grep -c 'keep in sync'` = 9 (Places table header reworded to "What must match" to avoid a false hit).
Phase 1.3: all paths exist; `sbs_sync.py` subcommands and `dpd_lookup.py --sentence` show the flags used; `verify_key.py` exit 0.
Phase 2: `git diff` for the 3 audit files = 35 removed lines in GOLDEN RULE bodies + 3 pointer lines; AGENTS.md has 10 lines with `kamma/edits/guide.md`; CLAUDE.md and GEMINI.md still symlink to AGENTS.md; skill frontmatter parses.
Draft coverage (3.1): Why → guide intro/Scope; Thread shape → dropped (skill + handoff + history); Places → Places table; Rules → Rules; Cycle steps → Steps 1–8; Open questions → lesson pages answered 0/409, 0/258, helper script deferred.
3.3: `verify_key.py` exit 0; `git status` shows only the expected files; `git status --short docs/` empty; `kamma/draft/` gone.
4.2–4.4 (2026-11-26): `git status` shows R for all three moves. Old-path `git grep` (outside archive, lessons, `*-audit.md`, this thread) and a grep of `kamma/edits/`, local tests and the skill: nothing. Found and fixed during the move: `verify_key.py` built the repo root as `__file__.parent.parent` (crashed on `docs/` lookup) → `parents[3]`; stale "the audit kit cannot import scripts/" comment dropped; `tests/test_verify_key.py` imported `scripts.verify_key` → now loads the file by path (registered in `sys.modules` for dataclasses). `verify_key.py` exit 0 from the repo root and from `/tmp`; `sbs_sync.py check docs/bpc_key/9_class.md --since HEAD` 0 issues; `dpd_lookup.py kallaṃ --sentence …` runs (sibling `sbs_sync` import resolves). Tests: test_verify_key 65, test_sbs_sync 27, test_dpd_lookup 6 passed. ruff, ruff format, pyright (0/0/0), pyrefly (0) on the three scripts + test_verify_key.py. Owner follow-up: the 3 `*-audit.md` files (still to be applied) got the new paths too: 6 lines (bpc-key 17, 22; ipc 21; ipc-key 21, 30, 31); bare script names left as is. Not updated on purpose: `kamma/archive/`, `kamma/lessons.md`. study-tools not touched.
Owner follow-ups (2026-11-26): exercise-sync rules merged; "Not in SBS" and "Analysis and translation tell one story" rewritten as principles (gloss carries the grammar; wording-only changes need no sync); SBS sync names `class_example_translation` / `class_example`; line numbers removed from the guide and AGENTS.md (new AGENTS.md rule: no line numbers in lasting documents). Concurrent Exports rule removed from AGENTS.md and the guide (and the Step 5 clause): the dpd-db exporter now commits its own `docs/generated/` output (dpd-db change, verified by a real run → commit cd79dad4, staged work untouched). Sync-link counts now: guide 8 `keep in sync`, AGENTS.md 9 lines naming the guide.
Owner follow-up (2026-11-26): the 7 rules copied from AGENTS.md are now links in the guide (### Rules in AGENTS.md, rule name → AGENTS.md section, plus "No line numbers"); their text and the 7 sync notes in AGENTS.md removed. Only the DPD example rule stays duplicated (guide ↔ audit-guide.md, sync links in both). `keep in sync` counts: guide 1, audit-guide 1, AGENTS.md 0.
Owner follow-up (2026-11-26): two owner gates merged into one. Step 2 now drafts and dry-runs the SBS commands; Step 3 (the one gate) approves docs changes and SBS commands together; old Steps 6–7 merged into Step 6 Apply SBS (backup, apply, re-check, `check --since`); Record is Step 7. Anything outside the approved table → stop and ask. Handoff field "Pending gates" → "Approval (pending / given)" (guide template and local handoff.md). Spec items "Owner gates" / "Steps 1–8" are superseded by this.
Owner follow-up (2026-11-26): `sbs_sync.py restore <backup.json> [--apply]` added (dry run lists differing fields; re-inserts missing rows; refuses unknown fields / non-row files); 4 new tests in tests/test_sbs_sync.py (31 pass), real-DB dry run on ids 1364, 7791 → 0 of 2 differ; ruff/pyright/pyrefly clean. Guide: restore instructions + move-target caveat in Record and Step 6; Start of session step 3 deletes backups ≥ 7 days old (`find … -mtime +6 -delete`, tested on 6/7/8-day files). README sbs_sync entry gets the restore line.
Owner follow-up (2026-11-26): backups kept a month (`-mtime +29`, tested on 29/30/31-day files). New tracked `kamma/edits/improvements.md` (deferred fixes found during edits): read at session start, its open points shown as a warning in the first reply, edit proceeds anyway; Record step adds points; guide ## Improvements explains it vs learnings. Session reads now four files.
Owner follow-up (2026-11-26): course-content problems outside a request → told to the owner and kept in `handoff.md` → "Noticed in docs/" (survives the reset; shown in the start-of-session warning with improvements; removed when turned into a request or dropped). improvements.md is for the skill only (guide, kamma/edits/ structure, scripts).
