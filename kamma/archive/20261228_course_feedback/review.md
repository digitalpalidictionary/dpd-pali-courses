## Thread
- **ID:** 20261228_course_feedback
- **Objective:** one script downloads the feedback of five forms into one local file for three repos; `edit-all` works from it and marks the rows.

## Files Changed
- dpd-pali-courses: `.claude/skills/edit-all/SKILL.md`, `.gitignore`, `AGENTS.md`, `README.md`, `docs/bpc_key/14_class.md`, `kamma/edits/common.md`, `kamma/edits/guide.md`, `kamma/edits/scripts/feedback.py`, `kamma/tech.md`, `tests/test_feedback.py`
- study-tools: `.claude/skills/edit-all/SKILL.md`, `.gitignore`, `AGENTS.md`, `README.md`, `data/patimokkha_word_by_word.tsv`, `docs/6-pali-class/bhikkhu-patimokkha/236-as.md`, `kamma/edits/guide.md`
- dpd-db: `kamma/drafts/9_20261229_edit_skill_feedback/spec.md`; local database: SBS 2569, 10188, 9450

## Findings
| # | Severity | Location | What | Fix |
|---|----------|----------|------|-----|
| 1 | major | `feedback.py`, `add` | a new note with the text and place of an old one was dropped | fixed: compares details and pictures too |
| 2 | minor | `feedback.py`, `read_file` | a missing file was taken for a first run, marks lost | fixed: stops and names the newest copy |
| 3 | minor | plan | SBS corrections are only in `dpd.db` | saved in Leftovers |
| 4 | minor | plan 2.1 | names a deleted temporary file | fixed |
| 5 | nit | `relevance_check.md` | outdated header | fixed |
| 6 | nit | `feedback.py`, `mark` | the same note was added twice | fixed |
| 7 | nit | both `guide.md` | `note-…` rows not listed | fixed |

CodeRabbit (only `kamma/edits`): one finding, refuted (`git check-ignore` covers the file and its copies).

## Fixes Applied
- Findings 1, 2, 4 to 7, with three new tests for 1, 2 and 6. The fixes were checked by the lead of the work, not by the reviewer.

## Test Evidence
- `uv run pytest tests` (whole repo, after the fixes): 469 passed; `ruff`, `pyright`, `pyrefly` on both Python files: clean
- Reviewer, live download of the five sheets into a copy: 1,320 rows, none missing, no filled cell lost; second run byte-identical
- Reviewer, colours read again from the sheets: 1,119 green = `yes`, 147 red = `no`
- SBS consistency tests: passed; against the backup exactly three cells differ

## Not Verified
- R23, R24: the first import was done by hand in the chat; the scheduled weekly run has not happened yet (first: 2027-01-03).
- The prefilled page of the website link: the owner's test had a typed page; readers' answers of November 2026 have right pages.
- A changed grammar TSV cell: that route was tried only up to the proposal.
- The live Anki cards.

## Verdict
PASSED
- Review date: 2026-12-29
- Reviewer: independent subagent, model: Opus
- Independence: full for the review, reduced for the check of the fixes
