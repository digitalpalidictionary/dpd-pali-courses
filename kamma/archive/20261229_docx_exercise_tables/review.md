# Review: Word exercise tables and the licence notice (ref #14)

GitHub issue: https://github.com/digitalpalidictionary/dpd-pali-courses/issues/14

## Summary
Exercise Word tables have full borders and fixed widths (R1, R2). Page footers with the licence are gone (R3). Course books and the website show the licence only on the About page; other files once, on the first page (R4).

## Files changed
`scripts/generate_docx.py`, `scripts/generate_pdfs.py`, `scripts/generate_mkdocs_yaml.py`, `tools/license_notice.py`, `identity/extra.css`, `README.md` (one paragraph; the file also holds other work), `kamma/tech.md` (one line; also holds other work), `tests/test_generate_docx.py`, `tests/test_generate_pdfs.py`.

## Findings
| Severity | Finding | State |
| --- | --- | --- |
| major | `bpc` and `ipc` books said the licence twice | fixed (R4) |
| minor | licence tests missed the books and the PDF | fixed |
| minor | stale comment in `tools/license_notice.py` | fixed |
| nit | plan leftovers out of date | fixed |
| nit | `TBL_PR_ORDER` lists more tags than occur | left, harmless |

CodeRabbit: `scripts` no findings (also after R4); `identity` one question whether PDFs keep a notice, yes. `tests` not sent (holds other work).

## After the review (R5)
The website footer is one link, "Please read the license", to the About page, with no tool credit (`identity/partials/copyright.html`, new). Checked by the implementer only: 3 tests passed, link followed in a temp build. No independent review, no CodeRabbit.

## Test evidence
- `tests/test_generate_docx.py`, `test_generate_pdfs.py`, `test_generate_mkdocs_yaml.py`: 32 passed. Ruff, pyright, pyrefly clean.
- `bpc`, `ipc` PDF and Word built after R4: licence once each. Website built to a temp folder: licence only on the About page.
- Exercise files: 487 and 342 tables, all with six borders and total 9228; text unchanged.
- Owner saw `ipc_ex` in Google Docs: "Ok looks good. Pls continue".

## Not Verified
- Microsoft Word, A4 printing.
- R4 was not seen by an independent reviewer and not yet by the owner.
- `vocab.docx`, `abbreviations.docx` not built.

## Verdict
PASSED
- Review date: 2026-12-29
- Reviewer: independent subagent (model: Opus) for R1 to R3; same session as implementer for R4
- Independence: full for R1 to R3, reduced for R4
