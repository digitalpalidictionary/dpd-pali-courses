# Spec: canon search for the local skills (vicaya tools)

## Overview

The `edit-all` and `audit` skills check words in DPD (`kamma/edits/scripts/dpd_lookup.py`), but have no described way to search the canon, the commentaries or the Āgamas. The vicaya repo (`~/Documents/dps/vicaya`) already has these searches. This thread adds instructions: when the skills search, with which command, how to search loosely, and which spelling wins. No new code.

Terms:

- **CST**: the Chaṭṭha Saṅgāyana text in vicaya's canon database.
- **Chanting book**: the SBS Pāli-English Recitations, analysed in `~/Documents/sasanarakkha/study-tools/docs/6-pali-class/sbs-per-analysis/` ("per pages").
- **SBS table**: table `sbs` in dpd-db. `sbs_example_1` and `sbs_example_2` hold chanting-book sentences; `class_example` holds course sentences.

## Request lines

- R1: "pali-canon-search-tool"
- R2: "we can consider use tools from ~/Documents/dps/vicaya/ repo - since this toolomhg mostly for local skills edit/audit - so just have a system how our local skills can use those scripts seaching in the canon/comentaries/agamas etc"
- R3: "Yes, of course, when we do such, we remove the syntax `'` or comas - Otherwise we would find nothing - Oh, we need to have some kind of not very strict search or something like this, because there can be different variant readings that can be different syntax, so this need to be considered - And they think it's not job of the script, it's a job of the agent who doing that skill - So it needs to be implemented in the instruction"
- R4: "And for doing that, you may do several tests, maybe some things which has been edited recently and which required some search. You can test search them and see what other instruction we need to add"
- R5: "And you need to add the exactly what you write that right now the descriptions are dependent on the which command at the moment of creation. If the skill found some things, it need to be improved we ahve improvments.md for that"
- R6: "So let us discuss when it's going to be used. Is it going to be used by skill silently or only if I ask to check it while we go through the Sese edit?"
  - Answer (user, 2026-12-30), to the proposal of fixed cases now in "When the skills search": "Yes, I agree."
- R7: "With one addition, whenever we change something which has Sentences in SBS.sbs_example1 or 2  - the spelling follows SBS chanting book ~/Documents/sasanarakkha/study-tools/docs/6-pali-class/sbs-per-analysis/ it may be different from the canon version vicaya has access to"
- R8: "class_example also may follow that spelling when sbs_example have same sentences"

## What it should do

### 1. New section `## Canon search` in `kamma/edits/common.md`, after `## Rules`

The file is already symlinked into study-tools, so both repos get it. The section holds:

**When the skills search**

- By themselves, only when the answer depends on the text of the canon:
  - Reading: an edit would change the Pāḷi wording of a quoted sentence, or the wording looks wrong.
  - Reference: a sutta reference is added or changed, or does not seem to match its quotation.
  - Meaning: DPD does not settle the sense, or gives several that fit. Look at the commentary and at other places where the word is used.
  - Claims: before writing "this form does not occur" or "the usual form is …".
- Only when the owner asks: Āgama, Chinese and Sanskrit parallels; checking all quotations of a class.
- Never for English wording, formatting, notation, or grammar that DPD settles. DPD stays the first check.
- Never silent: in an edit, one line with the result in the proposal, before the owner approves, also when nothing was found; in an audit, the evidence stands in the row.
- A search only gives evidence. The Pāḷi text changes only when the owner decides.

**Which spelling wins (owner rule)**

- A sentence that stands in `sbs_example_1` or `sbs_example_2` follows the chanting book (the per pages), not CST. Before proposing a spelling, look the sentence up there, with the same loose search.
- A course sentence (`class_example`) may have the chanting-book spelling when the same sentence is in `sbs_example_1/2`. That spelling is then not an error, and an edit keeps it.
- A difference from CST in such a sentence is not a finding. If the per page itself looks wrong, tell the owner; do not change it to CST.
- All other sentences: CST and its variants are the evidence, and the owner decides.

**Call form**, from any folder:

`uv run --project ~/Documents/dps/vicaya python ~/Documents/dps/vicaya/tools/research_sources.py <command> …`

| Need | Command |
| --- | --- |
| phrase in the suttas (default) | `search-canon "<pāli>" --brief` |
| phrase in other layers | add `--books '*_mul'` (all mūla), `'*_att'` (commentary), `'*_tik'` (subcommentary) or `'*'` |
| how often and where a word occurs, or "it does not occur" | `sweep-canon <word> --quiet` |
| full paragraph; commentary on a verse | `get-paragraph <table> <number>`, e.g. `s0502m_mul 251`, `s0502a_att 251` |
| does a reference exist | `verify-citation "SN 46.42"` |
| DPD and SuttaCentral number of a sutta | `sutta-numbers AN3.65` |
| parallels of a sutta | `sc-parallels <ref> --no-text`, `get-agama <ref> --quiet` |
| Chinese or Sanskrit text | `search-chinese "<text>" --brief`, `search-sanskrit "<text>" --brief` |

**How to search (loose, done by the agent)**

1. Remove apostrophes, brackets, bold and a final `'ti`; write `ṅkh`, not `ṃkh`.
2. Search a distinctive piece of 2–4 words that does not cross a comma, not the whole sentence.
3. No hit: another piece, then one rare word, then its stem without the ending, then other spellings (`balībadd-`/`balibadd-`, single or double consonant, joined or split words).
4. Use `--books '*_mul'` for Vinaya and Abhidhamma; the default is the suttas only.
5. Open the hit with `get-paragraph`; check that it is the right sutta and compare the whole sentence. A short piece can match another text.
6. CST has its variants inline after the main reading, with sigla: `(sī.)`, `(syā.)`, `(pī.)`, `(kaṃ.)`, `(ka.)`. They break a phrase that runs across them. Our text agreeing with a variant is not an error: look in `kamma/audit/decisions.md`, then report it to the owner as a variant.
7. A list that says "stopped at --limit" is not complete.
8. Say "not found" only after steps 1–4 and `sweep-canon`, and list what was searched.

**Limits**

- Read-only searches only. Never `cross-check` (sends text to an outside model) or a `scratch-*` command (they manage vicaya's own research files).
- The English translations in the canon database are a help for reading, not evidence: their source was not checked.
- If vicaya is missing or fails: say so and continue with DPD; do not guess.

**Commands can change**

- The commands are described as they were on the date of writing (the section gives the date). Vicaya is developed separately.
- If a command fails or behaves differently: check its `--help`, finish the search, and add one line to `kamma/edits/improvements.md`. The same for a missing or unclear search step.

**Corrections after the test with a fresh agent (2026-12-30), now in the section**

- Owner, 2026-12-30: "fix ALL leftovers". So the vicaya problems found here were fixed in vicaya itself (this replaces "No change in vicaya" under Constraints): `get-paragraph` lists the removed readings under `variants`; `verify-citation` answers `unverifiable-form` for Vinaya, not `rejected`; `search-sanskrit` no longer crashes on a badly encoded line. Not committed there yet.
- Step 9 (Vinaya rule numbers) is new; step 5 names `sutta-numbers` and repeated paragraph numbers; step 7 `--limit 300`; step 8 `stem_probes`.
- The call form has `VICAYA_SCRATCH=/dev/null/none` (vicaya's own rule for side calls).
- `t`/`ṭ` is one of the other spellings; the per pages keep the apostrophes, so a short piece is searched there; the lookup there is not needed for a mere confirmation.

### 2. One pointer in `kamma/audit/audit-guide.md` → Process, at the DPD check

So that audit readers and checkers get the section too.

## Assumptions & uncertainties

Verified on 2026-12-30 by running or reading:

- The commands in the table answered when run from this repo; `search-canon` also from study-tools. vicaya's `git status` stayed clean.
- 94 sentences of the IPC keys, classes 18–29, searched in `*_mul`: 46 found as whole sentences, 47 more by a piece of 4, 3 or 2 words, the last by a stem. These are hits; that each piece landed in the right sutta was not checked.
- `n'atthi rāgasamo aggi` finds 0, `natthi rāgasamo aggi` finds 2. `saṃkhārā` finds 0. `dhammaṁ saraṇaṁ` (with `ṁ`) is found.
- `sbs_example_1/2` hold 3,943 different sentences; 2,852 stand in the per pages letter for letter (marks and spaces ignored). Of 457 of these with a sutta reference, 113 differ from CST mūla, e.g. DHP185 `pāṭimokkhe`, SN56.11 `anatthasañhito`.

Not verified:

- Why the other 1,091 sentences are not found letter for letter in the per pages (some are in other chants or are shortened).
- Texts outside IPC keys 18–29 may show other search problems; they go to `improvements.md`.
- If a vicaya research run is active in the same agent process, a search is logged in its dossier.

R8 says "may": it is read as "allowed", so a course sentence with the CST spelling is not a finding either.

## Constraints

- No change in vicaya: it is a shared repo with other contributors. No canon data or vicaya code is copied here.
- Local only: the website build and the GitHub workflows do not depend on it.
- No line numbers in the guides (project rule).
- `common.md` and `audit-guide.md` are symlinked into study-tools: a change is live there at once.

## How we'll know it's done

- Every command in the section, as written, runs from this repo and from study-tools and gives the described result.
- A fresh agent with only the section handles the test cases of the plan correctly.

## What's not included

- A wrapper script or a search tool of our own; a technical block on the forbidden commands.
- A check of all existing quotations; bringing `class_example` or course sentences in line with the chanting book.
- The `/vicaya` research skills, which stay available separately.
