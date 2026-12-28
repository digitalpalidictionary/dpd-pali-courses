# Spec — Restyle website and icon (GitHub #10)

GitHub issue: #10 "restyle website" — https://github.com/digitalpalidictionary/dpd-pali-courses/issues/10
Source: `kamma/draft/restyle/handoff.md` (facts F1-F16, revised 2026-11-15/16) and `kamma/draft/restyle/preview.png`.
Type: feature.

## Overview
The course site must look like a sibling of the DPD docs site (digitalpalidictionary.github.io) while staying distinct, including the browser-tab icon (owner's comment on #10).

Current state:
- Both sites serve Material's default favicon (identical md5).
- The course site has no logo image.
- Its links come from Material's leftover brown palette.
- It never loads Inter.
- Its tab labels are hard to read in both schemes.

Design:
- Keep DPD's palette exactly and move only the primary one step deeper (course `--primary` = DPD's `--primary-alt`, #0077cc).
- Logo: DPD's own `dpd` letter paths on a #0077cc disc.
- Tab bar #0052a3 with pale-blue labels.
- Material's automatic light/dark ("A") toggle.
- Light-only content images that need it are softened in dark mode.

## What it should do
1. **Palette override.** New file `identity/courses-variables.css`, loaded after `dpd-variables.css`:
   - `--primary: hsl(205, 100%, 40%)` (#0077cc)
   - `--primary-alt: hsl(210, 100%, 32%)` (#0052a3)
   - `--link-on-light: hsl(205, 100%, 35%)` (#0068b2)
   - `--link-on-dark: hsl(198, 100%, 50%)` (#00b2ff)
   - `--on-primary-muted: hsl(205, 65%, 83.3%)` (#b9d9f0)
   - `body[data-md-color-scheme="default"] { --md-typeset-a-color: var(--link-on-light); }` and `body[data-md-color-scheme="slate"] { --md-typeset-a-color: var(--link-on-dark); }`. The `body` prefix is needed to out-rank Material's own rule.
   - It must not redefine `--light`, `--light-shade`, `--dark` or `--dark-shade`.
   - Exact file content: handoff §4.1.
2. **Logo.** `identity/assets/courses-logo.svg` is the exact one-line SVG in handoff §3.2:
   - DPD viewBox `0 0 132.29167 132.29167`
   - a `<circle>` filled #0077cc
   - DPD's three `dpd` letter paths inside one `<g fill="#e5f7ff">` with DPD's group transform
   - no `<text>`
   
   One file serves both schemes.
3. **Favicon.** `identity/assets/courses-favicon.png` is a 96×96 RGBA PNG of that logo, rendered with headless Chrome (command in handoff §4.2).
4. **Config.** In `scripts/generate_mkdocs_yaml.py`, `config["theme"]`:
   - add `logo: assets/courses-logo.svg`, `favicon: assets/courses-favicon.png`, `font: {text: Inter}`
   - every palette entry: `primary: custom`, `accent: custom`
   - `config["extra_css"] = ["dpd.css", "dpd-variables.css", "courses-variables.css", "extra.css"]`
5. **Automatic scheme.**
   - New first palette entry `{media: "(prefers-color-scheme)", primary: custom, accent: custom, toggle: {icon: material/brightness-auto, name: "Switch to light mode"}}`, with no `scheme` key.
   - The dark entry's toggle name becomes "Switch to system preference". The light entry is unchanged.
   - The toggle cycles auto → light → dark → auto.
   - Material's own `localStorage` (`__palette`) memory stays (owner decision 2026-11-16): "A" is the default on a first visit, and a refresh keeps the last choice. No extra JS.
6. **`identity/extra.css` (tabs and logo).**
   - Delete both `.md-logo img { content: url("../assets/dpd-logo….svg") … }` blocks (~lines 58-63 in `[data-md-color-scheme="default"]`, ~153-158 in `"slate"`).
   - Delete the "Navigation Tabs: Light Mode / Dark Mode" rules (~133-139, ~228-234).
   - Extend the existing global `.md-tabs__link` block (~line 246):
     - `.md-tabs { background-color: var(--primary-alt); }`
     - label `color: var(--on-primary-muted); opacity: 1;`
     - `.md-tabs__link:hover, .md-tabs__item--active .md-tabs__link { color: var(--light); }`
   - Change nothing else for this item.
7. **Dark-mode images (`identity/extra.css`).** Image inventory (English course pages, checked 2026-11-16):
   - 7 Anki screenshots exist as `-b.png`/`-d.png` pairs and are already swapped by `identity/theme-images.js`. Leave them alone.
   - `arrow.png`, `pacman-forward.png`, `pacman-backwards.png`: owner decision 2026-11-16, "keep as it is — already good". No filter.
   - `kahapana.png` (coin photo on white, `docs/bpc/class_12/5_kahap.md`): soften in dark mode.
   - No dark-only images exist.
   
   Rule: under `[data-md-color-scheme="slate"]`, every `.md-typeset img` whose `src` does not end in `-b.png` or `-d.png` and does not contain `pacman` or `arrow` gets `filter: brightness(.85)`.
   - Only `kahapana.png` matches today.
   - The rule depends on the filename, not the folder (owner, 2026-11-16). Any future `-b.png`/`-d.png` pair anywhere under `docs/` is skipped, and `theme-images.js` swaps it. Any other image added later is dimmed in dark mode.
   - CSS cannot tell whether an image is light, so "light" means "has no pair suffix". A dark-only image without a suffix would also be dimmed; none exist today.
   - Pairs must be `.png`, because `theme-images.js` only swaps `-b.png`/`-d.png`.
   - No inversion: that would make the photo a negative.
8. **Docs.**
   - `README.md` line 15: the `identity/` description mentions the course palette override and `identity/assets/` (logo, favicon).
   - `kamma/tech.md` → Resources:
     - the two new paths
     - the rule "course colours live only in `courses-variables.css`; never edit `dpd-variables.css`/`dpd.css`, they mirror upstream"
     - the favicon re-render command
     - one line on the 3-entry auto palette
     - one line on dark-mode images: pairs `-b`/`-d` are swapped by JS; other images are dimmed by CSS unless excluded.

## Assumptions & uncertainties
- Verified this session (2026-11-16):
  - the generator's palette and `extra_css`, and that the file write is under `if __name__ == "__main__":`, so importing `config` is safe (`tests/test_generate_mkdocs_yaml.py` already imports the module)
  - the `extra.css` line numbers above
  - `identity/assets/` does not exist
  - `identity/dpd-variables.css` is byte-identical to `../dpd-db/identity/css/dpd-variables.css`
  - Chrome is at `/Applications/Google Chrome.app`
  - `tests/` is gitignored, so the new test is local only
  - the image inventory in item 7, by file listing, references and a look at the files
- From the handoff, not re-measured: the contrast values (6.97, 5.21, 5.27, 8.05) and the prototype observations. The new test recomputes the contrasts.
- §11 of the handoff (auto scheme) was verified on Material 9.7.6; this repo has 9.7.1. Assumed to behave the same; the build and HTML checks confirm it.
- Reading "a variation of DPD's palette" as "deepen only the primary" is an interpretation (7/10). The owner has not seen the 2026-11-15 revision in a browser.
- `font.text: Inter` makes Material load Inter from Google Fonts, the same as DPD does.
- `brightness(.85)` is a visual judgement; the owner approves it in the browser.
- Visitors with an old saved 2-state toggle choice keep it until they cycle the toggle or clear the site data.

## Constraints
- No change in `docs/` (data-preservation rule). No styling in `.md` files.
- Do not edit `identity/dpd-variables.css`, `identity/dpd.css`, `identity/theme-images.js`, `scripts/update_css.py`, `tools/paths.py` or `test_update_css`.
- `mkdocs.yaml` is generated; change only the generator.
- Hindi is out of scope. `kamma/threads/20261113_br_markup/` and `kamma/audit/bpc-key-audit.md` (modified by someone else) are not touched.
- No commit, push or deploy (a push to `main` deploys the site, F16). The owner commits.
- Never run a bare `uv run pytest`.

## How we'll know it's done
- `uv run pytest tests/test_restyle.py -v` passes. It covers:
  - the palette tokens and values, and no redefinition of the base tokens
  - WCAG ≥ 4.5 for the 4 pairs
  - the logo SVG structure
  - the extra.css tab and logo rules and the dark-image rule
  - the `config` `extra_css` order
  - the logo/favicon files existing under `identity/`
  - the 3-entry palette with the auto entry first
- `uv run mkdocs build` gives no new warnings, and `site/index.html` contains:
  - `rel="icon"` → `assets/courses-favicon.png`
  - the logo `<img>`
  - `--md-text-font:"Inter"`
  - `data-md-color-media="(prefers-color-scheme)"` as the first palette input
- Headless Chrome, fresh profile: body scheme is `slate` with `--force-dark-mode` and `default` without it. Dark renders show the dimmed coin photo, unchanged pacman/arrow, and `-d` Anki screenshots.
- `git status` shows no change under `docs/`.
- Ruff, pyright and pyrefly pass on the changed `.py` files.
- Owner check in a real browser (Safari): both schemes plus auto, tab labels, logo, tab icon next to the DPD site, the coin photo in dark mode.

## What's not included
- PDFs/DOCX keep their current styling (handoff decision 3: a separate later step).
- No layout change (decision 5).
- No change to `arrow.png`/`pacman-*.png` (owner decision).
- No dark-only image handling (none exist).
- No fix for `update_css.py` / `test_update_css` (F14).
- No JS reset of the toggle to "A" on refresh.
