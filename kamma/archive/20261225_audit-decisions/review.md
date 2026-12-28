## Thread
- **ID:** 20261225_audit-decisions
- **Objective:** one file for the owner's decisions, used by edits and audits, and one skill (`course-audit`) for auditing and applying. GitHub issue #6.
- **Range reviewed:** 717242e2, b848568f, adf4f81d, ad468eec (base 7ab03b9a), not pushed.

## Files Changed
- `kamma/audit/decisions.md` — new, 397 decisions in 30 sections (399 after the review)
- `kamma/audit/guide.md`, `kamma/audit/improvements.md` — new, local guide and list of improvements
- `kamma/audit/audit-guide.md` — models, modes, English rows, bulk rule
- `kamma/audit/classes/` — rows applied or corrected, class 17 audited again, index without counts
- `kamma/edits/guide.md`, `common.md`, `improvements.md`, `AGENTS.md`, `README.md` — record of decisions, pointers
- `docs/` — 115 files: class 17 (one by one) and the bulk round of classes 1–22 (421 rows)
- `.claude/`, `.opencode/` (not in git) — skill pointers, `audit-reader` and `audit-checker` agents
- `kamma/drafts/audit-system.md` — deleted with the owner's yes

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | major | `bpc_key/11_class.md`, `ujū` and `suhujū` | One new footnote shared by two words | `renumber_footnotes.py` runs in every release and needs one definition per reference: `suhujū` got a number with no footnote (site, PDF) and no mark (DOCX) | Fixed: a definition for each |
| 2 | minor | `bpc_key` classes 11, 13; `ipc_key` class 16 | New footnotes 9, 10, 11 reused numbers of classes 13, 14, 17 | A DOCX built without the preprocessing shows another word's footnote; the release repairs it | Fixed: next free numbers |
| 3 | minor | `decisions.md` | 7 decisions still said "open audit row until applied" after the bulk round | A later run looks for rows that do not exist | Fixed; 4 others are still true (classes 23–28) |
| 4 | minor | `bpc_ex/8_class.md`, `loke` | Row 08-33 took out the plural tag but left its gloss `worlds`; `n` is the last short tag | Tag and gloss disagree | Fixed after the owner's yes: `noun`, "in the world" |
| 5 | minor | `class_15.md` row 15-15; `index.md` question 4 and class 17 line | Out of date after the bulk round and the commit | Points at places already settled; "uncommitted changes" cannot be diffed | Fixed |
| 6 | minor | commits 717242e2, adf4f81d (also 7ab03b9a, before the thread) | `Co-Authored-By: Claude` lines | Against the owner's rule; not pushed yet | Accepted. Owner, 2026-12-27: "not a problem" |
| 7 | nit | `audit-guide.md`, `AGENTS.md` | Said that the index holds counts | The plan took them out | Fixed |
| 8 | nit | dpd-db `a_masc.tsv`, 7 rows of `brāhmaṇa` | "Brahman"; the courses now say "brahmin" | Anki deck and course differ | Fixed after the owner's yes (English and Russian; not committed in dpd-db) |

## Fixes Applied
- Findings 1, 2, 3, 5 and 7. In `docs/` only footnote numbers and one repeated definition changed (rule: sure E rows need no approval).
- Findings 4 and 8 after the owner's yes (2026-12-27); both are in `decisions.md`.
- Two points for later in `kamma/edits/improvements.md` (footnotes) and `kamma/audit/improvements.md` (notes that go out of date).

## Test Evidence
- Whole `docs/` diff of the thread read (115 files); the bulk edits rebuilt from the approved list equal the commit, except for blank lines (421 rows, 104 files) → pass
- `verify_key.py` (all keys) → exit 0; `verify_rows.py` (29 class files) → OK 1020, FAIL 0
- `sbs_sync.py check --since 7ab03b9a` (all 22 changed key files) → 0 issues
- `test_verify_key.py`, `test_sbs_sync.py`, `test_markup_hook.py` → 120 passed
- Builds in a scratch copy. Before the fixes, without preprocessing: site, PDF and DOCX of all 6 folders, `verify_pdf_content.py` → pass (this check does not see findings 1 and 2). After the fixes, in the release order (preprocessing first): site, PDF of `bpc_key`, DOCX of both keys → pass, all 4 new footnotes there
- `mech_checks.py --folder-footnotes` on both keys → 13/13 and 93/93
- `test_renumber_footnotes.py` 8 failed, `test_generate_docx.py` 3 failed → older than this thread: the tests do not match the current scripts, and no script changed here

## Not Verified
- CodeRabbit: rate limit on the first try (24 minutes to wait), no result; not tried again.
- "No open row goes against a decision": tested by script for the 111 decisions that name a refused form; for the others only the thread's own check (`check.md`, Opus) stands.
- Sources of the decisions (dates, the owner's words): taken from `check.md`, not checked again.
- New glosses and translations: read in the diff, 14 words looked up in DPD, not every one.
- The skill in opencode; the skill in study-tools (not part of this thread).
- The spec has no numbered request lines, so there is no line-by-line result. "Done when" is met; the owner accepted one gap (the Opus reader saved only at the end).

## Verdict
PASSED
- Review date: 2026-12-27
- Reviewer: Claude Code, fresh session, model: Opus 5.6
- Independence: full (separate context). The review fixes were made and checked in the review session itself.
