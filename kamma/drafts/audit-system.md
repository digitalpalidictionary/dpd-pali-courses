# Draft: a repeating audit system with one skill for making and applying audits

- **Origin:** owner request, 2026-12-25, after the class-by-class audit of BPC and IPC.
- **Status:** draft, to become a kamma thread later. Nothing is built.
- **Marks:** "Owner" = asked for by the owner. "Proposal" = Claude's idea, not decided.

## What the owner wants

1. The audit is not a one-time job. It runs again and again: when there are spare tokens, and above all when a new model comes out. It updates the class files in the present format.
2. Fixes are applied gradually over the year, one class at a time, shortly before that class is taught.
3. One skill does both jobs, making the audit and applying it.
4. For applying, the skill asks which class, then gives the points one by one for approval.
5. The skill records the owner's decisions, above all what was accepted and what was rejected. The next audit reads them.
6. Points where the model is very sure may be applied without asking. The owner sees them all together before the commit.

## What we have now

| Part | Where |
| --- | --- |
| Findings, one file per class, 920 rows | `kamma/audit/classes/class_NN.md` |
| Questions for many classes, counts, what was not checked | `kamma/audit/classes/index.md` |
| How to audit | `kamma/audit/audit-guide.md` (shared with study-tools by symlink) |
| How to apply (files, exercise, SBS, grammar TSV, checks) | `kamma/edits/common.md`, `kamma/edits/guide.md`, skill `edit-all` |
| Checks | `kamma/audit/scripts/`, `kamma/edits/scripts/` |
| Old audits | `kamma/archive/audit/` |

## What this audit taught us

**1. Decisions are not in one place, so the audit asks again or goes against them.** This is the main problem. They are spread over `common.md` (only the ones that became rules), the `Suggested` cells of old audits, and `kamma/edits/history/`. The history folder is not in git, and `common.md` says never to read it. A rejected point is written nowhere else.

Real cases in the present audit:

| New row or question | Earlier decision |
| --- | --- |
| 05-18 wants `añña'd'atthu` in BPC class 5 | `aññadatthu` was approved and applied on 2026-11-29 |
| 06-08 and 10-13 want `adv` for `seyyathāpi` | `-` was approved and applied on 2026-11-29 |
| 11-22 wants `seyyathāpi`, confidence 8 | `seyyathā'pi` in the rows was approved on 2026-11-29, to match the sentence |
| Question 5 in `index.md` (`seyyathāpi`) | the same decision |
| Question 12 (passive sign `ya` or `iya`) | `ya` was decided for BPC on 2026-11-29; only IPC is open |
| Question 16 (labels of references) | the running number is already a rule in `common.md` |

There may be more. Only a part was compared.

**2. High confidence does not mean safe.** Row 11-22 has confidence 8 and is still against a decision. The model was sure about the text, but did not know the decision.

**3. Line numbers go out of date quickly.** The old audit checked against today's text with its own line numbers: 54 excerpts found, 90 not found. The quoted text finds the place; the line number is only a hint.

**4. Applied rows stayed in the file.** 10 of the 116 old rows were already applied in `docs/`. The row must be deleted in the same step as the fix.

**5. Moving old rows into a new audit cost much work.** They had to be found again, compared, merged and proved complete. If the class files are updated in place, there is nothing to merge.

**6. Saving after each class made it possible to go on.** The audit was longer than one context. One file per class and a short state note were enough to continue.

**7. Who does what.** Sonnet subagents did the mechanical checks; the main model read the classes and judged. This worked.

## Proposal

### One skill, two modes

Working name: `course-audit`. It asks "make or apply?" and "which class?", unless the request says so. The skill file stays short and points to the guides, like `edit-all`. Applying uses the steps of `edit-all`; it does not copy them.

### Record of decisions

A new folder in git, `kamma/audit/decisions/`: one file per class, and `general.md` for decisions about many classes. One row per decision:

`| Date | Place | Was | Proposed | Decision | Owner's words | Holds for |`

- **Place:** file, item and word. No line number, and not only the row number: a later audit can have other numbers.
- **Decision:** accepted, accepted with a change, rejected, later.
- **Holds for:** this place, this class, or everywhere.
- It is written straight after each answer, so nothing is lost if the session stops.
- A decision that holds everywhere becomes an owner rule in `common.md`, and its row points there.

**First filling.** Collect the earlier decisions from `kamma/edits/history/`, `kamma/archive/audit/` and the git history of the audit files. Do this before the first class is applied.

**Check by script.** Before a row is shown to the owner, a script compares it with the record: does it change text that an accepted decision put there, or repeat a rejected point? A quick trial on 2026-12-25 compared only the quoted text. It found 05-18 and 10-13, missed 06-08 and 11-22, and gave many false hits. So the script helps, but the model must also read the decisions of the class.

### Mode 1: make or repeat an audit

1. The unit is one class, so spare tokens for one or two classes are enough.
2. Read first: the rules, the decisions of that class and `general.md`, and the open rows of the class.
3. Run the scripts, then read lesson, exercise and key.
4. Update the class file in place. Open rows keep their numbers; the new model confirms, corrects or removes them. New rows take the next free number.
5. A rejected point is not raised again. If the new model has new evidence (e.g. DPD has changed), it says so and names the old decision.
6. `index.md` records for each class: date of the last audit, model, commit, and date of the last application. This shows which class is the oldest.

### Mode 2: apply a class

1. Ask which class.
2. Find every quoted text again. Take out rows that are already fixed. Compare the rest with the record of decisions.
3. Ask first the open questions of `index.md` that touch this class.
4. Apply the very sure rows (see below) and list them.
5. Show the other rows one by one: current text, new text, reason, what DPD says, and a recommendation. The owner answers in the chat: yes, no, other wording, later. Rows with the same change in many places are one question.
6. Record each answer at once. The owner can stop at any time and go on later.
7. Apply the approved rows with the `edit-all` steps: key, exercise, lesson page, SBS, grammar TSV, `verify_key.py`.
8. Delete the applied and rejected rows from the class file and update the counts.
9. Show all changes together, with the very sure ones as their own list. Draft the commit message with the reference to #6. The owner commits.

### Very sure rows: applied without asking

All of these must be true:

- confidence 9 or 10, and checked a second time on the day of applying
- one exact new text: no "or", no "verify", no question
- a typing mistake, a Markdown mistake, a dead link, or a form that a written owner rule already decides
- nothing against the record of decisions
- nothing is deleted from `docs/`
- no change of a Pāḷi reading, a grammar tag, a root, a compound type or the meaning of a translation

In the present audit 135 of 920 rows have confidence 9 or 10. 72 of them are in the categories D, E and F, so this is the upper limit for a start.

If the owner takes back almost none of them over several classes, the group can be made wider. The record of decisions gives the numbers for this.

## Rules that must change

- `common.md` → Owner gate asks for approval before any file or database is touched. The very sure rows need a written exception, for files in `docs/` only. SBS and grammar TSV changes still need approval before writing.
- `common.md` → Record says that history is never read. The new record of decisions is the readable part; history stays a log.
- `audit-guide.md` describes a new audit with a merge at the end. It needs the "update in place" way for courses.
- `AGENTS.md` → Course Audits and Course Edits: name the new skill.

## Questions for the thread

1. Where do the decisions live: Markdown files per class (proposed, easy to read), or one TSV (easier for scripts)?
2. Rejected rows: delete them from the class file and keep them only in the record (proposed), or keep them in both?
3. Very sure rows: are the limits above right? May a change in a key sentence be in this group, if it also needs an SBS change?
4. Is the new skill only for this repo (proposed), or also for study-tools? The audit guide and `common.md` are shared.
5. Does `edit-all` also write to the record when the owner makes a decision outside an audit? Proposed: yes, if it holds for more than one place.
6. Which model applies a class? `common.md` says the fast model. Sure rows and mechanical work fit it; rows about grammar may need the strong one.
7. Should the skill know the teaching plan (which class is taught when) and suggest the next class?

## Suggested order of work

1. Record of decisions, with the first filling from the earlier audits.
2. Correct the present class files and `index.md` against it (at least the cases in the table above).
3. Skill, mode "apply". Try it on one class.
4. Very sure rows without asking, after the first class went well.
5. Skill, mode "make", with update in place. Try it on one class when a new model is out.

Smallest useful version: steps 1 to 3. Until then, compare a class with the decisions by hand before applying it.
