# Improve our own scripts

The guide of the skill `/pipeline-improvement`, for `dpd-pali-courses` and study-tools. It reviews all of our Python and shell
scripts, one after the other, and changes only what needs it. The guide, `lessons.md` and `scripts/` lie in `dpd-pali-courses`
and are linked into study-tools. `log.md`, `ideas.md` and `suggestions/` belong to each repo. dpd-db has a skill of its own.

## Overview

| You type | What happens | Model tier (suggested effort) | Section |
| --- | --- | --- | --- |
| `/pipeline-improvement` | shows the saved suggestions and applies the ones you approve | Fast: Sonnet (medium) | Apply |
| `/pipeline-improvement audit 5` | reviews five scripts without questions and saves suggestions; without a number, all that wait | Pro: Opus (max) | Audit |
| `/pipeline-improvement project` | checks how all scripts of this repo work together and gives you a short list | Pro: Opus (max) | Project |
| `/pipeline-improvement improve` | improves this skill from its lessons, with your approval; only in `dpd-pali-courses` | Pro: Opus (medium) | Improve |

Start every run with the status, from the root of the repo:

```bash
uv run python kamma/improve/scripts/audit_status.py
```

Without an argument, show the owner the first three columns of the table, the status, and which row you recommend. In every run,
say which model you are. The rule is the tier: if the section needs a Pro tier model and you are a weaker one, say so and stop.
The effort is only a suggestion: go on with the one that is set. Never recommend Fable: the owner does not have it.

If the status says "Not passed on to the other skill: <commit>", a change of this skill was forgotten. Do step 7 of "Improve" for it
before this run ends, without asking, and name it in the next commit of the run: `Sibling: sent, also <commit>`, or
`Sibling: nothing for <commit>, <why>`. "Waiting in the other skill" needs nothing here: the next `improve` there handles it.

Then follow the section that the table names, and "Rules for every run". If nothing is saved, "Apply" has only its steps 1 and 6.

## Rules for every run

- Commands run from the root of the repo. Read its `AGENTS.md` first: its rules count here, too.
- Other sessions work in the same folder. Leave their changes alone, and name every file in a commit. Nothing is pushed. Two
  commands, each on its own, never with `--no-verify`:
  1. `git add <files>`, without files that `git rm` has deleted: they are an error there.
  2. `git commit -m "<message>" -- <files>`, with the deleted files. It runs the checks itself. If it fails, look at the output. If a
     check has changed one of your files, or only says "files were modified by this hook" because another session saved a file, begin
     again with `git add`. Any other failure is real: do not commit.

  In study-tools, the check "shared scripts are up to date" may update a file from `dpd-pali-courses`. It then fails every time until
  that file is committed: commit it alone first, `chore: update <file> from dpd-pali-courses`, then yours.
- A script waits while its committed version stands in no line of `kamma/improve/log.md` and no valid suggestion for it is saved.
  So new scripts and later changes come up by themselves.
- A log line goes to the end of `log.md`: `<date> | <path> | <result> | <note> | <version>`. The results are `passed`, `changed`,
  `skipped`, `kept`, `archived` and `dropped`. The version is `-` for the last three.
- What does not fit into one suggestion becomes a line in `kamma/improve/ideas.md` (create it if it is missing), unless it stands
  there already or the log says `dropped`: `- <date>, <path>: <what should change in which files, and what it gains>`
- Put a path with spaces or brackets in single quotes. If an output comes back cut, read it in smaller parts. After a summary of
  the conversation, read this guide again.

**Lessons.** If something goes wrong because of this skill itself (a step is unclear, a command fails as it is written, the status
is wrong, the owner corrects you; not a fault in a script under review), write it into `kamma/improve/lessons.md` at once, then go on:

`- <date>, <repo>, <section>, <step>: <what happened>. Better: <what should change>`

- Only what really happened in this run, no wishes of your own. Two exceptions: lines from the other skill (see "Improve", step 7),
  and lines with `wish` from the owner (last point).
- If it gave a wrong result or could destroy work, begin with `- serious, <date>, ...` and tell the owner at once.
- If the same lesson stands there already, add `, again <date>` at its end.
- Do not commit `lessons.md`: the next `improve` does that. Change the guide and the program only in `improve`. If the owner asks for
  such a change in another run, remind them of this, because the system is easy to forget: first suggest to save it for the next
  `improve`, as `- <date>, wish, <file>: <what the owner wants, and why>`. Only if they then clearly say "do it now", change it at once.
  Then steps 5 and 7 of "Improve" count for that change, too, and its commit has the line `Sibling:` of step 6.

## Audit

Ask nothing and change no script. Write only to `log.md`, `ideas.md`, `lessons.md` and `suggestions/` in `kamma/improve/`. Every
script ends with a log line or a suggestion before the next one starts: then the run may be interrupted at any time.

For each script, until the number is reached or nothing waits:

1. `uv run python kamma/improve/scripts/audit_status.py --next` names the script, its version and its suggestion file. If that
   file exists already, its last section may say why it came back, or what the owner wants instead.
2. Read the whole script, its tests, and its lines in the log: `grep -n -F '| <path> |' kamma/improve/log.md`. Do not suggest
   again what the owner skipped, and do not suggest to archive what they kept.
3. Find its callers, once with the file name and, for Python, once with the name without `.py`:
   `git grep -n -F -e '<name>' -- ':!kamma/archive' ':!kamma/threads' ':!kamma/improve'`
   A script may also be used by another repo, through a link or a path, or have a sibling version there. What `AGENTS.md` says
   about siblings, links and shared files decides where to look: `git -C <other repo> grep -n -F -e '<name>'`.
4. Review it. Save a change only for a wrong result, lost data, a clearly faster run or much less code. Style alone, or a fault
   that cannot occur in the real files (look there), is not enough. Never run a script that writes, sends or deletes; one that only
   reads, as its code shows, may run. No change may make an error quieter.
5. End it in one of three ways:
   - **Nothing worth a change:** the log line `passed`, with one sentence on what you left. Delete an older suggestion file.
   - **A change:** write the suggestion file with `Kind: change`. One suggestion changes one script and its tests; names that other
     files use stay. Everything larger is an idea. Run the checks of `AGENTS.md` that only read (`uv run ruff check <path>`, pyright,
     pyrefly): the change also repairs what they report today, or "Apply" will fail.
   - **No use any more:** nothing except its tests starts or imports it, and the owner has no reason to start it by hand. Write the
     suggestion file with `Kind: archive`.

At the end, run the status again. Nothing may stand under "Invalid". Report in plain English: how many scripts passed, got a
suggestion, and still wait, and the two or three most important findings. Say that the suggestions are not tested yet: "Apply" does
that. Propose one commit, `docs(kamma): save the audit of <n> scripts`, with the files that this command names, and wait:

```bash
git status --short -uall -- kamma/improve/log.md kamma/improve/ideas.md kamma/improve/suggestions
```

If scripts still wait, recommend a new session for the next ones. The last line is: "The heavy part is done: type `/effort medium`
now, or open a new session."

### The suggestion file

`--next` prints its name. It begins with one line for each field, with exactly these names:

```
# <path>

Version: <the version that --next has shown>
Kind: change
Summary: <one sentence in plain English: what changes for the owner>
Behaviour: same
Live run: none
```

Then the sections `## What it does`, `## Exact change`, `## Callers checked`, `## Test cases`, `## Live run`, `## Not changing`.

- **Behaviour:** `same`, or one sentence on what will be different for the owner.
- **Live run:** `none`, `run`, `ask` or `never`, then a comma and what the script writes, sends or deletes. `run`: git or the next
  run can restore it. `ask`: it writes to a database, to Anki or to another repo, sends something or deletes files. `never`: it
  publishes or pushes.
- **Exact change:** for each place, the complete old text and the complete new text, each in a code block of its own. The old text
  stands only once in the file. A weaker model copies this and decides nothing.
- **Callers checked:** each caller, and why it still works. If a sibling version has the same fault, its repo and path.
- **Test cases:** the test file, then for each case: what goes in, what comes out today, what comes out after the change. They cover
  every branch that the change touches, and need no network, no database and no other repo.
- **Live run** (the section): the command, what must be closed or reachable, which files it writes, and how a good result looks.
- **For `Kind: archive`**, only `Version`, `Kind` and `Summary` are needed above. Below: the searches which prove that nothing uses
  it, every file to delete (the script and its own tests), and every line to remove elsewhere.

## Apply

The thinking is done: apply what is saved and invent nothing.

1. **Show** the status. Say what an approval covers: the tests, the change, the live run, and one commit for each script without a
   push. If the command at the end of "Audit" names files, the approval also covers the commit `docs(kamma): save the audit`, which
   you then make before step 2. (A deleted suggestion file whose script has open changes is an interrupted run: take it back first, as in step 4.)
   Offer the answers that fit this list, with its own numbers, and wait:
   `3` or `all` · `3 no run` · `show 3` · `skip 3, <reason>` · `keep 6` · `back 3, <your wish>` · `drop 8`
   Several answers may come at once, separated by `;`.
2. **Record the answers** before you start, because the numbers change. Say in one line what you understood, each with its path.
   - **approved:** the line `Approved: <date>` below `Summary:`, with `, no live run` if that was the answer. `all` means every saved
     suggestion, not the ideas.
   - **`skip`** (never suggest it again): the log line `skipped`, with the reason and the version from the file. Delete the file.
   - **`keep`** (do not archive this script): the log line `kept`, with the reason. Delete the file.
   - **`back`** (the audit should do it again): as under "Came back" below, with the owner's words instead of an output.
   - **`drop`** (an idea): the log line `dropped`, with the idea and the reason. Delete its line in `ideas.md`. An idea cannot be
     approved here: if the owner wants it, it becomes a draft in `kamma/drafts/`.

   Commit the answers now: `docs(kamma): record the owner's answers`. Otherwise step 4 could take them back together with a change.
3. **Apply** each approved suggestion, one after the other. `<files>` are the script, its test file, and all others that the
   suggestion changes.
   1. **Look.** `git status --short -- <files>` prints nothing, and `git rev-parse HEAD:<path> | cut -c1-10` prints the version in the
      file. If files are named, and `git diff HEAD -- <files>` and the text of a new test file (`??`) show only this suggestion, an
      earlier run was interrupted: take it back and begin again. Any other change belongs to somebody else: **postponed**.
   2. **Tests first.** Write the test cases with the results of today. They pass while the script is unchanged:
      `uv run pytest <test file> -v`
   3. **Change.** Put in the exact change. In the tests, change only the results that the suggestion changes on purpose.
   4. **Check.** Run the five checks of `AGENTS.md` ("Pre-Completion Validation") on the script and the test file, and the test
      files of the callers under "Callers checked". For a shell script: `bash -n <path>` and the tests. The checks may change the layout, nothing else.
   5. **Live run**, if its line says `run` or `ask` and the approval does not say `no live run`. First, what it needs must be there
      (a closed program, the network), and `git status --short -- <the files it writes>` must print nothing. If not: **postponed**,
      because the run could overwrite the work of somebody else. Compare the result with the section
      "Live run", and `git status --short` before and after it. What the run has written stays: name it in the report.
   6. **Record.** `git hash-object <path> | cut -c1-10` prints the new version for the log line `changed`, with the summary as its note.
      Delete the suggestion: `git rm -q -f -- <suggestion file>`.
   7. **Commit** `<files>`, `log.md` and the suggestion file together, `fix: ...` if a fault is repaired, otherwise `refactor: ...`. If a
      live run was left out, the message says so. Then the version in the log must be the committed one (the command of step 1).
      If a check changes a file, write the new version into the log line and begin again with `git add`.

   **`Kind: archive`:** look as in step 1, and repeat the searches. Delete the files with `git rm`, remove the lines, run the tests of
   the files that had them, add the log line `archived` with the summary as its note, and delete the suggestion. One commit: `chore: remove <path>`, with the reason.
4. **If something goes wrong, do not repair it.** Keep the output. Take back only your own change: delete the test file if it is new
   (`git rm -q -f -- <test file>`, or `rm` if it is not staged), and use `git restore --staged --worktree -- <files>` for the others,
   but only after `git diff HEAD -- <files>` has shown nothing foreign. If it shows something foreign, undo your own lines by hand.
   Bring `log.md` and a deleted suggestion file back in the same way. What a live run has written stays: name it in the report. At the end `git status --short -- <files>` names nothing of yours. Then:
   - **Postponed**, if the reason lies outside the suggestion (foreign changes, a closed network, a hook that reports another file):
     the suggestion and its approval stay.
   - **Came back**, in every other case: set `Version: failed`, remove the line `Approved:`, and add `## Came back, <date>` at the end
     with the step and the output. Commit this file: `docs(kamma): <path> came back`. The script waits for the audit again.
5. **Tidy up.** Delete files that the status names as "Leftover", and commit that: `docs(kamma): remove old suggestions`.
6. **Report** one line for each script, and the status. If a sibling version has the same fault, name it and suggest the change there,
   as `AGENTS.md` says; do not make it. If nothing was saved, say how many scripts wait, and recommend `audit` with a number.

## Project

Look at how all scripts of this repo work together. Change no script and run none that writes. What lies between study-tools and dpd-db
(the decks) is not checked here: the chain `decks` of the skill in dpd-db does that.

1. **Read** the README, `AGENTS.md`, the workflows in `.github/workflows/`, `ideas.md`, the lines with `| project |` in `log.md`, and
   the names in `kamma/drafts/`: what is known, planned or dropped is not found again.
2. **Collect** who starts what, what each step reads and writes, and what happens if it fails. Helpers may do this: at most five on
   Sonnet and two on Opus at the same time, effort medium, set in the call. Each gets a whole part of the work, only reads, starts
   no helpers of its own, and reports facts with their place in the file.
3. **Look for** steps that are missing, doubled or in the wrong order; results that nobody uses; scripts that nobody starts; two
   scripts with the same work; and above all, a step that fails in silence. A fault inside one script belongs to the audit.
4. **Prove** each finding yourself: open the place, and look for what would show that it is wrong. Leave out what you cannot prove.
5. **Save** at most ten findings, the most useful first, before you show them, each as a line in `ideas.md`:
   `- <date>, project: <what is wrong, where>. Gain: <for whom>. Effort: <small, medium, large>`
   and the log line `<date> | project | checked | <n> findings | -`.
6. **Show** them as a numbered list: what happens today, what it costs, what you suggest. Wait for the answer. Approved ones become
   one draft in `kamma/drafts/`, with the proof and the owner's decisions; delete their lines in `ideas.md`. `drop` works as in
   "Apply". The others stay. Commit your files: `docs(kamma): check how the scripts work together`. The last line is as in "Audit".

## Improve

Only in `dpd-pali-courses`, where the originals are committed: in another repo, say so and stop. The same if there are no lessons.

1. **Is the skill free?** If this command names a file other than `lessons.md`, tell the owner and wait:
   `git status --short -- kamma/improve/guide.md kamma/improve/lessons.md kamma/improve/scripts tests/test_audit_status.py .claude/skills/pipeline-improvement`
2. **Read** the lessons, this guide, the program if a lesson names it, and what earlier runs changed or dropped:
   `git log --grep='improve the pipeline-improvement skill' --format='%ad %B' --date=short`
3. **Check every lesson.** It is a claim: try it, in a throwaway copy if it changes anything. Put lessons with the same cause
   together. Then decide: **change** (correct or shorten the sentence that misled, before you add one), **done** (not there any more)
   or **drop** (the guide was clear, or the change costs more than it helps).
   A line with `from <repo> <commit>` is a proposal of the other skill: `copy` is taken almost as it is, `adapt` needs thought. Read
   that commit there (`git -C ../dpd-db show <commit>`), and test the change here like any other.
   A line with `answer to <commit>` says that the other skill dropped or changed a proposal of ours, and why. If the reason counts
   here, too, it is a change like any other. If not, each skill keeps its own way, and the lesson is done. If both cannot be right, ask
   the owner in step 4.
4. **Show** a numbered list: what went wrong and how often, the exact change, what gets better; below it, what is done or dropped, and
   why. An approval covers the changes, their tests and one commit, without a push. Wait.
5. **Change.** For the program, first a test that fails without the change, then the five checks of `AGENTS.md`. Run every changed command
   exactly as it stands here, and the status in both repos.
6. **Commit.** Decide first what step 7 will send. Delete the lines of the lessons that are changed, done or dropped; those without an answer stay. Message:
   `docs(kamma): improve the pipeline-improvement skill (<n> lessons)`, and in its body the changes, the dropped lessons and why,
   and as a paragraph of its own the line `Sibling: sent` or `Sibling: nothing, <why>`. Every commit that changes the skill needs this
   line, also outside `improve`: the status in `dpd-pali-courses` names a commit without it.
7. **Tell the other skill**, without being asked. For each change: does it help there? For each proposal from there that was dropped or
   solved in another way: it must learn why. Its files in `../dpd-db/kamma/improve/` are `pipeline.md`, `audit.md`, `apply.md`,
   `project.md` and `improve.md`; there is no `guide.md`. Add one line for each to `../dpd-db/kamma/improve/lessons.md` (create it if it
   is missing), with the commit of step 6:

   - `- <date>, from dpd-pali-courses <commit>, copy: <what changed and why>` (take it almost as it is)
   - `- <date>, from dpd-pali-courses <commit>, adapt: <what changed and why>` (it needs thought)
   - `- <date>, from dpd-pali-courses <commit>, answer to <their commit>: dropped, <why>` (or `changed, <how and why>`)

   Change nothing else there, and do not commit it: the next `improve` there tests it and asks the owner. A proposal that was taken as
   it is needs no line, and an answer gets no answer. Name the lines in the report, then show the status and stop.
