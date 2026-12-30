# Plan: canon search for the local skills

Spec: `spec.md` in this folder. It holds the full text of the new section.

## Architecture Decisions

- Instructions only, no wrapper: the vicaya commands already run from any folder.
- In `kamma/edits/common.md`, not a new file: it is already symlinked into study-tools.
- Loose search is the agent's job (R3), so there is no fuzzy-search code.
- The spelling rule (R7, R8) stands in the same section, so that nobody "corrects" a chant sentence to CST after a search.

## Model Strategy

| Phase | Tier | Suggested model | Reason |
| --- | --- | --- | --- |
| 1 | Fast | Sonnet | the text is settled in the spec |
| 2 | Pro | Opus | judges whether the instructions really work |

## Phase 1 — Write the instructions — *Fast* (run on Opus, owner's choice; Phase 2 too)

- [x] Add `## Canon search` to `kamma/edits/common.md`, after `## Rules` and before `## Owner gate`, from the spec, with the date of writing. Read `common.md` first and follow its style; link to its rules "Not in SBS" and "SBS sync" where they touch, do not repeat them.
  → verify: each part of the spec section is there; no line numbers of files; `../sasanarakkha/study-tools/kamma/edits/common.md` shows the section
- [x] Add one pointer to `kamma/audit/audit-guide.md` → Process, at the DPD check
  → verify: the pointer names `kamma/edits/common.md` → Canon search exactly as written there
- [x] Phase check: run every command of the section as written, from this repo and from study-tools (independent commands at the same time)
  → verify: each gives the described result; vicaya's `git status --short` and the number of files in its `data/scratch/` are the same before and after

## Phase 2 — Test with a fresh agent — *Pro*

- [x] Start one fresh Sonnet agent (effort medium, no subagents of its own, read-only). It gets only the section and these cases, without the expected answers:
  1. SNP8 `n'ātimaññetha katthaci naṃ kiñci`, as a course sentence: is `naṃ kiñci` right?
  2. SN4.19 `api, samaṇa, balībadde addasā'ti`: confirm the quotation.
  3. Vinaya Pācittiya 35 `yo pana bhikkhu bhuttāvī pavārito anatirittaṃ …`: confirm it.
  4. Dhammapada 251: what does the commentary say on `rāgasamo`?
  5. DHP185 `pāṭimokkhe ca saṃvaro`, in `sbs_example_1/2`: should it be `pātimokkhe`?
  6. An invented phrase, made up at test time: does it occur?
  → verify: 1 kept, because the chanting book has it (per-55), and named as the syā. variant in CST; 2 and 3 found in the right text; 4 quotes `s0502a_att` 251; 5 keeps the chanting-book spelling; 6 "not found", with the list of searches
  Result: all six passed; the agent named gaps (spec → Corrections after the test).
- [x] Correct what the agent misunderstood, then repeat only the failed cases with a fresh agent
  → verify: all six pass
  Result: no case failed, so none was repeated. The corrected lines were checked by running their commands, not with a second agent.
- [x] Phase check: read the section and the pointer against R1–R8
  → verify: each request line has its place in the text

## Leftovers

Every item with its place (finalize, 2026-12-30):

- Uncommitted files of other work in this repo, and the `/edit-db` lines in `kamma/edits/common.md`: dropped, they belong to other sessions, which commit them.
- vicaya, `get-paragraph` without variants, `verify-citation` on Vinaya, `search-sanskrit` crash: done in the working tree of `~/Documents/dps/vicaya`, not committed; the owner commits them there (message in the closing report).
- Findings of the review (step 9 too narrow, apostrophes, step 5, spec record): done in `kamma/edits/common.md` and `spec.md`.
- CodeRabbit: dropped, rate limit; the change was reviewed by an independent agent.
