# Hand check: groups of 4+ parts

Converter result (2026-12-02): 2142 rows converted (1951 one-hyphen, 181 two-hyphen, 10 three-hyphen); 0 one-member groups; 0 unparseable cells. A group is the run of sibling rows of one depth under one parent; check that each member really belongs to the same sandhi or compound, i.e. no group should have been split in two.

Groups of 4+ parts (shown in the new notation):

- `docs/ipc_key/17_class.md`, the 4-part group `lokassa-` / `-nirodhaṃ-` / `-gāminiṃ-` / `-ca` (second occurrence of this sandhi in the class, the one with `gāminiṃ`).
- `docs/ipc_key/21_class.md`, first table: `samādhiṃ-` / `-ānantarikaṃ-` / `-yaṃ-` / `-āhu`.
- `docs/ipc_key/22_class.md`, `ayaṃ-` / `-ahaṃ-` / `-asmi-` / `-iti`.
- `docs/ipc_key/24_class.md`, 5 parts: `na-` / `-saddhamma-` / `-savanaṃ-` / `-iti-` / `-assa`.
- `docs/ipc_key/28_class.md`, 6 parts: `**samaṇa-** [ca]` / `**-brāhmaṇa-** [ca]` / `-kapaṇa- [ca]` / `-addhika- [ca]` / `-vanibbaka- [ca]` / `-**yācakānaṃ** [ca]`.

Cells converted by a rule the owner may want to look at (all are single rows):

- Partly bold words: `\#**tittak**aggehi` → `**tittak**aggehi-`; `\#atta**kilamath**assa` → `atta**kilamath**assa-`; `\#ku**nnadīnaṃ**` → `ku**nnadīnaṃ**-`; `\#**bhadd**'ekaratto` → `**bhadd**'ekaratto-` (hyphen at the outer edge of the word).
- Bold that includes the annotation: `\#**rattā [ca]**` → `**-rattā [ca]**` (hyphen inside the bold, before the annotation).
- Two Pāḷi words in one part: `\#mā ahesuṃ` → `mā ahesuṃ-`; `\#api ca` → `api ca-`; `\#maraṇa ca` → `-maraṇa ca`, `\#jāti ca`, `\#jarā ca` (hyphen after the whole Pāḷi text).
- Replacement notation: `\#sayaṃ > saṃ` → `sayaṃ- > saṃ`; `\#dvi > dva > dvā [ca]` → `dvi- > dva > dvā [ca]` (hyphen before ` >`); `\#\#ti + \*ya` → `--ti + \*ya`.
