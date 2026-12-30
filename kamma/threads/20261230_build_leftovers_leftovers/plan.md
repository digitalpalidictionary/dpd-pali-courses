# Plan: what is left of the build leftovers

**GitHub issue:** ref #14 (task 1 only). The numbers are those of `spec.md`.

- [ ] 1. The owner looks at `bpc_ex.docx` and `ipc_ex.docx` and chooses 2600 or 3000; change the widths if needed.
  → verify: the owner's answer is written here; both rows add up to 9228 and `tests/test_generate_docx.py` passes.
- [ ] 1a. When the width is decided and released, comment on issue #14 with the owner's yes; leave the issue open.
  → verify: the comment is visible and names a release that holds the change.
- [ ] 2. After the next push, look at the release run.
  → verify: the "Run tests" step is green and the new release is on the pushed commit.
- [ ] 3. Remove the unused `fix_internal_links` from `scripts/generate_pdfs.py`.
  → verify: `rg fix_internal_links scripts tests` finds nothing; `tests/test_generate_pdfs.py` passes.
- [ ] 4. Correct the draft path in `kamma/audit/decisions.md`.
  → verify: the file at the new path exists; `uv run python kamma/edits/scripts/decisions.py check` exits 0.
- [ ] 5. At the next real vocabulary refresh, run a build with `--refresh-vocab`.
  → verify: `docs/generated/` is renewed and the build ends without an error.
- [ ] 6. Ask the owner whether study-tools gets the link fix and a test step.
  → verify: the answer is written here.
