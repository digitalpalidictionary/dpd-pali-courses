# Plan — replace `<br>` and `{: … }` markup in course sources

Thread: `20261113_br_markup` · Spec: `spec.md` (same folder). No GitHub issue. Single model.
**Hindi (`bpc_hi*`) is always out of scope — it lives on the `hindi` branch.**

## Architecture Decisions
- **Shared render logic in `tools/clean_markup.py`** (memory rule "shared code to tools/"). Two pure functions, `stack_table_cells(md, br)` and `mark_attributions(md)`, are used by the MkDocs hook, `generate_pdfs.py` and `generate_docx.py`.
- **New hook file `tools/markup_hook.py`** instead of adding to `footnote_hook.py`, so the footnote code stays untouched. It is registered first in `generate_mkdocs_yaml.py` → `hooks`.
- **Right-align reuses the existing `attr_list` + `.align-right` CSS** (`identity/extra.css:516`). The hook adds `{: .align-right }` at render time, so no new CSS is needed. DOCX gets the same alignment from python-docx in `post_process_docx`.
- **DOCX line breaks:**
  - cells use raw `` `<w:r><w:br/></w:r>`{=openxml} ``
  - paragraphs use `markdown+hard_line_breaks` (matches `nl2br` on web and PDF)
  - both were verified with pandoc 3.13 on 2026-11-14
- **`scripts/convert_br_markup.py` is the recurring tool.** It is idempotent, does a dry run by default and writes with `--apply`. It runs in both `web_preprocessing.sh` and `pdf_preprocessing.sh`, over the 6 English folders.
- **The slash tightening (`e / ay` → `e/ay`) is a one-time job.** It is NOT in the converter or any `.sh` script: on every build it would collapse the stacked cells. It runs once in Phase 1, before the hook exists, using a throwaway script in the scratchpad.
- **Consumers accept both formats** (`<br>` and ` / `; one-line headers and headers with a continuation line). This keeps the verifiers robust if old markup reappears before the converter runs.
- Deliberately not done:
  - sharing the logic duplicated between `footnote_hook.py` and `pre_process_content`
  - cleaning up the dead `{:` stripping in `generate_indexes.py` / `generate_mkdocs_yaml.py`

## Phase 1 — Baselines and one-time slash tightening
- [x] 1.1 Capture baselines into `temp/br_baseline/` (git-ignored).
  - First regenerate the exports: `uv run bash scripts/pdf_preprocessing.sh`, `uv run python scripts/generate_pdfs.py`, `uv run python scripts/generate_docx.py`.
  - Then save the verifier outputs:
    - `uv run python scripts/verify_key.py > temp/br_baseline/verify_key.txt` (record exit code + warning count)
    - `uv run python scripts/verify_docx_content.py > temp/br_baseline/verify_docx.txt`
    - `uv run python scripts/verify_pdf_content.py > temp/br_baseline/verify_pdf.txt`
  - Copy `docx_exports/{bpc,bpc_ex,bpc_key,ipc,ipc_ex,ipc_key}.docx` and the matching `pdf_exports/*.pdf` into `temp/br_baseline/`.
  - Also save a baseline site build log: `uv run mkdocs build -f mkdocs.yaml -d temp/br_baseline/site 2> temp/br_baseline/mkdocs.log`.
  - If verify_key does not exit 0 now, stop and report.
  → verify: `ls temp/br_baseline/` shows the 3 verifier txt files, `mkdocs.log`, 6 docx and the PDFs; verify_key exit 0; warning count written into Notes below.
- [x] 1.2 One-time tightening (throwaway scratchpad script, not saved in the repo). Inside table rows of exactly these lines, replace ` / ` with `/`:
  - `bpc/class_4/4_vuddhi.md:88-91`
  - `bpc/class_6/2_masc_u.md:6,7,96`
  - `bpc/class_6/7_home_work.md:17`
  - `bpc/class_14/4_ptp.md:37,58,72,88`
  - `bpc_key/3_class.md:214`, `bpc_key/5_class.md:544`, `bpc_key/8_class.md:524`
  - `ipc/class_16/10_vowel_8.md:77`
  - `ipc/class_17/1_alphabet_analys.md:67`

  Re-grep first: `grep -rn ' / ' docs/{bpc,bpc_ex,bpc_key,ipc,ipc_ex,ipc_key} | grep -E ':[0-9]+:\s*\|'`. If the list differs, stop and report.
  → verify: the same grep returns 0 lines; `git diff --stat` shows 9 files; `git diff` shows only spaces removed around `/`.

## Phase 2 — Shared render logic in all three pipelines
- [x] 2.1 Create `tools/clean_markup.py`:
  - `stack_table_cells(md: str, br: str) -> str`: only in lines whose stripped form starts with `|`, replace `" / "` with `br`.
  - `mark_attributions(md: str) -> str`: a line starting with `— ` whose previous line is blank (or start of file) and whose next line is blank (or EOF) gets the line `{: .align-right }` appended after it. Do not add it again if it is already there.

  Tests in `tests/test_clean_markup.py`, each failing for a distinct reason:
  - stacks a spaced slash
  - leaves `e/ay` and URLs alone
  - ignores non-table lines
  - does not mark a `— ` line inside a multi-line paragraph
  - `mark_attributions` is idempotent
  → verify: `uv run pytest tests/test_clean_markup.py -v` passes; ruff check/format, pyright, pyrefly clean on the file.
- [x] 2.2 Web: create `tools/markup_hook.py` (`on_page_markdown` returns `mark_attributions(stack_table_cells(md, "<br>"))`). Prepend it to `hooks` in `scripts/generate_mkdocs_yaml.py:219`.
  → verify: `uv run python scripts/generate_mkdocs_yaml.py && grep -A3 '^hooks' mkdocs.yaml` lists `tools/markup_hook.py` first; `uv run pytest tests/test_generate_mkdocs_yaml.py -v` passes.
- [x] 2.3 PDF: in `scripts/generate_pdfs.py` `pre_process_content()` (~line 81), apply the same two calls before the footnote handling.
  → verify: `uv run pytest tests/test_generate_pdfs.py -v` passes, plus a new test: `pre_process_content("| a / b |\n")` contains `a<br>b`.
- [x] 2.4 DOCX: in `scripts/generate_docx.py`:
  - `aggregate_markdown` calls `stack_table_cells(c, OPENXML_BR)`
  - `generate_docx` uses `format="markdown+hard_line_breaks"`
  - `post_process_docx` sets `WD_ALIGN_PARAGRAPH.RIGHT` on every `doc.paragraphs` item whose text starts with `— `
  → verify: `uv run pytest tests/test_generate_docx.py -v` passes, plus a new test: converting `| a / b |` and a `— ref` paragraph gives a `<w:br/>` in the cell XML and RIGHT alignment on that paragraph.

## Phase 3 — Consumers read both formats
- [x] 3.1 `scripts/verify_key.py`:
  - the tag and alternative splitting (~194, 207, 241, 482, 548) also treats ` / ` like `<br>`
  - confirm the `text.split("/")` helper (~476) still receives single tags
  - in `parse_doc`, a space-indented line directly after an item line (no blank line in between) is appended to `sentence`

  Add fixture tests for both formats to `tests/test_verify_key.py`.
  → verify: `uv run pytest tests/test_verify_key.py -v` passes; `uv run python scripts/verify_key.py` still exits 0 with the baseline warning count (sources not converted yet).
- [x] 3.2 Two smaller consumers:
  - `scripts/verify_docx_content.py:67`: also replace ` / ` with a space and strip a leading `— ` from `clean_cand`.
  - `kamma/audit/scripts/key_vs_ex.py`: join an indented continuation line onto its item (~40-45); `norm()` and the `fmt` check treat ` / ` and the newline like `<br>`.
  → verify: `uv run python kamma/audit/scripts/key_vs_ex.py` gives the same "items compared / different" counts as before the edit; ruff and pyright clean on both files.

## Phase 4 — Converter and source rewrite
- [x] 4.1 Create `scripts/convert_br_markup.py`: one-sentence purpose docstring, `tools/printer.py` output, dry run by default, `--apply` writes, folders = the 6 English ones. Rules, per file:
  - (a) table rows: each `\s*<br>\s*` inside a cell → ` / `
  - (b) item lines `^(\d+\\?\.\s)`: split at each `<br>`; continuation lines are indented by `len(marker)` spaces. Abort the file if a continuation would match `^\d+\.\s`.
  - (c) whole-bold lines `^\*\*.*\*\*$`: split at `<br>` and wrap each segment in `**…**`
  - (d) any other line: split at `<br>`
  - (e) delete the `{: .align-right }` line and prepend `— ` to the nearest non-blank line above it; if that line starts with `\- `, replace the `\- ` instead of prefixing (all other existing prefixes such as `*`, `[`, `(` are kept)
  - (f) remove a heading's `{: #id}`. If `toc.slugify(heading text)` ≠ id, rewrite every link in the 6 folders that points to `<that file>#id` (resolving relative paths) or to `#id` on the same page.
  - Invariant: `normalise(old) == normalise(new)` per file, where `normalise` drops `<br>`, `{: … }`, a leading `— `/`\- `, `/`, `**`, link `#fragment`s and all whitespace. On any failure write nothing and print the files.
  - Print counts per rule.
  - NO slash-tightening rule.

  Tests in `tests/test_convert_br_markup.py`:
  - one test per rule
  - idempotence (a second run makes 0 changes)
  - invariant rejection
  - italic and `\-` prefix handling
  - a spaced ` / ` that already exists is left untouched
  → verify: that pytest file passes; ruff, pyright, pyrefly clean; the dry run on the repo prints counts per rule (about 2,898 `<br>`, 64 align, 18 ids, 5 links) and 0 invariant failures.
- [x] 4.2 `uv run python scripts/convert_br_markup.py --apply`, then run it again.
  → verify:
  - `grep -ro '<br>' docs/{bpc,bpc_ex,bpc_key,ipc,ipc_ex,ipc_key} | wc -l` = 0; the same for `{:`
  - the second run reports 0 changes
  - `uv run python scripts/verify_key.py` exits 0 with the baseline warning count
  - `git diff --stat` touches only those 6 docs folders, plus files already changed by this plan

## Phase 5 — Recurring scripts and docs
- [x] 5.1 Add `uv run python scripts/rewrite_sutta_links.py --write` and `uv run python scripts/convert_br_markup.py --apply` to both `scripts/web_preprocessing.sh` and `scripts/pdf_preprocessing.sh`. Put them after `clean_dead_links.py` and before `fix_heading_hierarchy.py`.
  → verify: `uv run bash scripts/pdf_preprocessing.sh` and `uv run bash scripts/web_preprocessing.sh` both exit 0; `git diff --stat docs/` is identical before and after the runs.
- [x] 5.2 Docs:
  - README script registry: add `convert_br_markup.py`, and update the `web_preprocessing.sh` / `pdf_preprocessing.sh` descriptions to mention the two new steps.
  - `kamma/tech.md`: add a section "Clean markup conventions":
    - spaced ` / ` in a table cell = stacked; tight `/` = inline
    - a `— ` line = right-aligned attribution
    - exercise headers put the sentence on an indented continuation line
    - no `<br>` or `{: … }` in sources (the converter fixes them in preprocessing)
  → verify: `grep -n convert_br_markup README.md` and `grep -n 'Clean markup conventions' kamma/tech.md` both hit.

## Phase 6 — Cross-format verification
- [x] 6.1 Build all three: `uv run mkdocs build -f mkdocs.yaml -d temp/site 2> temp/mkdocs_after.log`, `uv run python scripts/generate_pdfs.py`, `uv run python scripts/generate_docx.py`.
  → verify: all exit 0; the warnings in `temp/mkdocs_after.log` are a subset of `temp/br_baseline/mkdocs.log`.
- [x] 6.2 Spot-check in web HTML (`temp/site`), PDF (`pdfminer`, since `pdftotext` is not installed here) and DOCX (`word/document.xml`):
  - `bpc/class_6/4_subst.md` (-ant paradigm)
  - `bpc/class_4/1_review.md` (right-aligned refs)
  - `bpc/class_3/2_conjug.md` (`— Charles Duroiselle`)
  - `bpc/class_4/4_vuddhi.md` (inline `e/ay`)
  - `bpc_key/10_class.md` (header + `(or)` lines)
  → verify:
  - stacked forms keep their original order
  - `e/ay` stays on one line
  - `— ` lines are right-aligned (`class="align-right"` in HTML, `w:jc w:val="right"` in DOCX)
  - header and sentence are on separate lines
  - 0 literal `{:` in any output
  - each of the 5 rewritten `#fragment`s is found as `id="…"` in `temp/site`
- [x] 6.3 DOCX data check: a scratch script compares each of the 6 docx (text with whitespace removed) against `temp/br_baseline/`.
  → verify: the only differences are removed `{: … }` literals and added `—`; `verify_docx_content.py` and `verify_pdf_content.py` report nothing missing beyond their baselines.
- [x] 6.4 Final validation:
  - ruff check/format, pyright and pyrefly on every touched `.py`
  - targeted pytest only (never a bare `uv run pytest`): `tests/test_clean_markup.py`, `test_convert_br_markup.py`, `test_verify_key.py`, `test_generate_docx.py`, `test_generate_pdfs.py`, `test_generate_mkdocs_yaml.py`
  - `uv run python scripts/verify_key.py` exits 0
  → verify: all pass; paste the outputs below.

## Notes (fill during execution)
- Baseline verify_key warning count: **BPC 465 + IPC 63 (word coverage only), exit 0**. `verify_docx_content.py` and `verify_pdf_content.py` both exit 0 with zero findings. `mkdocs build` exits 0 with 0 warnings.
- Converter dry run: 129 files, table 1089 / item 1713 / bold 92 / other 4 = **2898 `<br>`**, align 64, ids 18, links 5, 0 invariant failures. Second run: 0 changes.
- Cross-format results: HTML has `class="align-right"`, real `<br/>` in stacked cells, `<li>` header + `<br/>` + sentence; PDF attribution line `x1=560.9` vs body `x1=541.2` and page width 595.3 (right-aligned), no `{:`/`<br>` in any PDF text; DOCX has `<w:br/>` in the stacked cells, 64 right-aligned paragraphs (bpc 60 + ipc 4), no `{:`/`<br>` literals. All 5 rewritten fragments exist as ids in `temp/site`, and the 5 old ids are gone.
- DOCX before/after: bpc_ex, bpc_key, ipc, ipc_ex, ipc_key are text-identical after whitespace/`{: … }`/dash normalisation; bpc differs only by `\- Charles Duroiselle` → `— Charles Duroiselle` (spec item 6).
- `pdftotext` is not installed on this machine; PDF checks used `pdfminer.six` (already a dependency) via `temp/pdf_checks.py` and `temp/pdf_align.py`.
- `generate_pdfs.py`, `generate_docx.py` and `mkdocs build` all run in this environment without extra shell setup (the script sets its own `DYLD_LIBRARY_PATH`).
- Lint/type: ruff check+format clean, pyright 0 errors, pyrefly 0 diagnostics on all 9 touched `.py` files.
- Targeted pytest: `test_clean_markup.py`, `test_convert_br_markup.py`, `test_verify_key.py`, `test_generate_docx.py`, `test_generate_pdfs.py`, `test_generate_mkdocs_yaml.py` → 107 passed, 1 failed (`test_pdf_copy_paste_pali_diacritics`, PRE-EXISTING: the Inter TTFs live outside the repo at `../website_example/identity_dpd/fonts/` and are absent here, so the font-face cannot load).
- PRE-EXISTING — NOT CAUSED BY THIS THREAD: broad `tests/test_*.py` smoke pass also fails `test_renumber_footnotes.py` (8 tests; `renumber_footnotes_in_files()` now needs a `warnings` argument the local git-ignored test does not pass), `test_ssg_scripts.py` (2; temp-fixture expectations for `generate_indexes`/`update_css`), `test_sutta_links.py::test_no_extra_space`, and 3 collection errors in `test_class_9_fragment.py` / `test_clean_docs.py` / `test_list_converter.py` (`from scripts.archive…` no longer exists). None of those scripts were touched by this thread.
- NOTICED — NOT TOUCHING: `scripts/generate_pdfs.py` sets `DYLD_LIBRARY_PATH` for Homebrew Pango; a bare `python -c "import weasyprint"` still fails on this machine, but the real scripts work.
- Constraints: no commits (the user commits); never touch `docs/bpc_hi*` (hindi branch); CRITICAL no data loss in `docs/`.
