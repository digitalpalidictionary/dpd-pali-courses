# Plan — tolerate missing `docs/bpc_hi*` folders in the build scripts

Spec: `kamma/threads/20261114_gracefully_ignoring_hi/spec.md`

## Architecture Decisions
- **Fix only the code that actually breaks.** The sweep found one crashing script (`generate_mkdocs_yaml.py`).
  The other 9 `bpc_hi`-aware scripts already skip missing folders and are not edited (except the skip message below).
- **Guard at the `os.listdir` call sites.** Add an early `if not os.path.isdir(...): return []` in
  `get_files_sorted()` and `build_class_nav()`. That covers all three `bpc_hi*` nav builders, keeps the config
  entries unchanged, and gives empty lists that downstream readers already skip.
- **`if __name__ == "__main__":` around the `mkdocs.yaml` write only.** Without it, importing the module in a
  test overwrites `mkdocs.yaml`. The `config` dict stays at module level so the diff stays small. grep confirmed
  nothing imports this module.
- **The skip message lives in the Python generators, not the `justfile`.** Each `just` recipe line runs in its
  own shell, and Windows uses PowerShell, so a guard there can't stop the later lines. The check goes at the top
  of `main()`, right after argument parsing and before reading `mkdocs.yaml`, so it needs no fixtures to test.
  It only fires for a folder named explicitly. Runs that build all folders stay silent.
- **No shared helper in `tools/`.** It's a two-line check in two scripts, and an abstraction wouldn't make the
  code simpler.

## Phase 1 — Generator guard (failing test first)
- [x] 1.1 Create `tests/test_generate_mkdocs_yaml.py` (starts with a one-sentence purpose docstring) with:
  - `test_missing_dir_yields_empty_nav(tmp_path)`: `build_class_nav(str(tmp_path / "nope"))` and
    `build_file_nav(str(tmp_path / "nope"))` both return `[]`.
  - `test_present_dir_builds_class_nav(tmp_path)`: fixture `base/class_1/index.md`, `base/class_1/1_intro.md`
    (`# 1. Intro`), `base/class_2/1_a.md` (`# A`). Expect
    `[{'Class 1': [{'Index': <base>/class_1/index.md}, {'Intro': <base>/class_1/1_intro.md}]}, {'Class 2': <base>/class_2/1_a.md}]`.
    Pass `base` as a posix string. `.replace('docs/', '')` is a no-op for tmp paths, so the expected values use the full path.
  - Import with `from scripts.generate_mkdocs_yaml import build_class_nav, build_file_nav`.
  → verify: `uv run pytest tests/test_generate_mkdocs_yaml.py -v` **fails** at collection with
    `FileNotFoundError: ... 'docs/bpc_hi'`. Paste the actual failure output into this plan under the task.
- [x] 1.2 In `scripts/generate_mkdocs_yaml.py`: add the `os.path.isdir` early return to `get_files_sorted()` (line 29)
  and `build_class_nav()` (line 40). Wrap the final `pr.green_tmr` / `open('mkdocs.yaml', 'w')` / `pr.yes` block in
  `if __name__ == "__main__":`. Do not touch the `exclude_docs` or `unpublished_nav` entries.
  → verify: `uv run pytest tests/test_generate_mkdocs_yaml.py -v`, both tests pass. Then
    `uv run python scripts/generate_mkdocs_yaml.py` exits 0 and prints `ok`.
- [x] 1.3 Check the generated config.
  → verify: `uv run python -c "import yaml; c=yaml.safe_load(open('mkdocs.yaml')); print(c['extra']['unpublished_nav']); print([list(n)[0] for n in c['nav']])"`
    shows the BPC-HI entry with three empty lists, and nav keys
    `Home, About, Downloads, Literature, Beginner Course (BPC), Intermediate Course (IPC), Study Tools, Reference`.

> Task 1.1 failure observed: `scripts/generate_mkdocs_yaml.py:40 build_class_nav ... FileNotFoundError: [Errno 2] No such file or directory: 'docs/bpc_hi'` at collection. After 1.2: 2 passed; generator exit 0; nav keys and empty `unpublished_nav` lists as specified.
> Note: `tests/` is gitignored in this repo, so the new tests are local-only (not in `git status`).

## Phase 2 — "sources not on this branch" message in the PDF/DOCX generators
- [x] 2.1 Test first. Add to `tests/test_generate_pdfs.py` and `tests/test_generate_docx.py` one test each (match the
  file's existing style; `test_generate_pdfs.py` is `unittest`, check `test_generate_docx.py` before writing). Each test:
  `chdir` into an empty temp dir (restore cwd afterwards), patch `sys.argv` (`['generate_pdfs.py', 'bpc_hi']` /
  `['generate_docx.py', '--folder', 'bpc_hi']`), call `main()`, assert it returns without raising and that the output
  contains `bpc_hi: sources not on this branch`. Capture stdout and stderr, because `tools/printer.py` may print to
  either; read `pr.amber` to see which one first.
  → verify: `uv run pytest tests/test_generate_pdfs.py tests/test_generate_docx.py -v`. The two new tests fail
    (today `main()` raises `FileNotFoundError` on `mkdocs.yaml`/`docs/about.md` in the empty dir). Paste the output here.
- [x] 2.2 In both `main()` functions, right after `docs_dir = "docs"`, add:
  `if args.folder in FOLDER_NAMES and not os.path.isdir(os.path.join(docs_dir, args.folder)):`
  → `pr.amber(f"{args.folder}: sources not on this branch — skipped")`; `return`.
  → verify: the same pytest command, all pass. Then `uv run python scripts/generate_pdfs.py bpc_hi --html-only` and
    `uv run python scripts/generate_docx.py --folder bpc_hi` each print the skip line and exit 0 (`echo $status` in fish).
    `uv run python scripts/generate_pdfs.py bpc_ex --html-only` still generates (no skip line).

> Task 2.1 observed before fix: pdfs test → `FileNotFoundError: 'docs/about.md'`; docx test → `'bpc_hi: sources not on this branch' not found in ''`. After 2.2: both pass; `generate_pdfs.py bpc_hi --html-only` and `generate_docx.py --folder bpc_hi` print the skip line, exit 0; `bpc_ex --html-only` still generates.
> PRE-EXISTING — NOT CAUSED BY THIS THREAD: `tests/test_generate_pdfs.py::test_pdf_copy_paste_pali_diacritics` fails identically on a clean HEAD worktree (`'Pāḷi' not found ... 'Pālṭi'`, PDF text extraction). Not touched.

## Phase 3 — Validation and end-to-end check
- [x] 3.1 On `scripts/generate_mkdocs_yaml.py`, `scripts/generate_pdfs.py`, `scripts/generate_docx.py` and the three
  test files, run: `uv run ruff check --fix`, `uv run ruff format`, `uv run pyright`,
  `uv run --with pyrefly pyrefly check --min-severity warn`.
  → verify: all clean. For any problem in code this thread did not touch, confirm it already existed by running the
    same tool on `git show HEAD:<file>` copied to the scratchpad; record it here, don't fix it.
- [x] 3.2 `bash scripts/web_preprocessing.sh`
  → verify: ends with "Web pre-processing complete!". Then `git status --short docs/ | grep -v '^ D docs/bpc_hi'`
    is empty. If not, list the files in the plan and stop. Do not revert.
- [x] 3.3 `uv run mkdocs build --site-dir /tmp/mkdocs-check`
  → verify: exit 0, no new warnings.
- [x] 3.4 Run the read-only verifiers: `uv run python scripts/check_renumber.py`, `scripts/verify_pdf_content.py`,
  `scripts/verify_numbering.py`, `scripts/verify_docx_content.py`.
  → verify: none crash. The only expected failures are the 2 known stale `bpc.docx` ones
    (`class_4/7_basic_assim.md`, `class_7/4_pali_lists.md`).

> 3.1 result: pyright 0 errors; pyrefly 0 diagnostics; ruff check clean except PRE-EXISTING `F401 re unused` in `tests/test_generate_docx.py:9` (not touched). `ruff format --check` would reformat the legacy scripts/tests (they were never ruff-formatted); NOT applied to them to keep the diff in scope. Only the new `tests/test_generate_mkdocs_yaml.py` was formatted.
> 3.2 STOPPED per plan: `web_preprocessing.sh` completed ("Web pre-processing complete!") but `git status --short docs/ | grep -v '^ D docs/bpc_hi'` is NOT empty. `renumber_footnotes.py` ("Renumbering footnotes 9 files") rewrote footnote numbers (e.g. `[^22]`→`[^21]`) in 9 files, 24 lines each side, left uncommitted and NOT reverted:
> `docs/bpc/class_10/2_prp.md`, `class_11/3_adj.md`, `class_12/5_kahap.md`, `class_14/4_ptp.md`, `class_5/7_with.md`, `class_6/4_subst.md`, `class_8/2_abs_ger.md`, `class_9/2_nt.md`, `class_9/3_inf.md`.
> Cause is unrelated to Hindi (docs had footnote numbering gaps; the step is a normal part of the web build). Awaiting user decision. 3.3 and 3.4 not run.

> 3.2 resolved: the 9 footnote-renumber files were committed separately as `f4f19cc` at the user's request.
> 3.3: `mkdocs build` exit 0, no warnings (site dir in scratchpad, not /tmp).
> 3.4: check_renumber ok; verify_pdf_content ok; verify_numbering ok (6 "PDF older than source" notices, stale local exports); verify_docx_content = only the 2 known stale `bpc.docx` failures (`class_4/7_basic_assim.md`, `class_7/4_pali_lists.md`). No crashes.

## Constraints (carry through every task)
- Never edit `docs/`, `mkdocs.yaml`, the `justfile`, workflows, CSS, README or `kamma/tech.md`. Never remove a `bpc_hi` reference.
- Targeted pytest paths only. Never a bare `uv run pytest`.
- No README update: no new regularly-run script.
- Do not commit. Leave `kamma/threads/gracefully-ignoring-hi/` untouched.
