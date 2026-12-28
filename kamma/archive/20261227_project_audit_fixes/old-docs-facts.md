# Facts to keep from the old documents

Compared on 2026-12-28: `website_analisis.md`, `pdf_docx_generation.md` and `conductor/` with the code.
Each fact below is true today and not in `kamma/tech.md`. Approved by the owner on 2026-12-28 ("yes", all 18). They are in `kamma/tech.md` (task 18).

## A. How the three outputs are built

1. The PDF and DOCX builds do not use MkDocs or its hooks. They read only the `nav:` in `mkdocs.yaml`, which gives the files and their order. So a change in `tools/*_hook.py` does not reach PDF or DOCX.
   Proof: `scripts/generate_pdfs.py` and `scripts/generate_docx.py` → `get_markdown_files`.
2. The footnote and list-number protection exists twice: `tools/footnote_hook.py` (web) and `pre_process_content` in `scripts/generate_pdfs.py` (PDF). Change both. DOCX uses Pandoc's own footnotes.
   Proof: these two files; `scripts/generate_docx.py` has no such step.
3. `identity/extra.css` is used by the website and the PDFs. PDF-only rules are in its `@media print` block. It must load last, because it overrides the other CSS files.
   Proof: `css_paths` in `scripts/generate_pdfs.py`; `extra_css` in `scripts/generate_mkdocs_yaml.py`.

## B. Footnotes and lists

4. `[^N]` becomes `sup.manual-fn-ref`, and its text becomes `div.manual-fn-def`. On the web, `footnotes.js` shows the text as a tooltip. In the PDF it becomes a page footnote (`float: footnote`).
   Proof: `tools/footnote_hook.py`, `identity/footnotes.js`, `post_process_html` in `scripts/generate_pdfs.py`, `.pdf-footnote` in `identity/extra.css`.
5. In the PDF code, two steps look odd but are needed: extra blank lines are collapsed before the footnote markers are added (otherwise extra `<br>` appear), and footnotes are moved out of `<strong>` (otherwise they do not go to the page foot).
   Proof: comments in `pre_process_content` and `post_process_html`, `scripts/generate_pdfs.py`.
6. A list keeps its source number after a table or other block, through a `manual-list-start` marker before each item. The PDF needs both `start` and `counter-reset`.
   Proof: `tools/footnote_hook.py`, `post_process_html` in `scripts/generate_pdfs.py`.

## C. PDF and DOCX layout

7. PDF tables: 7 or more columns get a smaller font (`cols-7` to `cols-10`). In lessons, only tables with more than 12 rows may split over pages; in exercises and keys all tables may. Exercise tables get equal column widths.
   Proof: `post_process_html`, `equalize_table_columns`; `@media print` in `identity/extra.css`.
8. Headings: lesson PDFs move topic headings one level down and drop a repeated `# Class N`; exercises and keys keep their levels. On the web, `baselevel: 2` moves all headings down and `extra.css` hides the `h1`.
   Proof: `build_html_document` in `scripts/generate_pdfs.py`; `scripts/generate_mkdocs_yaml.py`; `.md-content h1` in `identity/extra.css`.
9. Table of contents: a lesson PDF uses `docs/bpc/index.md` or `docs/ipc/index.md`; exercise and key PDFs collect it from the headings. In DOCX, lessons use Pandoc's, while exercises and keys use `build_manual_toc`, where `make_heading_slug` must give the same ids as Pandoc.
   Proof: `build_html_document`; `aggregate_markdown`, `generate_docx` in `scripts/generate_docx.py`.
10. DOCX exercises: page break before every `## ` heading, and a last table row with only one filled cell is merged into one cell.
    Proof: `insert_h2_page_breaks`, `post_process_docx` in `scripts/generate_docx.py`.
11. PDFs need the static Inter files. The variable font breaks ṭ, ṃ, ḷ when text is copied.
    Proof: comment in `identity/dpd-pdf-fonts.css`.

## D. Names the code depends on

12. Lessons are in `class_N/`, exercises and keys in `N_class.md`. The menu and the "Go to Exercises" link depend on this. Pages sort by the number before the first `_`; the menu label is the first `# ` heading.
    Proof: `scripts/generate_mkdocs_yaml.py`, `tools/nav_hook.py`.
13. BPC class 15 and IPC class 29 have only exercises and keys, no lesson folder.
    Proof: the folders in `docs/`.
14. A symbol image is shown at text height on the web only if its file name contains `pacman` or `sandhi-`. A new kind of symbol needs a new rule.
    Proof: `identity/extra.css` → "Inline Symbols".
15. The clickable site title and the search order (lessons before keys) depend on class names inside the Material theme. Check both after an update of `mkdocs-material`.
    Proof: `identity/footnotes.js`, `identity/search_order.js`.
16. The feedback link fills in a Google Form through fixed field ids. If the form is replaced, change them.
    Proof: `form_base`, `entry_course`, `entry_page` in `tools/nav_hook.py`.

## E. Working locally

17. `mkdocs serve` reloads only for changes in `docs/` and `mkdocs.yaml`. After a change in `identity/` or `tools/`, restart it. The old document said that CSS and JS reload by themselves; that is wrong.
    Proof: `mkdocs/commands/serve.py` (1.6.1; theme files only with `--watch-theme`); `scripts/cl/pali-build-website` runs plain `mkdocs serve`.
18. Pre-processing edits the files in `docs/`, and the order matters: `generate_mkdocs_yaml.py` first, headings before `generate_indexes.py`, which reads them.
    Proof: `scripts/web_preprocessing.sh`, `get_first_heading` in `scripts/generate_indexes.py`.

## Not kept

- **Wrong today:** the script list with `clean_dead_links.py` and `update_css.py`; the brown/orange palette and the `dpd-logo` files; `arrow` images; the font path in `website_example/`; the deployment steps and triggers; the build that always refreshes the vocabulary; PDF links by file name only (they now use folder and file name).
- **Already in `README.md`, `AGENTS.md` or `kamma/`:** installation, commands, vocabulary export, clean Markdown, data preservation, workflow and review steps, theme images, course colours.
- **General text, nothing about this project:** `conductor/code_styleguides/` (its Python guide asks for `pylint` and 80 characters; the project uses ruff, pyright and pyrefly), `conductor/product.md`, `conductor/product-guidelines.md`.
- **Easy to see in the code:** lists of CSS classes, copied code, HTML examples, file maps.
