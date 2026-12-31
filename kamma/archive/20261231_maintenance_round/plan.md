# Plan: maintenance round of the audit and edit skills

Thread `20261231_maintenance_round`. Not tied to a GitHub issue. Read `spec.md` in this folder first: "item N" below means item N there. Approved by the owner on 2026-12-31. Based on commit `25e21409` (courses) and `1d0c3b15` (study-tools).

## How to work with this plan

- Run everything from the root of dpd-pali-courses, unless a step names study-tools (`../sasanarakkha/study-tools`, "ST" below).
- `decisions.md`, `common.md`, `audit-guide.md` and the scripts are symlinked into ST: edit them only here.
- Before you delete or move a row or a rule, read its full text. If it says more than the rule that replaces it, complete the rule first.
- After each phase: `uv run python kamma/edits/scripts/decisions.py check` exits 0 here and in ST.
- No commit before the owner asks. No full test suite; no script changes, so no tests are needed.
- A text file over about 5 KB may come back cut from a plain read: read it by line range.

## Architecture Decisions

1. **The conflicts were searched and answered during planning,** so one phase of judgement is left and the rest is exact edits.
2. **A decision that became a rule leaves `decisions.md`** (`common.md` → Record of decisions). The rule stands once; every citation is changed to the new place.
3. **The Pātimokkha exception stands in two places that name each other:** the two rows in `## patimokkha`, and one sentence in `common.md` → Which key style. Without the sentence, "Rules win over the pages" would bring the findings back at the next audit.
4. **The 18 syntax rows become one rule, not a shorter list,** because all of them follow from the grammar rows of the key.
5. **SN 35.228 goes through the `edit-all` skill of ST,** as every change in `docs/`.
6. **The curly marks are only noted:** 115 files and the synced grammar TSVs are a job of their own.

## Model Strategy

Owner, 2026-12-31: "do the rest using suagents here". Phases 2 and 3 run as two Sonnet subagents (medium effort) at the same time, Phase 4 in the main session (Opus). The D8 citation of 2.4 in ST `units/index.md` goes to the Phase 3 agent, so that no file has two editors.

| Phase | Tier | Suggested model | Reason |
| --- | --- | --- | --- |
| 1 Rest of the comparison | Pro | Opus | judging decisions against lesson pages |
| 2 Decisions and shared rules | Fast | Sonnet | exact edits, listed in the spec |
| 3 study-tools | Fast | Sonnet | exact edits, one small course edit |
| 4 Final check | Pro | Opus | reading merged rules against the deleted rows |

## Phase 1 — Rest of the comparison (step 2) — *Pro*

- [x] 1.1 Save the start state: copy `kamma/audit/decisions.md` to `kamma/audit/scratch/decisions_before_20261231.md`.
  → verify: `grep -c '^| 20'` gives 456 in the copy.
- [x] 1.2 Compare the 10 rows of 2026-12-29 in `## Class 16` (9) and `## Class 17` (1) with the lesson pages `docs/ipc/class_16/`, `docs/ipc/class_17/` and with DPD (`uv run python kamma/edits/scripts/dpd_lookup.py`).
  → verify: a table here, one line per row: "ok" with the page compared, or the conflict.

  | Row | Compared with | Result |
  | --- | --- | --- |
  | 16 `Mayday` | `1_sandhi.md` | ok: not in the list |
  | 16 `migīva` | `5_vowel_3.md` (`kikī + iva`), `12_vowel_ref_table.md`, DPD | **conflict in the reason only:** `12_vowel_ref_table.md` has `itara itaraṃ > itarītaraṃ`, so `a + i` does give `ī` in the lesson. `migī + iva` itself is right |
  | 16 `āvi c'eva raho ca` | `3_vowel_1.md` (`ca + eva`), DPD | ok |
  | 16 `tāl'āvatthukato` | no lesson page treats it; DPD `kammadhāraya` | ok |
  | 16 `ta'y'idaṃ` | `10_vowel_8.md` (`+ y`), DPD `ta + [y] + idaṃ` | ok |
  | 16 `jīviten'ūpapannaṃ` | `5_vowel_3.md` (`a + u > ū`), DPD `jīvita 2`, `upapanna 3` | ok |
  | 16 `-api` "even if" | `4_vowel_2.md` (`sace + api`), `13_home_work.md` (`-api` `ind` `emph`), DPD | ok |
  | 16 `maraṇadhammo'mhi` | `4_vowel_2.md` (`o + a > o`), DPD | ok |
  | 16 `aṅgam'aṅgāni` | no lesson page treats it; DPD `dvanda`, `aṅga ca aṅga ca` | ok |
  | 17 `sallekha` | `10_nig_3.md` (has the added text), DPD `saṃ + √likh` | ok; the Rūpasiddhi itself was not opened |

- [x] 1.3 If there is a conflict, show it to the owner with a recommendation and the proposed row. Go on with Phase 2 meanwhile, but leave that row alone.
  → verify: every conflict has an answer noted here, or "none".
  - Conflict 1, `migīva`, reason. Proposed new reason: "pattern `kikī + iva` in the lesson; DPD `migī`; audit row 16-06" (the words "`a + i` gives no `ī` in the lesson" go). Decision and date stay. Answer (owner, 2026-12-31): "yes". Applied.

## Phase 2 — Decisions and shared rules — *Fast*

- [x] 2.1 Items 5 and 6, and the exception for the TSV (Architecture Decision 3), in `kamma/edits/common.md`: Rules win over the pages; Straight apostrophes and quotation marks; Which key style.
  → verify: `grep -c "old text stays" kamma/edits/common.md` and `grep -c "idaṃ dukkhan" kamma/edits/common.md` give 1 each; Which key style names the Pātimokkha TSV and `decisions.md` → `## patimokkha`.
- [x] 2.2 Item 7: the rule in `kamma/edits/guide.md` → Syntax marking in the IPC keys.
  - From the three general rows: the source of the colours (`sources/IPC_Key_to_Exercises.docx`); absolutives and participles of necessity are predicate; what counts as object; particles never marked, `n'atthi` marks only `atthi`, a negative written as one word is marked whole; the copies in class 29 stay unmarked.
  - New: the grammar row wins over the source, with the cases of the 18 rows (vocative, genitive of the owner, genitive absolute, place and time unmarked; finite verb predicate; nominative subject, also in a sentence without a verb).
  - Then delete the 3 + 18 rows, and make the 2 "kept" rows point to the guide.
  → verify: `grep -c 'marking of' kamma/audit/decisions.md` gives 2; `grep -c 'classes 23 to 29, syntax marking' kamma/audit/decisions.md` gives 0.
- [x] 2.3 Items 3 and 4: correct and widen the two rows; move `purato`/`pacchato` and `uddhaṃ`/`adho` to Many classes with their notes (10-49, 13-49).
  → verify: `uv run python kamma/edits/scripts/decisions.py find pāraṃ` shows `pāraṃ-`; `pāram-` stands in `decisions.md` only as the refused form; `check` exits 0.
- [x] 2.4 Item 8: delete the six rows and merge the `Pāḷi` header row. First change what cites them: the `seyyathāpi` row (Many classes), the open row in `kamma/audit/classes/class_13.md` that cites `n'eva`, policy D8 in ST `kamma/audit/units/index.md`. Search both repos for more, except archives, `history/` and `scratch/`.
  → verify: the search command and its result (0 citations of a deleted row) are pasted here; `uv run python kamma/audit/scripts/verify_rows.py docs kamma/audit/classes/class_13.md` has FAIL 0.
- [x] 2.5 Items 10 and 11: rename the section; move the row to `## patimokkha`; the `theyya` row and this row name each other.
  → verify: `awk -v u=pubbakicca '/^## /{p=($2=="Many"||$2==u)} p' kamma/audit/decisions.md` prints the `chand'āharaṇañ'ca` row.
- [x] 2.6 Record the owner's decisions, items 1 and 2: two rows in `## patimokkha`, dated 2026-12-31, source "owner, thread 20261231_maintenance_round; index questions 9 and 10".
  → verify: both rows stand in the section; `uv run python kamma/edits/scripts/decisions.py check` exits 0.
- [x] 2.7 Items 12 (courses side), 13 and 15: `kamma/workflow.md` "threads and drafts"; the pointer leaves `kamma/edits/guide.md`; the "Postponed" line in `kamma/edits/handoff.md` (date, 746 marks in 115 files, by script, rule in `common.md`, check the synced grammar TSVs and the open audit rows that quote curly marks).
  → verify: `grep -c 'Prefix + root' kamma/edits/guide.md` gives 0; the line is under "Postponed"; `grep -n 'drafts' kamma/workflow.md` finds the rule.

## Phase 3 — study-tools — *Fast*

- [x] 3.1 `git status --short` in ST: a file of this phase that another session has changed is left alone, and the owner is told.
  → verify: the output is pasted here.
- [x] 3.2 Items 1 and 2 in ST `kamma/audit/units/patimokkha.md`:
  - 595: grammar cell without the word `sandhi`, tags kept; decided, so category F, confidence 9.
  - 673: `, ptp of <verb>` in all; count the rows again (217 `ptp`, 83 have it) and list the exact verb per line from DPD. Use physical line numbers (`csv.reader.line_num` minus the line breaks inside the record). If a verb is not clear, the row stays H and names those lines.
  - 060, 172: suggested grammar without `sandhi, `.
  - 630, 637, 671: refused, deleted. `Next free number` stays.
  → verify: in ST, `uv run python kamma/audit/scripts/verify_rows.py data kamma/audit/units/patimokkha.md` has FAIL 0; `grep -cE 'question (9|10)' kamma/audit/units/patimokkha.md` gives 0.
- [x] 3.3 ST `kamma/audit/units/index.md`: questions 9 and 10 and the sentence below the table go; the text says that no question is open and that the next free number is 11.
  → verify: `grep -nE '^\| (9|10) ' kamma/audit/units/index.md` finds nothing.
- [x] 3.4 Items 9 and 12 in ST: `kamma/audit/guide.md` → Pātimokkha; `AGENTS.md` → Pali-class Edits; `kamma/workflow.md`.
  → verify: `grep -c "notation scripts" kamma/audit/guide.md` gives 0; `grep -c "Work from a thread" AGENTS.md` gives 0; `grep -n "drafts" kamma/workflow.md` finds the rule.
- [x] 3.5 Item 14 with the `edit-all` skill of ST: history file, three cells, SBS looked up with `sbs_sync.py show … --group discourses`. If an SBS row must change, stop and ask. Then the "Noticed" line leaves ST `kamma/edits/handoff.md`.
  → verify: in ST, `git diff --stat docs/6-pali-class/suttas/sn-35/35-228.md` shows 3 lines changed; `uv run python scripts/verify_key.py` exits 0; `uv run python scripts/sbs_check.py docs/6-pali-class/suttas/sn-35/35-228.md --since 1d0c3b15` shows no new issue.

## Phase 4 — Final check — *Pro*

- [x] 4.1 Step 8: `Last maintenance: 2026-12-31` in `kamma/audit/decisions.md`.
  → verify: `uv run python kamma/edits/scripts/decisions.py status` prints nothing here and in ST.
- [x] 4.2 Compare `kamma/audit/scratch/decisions_before_20261231.md` with `kamma/audit/decisions.md`: list every row that is gone or changed, with its item number. Read each deleted row against the rule that replaced it.
  → verify: the list is pasted here; no row without a reason, no content lost.
- [x] 4.3 Record of decisions: items 1 to 4 are rows, items 5 to 7 are rules, nothing else was recorded.
  → verify: `decisions.py check` exits 0 here, in ST and in `../dpd-db`.
- [x] 4.4 Go through "How we'll know it's done" of the spec, and draft one commit message per repo.
  → verify: the result of each point is written here; `git status --short` in both repos lists only files of this plan, or files that were already changed by another session.

### Results of Phases 2 to 4 (2026-12-31)

- 2.4, search in both repos without archives, history and scratch: `grep -rnIE "2026-11-29|2026-12-2[78]|2026-12-30|index questions? [268]"`, plus the names of the deleted rows: the only citations were the `seyyathāpi` row, 13-33 and D8 (all changed). Found in the final check and also changed: the sentences on answered questions in ST `units/index.md` and in `classes/index.md` here, which sent the reader only to "Many classes".
- 3.1: `git status --short` in ST was empty.
- 3.2: 217 `ptp` rows, 134 without the verb: 133 in row 673, line 2727 in row 200. All 133 verbs were compared by script with DPD: each word has exactly one `ptp of` verb there, and it is the listed one. No row stays H.
- 3.4: the removed point of ST `AGENTS.md` also covered work on the rules of the two skills; ST `kamma/workflow.md` now says that too.
- 3.5: SBS has rows for SN35.228 (`rūpamaya`, `dhammamaya 2`), without a compound type; no SBS change.
- 4.1: `decisions.py status` prints nothing in both repos.
- 4.2, rows 456 → 430 (28 gone, 2 new):
  - item 7: 3 general and 18 "changed" syntax rows gone; every case is in `guide.md` → Syntax marking in the IPC keys. The 2 "kept" rows point there. Not kept: the item numbers of the single places.
  - item 8: root marks → `common.md` → No root marks; `n'atthi` → Which key style and Words with `na`; `seyyathā'pi`, `n'eva` → Which key style; quotation marks → Straight apostrophes and quotation marks; hyphens by script → done, the footnote point is in Parts of sandhi and compounds; `Pāḷi` header → row of 2026-11-13. The `seyyathāpi` row has the new place.
  - items 3, 4: prepositions and exclamations changed; `purato`/`pacchato` and `uddhaṃ`/`adho` moved without a change.
  - items 10, 11: section renamed; Anki row moved; `theyya` row points to it.
  - items 1, 2: 2 new rows. 1.3: the reason of `migīva`.
- 4.3: `decisions.py check` exits 0 here, in ST and in dpd-db.
- 4.4: `verify_rows.py` FAIL 0 for `class_13.md` (58 OK) and `patimokkha.md` (688 OK); ST `verify_key.py` exits 0; the diff in ST `docs/` is three cells, none here; `git status` lists only files of this plan.

Draft commit messages:
- courses: `docs: maintenance round of the audit and edit decisions`
- study-tools: `docs: answer the Patimokkha audit questions and correct three -maya cells`

Nothing for the owner to test. The owner is asked only at a new conflict (1.3) or an SBS change (3.5).

## Leftovers

- ST `kamma/audit/units/patimokkha.md`, row 765 (H): a question for the owner that is not in the index (bold the word in every row of the TSV, or document that repeated words are not bold). Not part of this round; it is asked when the unit is applied. **Settled 2027-01-01 (owner agreed):** stays in row 765; asked when the unit is applied.
- ST `docs/6-pali-class/sbs-per-analysis/per-11-the-three-characteristics.md`: the part row `pāram-` has no `prep` and the old form; the corrected decision (item 3) covers it. The unit has no audit file yet, so its first audit finds it. **Settled 2027-01-01 (owner agreed):** nothing to do now; the first audit of per-11 finds it by the corrected decision.
- ST `docs/6-pali-class/`: about 60 part rows in per and sutta pages have a consonant other than `ṃ` before the hyphen (`tam-`, `yad-`, `kiccam-`). The rule exists; the first audit of each unit finds them. **Settled 2027-01-01 (owner agreed):** nothing to do now; the first audit of each unit finds them.
- Courses, curly marks (item 15): open audit rows in the class files 04, 06, 08, 10, 12 and 15 contain curly marks (04-01 is about them). A script run must correct or delete these rows. **Settled 2027-01-01 (owner agreed):** recorded under "Postponed" in `kamma/edits/handoff.md`, with the check of the open audit rows.
- From thread `20261231_skill_improvements`, only in its archived plan: the owner agreed to an `edit-all` session for 42 examples where card and key translation differ, and for class 9 AN3.112 ("Which three?" missing on four cards). Still open, not part of this round. **Settled 2027-01-01 (owner agreed):** already the open request in `kamma/edits/handoff.md` (batch 1, approval pending); it goes on there.
- Review, Not Verified: website, PDF and DOCX were not built; the only `docs/` change is three table cells in study-tools. Dropped: "y"
- Review, Not Verified: the new syntax rule was compared with the deleted rows, not with every marked sentence of classes 23–29. Dropped: "y"
- Review, Not Verified: the Phase 1 table (class 16 and 17 rows against the lessons) was read, not repeated. Dropped: "y"
