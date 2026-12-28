## Thread
- **ID:** 20261104_course_hygiene
- **Objective:** Split mid-table bold sub-header rows (IPC + BPC), unify vuḍḍhi→vuddhi, fix "become"→"becomes" in kicca, with no content removed.

## Files Changed
(commit 0492a3e, 14 files, +163/-38, all under docs/bpc and docs/ipc)
- `docs/ipc/class_16/{3_vowel_1,4_vowel_2,5_vowel_3,10_vowel_8}.md`, `class_17/3_cons_1.md`, `class_18/4_as_na.md`, `class_28/{1_kita_1,2_kita_less}.md`, `docs/bpc/class_2/2_alphabet.md` — sub-header rows split into bold line + new table
- `docs/ipc/class_27/2_kicca.md` — "become" → "becomes"
- `docs/ipc/class_25/3_anub.md`, `docs/bpc/class_4/{4_vuddhi,index}.md`, `docs/bpc/index.md` — vuḍḍhi → vuddhi

## Findings
No findings.

## Fixes Applied
None.

## Test Evidence
- Detection regex `^\| \*\*[^|]*\*\* *(\| *){2,}$` over the 9 target files (scope: all 9) → 0 matches
- `grep -rn "vuḍḍhi" docs/bpc docs/ipc` (scope: both courses) → 0 matches
- Stripped-text comparison (`*`, `|`, `-`, whitespace, newlines removed) HEAD~1 vs HEAD (scope: all 9 split files) → identical hash for every one
- `git diff -U0` on the 5 text-edit files (scope: all) → only the intended vuddhi/becomes lines changed, nothing removed
- `git diff --stat` (scope: whole commit) → exactly the 14 spec files; 0 files outside docs/bpc, docs/ipc
- Spot read of bpc/class_2/2_alphabet.md:88–108 and ipc/class_16/5_vowel_3.md diff → special case (bold above table, no empty one-row table) and standard case both match spec; `\>` and image escapes verbatim

## Not Verified
- I did not re-run `mkdocs build`; I relied on the plan's checked 3.1/3.2 and only confirmed a built `site/ipc/class_28/1_kita_1/index.html` exists.
- PDF/DOCX rendering (plan 3.3) is a manual user check; I could not confirm it.
- `generate_indexes.py` no-further-diff check was not re-run.
- Whether the empty header row is visually hidden on the web (precedent 3_cons_1.md is assumed to render the same way).

## Verdict
PASSED
- Review date: 2026-11-05
- Reviewer: Claude Sonnet 5.5 (fresh session, no subagent)
