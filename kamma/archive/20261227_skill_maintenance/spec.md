# Spec: one decisions system for `course-audit` and `edit-all`

Thread `20261227_skill_maintenance`. Related to #6 (Course enhancement with AI): name it in the commit message.

## Overview

Two skills change or check the course material: `course-audit` (`kamma/audit/`) and `edit-all` (`kamma/edits/`). They share the owner's decisions in `kamma/audit/decisions.md` (399 rows on 2026-12-27). This thread cleans the decisions, makes an edit stop when it goes against one, and adds regular maintenance for both skills.

## Request lines

- **R1:** "2 skills - audit and edit - their overlap is the decisions which we accumulate. need to see how we can make it easier and more maintainable"
- **R2:** "need to consider that when i apply edit it need to check corresponding decisions and warn which decisions goes agains current edit - either change decisions or reconsider edit"
- **R3:** "need to check current decisions - maybe they already contradict each other"
- **R4:** "need to think of a way for regilar maintanance of those skills check if any contradicting decisions or some improvments need to be made - make after X numbers of suggetions for improvments accumulated it start to suggest run a new thread"
- **R5:** "any other suggestion for those skills"
- **R6:** "after we make them perfect - consider that audit skill will be also same as edit have some overlap symlinked to study-tools repo"
  - Answer (user, 2026-12-27): "agree with the rest", to the proposal that study-tools gets its own thread there and this thread only makes the shared files ready.
- **R7:** "Q3 - in general na + something - technically it is a comp which we study in corresponding classes, but it is almost useles to break each and every one, na + another word , one reason because DPD rearly has that part which may never exists without na , and another one it is not really useful for train anything - that's why we do this in key only for the comp classes (2 of them) - for the rest we do not break them and do not mention that those kammadhāraya comp - make it as a rule in common - we do not treat those as comp, but classes 19 and 20 it is an exception, mention in the guide or somewhere which local only"
- **R8:** "q9 - agree and it should be part of the regular maintanace - becasse they tend to accumulate" (q9: the "Noticed in docs/" notes in `handoff.md`)
- **R9:** "dont you think settleing 13 open questions in classes/index.md is relevant here?"
  - Answer (user, 2026-12-27): "agree with all!", to the recommendations listed under "Settled answers".
- **R10:** "feel free to generosly use opus for decisions and sonnet as fast model" / "maybe even consider run it under supervision of one model with subagents for those tasks"
- **R11:** "q2 - great spot! i dont even remember approving that noncence! that's why we are doing it! and shlid do regular maintanance!" (q2: the passive sign `ya` instead of `iya`)

- **R12:** "3 - unified style!" (passive and causative notation in BPC and IPC keys)
- **R13:** "13 - we need to keep in line as we translate ottappa in decisions"
- **R14:** "why we postponed anything? can not we already settle those?"
  - Answer (user, 2026-12-27): the proposals of the chat stand (glossary dropped, class 19 reading list, `dukkhasamudayaṃ` as a noun, one SBS sync at the end), with R15 for the apostrophes.
- **R15:** "for analaṅkatā, atthaṅgamā, pāraṅgatassa, bhottukamyatā we still keep to indicate sandhi -cons sandhi also sandhi - `'` indicate sandhi exception only turms - i agree with you, but uttarāsaṅga, lokuttara are not turms to me - keep `'` for them"

## Settled answers (all from the owner, 2026-12-27)

Course content. Each becomes a rule or a row in `decisions.md`:

1. **`na` + a word is one word** (R7): no `na-` part row, no compound type. The construction column (classes 23 to 29) keeps `na + …`. Exception: IPC classes 19 and 20. Sandhi with an apostrophe (`n'atthi`, `n'eso`) stays split. BPC class 15 keeps the split of `nappaṭikaroti` and `nappaṭiggaṇhāti`, because the exercise asks for it. `nacchādesi` (class 26) stays one row.
2. **Existing `na-` part rows outside classes 19 and 20** are removed through audit rows that the owner approves class by class.
3. **Passive sign:** write the sign DPD gives for the word (`ya`, `iya`, `īya`). This reverses the decision of 2026-11-29.
4. **Dvanda members, IPC keys:** `[ca]` on every member, `[and]` in every gloss except the last.
5. **Opening quotation mark before `X'ti`:** in new text only where the quotation starts in the middle of a sentence. Old text stays; no audit rows for it.
6. **`ottappa`:** "shame in wrongdoing" alone; "conscience and concern" in `hirottappa`. Each decision names the other.
7. **`tad`, `etad` as first part:** `ta-`, `eta-` in a kammadhāraya; `taṃ-`, `etaṃ-` (and `yaṃ-`) in a sandhi. `sat-` stays the only exception.
8. **Participle used as noun or adjective:** plain `noun` or `adj` if DPD has that headword, otherwise `ptp (as noun)`, `pp (as adj)`. Not `noun (ptp)`, `adj (pp)`.
9. **Apostrophe inside a compound:** it marks every sandhi, consonant sandhi too; only set terms go without (R15). The old rows became audit rows in this thread (R14).
10. **`seyyathā'pi` in the IPC keys:** `sandhi` with part rows, as in DPD.
11. **`n'eva` in the BPC keys:** `ind | neg+emph`.
12. **Small words, all keys:** `ca`, `vā`, `pana` `conj`; `eva`, `kho`, `hi` `emph` (`hi` "because; for" is `conj`); `ce`, `sace` `cond`; `api` `emph` ("even, also, just"), `conj` ("but, if"), `interr` in a question.
13. **`sakkā`:** `ind | adv (+inf)`.
14. **No change:** `verb.caus` in the BPC keys (replaced by R12: one style, `verb` with `pr.caus…`); parts in round brackets in classes 14 and 15; root column in classes 16 to 22 and construction column in 23 to 29.
15. **`[is]`, `[are]` in "this is that" sentences:** one sweep with `edit-all`, after this thread. (Replaced by R14: audit rows written in this thread, no sweep.)

The skills:

16. An edit that goes against a decision stops. The owner chooses: reconsider the edit, change the decision everywhere, or make an exception for this place only.
17. Maintenance is suggested at 10 open improvements or 40 new decisions. A thread is never started without the owner.
18. One `improvements.md` for both skills; `learnings.md` is deleted.

## Verified facts (2026-12-27)

- `decisions.md`: 199 of the 399 rows start their reason with "not recorded".
- **How the wrong passive sign got in:** `kamma/archive/audit/bpc-key-audit.md` had an F row, confidence 6, "`ya` throughout". History `20261129_01` applied "all rows A–I" with one approval for the whole list, and the result was later recorded as the owner's decision. DPD and the lesson `docs/bpc/class_13/3_pass_verb.md` (`√dhā + iya`, `samādhiyati`) were not checked. So other "not recorded" rows can have the same fault.
- Commit 222f751a changed 16 root cells from `iya` / `īya` to `ya`. In 15 of them DPD has `iya` or `īya`:
  - class 13: `samādhiyati`, `pahīyamānā`, `pahīyati`, `samanuyuñjiyamāno`, `samanugāhiyamāno`, `samanubhāsiyamāno`
  - class 14: `bhāviyamānā`, `anuparivattiyamānā`, `otāriyamānāni`, `sandassiyamānāni`, `sampasāriyati`, `sādiyeyya`, `pahīyanti`, `vuṭṭhāpiyamānaṃ`, `saṃvesiyamānaṃ`
  - `sandissanti` (class 14) is `ya` in DPD: it stays.
- Split `na-` words outside classes 19 and 20: 16.
  - class 16: `aviddasuno`, `anupaddave`, `anūhate`, `assāmikaṃ`
  - class 17: `adinnaṃ`, `asaṃvāso`, `anūpavādo`, `anūpaghāto`, `appamāṇena`, `averena`, `abyāpajjhena`
  - class 18: `appiya-`, `appamāṇa-`
  - class 21: `anatīto`; class 23: `analaṅ'katā`; class 24: `asaddhammassavana-`
  - Whole words with a compound type: class 26 `avitakko-`, `avicāro`; `anatthasañhito` to be checked in DPD.
- `seyyathā'pi` in the IPC keys: 8 split, 4 `ind` without parts (class 18 three times, class 19 once).
- Blank labels in the IPC keys: `vā` 21, `eva` 20, `pana` 19, `kho` 17, `hi` 10, `sace` 6, `ce` 5, `ca` 4; `api` 58. In the BPC keys only `api` (19 rows, `ind | ind`) has no real label.
- `sakkā` without a label: `bpc_key` class 14 (1), `ipc_key` class 21 (2). `n'eva` with `ind+neg`: `bpc_key` classes 5, 10, 13 (5 rows).
- `learnings.md` is empty except its header.
- Files that name `learnings.md` or an `improvements.md`:
  - here: `README.md`, `AGENTS.md`, `kamma/audit/guide.md`, `kamma/audit/audit-guide.md`, `kamma/edits/common.md`, `kamma/audit/improvements.md`
  - study-tools: `README.md`, `AGENTS.md`, `kamma/edits/guide.md`, and the links `kamma/edits/learnings.md`, `kamma/edits/improvements.md`
- study-tools links to `kamma/edits/common.md`, `improvements.md`, `learnings.md`, `scripts/` and to `kamma/audit/audit-guide.md`, `scripts/`. A change to these files reaches it at once.
- `.claude/` and `kamma/edits/handoff.md` are not in git.

## What it should do

- **Decisions:** no decision contradicts another one, a guide rule, DPD or a lesson page without naming the exception. Rules stand in one place only.
- **Edit:** every proposal starts with "Decisions checked". A conflict stops the edit until the owner has chosen.
- **Search:** one command finds every decision on a word, in all classes.
- **Maintenance:** both skills say in one line when a round is due, and what the round does is written down.
- **Index:** `kamma/audit/classes/index.md` has no open question that is answered here.

## Assumptions and uncertainties

- More conflicts will turn up in Phase 1; their number is not known.
- The counts of small words, dvandas (about 35) and quotation marks come from quick scripts. Count again when the audit rows are written.
- The rule on `na` compounds in `common.md` also holds for study-tools. Its keys were not checked for such rows.
- 40 new decisions as a limit is a guess; change it after the first round if it is too low or too high.

## Constraints

- **`docs/` is not edited in Phases 1 to 4.** They only write decisions, rules and audit rows. Phase 5 is a trial on units the owner chooses.
- Never remove data from `docs/` without the owner's yes (AGENTS.md). Audit rows that take out part rows say so.
- IPC classes 23 to 29: rows are written, not applied, while thread `20261222_key_syntax_underline` is open.
- No line numbers in guides, rules and decisions. Audit rows have them.
- No edit in study-tools without the owner's approval. It has uncommitted work of another session.
- Do not touch dirty files outside this thread (`kamma/drafts/npc3-deepseek-vs-sonnet.md`, `kamma/drafts/project-audit-fix-plan.md`, `scripts/npc3_check.py`, other threads).
- Commit only when the owner asks. Plain, simple English in all guides.
- Never invent a reason, a date or the owner's words.

## How we'll know it's done

- Every conflict found has an owner answer in `decisions.md` or a guide.
- `decisions.py check` reports no broken row and no unexplained double decision.
- A dry run of an edit that goes against a decision in another class stops with the three choices.
- `decisions.py status` prints nothing below the limits and one line at a limit.
- No file in this repo names `learnings.md` or `kamma/audit/improvements.md`, apart from archives, history and threads.
- One real edit and one real "apply one unit" ran with the new guides.

## What's not included

- The audit skill for study-tools (own thread there).
- Applying the new audit rows to `docs/`, except the trial in Phase 5.
- The SBS sync of all classes: one sync after the audit rows are applied.
- An automatic detector of contradictions. A trial on 2026-12-25 found 2 of 4 known cases and gave many false hits.
