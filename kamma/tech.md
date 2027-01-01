# Tech Notes: DPD Pāḷi Courses

## Tools & Platforms
- **Languages:** Python (version 3.12 or higher).
- **Dependency Management:** `uv` is used for Python dependencies.
- **Static Site Generator:** MkDocs with the Material for MkDocs theme.
- **Document Generation:** WeasyPrint for PDF generation and Pandoc for DOCX documents.
- **Version Control & CI/CD:** Git and GitHub Actions for automated building and deployment.

## Who This Is For
- **Target Users:** Students of the Digital Pāḷi Dictionary (DPD) courses and general Pāḷi students.
- **Maintainers:** Contributors who update course content, fix bugs in generation scripts, and maintain the website.

## Constraints
- **Content Integrity:** Data preservation is critical; never remove data from `docs/` or cause loss during conversion.
- **Clean Markdown:** Source files must be user-friendly, avoid raw HTML, and rely on scripts/hooks for complex formatting.
- **Performance:** Ensure high accessibility and fast load times for the static website.

### Mid-table sub-header rows (added November 2026)
A data table that needs a grouped heading part-way down must not carry it as a body row (`| **label** | | ... |`); such a row renders as a stray near-empty line and breaks the row grouping in the PDF and DOCX. Instead close the table and restart: blank line, `**label**`, blank line, then a new table that begins with an empty header row of the same column count and its `| --- |` separator (precedent: `docs/ipc/class_17/3_cons_1.md`). If the sub-header is the first body row directly under an empty header row, put the bold line above the existing table and drop the row, so no empty one-row table is created. This is a manual editing convention only — `scripts/fixing_tables.py` does not fix it, because the exercise and answer files contain look-alike rows (`docs/ipc_ex/23_class.md`, `docs/ipc_ex/24_class.md`, `docs/bpc_ex/2_class.md`, `docs/ipc/class_18/11_ex.md`, a homework row in each course) that must stay as rows.

## Key verification (added November 2026)
`kamma/edits/scripts/verify_key.py` checks the answer keys (`docs/bpc_key/`, `docs/ipc_key/`) against the exercise files and the tag vocabulary. It is read-only on `docs/` and mandatory before any commit touching `docs/bpc_key/`, `docs/bpc_ex/`, `docs/ipc_key/` or `docs/ipc_ex/` (AGENTS.md → Key Verification); it must exit 0.

Two layers:
- **Structural (gating, exit 1 on any error):** key-vs-exercise numbering, POS and grammar tag vocabulary, root-cell format, IPC compound-type spelling, stray characters. Word-coverage is warnings only and never affects the exit code.
- **`--dpd` (advisory, never gates):** every row's form/tag/root checked against the local DPD SQLite DB, bucketed IMPOSSIBLE / AMBIGUOUS / CONFIRMED / NOT-FOUND / ROOT-MISMATCH / EXAMPLE-CONFLICT / SKIPPED (NOT-FOUND: the form is not in DPD, or DPD has no reading for it; EXAMPLE-CONFLICT: a DPD headword quotes the key sentence in `example_1`/`example_2` and the key's POS/grammar disagrees with it) and written to a sorted TSV (`temp/key_dpd_report.tsv` by default; `temp/` is git-ignored). The DB lives outside the repo at `../dpd-db/dpd.db` (2.4 GB, machine-local), so `--dpd` is local-only; `$DPD_DB` or a path after `--dpd` overrides it. The `--dpd` layer (tag parsing, DPD readings, buckets) lives in `kamma/edits/scripts/dpd_check.py`, shared with study-tools (edit it here; it is linked there), while the report columns and `row_key` stay in `verify_key.py`.

Conventions to respect when extending it: the tag vocabulary lives as data (sets/regex constants at the top of the script), so new tags are added there rather than in check logic; the TSV columns and `row_key` format (`course/file/section/item/word/occ`) are a contract with the sentence-review threads, so a column change must update any consumer's spec. Feature rows are meant to be verified by fixture tests in `tests/test_verify_key.py` (`tests/` is tracked; `deploy_site.yaml` runs the light test files).

### Sentence-level review of the keys (added November 2026)
The `--dpd` buckets still leave rows DPD alone cannot settle, so a human/agent pass judges each one against its sentence and translation. The tool's usage, buckets, report columns, `row_key` rules and key-table gotchas are documented in the docstring at the top of `kamma/edits/scripts/verify_key.py`; the read-only review process is `kamma/audit/audit-guide.md` (output one file per class, `kamma/audit/classes/class_NN.md`). Standing rules from the first run (BPC + IPC, 2026-11-05): report **errors only** — a tag that is a valid reading of the form stays untouched, so no `UNDECIDED` verdicts and no notes lists; the single approval file is the only thing the user reviews. What needs approval: `kamma/audit/guide.md`.

### Owner decisions (added December 2026)
`kamma/audit/decisions.md` holds the owner's decisions for the `audit` and `edit-all` skills. It is one file for this repo and study-tools, which links to it. `kamma/edits/scripts/decisions.py` (`find`, `check`, `status`) searches and checks it from either repo: the unit files are in `kamma/audit/classes/` here and in `kamma/audit/units/` there. The rules are in `kamma/edits/common.md` → Record of decisions and Maintenance. The `audit` skill file (`.claude/skills/audit/SKILL.md`) is local to each repo; the guide `kamma/audit/audit-guide.md`, the scripts in `kamma/audit/scripts/` and the agents `.claude/agents/audit-reader.md` and `audit-checker.md` are shared by link.

## Sutta links (added November 2026)
All sutta/Vinaya references link to `https://s.dhamma.gift/...` (the old `find.dhamma.gift/bw/` host is dead; GitHub #9). Rules live in `scripts/rewrite_sutta_links.py` (`map_url`): mn/dn -> `/mn/mnN/index.html`; sn/an -> `/sn|an/<book>/index.html#<id>`; snp, ud, kp, dhp, thag, thig, iti under `/kn/...` (dhp anchor `#dhpA`, tha/thi `#thagN.1`/`#thigN.1`); Vinaya under `/vin/tv/pli-tv-...` (old `bu-vb-sn` = new `ss`; `bu-vb-an` = `as`, page only; `bu-pt.html#pr|sg|np|pc|pd|sk` = `pli-tv-bu-pm3|4|6|7|8|9`; `vi/kd.html` is resolved from the link text, `VIN4.n` -> kd n, `VIN5.n` -> kd 10+n). Re-verify after any change with `uv run python scripts/check_sutta_links.py` (network; large pages, first run takes minutes, then cached). The site resolves anchors with JavaScript, so the checker accepts `<id>/0` too (dhp).

## Clean markup conventions (added November 2026)
The six English course folders hold plain Markdown only: no raw `<br>` and no kramdown/attr_list `{: … }`. `scripts/convert_br_markup.py` converts stray markup back to these shapes and runs in both preprocessing scripts.

- **Stacked table cell:** the authoring rule (spaced ` / ` = line break in a cell) is in `AGENTS.md` → Project Principles. This is the one piece of layout logic shared by all three pipelines — `tools/clean_markup.py:stack_table_cells`, called by `tools/markup_hook.py` (web), `generate_pdfs.pre_process_content`, and `generate_docx.aggregate_markdown` (which emits a real `<w:br/>` via an openxml snippet). Stacking is scoped to the six course folders: `docs/generated/` is exporter output where ` / ` is ordinary prose (e.g. `(should / could / may / might)` in `abbreviations.md`), so the hook and the reference PDF builds pass `stack_cells=False` there.
- **Exercise / key header:** `29. [DN16.27](…) (simpl)` on one line, the sentence on the next, indented to the list content (3 spaces for `N. `, 4 for `NN. `). `verify_key.parse_doc` appends that indented line to the item's sentence.
- **Right-aligned attribution:** the authoring rule (a paragraph starting with `— ` = right-aligned attribution) is in `AGENTS.md` → Project Principles. `tools/clean_markup.py:mark_attributions` adds `{: .align-right }` at render time for web and PDF (CSS: `identity/extra.css` → `.align-right`); DOCX right-aligns the paragraph in `post_process_docx` instead.
- **Underline:** the authoring rule (same-line `^^text^^`) is in `AGENTS.md` → Project Principles. `tools/clean_markup.py:mark_underlines` writes `<u>` for web (`tools/markup_hook.py`) and PDF (`generate_pdfs.pre_process_content`) and `[text]{.underline}` for DOCX (`generate_docx.aggregate_markdown`): Pandoc drops `<u>`, and Python-Markdown prints the span literally. It applies to every page, not only the course folders.
- **Sandhi/compound part rows:** the authoring rule (hyphens on the joining side, count = depth) is "Parts of sandhi and compounds" in `kamma/edits/common.md` → Rules; it applies to the first cell of a key row (`na-` / `-ahaṃ`; `brahma--` / `--cariyassa`) and replaced the old `\#` prefix. `generate_docx.py:escape_part_hyphens` escapes every run of 2+ hyphens on a table line before pandoc, because the DOCX pipeline passes `smart` and would otherwise render `--` as `–` and `---` as `—`; the website and PDF pipelines use no smarty and need no escaping.
- **Part rows in the checker:** `verify_key.py:is_part_cell` drops a row from word-coverage when its first cell starts with `\#`, or — IPC only — when its word (bold, footnote refs and annotations removed, replacement notation cut at ` > `) starts or ends with `-`. BPC hyphen rows stay checked: there a trailing hyphen can belong to a real word row (`sammā-`, `eka-`, `na-`) and compounds are listed only by their parts.
- **Exercise tables left-aligned:** table text is centered everywhere except `bpc_ex` and `ipc_ex`. One rule in `identity/extra.css` (`body.bpc_ex` / `body.ipc_ex`) covers web and PDF; the body class is written by `tools/markup_hook.py:on_post_page` (web) and `generate_pdfs.build_html_document` (PDF).
- **Word exercise tables:** all borders and fixed column widths for `bpc_ex` and `ipc_ex` are set in `generate_docx.py:format_exercise_table`, because Google Docs does not widen cells by itself (GitHub #14).
- **Links between pages in PDF and Word files:** `tools/md_links.py` gives each source file its own anchor (folder and file name) and finds the target by full path; a link to a page outside the document goes to the published site. Used by `generate_pdfs.py` and `generate_docx.py`.
- **Heading ids:** never written in the source. The `toc` extension generates the slug; a link fragment must match `markdown.extensions.toc.slugify(heading text, "-")`.

## How the outputs are built (added December 2026)
**Three outputs**
- The PDF and DOCX builds do not use MkDocs or its hooks. They read only the `nav:` in `mkdocs.yaml`, for the files and their order (`get_markdown_files`), so a change in `tools/*_hook.py` does not reach them.
- The footnote and list-number protection exists twice: `tools/footnote_hook.py` (web) and `generate_pdfs.py:pre_process_content` (PDF). Change both. DOCX uses Pandoc's own footnotes.
- `identity/extra.css` serves the website and the PDFs and must load last. PDF-only rules are in its `@media print` block.

**Footnotes and lists**
- `[^N]` becomes `sup.manual-fn-ref` and its text `div.manual-fn-def`. On the web `identity/footnotes.js` shows the text as a tooltip; in the PDF it becomes a page footnote (`float: footnote`).
- Two steps in the PDF code look odd but are needed: blank lines are collapsed before the footnote markers are added (otherwise extra `<br>` appear), and footnotes are moved out of `<strong>` (otherwise they do not go to the page foot).
- A `manual-list-start` marker before each item keeps the source number after a table or other block. The PDF needs both `start` and `counter-reset`.

**PDF and DOCX layout**
- PDF tables: 7 or more columns get a smaller font (`cols-7` to `cols-10`). In lessons only tables with more than 12 rows may split over pages; in exercises and keys all may. Exercise tables get equal column widths. These rules hang on `<div class='content'>`; `vocab.pdf` has it too, and `body.vocab` gives its Pāḷi column a fixed share in which very long words wrap.
- Headings: lesson PDFs move topic headings one level down and drop a repeated `# Class N`; exercises and keys keep their levels. On the web `baselevel: 2` moves all headings down and `extra.css` hides the `h1`.
- Table of contents: lesson PDFs use `docs/bpc/index.md` or `docs/ipc/index.md`; exercise and key PDFs collect it from the headings. In DOCX, lessons use Pandoc's; exercises and keys use `build_manual_toc`, where `make_heading_slug` must give the same ids as Pandoc.
- DOCX exercises: page break before every `## ` heading; a last table row with only one filled cell is merged into one cell.
- PDFs need the static Inter files: the variable font breaks ṭ, ṃ, ḷ when text is copied.

**Names the code depends on**
- Lessons are in `class_N/`, exercises and keys in `N_class.md`; the menu and the "Go to Exercises" link depend on this. Pages sort by the number before the first `_`; the menu label is the first `# ` heading.
- BPC class 15 and IPC class 29 have only exercises and keys, no lesson folder.
- A symbol image is shown at text height on the web only if its file name contains `pacman` or `sandhi-` (`identity/extra.css` → "Inline Symbols"). A new kind of symbol needs a new rule.
- The clickable site title (`footnotes.js`) and the search order (`search_order.js`) depend on class names inside the Material theme. Check both after an update of `mkdocs-material`.
- The feedback link (`tools/nav_hook.py`) fills in a Google Form through fixed field ids. If the form is replaced, change them.
- `kamma/edits/scripts/feedback.py` downloads the answers of five forms (the courses, the general SBS form, the vocabulary decks, the Pātimokkha, the Russian dictionary) as CSV. The addresses are in `.env`: `FEEDBACK_COURSES_URL`, `FEEDBACK_SBS_URL`, `FEEDBACK_VOCAB_URL`, `FEEDBACK_PAT_URL`, `FEEDBACK_RUS_URL`. The sheets are shared as "Anyone with the link", and they hold names and emails: never write an address into a tracked file, a commit message or an issue.
- All rows are in one gitignored file, `kamma/edits/feedback.tsv`, with the marks, which exist nowhere else; study-tools links to it. Before each change the script copies it to `kamma/edits/backups/` and keeps the newest 20 copies. Pictures of the owner's notes are in `kamma/edits/feedback_images/`.
- A changed question in a form, or a new deck or tool, needs a change in `SHEETS` or `SORTING` at the top of `feedback.py`. A type that is not listed goes to `dpd`.

**Working locally**
- `mkdocs serve` reloads only for changes in `docs/` and `mkdocs.yaml`. Restart it after a change in `identity/` or `tools/`.
- Pre-processing edits the files in `docs/`, and the order matters: `generate_mkdocs_yaml.py` first, headings before `generate_indexes.py`, which reads them.

## Frequency and DPD counts (added November 2026)
`scripts/check_frequencies.py` (GitHub #7) recomputes every quoted frequency and DPD count; definitions live in its module docstring.
- **Unique-words rule:** a DPD count is distinct `clean(lemma_1)` over rows with `meaning_1 != ''` (`clean` strips the homonym number); roots are counted directly.
- **Corpus counts:** exact-form counts from `cst_file_freq.json` over the Mūla files of a section (`NIK4`, `VIN`, `DN`…`KN`); absolutive counts keep only forms that are DPD `abs`/`ger` headwords.
- **Kita (IPC class 28):** primary-derivative rows only (`suffix`, `root_key`, one-line `construction`, six POS); a section total is the sum of its POS rows. `--write` ranks all 45 sections, keeps the top 18 on `1_kita_1.md`, and gives every section the same POS table with a bold total row (adding it where missing), and rebuilds the ranking table and the suffix lists; a content guard aborts if any other line would change.
- **Year footnotes:** only `docs/bpc/class_2/3_decl_nouns.md` and `docs/ipc/class_21/8_imperf.md` carry `All DPD counts and frequency data in this course are relevant for the year YYYY.`; `--write` sets the current year there and renumbers footnotes.

## Resources
- Original course materials from Google Docs (as reference).
- DPD CSS and JavaScript assets in `identity/`.
- `identity/courses-variables.css`: course colours live only here (loaded after `dpd-variables.css`); the course primary is DPD's `--primary-alt`. Never edit `dpd-variables.css` or `dpd.css`; they mirror upstream DPD.
- `identity/assets/`: `courses-logo.svg` (DPD's `dpd` letter paths on a `#0077cc` disc, one file for both schemes) and `courses-favicon.png` (96×96 RGBA), published at `assets/`. Re-render the favicon after changing the logo (Fish, repo root; `src` is relative to `temp/`, which is gitignored):
  `echo "<body style='margin:0;background:transparent'><img src='../identity/assets/courses-logo.svg' width=96 height=96 style='display:block'>" > temp/fav.html`
  `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars --default-background-color=00000000 --window-size=96,96 --screenshot=identity/assets/courses-favicon.png "file://"(pwd)"/temp/fav.html"`
- Palette: three entries in `generate_mkdocs_yaml.py`, automatic first (`material/brightness-auto`, "A"). The toggle cycles auto → light → dark; Material remembers the choice in `localStorage` (`__palette`).
- Dark-mode images: any `-b.png`/`-d.png` pair, in any folder, is swapped by `identity/theme-images.js`; every other content image is dimmed (`brightness(.85)`) by a rule in `identity/extra.css`, except files whose name contains `pacman` or `sandhi-`. To give a new image a real dark version, add it as a `-b.png`/`-d.png` pair and link the `-b.png`.
- Project scripts for maintenance and generation in `scripts/`.
- Static Inter 4.0 TTFs and their license in `identity/fonts/`; `generate_pdfs.py` stops when a file is missing.

## What the output looks like
- A searchable website at [digitalpalidictionary.github.io/dpd-pali-courses/](https://digitalpalidictionary.github.io/dpd-pali-courses/).
- PDF course volumes in `pdf_exports/`.
- DOCX course documents in `docx_exports/`.
- Release archives (per-course PDF/DOCX zips) attached to GitHub Releases by `release_class.yaml`.

`mkdocs.yaml` is generated (`generate_mkdocs_yaml.py`) and gitignored. The website scripts, `pdf_preprocessing.sh` and both workflows regenerate it first; a bare `generate_pdfs.py`/`generate_docx.py` run on a fresh clone needs the generator run once.
