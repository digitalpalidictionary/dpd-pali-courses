# Material audit guide

Rules for auditing a folder of source material: usually a folder under `docs/`, sometimes a data file (e.g. a TSV). "Source" below means that folder or file; `<name>` is a short name for it (`ipc`, `ipc-key`, `pat`, `sutta`).

This guide and `kamma/audit/scripts/` are shared by several projects. They live in `dpd-pali-courses`; other projects hold symlinks to them. Run every command from the root of the project being audited: the scripts take all paths as arguments and never look at their own location.

## Scope and ground rules

- The audit is read-only. Never edit the source. The output is a findings list.
- Output, one of two layouts:
  - **One file per class**, for the courses in `dpd-pali-courses`: `kamma/audit/classes/class_NN.md` holds everything for that class (lesson pages, key, exercise), so the owner can read, approve and apply one class before the next. `kamma/audit/classes/index.md` holds what concerns many classes: how to use the files, decisions for the owner, last audit and last applied per class, what was not checked.
  - **One file per source**, for all other sources: `kamma/audit/<name>-audit.md`, or `kamma/audit/<name>-audit/<name>-audit.md` where the project keeps one folder per audit.
- An audit that is replaced by a new one goes to `kamma/archive/audit/`. Its open rows go into the new files first, with `Suggested` word for word (it may hold the owner's decisions); prove by script that none is lost.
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

   Add the project's own checks where they exist (see Scripts → Project-specific checks).
2. **Line-by-line read, one slice at a time.** A slice is one or two files, about 500–1 000 lines. Print the files with line numbers and blank lines dropped (`grep -n "" file | grep -v "^[0-9]*:$"`).
   - **Check every suspicious Pāli form, grammar tag, root, compound type or gloss in DPD before writing it down.** Do not rely on memory. Run `uv run python kamma/edits/scripts/dpd_lookup.py <lemma> …` (read-only; needs a local `dpd.db`, path from `$DPD_DB`, default `/Users/deva/Documents/dpd-db/dpd.db`). It prints pos, grammar, root, compound type, construction and meaning per headword. Drop the finding if DPD agrees with the text; lower the confidence or put `DPD lookup` in `Suggested` if DPD is silent or ambiguous. **DPD example (owner rule):** see `kamma/edits/common.md` → Rules. Check with `uv run python kamma/edits/scripts/dpd_lookup.py <word> --sentence "<text sentence>"`: matching headwords are prefixed `EXAMPLE`. Root meanings (`root_meaning`) come from `dpd_lookup.py --root <root>`; a root gloss in the course must equal it (`kamma/edits/common.md` → Rules, Root meanings). The inflected forms of each entry are in the table `dpd_headwords`, column `inflections` and `inflections_html`.
3. **Save after every slice.** Write that slice's findings to its own file in `kamma/audit/scratch/` before reading the next slice.
4. **Verify the excerpts by script** once all slices are in: `uv run python kamma/audit/scripts/verify_rows.py <source root> kamma/audit/scratch/<slice files>`. Every backtick excerpt in `Current` must be found in the cited file within 2 lines of the cited line. Fix the rows that fail.
5. **Merge by script** into the final file: `uv run python kamma/audit/scripts/merge_audit.py kamma/audit/scratch/merge.toml`. It groups by category, keeps slice order and computes the summary table. Do not merge by hand. Then run step 4 once more on the final file.
   - One file per class: `merge_audit.py` does not build this layout. If a class has no file yet, keep one slice file per class and merge with a small script in `scratch/`; if it has one, edit it directly (→ Modes). Merge only once: after the owner has applied rows, a new merge would bring them back and change the numbers.
6. **Clean up `scratch/`** after the final file is generated and checked by you: delete only the slice and job files of this run, never `STATE.md`, a backup, or a file of another run.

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
- **Sonnet subagent (medium effort):** mechanical scripts and sorting their output, DPD lookups for a given list, link checks, finding old quotes again, comparing key and exercise, `verify_rows.py`, checking a written rule over all files.
- **Opus subagent (medium effort), only in "Audit all":** audits one unit. It gets the unit's files, its decisions, its open rows, the results of the Sonnet jobs, the row format and → English rows (category D). It judges and writes rows.

Limits:

- **Effort: medium for every subagent, no matter what the session runs on.** Use only the agent types `audit-reader` (Opus) and `audit-checker` (Sonnet), and also pass `effort: medium` in every call. Never use `fork`: it ignores the setting and runs at the session's effort. Never leave the effort out. If medium cannot be set, start no subagent and tell the owner.
- At one time: at most 2 Opus and 5 Sonnet subagents. Only the lead starts subagents. At a limit warning, start no new one.
- Every job is complete in itself: files, exact question, form of the answer. No subagent edits the source, the unit file, the decisions or the index. A Sonnet subagent writes its results (in "Apply bulk" its verdicts, with the exact new lines) to a file in `kamma/audit/scratch/` that the job names, and returns only counts and problems. An Opus subagent gets a part of the unit per job: first the lesson pages, then key and exercise. It creates `kamma/audit/scratch/<unit>.md` before it reads, saves after each file, and returns a short report; the lead checks that the file is there and grows.
- A subagent's result is a hint. In "Audit one unit" the lead looks at the source before it becomes a row. In "Audit all" the lead checks every A, B, C and D row (nobody checks D rows after the lead) and a sample of the others; for each A, B and C row it runs `dpd_lookup.py <word> --sentence "<sentence>"` itself, because DPD may quote the sentence. It compares all rows with the decisions, and only then updates the unit file.

## Modes

The local guide says what a unit is, and where its files, unit file, index and decisions file are. The audit modes are read-only (Scope and ground rules). The apply modes change the source only through the local edit guide, after the owner's approval.

A **clear decision** is one that is recorded in the decisions file.

### Audit one unit

1. Read the unit's decisions and its open rows.
2. Read the git diff of the unit's files since its last audit. The owner's direct edits there count as decisions; ask if one looks like a slip.
3. Run the scripts and read all files of the unit, as in Process.
4. Update the unit file: confirm, correct or delete old rows. An older D row with a number is decided again: yes (`—`) or deleted (→ English rows). Numbers never change; new rows continue from `Next free number` (without it, from the highest number in the file).
5. A clearly refused point returns only with new evidence, and the row names the old decision.
6. Write the date, model and commit of the audit in the index.

### Audit all

**Reminder first (owner rule).** Before step 1, read `kamma/edits/improvements.md`. If it has open points, tell the owner each of them in one line, say which ones should be done before this run, and ask: do one first, or go on? Start no script and no subagent before the answer.

1. Run the mechanical checks once for all folders.
2. Take the units in order of their last audit, oldest first; with the same date, in the order of the units. For each, have the Sonnet jobs done first, then give the unit to an Opus subagent. While two units are read, the Sonnet jobs for the next ones can run.
3. Check the rows as in Models, then finish the unit with steps 4 to 6 of "Audit one unit".
4. After the first unit, stop. Tell the owner how many subagents ran, with model and effort, and ask them to look at their usage. Go on only after a yes.
5. The index line shows that a unit is done; `STATE.md` in `scratch/` shows which are under way. The next session goes on with the next oldest, and first uses any finished scratch file. A scratch file older than the last audit of its unit in the index is out of date: ignore it, also in "Audit one unit".
6. At the end, list in the index the new questions that concern many units.

### Apply one unit

1. Look in the `spec.md` files under `kamma/threads/` whether another open thread is changing this unit. If so, stop, name the thread and ask the owner. Then run `verify_rows.py` on the unit file; delete rows that are already fixed.
2. Compare each row with the clear decisions.
3. Ask first the index questions that touch this unit. Each answer that changes this unit joins the sure rows, so it is applied in the same run.
4. Do the second check (→ Sure row). Rows of the unit that touch the same source line are read together and must not ask for different things; the one that follows a recorded decision wins, and the other is corrected or deleted. Show the sure rows as one list for one answer, without those that the local guide applies without asking.
5. Show the rest one by one: current text, new text, reason, DPD, recommendation. Answers: yes, no, other wording, later. The same change in many places is one question.
6. Write each answer to the decisions file at once, if it is of a kind that is recorded. "Later" leaves the row open. The one answer to the list of step 4 is not recorded (→ Apply bulk, step 6).
7. Apply: read the local edit guide and `kamma/edits/common.md`, do the Start of session, then Steps 1 to 8, with one history file for the unit, database and other synced files included. The answers of steps 4 and 5 are the approval of Step 3. The owner's approval of a change covers the database write of the same text (`kamma/edits/common.md` → Owner gate): do not ask again; back up first and show what was written.
8. Delete applied and refused rows. Check the other open rows on the same sentences: correct a row whose current text has changed. Take the note "(open audit row until applied)" out of the decisions that are now applied; `uv run python kamma/edits/scripts/decisions.py check` must exit 0. Write the date in the index; draft the commit message.

### Apply bulk

For all units, or those the owner names.

1. Collect the sure rows; leave out units that another open thread is changing.
2. Compare each with the clear decisions, then check it again in the source and in DPD. Rows on the same source line: as in "Apply one unit", step 4. A row that fails stays in its unit file with a lower confidence.
3. Save one list to `kamma/audit/scratch/bulk/list_<date>.md`, by unit, with A, B and C rows marked and the database dry runs. In the chat, give the path, the counts and the A, B and C rows.
4. The owner answers once: "all", or "all except …".
5. Apply unit by unit, then finish each as in steps 7 and 8 of "Apply one unit".
6. **Nothing from the list goes to the decisions file (owner rule).** One answer for a whole list is trust, not a decision: the owner has not read the rows one by one, and looks for mistakes in the git diff. So a later audit may question any of these places again. Recorded are only a row that the owner names in the answer (refused, or with other wording) and a general principle discussed with the owner, which is one point even if it changes many places.

### Sure row

A row is sure when its confidence is 8, 9 or 10, and still so after the second check, which looks at the source, DPD and the decisions again and also opens every place the row cites as a precedent ("same treatment as class N"); it has one exact new text, with no "or", "verify" or "owner decision"; nothing in it goes against a clear decision; and no content of the source is lost.

A D row (English) has no confidence: it is sure, or it is deleted (→ English rows). This also holds for the second check, and for older D rows with a number. Whether the owner is asked about D rows, or about sure rows of other categories, stands in the local guide.

## Improvements

`kamma/edits/improvements.md` lists improvements to this skill that are not for now: one line each with date, repo, what, where. Before "Audit all", name the open points one by one (→ Audit all, Reminder first); in the other modes give only their number. Add new ones at the end of a run. A point is worked on only when the owner says so, and its line is removed when it is done or dropped. The file also holds the points of the edit skill. A run is never stopped to do an improvement.

## Row format

Slice files (working format):

`| Cat | Location | Current | Problem | Suggested | Conf. |`

Final file, one per source: one table per category, `| Location | Current | Problem | Suggested | Conf. |`.

Class file: `| No. | Location | Current | Problem | Suggested | Conf. |`, where `No.` is class, row number and category (`16-03 F`). Tables in this order: lesson pages; key (and the same sentence in the exercise); exercise only; one change in many lines. Inside a table, rows are sorted by line. Location is relative to `docs/` (`ipc_key/16_class.md:103`). A number never changes: when a row is applied and deleted the others keep theirs, and a new row takes the next free number. When the row with the highest number is deleted, write `Next free number: NN-XX` above the first table, so that the number is not used again.

- **Location:** path relative to the source root plus line number(s), e.g. `class_17/5_cons_3.md:15`. For a single data file, the file name plus line (`patimokkha_word_by_word.tsv:5827`). For a second file in the same row, give its line number too, otherwise the excerpt check cannot confirm it.
- **Current:** verbatim from the source, in backticks, so it can be grep-checked. Never paraphrase inside backticks. Use `…` to skip text. A table pipe is written `¦` in slice files and converted to `\|` by the merge.
- **Suggested:** the exact replacement text or value, so the owner can accept it without further research. Pointing at a problem is not enough: a finding without a concrete suggestion (`(?)`, "check this", "unclear") cannot be approved or applied. Use `DPD lookup` / `verify` / `owner decision` only when the fix really cannot be known from the sources, and say what must be looked up or decided. If no clear suggestion can be made, put the row under category H, not A–F.
- **Conf.:** 1–10. Below 8 means "check before changing". Category D rows have no confidence: write `—` (→ English rows).
- **Resolved findings are deleted, not marked.** A row that is fixed leaves the file, so the audit lists only what is still open. Keep a resolution note inside the row only while part of the finding is open (`Done <date> …; left: …`), and delete the row once nothing is left.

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
- Straight apostrophes and quotes among curly ones; `ṁ` among `ṃ`; `-` vs `–`; `...` vs `…`.
- Abbreviation drift: `m.`/`masc.`, `s`/`sg`, `ger.`/`abs.`, `inst`/`instr`.
- Heading drift: case, hyphens, the same level used for different things, a page whose H1 is its first sub-item.
- Lower-case sentence starts and missing full stops in prose lines.
- Hard-wrapped paragraphs.

## Recurring owner decisions (do not decide these in the audit)

- Raw HTML used for layout (a line-break tag in a table cell, `{: .align-right }`) against the project's plain-Markdown rule: settled for the six English course folders — a stacked cell uses ` / `, an attribution starts with `— ` (`kamma/tech.md` → Clean markup conventions) — and still open in sources that have not been converted.

## Scripts

All in `kamma/audit/scripts/`, with no project paths inside. Run them from the root of the project being audited (`uv run python kamma/audit/scripts/<script> …`).

- `dpd_lookup.py <lemma> … [--sentence "<pāli>"]` (in `kamma/edits/scripts/`, not here): DPD headword lookup; `--sentence` marks headwords whose DPD example quotes the sentence (see step 2). DB path from `$DPD_DB`.
- `mech_checks.py <folder> [--links-out <file>] [--folder-footnotes]`: the mechanical checks in step 1, over every `.md` file in the folder.
- `key_vs_ex.py <key folder> <exercise folder> [--glob "*_class.md"]`: compares the numbered sentences of a key with the same-named exercise files. Only for sources that have a key and an exercise folder.
- `verify_rows.py <source root> <audit file> …`: step 4. `<source root>` is the folder the Location paths are relative to. Takes slice files and class files (6 columns) or a final file per source (5 columns). Pulls the backtick excerpts from `Current`, splits them on `…`, normalises spaces around pipes, and searches the cited file near the cited lines. Every number in `Location` that is not part of a file name counts as a cited line. Reports `NOT FOUND` and `WRONG LINE`, and the number of rows whose `Location` names no existing file; exits 1 on any failure.
- `merge_audit.py <merge.toml>`: step 5, only for one file per source. Reads the slice files, groups rows by category, builds the summary table (count per category per slice, and count with confidence ≥ 8), and writes the final file around the hand-written parts. Rows with a wrong column count or an unknown category are listed as skipped. The config sits in `scratch/`; its paths are relative to its own folder:

  ```toml
  out = "../ipc-key-audit.md"        # final file
  head = "head.md"                   # optional: title, method, limits
  mid = "mid.md"                     # optional: goes after the summary (confidence, owner decisions)
  tail = "mechdetail.md"             # optional: goes last
  tail_title = "Mechanical detail"   # optional heading for the tail
  slices = [["16", "c16.md"], ["17–18", "c17-18.md"]]   # [summary column label, slice file], in order
  ```

  An optional `[titles]` table (`A = "A. …"`) replaces the default categories.

### Project-specific checks

These stay in their own project and are not shared:

- `dpd-pali-courses`: sutta links, `uv run python scripts/check_sutta_links.py docs/<course>`; for keys, the advisory report from `uv run python kamma/edits/scripts/verify_key.py --course <course> --dpd --report <path>` (IMPOSSIBLE, NOT-FOUND, ROOT-MISMATCH rows).
