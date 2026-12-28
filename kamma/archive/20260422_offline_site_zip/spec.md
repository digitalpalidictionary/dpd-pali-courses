# Spec: Offline Website ZIP in GitHub Releases

## Overview
Add the full built MkDocs website as a downloadable ZIP (`website_offline.zip`) to the existing GitHub Release workflow. Students can download, unzip, and open `index.html` in any browser for offline access — no internet, no server, no technical knowledge required.

## What it should do

1. The existing `release_class.yaml` CI workflow, after generating PDFs and DOCX files, also:
   - Runs `scripts/web_preprocessing.sh` (same step used by `deploy_site.yaml`)
   - Runs `uv run mkdocs build` to produce the `site/` folder
   - Zips the entire `site/` folder as `output_documents/website_offline.zip`
   - Uploads `website_offline.zip` as an additional asset on the GitHub Release

2. `docs/downloads.md` gets a new section explaining the offline site option:
   - Direct download link to `website_offline.zip` (using the same `/releases/latest/download/` pattern as existing links)
   - Brief student instructions: download → unzip → open `index.html` in browser
   - Honest note that the **search bar will not work** when opened from a local file

## Assumptions & uncertainties
- `web_preprocessing.sh` runs cleanly in the CI environment; it already does in `deploy_site.yaml`, so this is safe to assume.
- The `site/` folder produced by `mkdocs build` is fully self-contained (HTML, CSS, JS, assets). Verified: the `site/` folder already exists locally and contains everything.
- Material for MkDocs 9.7.1 (free tier). The `offline` plugin (Insiders only) is NOT used. Search will not work on `file://` protocol due to browser CORS restrictions — this is a known, accepted limitation.
- The ZIP filename `website_offline.zip` is clear and consistent with the naming convention of other release assets.
- Mobile use: opening a ZIP and browsing from a file manager on iOS/Android is painful. This solution targets **laptop users**. Mobile users are better served by existing PDF downloads — no change needed for mobile.

## Constraints
- Do not remove or change any existing release assets (PDF/DOCX zips).
- Keep `docs/downloads.md` clean Markdown — no raw HTML, no `&nbsp;`.
- The DOCX link in the current `downloads.md` has a broken filename (`beginner_pali_course_docx.zip` vs `beginner_pali_course_exercises_docx.zip` in the workflow). Do NOT fix this silently — note it but don't change it.

## How we'll know it's done
- `release_class.yaml` contains steps that build the MkDocs site and zip `site/` as `website_offline.zip`
- `website_offline.zip` appears in the release assets list on GitHub
- Opening the unzipped `index.html` in a browser shows the full site with working navigation
- `docs/downloads.md` has a new "Offline Website" section with the download link and instructions

## What's not included
- Making search work offline (requires Material for MkDocs Insiders)
- Mobile offline support beyond what already exists (PDFs)
- Any changes to site content or structure
