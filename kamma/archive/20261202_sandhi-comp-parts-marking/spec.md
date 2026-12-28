# Spec: Mark sandhi/compound parts with hyphens instead of `\#`

## Overview
In the keys, parts of a sandhi or compound are marked with a `\#` prefix (nested: `\#\#`, `\#\#\#`). The owner wants the notation of `docs/ipc/class_16/13_home_work.md`: a hyphen on the joining side (`na-` / `-ahaṃ`), plain (no added bold). Example (`docs/ipc_key/21_class.md`):

    | nāhaṃ | sandhi | | I not | |
    | na- | ind | neg | not | |
    | -ahaṃ | pn | 1.n.s | I | |

Plus: explaining footnotes, the rule in `kamma/edits/common.md`, the audit's references rewritten, and a draft in study-tools to do the same there.

## What it should do
1. **Notation (owner rulings, 2026-12-02).** Hyphen count = depth (`\#` → 1, `\#\#` → 2, `\#\#\#` → 3). First part `x-`, last `-x`, middle `-x-`; level 2 `brahma--` / `--cariyassa`; level 3 `x---` / `---y`. The hyphen sits next to the Pāḷi word: inside existing bold (`**\#phuseyyaṃ**` → `**-phuseyyaṃ**`), before an annotation or footnote ref (`**samaṇa-** (ca)`, `---samudaya [ca]`, `--byāpanna (or vyāpanna)`). Stacked cell: each word (`\#ceto (or) / \#cetaso`, `docs/ipc_key/19_class.md`).
2. **Position rule.** Siblings = consecutive marked rows of the same depth under one parent; deeper rows may sit between siblings (children of the earlier sibling); a shallower row ends the group. The conversion script reports (never guesses) one-member groups and unparseable cells, and lists every group of 4+ parts for the owner to check by hand.
3. **Content scope.** `docs/ipc_key/` (15 files: 1922 `\#`, 168 `\#\#`, 10 `\#\#\#`, 14 `**\#…**`) and `docs/bpc_ex/11_class.md` (4 rows). First cell only; no rows added or removed.
4. **Footnotes (owner ruling).** One footnote at the first occurrence of each depth, in course order: first one-hyphen part (`docs/ipc_key/16_class.md`, `\#kāya`), first two-hyphen part (16_class, `\#\#brahma`), first three-hyphen part (`docs/ipc_key/19_class.md`, `\#\#\#samudaya`); `docs/bpc_ex/11_class.md` gets the single-hyphen one only. **Owner ruling 2026-12-02 (review):** bpc compounds are all marked `x-` / `-x-` / `-x` (63 rows in bpc_key and bpc_ex); the bpc footnote moved to class 1 `sammā-` in both `docs/bpc_key/1_class.md` and `docs/bpc_ex/1_class.md`, text: `A hyphen marks a part of a sandhi or compound: "x-" is the first part, "-x" the last, "-x-" a middle part.` Ref in the Pāḷi cell right after the hyphenated word (before an annotation). Texts:
   - 1: `A hyphen marks a part of the sandhi or compound in the row above it: "x-" is the first part, "-x" the last, "-x-" a middle part.`
   - 2: `Two hyphens mark a part of a part: the parts of the one-hyphen row above.`
   - 3: `Three hyphens mark the parts of the two-hyphen row above.`

   Footnotes are numbered continuously per course folder: insert with temporary numbers, then `uv run python scripts/renumber_footnotes.py` (it renumbers refs and definitions together; dry run clean on 2026-12-02, so only ipc_key and bpc_ex change). Later ipc_key footnotes shift by 1–3.
5. **Audit (`kamma/audit/ipc-key-audit.md`).** Rewrite all 49 `\#` mentions in the new notation (quoted rows, suggested fixes, prose about levels), position taken from the cited key line. The audit also quotes key cells containing footnote numbers (e.g. `rules[^44]`, `kammadhāraya[^39]`); the renumber script does not touch the audit. **Owner ruling 2026-12-02 (review):** the audit's footnote numbers (`[^N]`, prose `footnote N`, `Ids 1–55`) were already stale before this thread (audit: 55 footnotes; key at HEAD: 88); they are left as they are, the audit is a snapshot. Line references: the audit's line references are already out of step with the key (fixes A–H were applied after it was written) and the new definitions add a line in `16_class.md` and `19_class.md`; they are left as they are.
6. **Rule in `kamma/edits/common.md`.** Short owner-rule paragraph "Parts of sandhi and compounds" (notation, depth, position, footnotes). Shared with study-tools, intended.
7. **Tooling.**
   - `kamma/edits/scripts/verify_key.py`: `check_words` treats a row as a part row if its first cell starts with `\#`, or (ipc only) its word (bold, footnotes, annotations removed) starts or ends with `-`. In bpc a trailing hyphen marks a real word row (`sammā-`, `eka-`, `na-` in `docs/bpc_key/`), so those stay checked (found in Phase 1: reading hyphens in bpc raised word warnings 464 → 474). `clean_word` keeps stripping `\#`; `norm_word` already strips `-`. Tests in `tests/test_verify_key.py`.
   - `kamma/edits/scripts/sbs_sync.py` (symlinked into study-tools): table parse also strips leading/trailing hyphens; keeps `\#` support until study-tools converts.
   - `scripts/generate_docx.py`: pandoc `smart` (via `format="markdown+hard_line_breaks"`) turns `--` → `–`, `---` → `—` (verified with pypandoc). In table lines escape hyphen runs of 2+ touching a word character as `\-` during DOCX markdown preparation. Website (`mkdocs.yaml`) and PDF (`scripts/generate_pdfs.py`) use no smarty: unaffected.
8. **Study-tools draft.** Write `../sasanarakkha/study-tools/kamma/draft/sandhi-comp-parts-marking.md` (that repo's folder is `kamma/draft/`, singular): same conversion for all study-tools `docs/` (54 files, mostly `docs/6-pali-class/`; 618 `\#`, 57 `\#\#`, 2 `\#\#\#`) and for `data/patimokkha_word_by_word.tsv` (parts marked with a `- ` prefix in the `pali` column, e.g. `- sammā`; read by `scripts/generate_patimokkha.py` and study-tools' own `scripts/verify_key.py`). Points to the rule in `common.md` and this thread. Draft only.

## Assumptions & uncertainties
- Verified 2026-12-02: marker counts; no hyphen in any key word cell; no one-member groups (prototype: 939×2, 77×3, 3×4, 1×5, 1×6 parts); pandoc dash conversion; `renumber_footnotes.py` covers the six course folders and its dry run is clean; the audit quotes footnote numbers.
- Assumed: footnotes once per course folder (continuous numbering), not per class page; the Pāḷi cell holds the ref; TSV `- ` may have deeper forms (study-tools thread checks).
- Side issue, not fixed: pandoc also curls `'` → `’` in DOCX (conflicts with the straight-apostrophe rule).
- `kamma/audit/ipc-key-audit.md` and `kamma/edits/common.md` have uncommitted owner edits: edit on top, never revert. `docs/bpc_key/{2,3,12}_class.md` (dirty) untouched.

## Constraints
- Data preservation: apart from the marker and the new footnotes, every cell byte-identical.
- No HTML or escapes in the sources.
- `uv run python kamma/edits/scripts/verify_key.py` exits 0; full Python validation on touched `.py` files.
- Conversion script in the thread folder (one-off; no README entry).

## How we'll know it's done
- `grep -rF '\#' docs/ipc_key docs/bpc_ex/11_class.md kamma/audit/ipc-key-audit.md` finds nothing.
- Diff check: every changed line differs only in its first cell (or is a new or renumbered footnote line); after removing hyphens, `\#` and footnote refs, old and new cells are equal.
- New footnotes at the stated rows; numbering continuous; audit footnote numbers left as they are (owner ruling).
- `verify_key.py` exits 0 with no more `words` warnings than before; targeted tests pass; sample DOCX conversion shows literal `--` / `---`.
- Study-tools draft exists; the hand-check list (groups of 4+ and anything flagged) is given to the owner.

## What's not included
- Converting study-tools (draft only); other audit notation clean-up; the DOCX apostrophe curling.
