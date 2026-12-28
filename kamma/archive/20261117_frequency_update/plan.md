# Plan: Frequency and DPD-count checker/updater (GitHub #7)

**GitHub issue:** digitalpalidictionary/dpd-pali-courses#7. Spec: `kamma/threads/20261117_frequency_update/spec.md`. Read it fully first: every definition, regex intent, expected value and footnote text is there. Do not re-decide anything it fixes.

## Architecture Decisions

- **One script, two modes.** `scripts/check_frequencies.py` reports by default; `--write` updates. This matches the owner's choice, and both modes share one computation path.
- **Claim registry as data** at the top of the script: a list of dataclass entries `Claim(file, label, regex, group="n", after=None, value=<callable name>, precision=…)`. Adding a claim is adding data. Kita totals and POS rows are scanned, not listed, because their set changes when sections move.
- **Footnote years maintained through one fixed sentence** (`This data is relevant for the year YYYY.`). The script never needs to know footnote ids, which change on every renumber.
- **Reuse `scripts/renumber_footnotes.py` functions** instead of new numbering code.
- **No shared module in `tools/`.** Nothing else needs these counts. `kamma/audit/scripts/dpd_lookup.py`'s `$DPD_DB` default pattern is copied, not imported (it is an audit helper, and the script must stay independent of audits).
- **The audit remap is a throwaway script in `temp/`.** The owner said audits will disappear, so no audit logic goes into the kept script or the README.
- **Tests in `tests/test_check_frequencies.py`.** `tests/` is git-ignored here, so they are local only. They use small in-memory fixtures (strings, a tiny sqlite DB, a tiny freq dict) and never the real 2.4 GB DB.

## Phase 0 — Baselines

- [x] 0.1 Confirm a clean tree and record the baselines.
  - Run `git status --short` (expected: empty).
  - Run `uv run python scripts/renumber_footnotes.py --dry-run` (expected: `ok`).
  - Run `uv run python kamma/audit/scripts/verify_rows.py docs/ipc kamma/audit/ipc-audit.md > temp/vr_ipc_before.txt`.
  - Run the same for `docs/ipc_key kamma/audit/ipc-key-audit.md > temp/vr_ipckey_before.txt` and `docs/bpc_key kamma/audit/bpc-key-audit.md > temp/vr_bpckey_before.txt`.
  - Save `git show HEAD:docs/ipc/class_21/8_imperf.md`, `…/class_28/1_kita_1.md` and `…/class_28/2_kita_less.md` into `temp/old/`.

  → verify: `tail -1 temp/vr_ipc_before.txt` shows `OK 1019  FAIL 18`, and the three old copies exist. Paste the three tail lines into "Execution notes".

## Phase 1 — One-off doc edits (footnotes, "about")

- [x] 1.1 Rewrite the existing footnotes exactly as the spec's "Rewrite these existing footnotes in place" table says: `[^3]` in `docs/bpc/class_2/3_decl_nouns.md`, `[^9]` in `class_3/6_root_1.md`, `[^12]` in `class_4/9_masc_i.md`, `[^14] [^15]` in `class_5/2_pers_pron.md`, `[^18]` in `class_6/4_subst.md`, and `[^19] [^20]` in `class_8/2_abs_ger.md`. Change only the definition text, never the id.

  → verify: `grep -rn "This data is relevant for the year" docs/bpc` gives 11 lines.

- [x] 1.2 Add the four new footnotes exactly as in the spec's "Add these new footnotes" table (temporary ids `[^901]`–`[^904]`, including the removal of "about" in class 21 and the new intro line in `2_kita_less.md`). Then run `uv run python scripts/renumber_footnotes.py`.

  → verify:
  - `grep -rn "This data is relevant for the year" docs/bpc docs/ipc | wc -l` = 15.
  - `grep -rn "\[\^90[1-4]\]" docs` is empty.
  - `grep -n "\[\^12\]" docs/ipc/class_21/8_imperf.md` gives 2 lines.
  - `uv run python scripts/renumber_footnotes.py --dry-run` prints `ok`.
  - `git diff --stat docs/` shows only class files of BPC (class 2, 3, 4, 5, 6, 8, 14 and later classes with footnotes) and IPC (class 21 onward).

- [x] 1.3 Phase check: `git diff docs/ | grep "^[-+]" | grep -v "^[-+][-+]"`. Each changed line must be one of: a footnote text, a footnote id, the class 14 / class 21 / class 28 reference lines, or the new kita_less intro line.

  → verify: list any other line in "Execution notes"; there must be none.

## Phase 2 — Script, read-only mode

- [x] 2.1 Write failing tests first in `tests/test_check_frequencies.py`. Use fixtures only.
  - (a) The precision functions on the spec's examples: round100(380)=400, round100(2649)=2600, floor1000(10465)=10000, floor10(168)=160, pct(9223,10076)=92, round10(40)=40.
  - (b) Number replacement keeps the markup in `| **no** | **us…** | **3591** / (Including ind) |`, `| KN | \>1000 | 4 | 17 |`, `| **total** | **2014** |` and `| **total** | 95 |`.
  - (c) An `after=` anchor picks the right one of the two identical "share of **-a**" lines.
  - (d) A claim whose regex matches 0 or 2 lines reports `NOT FOUND`.
  - (e) Kita section split: preamble plus `## ` sections, and the round trip `join(split(text)) == text`.
  - (f) `clean()` strips `" 2.1"` from `"avaca 2.1"`.

  → verify: `uv run pytest tests/test_check_frequencies.py -v` fails with ImportError/AttributeError (the script does not exist yet). Paste the failure summary line into "Execution notes".

- [x] 2.2 Create `scripts/check_frequencies.py` (first line: a one-sentence purpose docstring, then the definitions):
  - **Data access:**
    - DB `mode=ro` from `$DPD_DB`, defaulting to `/Users/deva/Documents/dpd-db/dpd.db`; the JSON path is derived from it.
    - Section file sets, form counts and absolutive counts as in the spec.
    - DB counts as in the spec's DB counts table, using `clean()` and the unique-words rule. KITA, `kpos`, `ktotal`, the suffix count, kita words and the top-18 share.
    - Precision helpers.
  - **Registry:** the BPC claims 1–9 and IPC claims 10–11 from the spec. Locator regexes:
    - class 2: `^\| masculine nouns ending in \*\*-a\*\* \| \*\*(?P<n>\d+)\*\* \|$`; `^\| masculine nouns ending in \*\*-i -ī -u -ū\*\* \| (?P<n>\d+) \|$`; `^\| masculine nouns total \| \*\*(?P<n>\d+)\*\* \|$`; share: regex `^\| share of \*\*-a\*\* \| \*\*(?P<n>\d+)%\*\* \|$` with `after=` the masc-total regex, and the same pattern after the neuter-total regex. The neuter rows follow the same pattern; check each row's bold against the file before writing its regex.
    - class 3: `(?P<n>\d+)% of roots in Pāḷi \(around \d+\)` and `\d+% of roots in Pāḷi \(around (?P<n>\d+)\)`.
    - class 4: `There are about (?P<n>\d+) of these nouns in the DPD`.
    - class 5: `^\| (\*\*)?<form>(\*\*)? \|.*\| (\*\*)?(?P<n>\d+)(\*\*)?( / \(Including [^)]*\))? \|$`, with `<form>` passed through `re.escape`.
    - class 6: `^<form> (?P<n>\d+)(\[\^\d+\])?$`.
    - class 8: `^(?P<n>\d+) times in <Vinaya|Dīgha Nikāya|Majjhima Nikāya|Saṃyutta Nikāya|Aṅguttara Nikāya|Khuddaka Nikāya>`; table rows `^\| <SEC>(\[\^\d+\])? \| (\\>)?(?P<n1>\d+) \| (?P<n2>\d+) \| (?P<n3>\d+) \|$`, three claims per row with groups n1/n2/n3.
    - class 9: `more than (?P<n>\d+) words in the current DPD database`; `less common, about (?P<n>\d+) in the current DPD database`.
    - class 10: `DPD has only about (?P<n>\d+)\[\^`.
    - class 14: `DPD has around (?P<n>\d+)\[\^\d+\] unique entries`.
    - IPC class 21: `In DPD there are \*\*(?P<n>\d+)\*\*\[\^\d+\] Tipiṭaka examples`.
    - class 28 intro: `more than (?P<n>\d+) suffixes of primary derivatives`; `used to form more than (?P<n>\d+) nouns`; `account for \*\*(?P<n>\d+)%\*\*`.
  - **Kita scan:** sections, POS tables, totals, ranking table rows, the two suffix-list lines, and `REORDER` detection, as in spec item 12.
  - **Report and exit codes** as in the spec's "Script behaviour". Output through `tools/printer.py`.
  - **Typing:** no `Any` without need; it must pass pyright and pyrefly.

  → verify: `uv run pytest tests/test_check_frequencies.py -v` passes.

- [x] 2.3 Run `uv run python scripts/check_frequencies.py` on the real docs.

  → verify:
  - 0 `NOT FOUND`, exit 0, and 42 total rows found.
  - The new values equal the spec's expected tables. Record every difference with `db_info.dpd_release_version` in "Execution notes"; if the release is still `v0.4.20261105`, any difference is a bug.
  - A `REORDER` line names `tar` (to file 1) and `*ana` (to file 2).

- [x] 2.4 Run all four checks on `scripts/check_frequencies.py`: `uv run ruff check --fix`, `uv run ruff format`, `uv run pyright`, and `uv run --with pyrefly pyrefly check --min-severity warn`.

  → verify: all clean, 0 warnings.

## Phase 3 — `--write` mode and the update

- [x] 3.1 Add tests:
  - (g) `--write` on a fixture pair of kita files moves a section between files when its rank crosses 18, keeps every non-table line, rebuilds the POS table sorted with the label style copied, and re-sorts both suffix lists.
  - (h) The content guard aborts (no file written) when a fixture section line is altered between scan and write.
  - (i) The year sentence is rewritten to `date.today().year`, with monkeypatching of the date.

  → verify: the new tests fail before the implementation. Paste the failure line into "Execution notes".

- [x] 3.2 Implement `--write`:
  1. Replace the numbers, then apply the kita reorder and rebuilt lines.
  2. Run the content guard, which aborts before any write.
  3. Write the files.
  4. Update the footnote years in every claim file.
  5. Renumber via `from scripts.renumber_footnotes import get_ordered_files_for_folder, renumber_footnotes_in_files` for `docs/bpc` and `docs/ipc`.
  6. Run the in-memory re-check.

  → verify: `uv run pytest tests/test_check_frequencies.py -v` passes in full.

- [x] 3.3 Run `uv run python scripts/check_frequencies.py --write`, then `uv run python scripts/check_frequencies.py`.

  → verify:
  - The second run gives 0 `CHANGED`, no `REORDER`, exit 0.
  - `grep -c "^## " docs/ipc/class_28/1_kita_1.md` = 18 and `… 2_kita_less.md` = 27.
  - `grep -n "^## tar" docs/ipc/class_28/1_kita_1.md` and `grep -n "^## \\\\\*ana" docs/ipc/class_28/2_kita_less.md` each return 1 line.
  - `uv run python scripts/renumber_footnotes.py --dry-run` prints `ok`.
  - The 15 year lines show the current year.

- [x] 3.4 Data-preservation check. Write a throwaway check `temp/kita_guard_check.py` that compares the multiset of lines of `temp/old/1_kita_1.md` + `temp/old/2_kita_less.md` with the new pair, after masking digits. It must exclude only:
  - the POS-table and total rows;
  - the ranking-table rows;
  - the two suffix-list lines;
  - the two new footnote lines plus the kita_less intro line;
  - the changed intro numbers.

  → verify: the script prints 0 missing and 0 extra lines. Also run `git diff --stat docs/` and check that it matches the spec's Constraints list.

- [x] 3.5 Run all four checks (ruff check --fix, ruff format, pyright, pyrefly) on the script again.

  → verify: clean.

## Phase 4 — One-off `ipc-audit.md` update

- [x] 4.1 Write `temp/remap_ipc_audit.py`, the line map from `temp/old/*` to the current files, exactly as in the spec's "One-off thread step" item 2. Its output is a TSV `old_file old_line new_file new_line`, plus the unmatched lines.

  → verify: the unmatched list contains only lines that intentionally no longer exist: the old POS/total/ranking rows, whose matching is attempted after digit masking first. Paste the unmatched count into "Execution notes".

- [x] 4.2 Apply the map to `kamma/audit/ipc-audit.md` as in spec step 3:
  - remap the locations;
  - remap bare numbers only in the listed rows (243, 246, 326, 330, 331, 332, 334, 413, 414, 417, 512, 521, 572, 575, 729, 732, 742, 798);
  - move rows 321, 322, 323, 789 and 797 into `## Resolved by #7 (2026-11-17)`;
  - put the new numbers into the excerpts of rows 328, 329, 575, 740, 747 and 798;
  - apply the footnote +1 in rows 480, 557 and 562.

  Print every changed audit line with its old and new text.

  → verify: run `uv run python kamma/audit/scripts/verify_rows.py docs/ipc kamma/audit/ipc-audit.md`.
  - Expected: FAIL 18, and the failing excerpts identical to those in `temp/vr_ipc_before.txt`.
  - OK count = 1019 minus the excerpts of the 5 removed rows.
  - Paste the tail line into "Execution notes".

- [x] 4.3 Key audits:
  - Run `verify_rows.py` for `docs/ipc_key kamma/audit/ipc-key-audit.md` and `docs/bpc_key kamma/audit/bpc-key-audit.md`.
  - Diff the output against the Phase 0 baselines.

  → verify: both diffs are empty and `git status --short kamma/audit/` shows only `ipc-audit.md`. If a diff is not empty, stop and report; do not edit the key audits.

## Phase 5 — Documentation and final verification

- [x] 5.1 README Script Registry entry for `check_frequencies.py`: purpose; usage `uv run python scripts/check_frequencies.py [--write]`; that it needs the local DPD DB (`$DPD_DB`); that `--write` sets the footnote year to the current year, may move kita sections between the two class 28 pages, and renumbers footnotes. Do not mention audits.

  → verify: `grep -n "check_frequencies" README.md` shows the entry, and `grep -n "audit" README.md` shows no new hits from it.

- [x] 5.2 Add a `kamma/tech.md` section "Frequency and DPD counts (added November 2026)" of 4–6 lines covering:
  - the unique-words rule (`clean(lemma_1)`, `meaning_1 != ''`);
  - the corpus file sets;
  - the absolutive filter;
  - the kita definition with sums of POS rows;
  - the fixed year-sentence convention;
  - a pointer to the script docstring.

  → verify: `grep -n "Frequency and DPD counts" kamma/tech.md` returns 1 line.

- [x] 5.3 Final checks:
  - `uv run python scripts/check_frequencies.py` (exit 0, 0 `CHANGED`);
  - `uv run pytest tests/test_check_frequencies.py -v` (pass);
  - all four linters on the script (clean);
  - `uv run python scripts/renumber_footnotes.py --dry-run` (`ok`);
  - `git status --short` (expected: the docs files, `README.md`, `kamma/tech.md`, `kamma/audit/ipc-audit.md` and `scripts/check_frequencies.py` as untracked, plus `kamma/threads/` untracked);
  - `git status --short docs/generated/` (must be empty, or else note concurrent exporter changes as not this thread's).

  → verify: paste each result line into "Execution notes". Draft a commit message (no commit). Report the >25% changes from the 3.3 output for the owner's review.

## Phase 6 — Follow-up: same POS table in all 45 sections (owner request)

- [x] 6.1 Spec item 12 updated (see spec). `update_pos_table` rebuilds or adds the table in every section; the guard strips the table block and compares non-blank lines; the structural check is 45 total rows after the rebuild. Tests updated and `test_table_added_where_missing` added.
- [x] 6.2 Run `--write`; check 45 total rows, second run 0 CHANGED; re-run the data-preservation check (the old POS/total/table lines now excluded as table blocks); `git diff --stat docs/`.
- [x] 6.3 Re-map `ipc-audit.md` again from the post-phase-4 pages to the new pages (locations and the bare-number rows), then fix the audit rows that these changes affect (B-row about `ā` is resolved; E/F rows about total style); `verify_rows` must keep the same 18 failures.
- [x] 6.4 Linters on the script; README/tech.md wording updated.

## Execution notes

(Fill in during execution. Write "not recorded" for anything not run.)

- 0.1: baselines `OK 1019 FAIL 18` (ipc), `OK 116 FAIL 697` (ipc-key), `OK 53 FAIL 435` (bpc-key); old copies in `temp/old/`.
- 1.x: 15 year lines; `renumber_footnotes.py --dry-run` ok. The renumber tool also moved a few definition lines in class 24 (ids only).
- 2.1: collection ImportError before the script existed (tests a-f). 3.1: tests g-i were written after `plan_kita`/`guard_kita`/`rewrite_years` already existed, so they were not seen failing first (honest deviation).
- 2.3: release `v0.4.20261105`; all 67 claims + 42 kita totals matched the spec tables; REORDER named `tar` and `*ana`.
- 3.3: second run 0 CHANGED, 0 REORDER, exit 0; 18/27 sections; kita guard check (`temp/kita_guard_check.py`): 0 missing, 0 extra.
- 4.1: unmatched lines = 4 (imperf:11 and the two suffix lists were mapped positionally; the `*ana` ranking row has no new row).
- 4.2/4.3: `verify_rows` ipc `OK 1006 FAIL 18`, same 18 failures (only line 20 -> 22 in 8_imperf); key audits identical to baselines.
- Deviation: audit row 313 (`dhāriyati[^20]` -> `[^21]`) and the `[^20]` mention in row 562 also shifted by renumbering; both updated so verify_rows stays at the same 18 fails.
- NOTICED - NOT TOUCHING (superseded by 6.x: `ā` now has a total row, row 576's neighbour numbers were remapped, the summary was recomputed): audit row 576 has bare line numbers ("neighbouring rows 55, 56, ...") that are now stale (not in the spec's list); section `ā` keeps `| **fem** | 246 |` (no total row, spec: nothing added), so it now disagrees with its ranking count 171; the audit Summary counts were not recomputed.
- 5.x: README entry and tech.md section added (no audit mention). Final: script exit 0, 0 CHANGED; 9 tests passed; ruff/pyright/pyrefly clean; `git status docs/generated` empty.
- 6.x: all 45 sections now have a POS table with a bold total (`māna`, `anā` new; `ā` and the 27 file-2 sections rebuilt). Second run 0 CHANGED; preservation check 0 missing/0 extra (table blocks excluded). Audit re-mapped (`temp/apply2.py`): `verify_rows` ipc `OK 1002 FAIL 18` (same 18), key audits identical; rows B56 and F119 (x2) reworded, the `ā` row and E41 moved to the resolved section, summary 591 / 308. 10 tests pass; ruff/pyright/pyrefly clean.
