## Thread
- **ID:** 20261128_shared_edit_guide
- **Objective:** Split the courses edit guide into a shared, repo-neutral `kamma/edits/common.md` (symlinked into study-tools) plus a local `guide.md` and `edit-all` skill in each repo.

## Files Changed
- C `kamma/edits/common.md` — new shared rules, steps, Model section, record, handoff (resume/postpone/drop, Decision for Pro), learnings, improvements; sibling note; quotative `ti`
- C `kamma/edits/guide.md` — local: scope, places, exercise sync, SBS sync for the courses, main↔Extra, course commands
- C `kamma/audit/audit-guide.md` — step 2 points to `common.md` → Rules; "keep in sync" removed
- C `kamma/edits/learnings.md`, `improvements.md` — repo-neutral headers; sibling note
- C `AGENTS.md` — Course Audits/Edits pointers; tool-neutral opening line; Pre-Completion lines fitted (4.1)
- S `kamma/edits/{common,learnings,improvements}.md` — symlinks (120000, staged)
- S `kamma/edits/guide.md` — new local pali-class guide
- S `.claude/skills/edit-all/SKILL.md` — new local skill (gitignored)
- S `AGENTS.md` — Pali-class Edits; no-line-numbers principle; opening line and Pre-Completion lines (4.1)
- S `README.md` — `kamma/edits/` line

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | S `kamma/edits/guide.md` → Places, sutta page | Named only "the Pāli paragraph"; many sutta pages (e.g. `sn-22/22-12.md`, `22-102.md`) also carry the whole sutta text above the first `---` | A Pāli change fixed in the sentence line could leave the top text out of sync | Fixed: row now names the line above the table and the full text at the top of the page |
| 2 | nit | C `common.md` → Model | "The Pro session … changes no files" but it writes the decision into `handoff.md` | Literal contradiction | Fixed: "changes no other files" |
| 3 | nit | C and S `guide.md` → Steps | Lists numbered 1, 2, 3, 5, 6 | Markdown renderers renumber them 1–5, so a rendered "4." is Verify files | Fixed: bullets labelled "Step N, …" |
| 4 | nit | C `kamma/audit/audit-guide.md` step 2 (shared with S) | `--sentence "<key sentence>"` | Courses wording in a shared file (pre-existing) | Fixed: `"<text sentence>"` |
| 5 | nit | C `common.md` → Steps 2, 6 | Bare `find`/`show` without `--group` | Inconsistent with the SBS sync rule; a bare re-check in S would search `class_*` and pass trivially | Fixed: `--group <group>` added to Step 2 `find`/`show` and Step 6 `find` |

CodeRabbit (`--type uncommitted`, C): 0 findings, but it reviewed only tracked files (untracked `common.md` and S files not covered).

## Fixes Applied
- Finding 1: one table cell in S `kamma/edits/guide.md`.
- Findings 2–5 (owner: "fix all nits"): `common.md` Model wording and `--group` in Steps 2/6; both guides' Steps as labelled bullets; audit-guide `<text sentence>`.

## Test Evidence
- Old guide (`git show HEAD:kamma/edits/guide.md`, 130 lines) read against `common.md` + C `guide.md` section by section (scope: whole old guide) → every rule present once; Step 1 "file:line" deliberately → "file, class, item"
- `sbs_sync.py {find,show,move,clear,set,replace,check} --help` from S (scope: every subcommand and flag named in both guides) → all exist; `--source` filters the group's own source column (read in `matching_ids`)
- `sbs_check.py --help`, `verify_key.py --help` (S) → `--since`, `--folder` exist
- Backtick-path `test -e` loop, both repos, `common.md` + `guide.md` → only expected misses (bare names under `kamma/edits/`, runtime `history/`/`backups/`/S `handoff.md`, globs, labelled courses examples seen from S, paths relative to `docs/6-pali-class/`)
- `grep -c "strong evidence for"` → 1 in `common.md`, 0 in both guides and audit guide; no "keep in sync" outside archive/draft/threads (both repos)
- `git check-ignore` (S) → handoff/history/backups/skill ignored; guide and three links not; `git ls-files -s` → 120000; `readlink CLAUDE.md` = `AGENTS.md`
- C skill md5 `2f04c61c…` unchanged; S AGENTS.md headings match the guide's "Rules in AGENTS.md" targets
- Sutta page structure scan (scope: all 58 pages under `suttas/`) → finding 1

## Not Verified
- SBS dry runs in `plan.md` not re-run (no script changes since).
- `edit-all` in a new S session's skill list (owner, manual).
- CodeRabbit did not see untracked files or S; those were reviewed by hand only.
- Per pages: structure checked on `per-03` only.

## Verdict
PASSED
- Review date: 2026-11-28
- Reviewer: Claude Opus 5.5 (fresh session, Claude Code; Phase 4.3)
