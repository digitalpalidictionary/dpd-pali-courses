# Plan: IPC C-10 + BPC shared-format hygiene

Spec: spec.md in this folder. Sources: temp/ipc_review.md C-10; BPC parity check.

## Architecture Decisions
- One-off split script in the session scratchpad, run on an explicit file list with --dry-run.
  It is not added to scripts/fixing_tables.py, because a build-time heuristic would hit the
  exercise/answer look-alike rows listed in the spec.
- Follow the class_17/3_cons_1.md precedent (bold line + new table). No new syntax.
- Change the vuddhi nav lines by hand, then run generate_indexes.py only as a consistency check.
  Running it first could rewrite unrelated stale indexes.
- No Python is added to the repo, so the ruff/pyright gate does not apply.

## Phase 1 — Text fixes
- [x] 1.1 docs/ipc/class_27/2_kicca.md:149 `\***ya** become **eyya**` → `\***ya** becomes **eyya**`.
  → verify: `grep -n "becomes \*\*eyya" docs/ipc/class_27/2_kicca.md` returns line 149; diff is 1 line.
- [x] 1.2 vuddhi (D1): edit ipc/class_25/3_anub.md:5; bpc/class_4/4_vuddhi.md:1 and :88
  (`avuḍḍhika`→`avuddhika`, `vuḍḍhi`→`vuddhi`); bpc/index.md:27; bpc/class_4/index.md:6.
  → verify: `grep -rn "vuḍḍhi" docs/bpc docs/ipc` is empty; `uv run python scripts/generate_indexes.py`
    then `git status --short docs/` shows only the 4 files above plus kicca (if anything else changes,
    stop and report; do not revert files you didn't edit).
- [x] 1.3 D2: no change.
  → verify: `git diff --stat docs/ipc/class_26 docs/ipc/class_28/3_home_work.md` is empty.

## Phase 2 — Table splits
- [x] 2.1 Write the scratchpad script: it takes file paths and --dry-run; detects
  `^\| \*\*[^|]*\*\* *(\| *){2,}$` inside a table; emits a blank line, `**label**`, a blank line,
  an empty header row sized to the table and a separator; for the first body row under an empty
  header row, it moves the bold line above the table and drops the row instead.
  It also prints a stripped-text comparison (`identical`/`DIFF`) per file.
  → verify: dry-run on the 9 files lists 32 rows (class_16: 9, class_17: 1, class_18: 1,
    class_28/1: 16, class_28/2: 2, bpc alphabet: 3), with 1 marked special-case (2_alphabet.md:94).
- [x] 2.2 Apply to the 8 IPC files.
  → verify: the regex finds 0 rows in them; the script prints `identical` for each;
    `grep -c "\*\*total\*\*" docs/ipc/class_28/1_kita_1.md` is unchanged from before.
- [x] 2.3 Apply to bpc/class_2/2_alphabet.md.
  → verify: the regex finds 0 rows; `identical`; lines 90–105 show `**Sanskrit Letters**`,
    `**2 more vowels**`, then a 5-col table holding ṛṣi/pṝ, and so on.
- [x] 2.4 Phase check.
  → verify: `git diff --stat` lists exactly the 14 spec files.

## Phase 3 — Build verification
- [x] 3.1 `uv run python scripts/generate_mkdocs_yaml.py && uv run mkdocs build`.
  → verify: exit 0; no new warnings mentioning docs/bpc or docs/ipc.
- [x] 3.2 Inspect the built HTML for ipc/class_16/3_vowel_1, ipc/class_28/1_kita_1 and bpc/class_2/2_alphabet.
  → verify: each sub-header is a bold `<p>` above its own `<table>`, with no visible empty header
    row; the BPC class_4 nav label reads "avuddhika / guṇa / vuddhi".
- [x] 3.3 Ask the user to check one split page in the PDF and DOCX (manual).
  → verify: user confirms.
- [x] 3.4 Draft the commit message (the user commits).
  → verify: it lists the files and states "no content removed".
