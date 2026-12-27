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
- [ ] Add `mark_underlines(md, opening, closing)` to `tools/clean_markup.py`: one same-line regex, tests first. Call it in `tools/markup_hook.py`, `pre_process_content` in `scripts/generate_pdfs.py` and `aggregate_markdown` in `scripts/generate_docx.py`.
  → verify: `uv run pytest tests/test_clean_markup.py tests/test_markup_hook.py tests/test_generate_docx.py tests/test_generate_pdfs.py` passes; tests cover nested bold, footnote refs, an unpaired marker and `10^12`.
- [ ] Ignore `^^` and single `*` in sentences when comparing text in `verify_key.py` (`sentence_of`) and `kamma/audit/scripts/key_vs_ex.py`; ignore `^^` in `scripts/verify_docx_content.py`, which already drops `*`.
  → verify: a new test in `tests/test_verify_key.py` parses a marked and an unmarked sentence to the same text.
- [ ] Document the marker: authoring rule in `AGENTS.md` → Project Principles, implementation in `kamma/tech.md`, link in `kamma/edits/guide.md` → Rules in AGENTS.md, and the bold / italic / underline scheme in the same guide.
  → verify: each file names the marker once and the links resolve.
- [ ] Phase check: mark class 23 item 1 as a temporary sample, build the site, the `ipc_key` PDF and the `ipc_key` DOCX, then undo the sample (keys change only after the phase 3 approval).
  → verify: bold, italic and underline visible in all three; ruff, pyright and pyrefly are clean on the changed Python files; `git diff docs/ipc_key/23_class.md` is empty.

## Phase 2 — Extract the marking — *Fast*
- [ ] A one-off script in the thread folder reads the shading, aligns it with the current key sentences and writes `marking.md`: every sentence with its new markup, plus the table rows (about 16, see `spec.md`) that need bold.
  → verify: all 120 items and all of class 29 are present; each line equals its key line once `*` and `^^` are ignored; subject, object and predicate counts match the shading.
- [ ] Fill `decisions.md` with every case a script cannot settle: words with mixed colouring that do not split cleanly (98 words to check), colours that disagree with the grammar row, and the 3 uncoloured sentences. Then stop for the model switch.
  → verify: each case gives class, item, sentence, source marking and grammar row, with the decision left empty.

## Phase 3 — Decide — *Pro*

No edits to `docs/` or code.
⚠️ MODEL SWITCH REQUIRED (Pro tier): syntax decisions with the owner
- [ ] Read `marking.md` against the grammar rows and add any suspected slip the script missed. Give each case in `decisions.md` a recommendation and a one-line reason.
  → verify: every case has a recommendation.
- [ ] Settle the cases with the owner, then write the results into `decisions.md` and `marking.md`.
  → verify: no case is left without a decision.
- [ ] **Owner approval of `marking.md`,** required by the course-edit rules (`kamma/edits/common.md` → Owner gate).
  → verify: the approval is recorded in `marking.md`.

## Phase 4 — Apply and check — *Fast*
⚠️ MODEL SWITCH REQUIRED (Fast tier): mechanical execution resumes
- [ ] Apply the approved sentences, table-row bold and legend line to `docs/ipc_key/23_class.md` … `29_class.md`.
  → verify: each file equals its pre-apply version once `*` and `^^` are ignored; every word that was bold in a sentence is bold in its table.
- [ ] Phase check: run `verify_key.py`, `key_vs_ex.py docs/ipc_key docs/ipc_ex`, a dry run of `convert_br_markup.py` and `sbs_sync.py check` on the seven keys; rebuild the site, PDF and DOCX.
  → verify: `verify_key.py` exits 0 with IPC warnings still at 47; the other checks report nothing new against a run taken before applying; no `^^` in any output; one page per format compared by eye with the source PDF.
