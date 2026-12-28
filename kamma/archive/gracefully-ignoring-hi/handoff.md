# Handoff — make the build toolchain tolerate a missing `docs/bpc_hi*`

Status: **diagnosed, nothing fixed.** No `spec.md`, no `plan.md`, no code change. Next step: decide between options 1–3 below and implement.
Opened: 2026-11-14, on `main` at commit `fa61c24`.
Trigger: the owner deleted `docs/bpc_hi/`, `docs/bpc_hi_ex/`, `docs/bpc_hi_key/` on `main` because the Hindi work now lives on the `hindi` branch. The folders are gone; the tooling still assumes they are there.

## The problem in one sentence

Every build entrypoint (site, PDF, DOCX, both CI workflows) runs `scripts/generate_mkdocs_yaml.py` first, and that script calls `os.listdir('docs/bpc_hi')` unconditionally, so **it raises `FileNotFoundError` and the whole build chain dies at step 1** — on a repo whose English courses are perfectly fine.

## What was deleted (verified)

| folder | files |
| --- | --- |
| `docs/bpc_hi/` | 105 |
| `docs/bpc_hi_ex/` | 16 |
| `docs/bpc_hi_key/` | 16 |
| **total** | **137 tracked files** |

- All 137 were tracked and committed (no uncommitted or untracked content was inside; `git status` for those paths was empty before deletion). Deleted with `rm -rf`, so the deletion sits unstaged in the working tree as 137 `D` entries. Nothing has been committed.
- Recovery: `git checkout fa61c24 -- docs/bpc_hi docs/bpc_hi_ex docs/bpc_hi_key`.
- The same 137 files exist on `origin/hindi`. **But `origin/hindi` is not a superset** — see "Where the Hindi work actually lives" below.

## Where the `bpc_hi` assumption is hardcoded

Grep scope: `scripts/`, `tools/`, `.github/`, `identity/`, `docs/`, root configs. `.venv/` excluded.

### A. Hard failure — crashes when the folders are missing

| file:line | what |
| --- | --- |
| `scripts/generate_mkdocs_yaml.py:40` | `os.listdir(base_dir)` in `build_class_nav()` — the first raise site |
| `scripts/generate_mkdocs_yaml.py:178` | three calls: `build_class_nav('docs/bpc_hi')`, `build_file_nav('docs/bpc_hi_ex')`, `build_file_nav('docs/bpc_hi_key')` — all three raise; `build_file_nav` via `get_files_sorted()` → `os.listdir` at line 29 |
| `scripts/generate_mkdocs_yaml.py:175` | `exclude_docs: '/bpc_hi/\n/bpc_hi_ex/\n/bpc_hi_key/\n'` — harmless by itself |

These two `os.listdir` calls are the only places in the whole toolchain that require a course directory to exist. Everything else either skips the missing folder or degrades to an empty list.

### B. Silently tolerant — carries 3 dead entries, no behaviour change

| file:line | what happens now |
| --- | --- |
| `scripts/generate_indexes.py:97-99, 251-253` | `if not section_path.exists(): continue` — the `bpc_hi*` section names and the `index_names` display names are simply never hit |
| `scripts/generate_pdfs.py:36-38, 502-504` | `FOLDER_NAMES` + folder list; `f_by_dir['bpc_hi']` stays `[]` and `main()` skips empty folders (`if not files: continue`, line 691) |
| `scripts/generate_docx.py:27-29, 201` | same pattern, `if not files: continue` at line 328 |
| `scripts/generate_docx.py:120, 348-349` | `'bpc_hi'` in the `about`/`literature` front-matter tuples — never reached |
| `scripts/verify_pdf_content.py:83-85` | `volumes` dict; loop does `if not os.path.exists(pdf_path): continue` |
| `scripts/verify_docx_content.py:102` | folder list; `if os.path.exists(docx_path)` guard |
| `scripts/verify_numbering.py:100` | PDF name list; missing PDF → `continue`, and `glob('docs/bpc_hi/**/*.md')` returns `[]` |
| `scripts/check_renumber.py:54` | target list; `if not os.path.exists(d): continue` |
| `scripts/renumber_footnotes.py:123` | target list; `if not os.path.exists(d): continue` |
| `tools/nav_hook.py:57-60` | regex `bpc_hi/class_(\d+)` against `page.file.src_path` — can never match now; dead branch |

### C. Documentation and CI config that still describe the folders

| file:line | what |
| --- | --- |
| `.github/workflows/deploy_site.yaml:13-15` | `paths: '!docs/bpc_hi/**'` etc. — no-ops now that the paths never appear |
| `.github/workflows/release_class.yaml:10-12` | same three negations |
| `justfile:8-17` | `hindi:` recipe — dies on its first line (`generate_mkdocs_yaml.py`) |
| `README.md:14` | `bpc_hi/`, `bpc_hi_ex/`, `bpc_hi_key/`: Hindi translation … done on the `hindi` branch |
| `README.md:96-100` | `just hindi` section, `pdf_exports/bpc_hi*.pdf` |
| `kamma/tech.md:52` | mirror-folder description |
| `kamma/tech.md:68` | translator build notes (`just hindi`) |
| `kamma/tech.md:78-82` | 5-step "how to publish Hindi" checklist |
| `identity/extra.css:384, 392` | `body.bpc_hi_ex`, `body.bpc_hi_key` selectors — dead but harmless |
| `identity/dpd-pdf-fonts.css:38` | Noto Sans Devanagari `@font-face` block — only the Hindi PDFs need it; the TTFs are vendored in `identity/fonts/` |

### D. Confirmed *not* affected

- `scripts/verify_key.py:16-17` — covers `bpc`/`ipc` only. The mandatory pre-commit key check is unaffected.
- `docs/**/*.md` — zero mentions of the Hindi folders or of "Hindi" (checked `docs/*.md` by name and by Devanagari script). No dead links in the site content.
- `docs/downloads.md` — no Hindi PDF links.
- `scripts/cl/pali-build-pdf-doc` — no `hi` literal; it inherits the break through `pdf_preprocessing.sh`.
- `kamma/**/*.py` — no `bpc_hi` references.

## The failure chain

```
scripts/cl/pali-build-pdf-doc  ->  scripts/pdf_preprocessing.sh:7   -> generate_mkdocs_yaml.py  CRASH
just hindi                     ->  (line 10)                        -> generate_mkdocs_yaml.py  CRASH
.github/workflows/deploy_site.yaml   "Run pre-processing" -> scripts/web_preprocessing.sh:7 -> CRASH
.github/workflows/release_class.yaml "Run web pre-processing" / "Run pre-processing"        -> CRASH
```

Both shell scripts use `set -e`, so the first non-zero exit aborts the rest. Reproduction (run from the repo root):

```bash
uv run python -c "import scripts.generate_mkdocs_yaml"
# FileNotFoundError: [Errno 2] No such file or directory: 'docs/bpc_hi'
```

Consequence: as soon as this deletion is committed and pushed, **`deploy_site` goes red and the site stops deploying, and `release_class` stops cutting releases** — for reasons unrelated to the English courses. This is the urgent part; it is a CI outage, not a cosmetic wart.

## What is *not* broken

`uv run mkdocs build --site-dir <tmp>` succeeds today (verified 2026-11-14, 15.7 s, no warnings). `mkdocs.yaml` is gitignored (`.gitignore:32`) and was regenerated on the previous run, so the copy currently on disk still contains 140 `bpc_hi*` lines under `extra.unpublished_nav` and the 3 `exclude_docs` patterns. Those are inert: `unpublished_nav` is not `nav`, and `exclude_docs` only excludes. That is why the site builds but the *generator* crashes.

## Where the Hindi work actually lives (important before deleting anything else)

`origin/hindi` is an **old fork of `main`**, not a superset.

| | `main` before deletion | `origin/hindi` |
| --- | --- | --- |
| files in `docs/bpc_hi*` | 137 | 137 |
| files containing Devanagari | 0 (English base only) | 46 (real translation) |
| files with the dead `find.dhamma.gift` host | 0 | **58** |
| files with `s.dhamma.gift` | 58 | 0 |
| `scripts/verify_key.py` | present | absent |
| `scripts/check_sutta_links.py`, `rewrite_sutta_links.py` | present | absent |

`git diff main origin/hindi -- docs/bpc_hi*` = 106 changed files. So:

- Nothing translated was lost by the deletion (the translation only ever existed on `origin/hindi`).
- But `main`'s copy carried fixes the Hindi branch does not have: the sutta-link rewrite (`74cb997`, closes #9), the class-8 absolutive fix (`b8fa263`), plus whatever the footnote/heading/table pre-processing has done over time.
- Whoever picks up `hindi` must rebase or merge `main` into it, or it will reintroduce 58 files of dead links to `find.dhamma.gift`. Out of scope for this thread, but it should not be forgotten.

## Options

### Option 1 — guard the generator (recommended, smallest and merge-safe)

Add an existence check where the directories are read, so the Hindi config survives on `main` but yields nothing when the folders are absent:

```python
def get_files_sorted(directory):
    if not os.path.isdir(directory):
        return []
    ...

def build_class_nav(base_dir):
    if not os.path.isdir(base_dir):
        return []
    ...
```

Both are needed: `build_class_nav` raises on its own `os.listdir` (line 40) and `build_file_nav` raises through `get_files_sorted` (line 29). For the `unpublished_nav` entry at line 178, either let the empty lists through — they are only read by the PDF/DOCX generators, which already skip empty folders — or drop the whole entry when all three navs are empty, which keeps `mkdocs.yaml` clean.

- Size: ~5 lines. No data touched. No `docs/` change.
- Merge behaviour: `hindi` branch keeps the folders, `main` keeps the config → merge of `hindi` into `main` restores both with no conflict, and the guard keeps working.
- Cost of getting it wrong: the site silently loses the Hindi nav if the folders ever reappear *and* the guard is wrong — covered by a test.

### Option 2 — strip every `bpc_hi` reference from `main`

Delete the config entry, both `exclude_docs` patterns, the `FOLDER_NAMES`/folder-list entries in `generate_pdfs.py` and `generate_docx.py`, the `generate_indexes.py` section + display names, the `verify_*` entries, the `justfile` recipe, the two workflow path negations, the CSS selectors, and the README/`kamma/tech.md` text.

- Size: ~20 files, touches CI config and docs.
- Merge behaviour: **guaranteed conflicts** when `hindi` is merged back, because that branch still has all of it. Every stripped line comes back as a conflict.
- Only correct if the owner intends `hindi` to be a permanent, never-merged side branch.

### Option 3 — revert the deletion

Restore the 137 files and keep `main` as the single source of truth; drop the `hindi` branch instead. Simplest of all, but contradicts the owner's decision to move the translation out of `main`.

The thread title ("gracefully ignoring hi") points at option 1. Recommendation: **option 1 plus a regression test** — `tests/test_generate_mkdocs_yaml.py::test_build_class_nav_missing_dir` asserting a missing directory yields `[]` instead of raising, and one asserting a present directory still produces the same nav as today.

## Constraints for the fix

- Do not touch `docs/`. This thread is about tooling only. (Project rule: never remove data from `docs/`.)
- The site build must stay green: `uv run mkdocs build --site-dir /tmp/mkdocs-check`.
- `mkdocs.yaml` is generated and gitignored — fix the generator, never the artifact. Do not hand-edit `mkdocs.yaml`.
- Python validation set, all of it, before reporting done: `ruff check --fix`, `ruff format`, `pyright`, `pyrefly check --min-severity warn`, and the targeted `pytest` file. Never a bare `uv run pytest` (memory rule).
- Any new regularly-run script goes in the README script registry (project rule). A test file under `tests/` does not.
- `scripts/generate_mkdocs_yaml.py` output is consumed by `generate_pdfs.py` and `generate_docx.py` via `extra.unpublished_nav`; verify an English-only build still produces identical `bpc*`/`ipc*` PDFs and DOCX containers after the change (content equality, not byte equality — timestamps differ).
- Decide explicitly whether `just hindi` should fail loudly ("hindi sources not present on this branch") or vanish. Failing with a clear message is friendlier than a traceback; a `just` recipe cannot easily be conditional.
- Do not commit. The owner commits.

## Open questions for the owner

1. Is `hindi` to be merged back into `main` eventually, or does it stay a separate publishing track? (This decides option 1 vs option 2.)
2. Should `just hindi` remain on `main` at all? If yes, should it print a clear "sources are on the `hindi` branch" message instead of crashing?
3. Should `identity/extra.css` `bpc_hi*` selectors and the Noto Devanagari fonts stay? Recommendation: **keep** — zero runtime cost, and they are needed the moment the branch merges back.
4. Should the `docs/bpc_hi*` path negations stay in the two workflows? Recommendation: **keep** — they cost nothing and are needed again after the merge.

## Not done / not verified

- No fix applied. `generate_mkdocs_yaml.py` still crashes; both CI workflows would fail on the next docs push.
- `scripts/web_preprocessing.sh` and `scripts/pdf_preprocessing.sh` were **not** run end to end: they mutate `docs/` (footnote renumbering, heading normalisation, table fixing, dead-link cleanup) and the working tree already holds 137 staged-in-worktree deletions. The failure was confirmed at step 1 in isolation instead.
- A full English PDF + DOCX build was not run after the deletion. Code inspection says the folder lists degrade to empty, but that is documented, not measured.
- The `hindi` branch staleness (58 files with dead sutta links) was measured, not fixed.
- Untouched and unrelated: `kamma/threads/` itself is untracked (`?? kamma/threads/`, present in `git status` before this file was written). Do not stage or commit it without asking.
