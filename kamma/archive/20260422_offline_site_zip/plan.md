# Plan: Offline Website ZIP in GitHub Releases

## Phase 1: Extend the Release Workflow

- [x] Open `.github/workflows/release_class.yaml` and read it fully before touching anything.
  → verify: file read successfully, understand all existing steps and env vars

- [x] After the "Install dependencies" step (`uv sync --frozen`) and before "Run pre-processing", add two new steps:

  **Step 1 — Web pre-processing:**
  ```yaml
  - name: Run web pre-processing
    run: bash scripts/web_preprocessing.sh
  ```

  **Step 2 — Build MkDocs site:**
  ```yaml
  - name: Build MkDocs site
    run: uv run mkdocs build
  ```

  These must come BEFORE the "Create archives" step so the `site/` folder exists when zipping.
  → verify: steps appear in the correct position in the YAML (after `uv sync`, before `Create archives`)

- [x] In the "Create archives" step, add a line to zip the `site/` folder. Append to the existing `run:` block (after the `docx_exports` zip commands):
  ```yaml
  cd ..
  zip -r ${{ env.OUTPUT_DIR }}/${{ env.SITE_ZIP }} site/
  ```
  → verify: the zip command is inside the same `run:` block, at the correct indentation

- [x] Add the new env var `SITE_ZIP` to the `env:` block at the top of the job (alongside the existing ZIP names):
  ```yaml
  SITE_ZIP: website_offline.zip
  ```
  → verify: env var defined at job level, consistent with others

- [x] Add `website_offline.zip` to the `files:` list in the "Create and Upload Release" step:
  ```yaml
  ${{ env.OUTPUT_DIR }}/${{ env.SITE_ZIP }}
  ```
  → verify: appears in the `files:` list; also add a line to the release `body:` text explaining the new asset:
  ```
  - Website offline archive: `website_offline.zip` — unzip and open `index.html` in a browser
  ```

- [x] Phase 1 verification: read the full final `release_class.yaml` and confirm:
  - `SITE_ZIP` env var is defined
  - `web_preprocessing.sh` and `mkdocs build` steps are present and before "Create archives"
  - zip command for `site/` is in "Create archives"
  - `website_offline.zip` is in the release files list
  → verify: no YAML indentation errors (count spaces carefully — this file uses 2-space indent throughout)

---

## Phase 2: Update downloads.md

- [x] Open `docs/downloads.md` and read it fully.
  → verify: file read, understand existing structure and link format

- [x] Add a new section **above** the existing "Beginner Pāḷi Course (BPC)" section (but below the intro paragraph). Insert:

  ```markdown
  ## Offline Website

  Download the entire website for offline use on a laptop or desktop computer.

  - [Offline Website (ZIP)](https://github.com/digitalpalidictionary/dpd-pali-courses/releases/latest/download/website_offline.zip)

  **How to use:** Download the ZIP, unzip it, then open `index.html` in any browser (Chrome, Firefox, Safari).

  > Note: The search bar will not work when browsing locally. All course content and navigation work normally.
  ```

  → verify: section appears above BPC section; Markdown is clean (no raw HTML, no `&nbsp;`); link uses the same `/releases/latest/download/` pattern

- [x] Phase 2 verification: read the full `docs/downloads.md` and confirm the new section looks correct and clean.
  → verify: no formatting regressions; existing links unchanged

---

## Phase 3: Final Check

- [x] Run `uv run mkdocs build` locally to confirm the site builds without errors after any changes.
  → verify: command exits 0, `site/` folder is produced

- [x] Confirm the broken DOCX link in `downloads.md` (`beginner_pali_course_docx.zip`) is noted but NOT changed — it is out of scope.
  → verify: the original line is untouched in the file

- [x] Prepare commit: `git add .github/workflows/release_class.yaml docs/downloads.md`
  → verify: only these two files staged; present draft commit message to user:
  `#offline: add website_offline.zip to github releases, update downloads.md`
