# Handoff — 2026-12-30

**State:** phases 1 to 4 done (phase 4 on 2026-12-30). The seven keys are marked. Owner tested, review passed (`review.md`). Next: `/kamma:4-finalize`. The sections below about phase 4 are history.

**The thread follows the `edit-all` skill:** read `kamma/edits/guide.md` and `kamma/edits/common.md`.

## Owner's answers (2026-12-30)

"agree with all, but: 6 - do not keep particles". Read as question 5 (particles); question 6 (class 29 line-by-line copies) stays as recommended, unmarked. The owner was told of this reading.

How the particle answer was applied: `ca vā na pana ve nu nāma mā eva 'pi 'ti` lose the marking, also after an apostrophe (`n'^^atthi^^`, `*sukhañ*'ca`). A negative written as one word (`nappaṭikkosiṃsu`, `nacchādesi`) stays marked whole. `kiñci` (23 item 4) is a pronoun and stays subject.

## Next steps

1. Phase 4 (apply and check), on Sonnet. First run the checks named in its phase check once, before applying, as the baseline.
2. Apply `marking.md` with a script, not by hand: each sentence line replaces the key line that is equal once `*` and `^^` are ignored, inside its own item; also the legend line. The line numbers in "Table rows that get bold" are of 2026-12-30; match by the word, not the number. Rows without `→` get bold on the piece named in the brackets.
3. In class 29 the line-by-line copies repeat the stanza lines: only the stanza gets the marking.
4. **Do not run `extract_marking.py`:** it overwrites `marking.md` and `decisions.md`.

## Validation

- Every line of `marking.md` equals a line of its key once `*` and `^^` are ignored; no particle stands inside a mark
- `decisions.py check`: exit 0
- Not run: the full test suite. Builds: done in phase 4 and checked in the review (`review.md`)

## Not committed

Phases 1 to 4: the seven keys, code, tests, `AGENTS.md`, `kamma/tech.md`, `kamma/edits/guide.md`, `kamma/audit/decisions.md`, `kamma/audit/classes/class_24.md` (audit row 24-55) and this folder.
