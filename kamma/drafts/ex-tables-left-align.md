# Draft — Left-align table text on the `bpc_ex` and `ipc_ex` website pages

- **Origin:** owner request, 2026-11-28: all text in tables should align left on the website generated from `docs/bpc_ex/` and `docs/ipc_ex/`, and only for these folders.
- **Status:** draft. Nothing implemented. No CSS, hook or `docs/` file has been changed.
- **Scope:** website pages built from `docs/bpc_ex/` and `docs/ipc_ex/` only. `docs/bpc/`, `docs/bpc_key/`, `docs/ipc/` and `docs/ipc_key/` keep the current centered tables. PDF and DOCX output must not change.

## Requirement

On the website, every table cell on the exercise pages of both courses (class pages and the folder index pages) is left-aligned: `td` and `th`, header row included. No other folder is affected.

## Current state (verified 2026-11-28)

- The site centers every table cell globally: `identity/extra.css` has `.md-typeset td, .md-typeset th, .content td, .content th { … text-align: center !important; }`. There is no screen exception for the exercise folders.
- The PDFs already left-align these two folders: the `@media print` block in `identity/extra.css` has `body.bpc_ex table td, body.bpc_ex table th, body.ipc_ex table td, body.ipc_ex table th { text-align: left !important; }`.
- Those body classes exist only in the PDF HTML, written by `scripts/generate_pdfs.py` as `body_class = f' class="{folder_type}"'`. Built site pages carry no class: `site/bpc_ex/1_class/index.html` starts `<body data-md-color-accent=… dir="ltr">`. A CSS rule alone therefore cannot target these folders on the website.
- Web tables are click-to-sort: `identity/tablesort-all.js` attaches Tablesort to every `article table`; the sort indicator sits in the header cell, so alignment must not hide or move it.
- Sources are clean Markdown with no alignment markup, so the fix belongs in the build layer (`identity/extra.css` plus a hook), not in `docs/`.

## Options

1. **Body class from a hook (recommended).** Add an MkDocs `on_post_page` hook that writes `class="bpc_ex"` or `class="ipc_ex"` into `<body>` for pages from those two source folders, then reuse the existing `body.bpc_ex` / `body.ipc_ex` selectors at screen level (move that selector block out of `@media print`). Web and PDF then share one marker and one rule, with no source change. Precedent: `tools/nav_hook.py` already edits the rendered page in `on_post_page`.
2. **Content wrapper.** Wrap the rendered article in `<div class="ex-tables">` via `on_page_content` and scope the CSS to it. Avoids touching `<body>`, but adds a wrapper element with possible knock-on effects on existing child selectors.
3. **Theme override.** Ship `identity/main.html` (the theme already uses `custom_dir: identity`) with a conditional body class. Rejected: it maintains a copy of a Material template that must track theme upgrades.

## Acceptance checks

- `bpc_ex` and `ipc_ex` pages (class pages and `index.md`): every `td` and `th` computes to `text-align: left`, including tables with an empty header row (e.g. `docs/ipc_ex/16_class.md`).
- `bpc`, `ipc`, `bpc_key` and `ipc_key` pages: unchanged, still centered.
- PDFs unchanged (the print selectors keep working); DOCX unaffected.
- No file under `docs/` changes; no raw HTML or alignment attributes in the sources.
- Check in a browser after `./scripts/cl/pali-build-website`, at desktop and narrow width.

## Decisions still needed

- Header cells (`th`) included? Default here: yes, because the request says all text.
- Folder index pages included? Default here: yes, they are built from the same folders.
- Short or numeric cells keep centering? Default here: no; all text aligns left.
