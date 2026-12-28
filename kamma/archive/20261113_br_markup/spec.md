# Spec — replace `<br>` and `{: … }` markup in course sources

Thread: `20261113_br_markup` · Type: chore (source cleanup + build hooks) · Origin: owner TODO from `kamma/audit/bpc-audit.md` ("Decisions for the owner"); the owner has already removed that bullet. No GitHub issue.

## Overview
The course sources contain raw markup that breaks the project rule "Clean Markdown Sources" (AGENTS.md; `kamma/tech.md` → Constraints): `<br>` (2,898 in the six English folders) and kramdown/attr_list `{: … }` (82). Replace both with plain, readable text conventions. The layout is then recreated at build time for web (MkDocs hook), PDF (`generate_pdfs.py`) and DOCX (`generate_docx.py`).

This also fixes a live DOCX bug (verified 2026-11-14 in `docx_exports/bpc.docx`, built 2026-11-09):
- pandoc drops raw `<br>`, so stacked forms run together (`bhagavābhagavanto`)
- all 78 `{: … }` leak as literal text (`AN4.180 {: .align-right }`, `Course Structure {: #course-structure}`)

## Scope
`docs/bpc`, `docs/bpc_ex`, `docs/bpc_key`, `docs/ipc`, `docs/ipc_ex`, `docs/ipc_key`.

**Hindi (`bpc_hi*`) is always out of scope.** It lives on the separate `hindi` branch, not on `main` (AGENTS.md → Project Structure).

Current counts (`grep -ro`, 2026-11-14):

| folder | `<br>` | `{:` |
| --- | --- | --- |
| bpc | 783 | 78 (60 `.align-right`, 18 `#id`) |
| bpc_ex | 464 | 0 |
| bpc_key | 614 | 0 |
| ipc | 136 | 4 (all `.align-right`) |
| ipc_ex | 399 | 0 |
| ipc_key | 502 | 0 |

## What it should do

### Source conventions
1. **Stacked table cells.** In a table row, `A<br>B` → `A / B` (spaced slash). This covers:
   - paradigm stacks
   - prose cells (derivations, homework references)
   - key grammar-tag cells such as `masc.abl.sg / masc.nom.pl` (`bpc_key/2_class.md:198`)
2. **Existing inline slashes stay inline (ONE-TIME, owner decision 2026-11-14).** Every ` / ` already in a table row becomes a tight `/` (`**e / ay**` → `**e/ay**`), so the hook does not stack it. That is about 20 occurrences in 17 rows:
   - `bpc/class_4/4_vuddhi.md:88-91`
   - `bpc/class_6/2_masc_u.md:6,7,96`
   - `bpc/class_6/7_home_work.md:17`
   - `bpc/class_14/4_ptp.md:37,58,72,88`
   - `bpc_key/3_class.md:214`, `bpc_key/5_class.md:544`, `bpc_key/8_class.md:524`
   - `ipc/class_16/10_vowel_8.md:77`
   - `ipc/class_17/1_alphabet_analys.md:67`

   Only spacing changes. This is a one-off step done once before the hook exists. It is NOT part of the recurring converter and NOT in any `.sh` script: run on every build, it would collapse the stacked cells.
3. **Numbered exercise/key headers.** `29. [DN16.27](…) (simpl) <br>sentence` becomes two lines: `29. [DN16.27](…) (simpl)`, then the sentence on the next line, indented to the list content (3 spaces for `N. `, 4 for `NN. `). There are about 1,400 such lines in the `*_ex` / `*_key` files.
4. **Whole-bold lines** `**A<br>(or)<br>B**` → one bold line per segment: `**A**` / `**(or)**` / `**B**`. These are the key translation lines and the ipc table titles, e.g. `ipc/class_21/4_pres.md:13`, `bpc/class_2/2_alphabet.md:44`.
5. **Other lines**: split at each `<br>` into separate lines (e.g. `bpc_ex/15_class.md:307,330`).
6. **Right-aligned lines.** The `{: .align-right }` line is deleted, and the line above it gets the prefix `— ` (em dash + space), like a quote attribution. 0 lines start with `— ` today. **Existing prefixes are kept, with the dash going in front of them:**
   - italic `*[AN8.53](…)*` → `— *[AN8.53](…)*` (still italic and linked; tested in Python-Markdown)
   - `[SN…]`, `VIN PAT NID`, `Uddissan…` and `(buddhānussati formula)` keep their first character

   The only exception is the 2 lines `\- Charles Duroiselle` (`bpc/class_3/2_conjug.md:5`, `bpc/class_3/10_root_8.md:59`). Their `\- ` already is the attribution dash, so it is replaced: `— Charles Duroiselle`. The other `\- ` lines (`bpc/class_4/2_dpr_tpr.md:31,33,35`) are not aligned and stay untouched.
7. **Heading ids.** All 18 `{: #id}` are removed.
   - 13 already equal the default `toc` slug, so their anchors are unchanged. This includes all 3 in `class_1/index.md`.
   - 5 differ, and their in-repo links are rewritten to the generated slug:
     - `basic-assim-y`, linked from `class_8/2_abs_ger.md:107` and `class_13/3_pass_verb.md:48`
     - `declension-of-ii-masc`, `declension-of-u-masc` and `declension-of-uu-masc`, linked from `class_11/3_adj.md:94,125,153`
     - `feminine-nouns-ending-in-ii`, which has no in-repo link
   - The converter does this generically, so a `{: #id}` added later is handled the same way.

### Rendering (shared logic in `tools/`)
`tools/clean_markup.py` contains pure functions that all three pipelines use:
- `stack_table_cells(md, br)`: inside lines that start with `|`, replace every spaced ` / ` with `br`. A tight `/` (URLs, `e/ay`) is left alone.
- `mark_attributions(md)`: a line starting with `— ` that is its own paragraph gets a `{: .align-right }` line appended. The existing `attr_list` extension and the CSS rule (`identity/extra.css:516`) then align it.

How each pipeline uses them:
- **Web:** a new hook, `tools/markup_hook.py` (`on_page_markdown`), calls `stack_table_cells(md, "<br>")` and `mark_attributions(md)`. It is registered first in `scripts/generate_mkdocs_yaml.py` → `hooks`. Multi-line headers and bold lines already render as breaks via `nl2br`.
- **PDF:** `scripts/generate_pdfs.py` `pre_process_content()` calls the same two functions. `nl2br` is already on, and `extra.css` is already loaded.
- **DOCX:** `scripts/generate_docx.py` changes in three places:
  - `aggregate_markdown` calls `stack_table_cells(md, "`<w:r><w:br/></w:r>`{=openxml}")`. Verified with pandoc 3.13: this gives a real `<w:br/>` inside a table cell.
  - `generate_docx` uses `format="markdown+hard_line_breaks"`, so single newlines become line breaks, the same as `nl2br` on web and PDF. Verified on the indented header shape.
  - `post_process_docx` right-aligns body paragraphs whose text starts with `— `.

### Recurring maintenance
`scripts/convert_br_markup.py` converts `<br>` and `{: … }` with rules 1 and 3–7. It is idempotent, does a dry run by default and writes with `--apply`. It is added to both `scripts/web_preprocessing.sh` and `scripts/pdf_preprocessing.sh`, so markup added later gets converted automatically.

Both `.sh` scripts also get `scripts/rewrite_sutta_links.py --write`. It is the only deterministic, non-interactive `docs/` writer that is not in them yet; it is idempotent and has 0 pending (dry run 2026-11-14). These `docs/` writers stay out deliberately:
- `rewrite_english.py` (OpenRouter AI) and `grammar_check.py` (LanguageTool): network plus human review
- `verify_sources.py`: interactive
- `download_all_materials.py`: writes `sources/`
- `docs/generated/`: written by the external dpd-db exporter (`regenerate_pages.sh`, machine-local)

### Consumers that must follow the new format
- `scripts/verify_key.py`:
  - the tag and alternative splitting (~194, 207, 241, 482, 548) treats ` / ` like `<br>`
  - `parse_doc` / `sentence_of` appends an indented continuation line to the item's sentence
  - check the `text.split("/")` helper (~476)
- `scripts/verify_docx_content.py:67`: treat ` / ` and a leading `— ` the way `<br>` is treated today.
- `kamma/audit/scripts/key_vs_ex.py`: read an indented header continuation line, and replace the `<br>` comparisons (lines 51, 72-74).

## Assumptions & uncertainties
- **Verified this session** (by reading code or running it):
  - the counts above
  - the DOCX bugs (read `docx_exports/bpc.docx`)
  - the pandoc openxml cell break and `hard_line_breaks` (scratch pandoc 3.13 run)
  - the 13/5 slug split (`markdown.extensions.toc.slugify`)
  - the 17 inline-slash rows
  - 0 lines start with `— `
  - em-dash rendering with each kind of existing prefix (Python-Markdown + attr_list)
  - no other in-repo code parses `<br>`/`{:` (grep of `scripts/ tools/ kamma/audit/scripts/`)
  - `generate_pdfs.py` loads `identity/extra.css`
  - PDF and DOCX drop link `#fragment`s, so heading ids matter only on the web
  - `web_preprocessing.sh` runs in CI (`deploy_site.yaml:41`, `release_class.yaml:57`); changes there only touch the CI checkout
- **Assumptions:**
  - The generated slugs for the 5 differing headings **confirmed** against the built HTML ids in Phase 6 (no `_1` dedup suffix on any of them).
  - `hard_line_breaks` changes DOCX wherever a source paragraph spans lines. This is intended (parity with `nl2br`) and is checked by a before/after DOCX text diff.
  - No exercise sentence starts with `N. ` (that would turn the continuation into a list item). The converter checks this and aborts the file if it happens.
  - Bold spanning a soft line break is avoided on purpose (convention 4).
- `mech_checks.py` lists `<br>` as a check pattern. After the change it reports 0, which is harmless and left as is.

## Constraints
- **CRITICAL: no data loss in `docs/`.** The converter checks every file: with markup and whitespace removed, the text before and after must be identical, apart from the link-fragment rewrites. A failure aborts the write.
- Parity across web, PDF and DOCX (`kamma/tech.md` → Constraints).
- `uv run python scripts/verify_key.py` exits 0, with the same warning count as the baseline taken before the rewrite.
- Python validation set (AGENTS.md): ruff check/format, pyright, pyrefly, targeted pytest only. Never run a bare `uv run pytest`.
- The converter gets a README registry entry. Output goes through `tools/printer.py`. New `.py` files start with a one-sentence purpose line.
- Never touch `bpc_hi*` (hindi branch). Do not commit; the user commits.

## How we'll know it's done
- `grep -ro '<br>' docs/{bpc,bpc_ex,bpc_key,ipc,ipc_ex,ipc_key}` returns 0, and the same for `{:`.
- The converter's invariant passes for every file, and a second run reports 0 changes.
- `verify_key.py` exits 0 with the baseline warning count.
- Built web, PDF and DOCX are checked on 4 pages:
  - `bpc/class_6/4_subst.md` (-ant paradigm)
  - `bpc/class_4/1_review.md` (right-aligned refs)
  - `bpc/class_4/4_vuddhi.md` (inline `e/ay`)
  - `bpc_key/10_class.md` (header + `(or)` lines)

  In all three formats they show stacked forms in their original order, inline slashes on one line, right-aligned `— ` lines, header and sentence on separate lines, and no literal `{:`.
- The DOCX text before and after, with whitespace removed, differs only in the removed `{: … }` literals and the added `—`.
- The 5 rewritten link fragments exist as ids in the built site.
- `verify_docx_content.py` and `verify_pdf_content.py` report no new missing content compared with their baselines.
- Both `.sh` scripts run the converter and `rewrite_sutta_links.py --write`, and exit 0 with no `docs/` changes after Phase 4.

## What's not included
- Hindi (`bpc_hi*`) — always out of scope (hindi branch).
- Restructuring tables (one form per row) or changing any wording.
- Making the duplicated logic in `tools/footnote_hook.py` and `generate_pdfs.pre_process_content` shared.
- Changes to `mech_checks.py` or the now-dead `{:` stripping in `generate_indexes.py` / `generate_mkdocs_yaml.py`.
