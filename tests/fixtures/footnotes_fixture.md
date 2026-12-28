# Footnote Fixture

This file contains all footnote variation scenarios for testing `renumber_footnotes.py`.
After running the script, all footnotes must be numbered 1, 2, 3, 4, 5, 6 in text-appearance order.

---

## Scenario A: Out-of-order numbers

The word "nibbāna"[^5] means extinction. The term "dukkha"[^2] means suffering.
Another term "anicca"[^8] means impermanence.

---

## Scenario B: Duplicate number + inline colon before second ref

The monk should follow the rule[^41]: what is according to disqualification.

| Word | Grammar | Meaning |
|------|---------|---------|
| gaṇo | masc.nom.sg | group[^41] |

---

## Scenario C: Gap in sequence (skipped numbers)

This passage[^99] is important.

---

## Definitions

[^5]: nibbāna — extinction of craving, aversion, and delusion.
[^2]: dukkha — suffering, unsatisfactoriness, stress.
[^8]: anicca — impermanence, the transient nature of all conditioned phenomena.
[^41]: According to the Vinaya, three methods apply: disqualification, community procedure, or confession.
[^41]: In the sense of a formal assembly of bhikkhus (quorum) for carrying out saṅgha acts.
[^99]: See the commentary for full context.
