# Material audit guide

Rules for auditing source material: usually folders under `docs/`, sometimes a data file (e.g. a TSV). "Source" below means that folder or file; `<name>` is a short name for it (`ipc`, `ipc-key`, `pat`, `sutta`).

This guide, `kamma/audit/scripts/`, `kamma/audit/decisions.md` and the agents `audit-reader` and `audit-checker` are shared by two projects, `dpd-pali-courses` (courses) and `study-tools` (pali-class). They live in `dpd-pali-courses`; `study-tools` holds symlinks to them. What is specific to a project is in its local guide, `kamma/audit/guide.md`. Run every command from the root of the project being audited: the scripts take all paths as arguments and never look at their own location.

## Scope and ground rules

- The audit is read-only. Never edit the source. The output is a findings list.
- Output, one of two layouts:
  - **One file per unit**, for the courses and the pali-class material. The unit file holds everything for that unit, so the owner can read, approve and apply one unit before the next. An `index.md` beside the unit files holds what concerns many units: how to use the files, decisions for the owner, last audit and last applied per unit, what was not checked. The local guide says what a unit is.

    | Project | Unit file | Section in `decisions.md` | Row number |
    | --- | --- | --- | --- |
    | `dpd-pali-courses` | `kamma/audit/classes/class_17.md` | `## Class 17` | `17-03 F` |
    | `study-tools` | `kamma/audit/units/per-03.md` | `## per-03` | `per-03-01 F` |

  - **One file per source**, for all other sources (e.g. the website audit): `kamma/audit/<name>-audit.md`, or `kamma/audit/<name>-audit/<name>-audit.md` where the project keeps one folder per audit.
- An audit that is replaced by a new one goes to `kamma/archive/audit/`. Its open rows go into the new files first, with `Suggested` word for word (it may hold the owner's decisions); prove by script that none is lost. Exception: where the local guide has its own way for old audits, follow that.
- No commits, no pushes.

## Process

1. **Mechanical checks first, by script, over the whole folder.** They are cheap and need no reading. `uv run python kamma/audit/scripts/mech_checks.py <folder>` covers:
   - local links and `#anchors`
   - external links: listed with `--links-out <file>`; check their HTTP status separately
   - index link text vs page H1, and every page listed in an index
   - table column counts
   - headings (missing, late or multiple H1, level jumps)
   - footnote references vs definitions (per file; add `--folder-footnotes` where ids are numbered across the whole folder)
   - stray characters (tabs, NBSP, zero-width, Cyrillic, non-NFC), odd `**`, trailing spaces, raw HTML
   - counts for conventions: arrows, straight vs curly quotes, `ṁ` vs `ṃ`, `Pāli` vs `Pāḷi`, spaced ` / ` (a line break in a stacked table cell), `{: … }` attribute markup

   Add the project's own checks (local guide).
2. **Line-by-line read, one slice at a time.** A slice is one or two files, about 500–1 000 lines. Print the files with line numbers and blank lines dropped (`grep -n "" file | grep -v "^[0-9]*:$"`).
   - **Check every suspicious Pāli form, grammar tag, root, compound type or gloss in DPD before writing it down.** Do not rely on memory. Run `uv run python kamma/edits/scripts/dpd_lookup.py <lemma> …` (read-only; needs a local `dpd.db`, path from `$DPD_DB`, default `~/Documents/dpd-db/dpd.db`). It prints pos, grammar, root, compound type, construction and meaning per headword. Drop the finding if DPD agrees with the text; lower the confidence or put `DPD lookup` in `Suggested` if DPD is silent or ambiguous. **DPD example (owner rule):** see `kamma/edits/common.md` → Rules. Check with `uv run python kamma/edits/scripts/dpd_lookup.py <word> --sentence "<text sentence>"`: matching headwords are prefixed `EXAMPLE`. Root meanings (`root_meaning`) come from `dpd_lookup.py --root <root>`; a root gloss in the text must equal it (`kamma/edits/common.md` → Rules, Root meanings). The inflected forms of each entry are in the table `dpd_headwords`, column `inflections` and `inflections_html`. When the answer depends on the text of the canon (reading, reference, a sense DPD leaves open, "does not occur"): `kamma/edits/common.md` → Canon search.
3. **Check against the rules**, for each slice before it is saved (step 4); a script check runs once for the whole unit. Go through every rule in `kamma/edits/common.md` → Rules and every general decision that holds for this repo (`common.md` → Record of decisions, What holds where); where a pattern finds the places, use a script. Each place that does not follow them is a finding, also when the whole page has the old notation. Its category is F, or the one that fits better (a wrong tag A, a gloss C). The same change in many lines is one row in the table "One change in many lines". A change of notation that no rule or decision settles yet is a question for the owner, not a row (`common.md` → Record of decisions).
4. **Save after every slice.** Write that slice's findings to its own file in `kamma/audit/scratch/` before reading the next slice. The same holds for everything else that is only in the chat: verdicts on old rows, judged results of a script or a DPD lookup. Write them to a file before the next step.
5. **Verify the excerpts by script** once all slices are in: `uv run python kamma/audit/scripts/verify_rows.py <source root> kamma/audit/scratch/<slice files>`. Every backtick excerpt in `Current` must be found in the cited file within 2 lines of the cited line. Fix the rows that fail.
6. **Merge by script** into the final file: `uv run python kamma/audit/scripts/merge_audit.py kamma/audit/scratch/merge.toml`. It groups by category, keeps slice order and computes the summary table. Do not merge by hand. Then run step 5 once more on the final file.
   - One file per unit: `merge_audit.py` does not build this layout. If a unit has no file yet, keep one slice file per unit and merge with a small script in `scratch/`; if it has one, edit it directly (→ Modes). Merge only once: after the owner has applied rows, a new merge would bring them back and change the numbers.
7. **Clean up `scratch/`** after the final file is generated and checked by you: delete only the slice and job files of this run, never `STATE.md`, a backup, or a file of another run.

## Limits and safety (learned the hard way)

- Keep the subagent limits in Models → Limits. Six strong-model readers at once drained the usage limit and five died with their output lost.
- The main session can read a whole source itself, slice by slice.
- **!IMPORTANT!** The session scratchpad and agent transcripts do not survive a limit or a resume. Anything worth keeping goes into `kamma/audit/` immediately!
- Keep a short state note (done / not done) in `kamma/audit/scratch/STATE.md` and update it after each slice, so a restart knows where to resume.
- When a limit warning appears: stop, save, update the state note.

## Models

At the start of a run, compare the session's model with the default for the mode (table below). If it differs, say so in one line and ask whether to switch or go on.

| Mode | Model of the session |
| --- | --- |
| Apply one unit, Apply bulk | Sonnet. A grammar question it cannot settle from DPD goes to the owner, or to Opus as `kamma/edits/common.md` → Model describes. |
| Audit one unit | Opus. It reads and judges the unit itself. |
| Audit all | Opus as the lead, best at max effort, which the owner sets for the session. |

Who does what in an audit:

- **Lead (Opus):** the only one that writes unit files and the index and talks to the owner. In "Audit one unit" it reads every file and judges itself. In "Audit all" it hands out the units and checks the results.
- **Sonnet subagent (medium effort):** mechanical scripts and sorting their output, DPD lookups for a given list, link checks, finding old quotes again, `verify_rows.py`, checking a written rule over all files, the project's own checks.
- **Opus subagent (medium effort), only in "Audit all":** audits one unit. It gets the unit's files, its decisions, its open rows, the results of the Sonnet jobs, the row format and → English rows (category D). It judges and writes rows.

Limits:

- **Effort: medium for every subagent, no matter what the session runs on.** Use only the agent types `audit-reader` (Opus) and `audit-checker` (Sonnet), and also pass `effort: medium` in every call. Never use `fork`: it ignores the setting and runs at the session's effort. Never leave the effort out. If medium cannot be set, start no subagent and tell the owner.
- At one time: at most 2 Opus and 5 Sonnet subagents. Only the lead starts subagents. At a limit warning, start no new one.
- Every job is complete in itself: files, exact question, form of the answer. No subagent edits the source, the unit file, the decisions or the index. A Sonnet subagent writes its results (in "Apply bulk" its verdicts, with the exact new lines) to a file in `kamma/audit/scratch/` that the job names, and returns only counts and problems. An Opus subagent gets a part of the unit per job, in the order the local guide gives. It creates `kamma/audit/scratch/<unit>.md` before it reads, saves after each file, and returns a short report; the lead checks that the file is there and grows.
- A subagent's result is a hint. In "Audit one unit" the lead looks at the source before it becomes a row. In "Audit all" the lead checks every A, B, C and D row (nobody checks D rows after the lead) and a sample of the others; for each A, B and C row it runs `dpd_lookup.py <word> --sentence "<sentence>"` itself, because DPD may quote the sentence. It compares all rows with the decisions, and only then updates the unit file.

## Modes

**Start of a run.** Ask which mode (audit one unit, audit all, apply one unit, apply bulk) and which unit, unless the request says so. Run `uv run python kamma/edits/scripts/decisions.py status`; if it prints a line, tell the owner (`kamma/edits/common.md` → Maintenance) and go on.

The local guide says what a unit is, and where its files, unit file, index and decisions file are. The audit modes are read-only (Scope and ground rules). The apply modes change the source only through the local edit guide, after the owner's approval.

A **clear decision** is one that is recorded in the decisions file.

### Audit one unit

1. Read the unit's decisions and its open rows.
2. Read the git diff of the unit's files since its last audit. The owner's direct edits there count as decisions; ask if one looks like a slip. At the first audit of a unit there is no such diff: skip this step, and take over the rows of old audits as the local guide says.
3. Run the scripts, read all files of the unit and check them against the rules, as in Process.
4. Update the unit file: confirm, correct or delete old rows. An older D row with a number is decided again: yes (`—`) or deleted (→ English rows). Numbers never change; new rows continue from `Next free number` (without it, from the highest number in the file).
5. A clearly refused point returns only with new evidence, and the row names the old decision.
6. Write the date, model and commit of the audit in the index.
7. Go through → End of a run.

### Audit all

**Reminder first (owner rule).** Before step 1, read `kamma/edits/improvements.md`. If it has open points, tell the owner each of them in one line, say which ones should be done before this run, and ask: do one first, or go on? Start no script and no subagent before the answer.

1. Run the mechanical checks once for all folders.
2. Take the units in order of their last audit, oldest first; with the same date, in the order of the units. For each, have the Sonnet jobs done first, then give the unit to an Opus subagent. While two units are read, the Sonnet jobs for the next ones can run.
3. Check the rows as in Models, then finish the unit with steps 4 to 6 of "Audit one unit".
4. After the first unit, stop. Tell the owner how many subagents ran, with model and effort, and ask them to look at their usage. Go on only after a yes.
5. The index line shows that a unit is done; `STATE.md` in `scratch/` shows which are under way. The next session goes on with the next oldest, and first uses any finished scratch file. A scratch file older than the last audit of its unit in the index is out of date: ignore it, also in "Audit one unit".
6. At the end, list in the index the new questions that concern many units.
7. Go through → End of a run.

### Apply one unit

1. Look in the `spec.md` files under `kamma/threads/` whether another open thread is changing this unit. If so, stop, name the thread and ask the owner. Then run `verify_rows.py` on the unit file; delete rows that are already fixed.
2. Compare each row with the clear decisions.
3. Ask first the index questions that touch this unit. Each answer that changes this unit joins the sure rows, so it is applied in the same run.
4. Do the second check (→ Sure row). Rows of the unit that touch the same source line are read together and must not ask for different things; the one that follows a recorded decision wins, and the other is corrected or deleted. Show the sure rows as one list for one answer, without those that need no approval (→ English fixes; Sure E, F and G rows).
5. Show the rest one by one: current text, new text, reason, DPD, recommendation. Answers: yes, no, other wording, later. The same change in many places is one question.
6. Write each answer to the decisions file at once, if it is of a kind that is recorded. "Later" leaves the row open. The one answer to the list of step 4 is not recorded (→ Apply bulk, step 6).
7. Apply: read the local edit guide and `kamma/edits/common.md`, do the Start of session, then Steps 1 to 8, with one history file for the unit, database and other synced files included. The answers of steps 4 and 5 are the approval of Step 3. The owner's approval of a change covers the database write of the same text (`kamma/edits/common.md` → Owner gate): do not ask again; back up first and show what was written.
8. Delete applied and refused rows. Check the other open rows on the same sentences: correct a row whose current text has changed. Take the numbers of the deleted rows out of the notes in the decisions file (`kamma/edits/common.md` → Record of decisions): `uv run python kamma/edits/scripts/decisions.py check` names them, and must exit 0. Write the date in the index; draft the commit message.
9. Go through → End of a run.

### Apply bulk

For all units, or those the owner names.

1. Collect the sure rows; leave out units that another open thread is changing.
2. Compare each with the clear decisions, then check it again in the source and in DPD. Rows on the same source line: as in "Apply one unit", step 4. A row that fails stays in its unit file with a lower confidence.
3. Save one list to `kamma/audit/scratch/bulk/list_<date>.md`, by unit, with A, B and C rows marked and the database dry runs. In the chat, give the path, the counts and the A, B and C rows.
4. The owner answers once: "all", or "all except …".
5. Apply unit by unit, then finish each as in steps 7 and 8 of "Apply one unit".
6. **Nothing from the list goes to the decisions file (owner rule).** One answer for a whole list is trust, not a decision: the owner has not read the rows one by one, and looks for mistakes in the git diff. So a later audit may question any of these places again. Recorded are only a row that the owner names in the answer (refused, or with other wording) and a general principle discussed with the owner, which is one point even if it changes many places.
7. Go through → End of a run.

### End of a run

Every run ends here, in all modes, also when it stops early. The owner must not have to ask for any of it (owner rule).

Before the final report:

1. Save what is only in the chat: verdicts, answers of the owner, leftovers. What is needed later goes into a tracked file (unit file, index, decisions file, improvements); `STATE.md` is in `scratch/`, which git ignores, and holds only the state of the run.
2. Write each open question in the index, or in its H row if it concerns one unit, with a recommendation and when it must be answered: now, or before which step.
3. If a file was moved or renamed, search the repo and its sibling for the old path and correct the living documents (guides, `AGENTS.md`, `kamma/tech.md`, open threads), not archives and histories.
4. Correct the lines of the guides and the index that this run made out of date.
5. Add the improvements of this run to `kamma/edits/improvements.md` (→ Improvements).

The final report ends with these lines. All of them always stand there, with "none" where there is nothing:

- **Questions:** each with its recommendation, and answer now or later.
- **Not checked:** what the run did not look at.
- **Not in git:** the files that stay only on this computer, and whether they matter.
- **To commit:** the files and a draft message, for each repo.
- **Improvements:** the new ones in one line each, and the number of open points.
- **Safe to close:** yes, or no and what is missing.
- **Next step:** the exact words that start the next session.

### Sure row

A row is sure when its confidence is 8, 9 or 10, and still so after the second check, which looks at the source, DPD and the decisions again and also opens every place the row cites as a precedent ("same treatment as class N"); it has one exact new text, with no "or", "verify" or "owner decision"; nothing in it goes against a clear decision; and no content of the source is lost.

A D row (English) has no confidence: it is sure, or it is deleted (→ English rows). This also holds for the second check, and for older D rows with a number. Which sure rows are applied without asking: → English fixes; Sure E, F and G rows.

## Improvements

`kamma/edits/improvements.md` lists improvements to this skill that are not for now: one line each with date, repo, what, where. Before "Audit all", name the open points one by one (→ Audit all, Reminder first); in the other modes give only their number. Add new ones at the end of a run (→ End of a run). A point is worked on only when the owner says so, and its line is removed when it is done or dropped. The file also holds the points of the edit skill. A run is never stopped to do an improvement.

## Row format

Slice files (working format):

`| Cat | Location | Current | Problem | Suggested | Conf. |`

Final file, one per source: one table per category, `| Location | Current | Problem | Suggested | Conf. |`.

Unit file: `| No. | Location | Current | Problem | Suggested | Conf. |`, where `No.` is unit, row number and category (`17-03 F`, `per-03-01 F`). Tables in the order the local guide gives; the last one is "One change in many lines". Inside a table, rows are sorted by line. Location is relative to the source root that the local guide names (courses: `docs/`, so `ipc_key/16_class.md:103`). A number never changes: when a row is applied and deleted the others keep theirs, and a new row takes the next free number. When the row with the highest number is deleted, write `Next free number: NN-XX` above the first table, so that the number is not used again.

- **Location:** path relative to the source root plus line number(s), e.g. `class_17/5_cons_3.md:15`. For a single data file, the file name plus line (`patimokkha_word_by_word.tsv:5827`). For a second file in the same row, give its line number too, otherwise the excerpt check cannot confirm it.
- **Current:** verbatim from the source, in backticks, so it can be grep-checked. Never paraphrase inside backticks. Use `…` to skip text. A table pipe is written `¦` in slice files and converted to `\|` by the merge.
- **Suggested:** the exact replacement text or value, so the owner can accept it without further research. Pointing at a problem is not enough: a finding without a concrete suggestion (`(?)`, "check this", "unclear") cannot be approved or applied. Use `DPD lookup` / `verify` / `owner decision` only when the fix really cannot be known from the sources, and say what must be looked up or decided. If no clear suggestion can be made, put the row under category H, not A–F.
- **Conf.:** 1–10. Below 8 means "check before changing". Category D rows have no confidence: write `—` (→ English rows).
- **Resolved findings are deleted, not marked.** A row that is fixed leaves the file, so the audit lists only what is still open. Keep a resolution note inside the row only while part of the finding is open (`Done <date> …; left: …`), and delete the row once nothing is left. Correct counts and references to a deleted row.
- **One cell, one row.** No two findings may edit the same cell of the source: after the first edit the second no longer finds its `Current`. Look for such pairs before you hand over the audit, and merge them or delete one. `verify_rows.py` lists the pairs whose quotes overlap on a cited line of a Markdown source (`SAME CELL`). Look by hand for the others: quotes of different words in one cell, rows that cite no line or a neighbouring line, and a TSV.

## Categories

| Cat | What goes in |
| --- | --- |
| A | Pāli and grammar content errors: wrong form, wrong root, wrong rule, misspelt term |
| B | Tables, paradigms and lists that disagree with each other or with themselves |
| C | Translation and gloss problems |
| D | English typos, punctuation, capitals, spelling, grammar and syntax; only sure fixes that leave the meaning as it is (→ English rows) |
| E | Markdown defects that change rendering: misplaced `*`, split or misplaced bold, header rows, list numbering |
| F | Convention drift: same thing written two ways |
| G | Links |
| H | Data to re-verify: doubtful forms, sutta references, sutta numbers, counts |
| I | Any further details, particularly concerning material under review. |

## English rows (category D)

Nobody may look at a D row after the audit, so the auditor decides: yes or no, never a number.

1. **Is it English?** It is not, and gets its own category with a confidence, if it
   - changes the meaning of a translation, or drops one of two versions (`things/qualities`): C
   - changes the meaning of a gloss, or adds or drops one of its meanings: C
   - touches Pāḷi, also punctuation in a Pāḷi sentence or in a Pāḷi cell, a grammar tag or a root: A, B, F or H

   Everything else inside an English gloss is English, grammar too: punctuation, capitals, spelling, a missing article (`in deer park` → `in the deer park`), a wrong verb ending (`heap up` → `heaps up`), a wrong preposition (`with produced by solitude` → `produced by solitude`).
2. **Are you sure?** Yes: the fix is right, it is an improvement, and it does not go against the decisions file. Write the row with `—`. No, or only a matter of taste: no row, no note, no question.
3. **Is it exact?** `Suggested` holds one exact text for every place in `Location`, in the same order as `Current`: no "or", "verify", "owner decision", and no description such as "Semicolons" or "Full stop at the end of both". If only some places are sure, list only those.

## English fixes need no approval (owner rule)

This rule is the same for both skills, audit and edit. The owner does not review English fixes (category D), so nobody checks them after the model. What counts as English and when a fix is sure: → English rows (category D), items 1 and 2.

- **Apply:** look at the source again and decide yes or no. Yes: apply it without asking, in the text and in the database (back up first). No: leave the text as it is.
- **Audit:** this also holds for an older D row with a confidence number (ignore the number). No: delete the row.
- **Edit:** the same holds for stray words on a card, and for bringing the translation on a card in line with the text. Ask when a whole translation would be added or dropped.
- **Tell the owner** only how many were applied. An English fix does not go to the decisions file, also when the owner approved it in a list, because it was not discussed in detail. Only an English wording that the owner discussed on its own is recorded (`kamma/edits/common.md` → Record of decisions).

## Sure E, F and G rows need no approval (owner rule)

Markdown (E), one form in all places (F) and links (G): a sure row (→ Sure row) that passes the second check is applied without asking, with its rows in the database and in other synced data (back up first). Before the commit, list these rows for the owner in `kamma/audit/scratch/bulk/list_<date>.md` and give the path. The owner accepts that a few may be wrong and looks for them in the git diff.

- Sure rows of A, B, C, H and I: one list, one answer, as in Apply bulk.

## What to look for

Content:
- Glosses swapped between columns, or one word glossed differently in different places (`āsava`, `hirottappa`, `buddha`).
- The same root spelt two ways (`√khan`/`√khaṇ`, `√dhu`/`√dhū`). See DPD roots for refferences.
- `pati` in the analysis column, `paṭi` in the result.
- An example that does not illustrate its own heading or rule.
- Summary or reference tables that do not match the lesson tables they summarise.
- Paradigm cells: masculine vs neuter columns listing different sets, same forms in different order, missing rows.
- Quoted verses: check spelling against the known text, and that the reference label matches the link anchor.
- Statements with numbers ("three types", "9 kinds", "20 prefixes"): count the items that follow.

Format:
- Italic or bold closing on the wrong side of a bracket: `(*term)*`.
- Bold that cuts a consonant cluster (`phuṭ**ṭha**`), covers a neighbouring letter, or spans a ` / ` line break, a quote mark or a full stop.
- A table whose first data row is the header row; header labels not above their columns.
- Numbered lists: `1.` after a blank line continues the previous list; `1,1,1,2,3` renders flat.
- Curly apostrophes and quotation marks (all are straight: `common.md` → Rules); `ṁ` among `ṃ`; `-` vs `–`; `...` vs `…`.
- Abbreviation drift: `m.`/`masc.`, `s`/`sg`, `ger.`/`abs.`, `inst`/`instr`.
- Heading drift: case, hyphens, the same level used for different things, a page whose H1 is its first sub-item.
- Lower-case sentence starts and missing full stops in prose lines.
- Hard-wrapped paragraphs.

## Scripts

All in `kamma/audit/scripts/`, with no project paths inside. Run them from the root of the project being audited (`uv run python kamma/audit/scripts/<script> …`).

- `dpd_lookup.py <lemma> … [--sentence "<pāli>"]` (in `kamma/edits/scripts/`, not here): DPD headword lookup; `--sentence` marks headwords whose DPD example quotes the sentence (see step 2). DB path from `$DPD_DB`.
- `mech_checks.py <folder> [--links-out <file>] [--folder-footnotes]`: the mechanical checks in step 1, over every `.md` file in the folder.
- `verify_rows.py <source root> <audit file> …`: step 5. `<source root>` is the folder the Location paths are relative to. Takes slice files and unit files (6 columns) or a final file per source (5 columns). Pulls the backtick excerpts from `Current`, splits them on `…`, normalises spaces around pipes, and searches the cited file near the cited lines. A `.tsv` is read as a table, and the number of a footnote mark is ignored. Every number in `Location` that is not part of a file name counts as a cited line. Reports `NOT FOUND`, `WRONG LINE` and `NO SOURCE` (the `Location` names no existing file), and exits 1 on any of them. Also lists pairs of rows whose quotes overlap (`SAME CELL`, → Row format), which do not count as a failure.
- `merge_audit.py <merge.toml>`: step 6, only for one file per source. Reads the slice files, groups rows by category, builds the summary table (count per category per slice, and count with confidence ≥ 8), and writes the final file around the hand-written parts. Rows with a wrong column count or an unknown category are listed as skipped. The config sits in `scratch/`; its paths are relative to its own folder:

  ```toml
  out = "../ipc-key-audit.md"        # final file
  head = "head.md"                   # optional: title, method, limits
  mid = "mid.md"                     # optional: goes after the summary (confidence, owner decisions)
  tail = "mechdetail.md"             # optional: goes last
  tail_title = "Mechanical detail"   # optional heading for the tail
  slices = [["16", "c16.md"], ["17–18", "c17-18.md"]]   # [summary column label, slice file], in order
  ```

  An optional `[titles]` table (`A = "A. …"`) replaces the default categories.

The checks of one project only are in its local guide.
