## Thread
- **ID:** 20261202_sandhi-comp-parts-marking
- **Objective:** Mark sandhi/compound part rows with hyphens (count = depth, side = position) instead of `\#`, with explaining footnotes, rule, tooling and a study-tools draft.

## Files Changed
- `docs/ipc_key/16–29_class.md`, `docs/bpc_ex/11_class.md` — 2142 part cells converted; 3 + 1 explaining footnotes
- `docs/bpc_ex/13_class.md`, `14_class.md` — footnote numbers shifted +1 by `renumber_footnotes.py` (expected)
- `kamma/audit/ipc-key-audit.md` — 27 lines: `\#` mentions rewritten in hyphen notation
- `kamma/edits/common.md` — rule "Parts of sandhi and compounds"
- `kamma/edits/scripts/verify_key.py` — `is_part_cell` (ipc reads hyphens as part markers); docstring
- `kamma/edits/scripts/sbs_sync.py` — table word also strips `-`
- `scripts/generate_docx.py` — `escape_part_hyphens` stops pandoc smart turning `--`/`---` into dashes
- `tests/test_{verify_key,sbs_sync,generate_docx}.py` (gitignored, local) — new cases
- `../sasanarakkha/study-tools/kamma/draft/sandhi-comp-parts-marking.md` — draft (untracked there)

## Findings
| # | Severity | Location | What | Why | Fix |
|---|----------|----------|------|-----|-----|
| 1 | minor | `kamma/edits/scripts/verify_key.py` `is_part_cell` | Replacement-notation parts (`sayaṃ- > saṃ`, `dvi- > dva > dvā [ca]`, `dvi- > di`, `eka- > ekī`) not read as parts | 4 false word warnings; hidden because the net ipc count still fell (52 → 51) | **Fixed:** test only the text before ` > `; test row added |
| 2 | minor | `verify_key.py` module docstring | Still said word cells are `\\#word` | Agent-facing guide stale | **Fixed** |
| 3 | minor | bpc keys and exercises | Reviewer misread `acira-` etc. as words; owner: they are compound parts, and bpc's last parts lacked the hyphen (`acira-` / `pabbajitā`) | Two conventions in one course | **Fixed (owner, "all of them")**: 63 rows in 17 bpc_key/bpc_ex files → `-x` / `-x-`; class 2 Extra `viññāṇa-`…`jāti-` left (first parts of separate `x-nirodho`). Log: `kamma/edits/history/20261202_02_bpc11_comp_last_parts.md` |
| 4 | minor | `plan.md` Phase 4 task 1, spec §5 | Audit footnote numbers not remapped | Spec and result disagreed | **Resolved (owner)**: left as a snapshot; spec §5 and plan amended |
| 5 | nit | `convert_parts.py --check` | Reports 106 "mismatches" since Phase 3 (it doesn't know about footnote renumbering) | One-off script; misleading if rerun | None; independent check below covers it |
| 6 | nit | `kamma/edits/common.md` rule | Example `sutā-[^14]` exists nowhere in the keys | Illustrative only | Optional |
| 7 | pre_existing | `docs/ipc_key/20_class.md` `yathādhammaṃ` | Footnote (now 39, was 36) on `abyayībhāva` talks about `puna(r)` (CodeRabbit) | Same pairing at HEAD; not this thread | Out of scope |
| 8 | minor | `docs/bpc_ex/11_class.md` footnote, `docs/bpc_key/`, `kamma/edits/common.md` rule | After fix 3 the first bpc part is in class 1 (`sammā-` / `-sambuddhassa`), but the bpc_ex footnote sits in class 11 and bpc_key has none; bpc has no compound row "above" the parts, unlike the footnote/rule wording | Violates the rule "once per course folder, at the first part" | **Fixed (owner)**: footnote moved to class 1 `sammā-` in bpc_key and bpc_ex, bpc wording without "row above"; renumbered (bpc_key 10, bpc_ex 17 footnotes, continuous); rule in `common.md` and spec §4 updated |

CodeRabbit's two "major" consumer questions were refuted: only `verify_key.py` and `sbs_sync.py` parse `\#` (repo-wide grep of `.py/.js/.sh`); `generate_docx.py` never classified rows.

## Fixes Applied
- Findings 1 and 2 (`verify_key.py`, `tests/test_verify_key.py`). Test fails without the fix, passes with it.
- Finding 3: 63 bpc first cells (owner-approved); `is_part_cell` docstring reason updated.
- Finding 4: spec §5 / plan amended to the owner ruling.
- Finding 8: bpc footnote moved and reworded, `renumber_footnotes.py` run (13 bpc files), rule and spec updated.

## Test Evidence
- Independent HEAD-vs-tree script (scope: all 14 ipc_key files + bpc_ex 11/13/14, every changed line): 0 lines differ beyond first-cell `\#`/`-` and footnote numbers mapped by definition text → pass
- Independent position/depth script (scope: all 2142 part cells, groups rebuilt from HEAD `\#` depth): hyphen count = old depth, first/middle/last correct, stacked cells consistent → pass (2 hits were checker artefacts on `(ṃ)`/`(s)`)
- `grep -rF '\#' docs/` → only 4 non-marker uses (`Possibility \#1`, a table header) → pass
- `uv run python kamma/edits/scripts/verify_key.py` (both courses) → exit 0; word warnings bpc 464 (= baseline), ipc 47 (baseline 52)
- `uv run pytest tests/test_verify_key.py tests/test_sbs_sync.py tests/test_generate_docx.py` → 124 pass, 2 fail (pre-existing `--folder bpc_hi` tests; `bpc_hi` absent from HEAD argparse choices)
- bpc fix: every changed line = old line + one `-` in the first cell (63/63); `verify_key.py` exit 0, bpc warnings 464 (unchanged), ipc 47
- bpc footnotes: per folder every ref has a definition, numbering 1..N continuous (bpc_key 10, bpc_ex 17); HEAD-vs-tree check on all changed bpc files: only markers and footnote numbers differ (mapped by definition text); double-space lines unchanged (924)
- ruff / ruff format / pyright / pyrefly on the 3 scripts + `convert_parts.py` → clean
- pypandoc `plain` on an escaped sample table → literal `brahma--`, `---samudaya`; no table line in `docs/` has a 2+ hyphen run outside the first cell
- `coderabbit review --agent --type uncommitted` → 3 findings (handled above)

## Not Verified
- Full DOCX and PDF builds; website render.
- The 5 groups of 4+ parts and the rule-based cells in `hand_check.md` (owner hand check).
- Audit rewrite: 10 forms spot-checked against the key (all found or are suggested new rows), not all 27 lines.
- Study-tools draft read for presence only.

## Verdict
PASSED — all findings fixed or resolved by owner ruling; finding 7 is pre-existing and out of scope.
- Review date: 2026-12-02
- Reviewer: Claude Opus 5.5 (fresh session, independent of the implementation)
