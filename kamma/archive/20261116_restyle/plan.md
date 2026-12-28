# Plan — Restyle website and icon (GitHub #10)

GitHub issue: #10 — https://github.com/digitalpalidictionary/dpd-pali-courses/issues/10
Spec: `kamma/threads/20261116_restyle/spec.md`. Source handoff: `kamma/draft/restyle/handoff.md` (§3.2 has the SVG text, §4.1 the CSS file, §4.2 the favicon command).

## Architecture Decisions
- **Course colours live in one override file.** `identity/courses-variables.css` is loaded after `dpd-variables.css`. Why: `dpd-variables.css` and `dpd.css` stay byte-identical to upstream DPD, so they can still be re-synced.
- **One logo file for both schemes.** Why: the letters are `--light` on a #0077cc disc, which reads in both schemes. `theme.logo` is enough, so the CSS `content: url()` swap is removed. That swap would otherwise hotlink DPD's logo (handoff F4).
- **Assets live in `identity/assets/`, not `docs/assets/`.** Why: `identity/` is the brand folder, it publishes to `assets/` (F12), and `docs/` stays untouched.
- **Tab rules go into the existing global `.md-tabs__link` block** (`identity/extra.css` ~line 246). No duplicate block.
- **Dark-mode images use a CSS filter, not new files.** Why: no renaming of images and no rewriting of image links in `docs/`, and PDF/DOCX are unaffected (they never have `data-md-color-scheme="slate"`). Pairs (`-b`/`-d`) keep using `identity/theme-images.js`. Pacman/arrow are excluded by owner decision.
- **Tests import `config` from `scripts.generate_mkdocs_yaml`.** The file write is under `__main__`; reading `mkdocs.yaml` could check a stale file.
- **WCAG contrast is computed in the test** with stdlib `colorsys` (HSL → sRGB → relative luminance). No new dependency, and no helper in `tools/` (nothing else needs it).
- **Not done:** PDF/DOCX styling, layout changes, `update_css.py`/`test_update_css` (F14).
- `tests/` is gitignored, so `tests/test_restyle.py` stays local.

## Constraints (every task)
- No change in `docs/`.
- Do not edit `identity/dpd-variables.css`, `identity/dpd.css`, `identity/theme-images.js`, `scripts/update_css.py` or `tools/paths.py`.
- Change only the generator, never `mkdocs.yaml` by hand.
- Never run a bare `uv run pytest`; always use explicit test files.
- Do not touch `kamma/audit/bpc-key-audit.md` (modified by someone else) or `kamma/threads/20261113_br_markup/`.
- No commit, push or deploy.
- Fish syntax for any command shown to the user.

## Phase 1 — Palette, links and tab bar
- [x] 1.1 Create `tests/test_restyle.py`; its first line is a one-sentence purpose docstring. Tests:
  - (a) `identity/courses-variables.css` defines exactly `--primary`, `--primary-alt`, `--link-on-light`, `--link-on-dark` and `--on-primary-muted` with the spec values, and none of `--light`, `--light-shade`, `--dark`, `--dark-shade`.
  - (b) WCAG ≥ 4.5 for `--link-on-light` on `--light`, `--link-on-dark` on `--dark`, `--light` on `--primary-alt`, and `--on-primary-muted` on `--primary-alt`. Take `--light`/`--dark` from `identity/dpd-variables.css`.
  - (c) In `config["extra_css"]`, `courses-variables.css` comes right after `dpd-variables.css`; every palette entry has `primary == accent == "custom"`; `config["theme"]["font"] == {"text": "Inter"}`.
  - (d) `identity/extra.css`:
    - contains no `dpd-logo` and no `url("../assets/`
    - a `.md-tabs` rule uses `var(--primary-alt)`
    - the `.md-tabs__link` rule has `var(--on-primary-muted)` and `opacity: 1`
    - no `.md-tabs__link` rule uses `var(--dark)`
  → verify: `uv run pytest tests/test_restyle.py -v` fails on (a)-(d) with "file missing" or assertion errors. Paste the summary line here.
- [x] 1.2 Create `identity/courses-variables.css` with the handoff §4.1 content.
  → verify: tests (a) and (b) pass.
- [x] 1.3 Edit `scripts/generate_mkdocs_yaml.py`:
  - both palette entries: `primary`/`accent` → `"custom"`
  - `extra_css` → `["dpd.css", "dpd-variables.css", "courses-variables.css", "extra.css"]`
  - add `"font": {"text": "Inter"}` to `theme`
  → verify: test (c) passes; `uv run python scripts/generate_mkdocs_yaml.py` exits 0.
- [x] 1.4 Edit `identity/extra.css`:
  - delete the `.md-logo img {…}` block inside `[data-md-color-scheme="default"]` (~58-63) and inside `"slate"` (~153-158)
  - delete the "Navigation Tabs: Light Mode"/"Dark Mode" rules (~133-139, ~228-234)
  - in the global section (~246), add `.md-tabs { background-color: var(--primary-alt); }`
  - extend the existing `.md-tabs__link` with `color: var(--on-primary-muted); opacity: 1;`
  - add `.md-tabs__link:hover, .md-tabs__item--active .md-tabs__link { color: var(--light); }`
  → verify: test (d) passes, and a `git diff identity/extra.css` review shows only these changes.
- [x] 1.5 Phase check.
  → verify:
  - `uv run pytest tests/test_restyle.py -v` all pass
  - `uv run mkdocs build` gives no new warnings
  - `grep -o 'md-text-font:"Inter"' site/index.html` matches
  - `grep -c 'data-md-color-primary="custom"' site/index.html` ≥ 1

## Phase 2 — Logo and favicon
- [x] 2.1 Add tests:
  - (e) `identity/assets/courses-logo.svg` parses as XML and has:
    - viewBox `0 0 132.29167 132.29167`
    - one `<circle>` with fill `#0077cc`
    - one `<g fill="#e5f7ff">` holding exactly 3 `<path>`
    - no `<text>`
  - (f) `config["theme"]["logo"]`/`["favicon"]` exist as files under `identity/`, and the favicon is a 96×96 PNG: check the PNG signature and the IHDR width/height with `struct`.
  → verify: both fail (files missing).
- [x] 2.2 Create `identity/assets/courses-logo.svg` with the exact one-line SVG from handoff §3.2.
  → verify: test (e) passes; `wc -c` ≈ 3215.
- [x] 2.3 Render the favicon with the handoff §4.2 Chrome command, from the repo root, using `temp/fav.html` (gitignored).
  → verify: `file identity/assets/courses-favicon.png` prints `PNG image data, 96 x 96, 8-bit/color RGBA`. Look at the image with Read: disc and `dpd` visible, transparent corners.
- [x] 2.4 Add `"logo": "assets/courses-logo.svg"` and `"favicon": "assets/courses-favicon.png"` to `config["theme"]`.
  → verify:
  - test (f) passes
  - after `uv run python scripts/generate_mkdocs_yaml.py; and uv run mkdocs build`, `site/index.html` has `rel="icon"` → `assets/courses-favicon.png`
  - `site/bpc/class_4/1_review/index.html` has `../../../assets/courses-favicon.png`
  - the header has `<img src=` ending `courses-logo.svg`

## Phase 3 — Automatic light/dark mode
- [x] 3.1 Add test (g): `config["theme"]["palette"]`:
  - has 3 entries, with media `(prefers-color-scheme)`, `(prefers-color-scheme: light)`, `(prefers-color-scheme: dark)` in that order
  - the first entry has no `scheme` key and toggle icon `material/brightness-auto`
  - the dark entry's toggle name is `Switch to system preference`
  → verify: it fails.
- [x] 3.2 Insert the auto entry first in the palette list (spec item 5) and rename the dark toggle.
  → verify:
  - test (g) passes
  - after regenerating, `uv run python -c "import yaml;p=yaml.safe_load(open('mkdocs.yaml'))['theme']['palette'];print(len(p),[e['media'] for e in p])"` prints `3 ['(prefers-color-scheme)', '(prefers-color-scheme: light)', '(prefers-color-scheme: dark)']`
  - after the build, the first palette input in `site/index.html` has `data-md-color-media="(prefers-color-scheme)"`
- [x] 3.3 Headless Chrome check: fresh `--user-data-dir` in the scratchpad, `--dump-dom` of the built home page.
  → verify: body has `data-md-color-scheme="slate"` with `--force-dark-mode`, and `default` without it. If `file://` blocks the JS, serve `site/` with `uv run python -m http.server` and use `http://127.0.0.1:<port>/`.

## Phase 4 — Dark-mode images
- [x] 4.1 Add test (h): `identity/extra.css` has a rule under `[data-md-color-scheme="slate"]` that:
  - targets `.md-typeset img`
  - excludes `-b.png`/`-d.png` via `:not([src$=…])` (suffix at the end, any folder) and `pacman`/`arrow` via `:not([src*=…])`
  - sets `filter: brightness(.85)`
  
  It also checks that no `invert(` appears anywhere in the file.
  → verify: it fails.
- [x] 4.2 Add the rule to `identity/extra.css`, inside or after the existing `[data-md-color-scheme="slate"]` block:
  `.md-typeset img:not([src$="-b.png"]):not([src$="-d.png"]):not([src*="pacman"]):not([src*="arrow"]) { filter: brightness(.85); }`
  → verify: test (h) passes; `git diff --stat docs/` is empty.
- [x] 4.3 Render with headless Chrome, with and without `--force-dark-mode`, served over `http://`. Pages:
  - `/bpc/class_12/5_kahap/` (photo)
  - `/ipc/class_16/3_vowel_1/` (pacman + arrow)
  - `/anki/updating/` (screenshot pairs)
  
  Save the screenshots in the scratchpad and look at them with Read.
  → verify, in dark mode:
  - the coin photo is dimmed and not inverted
  - pacman/arrow look the same as in light mode
  - the Anki images are the `-d` versions
  - in light mode, no image has a filter

## Phase 5 — Docs and final verification
- [x] 5.1 `README.md` line 15: extend the `identity/` line with "plus the course palette override (`courses-variables.css`) and the logo/favicon in `identity/assets/`".
  → verify: `git diff README.md` changes only that line.
- [x] 5.2 `kamma/tech.md` → Resources: add bullets for
  - `identity/courses-variables.css`: course colours live only here; primary = DPD's `--primary-alt`; never edit `dpd-variables.css`/`dpd.css`, they mirror upstream
  - `identity/assets/`: logo SVG and 96×96 favicon PNG, published at `assets/`, with the re-render Chrome command copied from handoff §4.2
  - palette: 3 entries, auto first (`material/brightness-auto`); Material remembers the choice in `localStorage` `__palette`
  - dark-mode images: any `-b.png`/`-d.png` pair, in any folder, is swapped by `identity/theme-images.js`; every other content image is dimmed (`brightness(.85)`) in `identity/extra.css`, except pacman/arrow. To give a new image a real dark version, add it as a `-b.png`/`-d.png` pair and link the `-b.png`
  → verify: `git diff kamma/tech.md` shows only these additions.
- [x] 5.3 Python validation on `scripts/generate_mkdocs_yaml.py` and `tests/test_restyle.py`:
  - `uv run ruff check --fix <f>`
  - `uv run ruff format <f>`
  - `uv run pyright <f>`
  - `uv run --with pyrefly pyrefly check --min-severity warn <f>`
  - then `uv run pytest tests/test_restyle.py -v` and `uv run pytest tests/test_generate_mkdocs_yaml.py -v`
  → verify: all clean, all tests pass, no pyrefly warnings.
- [x] 5.4 Final checks.
  → verify:
  - `uv run python scripts/generate_mkdocs_yaml.py; and uv run mkdocs build` gives no new warnings
  - `git status --short` shows no path under `docs/`; the only changes are this thread's files plus the pre-existing `kamma/audit/bpc-key-audit.md`
  - `cmp identity/dpd-variables.css ../dpd-db/identity/css/dpd-variables.css` prints nothing
- [~] 5.5 Owner handover. List what to check in `uv run mkdocs serve`, in light, dark and auto:
  - home page, `/bpc/class_4/1_review/`, `/bpc/class_6/4_subst/`, one `bpc_key` page, `/bpc/class_12/5_kahap/`, `/ipc/class_16/3_vowel_1/`, `/anki/updating/`
  - tab labels, header logo, nav drawer at phone width, search panel, footnote pop-up
  - the tab icon next to digitalpalidictionary.github.io
  
  Give the draft commit message: `Related to #10 restyle website: course palette, dpd logo, favicon, automatic light/dark mode, softened photos in dark mode`.
  → verify: the report states what was tested and what was not (Safari, mobile, PDFs).

## Execution notes (2026-11-16)
- Deviation: the handoff §4.2 favicon command has `src='identity/assets/...'`, but `temp/fav.html` resolves it relative to `temp/`, giving a broken-image render. Used `../identity/assets/courses-logo.svg`; `kamma/tech.md` carries the corrected command.
- Deviation: the dark-image rule is a top-level `[data-md-color-scheme="slate"] .md-typeset img:not(...)...` rule (not nested), so test (h) can match it exactly.
- Headless Chrome: `--force-dark-mode` did not change `prefers-color-scheme`; `--blink-settings=preferredColorScheme=0` (dark) / `=1` (light) did. Dark gives `slate`, light gives `default`.
- PRE-EXISTING, NOT CAUSED BY THIS THREAD (same failures on a clean HEAD worktree): `test_generate_pdfs.py::test_pdf_copy_paste_pali_diacritics` ('Pāḷi' becomes 'Pālṭi' in PDF copy/paste), `test_ssg_scripts.py::test_generate_indexes`, `test_ssg_scripts.py::test_update_css` (F14).
- Verified: 10 tests pass (`test_restyle.py`, `test_generate_mkdocs_yaml.py`); ruff, pyright, pyrefly clean; build has no warnings; `site/index.html` has icon, logo, Inter, custom palette and the auto palette input first; `git status` shows nothing under `docs/`; `dpd-variables.css` is still identical to upstream.
- Screenshots (scratchpad): coin photo dimmed in dark and untouched in light; pacman/arrow unchanged; Anki `-d` images in dark; tab bar `#0052a3` with readable labels and the `dpd` logo in both schemes.
