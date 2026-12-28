# Plan: DPD checks find DPD's own example sentences

Source: `kamma/draft/dpd-example-match-handoff.md`. Spec: `spec.md` in this thread (read it first: it has the verified facts, the kallaṃ strings and the constraints).

## Architecture Decisions

- **One measure, two copies.**
  - `example_coverage(a, b) -> float`: the share of the shorter normalised sentence's words that occur in the longer one. It is 0.0 when the shorter side has fewer than `EXAMPLE_MIN_WORDS` (4) words.
  - `example_matches(a, b)`: `example_coverage(a, b) >= EXAMPLE_COVERAGE` (0.85).
  - Both functions and both constants live in `kamma/audit/scripts/sbs_sync.py`, next to the existing `norm`. `scripts/verify_key.py` carries a byte-identical copy of `norm`, both functions and both constants, with a comment naming the twin.
  - Why the copy: the audit kit is symlinked into other projects and must stay stdlib + siblings only, and `verify_key` can only import the packaged `tools`/`scripts`.
  - Each copy has its own test on the same cases. A constant change after calibration is made in both copies.
- **verify_key:**
  - New bucket `EXAMPLE-CONFLICT` with check `example`. No new TSV column, no `row_key` change, existing buckets untouched.
  - The DB access goes in `DpdDb.example_headwords(word, sentence)`, which reuses the `lookup.headwords` ids that `lookup()` already reads.
- **dpd_lookup:** switches to `argparse` (positional words + `--sentence`). Without the flag, output is byte-identical. Imports `example_matches` from its sibling `sbs_sync`.
- **sbs_sync check:** only appends a suffix to existing `POS` messages. No new issue kind.
- **Throwaway scripts:**
  - Calibration and re-evaluation scripts go in `temp/` (git-ignored). Their outputs go in `kamma/audit/scratch/` (git-ignored, same place as the audit work).
  - They are not registered in README (one-off, not run regularly). Each starts with a one-sentence purpose line.
- **Judgment goes to Pro, execution to Fast.**
  - Two steps need Pāli judgment: whether a borderline match is the same sentence (Phase 3), and whether a reading is a real grammatical error or a valid alternative (Phase 5). Both run on the Pro tier. Everything else is Fast.
- **Owner gates (requested by the owner):** threshold (3.2), verdict table (5.2), SBS writes (6.3). Execution stops at each until the owner answers.

## Model Strategy

| Phase | Tier | Reason |
| --- | --- | --- |
| 1 Matcher and checkers | Fast | Fully specified code, tests, docs |
| 2 Calibration report | Fast | Script output only |
| 3 Threshold review | Pro | Judge borderline matches as same/different sentence; propose the threshold |
| 4 Re-evaluation report | Fast | Rule-based verdicts from diffs and audit rows |
| 5 Verdict review | Pro | Real grammatical error vs a valid alternative reading; exact replacement text |
| 6 Apply approved verdicts | Fast | Mechanical edits from the approved table, verify_key, SBS sync |
| 7 Final check | Fast | Lint, tests, git status, commit messages |

## Phase 1 — Matcher and the three checkers — *Fast*

- [x] 1.1 **Check the lemma assumption.**
  - Query `lookup` for `kallaṃ`, `dhammaṃ` and `santi`, and compare the lemma strings in `lookup.grammar` with `dpd_headwords.lemma_1` for the ids in `lookup.headwords`. DB: `$DPD_DB`, default `/Users/deva/Documents/dpd-db/dpd.db`, opened as `file:…?mode=ro`.
  - Decide the filter rule: an exact match, or `lemma_1` with the trailing homonym number (` \d+(\.\d+)?$`) stripped.
  - → verify: paste the query output and the chosen rule under this task.
  - **Result (2026-11-26):**
    - `lookup.grammar` lemmas are the stem without the homonym number: `kallaṃ` → `kalla` (ids 20700–20703 `kalla 1.1`–`1.4`, 83057 `kalla 2.1`; 20715 is `kallaṃ` ind, no grammar reading); `dhammaṃ` → `dhamma` (`dhamma 1.01`…, 77248 `dhammā`); `santi` → `atthi` (id 2736 `atthi 1.1`).
    - **Filter rule:** a grammar reading belongs to a headword when `reading.lemma == re.sub(r" \d+(\.\d+)?$", "", lemma_1)`.
    - **Drift found:** `dpd_headwords.pos` is the raw DPD value (`masc`/`fem`/`nt`, `pr`/`aor`/`fut`/…), while key cells use `noun`/`verb`. `pos_agrees` must therefore compare against a mapped POS: `masc|fem|nt`→`noun`; the tenses (`pr aor fut opt imp imperf perf cond`)→`verb`; every other value unchanged. Added as `headword_key_pos` in 1.5.
    - Headwords with no grammar reading for their lemma (e.g. `kallaṃ` ind) agree on POS alone; the grammar check applies only when readings exist for the lemma.
- [x] 1.2 **`sbs_sync.py`: add the matcher.**
  - Add `EXAMPLE_MIN_WORDS = 4`, `EXAMPLE_COVERAGE = 0.85`, `example_coverage` and `example_matches` right after `norm`.
  - Tests in `tests/test_sbs_sync.py` (the kallaṃ strings are in `spec.md` → Current behaviour):
    - the kallaṃ key/DPD pair gives true;
    - a 3-word phrase contained in a longer sentence gives false;
    - unrelated sentences give false.
  - → verify: `uv run pytest tests/test_sbs_sync.py -v`, all pass.
- [x] 1.3 **`sbs_sync.py check_key`: POS suffix.**
  - For each `POS` issue, read `example_1, example_2` of `hid` from `dpd_headwords`. If either `example_matches` the raw key sentence (`s.pali`), append ` | DPD example = this sentence: question the key` to the message.
  - Add `example_1`/`example_2` columns to the test DB's `dpd_headwords` if it lacks them.
  - Test: the suffix is added when the example matches, and not otherwise.
  - → verify: `uv run pytest tests/test_sbs_sync.py -v`, all pass.
- [x] 1.4 **`dpd_lookup.py`: `--sentence` flag.**
  - Use `argparse` with `words` (nargs `+`) and an optional `--sentence`.
  - Add `example_1, example_2` to the select. With `--sentence`, prefix a matching headword's line with `EXAMPLE ` (`from sbs_sync import example_matches`). Without the flag, the printed lines are unchanged.
  - Tests in `tests/test_dpd_lookup.py` (add the example columns to its fixture):
    - the existing no-flag cases still produce identical output;
    - with `--sentence`, only the matching headword is marked.
  - If pyright cannot resolve the sibling import, stop and report. No `sys.path` hacks.
  - → verify: `uv run pytest tests/test_dpd_lookup.py -v`, all pass.
- [x] 1.5 **`verify_key.py`: `EXAMPLE-CONFLICT` bucket.**
  - Copy the constants, `norm`, `example_coverage` and `example_matches` into the 10b section, with a comment naming `kamma/audit/scripts/sbs_sync.py` as the twin.
  - Add `DpdDb.example_headwords(word, sentence) -> list[tuple[str, str]]` returning `(lemma_1, pos)`:
    - it covers the form's lookup headword ids whose `example_1`/`example_2` matches `sentence`;
    - it uses the same form variants as `lookup()`;
    - examples are cached per headword id.
  - In `classify_row`, for eligible words with a non-empty `row.sentence`:
    - if example headwords exist and the key agrees with none of them, append `DpdFinding(row, "example", "EXAMPLE-CONFLICT", readings)`;
    - **agreement:** `pos_agrees(key_pos_tokens(cells[1]), pos)`, and, when `parse_key_tag(cells[2])` is not None, at least one lookup reading for that lemma (filter rule from 1.1) satisfies `reading_matches`;
    - **readings:** the matched lookup readings for those lemmas, or `Reading(lemma, pos, "")` if there are none.
  - (Built: `headword_key_pos`, `example_conflict`, `HOMONYM_RE`; see 1.1 result.)
  - Add `EXAMPLE-CONFLICT` to the `run_dpd` bucket summary and one line to the docstring bucket list.
  - Tests in `tests/test_verify_key.py`. Extend `make_db`: `dpd_headwords` gets `example_1, example_2`; add a `kallaṃ` ind headword with the DPD SN22.59 example and a `kallaṃ` lookup row. Then test:
    - the twin cases for `example_matches`;
    - `kallaṃ | adj | nt.nom.sg` with the key SN22.59 sentence gives EXAMPLE-CONFLICT;
    - `kallaṃ | ind | -` gives no finding;
    - the same `adj` row with an unrelated sentence gives no EXAMPLE-CONFLICT.
  - → verify: `uv run pytest tests/test_verify_key.py -v`, all pass.
- [x] 1.6 **Docs.**
  - `README.md`: the `verify_key.py` entry names the new bucket; the `dpd_lookup.py` entry gets `--sentence` in its description and its Usage line.
  - `kamma/tech.md` → Key verification: add EXAMPLE-CONFLICT to the `--dpd` bucket description.
  - `kamma/audit/audit-guide.md`, step 2: add the owner rule (a DPD example quoting this sentence under a headword keeps the key's reading unless there is a real grammatical error; check with `dpd_lookup.py <word> --sentence "<key sentence>"`). Update the Scripts list line for `dpd_lookup.py`.
  - → verify: `grep -n "EXAMPLE-CONFLICT\|--sentence" README.md kamma/tech.md kamma/audit/audit-guide.md` shows hits in each file.
- [x] 1.7 **Phase check.**
  - On `scripts/verify_key.py`, `kamma/audit/scripts/sbs_sync.py` and `kamma/audit/scripts/dpd_lookup.py`, run: `uv run ruff check --fix`, `uv run ruff format`, `uv run pyright`, `uv run --with pyrefly pyrefly check --min-severity warn`.
  - Run the three test files.
  - Real DB:
    - `uv run python kamma/audit/scripts/dpd_lookup.py kallaṃ --sentence "yaṃ aniccaṃ dukkhaṃ vipariṇāmadhammaṃ, kallaṃ nu taṃ samanupassituṃ, etaṃ mama, esohamasmi, eso me attā'ti?"` marks `kallaṃ` (ind) only;
    - `uv run python scripts/verify_key.py` exits 0;
    - `uv run python scripts/verify_key.py --course all --dpd --report temp/key_dpd_report.tsv` prints an EXAMPLE-CONFLICT count;
    - `grep "bpc/9_class.md/main/5/kallaṃ" temp/key_dpd_report.tsv` has no EXAMPLE-CONFLICT line.
  - `git status --short docs/` shows nothing from this thread.
  - → verify: all commands clean; paste the bucket counts under this task.
  - **Result (2026-11-26):** 94 tests pass (3 files); ruff, pyright clean; `verify_key.py` exits 0; `dpd_lookup.py kallaṃ --sentence …` marks only `EXAMPLE kallaṃ | ind`; `git status --short docs/` empty.
    - Bucket counts: bpc EXAMPLE-CONFLICT 26 (IMPOSSIBLE 17, AMBIGUOUS 2085, NOT-FOUND 7, ROOT-MISMATCH 3, CONFIRMED 1125, SKIPPED 1081); ipc EXAMPLE-CONFLICT 119 (IMPOSSIBLE 63, AMBIGUOUS 2389, NOT-FOUND 21, ROOT-MISMATCH 3, CONFIRMED 1292, SKIPPED 1997). Report has 145 EXAMPLE-CONFLICT lines; no `bpc/9_class.md/main/5/kallaṃ` line.
    - **pyrefly:** plain `pyrefly check --min-severity warn` reports `missing-import` for `from sbs_sync import …` in `dpd_lookup.py` (no `pyrefly.toml`). With `--search-path kamma/audit/scripts` it reports 0 diagnostics. pyright resolves the import. No code workaround added; owner to decide whether a pyrefly search-path config is wanted.

## Phase 2 — Calibration report — *Fast*

- [x] 2.1 **Write `temp/example_match_calibrate.py`.**
  - It imports from `scripts.verify_key`: `course_rows`, `eligible_word`, `norm`, `example_coverage`, `open_db`.
  - For every eligible BPC+IPC key row with a sentence, score every non-empty `example_1`/`example_2` of every lookup headword of the form, and keep the best coverage per (row, headword).
  - Write `kamma/audit/scratch/example-match-calibration.md` with:
    - counts of matching rows at coverage 0.80 / 0.85 / 0.90 (min words 4), and at 0.85 with min words 3 and 5;
    - all matches with coverage in [0.80, 0.90);
    - all matches whose shorter side has 4–5 words;
    - 30 random matches above 0.90 (fixed seed);
    - all non-matches in [0.70, 0.85) where the example's `<b>` word equals the row word (possible misses).
  - Each row gives `file:line`, word, headword (id, lemma, pos), coverage, key sentence, DPD example. Raw data only: no proposal.
  - → verify: the file exists, and the 0.85/4 count equals the matched-row count from the 1.7 run, or the file explains the difference.
  - **Result (2026-11-26):** `uv run python -m temp.example_match_calibrate` → 9,055 eligible rows; 0.85/4 matches 2,103 rows (equals the spec calibration; 1.7 only prints EXAMPLE-CONFLICT, not matched rows). Lists: A 364 pairs, B 72, C 30, D 353.

## Phase 3 — Threshold review — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): judging Pāli sentence identity and choosing the threshold

- [x] 3.1 Read every listed row in the calibration file and mark it as a true or false match. At the top of the file, write the false-match and miss counts per band and the proposed `EXAMPLE_COVERAGE` / `EXAMPLE_MIN_WORDS`, with reasons. Analysis only: no code change.
  - → verify: the counts and the proposal are present at the top of the file.
  - **Result (2026-11-26):** all 819 listed pairs read as 392 unique sentence pairs; labels T (same passage) / P (parallel passage, same wording around the word) / F (false). False pairs: 0 at ≥ 0.85; 4 (3 unique) in [0.80, 0.85), all with the same POS. Misses come mainly from key sandhi splits and the `(simpl)`/citation token in the key sentence. Proposal: 0.80 / 4; optional follow-up: strip `(simpl)` and citation tokens before matching (needs a new task).
- [x] 3.2 **Owner gate.** Present the counts, the proposal and the doubtful rows inline, as a summary for approval. Record the owner's decision (the accepted values) at the top of the calibration file. Do not start Phase 4 without it.
  - → verify: a decision line with the accepted values is present in `kamma/audit/scratch/example-match-calibration.md`.
  - **Result (2026-11-26):** owner approved 0.80 / 4, parallel passages count as matches, and the strip follow-up (task 4.0a). Decision line recorded.

## Phase 4 — Re-evaluation report — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes

- [x] 4.0 Set the accepted constants (`EXAMPLE_COVERAGE = 0.80`, `EXAMPLE_MIN_WORDS = 4`) in both copies (`scripts/verify_key.py`, `kamma/audit/scripts/sbs_sync.py`). Re-run the three test files and lint/type checks on both scripts.
  - → verify: `grep -n "EXAMPLE_COVERAGE\|EXAMPLE_MIN_WORDS" scripts/verify_key.py kamma/audit/scripts/sbs_sync.py` shows equal values; tests and checks pass.
  - **Result (2026-11-26):** both copies 0.80 / 4. 98 tests pass; ruff, pyright, pyrefly (with `--search-path kamma/audit/scripts`) clean.
- [x] 4.0a **Strip item-line marks before matching (both copies).**
  - Add `ITEM_MARK_RE = re.compile(r"^\s*(?:\([^)]*\)|[A-Z][A-Za-z-]*\.?\s?\d[\d.,:-]*)\s*")` and `strip_item_marks(text) -> str`, which removes matches from the start of the text repeatedly until none is left. Put them right above `example_coverage` in `kamma/audit/scripts/sbs_sync.py` and as a byte-identical copy in `scripts/verify_key.py`, under the existing twin comment.
  - In `example_coverage`, apply `strip_item_marks` to both `a` and `b` before `norm`. Change nothing else: not `sentence_of`, `parse_key`, `Row.sentence` or `check_words`.
  - Cases seen in the key: `simpl …` (from `(simpl)` after a link), `UD-a 43 ahaṃ te …` (bpc 5), `DNa2.3 therī …` (bpc 8), `VV 52 iccevaṃ …` (ipc 17), `APA 3 (simpl) …` (bpc 13). Pāli words are lowercase and never contain digits, so the regex cannot eat a Pāli word.
  - Tests, with the same cases in `tests/test_sbs_sync.py` and `tests/test_verify_key.py`:
    - `"(simpl) so imameva kāyaṃ vivekajena pītisukhena paripūreti"` has the same coverage against a DPD example as the text without `(simpl)`;
    - `"UD-a 43 ahaṃ te aparimitaṃ dhanaṃ dassāmi"` matches `"… ahaṃ te aparimitaṃ dhanaṃ dassāmi buddho na buddho …"` (1.0);
    - `"APA 3 (simpl) x y z w"` strips both marks;
    - a plain lowercase Pāli sentence is returned unchanged by `strip_item_marks`.
  - Re-run `uv run python -m temp.example_match_calibrate`, then record the new matched-row count at 0.80/4 under this task (2,317 before the strip).
  - → verify: the two test files pass; ruff, pyright and pyrefly are clean on both scripts; `diff <(sed -n '/^ITEM_MARK_RE/,/^def example_matches/p' scripts/verify_key.py) <(sed -n '/^ITEM_MARK_RE/,/^def example_matches/p' kamma/audit/scripts/sbs_sync.py)` is empty.
  - **Result (2026-11-26):** `ITEM_MARK_RE`/`strip_item_marks` added to both copies; the `diff` is empty; tests added in both test files (98 pass). `temp/example_match_calibrate.py` had its own coverage function, so it was changed to strip the key sentence with `strip_item_marks`. Re-run: 0.80/4 = 2,354 rows (2,317 before); 0.85/4 = 2,136; 0.90/4 = 2,003. **Side effect:** the re-run overwrote `kamma/audit/scratch/example-match-calibration.md` (git-ignored), so the Phase 3 analysis header and decision line at its top are lost; the decision is recorded here and in the handoff.
- [x] 4.1 **Section a, applied fixes:** `temp/example_match_reeval.py applied`.
  - For each of `d35b4299`, `b4df24ea` and `a70fb0af`, parse `git show <c> -- docs/bpc_key docs/ipc_key docs/ipc`. Pair removed and added table rows by file, word and nearest item header.
  - Keep pairs whose POS, grammar or gloss changed. For key files, use the item sentence from the post-commit file. Run the matcher against the word's lookup headwords.
  - For each kept row, list:
    - old reading and new reading;
    - DPD id/lemma/pos with the matching example, and the coverage;
    - the flag `moved away from DPD example` when the old POS/grammar agreed with the example headword and the new one does not (agreement as in 1.5).
  - Pairs that cannot be matched by item are listed as `unpaired`. `a70fb0af` lesson rows with no key sentence are reported as a count marked n/a.
  - → verify: the output contains the reference row `kallaṃ` (bpc 9, SN22.59) with old `ind`, new `adj nt.nom.sg`, DPD 20715.
  - **Result (2026-11-26):** 552 changed key rows (3 commits), 150 with a matching DPD example, 12 flagged `moved away from DPD example`; 258 unpaired (word-cell edits, rows added/removed in `b4df24ea`/`d35b4299`); `a70fb0af` docs/ipc: 386 added table rows, n/a. Reference row: `d35b4299` `bpc_key/9_class.md:90 kallaṃ`, `ind | - | is it suitable?` → `adj | nt.nom.sg | suitable; proper`, DPD 20715, cov 0.93, flagged. Method differs from the plan: rows are paired by parsing the key file before and after each commit (section, item, word, occurrence) instead of parsing the diff text.
- [x] 4.2 **Section b, pending suggestions:** `… reeval.py pending`.
  - Inputs: the finding rows in `kamma/audit/bpc-key-audit.md`, `ipc-key-audit.md` and `ipc-audit.md` (section A–I tables).
  - Take the cited `file:line` and the first backtick `Current` excerpt. A row is pending when the excerpt is still found within 2 lines of the cited line (same test as `kamma/audit/scripts/verify_rows.py`). Rows that fail the test are listed as `stale`.
  - Keep pending rows whose `Current` is a table row (`word | pos | grammar | gloss …`) and whose `Suggested` changes POS, grammar or gloss.
  - Sentence: for key files, the item sentence; for `docs/ipc` rows, the nearest quoted Pāli example line above, else n/a. Run the matcher.
  - Rule-based verdicts:
    - `drop` when the current reading agrees with the example headword and the suggestion does not;
    - `keep` when the suggestion agrees with it;
    - `owner` otherwise.
  - → verify: per audit file, the output gives counts of pending / example-matched / stale and of each verdict. Spot-check 3 matched rows by hand against `docs/` and `dpd_lookup.py --sentence`, and record them under this task.
  - **Result (2026-11-26):** bpc-key 134 table-row findings → 127 pending, 7 stale, 35 example-matched (drop 5 / keep 1 / owner 29); ipc-key 117 → 105 pending, 12 stale, 30 matched (drop 1 / keep 1 / owner 28); ipc-audit: 2 pending, both derivation tables, n/a (its other table rows are lesson tables with a leading pipe, outside the check).
  - **Drift from the plan:** the 2-line test marked 227 of 251 rows stale, but 206 of those excerpts are still in the file at a shifted line (+3…+71, from the apply commits). The script now relocates the excerpt to the nearest matching line and treats the row as pending (`relocated` field); only rows whose excerpt is nowhere in the file are stale. `docs/ipc` rows get n/a (no key sentence; the nearest-example-line rule was not built, as its tables are derivation tables). Suggested POS/grammar is parsed heuristically from backticks, so rule verdicts are advisory (e.g. `atha`'s `emph`/`comp` lands in the POS cell); Phase 5 judges each.
  - **Spot-checks** with `dpd_lookup.py --sentence` (all confirmed): `sarena` (bpc 12, id 61126 `sarena` ind marked EXAMPLE; suggestion noun → drop), `jayaṃ` (bpc 13, `jaya 1` nt EXAMPLE; suggestion prp → drop), `abyāpajjhena` (ipc 17, `abyāpajjha 2.2` adj EXAMPLE; suggestion adj → keep).
- [x] 4.3 **Write `kamma/audit/scratch/example-match-reeval.md`.**
  - A header with commits, the accepted threshold, the date and the method.
  - Section a and section b tables: location | DPD id/lemma | coverage | old→new or current→suggested | rule verdict / flag | reason.
  - A counts table.
  - → verify: the file has both sections and the counts; `git status --short docs/ kamma/audit/*-audit.md` is empty.
  - **Result (2026-11-26):** `kamma/audit/scratch/example-match-reeval.md` written by `temp/example_match_reeval.py report` (150 section-a rows, 65 section-b rows, counts table). `git status --short docs/ kamma/audit/*-audit.md` is empty.

## Phase 5 — Verdict review — *Pro*

⚠️ MODEL SWITCH REQUIRED (Pro tier): Pāli grammatical judgment per row

- [x] 5.1 **Final verdicts.**
  - **Rows to review:** every section-a row flagged `moved away from DPD example`, and every section-b row with verdict `owner`.
  - **How:** read the sentence, the translation and the DPD entry (`uv run python kamma/audit/scripts/dpd_lookup.py <word> --sentence "<sentence>"`). Apply the owner rule: keep the DPD-documented reading unless there is a real grammatical error.
  - **Final verdict, one of:**
    - **revert** or **keep fix** (section a);
    - **drop suggestion** or **keep suggestion** (section b);
    - **suggest DPD change** (rare; a list only, nothing is written to DPD).
  - **Replacement text:** for every revert or kept suggestion, write the exact new text:
    - the key row;
    - the matching `docs/*_ex` row, if it has prefilled cells;
    - the sentence translation line, if the reading change affects it (GOLDEN RULE in `kamma/audit/bpc-key-audit.md`).
  - **Rule-based rows:** each rule-based `drop`/`keep` row from Phase 4 gets a one-line confirm or overturn.
  - Write everything into the re-evaluation file.
  - → verify: every reviewed row has a final verdict and, where needed, the replacement text; no `owner` verdict is left.
  - **Result (2026-11-26):** section "Phase 5 verdicts" appended to `kamma/audit/scratch/example-match-reeval.md` (do not re-run `temp/example_match_reeval.py report`: it would overwrite it).
    - a (12): revert 7 (a2 kallaṃ already done; a4/a5 maññitaṃ, a6 dārā, a7 ajeḷakā, a8 nājjheti, a11 nābbhaññāsiṃ, a12 evamārocimha), keep fix 4 (suhujū, ajjhāvasatā, attabyābādhāyapi, antaguṇampi).
    - b (65): keep suggestion 10, drop suggestion 23 (11 of them partial), out of scope 32. Rule rows: 6 confirmed, 2 overturned (atha, kati → out of scope).
    - suggest DPD change: 2 (suhuju/uju nom sg; ajjhāvasatar MN112 example).
    - **Drift:** verdicts `out of scope` and `partial` added (spec item 8). Partial and out-of-scope rows stay in the audit files.
- [x] 5.2 **Owner gate.**
  - Present the final table inline as a summary for approval: location | verdict | current → new | reason.
  - Record each row as `approved` or `rejected` in the re-evaluation file.
  - Do not start Phase 6 without it.
  - → verify: every row in the file is marked `approved` or `rejected`.
  - **Result (2026-11-26):** owner approved all 45 actionable rows (12 a, 10 keep, 23 drop); 0 `pending` left. Changes from the owner discussion:
    - a1: singular confirmed; `ujū` (184) and `suhujū` (186) get `masc.nom.sg (u > ū)`. Owner then asked (2026-11-26) to move the item to Class 11 Extra as an irregular case and align SBS: task 6.1a.
    - a3: keep `prp masc.instr.sg`; translation line 360 rewritten; SBS class group moves 1359 `ajjhāvasatar` → 1364 `ajjhāvasanta 1` and gets the new translation. DPD proposal written in the re-evaluation file (move the MN112 example to `ajjhāvasanta 1`).
    - b26: translation line 158 → "…is not completely freed from birth."
    - Owner rule for Phase 6: every changed reading's translation must match, and every POS/headword/translation change goes through SBS sync (6.3).

## Phase 6 — Apply approved verdicts — *Fast*

⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes

- [x] 6.1 **Apply to `docs/`.**
  - Record the current commit as the pre-apply revision under this task.
  - Apply the `approved` reverts and kept suggestions to `docs/*_key`, the matching `docs/*_ex` rows and the translation lines, exactly as written in 5.1. No other edits; no data removed.
  - **Owner requirement (2026-11-26):** every changed row's sentence translation must correspond to the new reading. Re-read the translation line of each touched sentence and include its new text in the approved table before editing (e.g. b26 parimuccati, a3 ajjhāvasatā).
  - Run `uv run python scripts/verify_key.py`.
  - → verify: it exits 0; `git diff --stat docs/` lists only the files named in the approved rows; each changed line equals its approved text.
  - **Result (2026-11-26):** pre-apply revision `f762bea8`. 21 lines changed in 12 key files (bpc_key 5, 8, 9, 10, 11, 12, 13; ipc_key 17, 20, 22, 23, 24); every old line asserted before replacement; `+21/−21`, nothing removed. `verify_key.py` exits 0. No `docs/*_ex` edit (bpc_ex 8:9 already equals the new kho row). a2/a9/a10 are no-edit verdicts.
- [x] 6.0 **Record item moves in the key audits** (owner request 2026-11-26: moves main ↔ Extra may recur and must be recorded in the audit files).
  - In `kamma/audit/bpc-key-audit.md` and `kamma/audit/ipc-key-audit.md`: add a GOLDEN RULE paragraph "Moving an item between main and Extra" (procedure) and a section `## Item moves (main ↔ Extra)` right after the GOLDEN RULE, with an 8-column log table (8 columns, so `verify_rows.py` / `merge_audit.py` / the reeval script, which read 5/6-column rows or sections A–I, ignore it). Unlike finding rows, move rows are never removed: status goes `approved` → `applied <rev>`.
  - Not in `ipc-audit.md`: `docs/ipc/` lesson pages have no Extra sections.
  - First row: the Mettā move (6.1a), status `approved`.
  - → verify: both files have the section and paragraph; `uv run python kamma/audit/scripts/verify_rows.py docs/bpc_key kamma/audit/bpc-key-audit.md` and the ipc equivalent give the same pass/fail counts as before the edit.
  - **Result (2026-11-26):** done in both key audits (procedure paragraph at the end of the GOLDEN RULE + `## Item moves (main ↔ Extra)` before section A); Mettā row `approved` in `bpc-key-audit.md`; ipc table empty. verify_rows unchanged: bpc OK 24 / FAIL 272, ipc OK 46 / FAIL 291 (the FAILs are pre-existing line drift from the apply commits — PRE-EXISTING, NOT CAUSED BY THIS THREAD).
- [x] 6.1a **Move the Mettā item (bpc 11 main item 11, SNP8) to Class 11 Extra** (owner request 2026-11-26). Do it after 6.1, which has already set `(u \> ū)` on its `ujū`/`suhujū` rows.
  - `docs/bpc_key/11_class.md`: cut main item 11 (header `11. [SNP8](…)` + Pāli line + table + bold translation, now lines 178–192 plus the blank line after) and append it as item **7** at the end of `## Class 11 Extra` (after item 6 SNP16), with the same text. Renumber main items 12–26 → 11–25 (only the leading `N.` of each item header line).
  - `docs/bpc_ex/11_class.md`: the same move (ex item 11, now lines 150–165) to the end of its `## Class 11 Extra` as item 7, and the same renumbering 12–26 → 11–25.
  - Move text byte-for-byte: no line lost (CLAUDE.md data preservation). Check the line count of each file is unchanged.
  - `grep -rn "bpc_key/11_class\|bpc_ex/11_class" docs/ kamma/*.md README.md` for links to item numbers; report any, do not edit them without asking.
  - SBS (in 6.3, same gate and backup): the 7 SNP8 class-11 rows (3539 anatimānī, 14392 uju 1, 26341 cassa 1, 52961 mudu 1, 56382 sakka 1, 64530 suvaca, 64657 suhuju) get `class_extra=extra`, e.g. `uv run python kamma/audit/scripts/sbs_sync.py set 14392 class_extra=extra` (dry run, then `--apply`). `check` does not compare `class_extra`, so verify with `sqlite3 … "select id, class_extra from sbs where class_anki='11' and class_source='SNP8'"` → all `extra`.
  - After the move, set the Mettā row's Status in `kamma/audit/bpc-key-audit.md` → `Item moves (main ↔ Extra)` to `applied` (commit filled in by the owner when committing; until then `applied (uncommitted)`).
  - → verify: `uv run python scripts/verify_key.py` exits 0; main items in both files run 1–25 and Extra 1–7; `git diff --stat` shows only the two class-11 files for this task.
  - **Result (2026-11-26):** done in `docs/bpc_key/11_class.md` and `docs/bpc_ex/11_class.md`: SNP8 is Extra item 7, main runs 1–25, line counts unchanged (723 / 614), sorted-line comparison before/after shows only renumbered headers. `verify_key.py` exits 0. No links to item numbers found (`grep` over docs/, kamma/*.md, README.md). Mettā row in `bpc-key-audit.md` is `applied (uncommitted; … SBS class_extra pending 6.3)`. The 7 SBS `class_extra=extra` writes are still to do in 6.3 (owner gate + backup).
- [x] 6.2 **Audit files.**
  - Remove from `kamma/audit/*-audit.md` the section-b rows that were applied (`keep suggestion`, approved) or approved as `drop suggestion`. This is the same convention as the apply commits. Rows marked `partial` or `out of scope` stay.
  - Leave every other row untouched.
  - → verify: `git diff kamma/audit/*-audit.md` shows only removed rows, each listed as approved in the re-evaluation file, plus the 6.0 additions (procedure paragraph, `Item moves` section and its Status change).
  - **Result (2026-11-26):** 22 rows removed (bpc-key 19, ipc-key 3; each line's start asserted): keep b4 catutthaṃ, b11 kho, b15 vibhūsanāya, b21 me, b26 parimuccati, b29 mahattarī, b41 abyāpajjhena, b56 somanassadomanassānaṃ, b61 paccanubhaveyyaṃ; drop b1 paritassati, b3 sarena, b5 tasmiṃ, b13 chinda, b16 paricara, b17 rājāno, b18 haneyyuṃ, b19 uṭṭhānasaññaṃ, b20 haritabbāni, b22 sallato, b27 kulāni, b28 jayaṃ, b35 avaṅkatā. Partial/out-of-scope rows (incl. b2 ādittacelo) stay. Numstat: bpc-key +15/−19, ipc-key +14/−3 (the + are the 6.0 additions and the Mettā status). Note: the b1 and b5 audit rows also mention `aparitassaṃ` and `vante`; removed whole per the approved non-partial verdicts.
- [x] 6.3 **SBS sync.**
  - For each key file touched in 6.1, run `uv run python kamma/audit/scripts/sbs_sync.py check <file> --since <pre-apply rev>`, and turn the new POS/TRANS/PALI issues into a proposal table (ids, exact `sbs_sync.py` command, reason).
  - **Owner gate** before any `--apply`.
  - After approval:
    - back up the touched rows (`sbs_sync.py show <id>…` output to `kamma/audit/scratch/sbs_backup_example_match.json`);
    - apply;
    - re-check every row of the same class + source for the old value (spelling variants and `<b>`-split rows are not grouped together; CLAUDE.md → Course Audits).
  - If the approved table changes no POS, headword, translation or Pāli, skip this task and say so here.
  - → verify: `check <file> --since <pre-apply rev>` shows no new issue for the touched files; the backup file exists.
  - **Proposal (2026-11-26, awaiting owner gate; nothing written to the DB):** `check <file> --since f762bea8` over the 12 touched key files reports exactly one new issue: TRANS `bpc_key/9_class.md:348` MN27 (ids 526, 1359, 17545, 17546, 35340, 56743, 63395; key = new "…for one living in a house…", db = old "…[for] one domestically settled at home…"). No POS/PALI issue for the reverted/changed POS rows. The check reports no TRANS issue for 43900 parimuccati: its SBS example is a different sentence (MN2.2, class 6, "…is not liberated from birth"), so the class-13 translation edit needs no SBS change. Commands (a dry run was attempted and denied by the auto-mode classifier, so none has been run):
    1. `uv run python kamma/audit/scripts/sbs_sync.py move 1359 1364 --group class` (ajjhāvasatar → ajjhāvasanta 1; 1364 has no SBS row), then `… set 1364 class_example_translation="It is not easy for one living in a house to live the completely perfect, completely pure holy life, polished like mother-of-pearl."`.
    2. `… set <id> class_extra=extra` for 3539, 14392, 26341, 52961, 56382, 64530, 64657 (all currently empty, class 11, SNP8).
    3. Backup first: `show 1359 1364 3539 14392 26341 52961 56382 64530 64657` output to `kamma/audit/scratch/sbs_backup_example_match.json`. Then re-check class 9 MN27 rows 526, 17545, 17546, 35340, 56743, 63395 for the old translation text, and `select id,class_extra from sbs where class_anki='11' and class_source='SNP8'` → all `extra`.
  - **Applied (2026-11-26, owner approved):** backup `kamma/audit/scratch/sbs_backup_example_match.txt-format` content saved as `sbs_backup_example_match.json` (50 lines, `show` output); `move 1359 1364 --group class` + `set 1364 class_example_translation=…`; `class_extra=extra` on the 7 SNP8 rows (verified: all `extra`). `check docs/bpc_key/9_class.md --since f762bea8` now shows 0 issues. **Class 9 replacement applied (owner approved):** rows 526, 17545, 17546, 35340, 56743, 63395 now carry the new MN27 translation (old text appended to the backup file). Only 48913 (class 1) still has the old text; left alone, not checked against the class-1 key.

## Phase 7 — Final check — *Fast*

- [x] 7.1 **Final checks and commit drafts.**
  - Re-run the lint and type checks on the three scripts and the three test files.
  - `uv run python scripts/verify_key.py` exits 0.
  - Check `git status --short docs/` for exporter changes (`docs/generated/`). Report them, and keep them out of the commits.
  - Draft two commit messages:
    1. scripts + README/tech/audit-guide;
    2. the `docs/` and audit-file changes.
  - Scratch and temp outputs are git-ignored.
  - → verify: all clean; both drafts written under this task.
  - **Result (2026-11-26):** ruff check/format, pyright, pyrefly (`--search-path kamma/audit/scripts`) clean on the three scripts; 98 tests pass (3 files); `verify_key.py` exits 0; `git status --short docs/` shows only the thread's key/ex files (no `docs/generated/` changes). SBS row 48913 (class 1, old MN27 translation) is not in the key, left as is.
  - **Draft commit 1 (scripts and docs of the tooling):** files `scripts/verify_key.py`, `kamma/audit/scripts/sbs_sync.py`, `kamma/audit/scripts/dpd_lookup.py`, `README.md`, `kamma/tech.md`, `kamma/audit/audit-guide.md`.
    ```
    audit: checkers find DPD's own example sentences

    verify_key --dpd gains EXAMPLE-CONFLICT; dpd_lookup gains --sentence;
    sbs_sync check flags POS issues whose DPD example quotes the key sentence.
    Match rule: word coverage >= 0.80 of the shorter side, 4-word floor,
    item-line marks stripped.

    Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
    ```
  - **Draft commit 2 (docs and audit files):** files `docs/bpc_key/{5,8,9,10,11,12,13}_class.md`, `docs/bpc_ex/11_class.md`, `docs/ipc_key/{17,20,22,23,24}_class.md`, `kamma/audit/bpc-key-audit.md`, `kamma/audit/ipc-key-audit.md`.
    ```
    key: apply approved DPD-example verdicts; move Metta to class 11 Extra

    Revert 7 audit fixes that moved away from a DPD example, keep 4, apply 9
    approved suggestions, fix two translation lines (MN27, MN2). Move SNP8 to
    Class 11 Extra item 7 in key and exercise, renumber main 11-25. Remove 22
    resolved audit rows and log the move. SBS synced separately.

    Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
    ```
