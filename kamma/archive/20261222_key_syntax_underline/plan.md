# Plan: mark subject, object(s) and predicate in the IPC keys (classes 23–29)

Read `spec.md` in this folder first. Approved by the owner 2026-12-22.

**Precondition for phase 1:** run `git status --short tools scripts kamma/tech.md kamma/edits kamma/audit/scripts AGENTS.md`. If it lists a file this plan edits (on 2026-12-22: `tools/markup_hook.py`, `kamma/tech.md`), stop and ask the owner: those changes are someone else's. Do not revert, stage or build on them without an answer.

## Architecture Decisions

- **`^^…^^` converted at build time,** in `tools/clean_markup.py` beside `stack_table_cells` and `mark_attributions`, called from the same three pipelines. `pymdownx.caret` was rejected because it covers the web only.
- **One helper with opening and closing strings,** because web and PDF need `<u>` and Pandoc needs a span. It is not limited to course folders: `^^` is unused elsewhere.
- **Bold = subject, italic = object, underline = predicate** (owner's choice). "Break this word up" bold therefore lives only in the tables.
- **The marking is extracted from the docx shading,** not worked out again. The script is one-off and stays in this folder.
- **All decisions sit in one Pro phase,** so there are only two model switches.

## Model Strategy

| Phase | Tier | Reason |
| --- | --- | --- |
| 1 Rendering and checkers | Fast | small code change on an existing pattern |
| 2 Extract the marking | Fast | mechanical extraction; open cases are only listed |
| 3 Decide | Pro | Pāli syntax judgement with the owner |
| 4 Apply and check | Fast | mechanical edits and builds |

**Rule for the Fast phases:** never decide a syntax or markup question. Write it to `decisions.md` in the thread folder and carry on with the rest.

## Phase 1 — Rendering and checkers — *Fast*
- [x] Add `mark_underlines(md, opening, closing)` to `tools/clean_markup.py`: one same-line regex, tests first. Call it in `tools/markup_hook.py`, `pre_process_content` in `scripts/generate_pdfs.py` and `aggregate_markdown` in `scripts/generate_docx.py`.
  → verify: `uv run pytest tests/test_clean_markup.py tests/test_markup_hook.py tests/test_generate_docx.py tests/test_generate_pdfs.py` passes; tests cover nested bold, footnote refs, an unpaired marker and `10^12`.
- [x] Ignore `^^` and single `*` in sentences when comparing text in `verify_key.py` (`sentence_of`) and `kamma/audit/scripts/key_vs_ex.py`; ignore `^^` in `scripts/verify_docx_content.py`, which already drops `*`.
  → verify: a new test in `tests/test_verify_key.py` parses a marked and an unmarked sentence to the same text.
- [x] Document the marker: authoring rule in `AGENTS.md` → Project Principles, implementation in `kamma/tech.md`, link in `kamma/edits/guide.md` → Rules in AGENTS.md, and the bold / italic / underline scheme in the same guide.
  → verify: each file names the marker once and the links resolve.
- [x] Phase check: mark class 23 item 1 as a temporary sample, build the site, the `ipc_key` PDF and the `ipc_key` DOCX, then undo the sample (keys change only after the phase 3 approval).
  → verify: bold, italic and underline visible in all three; ruff, pyright and pyrefly are clean on the changed Python files; `git diff docs/ipc_key/23_class.md` is empty.

## Phase 2 — Extract the marking — *Fast*
- [x] A one-off script in the thread folder reads the shading, aligns it with the current key sentences and writes `marking.md`: every sentence with its new markup, plus the table rows (about 16, see `spec.md`) that need bold.
  → verify: all 120 items and all of class 29 are present; each line equals its key line once `*` and `^^` are ignored; subject, object and predicate counts match the shading.
- [x] Fill `decisions.md` with every case a script cannot settle: words with mixed colouring that do not split cleanly (98 words to check), colours that disagree with the grammar row, and the 3 uncoloured sentences. Then stop for the model switch.
  → verify: each case gives class, item, sentence, source marking and grammar row, with the decision left empty.

Phases 1 and 2 done 2026-12-30. Extractor: `uv run python -m kamma.threads.20261222_key_syntax_underline.extract_marking` (it overwrites `marking.md` and `decisions.md`: do not run it after decisions are written there). Found: 88 words with mixed colour, all changing at an apostrophe, so none is unclear; the class 29 line-by-line copies have no shading and stay unmarked.

## Phase 3 — Decide — *Pro*

No edits to `docs/` or code.
⚠️ MODEL SWITCH REQUIRED (Pro tier): syntax decisions with the owner
- [x] Read `marking.md` against the grammar rows and add any suspected slip the script missed. Give each case in `decisions.md` a recommendation and a one-line reason.
  → verify: every case has a recommendation.
- [x] Settle the cases with the owner, then write the results into `decisions.md` and `marking.md`.
  → verify: no case is left without a decision.
- [x] Record the settled decisions in `kamma/audit/decisions.md` (owner, 2026-12-30): first `decisions.py find <word>` for each word, then one general row per principle under Many classes and single rows under the class; every departure from the colours of the source is recorded, so that a later audit does not "correct" it back.
  → verify: `decisions.py check` exits 0; no row contradicts an older one without naming it.
- [x] **Owner approval of `marking.md`,** required by the course-edit rules (`kamma/edits/common.md` → Owner gate).
  → verify: the approval is recorded in `marking.md`.

Settled 2026-12-30: all recommendations accepted, except that particles lose their marking. The owner wrote "6 - do not keep particles"; read as question 5 (particles), because question 6 is about the class 29 copies. 23 rows recorded in `kamma/audit/decisions.md`.

## Phase 4 — Apply and check — *Fast*
⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes
- [x] Apply the approved sentences, table-row bold and legend line to `docs/ipc_key/23_class.md` … `29_class.md`.
  → verify: each file equals its pre-apply version once `*` and `^^` are ignored; every word that was bold in a sentence is bold in its table.
- [x] Phase check: run `verify_key.py`, `key_vs_ex.py docs/ipc_key docs/ipc_ex`, a dry run of `convert_br_markup.py` and `sbs_sync.py check` on the seven keys; rebuild the site, PDF and DOCX.
  → verify: `verify_key.py` exits 0 with IPC warnings still at 50; the other checks report nothing new against a run taken before applying; no `^^` in any output; one page per format compared by eye with the source PDF.

Phase 4 done 2026-12-30: 299 sentence lines, 22 table rows, 7 legend lines. `verify_key.py` exit 0, IPC warnings 50; `key_vs_ex.py`, the converter dry run and `sbs_sync.py check` differ from the baseline only in the quoted key text; 293 underlines in source, web and DOCX, no literal `^^` in web, PDF or DOCX. Web and PDF compared by eye with the source (class 23 Extra 9); DOCX not opened.

After phase 4 (owner, 2026-12-30: "fix those"): `-kapaṇa-` and `-addhika-` in class 28 item 6 bolded, replacing "nothing to do" of `decisions.md` B21.

## Leftovers

- `docs/ipc_key/24_class.md` and `docs/ipc_ex/24_class.md`, Extra 1: no table row for `so`; now audit row 24-55 in `kamma/audit/classes/class_24.md`, not fixed here.
- `docs/ipc_key/23_class.md`: item 13 and Extra 10 are the same MN107 sentence; the source docx has it once, so both take its marking.
- `../sasanarakkha/study-tools`: `tools/markup_hook.py` and `scripts/verify_key.py` have sibling versions; the `^^` changes were not made there (suggest to the owner only). `tools/clean_markup.py` is shared and already reaches it.
- `spec.md` → Verified facts: the `verify_key.py` warning counts moved before this thread started (ipc 47 → 50, bpc 464 → 468).
- `decisions.py status`: maintenance of the edit and audit skills is due (42 decisions since 2026-12-27); not part of this thread.
- `kamma/audit/classes/class_23.md` … `class_28.md`: 25 quotes in open audit rows no longer match the keys, because the marking changed the quoted text (`verify_rows.py docs …`: 13 not found before, 38 now). The rows still show the old bold: when one is applied, keep the new marking.
- `kamma/audit/classes/class_23.md` row 23-04 and the line "Subject and object marking waits for …" in `kamma/audit/classes/index.md`: done by this thread for the keys, but still open there; also the draft `kamma/drafts/key-syntax-underline.md`.

Finalize, 2026-12-30, where each item above went:
- Table row for `so` (class 24 Extra 1): done, audit row 24-55.
- Class 23 item 13 and Extra 10: dropped, a note only; audit row 23-53 covers the repeat.
- study-tools sibling scripts: done, suggested to the owner; nothing changed there.
- `verify_key.py` warning counts: dropped, a note only.
- Skill maintenance due: dropped from this thread; `decisions.py status` keeps reporting it.
- Stale quotes in open audit rows: done, updated in `class_23.md` to `class_28.md` (owner: "fix those"); the 13 that predate this thread remain.
- Audit row 23-04 and the "waits for" line in `index.md`: done, both removed (owner); the draft is marked done.
- `extract_marking.py` nit from the review: dropped, a one-off that is not run again.
- Audit row 27-09 (bold differs between key and exercise): stays open in the audit; for the sentences of classes 23–29 the key bold now means subject.
