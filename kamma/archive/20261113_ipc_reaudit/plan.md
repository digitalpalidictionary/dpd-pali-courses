# Plan — Re-audit IPC and refresh the IPC key audit

GitHub: digitalpalidictionary/dpd-pali-courses #6
Template: kamma/archive/20261113_bpc_reaudit/

## Architecture Decisions

- Follow `kamma/audit/audit-guide.md` and the BPC thread.
  - Use only the existing scripts in `kamma/audit/scripts/` and `scripts/`.
  - The only extra code is one-off shell or inline `uv run python -c` / heredoc for the id numbering, the key
    row conversion and the cross-check candidates. No new repo files.
- **One session per phase.** Each phase starts in a fresh session on its model and reads
  `scratch/ipc/STATE.md` and `scratch/ipc-key/STATE.md` first. A phase ends by ticking STATE.md and
  plan.md and writing the restart prompt for the next phase.
- **Fast runs every script.** Pro only prints source files to read them
  (`grep -n "" f | grep -v "^[0-9]*:$"`), greps scratch, and writes scratch files.
- **Old row ids.** Neither old audit has ids. At freeze time, each data row of the A–H tables gets a leading
  id cell, `| A1 | <Location> | … |`, numbered by category in file order. The ids exist only in
  `scratch/*/old-audit.md`.
- **Traceability.** A row that comes from an old row ends its `Problem` with `(old <id>)`, one tag per id.
  Dropped old rows go to `scratch/<x>/dropped.md` as `- <id> — <reason>`, and from there into the final mid.
- **DPD lookups are deferred** to one Fast round, as in BPC. The reader writes
  `lemma<TAB>slice<TAB>location<TAB>question` to `dpd-todo.tsv` and marks the row
  `DPD pending: <proposed fix>`. There is no second round: anything left open after it gets `DPD lookup`
  and a confidence below 8.
- **ipc_key light pass.**
  - The old rows are converted mechanically into slice files per class. The old file passed `verify_rows`,
    so the converted slices must pass too, which proves the conversion.
  - Pro does not re-read docs/ipc_key. It looks only at: the low-confidence and verify rows, the new script
    output, and category I.
- **Footnotes:** `--folder-footnotes` for both folders. Ids rise across classes and none is duplicated
  (checked 2026-11-13).
- Slice files hold data rows only, with no header or separator row.

## Model Strategy

| Phase | Tier | Model | Reason |
| --- | --- | --- | --- |
| 1 — Setup, freeze, mechanical checks, key conversion | Fast | Sonnet 5.5 | Delete, copy, number, run scripts, convert rows |
| 2 — Read docs/ipc | Pro | Fable 5.2 | Densest analysis: sandhi, roots, kita/taddhita derivations, paradigms; Phase 0 showed the old judgements fail DPD |
| 3 — ipc_key light pass | Pro | Opus 5.5 | Triage of low-confidence rows, new script findings, category I; narrower judgement, and a different model from the ipc reader |
| 4 — DPD lookups, accounting, cross-candidates | Fast | Sonnet 5.5 | Run `dpd_lookup.py`, id loops, token matching |
| 5 — Resolve DPD, cross-check, head/mid | Pro | Fable 5.2 | Judge several hundred rows against DPD output; settle conflicts between the audits |
| 6 — Verify and merge | Fast | Sonnet 5.5 | Excerpt check, merge, final counts |

If Fable allowance runs out mid-phase, continue with Opus 5.5 from the next unticked item in STATE.md.

## Phase 1 — Setup, freeze, mechanical checks, key conversion — *Fast*

- [x] 1.1 Clear scratch and freeze the old audits
  - `rm -rf kamma/audit/scratch && mkdir -p kamma/audit/scratch/ipc kamma/audit/scratch/ipc-key` (owner-approved)
  - `git show HEAD:kamma/audit/ipc-audit.md` and `…/ipc-key-audit.md` → `scratch/<x>/old-audit.md`.
    Number the data rows in the same step: in each `## A.`…`## H.` section, prefix every row that starts with
    `| ` and is not a `| Location` or `| ---` row with `| <Cat><n> `. Stop numbering at
    `## Mechanical detail`.
  - Write both STATE.md files:
    - the task;
    - the rules: read-only docs, no commits, no parallel agents, Pro runs no scripts;
    - the slice lists from Phases 2 and 3 with `[ ]`;
    - the per-category id counts;
    - a restart prompt per phase.
  → verify: `ls kamma/audit/scratch` shows only `ipc ipc-key`; `grep -cE '^\| [A-H][0-9]+ \|' scratch/ipc/old-audit.md` = 492 and `scratch/ipc-key/old-audit.md` = 703 (if not, record the real counts and the reason in STATE.md before going on).
- [x] 1.2 ipc mechanical checks (output in `scratch/ipc/`)
  - `uv run python kamma/audit/scripts/mech_checks.py docs/ipc --folder-footnotes --links-out kamma/audit/scratch/ipc/links.txt > kamma/audit/scratch/ipc/mech-output.txt`
  - Every URL in links.txt not on `s.dhamma.gift`: `curl -s -o /dev/null -w '%{http_code}' -L --max-time 15 <url>` → `links-status.tsv` (Google Docs/Forms `skipped`).
  - `uv run python scripts/check_sutta_links.py docs/ipc > kamma/audit/scratch/ipc/sutta-links.txt`
  → verify: the four files exist and are non-empty; STATE.md ticks 1.2.
- [x] 1.3 ipc_key mechanical checks (output in `scratch/ipc-key/`)
  - `uv run python kamma/audit/scripts/mech_checks.py docs/ipc_key --folder-footnotes --links-out kamma/audit/scratch/ipc-key/links.txt > kamma/audit/scratch/ipc-key/mech-output.txt`
  - `uv run python kamma/audit/scripts/key_vs_ex.py docs/ipc_key docs/ipc_ex --glob "*_class.md" > kamma/audit/scratch/ipc-key/key-vs-ex.txt`
  - HTTP status of any non-`s.dhamma.gift` link, as in 1.2.
  → verify: the output files exist and are non-empty; STATE.md ticks 1.3.
- [x] 1.4 Convert the old key rows into slices
  - For each numbered row of `scratch/ipc-key/old-audit.md`:
    - split it on unescaped `|`;
    - write `| <Cat> | Location | Current | Problem (old <id>) | Suggested | Conf. |`, with `\|` → `¦`;
    - put it in `k<NN>.md` by the Location prefix `NN_class.md`, or in `kmisc.md` if there is no such prefix;
    - keep the order of the old file.
  - Do not add the `Checklist applied:` line (Phase 3 adds it).
  → verify: total data rows across `k*.md` = 703; `uv run python kamma/audit/scripts/verify_rows.py docs/ipc_key kamma/audit/scratch/ipc-key/k*.md` → 0 failures (paste the summary line into STATE.md).
- [x] 1.5 Phase check
  → verify: `git status --short docs/` is empty; STATE.md holds the Phase 2 restart prompt.

## Phase 2 — Read docs/ipc — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier, Fable 5.2): line-by-line Pāli analysis and re-check of 492 old rows

Procedure per slice (as in BPC Phase 2):

1. **Fresh pass.**
   - Read every line with the whole "What to look for" list and categories A–I.
   - Give special attention to:
     - root spelling against DPD roots;
     - `pati`/`paṭi`;
     - examples that do not fit their rule;
     - summary and reference tables against the lessons;
     - paradigm cells;
     - quoted verses (spelling, label vs anchor);
     - number statements;
     - gloss drift (grep `docs/ipc`);
     - format items;
     - this slice's lines in `mech-output.txt`;
     - category I.
   - **Every** suspicious form, tag, root, compound type or gloss goes to `dpd-todo.tsv`, with the row marked
     `DPD pending:`. Do not judge a Pāli form from memory alone. Phase 0 showed that memory fails.
2. **Re-check pass.**
   - `grep -nE '^\| [A-H][0-9]+ \| `?class_NN/' scratch/ipc/old-audit.md` lists the old rows for the slice.
   - Keep or correct each one with `(old <id>)`, or drop it to `dropped.md`.
   - A row whose claim rests on a form or root goes to `dpd-todo.tsv`, like a fresh one.
3. Write `scratch/ipc/pNN.md`.
   - Location is relative to `docs/ipc/`.
   - Use `¦` for table pipes.
   - The last line is `Checklist applied: guide "What to look for"; <n> lemmas sent to dpd-todo.`
   - Tick STATE.md.

- [x] 2.1 Read the slices (non-blank line counts)
  - [x] p01 `index.md`, `class_16` (960)
  - [x] p02 `class_17` (592)
  - [x] p03 `class_18` (597)
  - [x] p04 `class_19`, `class_20` (660)
  - [x] p05 `class_21`, `class_22` (539)
  - [x] p06 `class_23` (472)
  - [x] p07 `class_24`, `class_25` (599)
  - [x] p08 `class_26`, `class_27` (614)
  - [x] p09 `class_28/1_kita_1.md` (582)
  - [x] p10 `class_28/2_kita_less.md`, `3_home_work.md`, `index.md` (406)
  → verify: after each slice, `pNN.md` exists, its last line starts `Checklist applied:`, and STATE.md ticks it.
- [x] 2.2 Cross-file slice `p11-cross.md`
  - Findings from `mech-output.txt`, `links-status.tsv` and `sutta-links.txt` that are not already in p01–p10.
  - Course-wide root and gloss drift.
  - Convention drift (F) with counts.
  - The old rows that span classes, plus any old id not yet placed:
    `for id in $(grep -oE '^\| [A-H][0-9]+ ' old-audit.md | tr -d '| '); do grep -qF "(old $id)" p*.md || grep -q "^- $id " dropped.md || echo $id; done`.
    Pro may run this grep.
  - Owner-decision topics, from the guide list and the old "Decisions for the owner" section, get
    `Suggested: owner decision`.
  → verify: the loop prints nothing; `p11-cross.md` ends with `Checklist applied:`.

Phase 2 as run (2026-11-13, Fable 5.2), where it differs from the text above:

- The 11 old rows that Phase 0 had refuted went straight to `dropped.md`; the 3 that Phase 0 had confirmed
  (A45, A46, A48) are final rows. Neither group waits for Phase 4.
- Several excerpts in one `Current` cell are separated by ` / `. `¦` is used only for a table pipe inside
  backticks.
- An old id whose row covered both class 28 files is tagged in two rows (p09, p10).
- Pro also ran read-only `grep` counts on `docs/ipc` for the convention rows of p11, and `sed` on its own
  slice files. No audit script was run.
- Result: 727 rows, 217 with `DPD pending:`, 438 lines in `dpd-todo.tsv`, 11 lines in `dropped.md`.

## Phase 3 — ipc_key light pass — *Pro*

Phase 3 as run (2026-11-13, Opus 5.5), where it differs from the text below:

- A Conf < 8 row whose doubt is not a DPD question gets `; verify` appended to Suggested, so the 3.1 check holds.
  A row whose Suggested is `owner decision` stays as it is and counts as marked.
- An old row that is a note rather than a finding (e.g. H "note only") moves to category I; its `(old <id>)` stays.
- Rows whose doubt is an inflected form (e.g. `addasā`, `āgā`) stay `verify`: `dpd_lookup.py` looks up headwords only.
- 3.2 found every script item already covered by old rows or M1–M3 (68 covered, 0 new); `knew.md` holds only its
  `Checklist applied:` line (merge_audit ignores non-row lines). Result: dpd-todo.tsv 82 lines.

⚠️ MODEL SWITCH REQUIRED (Pro tier, Opus 5.5): triage of the existing key rows and the new script output

- [x] 3.1 DPD triage per slice, `k16.md` … `k29.md` then `kmisc.md`
  - Take every row with Conf. < 8, or whose Suggested contains `verify` or `DPD lookup`.
  - Read the cited source line.
  - Put the lemma(s) in `scratch/ipc-key/dpd-todo.tsv` and set Suggested to `DPD pending: <old Suggested>`.
  - A row whose doubt is not a DPD question (a canonical reading, a translation choice) stays as it is, with
    `verify`.
  - Add category I rows where a row or the source calls for one.
  - End each slice with `Checklist applied: DPD triage + category I; <n> lemmas sent to dpd-todo.`
    Tick STATE.md.
  → verify: `grep -L "Checklist applied:" kamma/audit/scratch/ipc-key/k*.md` prints nothing; every row with Conf. < 8 has `DPD pending:` or `verify` in Suggested (Pro greps it).
- [x] 3.2 New findings slice `knew.md`
  - Compare `mech-output.txt`, `key-vs-ex.txt` and `links-status.tsv` with the old rows and old M1–M4
    (in `old-audit.md`).
  - Add only findings that are not already covered.
  - Note in STATE.md how many script items were already covered.
  → verify: `knew.md` exists and ends with `Checklist applied:`; STATE.md records "script items: <n> covered, <m> new".

## Phase 4 — DPD lookups, accounting, cross-candidates — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): run the lookups and the counts

- [x] 4.1 Lookups, for each of `ipc` and `ipc-key`
  - `uv run python kamma/audit/scripts/dpd_lookup.py $(cut -f1 kamma/audit/scratch/<x>/dpd-todo.tsv | sort -u) > kamma/audit/scratch/<x>/dpd-out.txt`
    (in batches of 200 lemmas, appending).
  → verify: `for w in $(cut -f1 dpd-todo.tsv | sort -u); do grep -q -- "$w" dpd-out.txt || echo NOLINE $w; done`; list the NOLINE lemmas in STATE.md as "not in DPD".
- [x] 4.2 Accounting: run the id loop (as in 2.2) for both folders over `p*.md` / `k*.md` and `dropped.md`.
  → verify: the output is pasted into STATE.md; any `MISSING` id is listed under "Open for Phase 5" (not fixed by Fast).
- [x] 4.3 Cross-candidates → `scratch/ipc/cross-candidates.txt`
  - Take every `√…` token, and every backtick word of 5 or more letters (with `*` stripped), from the
    `Current` and `Suggested` cells of the A, B and C rows in `p*.md`.
  - List each key row in `k*.md` / `knew.md` that contains the same token, as
    `token<TAB>p-slice:location<TAB>k-slice:location`.
  → verify: the file exists; its line count is in STATE.md.

Phase 4 as run (2026-11-13, Sonnet 5.5): the id loop was run under bash (zsh does not glob an unquoted variable).
Result: 436 + 81 lemmas looked up, 19 not in DPD, 0 MISSING ids (492 + 703), 3199 cross-candidate lines. An empty
`ipc-key/dropped.md` was created for the loop.

## Phase 5 — Resolve DPD, cross-check, head/mid — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier, Fable 5.2): judge pending rows against DPD, settle cross-audit conflicts

- [x] 5.1 Resolve every `DPD pending` row in `scratch/ipc/p*.md` and `scratch/ipc-key/k*.md` against `dpd-out.txt`.
  - DPD supports the text → drop the row. An old row goes to `dropped.md` with "DPD supports the text".
  - Otherwise write the final Suggested and confidence. If DPD is silent or ambiguous, write `DPD lookup` and
    a confidence below 8.
  - Also fix everything under "Open for Phase 5".
  → verify: `grep -l "DPD pending" kamma/audit/scratch/ipc/p*.md kamma/audit/scratch/ipc-key/k*.md` finds nothing.
- [x] 5.2 Cross-check
  - Go through `cross-candidates.txt`. Where both audits touch the same sentence, form or gloss, their
    Suggested fixes must agree; correct the weaker row.
  - Record in STATE.md: candidates reviewed, real overlaps, conflicts fixed (with locations).
  → verify: the STATE.md entry exists; each fixed conflict names both rows.
- [x] 5.3 Write `head.md`, `mid.md` and `mechdetail.md` for each of `scratch/ipc/` and `scratch/ipc-key/`.
  - head: title, date, scope, a method-and-limits table with the real results, and the not-verified list.
    The "Excerpt check" cell holds the token `EXCERPT-RESULT-PENDING`.
    - For the key, the head says which checks were carried from the 2026-11-12 audit (`verify_key --dpd`,
      the full read) and what this pass added.
  - mid: owner-decision topics; the dropped old rows from `dropped.md` (lines `- <id> — <reason>`);
    the cross-check result.
  - mechdetail: counts and lists from the script outputs that are not rows. For the key, carry old M1–M4
    where they are still true.
  → verify: all six files exist; each head names every command from Phases 1 and 4.

Phase 5 as run (2026-11-13, Fable 5.2), where it differs from the text above:

- The verdicts were written into the slice files by a one-off applier kept in the session scratchpad (set Suggested and
  Conf, or remove the row and add its old ids to `dropped.md`). No audit script was run; Pro also ran read-only greps
  and the id loop.
- 5.1 went beyond the rows marked `DPD pending`: 8 unmarked ipc rows that the same DPD output contradicts were dropped
  (nī / nir, `√ādā`, `gahetabba`, `vyākaraṇa` / `byādhi`), and 4 were reworded. One of the 8 (old B51) was restored by
  the cross-check.
- Result ipc: 217 pending rows -> 123 dropped, 94 finalised; 597 rows; `dropped.md` 77 lines; 0 MISSING ids.
  Result key: 68 pending rows -> all finalised, none dropped; 703 rows; 0 MISSING ids.
- A key row whose fix now comes from DPD may have confidence 7 without `verify` in Suggested (16 rows).
- 5.2: `cross-candidates.txt` predates 5.1, so the key slices were also searched directly for the forms, roots and
  glosses of the ipc rows. 8 real overlaps, 2 conflicts fixed, both on the ipc side (details in `scratch/ipc/STATE.md`).
- 5.3: the key `mid.md` and `mechdetail.md` carry the old owner-decision list and old M1–M4 word for word.
- Phase 6 input: `kmisc.md` does not exist and `knew.md` has no rows.

## Phase 6 — Verify and merge — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes

- [x] 6.1 Excerpt check of the slices
  - `uv run python kamma/audit/scripts/verify_rows.py docs/ipc kamma/audit/scratch/ipc/p*.md`
  - `uv run python kamma/audit/scripts/verify_rows.py docs/ipc_key kamma/audit/scratch/ipc-key/k*.md`
  - Fix each `WRONG LINE` and `NOT FOUND` from the source text without changing the finding.
  - Then replace `EXCERPT-RESULT-PENDING` in each head with the script's final line.
  → verify: both commands exit 0; the result lines are in STATE.md; `grep -c EXCERPT-RESULT-PENDING` → 0 in both heads.
- [x] 6.2 Merge
  - `scratch/ipc/merge.toml`:
    - `out = "../../ipc-audit.md"`, with head, mid and tail; `tail_title = "Mechanical detail"`;
    - slices `idx–16`, `17`, `18`, `19–20`, `21–22`, `23`, `24–25`, `26–27`, `28a`, `28b`, `cross`.
  - `scratch/ipc-key/merge.toml`:
    - `out = "../../ipc-key-audit.md"`;
    - slices `16` … `29`, plus `misc` (only if `kmisc.md` has rows) and `new`.
  - Run `uv run python kamma/audit/scripts/merge_audit.py <toml>` for each.
  → verify: both runs report 0 skipped rows; both finals start with the head text and contain the summary table.
- [x] 6.3 Final checks
  - `verify_rows.py` on both finals → 0 failures.
  - `grep -c "DPD pending"` and `grep -c EXCERPT-RESULT-PENDING` → 0 in both finals.
  - Id loop against the finals:
    `for id in …; do grep -qF "(old $id)" <final> || grep -q "^- $id —" <final> || echo MISSING $id; done`
    → no MISSING, for all 492 + 703 ids.
  - Slice row count = final row count, for each source.
  - `git status --short` shows only the two audit files modified; `docs/` is untouched.
  → verify: all of the above pass; the results and the handoff line ("Owner to read both audits, then delete `kamma/audit/scratch/`") are in both STATE.md files. No commit.

Phase 6 as run (2026-11-13, Sonnet 5.5): one excerpt in p07 (`class_24/5_caus_pass.md:11, 15`) passed in the slice but
failed in the final because the merge turns `\¦` into `\\|`; its excerpt was shortened to two pipe-free pieces
(finding unchanged). Final results: ipc `OK 1037 FAIL 0`, 597 rows; ipc_key `OK 813 FAIL 0`, 703 rows; 0 skipped rows,
0 `DPD pending`, 0 MISSING ids (492 + 703). `kamma/audit/bpc-audit.md` was modified by another session (not this thread).
