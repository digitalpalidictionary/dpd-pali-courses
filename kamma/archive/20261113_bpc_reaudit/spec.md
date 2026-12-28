# Re-audit BPC and BPC key to the audit guide

GitHub: digitalpalidictionary/dpd-pali-courses #6 (course audits)

## Overview

`kamma/audit/bpc-audit.md` (docs/bpc, 105 files, 5 287 lines) and `kamma/audit/bpc-key-audit.md`
(docs/bpc_key, 16 files, 8 235 lines) were written on 2026-11-10/11, before
`kamma/audit/audit-guide.md` existed. They do not meet it:

- bpc: Pāli checked from memory, not DPD; ad-hoc scripts; free-form row layout; no excerpt check.
- bpc_key: read by 7 parallel agents (forbidden by the guide); own A–F section scheme; Part 1 scripts not kept.

This thread does two things for each source:

1. **A fresh look at the material** by the full guide: mechanical scripts, then a full line-by-line read
   applying every item of the guide's "What to look for" list and categories A–I, with DPD lookups.
   This applies the parts of the guide the old audits never used (listed below).
2. **A re-check of the existing audit**: each old row is confirmed, corrected or dropped. The owner's
   decisions are carried over.

The output is both audit files, rewritten in the guide format.

## What it should do

1. Clear `kamma/audit/scratch/` (owner-approved; it holds the old ipc-key handoff). Then freeze the old audits as
   inputs: `git show HEAD:kamma/audit/bpc-audit.md` and `…/bpc-key-audit.md` into
   `kamma/audit/scratch/bpc/old-audit.md` and `scratch/bpc-key/old-audit.md`.
2. Run the guide's mechanical checks for each source (guide step 1, plus the project checks):
   - bpc: `mech_checks.py docs/bpc --links-out …`, HTTP status of every non-`s.dhamma.gift` link,
     `scripts/check_sutta_links.py docs/bpc`.
   - bpc_key: `mech_checks.py docs/bpc_key`, `key_vs_ex.py docs/bpc_key docs/bpc_ex --glob "*_class.md"`,
     `scripts/verify_key.py --course bpc --warnings --dpd --report …`, `check_sutta_links.py docs/bpc_key`.
3. **Fresh read.** Read every line of both sources, slice by slice (guide step 2). Check every suspicious form,
   tag, root, compound type or gloss with `kamma/audit/scripts/dpd_lookup.py`. Apply the full guide checklist,
   giving special attention to the items the old audits did not apply:
   - DPD lookup of every suspicious form (bpc used none; bpc_key only for gender, POS and root).
   - The same root spelt two ways, checked against DPD roots (`√khan`/`√khaṇ`, `√dhu`/`√dhū`).
   - `pati` in the analysis column with `paṭi` in the result.
   - Examples that do not illustrate their own heading or rule.
   - Summary or reference tables checked against the lesson tables they summarise.
   - Paradigm cells: masculine vs neuter sets, order, missing rows.
   - Quoted verses: spelling, and the reference label against the link anchor.
   - Number statements ("three types", "9 kinds"): count the items that follow.
   - The same word glossed differently in different places.
   - Format: bold cutting a consonant cluster or spanning `<br>`, quotes or full stops; italic closing on the wrong side of a bracket;
     numbered lists that restart or render flat; heading drift; hard wraps.
   - Mechanical items new to the scripts: footnote refs vs defs, NBSP, zero-width or non-NFC characters, heading levels,
     convention counts (arrows, `ṁ`/`ṃ`, quotes, `{: … }`).
   - Category I (further details) for anything outside A–H.
   Each slice file ends with a one-line checklist note saying the list was applied.
4. **Re-check of the existing audit**, within each slice:
   - **bpc-audit.md lines 1–140 (sections A, B, C, gloss list), already reviewed by the owner:**
     - Deleted rows A2, A3, A12, A13, A14, A15, A18, A19, A20, A42, A43, B4, B11, B12, C5 are
       rejected. Never report them again, even if the fresh read finds the same issue.
     - Every row still there is carried over as a decision: `Suggested` = `Owner: ` + the owner's text
       word for word. `Current` is rewritten as a verbatim backtick excerpt if it is not one already.
       The owner's decision is not judged again.
     - The 5 "glosses that vary" lines (ottappa, √sad, √dhā, ka, monkey simile) become C rows the same way.
   - **bpc-audit.md lines 140 onwards (D, E, F, G, H, raw-HTML note) and every bpc-key-audit.md row:**
     checked again like a new finding: kept (rewritten in guide format), corrected, or dropped.
     Every dropped old row is listed with a one-line reason.
   - Old bpc_key ids (A1, 4.1, …) are mapped to the guide's categories A–I.
5. Run the excerpt check (`verify_rows.py`) on every slice file, merge with `merge_audit.py`, and run the check
   again on the final file.
6. Overwrite `kamma/audit/bpc-audit.md` and `kamma/audit/bpc-key-audit.md` in place, in the guide's format: head
   (method, limits) → summary → mid (owner decisions carried over, rejected list, dropped old rows
   with reasons) → one table per category → mechanical detail.

## Assumptions & uncertainties

- Verified: the owner-reviewed region and the rejected ids (git diff 7e2d24f..e1429fb of bpc-audit.md).
  bpc-key-audit.md has never been edited by the owner (only ff47656 and a move). docs/ changed since the
  audits only in `docs/bpc/class_3/5_roots.md` (2 lines, the area of rejected A2). All scripts exist and take
  paths as arguments. `dpd.db` exists at the default path.
- Verified: `merge_audit.py` ignores lines that do not start with `|`, but it lists a `| Cat | …` header row
  as skipped. So slice files hold data rows only, with no header and no separator row. Notes go on plain-text lines.
- Assumption: docs/bpc numbers footnotes across the whole folder (class 14 has footnote 28), so
  `--folder-footnotes` would be used. The mechanical phase checks this with grep first.
- Assumption: a rejected issue is still rejected if it comes up again at a different line in the same form.
  An issue that only looks like a rejected one is reported as new and named as such.
- Not doable: checking quoted canonical wording against a text edition (the guide has no such
  step); those rows say `verify`. The rendered site/PDF is not built.

## Constraints

- Read-only on `docs/`. No commits, no pushes.
- No parallel subagents. The Pro reading is done by the main session, one slice at a time. Save after every slice and
  update STATE.md after every slice.
- Model split: Fast runs every script (mechanical checks, `dpd_lookup.py`, excerpt check, merge, id counts).
  Pro only reads and judges: during the read it lists suspicious lemmas in `dpd-todo.tsv` and marks the rows `DPD pending`;
  after the Fast lookup run it resolves those rows against the output and writes the head/mid text. This deliberately defers the guide's
  "look up while reading" (step 2) to a single lookup round, on the owner's instruction.
- Do not delete the new `scratch/bpc*` folders. The owner deletes them after reading.

## How we'll know it's done

- Both final files exist in the guide format. `verify_rows.py` reports 0 failures on every slice file and on both final files.
- Each of the 15 rejected ids appears nowhere except in the rejected list.
- Every owner-kept row of bpc-audit.md lines 1–140 appears with `Owner: <text>`, the text unchanged.
- Every old row from bpc-audit.md lines 140 onwards and from bpc-key-audit.md is either in the final file or in the dropped list
  (checked by an id grep).
- Every slice file carries its checklist note. Both STATE.md files say every slice is done.

## What's not included

- Fixing anything in docs/ or docs/bpc_ex/ (exercise-side errors are only noted).
- Changing the guide or the scripts.
- Deleting the new scratch folders.
