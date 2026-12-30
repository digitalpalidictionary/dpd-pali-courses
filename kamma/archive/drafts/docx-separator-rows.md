# Draft: keep `| :--- |` separator rows out of the hyphen escape (DOCX)

- **Origin:** review of the study-tools thread `20261228_shared_audit_skill`, 2026-12-29; written here at the owner's request.
- **Status:** draft. Nothing is implemented here. study-tools has the fix.
- **Waits for:** thread `20261229_docx_exercise_tables`, which changes the same script and test file.
- **Scope:** `scripts/generate_docx.py`, `tests/test_generate_docx.py`.

## Problem

`HYPHEN_RUN_RE` protects word parts (`brahma--`, `---samudaya`) from pandoc, which would turn `--` and `---` into dashes. It also matches a table separator row with a colon: `| :--- |` becomes `| :\-\-\- |`. Pandoc then sees no table, and the whole table is lost in the DOCX.

No page in `docs/` here has such a row (searched 2026-12-29), so nothing is broken now. In study-tools it hit 499 tables on 236 pages. The current test uses only `| --- |` and does not find the fault.

## Fix

1. Test first, in `tests/test_generate_docx.py`; it must fail before the change:

   ```python
   def test_alignment_separator_stays(self):
       """`| :--- |` is a separator row; escaped, the table is lost."""
       for row in ("| :--- | ---: |", "|:---|:---:|", "| :-- | --: |"):
           self.assertEqual(escape_part_hyphens(row), row)
   ```

2. In `scripts/generate_docx.py`, add `:` to both character classes:

   ```python
   # The `:` keeps alignment separator rows (`| :--- |`) out; escaped, pandoc sees no table.
   HYPHEN_RUN_RE = re.compile(r"(?<=[^\s|:-])-{2,}|-{2,}(?=[^\s|:-])")
   ```

3. Check: `uv run pytest tests/test_generate_docx.py -v`, and ruff, pyright and pyrefly on both files. The combined Markdown of all course folders must be the same before and after the change; then the DOCX files do not change.
