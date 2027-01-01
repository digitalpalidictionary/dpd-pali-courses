# Project Rules

Apply these in addition to your global instructions.

## Project: DPD Pāḷi Courses

This project contains materials for Pāḷi language courses, specifically the DPD Beginner Pāḷi Course (BPC) and the DPD Intermediate Pāḷi Course (IPC).

**CRITICAL: DATA PRESERVATION:** Never remove data from the `docs/` folder. Only rearrange content without any loss. This is the MOST essential principle of this repository.

## Project Principles
- **Clean Markdown Sources:** Keep `.md` files extremely user-friendly and focused on content. NEVER use raw HTML, special symbols like `&nbsp;`, or complex `<div>` wraps in the source files. All necessary formatting fixes or UI elements (like navigation buttons or table adjustments) MUST be implemented via scripts or build hooks.
- **Reserved ` / ` (stacked table cell):** in the six course folders a spaced slash `A / B` in a table cell is a line break: the build renders it as two lines (web, PDF and DOCX; implementation in `kamma/tech.md` → Clean markup conventions). A tight slash (`e/ay`, URLs) stays inline. So a spaced slash in a cell is never an inline separator. Alternatives in a cell are written ` / or / ` (e.g. `masc.nom.pl / or / masc.acc.pl` in `docs/bpc_key/10_class.md`).
- **Reserved `— ` (right-aligned attribution):** on every page (unlike ` / `, also in `docs/generated/`), a line starting with `— ` (em dash + space) that is its own paragraph is an attribution: the build right-aligns it (web, PDF and DOCX; implementation in `kamma/tech.md` → Clean markup conventions). Do not start any other paragraph with `— `.
- **Reserved `^^` (underline):** `^^text^^`, opened and closed on one line, is underlined on every page (web, PDF and DOCX; implementation in `kamma/tech.md` → Clean markup conventions).
- **Data Integrity:** All automated changes must be verified against original meaning and structure.
- **No line numbers in lasting documents:** course files change all the time, so guides, rules, skills and other kept documents never cite `file.md:123`. Name the file and, if needed, the class, item, word or quoted text.
- **Parity:** keep formatting and numbering (footnotes, lists) consistent across website, PDF and DOCX. A change to one of these formats is checked in all three.
- **Temporary files:** all temporary files, test fixtures and new script logs go in `temp/` (git-ignored), unless a guide names another place (e.g. `kamma/audit/scratch/`).

## Project Structure
- `docs/bpc/`: Beginner Pāḷi Course materials.
- `docs/bpc_ex/`: Beginner Pāḷi Course exercises.
- `docs/bpc_key/`: Beginner Pāḷi Course keys.
- `docs/ipc/`: Intermediate Pāḷi Course materials.
- `docs/ipc_ex/`: Intermediate Pāḷi Course exercises.
- `docs/ipc_key/`: Intermediate Pāḷi Course keys.

## GitHub (upstream repository)
- Unless otherwise specified the repository in question is https://github.com/digitalpalidictionary/dpd-pali-courses.

## Script Registry
If a script is intended to be run regularly (e.g., generators, verifiers, cleanup tools), it MUST be added to the project's root README.md with a brief explanation of how to use it.

## CLI Scripts (`scripts/cl/`)
All files placed in `scripts/cl/` MUST be made executable with `chmod +x` immediately after creation.

## Output & Debugging
- Use `tools/printer.py` for all script output: `pr.green_tmr("task")` → `pr.yes("ok")` on success (`green_tmr` keeps "ok" and the timing on the same line; plain `pr.green` adds a newline and never starts the timer), `pr.no(f"{n} files")` + `pr.amber(f)` per item on failure. Collect per-item warnings during the step and print them after `pr.yes`/`pr.no`, never between `green_tmr` and the result. No bare `print()`. Shell scripts have no `echo` step labels. (Same rule in `../sasanarakkha/study-tools/AGENTS.md` → Python Coding Standards and `../dpd-db/AGENTS.md` → Tools/printer.py; change all three.)
- Use `icecream` (`from icecream import ic`) for debug output, not `print()`.

## Key Verification
- Before any commit touching `docs/bpc_key/`, `docs/bpc_ex/`, `docs/ipc_key/` or `docs/ipc_ex/`, run `uv run python kamma/edits/scripts/verify_key.py`; it must exit 0. `--dpd` is optional, local-only and advisory. The `verify-key` pre-commit hook and both GitHub workflows run it too.
- Run `bash scripts/web_preprocessing.sh` before any commit that touches `docs/`: both workflows stop if pre-processing would change a file there.
- The DPD layer is `kamma/edits/scripts/dpd_check.py`. It and `sbs_sync.py` are shared: edit them here; they are linked into study-tools (`../sasanarakkha/study-tools`).

## Course Audits (`kamma/audit/`)
- To audit a class or apply audit findings, use the `audit` skill, i.e. follow `kamma/audit/guide.md`. Default models: apply modes on Sonnet, audits on Opus (details in `kamma/audit/audit-guide.md` → Models). The owner's decisions are in `kamma/audit/decisions.md`.
- Shared files: `kamma/audit/audit-guide.md`, `kamma/audit/decisions.md` (one file for both repos), `kamma/audit/scripts/` and the agents `.claude/agents/audit-reader.md` and `audit-checker.md` live here and are linked into study-tools (`../sasanarakkha/study-tools`); edit them here. `kamma/audit/guide.md`, `classes/` and the `audit` skill (`.claude/skills/audit/`) are local to each repo (study-tools has `units/` in place of `classes/`).
- Audits are read-only (findings lists, never edit `docs/`). Follow `kamma/audit/audit-guide.md` (process, row format, categories, limits). Output: one file per class, `kamma/audit/classes/class_NN.md` (lesson pages, key and exercise together), and `kamma/audit/classes/index.md` (decisions for the owner, last audit per class). How rows are approved: `kamma/audit/audit-guide.md` → Modes. Old audits are in `kamma/archive/audit/`; work in progress and handoff state in `kamma/audit/scratch/STATE.md`.
- DPD check of a suspicious form before it is reported: `kamma/audit/audit-guide.md` → Process.
- SBS sync rules (backup and re-check after a write, "not in SBS" search) live in `kamma/edits/common.md`.
- Translation brackets: `kamma/edits/common.md` → Rules, Supplied words in square brackets.

## Course Edits
- Any owner-requested change to course material, also inside a kamma thread (key, exercise, translation, lesson page, main ↔ Extra move, SBS sync of a change) or applying approved audit fixes: use the `edit-all` skill, i.e. follow `kamma/edits/guide.md`. The owner's decisions go to `kamma/audit/decisions.md`.
- The guide links to rules in this file by name and section (guide → Rules in AGENTS.md): data preservation, clean Markdown, reserved ` / ` and `— `, no line numbers, key verification. When you rename, move, add or remove one of these rules, update those links.
- Shared files: `kamma/edits/common.md` (rules and steps for both repos, record of decisions, maintenance), `improvements.md` and the gitignored `feedback.tsv` (suggestions from the forms) live here and are symlinked into study-tools (`../sasanarakkha/study-tools`); edit them here. `kamma/edits/guide.md` and the `edit-all` skill are local to each repo. When you improve this skill, check whether the sibling skill in study-tools needs the same change (see `common.md`).

## Script improvement (`kamma/improve/`)
- To review our own scripts or apply the saved suggestions, use the `pipeline-improvement` skill, i.e. follow `kamma/improve/guide.md`.
- Shared files: `kamma/improve/guide.md`, `kamma/improve/lessons.md` and `kamma/improve/scripts/` live here and are symlinked into study-tools (`../sasanarakkha/study-tools`); edit them here. `kamma/improve/log.md`, `ideas.md`, `suggestions/` and the skill (`.claude/skills/pipeline-improvement/`) are local to each repo.

## Sutta Links
- Sutta and Vinaya references: `kamma/edits/common.md` → Rules, Sutta links. The mapping from reference to link: `kamma/tech.md` → Sutta links.

## Sibling scripts in study-tools
The sibling repo `../sasanarakkha/study-tools` has its own versions of some scripts. After a serious change (bug fix, new check, changed behaviour) to a script listed here, tell the owner and suggest the matching change there; don't edit study-tools without approval.

- **Same name in `scripts/`:** `check_sutta_links.py`, `generate_docx.py`, `generate_indexes.py`, `generate_mkdocs_yaml.py`, `generate_pdfs.py`, `web_preprocessing.sh`
- **Different name (courses ↔ study-tools):** `scripts/fixing_tables.py` ↔ `scripts/fix_pali_tables.py`; `scripts/compare_md_sources.py` ↔ `scripts/compare_pali_sources.py`; `kamma/edits/scripts/verify_key.py` ↔ `scripts/verify_key.py`
- **Same hook, different folder scope:** `tools/markup_hook.py`
- **Real file in both repos, home here:** `tools/clean_markup.py`, `tools/printer.py`, `scripts/fix_heading_hierarchy.py`, `scripts/verify_pdf_content.py`, `scripts/grammar_check.py`, `scripts/rewrite_english.py`. Edit them here; study-tools takes the committed version at its next commit, through its `scripts/sync_shared_files.py`.
- **Shared by symlink, real file here:** `kamma/edits/scripts/` (dpd-db, `../dpd-db`, links it too), `kamma/audit/scripts/`, `kamma/improve/scripts/`

## Useful Links
- [GitHub Project](https://github.com/orgs/digitalpalidictionary/projects/2)

## Pre-Completion Validation (MANDATORY)

**Before reporting ANY Python code changes as complete, run ALL of:**

1. `uv run ruff check --fix <file>`
2. `uv run ruff format <file>`
3. `uv run pyright <file>`
4. `uv run --with pyrefly pyrefly check --min-severity warn <file>`
5. `uv run pytest tests/test_<feature>.py -v` (for affected tests)

**Do NOT report completion until all checks pass.** This is non-negotiable. Do not skip or defer these. Pyrefly warnings count as failures unless explicitly approved by the user. Type safety is mandatory, not optional.
- **Never skip the pre-commit hooks** (e.g. with `--no-verify`). Fix what they report, then commit again.
- **Verification:** Write tests for accurate data output (not UI components). Update the README when a regularly run script is added or changed (see Script Registry).
- **Research:** Search the web for framework/OS quirks.
