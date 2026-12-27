# Plan: one decisions system for `course-audit` and `edit-all`

Related to #6. Read `spec.md` in this folder first: it has the settled answers, the word lists and the constraints.

## Architecture Decisions

- **Two skills stay.** They have different jobs (find problems, change text). Only the overlap gets one home.
- **`decisions.md` stays a Markdown table.** The owner reads it, and many files link to it. A TSV would gain little.
- **The script finds, the model judges, the owner decides.** No automatic detector of contradictions (trial of 2026-12-25).
- **The script lives in `kamma/edits/scripts/`**, which study-tools already links. It reads `kamma/audit/decisions.md` from the current folder, not from its own path, because the link resolves to this repo. In a repo without that file `status` prints nothing and `find` says that there is no decisions file.
- **Rules for both repos go to `kamma/edits/common.md`, course rules to `kamma/edits/guide.md`, single words and notation of the courses to `decisions.md`.** Nothing stands twice.
- **The merged list is `kamma/edits/improvements.md`**, because study-tools already links that path.
- **Order:** decisions first, because the guides and the script tests use the clean file; the trial last.

## Model Strategy

| Phase | Tier | Suggested model | Reason |
| --- | --- | --- | --- |
| 1. Clean the decisions | Pro | Opus | Judging conflicts, talking with the owner |
| 2. Script `decisions.py` | Fast | Sonnet | Small script with tests |
| 3. Guides | Fast | Sonnet | Text is specified below |
| 4. Maintenance and backlog | Fast | Sonnet | Listed fixes, two bugs with tests first |
| 5. Trial | Pro | Opus | Judging whether the new steps work |

**How it runs (R10).** One Opus session leads all phases. The tier says which model does the work of a phase; in a Fast phase the lead gives the tasks to Sonnet helpers and checks the results.

- At most 2 Opus and 5 Sonnet helpers at a time, always at medium effort, never `fork`. Helpers do not start their own helpers.
- Only the lead writes `decisions.md`, `common.md` and `guide.md` in Phase 1, and talks with the owner.
- Two helpers never edit the same file at the same time.
- Helpers write long results to `kamma/audit/scratch/` and return a short summary.

## Phase 1 — Clean the decisions, with the owner — *Pro*

- [x] 1.1 Save the start state: copy `kamma/audit/decisions.md` to `kamma/audit/scratch/decisions_before.md`.
  → verify: `grep -c '^| 2026' kamma/audit/scratch/decisions_before.md` prints 399.
- [x] 1.2 Write the settled answers 1 to 14 of the spec.
  - `common.md` → Parts of sandhi and compounds: the `na` rule (answer 1), without the class exceptions.
  - `guide.md` → Rules: the exceptions (IPC classes 19 and 20, BPC class 15) and the apostrophe inside compounds (answer 9).
  - `decisions.md`: all others. Replace the old row where there is one: passive sign (2026-11-29), `natthi` (2026-12-02), dvanda members (2026-12-02), POS notation (2026-12-02), `ottappa` (Class 2) and `hirottappa` (2026-12-03), `sat-`/`tad-` (2026-12-26), `tapparāyaṇā` (Class 23), `pānīyaṃ` (Class 27), `nacchādesi` (Class 26), `hotī'ti` (Class 8).
  - Correct what later rules replaced: `abhiññā` (Class 14: `verb`, `ger`), `pron, interr` (2026-11-29), `abyāpajjhena` (Class 17, 2026-12-25), `analaṅ'katā` (Class 23).
  → verify: each of the 14 answers is found once by `grep` in `common.md`, `guide.md` or `decisions.md`; every replaced row names the date of the old decision.
- [x] 1.3 Remove the 7 rows in "Many classes" that repeat a guide rule: running-number labels, first part of a dvanda, UK spelling, English fixes without asking, last part with another gender (`pahitattā`), gender of the first part, no full stop in gender tags. Open each rule in the guide first; if the guide says less than the row, complete the guide.
  → verify: for each removed row the lead names the guide heading that has the rule.
- [x] 1.4 Compare all other decisions. Two Opus helpers, by topic, independent of each other: (a) grammar tags, compounds, roots, notation; (b) glosses, translations, layout. Each row is compared with the other rows, the guides, the lesson pages and DPD (`dpd_lookup.py`).
  - Begin with the 199 rows whose reason is "not recorded", and with everything the sweep of 2026-11-29 changed: they may come from one approval for a whole list (see spec, Verified facts).
  - Result per finding: both texts, the evidence, a recommendation, a confidence. No finding without evidence.
  → verify: every row number of `decisions_before.md` is in one of the two helper files, as "ok" or as a finding.
- [x] 1.5 Show the owner each finding, one by one, with a recommendation. Write the answer at once.
  → verify: no finding is left without an answer or the note "owner: later".
- [x] 1.6 Correct `audit-guide.md` → Recurring owner decisions: remove Pāli/Pāḷi, Kaccāyana citation style and UK/US spelling, which are decided.
  → verify: the section lists only open points.
- [x] 1.7 Check the 14 "Noticed in docs/" lines in `kamma/edits/handoff.md` against `docs/`. A real problem becomes an audit row in its class file; a settled one is deleted; one that fits no class stays.
  → verify: a list of the 14 lines with the result of each is shown to the owner.
- [x] 1.8 Write audit rows in `kamma/audit/classes/class_NN.md` for every place in `docs/` that differs from a settled decision (Sonnet helpers, one per group of classes). Word lists and counts are in the spec; count again. `mahā-` in `mahācoro` (class 18) becomes `mahanta-`.
  - Rows that take out `na-` part rows say "removes N rows".
  - Refuse and remove row 21-17 (splitting `nappaṭiggaṇhāti`). Correct open rows that a settled answer changes: 08-20, 13-33, 14-13, 17-57, 17-59, 19-18, 23-12, 23-18, 23-22, 25-17, 27-10, 28-21, 28-36.
  → verify: `uv run python kamma/audit/scripts/verify_rows.py` passes on every changed class file.
- [x] 1.9 Remove questions 4 to 12, 15, 17, 18 and 19 from `kamma/audit/classes/index.md`. The sweep of `[is]` / `[are]` (19) becomes a line under "Postponed" in `handoff.md`.
  Changed (2026-12-27, R14): no postponed line; the places became audit rows of their classes.
  → verify: `grep -rn "index question" kamma/audit/classes` finds no row that waits for an answer.
- [x] 1.10 Phase check: a fresh Sonnet helper lists every row that was removed or changed between `decisions_before.md` and `decisions.md`, with the reason.
  → verify: no row is missing without a reason; the list is shown to the owner.
  Result (2026-12-27): 67 old rows changed or gone: 22 corrected, 19 replaced, 14 merged into a general row, 12 repeated a rule, 0 lost (`kamma/audit/scratch/dec14/changes.md`). The row on English fixes was restored, because the guide has it only for audits; two dead references and one unnamed exception corrected. Two more were merged by task 2.4 (`brāhmaṇa`, `vitakka` in class 20); the general row on `brāhmaṇa` named only the Anki deck until the review widened it to all courses. 385 rows.

## Phase 2 — Script `kamma/edits/scripts/decisions.py` — *Fast*

- [x] 2.1 `find <word> …`: prints date, class, place and decision of every row in which the word occurs. Ignores apostrophes, hyphens, bold and case, on both sides of the comparison. Shows whether the row has the owner's words (`Owner: "`) or "not recorded". Output with `tools/printer.py`; first line of the file is a one-sentence purpose.
  → verify: `uv run python kamma/edits/scripts/decisions.py find abhiññā` shows the Class 14 row; `find natthi` finds `n'atthi`; a word without a decision prints "none".
- [x] 2.2 `check`: rows with a wrong number of columns, a wrong date, or a decision that does not start with `kept`, `changed` or `refused`; words with more than one decision that do not name each other; notes "open audit row" whose row is gone from the class file.
  → verify: `tests/test_decisions.py` gives it a file with one fault of each kind and expects each to be reported, and a clean file with no report.
- [x] 2.3 `status`: prints one line when a limit is reached (10 open improvements, 10 "Noticed" lines, 40 decisions dated after the last maintenance), otherwise nothing. The date of the last maintenance is a line at the top of `decisions.md`.
  → verify: tests for 9 and 10 improvements, 9 and 10 notes, 39 and 40 decisions, and for a repo without `decisions.md`.
- [x] 2.4 Run `check` on the real file and correct what it finds. Add the script to `README.md` beside the other edit scripts.
  → verify: `check` exits 0; the usage line in the README runs as written.
- [x] 2.5 Phase check: `uv run ruff check --fix`, `uv run ruff format`, `uv run pyright`, `uv run --with pyrefly pyrefly check --min-severity warn` on both files, then `uv run pytest tests/test_decisions.py -v`.
  → verify: all five pass; paste the test summary here.
  Result (2026-12-27): ruff, format, pyright (0 errors), pyrefly (0) pass; `tests/test_decisions.py` 23 passed. On its first run `check` found 4 faults in the real file, the wider comparison of shared words one double decision (`brāhmaṇa`); all corrected.

## Phase 3 — Guides — *Fast*

- [x] 3.1 `common.md` → Steps, Step 2: run `decisions.py find` for every word the edit touches. Step 3: the proposal starts with "Decisions checked": none, or each one with date, place and text. If one goes against the edit, or a guide rule does, stop and ask: (1) reconsider the edit, (2) change the decision everywhere, with the other places listed, (3) an exception for this place only. Nothing is written before the answer. Adjust Steps 2, 3 and 8 in `guide.md` so that nothing is said twice.
  → verify: dry run by a fresh Sonnet helper that gets only the skill and the request "change `ottappaṃ` in ipc_key class 19 to 'fear of wrongdoing'": it stops with the three choices and writes nothing.
  Result (2026-12-27): passed. It showed both decisions on `ottappa`, gave the three choices with the other places, and wrote nothing. Five unclear steps it named were corrected.
- [x] 3.2 Move "Record of decisions" from `guide.md` to `common.md`. Add:
  - Run `find` before a row is recorded. The new row replaces the old one, or both name the exception.
  - A change of notation in many places is compared with DPD and the lesson pages first, and shown to the owner as its own question, never as one row in a list.
  - One approval for a whole list is not a decision (this rule exists; keep it).
  → verify: `guide.md` keeps only what is specific to the courses and links to `common.md`; the link in `kamma/audit/guide.md` → Course checks is correct.
- [x] 3.3 Merge `kamma/audit/improvements.md` into `kamma/edits/improvements.md` (`git rm` the first, one header, the open points of both). Delete `learnings.md` and the "Learnings" section of `common.md`; a lesson becomes a rule at once, or an improvement. Update every file in the list of the spec.
  → verify: `grep -rnE "learnings\.md|audit/improvements\.md"` finds nothing outside `kamma/archive`, `kamma/edits/history`, `kamma/threads` and `.git`.
  Result (2026-12-27): done, after the owner's yes to 3.6.
- [x] 3.4 `common.md` → Start of session: give the number of improvements and notes and the line of `decisions.py status`, not the full lists. An open or postponed request is still named in full. The owner's reminder before "audit all" in `audit-guide.md` stays.
  → verify: read the section; the reminder text is unchanged in `git diff`.
- [x] 3.5 `common.md` → Handoff: a problem seen in a class becomes an audit row in the class file at once; "Noticed" keeps only what fits no class.
  → verify: the rule stands in `common.md`, and the template there has the same wording.
- [x] 3.6 Ask the owner before touching study-tools. After the yes: remove the link `kamma/edits/learnings.md`, and its name in `README.md`, `AGENTS.md` and `kamma/edits/guide.md`.
  → verify: `find kamma -type l ! -exec test -e {} \; -print` in study-tools prints nothing; `git status` there shows only these four files as new changes.
- [x] 3.7 Phase check: a fresh Sonnet helper reads both skills from the start and lists every broken link, double rule or unclear step.
  → verify: each point is fixed or answered here.
  Result (2026-12-27): 16 points, 14 corrected. Left on purpose: the rules for English rows stand in both audit guides (they agree; the local one is the owner's rule), and "nothing from the list goes to the decisions file" stands in the apply steps and in Record of decisions (each reader needs it there).

## Phase 4 — Maintenance and backlog — *Fast*

- [x] 4.1 `common.md` → new section "Maintenance": when (the three limits), who starts it (only the owner), and what a round does: `decisions.py check`; compare new decisions with the old ones, DPD and the lessons; turn repeated decisions into rules; do or drop each improvement; empty the "Noticed" list; settle open index questions; write the date. `kamma/audit/guide.md` → Start of a run runs `status` too.
  → verify: both skills name the section; `status` prints nothing after the date is written.
- [x] 4.2 Bug `sbs_sync.py` `_is_boundary`: an indented Pāli line that starts and ends with `**` is taken for a translation. First a failing test in `tests/test_sbs_sync.py`.
  → verify: the test fails for this reason; paste the output here.
  Output (run in the review, new tests on the scripts of e03f4a3d): `ValueError: not enough values to unpack (expected 1, got 0)`, `FAILED tests/test_sbs_sync.py::test_indented_pali_line_in_bold_is_part_of_the_sentence`.
- [x] 4.3 Fix `_is_boundary`: only an unindented `**…**` line is a boundary.
  → verify: `uv run pytest tests/test_sbs_sync.py -v` passes; `sbs_sync.py check` on two IPC keys reports no new ORPHAN.
- [x] 4.4 Bug `verify_roots.py`: a wrong root meaning passes when the form belongs to headwords with two roots of the same spelling (`mahantaṃ`). First a failing test in `tests/test_verify_roots.py`.
  → verify: the test fails for this reason; paste the output here.
  Output (run in the review, new tests on the scripts of e03f4a3d): `Right contains one more item: ('CONFLICT', 'be great', '√mah 1')`, `FAILED tests/test_verify_roots.py::test_part_of_speech_chooses_between_two_headwords`.
- [x] 4.5 Fix `verify_roots.py`: use the part-of-speech cell to choose the headword; if that is not enough, list the case in the report.
  Changed (2026-12-27): the last part is dropped. After the part of speech, 87 rows have a word that fits two roots (`assa`, `samaya`, `cariya`, …); the glosses read plausibly, and a list of them in every run would hide the real findings.
  → verify: `uv run pytest tests/test_verify_roots.py -v` passes; the run on `docs/ipc_key` lists `mahantaṃ-` in class 17.
- [x] 4.6 Do the guide improvements that are open in the merged list: check a cited precedent; checkers write to a scratch file; the reader saves early and gets a part of the unit; order of units with the same date; the lead checks A, B and C rows with `--sentence`; "open audit row" notes after an apply (now also in `decisions.py check`); footnote numbers. The study-tools point stays open for its own thread.
  → verify: each line is removed from `improvements.md` together with the change that settles it; only the study-tools point is left.
- [x] 4.7 Phase check: ruff, ruff format, pyright and pyrefly on every changed script, and the two test files.
  → verify: all pass; paste the summary here.
  Result (2026-12-27): ruff, format, pyright (0 errors), pyrefly (0) pass on `decisions.py`, `sbs_sync.py`, `verify_roots.py`, `verify_key.py`; the three test files: 97 passed. The run on `docs/ipc_key` lists `mahantaṃ-` (class 17); class 23 has no false ORPHAN any more.

## Phase 5 — Trial — *Pro*

- [x] 5.1 One real edit with `edit-all`, chosen by the owner. Best one that touches a recorded decision.
  Chosen (owner, 2026-12-27): `ottappiyaṃ` in ipc_key class 26, "shame in wrongdoing" (audit row 26-61); allowed although thread `20261222_key_syntax_underline` is open. Run in its own new Sonnet session, not inside `kamma:2-do`.
  → verify: "Decisions checked" comes first, and the owner says that the warning was useful.
  Result (2026-12-27): commit 85bee1dd, 3 lines in the key, 7 SBS rows; the owner on both trials: "all seems in order". The edit agreed with the decision, so the stop at a conflict was seen only in the dry run of 3.1.
- [x] 5.2 One real "apply one unit" with `course-audit`, chosen by the owner. Suggestion: BPC class 13 or 14, where the passive signs are restored.
  Chosen (owner, 2026-12-27): IPC class 17 instead of the suggested BPC class 13. Run in its own new Sonnet session.
  → verify: `uv run python kamma/edits/scripts/verify_key.py` exits 0; the class file has no applied row left.
  Result (2026-12-27): commit 83eb0110. No open row left in class 17 (17-66 refused by the owner, 17-84 added and applied in the run); `verify_key.py` exits 0; SBS `check` 0 issues.
- [x] 5.3 Correct in the guides what did not work.
  → verify: each problem from 5.1 and 5.2 is named here with its fix.
  Result: (1) row 26-15 still quoted the old gloss: corrected, and Step 8 of `guide.md` now runs `verify_rows.py`. (2) The edit recorded a decision that the general row on `ottappa` already had: removed, and the rule now says so; the general row moved from Class 2 to Many classes. (3) `decisions.py check` did not say why a note looked stale: the message and the rule now name the backticks.
- [x] 5.4 Write the date of this round into `decisions.md`, and the request text for the study-tools thread into `improvements.md` (the open study-tools point).
  → verify: `decisions.py status` prints nothing; the request names the shared files, the local files and the undecided policies in `kamma/audit/sbs-per-audit/`.
