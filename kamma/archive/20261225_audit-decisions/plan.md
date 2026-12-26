# Plan: audit decisions and the `course-audit` skill

GitHub issue: #6 (Course enhancement with AI).

Spec: `spec.md` in this folder. "The spec, point N" means its section "What it should do". "You" and "your" mean the owner.

## Architecture decisions

- **One decisions file, read by section.** An agent prints only what it needs: `awk -v n=17 '/^## /{p=($2=="Many"||$3==n)} p' kamma/audit/decisions.md`.
- **No new permanent script.** The collector is used once and stays in `kamma/audit/scratch/decisions/`.
- **Shared guide, local guide, short skill file,** as `edit-all` has. Nothing about courses goes into the new parts of `audit-guide.md`, so study-tools can use them later without a rewrite.
- **No counts in `index.md`.** They go out of date with every fix. Open rows per class: `grep -c '^| [0-9][0-9]-' kamma/audit/classes/class_*.md`.

## Rules for the agent (Sonnet)

- Read first: this plan, `spec.md`, `kamma/audit/audit-guide.md`, `kamma/edits/guide.md`, `kamma/edits/common.md`.
- If an old decision is not clear, leave it out. If it is not clear whether an open row goes against a decision, keep the row and name the decision in its `Problem` cell; the owner settles it when that class is applied.
- Subagents: follow the global `CLAUDE.md` → Delegation (always `effort: medium`, never `fork`, at most 2 Opus and 5 Sonnet at a time).
- After each class, save and tick it in `kamma/audit/scratch/decisions/STATE.md`.

## Model Strategy

| Phase | Tier | Reason |
| --- | --- | --- |
| 1 Decisions for class 17 and for many classes | Fast (Sonnet) | sorting old rows by fixed rules |
| 2 Guides and skill | Fast (Sonnet) | the text is given below |
| 3 Apply class 17 | Fast (Sonnet) | applying runs on Sonnet; the owner decides |
| 4 Decisions for the other 28 classes | Fast (Sonnet) | the same work as Phase 1 |
| 4b Check all decisions | Pro (Opus) | an independent check of the sorting |
| 5 One bulk round | Fast (Sonnet) | applying runs on Sonnet; the owner approves |
| 6 Repeat audit of class 17 | Pro (Opus) | an audit is judgement |
| 7 Close | Fast (Sonnet) | mechanical |

- New session at the start of Phases 3, 4, 4b, 5 and 6. Before each, run `/kamma:handoff`, so the new session needs only the thread folder and `STATE.md`.
- In Phases 3 and 5, a grammar question goes the way `kamma/edits/common.md` → Model describes.

## Phase 1 — Decisions for class 17 and for many classes — *Fast*

- [x] **1.1 Collector.** Write `kamma/audit/scratch/decisions/collect.py`.
  - Input: every committed version of `bpc-audit.md`, `bpc-key-audit.md`, `ipc-audit.md`, `ipc-key-audit.md` under `kamma/draft/audit/`, `kamma/audit/`, `kamma/archive/audit/` (`git log --reverse --format=%h -- <paths>`, then `git show <rev>:<path>`). Split cells on `|` that has no backslash before it.
  - A row is known by Location + Current. The first version (`ff47656c`) has an extra id column first and quotes in `"…"`.
  - Output `old-decisions.tsv`: class (0 = none or several), folder, location, current, first Suggested, last Suggested, commit that removed it, state.
  - State, first match wins:
    - `REWRITTEN`: removed by `222f751a`, `30e67cbe` or `69834d4b` (rows re-made, no decision)
    - `e44bf98d` changed the cells of about 530 rows and really removed about 35: match its rows by similar Location + Current first, and give only the removed ones a state below
    - `RESOLVED`: removed by `76cf83ab`
    - `OWNER-REMOVED`: removed by `e1429fbc`, `2db4e9c1`, `f15ba363` or `40f75299`
    - `REWORDED`: first and last Suggested differ
    - `LEFT`: all quoted pieces of 8 letters or more are still in today's `docs/`
    - `APPLIED`: everything else
  → verify: the commits `e1429fbc`, `2db4e9c1`, `f15ba363` give 12, 14 and 14 removed rows; 10 random rows agree with `git show`
  Done: counts and 10 rows match. `e44bf98d` really removed 1 row, not about 35 (that was a count of diff lines). A `NO-QUOTE` state covers rows with no quoted piece of 8 letters.
- [x] **1.2 Create `kamma/audit/decisions.md`:** a title, three lines on what it is and how to read it, and the 30 empty sections with table headers.
  → verify: `grep -c '^## ' kamma/audit/decisions.md` gives 30, and the `awk` command above prints "Many classes" and "Class 17" only
- [x] **1.3 Fill "Many classes".** Sources: all `kamma/edits/history/*.md`; the parts "Decisions for the owner", "Owner decisions carried over" and "Dropped" in every old audit version; class-0 rows. Skip what is already a rule.
  - Must be found: `seyyathāpi` has `-` in the BPC grammar cell; `seyyathā'pi` in the rows of class 11 follows the sentence; passive sign `ya` in BPC; no consonant except `ṃ` before the hyphen of a sandhi part.
  → verify: the four points are there with date and source; every row has a source
- [x] **1.4 Fill "Class 17".** Go through its rows in `old-decisions.tsv`. For `OWNER-REMOVED` and `REWORDED`, look at today's text and write what stands. For `APPLIED`, record only a choice between two valid forms. `LEFT` rows are not clear: skip them, unless a history file explains one.
  → verify: every `OWNER-REMOVED` and `REWORDED` row of class 17 is in the section, or in a skip list with a reason in `STATE.md`; the number of skipped `LEFT` rows is noted there
- [x] **1.5 Correct the open rows of class 17** against "Many classes" and "Class 17". Delete or correct what goes against a decision; list each change with its reason.
  → verify: `uv run python kamma/audit/scripts/verify_rows.py docs kamma/audit/classes/class_17.md` has FAIL 0; rows before = rows after + deleted rows in the list

## Phase 2 — Guides and skill — *Fast*

- [x] **2.1 `kamma/edits/guide.md`.**
  - Places a change can touch, new row: `kamma/audit/decisions.md`, `kamma/audit/classes/` | the decision is recorded; open audit rows for the same place are removed or corrected
  - Rules, new rule **Record of decisions**: points 1 to 4 of the spec, in full.
  - Step 2: print the class's decisions with the `awk` command, and look for open audit rows on the same words.
  - Step 3: if the request reverses a decision, name it (date, place). The owner's new decision wins and replaces the old row.
  - New line **Step 8, Record:** write the decision, then remove or correct the open audit rows.
  → verify: section names still match the links in `AGENTS.md`; a new reader can tell what to record and what not
- [x] **2.2 `kamma/edits/common.md` → Record.** Add one bullet: "A local `guide.md` may name a record of decisions. That file is read and updated during an edit; `history/` stays unread."
  → verify: true for study-tools too, whose guide names no such file
- [x] **2.3 `kamma/audit/audit-guide.md` (shared).** New sections "Models", "Modes" and "Improvements". Write "unit", "local guide", "unit file", "decisions file"; no course names or paths.
  - **Models:** defaults as in the spec, point 6, with the check at the start. Work in an audit:
    - Lead (Opus): the only one that writes unit files and the index and talks to the owner. In "Audit one unit" it reads every file and judges itself; in "Audit all" it hands out the units and checks the results.
    - Sonnet subagent (medium effort): mechanical scripts and sorting their output, DPD lookups for a given list, link checks, finding old quotes again, comparing key and exercise, `verify_rows.py`, checking a written rule over all files.
    - Opus subagent (medium effort), only in "Audit all": audits one unit. It gets the unit's files, its decisions, its open rows, the results of the Sonnet jobs and the row format. It judges and writes rows.
    - **Effort: medium for every subagent, no matter what the session runs on.** Use only the agent types `audit-reader` (Opus) and `audit-checker` (Sonnet), and also pass `effort: medium` in every call. Never use `fork`: it ignores the setting and runs at the session's effort. Never leave the effort out. If medium cannot be set, start no subagent and tell the owner.
    - Limits at one time: 2 Opus, 5 Sonnet. Only the lead starts subagents. At a limit warning, start no new one.
    - Every job is complete in itself: files, exact question, form of the answer. No subagent edits the source, the unit file, the decisions or the index. A Sonnet subagent returns text and the lead saves it. An Opus subagent saves after each file it has read to `kamma/audit/scratch/<unit>.md` and returns a short report; the lead checks that the file is there.
    - A subagent's result is a hint. In "Audit one unit" the lead looks at the source before it becomes a row. In "Audit all" the lead checks every A, B and C row and a sample of the others, compares all rows with the decisions, and only then updates the unit file.
    - "Limits and safety": replace the old advice on parallel subagents (one at a time, cheaper model, text only) with these limits, and keep the reason: six strong readers at once lost their output.
  - **Audit one unit:**
    1. Read the unit's decisions and its open rows.
    2. Read the git diff of the unit's files since its last audit. The owner's direct edits there count as decisions; ask if one looks like a slip.
    3. Run the scripts and read all files of the unit, as in Process.
    4. Update the unit file: confirm, correct or delete old rows; numbers never change; new rows continue from `Next free number`.
    5. A clearly refused point returns only with new evidence, and the row names the old decision.
    6. Write date, model and commit in the index.
  - **Audit all:**
    1. Run the mechanical checks once for all folders.
    2. Take the units in order of their last audit, oldest first. For each, have the Sonnet jobs done first, then give the unit to an Opus subagent. While two units are read, the Sonnet jobs for the next ones can run.
    3. Check the rows as in Models, then finish the unit with steps 4 to 6 of "Audit one unit".
    4. After the first unit, stop. Tell the owner how many subagents ran, with model and effort, and ask them to look at their usage. Go on only after a yes.
    5. The index line shows that a unit is done; `STATE.md` in `scratch/` shows which are under way. The next session goes on with the next oldest, and first uses any finished scratch file.
    6. At the end, list new questions that concern many units in the index.
  - **Apply one unit:**
    1. Run `verify_rows.py` on the unit file; delete rows that are already fixed.
    2. Compare each row with the clear decisions.
    3. Ask first the index questions that touch this unit.
    4. Show the sure rows as one list for one answer.
    5. Show the rest one by one: current text, new text, reason, DPD, recommendation. Answers: yes, no, other wording, later. The same change in many places is one question.
    6. Write each answer to the decisions file at once, if it is of a kind that is recorded. "Later" leaves the row open.
    7. Apply with Steps 3 to 8 of the edit guide, database and other synced files included. Database commands need approval after their dry run.
    8. Delete applied and refused rows; write the date in the index; draft the commit message.
  - **Apply bulk (all units, or those the owner names):**
    1. Collect the sure rows; leave out units that another open thread is changing.
    2. Compare each with the clear decisions, then check it again in the source and in DPD. A row that fails stays in its unit file with a lower confidence.
    3. Save one list to a file, by unit, with A, B and C rows marked and the database dry runs. In the chat, give the path, the counts and the A, B and C rows.
    4. The owner answers once: "all", or "all except …".
    5. Apply unit by unit, then finish each as in steps 7 and 8 above.
  - **Improvements:** the rules of the spec, point 7. A problem in the edit steps or edit scripts goes to `kamma/edits/improvements.md` instead. A run is never stopped to do an improvement.
  - **Sure row:** confidence 8, 9 or 10, and still so after the second check; one exact new text, no "or", "verify" or "owner decision"; nothing against a clear decision; no content lost from the source.
  → verify: no step contradicts "Process", "Row format" or the owner gate in `kamma/edits/common.md`; the new sections have no `docs/`, "class" or "SBS"
- [x] **2.4 `kamma/audit/guide.md` (new, local) and the skill.**
  - Guide: "Read `kamma/audit/audit-guide.md` first; this file adds what is specific to this repo". Then: a unit is a class; its files (`docs/bpc/class_N/` for 1–14, `docs/bpc_ex/N_class.md`, `docs/bpc_key/N_class.md` for 1–15, the `ipc` ones for 16–29; classes 15 and 29 have no lesson folder); unit file `classes/class_NN.md`; `classes/index.md`; `decisions.md` with the `awk` command; the course checks (`verify_key.py`, `sbs_sync.py`, grammar TSV); the edit guide is `kamma/edits/guide.md`; class files are updated in place and never archived.
  - Pointers, in the form of the `edit-all` ones: `.claude/skills/course-audit/SKILL.md` (front matter, then "Read `kamma/audit/guide.md` and follow it"), the link `.opencode/skills/course-audit` → `../../.claude/skills/course-audit`, and `.opencode/commands/course-audit.md`.
  - The two agent files, as in the spec, point 8. Text: one line on the job, and "follow the job text you are given".
  - The guide itself says to ask which mode and which class, unless the request says so.
  - `kamma/audit/improvements.md` (new, shared): title, two lines on its use, and the first entry: study-tools gets the same skill after the test here (it already links `audit-guide.md` and `scripts/`; it needs a link to `improvements.md` and its own `guide.md`, decisions file and skill file).
  → verify: the skill is in the skill list; the opencode link opens the same file; the pointers hold no rules; every path in guide and skill exists; one very small test job for each agent type, started from a session with a higher effort, ran on the right model at medium (look in the subagent's own record; if the effort is not shown there, tell the owner that it is not proved); the class ranges match `ls docs/bpc_key docs/ipc_key`
  Done 2026-12-25: agent types load only at session start, so the test ran in a headless session at effort high; `audit-checker` ran on Sonnet and `audit-reader` on Opus, both at medium (subagent records).
- [x] **2.5 `AGENTS.md` and `README.md`.** Course Audits: name the skill, `kamma/audit/guide.md`, `decisions.md` and the default models; list the shared files. Course Edits: decisions go to `decisions.md`. README: add the new files to the `kamma/audit/` entry.
  → verify: `git status --short` shows, besides the files that were already there before, only those of this phase and Phase 1
- [x] **2.6 Handoff** for Phase 3 with `/kamma:handoff`.
  → verify: it names the next task (3.1) and the files to read

## Phase 3 — Apply class 17, with the owner — *Fast*

🔄 START A NEW SESSION.

- [x] **3.1 Start the skill** in mode "apply class" for 17. First the questions of `index.md` that touch it: 1, 2, 3, 13, 14 and 16. An answer for all classes goes to "Many classes".
  → verify: each answer is in `decisions.md`
- [x] **3.2 Sure rows as one list** (up to 16, those that pass the second check), **then the other rows one by one.**
  → verify: every row has an answer, or stays open as "later"
- [x] **3.3 Apply:** key, exercise, lesson page, SBS, grammar TSV.
  → verify: `uv run python kamma/edits/scripts/verify_key.py` exits 0; `sbs_sync.py check docs/ipc_key/17_class.md --since <pre-apply rev>` has no issue; the SBS test of `common.md` Step 7 passes; `git diff docs/` shows only approved lines
- [x] **3.4 Correct the guides** where the trial showed a gap, and write other ideas to `improvements.md`. Tell the owner what changed.
  → verify: `improvements.md` was read at the start and updated at the end of the run; the owner has the commit message and commits
- [x] **3.5 Handoff** for Phase 4 with `/kamma:handoff`.
  → verify: it names the next task (4.1) and the files to read

## Phase 4 — Decisions for the other 28 classes — *Fast*

🔄 START A NEW SESSION.

- [x] **4.1 Classes 1–8,** as in 1.4 and 1.5.
  → verify: as in 1.4 and 1.5; 05-18 and 06-08 are caught
  Done 2026-12-26: `verify_rows.py` FAIL 0 for classes 1–8; rows 06-08, 01-01, 04-05 deleted, 05-18 corrected; skip list in `STATE.md`.
- [x] **4.2 Classes 9–15.**
  → verify: the same; 10-13 and 11-22 are caught
  Done 2026-12-26: `verify_rows.py` FAIL 0 for classes 9–15; rows 10-13, 11-22, 15-13 deleted; skip list in `STATE.md`.
- [x] **4.3 Classes 16 and 18–22.**
  → verify: as in 1.4 and 1.5
- [x] **4.4 Classes 23–29.** Their rows marked `(audit of 2026-11-13: …)` hold your words in `Suggested`; keep them word for word.
  → verify: as in 1.4 and 1.5; no `Suggested` cell of such a row changed
- [x] **4.5 `index.md`.** Move decided questions to "Many classes" and correct 5, 12 and 16. Replace the counts table with one line per class: last audit (date, model, commit), last applied. Add `Next free number: NN-NN` to each class file. Then run `/kamma:handoff` for Phase 4b.
  → verify: `verify_rows.py` on all class files has FAIL 0; 920 = open rows + rows applied in class 17 + rows in the lists of deleted ones
  Done: 920 = 852 open + 27 (class 17 apply run) + 20 (English-row sort) + 21 (4.1–4.4).

## Phase 4b — Check all of `decisions.md` — *Pro*

🔄 START A NEW SESSION, on Opus.
⚠️ MODEL SWITCH REQUIRED (Pro tier): an independent check of what Sonnet sorted.

- [x] **4b.1 Against today's `docs/`.** Every row of `decisions.md`: does the form that stands really stand, and is the refused form gone, in every place the row names? A "Many classes" row is checked over all the course folders it names, by script where possible. `docs/` is not edited.
  → verify: every row is marked holds, contradicted (file and item) or cannot be checked, in `kamma/audit/scratch/decisions/check.md`
- [x] **4b.2 Against the sources.** Every row: the git history, history file or audit row it cites gives that date, form and wording; quoted words are the owner's; the row is clear in the sense of the spec, point 4.
  → verify: the same file marks each row supported or not, with the reason
- [x] **4b.3 With the owner:** show the contradicted and unsupported rows, one by one. Correct or delete rows in `decisions.md`; a place where `docs/` should change becomes an open audit row. Then run `/kamma:handoff` for Phase 5.
  → verify: every such row has an answer or is left as "later"; `verify_rows.py` on all class files has FAIL 0

## Phase 5 — One bulk round, with the owner — *Fast*

🔄 START A NEW SESSION, on Sonnet.

- [x] **5.1 Run the skill in mode "apply bulk".** Leave out 23–29 while the underline thread is open; then about 430 sure rows are left before the second check (counted 2026-12-26: confidence 8 or more, or `—`).
  → verify: the list shows how many sure rows were taken, and which failed the second check and why
  Done 2026-12-26: 430 sure rows in classes 1–22; 421 pass, 7 fail, 2 to delete; list in `kamma/audit/scratch/bulk/list.md`. Waiting for the owner's answer (5.2).
- [x] **5.2 Apply after your one answer.**
  → verify: the checks of 3.3 for every touched class; applied rows are gone from the class files
  Done 2026-12-26: owner "yes apply". 421 rows applied, 2 deleted, 1 more found already fixed (07-17); 571 open rows; SBS 336 rows backed up and updated; all checks pass.
- [x] **5.3 Handoff** for Phase 6 with `/kamma:handoff`.
  → verify: it names the next task (6.1), the model (Opus) and the files to read

## Phase 6 — Repeat audit of class 17 — *Pro*

🔄 START A NEW SESSION, on Opus.
⚠️ MODEL SWITCH REQUIRED (Pro tier): an audit is judgement on Pāḷi, grammar and translation.

- [x] **6.1 Audit class 17 again** in mode "audit all", limited to class 17. So the test also covers the lead, one Opus subagent and the Sonnet jobs. Set the effort to max first.
  → verify: rows left as "later" keep their numbers; no applied or clearly refused point returns; `index.md` has the new date, model and commit; `kamma/audit/scratch/class_17.md` was saved during the reading; the lead's checks are noted in `STATE.md`; every subagent ran at medium, and the owner has looked at the usage
  Done 2026-12-26 (session effort xhigh, set by the owner, not max): 4 `audit-checker` (Sonnet) and 1 `audit-reader` (Opus), all at medium by their own records. 40 new rows, 17-29 to 17-68, 23 of them sure; `verify_rows.py` FAIL 0. No open rows were left from before; no applied or refused point came back; 17-43 names an older decision that a newer rule goes against.
  Not passed: `scratch/class_17.md` was not saved during the reading; the reader wrote it once, at the end (noted in `improvements.md`). The owner accepts this for now (spec, Done when); "audit all" now starts with a reminder of the open improvements. Usage: the owner looked at it, "1 is fine" (2026-12-26).
- [x] **6.2 Check the order of "audit all"** without running the other classes: which class it would take first, and whether it could go on after a stop.
  → verify: the order follows the dates in `index.md`, with class 17 last
  Done 2026-12-26: order 1 to 16, 18 to 29, then 17. After a stop between two classes it goes on from `index.md` and `STATE.md`. After a stop inside a class only the saved Sonnet results are left, because the reader saves at the end (see 6.1). For equal dates the guide names no order; class order was used (`improvements.md`).

## Phase 7 — Close — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes.

- [x] **7.0 Bulk approvals** (added 2026-12-26; spec, points 9 and 10). Take the bulk rows out of `decisions.md`; write both rules into `kamma/audit/audit-guide.md`, `kamma/audit/guide.md` and `kamma/edits/guide.md`.
  → verify: `grep -ci 'apply bulk' kamma/audit/decisions.md` gives 0; the 30 sections are still there; no other row is lost
  Done 2026-12-26: 86 rows taken out (copy in `kamma/audit/scratch/bulk/decisions_removed.md`), 397 left. The class 17 rows from audit rows 17-08, 17-09, 17-13, 17-16, 17-24, 17-25 stay: the owner says they were presented one by one.
- [x] **7.1 Close the draft.** Show the owner its ideas that were not done; delete `kamma/drafts/audit-system.md` only after a yes.
  → verify: every point of the draft is done, listed or refused by the owner
  Done 2026-12-26: the owner said yes to the deletion. Bulk without asking: settled in 7.0. Dropped: the script that compares rows with the decisions, the teaching plan. Study-tools: in `kamma/audit/improvements.md`.
