# Plan: Mark sandhi/compound parts with hyphens instead of `\#`

Spec: `kamma/threads/20261202_sandhi-comp-parts-marking/spec.md` (read first; notation, counts, owner rulings).

## Architecture Decisions
- **Tooling before content:** `verify_key.py` skips part rows by their `\#` prefix; converting first would flood it with false word warnings. The checker learns the hyphen form first (still accepting `\#`).
- **One-off script** `kamma/threads/20261202_sandhi-comp-parts-marking/convert_parts.py` (not regular tooling, so no README entry). Report-only by default, writes with `--apply`. It also does the audit footnote remap, so no number is changed by hand.
- **`\#` support kept in `sbs_sync.py`**: symlinked into study-tools, not yet converted.
- **DOCX fix in `scripts/generate_docx.py`**: Clean Markdown forbids escapes in the sources.
- **Footnote numbering by the existing `scripts/renumber_footnotes.py`** (renumbers refs and definitions together); only the audit, which it does not read, needs a remap, done by text match.
- **Not abstracted:** no shared "part row" parser; three consumers, one small change each.

## Phase 1 — Tooling accepts both markers

> Note: `tests/` is gitignored (the three test files are local only). `tests/test_generate_docx.py` has 2 PRE-EXISTING failures (`--folder bpc_hi` removed from argparse choices in commit d4a8a4a0), not caused by this thread.
- [x] Baseline: run `uv run python kamma/edits/scripts/verify_key.py`, save the output to `kamma/threads/20261202_sandhi-comp-parts-marking/baseline_verify.txt` (note exit code and number of `words` warnings); run `uv run python scripts/renumber_footnotes.py --dry-run`.
  → verify: verify_key exits 0; renumber dry run reports no changes.
- [x] `kamma/edits/scripts/verify_key.py`: in `check_words`, a part row is one whose first cell starts with `\#` or (course `ipc` only; bpc keys have real word rows like `sammā-`) whose word (after removing `**`, footnote refs, annotations) starts or ends with `-`. Check where `clean_word`'s result is compared and that a hyphen left in it causes no false finding. Tests in `tests/test_verify_key.py`: keep the `\\#\\#byāpanna` stray case, add `--byāpanna (or vyāpanna)`; add `check_words` cases (ipc: sandhi row + `na-` / `-ahaṃ` rows → no warning; bpc: a hyphen row is still checked).
  → verify: `uv run pytest tests/test_verify_key.py -v`, all pass.
- [x] `kamma/edits/scripts/sbs_sync.py`: in the table-word parse, also `.strip("-")` after removing `\#`/bold. Test in `tests/test_sbs_sync.py`: row `| -ahaṃ | pn | … |` parses to `ahaṃ`.
  → verify: `uv run pytest tests/test_sbs_sync.py -v`, all pass.
- [x] `scripts/generate_docx.py`: on lines starting with `|` of the markdown handed to pandoc, replace each run of 2+ `-` touching a character that is not space, `|` or `-` with the same number of `\-`; separator rows unchanged. Test in `tests/test_generate_docx.py`: `brahma--`, `--cariyassa`, `x---`, `---y` escaped; `| --- | --- |` and non-table lines unchanged.
  → verify: `uv run pytest tests/test_generate_docx.py -v` passes; pypandoc `plain` output of a sample table shows literal `--` and `---`.
- [x] Phase check: on each touched `.py`: `uv run ruff check --fix`, `uv run ruff format`, `uv run pyright`, `uv run --with pyrefly pyrefly check --min-severity warn`; rerun `verify_key.py`.
  → verify: all clean; verify_key output identical to baseline (done: only the bpc/ipc warning counts matter, both equal baseline).

## Phase 2 — Convert the markers
- [x] Write `convert_parts.py` (one-sentence docstring first). Parse table rows; depth = count of `\#` at the start of the first cell (also inside a leading `**`); group siblings as in spec §2; rewrite each `\#`-prefixed word token with `-` × depth by position, per word in stacked (` / `) cells, hyphen inside bold and before annotations (`(ca)`, `[ca]`, `(or …)`) and footnote refs. Report one-member groups, unparseable cells, and every group of 4+ parts. Default dry run (report + sample diff); `--apply` writes.
  → verify: dry run on `docs/ipc_key/*.md docs/bpc_ex/11_class.md`; check by eye 10 converted rows incl. `\#\#brahma`, `\#ceto (or) / \#cetaso`, `**\#samaṇa** (ca)`, `\#\#\#samudaya [ca]`, a 3-part middle member; 0 one-member groups and 0 unparseable cells (otherwise stop and report to the owner).
- [x] Run with `--apply`.
  → verify: `grep -rF '\#' docs/ipc_key docs/bpc_ex/11_class.md` finds nothing; `git diff --numstat` shows added = deleted per file; a diff check (in the script, `--check`) confirms every changed line equals its old line after removing `\#` and `-` from the first cell, other cells byte-identical: 0 mismatches.
- [x] Write `kamma/threads/20261202_sandhi-comp-parts-marking/hand_check.md`: groups of 4+ and anything flagged (file, Pāḷi word, rows; no line numbers).
  → verify: the file lists the groups the report found (expected ~5: 3×4, 1×5, 1×6).
- [x] Phase check: `verify_key.py`.
  → verify: exits 0; `words` warnings ≤ baseline.

## Phase 3 — Explaining footnotes

> Done 2026-12-02: new definitions sit after their item (as the other definitions do); refs became ipc_key `[^1]` (kāya-), `[^3]` (brahma--), `[^30]` (samudaya---), bpc_ex `[^13]`. ipc_key now has 91 footnotes, bpc_ex 17. `before.json` / `after.json` hold the ipc_key maps (88 → 91).
- [x] Before any footnote change: `convert_parts.py footnote-map --save before.json` records every ipc_key footnote as number → (file, definition text), and lists the `[^N]` quoted in `kamma/audit/ipc-key-audit.md`.
  → verify: `before.json` written in the thread folder; every audit `[^N]` has exactly one entry.
- [x] Insert the footnotes (texts in spec §4) with temporary numbers `[^900]`–`[^902]` (definitions with the file's other definitions): first one-hyphen part in `docs/ipc_key/16_class.md` (`kāya`), first two-hyphen part in 16_class (`brahma--`), first three-hyphen part in `docs/ipc_key/19_class.md` (`samudaya`, before ` [ca]`); single-hyphen one in `docs/bpc_ex/11_class.md` (`[^903]`).
  → verify: each ref sits after the hyphenated word; each temporary number has one ref and one definition.
- [x] `uv run python scripts/renumber_footnotes.py --dry-run`, then without `--dry-run`.
  → verify: dry run changes only `docs/ipc_key` and `docs/bpc_ex` files; `uv run python kamma/audit/scripts/mech_checks.py docs/ipc_key --folder-footnotes` and the same for `docs/bpc_ex` report no footnote findings.
- [x] Phase check: `verify_key.py`.
  → verify: exits 0.

## Phase 4 — Audit references
> **Drift found at Phase 3 (2026-12-02):** the audit's footnote numbers are already stale against the key as it stood before this thread (audit: 55 footnotes, `diṭṭhī[^50]`; key at HEAD: 88 footnotes, that row is `[^82]`), because the key's footnotes were renumbered after the audit was written. A (file, text) remap from `before.json` cannot work. Fix: resolve each audit footnote mention (`[^N]`, prose `footnote N`, `Ids 1–55`) by meaning to the footnote it names in the current key, then to its post-renumber number; list each in the report. `convert_parts.py --remap-audit` is replaced by a hand-checked table.

- [x] ~~Dropped, owner ruling 2026-12-02 (review): audit footnote numbers left as they are, the audit is a snapshot.~~ `convert_parts.py footnote-map --save after.json`, then `convert_parts.py remap-audit before.json after.json` rewrites each audit `[^N]` by matching (file, definition text); stops on a zero or ambiguous match.
  → verify: rerun the map: every audit `[^N]` now resolves to the same definition text as in `before.json`.
- [x] Rewrite all 49 `\#` mentions in `kamma/audit/ipc-key-audit.md` in the new notation, position taken from the converted key at the cited file and line; reword prose about levels in hyphen terms. Edit on top of the owner's uncommitted changes; never revert.
  → verify: `grep -cF '\#' kamma/audit/ipc-key-audit.md` = 0; spot-check 5 rewritten references against the cited key lines.

## Phase 5 — Rule and study-tools draft
- [x] Add **Parts of sandhi and compounds (owner rule).** to `kamma/edits/common.md` → Rules, after "Straight apostrophe in Pāḷi": hyphen notation, count = depth, first/middle/last, hyphen next to the word (inside bold, before annotations), one explaining footnote at the first occurrence of each depth per course folder. ~5 lines. Edit on top of the owner's uncommitted changes.
  → verify: `git diff kamma/edits/common.md` shows only the new paragraph besides the owner's existing changes.
- [x] Write `../sasanarakkha/study-tools/kamma/draft/sandhi-comp-parts-marking.md` (style of `kamma/draft/clean-markdown.md`): same conversion for all study-tools `docs/` (54 files; counts in spec) and `data/patimokkha_word_by_word.tsv` (`- ` prefix in the `pali` column; check deeper forms); change the TSV and `scripts/generate_patimokkha.py`, not the generated pages; study-tools `scripts/verify_key.py` reads the TSV; remove the `\#` fallback from shared `sbs_sync.py` after conversion; pointers to the rule in `common.md` and this thread's `convert_parts.py`.
  → verify: file exists; `git -C ../sasanarakkha/study-tools status --short` shows it as this thread's only change there.

## Phase 6 — Final check
- [x] `uv run python kamma/edits/scripts/verify_key.py`
  → verify: exits 0.
- [x] `uv run pytest tests/test_verify_key.py tests/test_sbs_sync.py tests/test_generate_docx.py -v` (only these, never the full suite).
  → verify: all pass.
- [x] ruff / pyright / pyrefly on every touched `.py`, incl. `convert_parts.py`.
  → verify: clean.
- [x] `git status` / `git diff --stat`.
  → verify: changed = `docs/ipc_key/*`, `docs/bpc_ex/11_class.md`, the audit, `common.md`, the 3 scripts, 3 tests, the thread folder; the owner's `docs/bpc_key/{2,3,12}` diffs unchanged from session start.
- [x] Report to the owner: the hand-check list from `hand_check.md`, tested / not tested (full DOCX and PDF builds not run), draft commit message. No commit.
  → verify: report given.
