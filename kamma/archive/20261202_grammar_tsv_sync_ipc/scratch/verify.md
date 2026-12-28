# Main-agent verification log

## Group 4 (samasa, change_s) — 2026-12-02

Quotes: 14/14 found verbatim (qcheck).

- 5505 example `nibbānaninna`: confirmed not dative (DPD: dutiyā tappurisa). The agent's replacement `lokānukampā` is rejected: DPD has sattamī tappurisa (`lok<b>e</b> + anukampā`) against the lesson's dative line. Use `mukhodaka` (lesson `mukh**assa** + udaka \> mukhodaka`; DPD catutthī tappurisa). `kathinadussa` also agrees.
- 555555 example `tathāgata`: confirmed kammadhāraya in DPD; `yathābalaṃ` is abyayībhāva in DPD and the lesson. Kept.
- 5508 `sattāmī` → `sattamī`: confirmed (lesson heading).
- 5500 / 55552 whitespace: confirmed by the agent's cell dump; re-check in build_proposals.
- 56056 `jaraggavo` / `gavo` → `jaraggava` / `gava`: lesson table row confirmed; DPD headword `jaraggava`.
- 6 alutta sub-type rows: kept as owner decision (scope), not bulk.
- Lesson vs DPD conflicts in class_19/4_tap.md (catutthī section), to report as suspected lesson-page issues: `lokānukampā` (DPD sattamī), `rājāraha` (DPD chaṭṭhī).
- 56563 `sajāti` (sama > sa): not taught, no DPD headword. Owner decision.

## Group 1 (v_sandhi) — 2026-12-02

Quotes: 6/7 verbatim; the 46560 quote failed (lesson line uses image arrows).

- 4636 details `o elided, e remained` → `o remained, e elided`: confirmed (sandhi `ekova`, result `o`). Sister row 4635 is correct.
- 464699 `ubho anta`: confirmed. DPD gives `ubhanta` = kammadhāraya ubha + anta. Fix to example `ubha anta`, details `a elided, a remained` (file wording, e.g. 460470), meeting `a + a`. `result` `a` stays.
- 464609 `paṭi eka` → `pacceka`: confirmed that it is not vowel sandhi (DPD pati > paty > pacc + eka). This is the class 17 Possibility #5 rule `ti > ty > cc`, already covered by c_sandhi 4634, 411635 and 411636. Owner decision: delete the row, or rewrite it in place as `pati eka` / `ti > ty > cc` / `cc` / `ti + vowel` / `consonant-sandhi` (it would stay in subdeck 16).
- 4662 details `oa > vā` → `o > v and a lengthened`: confirmed as a style inconsistency (46646, 46630 and 4663 use that wording). Low value; bulk. DPD gives kvāssa = kva + assa, but the lesson's o+a > vā rule fits `ko assa`: no example change.
- 46560 `vyanta (byanta)`: DROPPED. The cell mirrors the lesson line `v**ya**nta *(byanta)*` in class_16/8_vowel_6.md, so it is informative, not wrong.
- Unsure items not raised: 4672 `itonāyati` (no DPD headword, but the lesson lists n insertion; the row was not touched); 46240 apostrophe; 46750/4675 `cha + vowel` (supported by the lesson); 4669 (fine).

## Group 2 (c_sandhi, m_sandhi, alph) — 2026-12-02

Quotes: 27/28 verbatim (the alph `missing` quote spans empty table cells; the line exists). All flagged cells were re-dumped with csv and confirmed. Kept: everything → B1/B2/D2–D6. Unsure items not raised: 47271, 47281, the empty `result` on Poss 8 rows, 4627 apostrophes.

## Group 3 (assim, mx_sandhi, irregular masc) — 2026-12-02

Quotes: 16/16. Kept: 4939 (DPD jalla √jal), 4902, 49452, 52527. DROPPED 13 `related` asymmetry findings (as_masc 51516, 5106, 51512, 51051; go_masc 52052; a2_masc 5304, 5303, 53053; raja_masc 5405, 54547, 54054): every target row is multi-slot with empty `related` = file convention (verified by dump). mx_sandhi 5012–5015 label question → D11.

## Group 5 (reflx, perf, cond, irr_base) — 2026-12-02

Quotes: 30/30. Coverage gaps → D9 (italic grammar-book-only opt forms excluded). cond 5900/5909 → B2 (partial non-empty lists). DROPPED: irr_base 62769 (file shows the regular derivation, irregular base in `result`; DPD vadeti √vad 1 a); perf 58583/58584 (DPD maññittho aor reflx 2sg); cond 5903/5907 (DPD has unaugmented cond bhavissa); perf 5803 pāvaṃ (fits the lesson's perf 1sg aṃ; DPD lacks the form; not raised). reflx 5707/5708 → D10 (DPD nīyetha, paññāyetha = reflx opt 3sg only).
