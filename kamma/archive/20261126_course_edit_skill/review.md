## Thread
- **ID:** 20261126_course_edit_skill
- **Objective:** Make `kamma/edits/guide.md` the single home for course-edit rules and steps, with a pointer-only `edit-all` skill and pointers from the old places.

## Files Changed
- `kamma/edits/guide.md` — guide: scope, start of session (4 files, warning, resume, backup cleanup), places, rules, one owner gate, Steps 1–7, record/restore, handoff (with "Noticed in docs/"), learnings, improvements
- `kamma/edits/learnings.md`, `kamma/edits/improvements.md` — tracked headers; `kamma/edits/handoff.md` — local empty template
- `.claude/skills/edit-all/SKILL.md` — local pointer skill (gitignored)
- `.gitignore` — ignores `kamma/edits/{handoff.md,history/,backups/}`
- `AGENTS.md` — line number dropped, Concurrent Exports removed, "No line numbers" rule, SBS bullets → pointer, new `## Course Edits`, script paths
- `kamma/audit/{bpc-key,ipc-key,ipc}-audit.md` — GOLDEN RULE bodies → one pointer line; script paths
- `kamma/audit/audit-guide.md` — sync link on the DPD example rule; script paths
- `kamma/edits/scripts/{sbs_sync,dpd_lookup,verify_key}.py` — `git mv` (R); `verify_key.py` root → `parents[3]`; `sbs_sync.py restore` added
- `README.md`, `kamma/tech.md`, `pyproject.toml` (pyrefly search-path) — new paths, `### Course Edits` section, restore line

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `kamma/edits/guide.md` → Start of session step 4 | Said "except any the handoff still names", but the `find … -delete` command excludes nothing | The agent would follow the command and delete a backup the open edit still needs | Skip the step when the handoff names a backup |
| 2 | minor | guide → Steps → 6 Apply SBS | "Never overwrite an existing backup", but `> file` overwrites | A rerun of Step 6 after a partial apply would replace the pre-edit backup with post-edit rows | `test -e <file> && echo "BACKUP EXISTS" \|\| sqlite3 … > <file>`; on that message, stop and ask |
| 3 | nit | `kamma/audit/audit-guide.md` → Process step 2 (CodeRabbit) | The shared audit guide now points at `kamma/edits/scripts/dpd_lookup.py`, which is not in the shared `kamma/audit/scripts/` symlink | study-tools cannot run the lookup | Accepted (spec item 11); fixed by a later study-tools thread |
| 4 | nit | guide → Steps → 1 | Asks for `file:line` per affected sentence | Line numbers only go into chat and the gitignored history log, not a lasting doc | Not changed |
| 5 | nit | `spec.md` → How we'll know it's done | `git status` list and sync-link counts predate the owner follow-ups | Out-of-date checklist | Superseded by the plan.md Verification record; not changed |

CodeRabbit raised two more points, both disproved: `sbs_index` is not UNIQUE (schema has only `PRIMARY KEY (id)`, no other index), so restoring swapped indices cannot hit a constraint error; `tests/test_verify_key.py` loads the script by path (no `scripts.verify_key` import), 65 pass.

## Fixes Applied
- Findings 1–2 fixed in `kamma/edits/guide.md`. Guard tested in zsh and fish with the real DB (read-only): a new file gets 2 rows × 38 cols of valid JSON; an existing file is left as it was and prints `BACKUP EXISTS`.

## Test Evidence
- `uv run python kamma/edits/scripts/verify_key.py` (whole project, from the repo root and from `/tmp`) → exit 0
- `uv run pytest tests/test_verify_key.py` (65), `tests/test_sbs_sync.py` (31, including 4 restore tests on a fixture DB), `tests/test_dpd_lookup.py` (6), one file per call → pass
- ruff check, ruff format --check, pyright (0/0/0), pyrefly (0) on the 3 moved scripts → pass
- `sbs_sync.py check docs/bpc_key/9_class.md --since HEAD` (one key file, real DB) → 0 issues; `restore --help` → OK
- Old-path `git grep` (all tracked files except `kamma/archive/` and `kamma/lessons.md`) plus grep of `kamma/edits`, `tests`, the skill → no hits
- `git check-ignore -v` → handoff.md, history/, backups/ ignored; guide.md, learnings.md, improvements.md not ignored. `readlink CLAUDE.md GEMINI.md` → AGENTS.md ×2. `git status --short docs/` → empty
- `coderabbit review --agent --base main --type uncommitted` (tracked files only; it cannot see the untracked guide, learnings and improvements files) → 3 findings, handled above

## Not Verified
- `restore --apply` against the real DB: only the fixture tests and the earlier real-DB dry run (ids 1364, 7791) ran it.
- `edit-all` showing up in a new session's skill list (owner, manual).
- No real edit has been run through the guide (out of scope).
- study-tools breakage (accepted; next thread there).
- Draft coverage (3.1) cannot be re-checked: the draft was untracked and has been deleted.
- The guide text was read in full; the reviewer did not re-compare the 35 removed GOLDEN RULE lines (the previous review did; the owner rewrote some since, see plan.md Verification record).

## Verdict
PASSED
- Review date: 2026-11-26
- Reviewer: Claude Opus 5.5 (fresh session after /clear; no subagent)
