# Decisions: what you need to decide

`proposals.md` is the full reference (87 cell changes, 79 new rows, each with its lesson quote). You only need **this file**. Write your verdict after each `Verdict:`. Write `approve`, `reject` or `edit: …`, or pick an option letter.

Confidence is out of 10. Anything I rate 8 or higher is in the bulk group (B1–B3). Each bulk item is a typo, a whitespace defect, or a slot the lesson table shows directly.

## Bulk (one verdict each)

**B1. Everything not listed under D1–D12 below:** 63 cell changes and 72 new rows.
- Typos and long vowels: `kayamhā`, `macs`, `ājānantena`, `tasānaṃ`, `āgantarā`, `aññā`, `bhunja`.
- Whitespace defects: a tab, a newline or a trailing space inside a cell (opt, opt_be, adv_time).
- Clearly wrong pattern labels (pr 457 and 4054, aor 635/637/638/639, pers_pron 997, fut 101010), and missing alternates in `related`.
- Tags the lesson table contradicts:
  - anta_prp `-anto` rows tagged neuter;
  - i_adj voc tags;
  - u_adj `bahuṃ`, `bahunnaṃ`, `vaggusu`;
  - a_masc `Brahman` → `Brahmans`.
- New rows that fill a slot of the lesson table, using a stem the file already has (e.g. `satthārehi`, `mātūhi`, `ātāpinīhi`, `desittha`, `santu`).

Confidence 8–9. Verdict: ok

**B2. Fixes with no lesson rule but an obvious error** (proposals.md → Owner notes → 4):
- Q1: `those who has` → `have` (uu_masc 1407);
- Q3: `O Ganges!` → `o Ganges!`;
- Q4: `О, брат!` → `о брат!`;
- Q5: add `о` to the vocative `native` line of ar_fem 2800 and 2807;
- Q6: remove `nisīdisuṃ` from `related` of aor 667. It is not a lesson ending and not in DPD.

Confidence 8–9. Verdict: ok

**B3. No change** for Q7–Q11, Q13 and Q14. These are forms the lesson doesn't teach, or tags it doesn't settle (e.g. `abl sg` on `-to`/`-so` adverbs). I'd leave them as they are. Verdict:

## Decisions (read these)

**D1. Neuter vocative plural: the lessons contradict each other.** This must be settled before Phase 4.
- `class_9/2_nt.md` gives `cittā / cittāni`.
- `class_10/2_prp.md`, `class_11/2_pp.md`, `class_11/3_adj.md` and `class_14/4_ptp.md` give only `-āni`.
- **A (my proposal):** both forms are right.
  - Approve a_nt-1 … -6: 29029 `āsanā`, 29294 `maraṇā` and 29299 `rūpā` get `voc sg & pl`, with eng `o chair(s)!` etc.
  - Reject anta_prp-3 … -5: 3603–3605 `-antā` keep `masc & nt voc pl`.
  - The later lesson tables are then incomplete. One sign: the `-tabba` table has a dangling ` / ` after `pacitabbāni`, as if a second form was lost.
- **B:** only `-āni` is right. Reject a_nt-1 … -6, approve anta_prp-3 … -5, and `cittā` in class 9 is a lesson error.

Confidence 6. Verdict: A

**D2. i_adj 3922 `tādinaṃ`, tagged `masc acc sg<br>masc & nt dat pl<br>masc & nt gen pl`.**
- The lesson's -ī table has `-inaṃ` only in nt dat pl. Following it would cut the row to `masc acc sg<br>nt dat pl` (i_adj-7, -8).
- I think the lesson table is the incomplete one. Traditional grammars give masc dat/gen pl in `-inaṃ` (daṇḍinaṃ), and the same table also lacks masc abl sg `-ismā`.
- **Proposal: reject i_adj-7/-8 and keep the row.**

Confidence 6. Verdict: ok

**D3. i_adj 3924 `yasassini`, tagged `nt nom pl<br>nt acc pl<br>masc loc sg<br>nt voc pl`.**
- `-ini` is loc sg. The nt pl form is `-īni`.
- **A (proposal):** keep the form and retag it `masc & nt loc sg`, with eng `in famous (one)` and `related` `yasassimhi<br>yasassismiṃ` (i_adj-17 … -19).
- **B:** keep the tags and change `pali` to `yasassīni`, dropping `masc loc sg`.

Confidence 7. Verdict: A

**D4. i_card pattern labels.**
- The vīsati rows (4300, 4304, 4308, 43433) are labelled `ā card`, but vīsati declines like bhūmi (an i-stem).
- **Proposal:**
  - relabel the vīsati rows `i1-card`; this is my own name, made to match the existing `i2-card` for koṭi;
  - rename the real vīsā rows (4305, 43432, 43435 and the new 43901) from `ā card` to `ā-card`, which is Q12.
- Check that nothing in Anki depends on the old label text.

Confidence 7. Verdict: name `i-card` rest ok

**D5. pers_pron 903–906, eng `mine` → `my`** (pers_pron-5 … -8).
- The lesson glosses these forms "my", and the plural rows already say "our"/"your". The Russian `мой` stays.
- **Proposal: approve.**

Confidence 7. Verdict: ok

**D6. fut 1002 and 1004.**
- `we could be (will be)` → `we will be`.
- `he could be (will be)` → `he will be (should be)`, using the lesson's line: "bhavissati often expresses the idea of 'should be'".
- **Proposal: approve.** ok

Confidence 7. Verdict:

**D7. pr new rows 4996 `dhārayanti` and 4997 `dhārayasi`.**
- These are `-aya` forms, filed under `of` `dhāreti` and pattern `eti-pr` with the `-e` form in `related`.
- DPD has `dhārayati` as its own headword.
- **Proposal: approve as drafted.** Then one verb has one `of`, the way the lesson shows the -e and -aya tables side by side.
- Edit option: set `of` to `dhārayati`.

Confidence 6. Verdict: ok

**D8. abs 19901 `akātūna` and ger 18901 `ovariyāna`.**
- These are the lesson's own examples for `-tūna` and `-(i)yāna`, but both are rare words.
- `ovariyāna` is filed in `ger`, not `abs`, because DPD calls it `ger`. The lesson lists it with the absolutives.
- **Proposal: approve both as drafted.**

Confidence 6. Verdict: just remove those rare words from tsv

**D9. adv_interr 22903 `katama`.**
- The lesson lists it among the interrogatives, but DPD calls it a pronoun (`pron, interr`). It would be the only pronoun row in an adverb file.
- **Proposal: approve.**
- Alternative: reject, since it isn't an adverb.

Confidence 6. Verdict: remove

**D10. anta_prp new rows 36903 `gaccha` (voc sg) and 36905 `gacchanti` (fem voc sg).**
- These forms look the same as the imperative `gaccha` and the present `gacchanti`. Any stem would have the same clash.
- **Proposal: keep them.** The `gramma` field tells the learner which form is meant.

Confidence 6. Verdict: ok

**D11. Ant 1530 and 1532: `O Blessed One(s)!` with a capital O** (Q2).
- Every other vocative uses a lowercase `o`.
- The capital may be meant as respect when addressing the Buddha.
- **Proposal: keep the capital** (no change).

Confidence 5. Verdict: ok

**D12. The Russian I drafted.**
- That is the `native` cells of 17 changed rows and all 79 new rows.
- While preparing this file I fixed:
  - three feminine forms that had masculine Russian (44902, 35904, 45903);
  - a mix of `пылкий` and `страстный` for ātāpī. The new rows now use `страстный`, as the file does.
- **Proposal:** a Russian speaker reads the `native` column of the "New rows" tables in `proposals.md`. If you'd rather not, approve and accept the risk.

Confidence 7. Verdict: ātāpī - only `пылкий` , the rest is good

## For information only (no verdict)

- **Suspected lesson-page errors** (Owner notes → 2): `tīni` vs `tīṇi`, `atikamma`, the dangling ` / ` in the `-tabba` table, and the -ī adjective gaps behind D2. This thread doesn't touch `docs/`; say if you want them fixed through `edit-all` afterwards.
- **Anki placement** (Owner notes → 3): `abs`, `ger` and `adv_place` sit in subdeck 07, `inf` in 08 and `roots` in 04, so they don't match their lesson classes. You move these by hand. The 79 new cards will land in the parent deck, and their ids are listed in Owner notes → 7.
