# Spec: audit decisions and the `course-audit` skill

GitHub issue: #6 (Course enhancement with AI).

Source: `kamma/drafts/audit-system.md` (deleted on 2026-12-26 with your yes; last version in commit 7ab03b9a); where they differ, this spec wins. Approved by the owner on 2026-12-25. "You" and "your" in this file mean the owner.

## Overview

Audits will be repeated, and fixes applied over the year, mostly one class at a time. Today your decisions are scattered, so a new audit asks again or goes against them. This thread gives them one file, makes edits and audits use it, and adds one skill for auditing and applying.

## Facts checked (2026-12-25)

- `kamma/audit/classes/`: 29 class files, 920 open rows; 415 have confidence 8 or more, 154 of them in classes 23–29. Class 17 has 25 rows, 16 of them with 8 or more.
- Four new rows go against decisions of 2026-11-29: 05-18, 06-08, 10-13, 11-22. Row 11-22 has confidence 8, so the check against the decisions must come before any bulk list. Questions 5, 12 and 16 in `index.md` are partly or fully decided.
- You delete refused rows from an audit and keep approved ones (note in commit `bddf5bb6`). So refusals are only in git.
- Commits where you removed rows without changing `docs/`: `e1429fbc` (12), `2db4e9c1` (14), `f15ba363` (14), `40f75299` (3). Some of these rows may have been fixed, not refused.
- 242 rows left the old audits while their quoted text was still in `docs/`. Not proof of refusal: some were partly applied, and the comparison ignored Markdown signs.
- `kamma/audit/scratch/full-audit/old/old-rows.tsv` (2,532 rows, 146 for class 17) keeps only the last wording of each row. It has none of the rows removed in `e1429fbc`.
- `verify_rows.py` reads only tables with 5 or 6 columns, so a table with 4 columns is skipped.
- `.claude/` and `kamma/edits/history/` are not in git. `kamma/edits/common.md`, `kamma/audit/audit-guide.md` and `kamma/audit/scripts/` are already linked into study-tools.

## What it should do

1. **`kamma/audit/decisions.md`,** in git. Sections `## Many classes`, `## Class 1` … `## Class 29`. Table columns: `Date | Place | Decision | Why / source`.
   - Place: file, item and word. Never a line number.
   - Decision: starts with `kept`, `changed` or `refused`, then the exact form that stands and the form that was refused. Your own words in quotes where they exist.
   - Why / source: the reason, or `not recorded`; then the audit row, history file or commit.
   - Example: `2026-11-29 | bpc_key + bpc_ex class 5, Raṭṭhapāla sentence, aññadatthu | changed: aññadatthu; not añña'd'atthu | DPD headword; bpc-key audit`
2. **What is recorded:** a choice that a later audit could question (spelling, tag, gloss, root, compound type, translation, layout), and every refusal. Not typos, links or footnote numbers. A decision that is already a rule in `common.md`, `guide.md` or `AGENTS.md` is not repeated.
3. **`edit-all`** reads the class's decisions before a proposal, says if a request reverses one, records the new one, and removes or corrects open audit rows for the same place.
4. **Only clear decisions go in.** Clear: it stands in a history file or an old "owner decisions" part, or you reworded the row, or you removed the row yourself and the text is unchanged. Everything else is left out.
5. **Skill `course-audit`,** four modes:
   - **audit class:** audit one class again and update its class file
   - **audit all:** the same for every class, the one with the oldest audit first, saved after each class, so it can stop and go on in a later session
   - **apply class:** sure rows as one list, the rest one by one
   - **apply bulk:** the sure rows of all classes, or of those you name, with one approval
6. **Default models.** At the start the skill compares the session's model with the mode. If it differs, it says so in one line and asks whether to switch or go on.
   - apply class, apply bulk: Sonnet. A grammar question it cannot settle from DPD goes to the owner, or to Opus as `kamma/edits/common.md` → Model describes.
   - audit class: Opus. It reads and judges the class itself.
   - audit all: Opus as the lead, best at max effort, which the owner sets for the session. One Opus subagent (medium) per class, at most 2 at a time.
   - both: Sonnet subagents (medium) for what needs no judgement, at most 5 at a time.
   - **Subagent effort is always medium and always set explicitly,** in every mode. It must never follow the session's effort: a session at max would pass max on and use up the allowance in minutes.
7. **Improvements.** `kamma/audit/improvements.md`, the same form as `kamma/edits/improvements.md`: one line each with date, repo, what, where. The skill names the open points at the start of a run and adds new ones at the end. A point is worked on only when the owner says so, and its line is removed when it is done or dropped.
8. **Files of the skill,** the same pattern as `kamma/edits/`:
   - shared: `kamma/audit/audit-guide.md` (modes and models, written for any "unit": here a class), `kamma/audit/improvements.md` (new), `kamma/audit/scripts/`
   - local: `kamma/audit/guide.md` (new: what a unit is here, its files, checks and paths), `decisions.md`, `classes/`
   - pointers only, no rules inside: `.claude/skills/course-audit/SKILL.md`, `.opencode/skills/course-audit` (link to the Claude skill folder) and `.opencode/commands/course-audit.md`
   - two agent files that fix model and effort: `.claude/agents/audit-reader.md` (`model: opus`, `effort: medium`) and `.claude/agents/audit-checker.md` (`model: sonnet`, `effort: medium`). Neither may start subagents.

9. **Bulk approvals are not decisions** (added 2026-12-26). You: "when you ask me that as a bulk, none of that should go to the decisions because I didn't read them, I just trust you - And I'm okay with some danger, with some false positive, which I will spot when I see the git commit". So nothing from a list with one answer is recorded, unless you name the row.
   - You, the same day: "if we discuss something one by one, it goes to decisions. If I do some edits using the edit skill, it goes to decisions. But everything was decided by bulk cannot go to decision unless we discuss a general principle." A principle is one point, even if it holds for many places.
10. **Sure E, F and G rows are applied without asking** (added 2026-12-26, after the same message), and listed for you before the commit. Sure A, B, C and H rows: one list, one answer.

## Assumptions and uncertainty

- Old refusals mostly have no written reason. Unclear ones are left out, so a new audit may raise such a point again, with its evidence.
- Some old refusals may stay unfound. Confidence: plan 8/10; complete recovery of refusals 6/10.
- Confidence 8 is less safe than 9 or 10. The second check on the day of applying must therefore be a real one, in the source and in DPD.
- An earlier audit lost work when six strong readers ran at once and hit the usage limit. Two Opus auditors are safer, but only if each saves its findings while it works.
- Agent files with `effort` work in Claude Code. Whether opencode follows them was not checked, so audits with subagents run in Claude Code only.

## Constraints

- `docs/` and dpd-db change only in Phases 3 and 5, and only as you approved.
- Never invent a reason, a date or your words. Write `not recorded`.
- Edit sessions still never read `kamma/edits/history/`. Only Phases 1 and 4 read it.
- Thread `20261222_key_syntax_underline` rewrites `docs/ipc_key/` classes 23–29. Do not apply rows there while it is open, unless the owner says so.
- No commits by the agent. Draft messages carry `(ref #6)`.

## Done when

- `decisions.md` covers all 29 classes, and no open row goes against it.
- Opus has checked every row of `decisions.md` against today's `docs/` and against the source it cites, and the owner has settled the mismatches.
- Class 17 is applied, one bulk round is done, and class 17 is audited again without raising a point that was applied or clearly refused.
  - Gap: the Opus reader saved its findings only at the end, not during the reading.
    Answer (user, 2026-12-26): "we need to have a remider whenever i start audit all if we have somethjing in improvments it need to tell". Accepted for now; the reminder is in `kamma/audit/audit-guide.md` → Audit all.

## Not included

- Any change in study-tools (its links, local guide and skill come after this one has been tested here), a teaching calendar, a full "audit all" run over all classes, and a permanent script that compares rows with decisions (the draft's trial gave many false hits).
