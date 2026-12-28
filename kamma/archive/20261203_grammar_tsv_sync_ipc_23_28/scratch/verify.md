# Main-agent verification log (2026-12-03)

`qcheck.py` over group_1–5: every quote found verbatim, except the whitespace findings (no lesson text by design) and two "same line as above" back-references in group_3 (the referenced lines are verbatim).

Kept findings → `decisions.md` (B1–B5, D1–D9). Dropped findings and Unsure items:

| source | item | reason dropped |
| --- | --- | --- |
| group_3 irr_base | new row dhāriyati (Causative Passive Base) | pattern `*e + iya` already covered by 62266 sandassiyamāna; one-word section, footnote 104 "mostly participle forms" |
| group_3 irr_base | new rows nīyati / hīyati | the "two forms" pattern is covered by mīyati/miyyati (6252/6253) and sūyati/suyyati (6280/6282); word-level, not pattern-level |
| group_3 irr_base | new rows pīya / cīya / jīya | -ā > -ī covered by 62622 (thīya, √dhā); short-vowel lengthening covered by 6250 lūya, 6280 sūya |
| group_3 irr_base | 6208 base diyya vs lesson dīya | DPD has diyyati (√dā īya); kept, listed under suspected issues |
| group_3 irr_base | `ijjati*` asterisk "stray" | the lesson uses `\*` for "mostly participle forms" (footnote 99), so the marker is meaningful |
| group_3 irr_base | label `Causative Future Base` not a lesson term | single row 6262 nessati, which the lesson lists ("will destroy") in the irregular causative table; harmless label |
| group_3 app | 63630 vijitāvinaṃ masc dat pl / gen pl readings | BPC precedent: the -ī table lacks masc `-inaṃ` dat/gen pl; owner kept the fuller TSV rows (6304 lists bhuttāvinaṃ the same way) |
| group_3 app | 6309 related aññātāvisu | same "incomplete table" precedent; short -isu is a recognised variant |
| group_4 taddhita | odd ids (64576457, 6446464464, 646464) | ids are Anki note keys; changing them would orphan cards |
| group_4 taddhita | 6426 result shortened | acceptable shortening (agent's own verdict) |
| group_5 kitaka | 6506 māraṇiya "(caus)" in gloss | lexical gloss, not checked |
| group_5 samasa | 55554 "lit. related to made", 55557 "lit. good for him", 55554 explanation | lesson gives no contrary statement; not a finding |
| group_2 upasagga | paḷi- not on the lesson page | row 61606 `pari > pali > paḷi` derives it from the lesson's pali-; fine |
| group_2 upasagga | prefixes/combinations not taught in class 23 (vo-, vīti-, vūpa-, sudur-, sandhi forms) | file holds more than the lesson; not an error |
| group_1/2 upasagga | lesson meanings with no row (pi- onto, adhi- regarding, abhi- particularly, vi- transformation, nir- negative, pari- all around) | coverage is per prefix, which is complete; a row giving some meanings is not a finding (brief) |
