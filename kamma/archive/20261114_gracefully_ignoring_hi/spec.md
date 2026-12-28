# Spec — tolerate missing `docs/bpc_hi*` folders in the build scripts

## Overview
`docs/bpc_hi/`, `docs/bpc_hi_ex/` and `docs/bpc_hi_key/` were deleted on `main` (Hindi work lives on the
`hindi` branch, which is out of scope). Every `bpc_hi*` reference in the tooling stays as it is. The only
requirement: any script that now breaks because those folders are missing must skip them quietly and carry on.
When a user explicitly asks a generator for a Hindi folder, it says the sources are not on this branch.

Thread type: bug fix (CI outage). Source: `kamma/threads/gracefully-ignoring-hi/handoff.md` (DeepSeek handoff),
trimmed to this scope.

## Current behaviour (verified 2026-11-14, with the folders deleted)
- `uv run python scripts/generate_mkdocs_yaml.py` → `FileNotFoundError: 'docs/bpc_hi'` at
  `build_class_nav()` (`os.listdir(base_dir)`, line 40). `build_file_nav('docs/bpc_hi_ex')` would fail the
  same way through `get_files_sorted()` (`os.listdir`, line 29). The config dict is built at module level
  (line 178), so the script dies before it writes `mkdocs.yaml`.
- This script runs first in `scripts/web_preprocessing.sh`, `scripts/pdf_preprocessing.sh` (both `set -e`),
  `just hindi`, and both CI workflows (`deploy_site.yaml`, `release_class.yaml`). So the whole build stops at step 1.

## Sweep: every `bpc_hi` reference in `scripts/`, `tools/`, `.github/`, `justfile`
| script | with folders missing | how verified |
| --- | --- | --- |
| `scripts/generate_mkdocs_yaml.py` | **crashes** | ran it |
| `scripts/check_renumber.py` | skips (`if not os.path.exists(d): continue`) | ran it: ok |
| `scripts/renumber_footnotes.py` | skips (same guard, line 128) | read the code; not run because it writes to `docs/` |
| `scripts/generate_indexes.py` | skips (`section_path.exists()` guards, lines 101, 256) | read the code; not run because it writes to `docs/` |
| `scripts/generate_pdfs.py` | `bpc_hi*` lists stay empty → `if not files: continue` | ran `generate_pdfs.py bpc_hi --html-only`: exit 0, no output |
| `scripts/generate_docx.py` | same | ran `generate_docx.py --folder bpc_hi`: exit 0, no output |
| `scripts/verify_pdf_content.py` | skips missing PDFs; dir walk of a missing folder yields nothing | ran it: ok (exit 0) |
| `scripts/verify_docx_content.py` | guarded by `os.path.exists(docx_path)` | ran it: exit 0; 2 failures on `bpc.docx` that have nothing to do with Hindi (stale export, see below) |
| `scripts/verify_numbering.py` | skips missing PDFs; glob of a missing folder → `[]` | ran it: exit 0 |
| `tools/nav_hook.py` | a regex that can no longer match; dead branch, no crash | read the code |
| workflows' `!docs/bpc_hi/**` path filters, `justfile` | config only, no crash by themselves | read |

Conclusion: `generate_mkdocs_yaml.py` is the only script without the skip pattern. Every other script
already has it.

## What it should do
1. `get_files_sorted(directory)` returns `[]` when `directory` is not a directory.
2. `build_class_nav(base_dir)` returns `[]` when `base_dir` is not a directory.
3. The `unpublished_nav` / `exclude_docs` entries for `bpc_hi*` stay in the config unchanged. With the folders
   missing they hold empty lists. That is harmless: the only readers are `generate_pdfs.py`, `generate_docx.py`
   and `verify_docx_content.py`, which walk the nav and skip empty folders.
4. With the folders present (e.g. after merging `hindi`), the output is identical to today's.
5. For testability, the final `mkdocs.yaml` write moves under `if __name__ == "__main__":`. Today, importing
   the module overwrites `mkdocs.yaml`. Nothing imports it (checked with grep); everything calls it as a script.
6. `scripts/generate_pdfs.py` and `scripts/generate_docx.py`: when a folder is requested explicitly
   (`generate_pdfs.py bpc_hi`, `generate_docx.py --folder bpc_hi`) and `docs/<folder>` is not a directory, print
   `<folder>: sources not on this branch — skipped` via `pr.amber` and exit 0. Runs that build all folders (CI,
   `scripts/cl/pali-build-pdf-doc`) still skip silently. The message lives in the Python scripts, not the `justfile`:
   each `just` recipe line runs in its own shell, and Windows uses PowerShell, so a guard there can't stop later lines.

## Assumptions & uncertainties
- After the fix, `just hindi` on `main` prints 6 skip lines, then its trailing `PDF:` / `DOCX:` path lines
  (those come from the `justfile`, which stays untouched).
- `renumber_footnotes.py` and `generate_indexes.py` were checked by reading the code, not by running them,
  because both change files in `docs/`. They will run end to end in the verification phase via `web_preprocessing.sh`.
- `pdf_exports/bpc_hi*.pdf` and `docx_exports/bpc_hi*.docx` are stale local leftovers (gitignored). The verify
  scripts handle them without crashing. `verify_pdf_content.py` still checks `bpc_hi.pdf`, but only against
  `about.md`/`literature.md`: meaningless but harmless. They are not deleted (out of scope).
- The 2 `verify_docx_content.py` failures (`docs/bpc/class_4/7_basic_assim.md`, `docs/bpc/class_7/4_pali_lists.md`)
  come from a stale `docx_exports/bpc.docx` (generated Nov 9). Both sources were edited on Nov 13 in `4c19c27` (audit
  fixes: Pāli→Pāḷi, new sentence, gloss change). Fix: `uv run python scripts/generate_docx.py --folder bpc`. Not
  regenerated to confirm (confidence 9/10).
- `tools/printer.py` output stream (stdout vs stderr) not yet checked; tests must read it before asserting.

## Constraints
- Do not remove or edit any `bpc_hi` reference anywhere. Do not touch `docs/`, CSS, workflows, `justfile`,
  README or `kamma/tech.md`.
- Fix the generator, never hand-edit `mkdocs.yaml`.
- Follow the existing guard style (`os.path.isdir` early return, like the `os.path.exists` guards in sibling scripts).
- Full Python validation set on changed files (ruff check --fix, ruff format, pyright, pyrefly --min-severity warn,
  targeted pytest). Never bare `uv run pytest`.
- Do not commit.

## How we'll know it's done
- New test `tests/test_generate_mkdocs_yaml.py` fails before the fix (FileNotFoundError on import) and passes after:
  - missing dir → `build_class_nav` and `build_file_nav` return `[]`;
  - a present fixture dir (`tmp_path`) → `build_class_nav` returns the expected class nav, so the guard does not
    swallow real folders.
- New tests in `tests/test_generate_pdfs.py` and `tests/test_generate_docx.py` fail before and pass after the skip message.
- `uv run python scripts/generate_mkdocs_yaml.py` exits 0. The resulting `mkdocs.yaml` has the same `nav:` as
  before, plus `unpublished_nav` with empty lists.
- `uv run python scripts/generate_pdfs.py bpc_hi --html-only` and `uv run python scripts/generate_docx.py --folder bpc_hi`
  each print the skip line and exit 0.
- `bash scripts/web_preprocessing.sh` completes, and `uv run mkdocs build --site-dir /tmp/mkdocs-check` succeeds.
- `git status --short docs/` after the run shows only the 137 existing `D` entries (preprocessing introduces no
  new changes to `docs/`; if it does, report them and don't revert them blindly).

## What's not included
- Anything on the `hindi` branch, including its stale sutta links.
- Removing or tidying `bpc_hi` references (README, `kamma/tech.md`, CSS, workflows, `justfile`, `nav_hook.py`).
- Changing the `justfile`.
- Deleting stale Hindi exports in `pdf_exports/` / `docx_exports/`.
- Regenerating `bpc.docx` / fixing the stale-export verify failures.
