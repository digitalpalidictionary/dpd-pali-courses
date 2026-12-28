## Thread
- **ID:** 20261113_bpc_audit_todos
- **Objective:** Implement the four content `[TODO]` items in `kamma/audit/bpc-audit.md` (BPC lesson/ex/key) and remove their audit rows; `<br>` TODO deferred.

## Files Changed
- `docs/bpc/class_5/5_trans.md` — transitive example → `mitto saggassa maggaṃ ācikkhati` (DN31.13 simpl) + translation
- `docs/bpc_ex/5_class.md` — ex. 29 header and word rows replaced (no `nt.` hints)
- `docs/bpc_key/5_class.md` — ex. 29 header, 4 analysed rows, bold translation
- `docs/bpc/class_2/2_alphabet.md` — `cathouse` → `boathouse`
- `docs/bpc/class_6/4_subst.md` — "Substantives (guṇanāma)" → "Possessives (atthyattha)", footnote 18 rewritten, 3 body mentions
- `docs/bpc/class_11/4_abl_sep.md` — dropped "or substantive"
- `docs/bpc/index.md`, `docs/bpc/class_6/index.md` — nav titles regenerated from H1
- `kamma/audit/bpc-audit.md` — 4 rows deleted (§A 1, §I 3); `<br>` bullet and Summary untouched

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | nit | `spec.md` "How we'll know it's done" | `grep "pupph"` criterion is over-broad: matches unrelated `pupphabhāṇī` in `bpc_ex/13_class.md:259,273`, `bpc_key/13_class.md:311,330`. | Criterion as written cannot return "no output"; the intent (no DN16.27 example left) is met. | None needed; note only. |
| 2 | nit | `plan.md` 2.2 | "Paste outputs here" not done; no draft commit message recorded in the thread. | Weaker audit trail for finalize. | Evidence is recorded below; draft commit message at finalize. |

Rejected external findings:
- CodeRabbit (minor): "DN31.13 should be DN31.24". Rejected — the course uses DPD's section numbering (DPD `ācikkhati 2` source = DN31.13; laziness passage = DN31.11; existing DN16.27 refs match DPD), not SuttaCentral segment numbers.
- CodeRabbit (major) on `kamma/audit/ipc-audit.md:419` — out of scope; that file belongs to another session (`20261113_ipc_reaudit`).

## Fixes Applied
- None.

## Test Evidence
- Diff review of all 9 thread files vs spec (scope: every changed line) → matches spec strings exactly, incl. U+FF65 `･` in roots.
- `grep -rni "substantive" docs/bpc docs/bpc_ex docs/bpc_key` (scope: all BPC en folders) → no output; `ca**th**ouse`, `okiranti`, `DN16.27 … pupphā` → no output.
- `grep -c "\[TODO\]" kamma/audit/bpc-audit.md` → 1 (the `<br>` bullet).
- `uv run python scripts/verify_key.py` (scope: whole bpc + ipc, project mode) → exit 0; bpc word-coverage warnings 465 = same as HEAD (checked in a detached worktree), so no new warnings.
- `uv run python scripts/check_sutta_links.py` on `docs/bpc`, `docs/bpc_ex`, `docs/bpc_key` → each exit 0.
- `dpd_lookup.py mitta sagga magga ācikkhati` → genders/roots match key rows (mitta masc √mitt; sagga 1.2 masc √sar 4; magga √magg; ācikkhati 2 √cikkh, DN31.13).
- `coderabbit review --agent --base main --type uncommitted` → completed, 2 findings, both rejected above.

## Not Verified
- Rendered site (`mkdocs serve`) not built; `generate_mkdocs_yaml.py` output (gitignored) not inspected.
- Root group for √sar 4 ("1 a") and meaning "shine" taken from spec's DB check, not re-queried in the roots table.
- `docs/bpc_hi*` mirrors intentionally keep old text (out of scope).
- Unrelated dirty files present, not reviewed: `kamma/audit/ipc-audit.md`, `kamma/audit/ipc-key-audit.md`, threads `20261113_br_markup`, `20261113_ipc_reaudit`.

## Verdict
PASSED
- Review date: 2026-11-13
- Reviewer: Claude Opus 5.5 (fresh session, did not implement)
