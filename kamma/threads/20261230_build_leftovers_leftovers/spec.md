> **Not approved:** confirm with the user before you start.

# Spec: what is left of the build leftovers

**Origin:** thread `20261230_build_leftovers`, now in `kamma/archive/`. **GitHub issue:** ref #14 (item 1 only).

1. **Word exercise tables.** The first column is now 2600 twips; 34 of 8192 words still break, among them `brahmacariyapariyosānaṃ` (needs 2999). With 3000, 13 would break and "English" would have 2825 in the 5-column tables. The owner has not looked at the tables yet. Certain; measured with Aptos, not in Microsoft Word.
2. **Release workflow.** The new "Run tests" step has not run on GitHub. It passes in a fresh clone.
3. **`scripts/generate_pdfs.py`, `fix_internal_links`** has no caller. Certain.
4. **`kamma/audit/decisions.md`**, row of 2026-12-28 on the hyphen notation: names `kamma/drafts/sandhi-comp-parts-marking.md`, which is in `kamma/archive/drafts/`. Certain.
5. **`--refresh-vocab`** was tried only with a stub.
6. **study-tools:** `generate_docx.py` and `generate_pdfs.py` make link targets from the file name only, so equal names can share a target; `generate_documents.yaml` has no test step. Read in the source, no wrong link was looked for there. That repo is changed only with the owner's approval.
