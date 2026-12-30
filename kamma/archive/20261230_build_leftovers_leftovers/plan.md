# Plan: what is left of the build leftovers

**GitHub issue:** ref #14 (task 1 only). The numbers are those of `spec.md`.

- [x] 1. The owner looks at `bpc_ex.docx` and `ipc_ex.docx` and chooses 2600 or 3000; change the widths if needed.
  → verify: the owner's answer is written here; both rows add up to 9228 and `tests/test_generate_docx.py` passes.
  Answer (owner, 2026-12-30): "looks ok to me". 2600 stays, no change needed.
- [x] 1a. When the width (2600, decided) is released, comment on issue #14 with the owner's yes; leave the issue open.
  → verify: the comment is visible and names a release that holds the change.
  Evidence (2026-12-30): posted with the owner's yes; it links to the downloads page, which gives `release-20261230-095555`. Issue left open.
- [x] 2. After the next push, look at the release run.
  → verify: the "Run tests" step is green and the new release is on the pushed commit.
  Evidence (2026-12-30): `59792978` pushed, both workflows green with "Run tests"; `release-20261230-095555` is on that commit, and its `bpc_ex.docx` and `ipc_ex.docx` have the 2600 column.
- [x] 3. Remove the unused `fix_internal_links` from `scripts/generate_pdfs.py`.
  → verify: `rg fix_internal_links scripts tests` finds nothing; `tests/test_generate_pdfs.py` passes.
  Evidence (2026-12-30): removed; no match left in `scripts` or `tests`, 17 tests and the Python checks pass.
- [x] 4. Correct the draft path in `kamma/audit/decisions.md`.
  → verify: the file at the new path exists; `uv run python kamma/edits/scripts/decisions.py check` exits 0.
  Evidence (2026-12-30): path corrected, the file exists, the check exits 0.
- [-] 5. At the next real vocabulary refresh, run a build with `--refresh-vocab`.
  → verify: `docs/generated/` is renewed and the build ends without an error.
  Dropped, not run (owner, 2026-12-30): "if problem appear we will deal with that". The build writes `sbs_class` in `dpd.db` and commits `docs/generated/` by itself.
- [x] 6. Ask the owner whether study-tools gets the link fix and a test step.
  → verify: the answer is written here.
  Evidence (2026-12-30): owner: "fix those". No link fix needed: none of the three study-tools PDFs (236, 77 and 58 files) has a repeated file name, so no link is ambiguous; the Word build is switched off in its workflow. Test step: already planned in study-tools, `kamma/drafts/automatic-checks.md`; not changed here.

## Leftovers

None.
