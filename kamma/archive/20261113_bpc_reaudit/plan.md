# Plan — Re-audit BPC and BPC key to the audit guide

GitHub: digitalpalidictionary/dpd-pali-courses #6

## Architecture Decisions

- Follow `kamma/audit/audit-guide.md`. Use only the existing scripts in `kamma/audit/scripts/` and `scripts/`
  (no new scripts, no script edits).
- **All script runs are Fast.** Pro phases only read source and scratch files and write findings.
  This covers `dpd_lookup.py`, `verify_key.py`, `check_sutta_links.py`, `verify_rows.py`, `merge_audit.py` and the grep/loop accounting checks.
  Pro may print the files to read them (`grep -n "" file | grep -v "^[0-9]*:$"`) and grep scratch files; it runs no other command.
- **DPD lookups are deferred.** The guide (step 2) has the reader run `dpd_lookup.py` while reading. Here, on the owner's
  instruction, the Pro reader instead writes every suspicious lemma to `scratch/<x>/dpd-todo.tsv`.
  The matching slice row gets `Suggested` = `DPD pending: <proposed fix>`. A Fast phase runs all lookups in one go into
  `dpd-out.txt`, and a Pro phase then resolves every pending row against that output (keep, change or drop, as in guide step 2).
  Anything that needs a further lookup during resolution gets `DPD lookup` in `Suggested` and a lower confidence, as the guide allows.
  There is no second lookup round.
- Clear `kamma/audit/scratch/` first (owner-approved; removes the old ipc-key handoff). Then work in `scratch/bpc/` and
  `scratch/bpc-key/`, each with its own `STATE.md`. Freeze the old audits to `scratch/<x>/old-audit.md` before anything is overwritten.
- Each slice has two passes. The **fresh pass** (full guide checklist) comes first and does not depend on the old audit.
  The **re-check pass** then reconciles the old rows. A fresh finding that matches an old row is one row, tagged `(old <id>)`.
- Traceability by text: a row from an old row ends its `Problem` with `(old <id>)` (`(old A7)`, `(old 4.1)`; bpc-key Part 1 ids bare, e.g. `(old C9)`).
  Dropped old rows go to `scratch/<x>/dropped.md` as `id — reason`.
- Owner decisions (bpc-audit.md lines 1–140): `Suggested` = `Owner: ` + the owner's text verbatim, not judged again.
  Rejected ids, never reported: A2 A3 A12 A13 A14 A15 A18 A19 A20 A42 A43 B4 B11 B12 C5.
- Slice files hold data rows only (`| A | loc | … |`), with no header or separator row: `merge_audit.py` lists a header row as skipped.
  Notes go on plain-text lines.
- Both courses are read before the lookup round, which keeps the plan to five tier switches.

## Model Strategy

| Phase | Tier | Model | Reason |
| --- | --- | --- | --- |
| 1 — Setup and mechanical checks | Fast | Sonnet 5.5 | Delete, copy, run the checking scripts |
| 2 — Read docs/bpc | Pro | Fable 5.2 | Line-by-line analysis of rules, paradigms and derivations; reconciliation with owner decisions. Densest reasoning, smaller course |
| 3 — Read docs/bpc_key | Pro | Opus 5.5 | Same, for the key. Long and repetitive; the old key audit was written by Fable 5.2 (ff47656), so a different model gives a more independent re-check |
| 4 — DPD lookups and accounting | Fast | Sonnet 5.5 | Run `dpd_lookup.py` on the todo lists; id-count checks |
| 5 — Resolve lookups, write head/mid | Pro | Fable 5.2 | Judge pending rows against DPD output; write the summary texts. High judgement per token, small input |
| 6 — Verify and merge | Fast | Sonnet 5.5 | Excerpt check, merge script, final counts |

If Fable access runs out mid-phase, continue with Opus 5.5 from the next unticked slice in `STATE.md`. Do not split a phase between two models on purpose.

## Phase 1 — Setup and mechanical checks — *Fast*

- [x] 1.1 Clear scratch and freeze the old audits
  - `rm -rf kamma/audit/scratch && mkdir -p kamma/audit/scratch/bpc kamma/audit/scratch/bpc-key`
  - `git show HEAD:kamma/audit/bpc-audit.md > kamma/audit/scratch/bpc/old-audit.md`
  - `git show HEAD:kamma/audit/bpc-key-audit.md > kamma/audit/scratch/bpc-key/old-audit.md`
  - Write `scratch/bpc/STATE.md` and `scratch/bpc-key/STATE.md`: the task; the rules (read-only docs, no commits, no parallel agents,
    Pro runs no scripts); the slice list from Phases 2/3 with `[ ]`; for bpc, the rejected ids and the kept owner ids
    (from `git diff 7e2d24f e1429fb -- kamma/audit/bpc-audit.md`, rows that are still in lines 1–140); a restart prompt.
  → verify: `ls kamma/audit/scratch` shows only `bpc bpc-key`; `wc -l` of the two old-audit.md files = 274 and 606.
- [x] 1.2 bpc mechanical checks (output into `scratch/bpc/`)
  - Footnote numbering: `grep -rhoE '^\[\^[0-9]+\]:' docs/bpc | sort | uniq -d`. If empty and ids rise across classes, use `--folder-footnotes`. Record the decision in STATE.md.
  - `uv run python kamma/audit/scripts/mech_checks.py docs/bpc [--folder-footnotes] --links-out kamma/audit/scratch/bpc/links.txt > kamma/audit/scratch/bpc/mech-output.txt`
  - For every URL in links.txt not on `s.dhamma.gift`: `curl -s -o /dev/null -w '%{http_code}' -L --max-time 15 <url>`.
    Save `url<TAB>status` to `links-status.tsv` (Google Docs/Forms marked `skipped`).
  - `uv run python scripts/check_sutta_links.py docs/bpc > kamma/audit/scratch/bpc/sutta-links.txt`
  → verify: mech-output.txt, links.txt, links-status.tsv and sutta-links.txt exist and are non-empty; STATE.md ticks 1.2.
- [x] 1.3 bpc_key mechanical checks (output into `scratch/bpc-key/`)
  - `uv run python kamma/audit/scripts/mech_checks.py docs/bpc_key --links-out kamma/audit/scratch/bpc-key/links.txt > kamma/audit/scratch/bpc-key/mech-output.txt` (same footnote test as in 1.2)
  - `uv run python kamma/audit/scripts/key_vs_ex.py docs/bpc_key docs/bpc_ex --glob "*_class.md" > kamma/audit/scratch/bpc-key/key-vs-ex.txt`
  - `uv run python scripts/verify_key.py --course bpc --warnings --dpd --report kamma/audit/scratch/bpc-key/verify-key-dpd.txt > kamma/audit/scratch/bpc-key/verify-key-output.txt` (record the exit code)
  - `uv run python scripts/check_sutta_links.py docs/bpc_key > kamma/audit/scratch/bpc-key/sutta-links.txt`; HTTP status of any non-sutta links as in 1.2
  → verify: all output files exist and are non-empty; the verify_key exit code is in STATE.md.
- [x] 1.4 Phase check
  → verify: `ls kamma/audit/scratch/bpc kamma/audit/scratch/bpc-key` lists every file named above; `git status --short docs/` is empty.

## Phase 2 — Read docs/bpc — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): line-by-line Pāli analysis and reconciliation with owner decisions

Procedure for every slice. Pro runs no scripts: it prints the files to read them and greps the scratch files.

1. **Fresh pass.** `grep -n "" <files> | grep -v "^[0-9]*:$"` and read every line, applying the whole "What to look for" list
   of the guide and categories A–I. Give special attention to the checks the old audits never applied:
   - Root spelling against DPD roots; `pati`/`paṭi` in analysis vs result.
   - An example that does not illustrate its own heading or rule.
   - Summary or reference tables against the lesson tables they summarise; paradigm cells (masc vs nt sets, order, missing rows).
   - Quoted verses (spelling; label vs link anchor); number statements against a count of the items that follow.
   - The same word glossed differently elsewhere (grep `docs/bpc`).
   - Format: bold cutting a cluster or spanning `<br>`/quote/full stop; `(*term)*`; list numbering; heading drift; hard wraps;
     lower-case sentence starts.
   - This slice's lines in `mech-output.txt` (footnotes, stray/NFC characters, headings, tables).
   - Category I for anything outside A–H.
   - **Every** suspicious form, tag, root, compound type or gloss: append `lemma<TAB>sNN<TAB>location<TAB>question` to
     `scratch/bpc/dpd-todo.tsv` and write the row with `Suggested` = `DPD pending: <proposed fix>`.
2. **Re-check pass.** `grep -n "class_N/" kamma/audit/scratch/bpc/old-audit.md` gives the old rows for this slice.
   - Old lines 1–140: carry over the kept rows as `Owner: <text verbatim>`; skip the rejected ids, and discard any fresh finding that duplicates one.
   - Old lines 140 onwards: re-check against the source, then keep (`(old <id>)`), correct, or drop (to `dropped.md`). If the old claim
     rests on a form, root or gloss, it goes to `dpd-todo.tsv` like a fresh one.
3. Write `scratch/bpc/s<NN>.md`: data rows only, `| Cat | Location | Current | Problem | Suggested | Conf. |`, Location relative to
   `docs/bpc/`, `¦` for table pipes. The last line is plain text: `Checklist applied: guide "What to look for"; <n> lemmas sent to dpd-todo.`
   Tick the slice in STATE.md.

- [x] 2.1 Read the slices (one sub-task each, in order)
  - [x] s01 `index.md`, `class_1`, `class_2` (≈470 lines)
  - [x] s02 `class_3` (469)
  - [x] s03 `class_4` (499)
  - [x] s04 `class_5`, `class_6` (693)
  - [x] s05 `class_7`, `class_8` (522)
  - [x] s06 `class_9` (362)
  - [x] s07 `class_10` (597)
  - [x] s08 `class_11` (426)
  - [x] s09 `class_12`, `class_13` (738)
  - [x] s10 `class_14` (428)
  → verify: after each slice, `scratch/bpc/sNN.md` exists, its last line starts `Checklist applied:`, and STATE.md ticks it.
- [x] 2.2 Cross-file slice `s11-cross.md`. Covers: findings from `mech-output.txt`, `links-status.tsv` and `sutta-links.txt` not already in s01–s10;
  course-wide checks (the same root or gloss spelt or glossed differently across classes; review pages against the lessons; convention drift (F) with counts);
  and the re-check of old D–H rows that span classes (F1–F16, G, H, the raw-HTML note). Owner-decision topics (the guide's list) get `Suggested: owner decision`.
  → verify: `s11-cross.md` exists with its `Checklist applied:` line; STATE.md ticks it.

## Phase 3 — Read docs/bpc_key — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier, Fable 5.2 → Opus 5.5): independent re-read of the key

Same two-pass procedure as Phase 2 (no scripts; lemmas to `scratch/bpc-key/dpd-todo.tsv`), with these differences:

- Source `docs/bpc_key/`; Location `N_class.md:line`.
- The fresh pass also covers the key-specific checks: each tag (POS, case, gender, number) against the sentence context; the Root column
  (root spelling, verb group/sign); glosses against the translation; translation against the sentence; analysis/construction lines against
  the table; the same word tagged or glossed differently across classes. Read this class's lines in `verify-key-dpd.txt`
  (IMPOSSIBLE / NOT-FOUND / ROOT-MISMATCH; it already holds DPD readings, so those need no todo entry) and in `key-vs-ex.txt`.
- Old rows: `grep -nE '`N:[0-9]' scratch/bpc-key/old-audit.md`. Part 1 ids are written bare as in the old file (`(old C9)`; they cannot collide with Part 2 ids, which are `N.n`); Part 2 ids are kept as they are
  (`(old 4.1)`). There are no owner decisions: every old row is re-checked.

- [x] 3.1 Read the slices
  - [x] k01 `index.md`, `1_class.md`, `2_class.md` (409)
  - [x] k02 `3` (354)
  - [x] k03 `4` (427)
  - [x] k04 `5` (629)
  - [x] k05 `6` (564)
  - [x] k06 `7` (486)
  - [x] k07 `8` (636)
  - [x] k08 `9` (710)
  - [x] k09 `10` (758)
  - [x] k10 `11` (684)
  - [x] k11 `12` (660)
  - [x] k12 `13` (633)
  - [x] k13 `14` (839)
  - [x] k14 `15` (446)
  → verify: after each slice, `scratch/bpc-key/kNN.md` exists with its `Checklist applied:` line, and STATE.md ticks it.
- [x] 3.2 Cross-file slice `k15-cross.md`: mech-output, key-vs-ex, the verify_key DPD report, sutta links, course-wide tag/gloss drift, notation drift,
  and the re-check of old Part 1 rows not placed in a class slice.
  → verify: `k15-cross.md` exists with its `Checklist applied:` line; STATE.md ticks it.

## Phase 4 — DPD lookups and accounting — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): run the lookups and the count checks

- [x] 4.1 Run the DPD lookups, for each of `bpc` and `bpc-key`
  - `cd /Users/deva/Documents/dpd-pali-courses && uv run python kamma/audit/scripts/dpd_lookup.py $(cut -f1 kamma/audit/scratch/<x>/dpd-todo.tsv | sort -u) > kamma/audit/scratch/<x>/dpd-out.txt`
    (if the argument list is too long, run it in batches of 200 lemmas and append).
  → verify: every unique lemma in `dpd-todo.tsv` appears in `dpd-out.txt` (`for w in $(cut -f1 dpd-todo.tsv | sort -u); do grep -q -- "$w" dpd-out.txt || echo NOLINE $w; done`).
    List the NOLINE lemmas in STATE.md as "not in DPD" (that is a result, not a failure).
- [x] 4.2 Accounting checks (paste the output into STATE.md)
  - bpc, old D–H rows: from `scratch/bpc`, `for id in $(sed -n '140,$p' old-audit.md | grep -oE '^\| [D-H][0-9]+' | tr -d '| '); do grep -lq "(old $id)" s*.md || grep -q "^$id " dropped.md || echo MISSING $id; done`
  - bpc, kept owner ids (list in STATE.md) and the 5 gloss items (`C-gloss-ottappa`, `-sad`, `-dha`, `-ka`, `-monkey`): the same loop, plus `grep -c "Owner:" s*.md`.
  - bpc, rejected ids: `grep -E "\(old (A2|A3|A12|A13|A14|A15|A18|A19|A20|A42|A43|B4|B11|B12|C5)\)" s*.md` prints nothing.
  - bpc-key: the same loop over every old id (Part 1 bare ids such as `C9`, Part 2 `N.n`, taken from the table rows of `old-audit.md`).
  → verify: the outputs are in STATE.md. Any `MISSING` id or rejected-id hit is listed under "Open for Phase 5", not fixed by Fast.

## Phase 5 — Resolve lookups, write head/mid — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): judge pending findings against DPD output

- [x] 5.1 Resolve every `DPD pending` row in `scratch/bpc/s*.md` and `scratch/bpc-key/k*.md` against `dpd-out.txt` (and `verify-key-dpd.txt` for the key):
  drop the row if DPD agrees with the text (an old row that is dropped goes to `dropped.md` with the reason "DPD supports the text");
  otherwise write the final `Suggested` and confidence. If DPD is silent or ambiguous, write `DPD lookup` / lower the confidence (guide step 2).
  Also fix every item under "Open for Phase 5" in STATE.md.
  → verify: `grep -l "DPD pending" kamma/audit/scratch/bpc/s*.md kamma/audit/scratch/bpc-key/k*.md` finds nothing (Pro may grep scratch).
- [x] 5.2 Write `scratch/bpc/head.md`, `mid.md` and `mechdetail.md`, and the same three for `scratch/bpc-key/`.
  - head: title, date, scope, a method-and-limits table with the real script results (from STATE.md) and the fresh-pass checklist; the not-verified list; a path note.
  - mid: owner decisions carried over, with their count; the rejected ids; reopened items if any; the dropped old rows from `dropped.md`; owner-decision topics.
  - mechdetail: counts from mech-output (and key-vs-ex / verify_key for the key) that are not rows.
  → verify: all six files exist; each head's method table names every command from Phase 1 and the lookup run from Phase 4.

## Phase 6 — Verify and merge — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes

- [x] 6.1 Excerpt check of the slices
  - `uv run python kamma/audit/scripts/verify_rows.py docs/bpc kamma/audit/scratch/bpc/s*.md`
  - `uv run python kamma/audit/scripts/verify_rows.py docs/bpc_key kamma/audit/scratch/bpc-key/k*.md`
  - Fix every `WRONG LINE` (correct the line number) and every `NOT FOUND` (copy the verbatim text from the source; never change the finding's meaning). Re-run until clean.
  - Both `head.md` files hold the token `EXCERPT-RESULT-PENDING` in the "Excerpt check" row of the method table (added in Phase 5: the result did not exist yet).
    After the clean run, replace the token in each head with that source's real result, copied from the script's final line (e.g. `412 excerpts in 383 rows pass, 0 fail`). Do not change anything else in the heads.
  → verify: both commands exit 0 with 0 failures; the final OK/FAIL lines are pasted into STATE.md; `grep -c EXCERPT-RESULT-PENDING kamma/audit/scratch/bpc/head.md kamma/audit/scratch/bpc-key/head.md` → 0 for both.
- [x] 6.2 Merge
  - Write `scratch/bpc/merge.toml`: `out = "../../bpc-audit.md"`, head/mid/tail = the files from 5.2, `tail_title = "Mechanical detail"`,
    slices labelled `idx–2`, `3`, `4`, `5–6`, `7–8`, `9`, `10`, `11`, `12–13`, `14`, `cross`.
  - Write `scratch/bpc-key/merge.toml`: `out = "../../bpc-key-audit.md"`, slices `idx–2`, `3` … `15`, `cross`.
  - `uv run python kamma/audit/scripts/merge_audit.py kamma/audit/scratch/bpc/merge.toml`; the same for bpc-key.
  → verify: both runs report 0 skipped rows; both final files start with the head text and contain the summary table.
- [x] 6.3 Final checks
  - `uv run python kamma/audit/scripts/verify_rows.py docs/bpc kamma/audit/bpc-audit.md` and `uv run python kamma/audit/scripts/verify_rows.py docs/bpc_key kamma/audit/bpc-key-audit.md` → 0 failures.
  - `grep -cE "\(old (A2|A3|A12|A13|A14|A15|A18|A19|A20|A42|A43|B4|B11|B12|C5)\)" kamma/audit/bpc-audit.md` → 0.
  - `grep -c "Owner:" kamma/audit/bpc-audit.md` = 71: 63 kept owner ids + 5 gloss items + 3 extra rows, because old B8 has three rows (class 5, 8, 11) and old B2 two (class 4, 13). See STATE.md.
  - `grep -c "DPD pending" kamma/audit/bpc-audit.md kamma/audit/bpc-key-audit.md` → 0 for both.
  - `grep -c "EXCERPT-RESULT-PENDING" kamma/audit/bpc-audit.md kamma/audit/bpc-key-audit.md` → 0 for both.
  - The 4.2 accounting loops re-run → no `MISSING`.
  - `git status --short` shows only `kamma/audit/bpc-audit.md` and `kamma/audit/bpc-key-audit.md` modified (scratch is gitignored); `docs/` is untouched.
  → verify: all checks pass. Results are written in both STATE.md files with a handoff note: "Owner to read the two audits; delete `kamma/audit/scratch/` after that." No commit.
