## Thread
- **ID:** 20261222_key_syntax_underline
- **Objective:** show subject (bold), object (italic) and predicate (underline) in the sentences of the IPC keys, classes 23–29, on the website and in PDF and DOCX

## Files Changed
- `docs/ipc_key/23_class.md` … `29_class.md` — marking, legend line, 24 table rows bolded
- `tools/clean_markup.py`, `tools/markup_hook.py`, `scripts/generate_pdfs.py`, `scripts/generate_docx.py` — render `^^text^^`
- `kamma/edits/scripts/verify_key.py`, `kamma/audit/scripts/key_vs_ex.py`, `scripts/verify_docx_content.py` — ignore the marking when comparing
- `tests/test_clean_markup.py`, `tests/test_verify_key.py` — new tests
- `AGENTS.md`, `kamma/tech.md`, `kamma/edits/guide.md` — the reserved marker and the scheme
- `kamma/audit/decisions.md`, `kamma/audit/classes/class_24.md` — 23 decisions, audit row 24-55

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `kamma/audit/classes/class_23.md` … `class_28.md` | 25 quotes in open audit rows no longer match the keys | applying an old `Suggested` text could remove the new marking | recorded in `plan.md` → Leftovers |
| 2 | minor | `kamma/audit/classes/class_23.md` row 23-04, `kamma/audit/classes/index.md`, `kamma/drafts/key-syntax-underline.md` | still describe the marking as waiting | stale | left for the owner / finalize |
| 3 | nit | `handoff.md` | state was from before the review | misleads the next agent | fixed |
| 4 | nit | `extract_marking.py` | writes output even if its checks fail; describes a repeated word by its first occurrence (seen in G23) | one-off script, not to be run again; the final marking was checked separately | none |

Dismissed (CodeRabbit): `te` (class 27 Extra 1) and the dative compound (class 28 item 6) as object are owner decisions of 2026-12-30. `^^` inside code spans does not occur in `docs/`.

## Fixes Applied
- `handoff.md` state updated; two items added to `plan.md` → Leftovers. No code or course file changed.

## Test Evidence
- `uv run pytest` on test_clean_markup, test_markup_hook, test_generate_docx, test_generate_pdfs, test_verify_key → 123 passed; three of the five new tests seen to fail on broken code in a copy
- ruff check, ruff format, pyright, pyrefly (the 9 Python files of this thread) → pass
- Seven keys against HEAD, ignoring `*` and `^^` → identical text and line count
- Key sentences against the colours of `sources/IPC_Key_to_Exercises.docx`, separate script → differ only where a recorded decision says so
- Every changed line against the site (fresh build in a copy) and `docx_exports/ipc_key.docx` → same roles; no literal `^^` in web, DOCX or PDF text
- `verify_key.py` exit 0, ipc warnings 50; `key_vs_ex.py` same as the baseline apart from the marking; `decisions.py check` and `verify_docx_content.py` ok; `sbs_sync.py check --since HEAD` on the seven keys: 0 issues
- The steps of `web_preprocessing.sh`, run in a copy → change nothing
- CodeRabbit `--uncommitted --include-untracked` → 5 minor findings, see above

## Not Verified
- PDF styles: one page (class 28) looked at, not every line; the DOCX was not opened in Word
- Full test suite not run (the owner runs it)
- The local `site/` is older than the two last bold rows; the next build fixes that
- Waiting for the user: close audit row 23-04 and the index line for the keys?

## Verdict
PASSED
- Review date: 2026-12-30
- Reviewer: independent subagent, model: claude-opus-5-6
- Independence: full (separate context)
