# Handoff — 20261128_shared_edit_guide

Written 2026-11-28 at the end of the first review session; updated 2026-11-28 after 4.1 and 4.2.

## What the next session does

4.1 (owner read-through) and 4.2 (re-check) are done; see `plan.md` → Phase 4. Next: **4.3, a fresh `/kamma:3-review`** of the whole thread, Pro model, new session. It replaces `review.md`. Then `/kamma:4-finalize`.

Changes made in 4.1 (details in `plan.md` → 4.1): `common.md` Drop wording (only the open request), new "Model" section + "Decision for Pro" handoff field; both AGENTS.md: tool-neutral opening line, Pre-Completion section fitted (Sync Tracking removed, Research/Verification reworded). Side output, not this thread's commit: S `kamma/draft/7-clean-markdown.md`.

No commits in either repo. The owner commits.

## Files in scope (C = this repo, S = `../sasanarakkha/study-tools`)

- C `kamma/edits/common.md`: **shared**. S's `kamma/edits/common.md` is a symlink to it. Edit it only in C; a change applies to both repos. Same for `learnings.md` and `improvements.md`.
- C `kamma/edits/guide.md`: courses only (local).
- S `kamma/edits/guide.md`: pali-class only (local; untracked, not yet staged).
- Skills (gitignored, local): C `.claude/skills/edit-all/SKILL.md` (unchanged; md5 `2f04c61c…`), S `.claude/skills/edit-all/SKILL.md`.
- C `AGENTS.md` → Course Audits, Course Edits; S `AGENTS.md` → Project Principles (no line numbers), Pali-class Edits. `CLAUDE.md` is a symlink to `AGENTS.md` in both repos.
- C `kamma/audit/audit-guide.md` step 2 (also shared with S by symlink): points to `common.md` → Rules for the DPD example rule.
- S `README.md`: the `kamma/edits/` line.

Rules for the guide files: repo-neutral wording in shared files ("the text sentence", "the SBS group of the text"); clean Markdown; no line numbers; one home per rule. When a rule changes in one local guide, check whether the sibling guide needs the same change (sibling-skill note in `common.md`).

## Changes already made after implementation (all in `review.md` → Fixes Applied)

- `common.md`: the shared `sbs_sync.py` commands now pass `--group <group>` ("Not in SBS", restore → `clear`), plus a sentence in SBS sync. **Why:** `find`/`show`/`move`/`clear` default to `--group class` (courses); bare commands in study-tools would search, or clear, the courses' `class_*` fields.
- C `guide.md`: Locate step names the exercise row; Step 5 title is "Verify files" (as in `common.md`).
- `common.md` → Start of session 2–3 and Handoff: an open handoff is no longer resumed automatically. The warning names it; the owner chooses **resume / postpone / drop**. Postpone → one line in a new `## Postponed (owner)` list in the handoff template (kept on reset, removed when resumed or dropped). The owner first chose "resume/drop only", then added postpone; the final text is the three-option version.
- The local runtime file C `kamma/edits/handoff.md` (gitignored) still has the old template without "Postponed". Left alone on purpose: the agent adds the heading when it first postpones something.

## Non-obvious facts

- `sbs_sync.py set` and `replace` take no `--group`; they use the group's own field names (`sbs_source_1`, `discourses_source`, …). `move` refuses a destination that already has data in the group unless `--force` is given.
- `sbs_sync.py check` compares only `class_*` (courses); S uses `scripts/sbs_check.py <path> --since <rev>`.
- macOS `grep -R` does not follow a file symlink, so a grep over S `kamma/` misses `common.md`. Check through the link directly (`grep -c … S/kamma/edits/common.md`).
- The only project that symlinks `audit-guide.md` is S (searched `~/Documents`, depth 5).

## 4.2 re-check commands

- `grep -Rn "strong evidence for\|keep in sync" kamma/ | grep -v -E "archive|draft|scratch|threads"` in C → only `kamma/edits/common.md`.
- Backtick-path loop over both `guide.md` files and `common.md` (`test -e` from each repo's root). Expected missing: courses example paths seen from S, `kamma/edits/backups/…`, `history/…`, S `handoff.md`.
- Every `sbs_sync.py` flag named in the guides: check it against `uv run python kamma/edits/scripts/sbs_sync.py <cmd> --help` (run from S too).
- `grep -c "No line numbers" C/kamma/edits/common.md` = 0; in S `AGENTS.md` = 1.
- `git status --short` in both repos.

## Working tree (not this thread, do not touch)

- C `kamma/audit/bpc-key-audit.md`: modified by someone else.

## Commit plan (for finalize; drafts in `plan.md` → Final verification)

- C: stage `AGENTS.md`, `kamma/audit/audit-guide.md`, `kamma/edits/{common,guide,improvements,learnings}.md`, `kamma/threads/20261128_shared_edit_guide/`.
- S: the three staged links plus `kamma/edits/guide.md`, `AGENTS.md`, `README.md`.
