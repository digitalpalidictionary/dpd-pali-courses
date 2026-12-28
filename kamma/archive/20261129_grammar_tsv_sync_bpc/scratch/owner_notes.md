## Owner notes

### 1. Lesson conflict: neuter vocative plural (rule before Phase 4)

`class_9/2_nt.md` gives two forms for the -a neuter voc pl: `| 8.voc | citt**a** / citt**ā** | citt**ā** / citt**āni** |`. Every later -a neuter table gives only `-āni`:

- `class_10/2_prp.md`: `| 8.voc | gaccha**māna** / gaccha**mānā** | gaccha**mānāni** |` and `| 8.voc | gacch**aṃ** / gacch**a** / gacch**ā** | gacch**antāni** |`
- `class_11/2_pp.md`: `| 8.voc | gat**a** / gat**ā** | gat**āni** |`
- `class_11/3_adj.md`: `| 8.voc | dīgh**ā** | dīgh**ā** / dīgh**āyo** | dīgh**āni** |`
- `class_14/4_ptp.md`: the -anīya table has `pac**anīyāni**`; the -tabba table has `pac**itabbāni** /`, with a dangling ` / ` (see note 2), as if a second form was lost.

The findings that depend on this:

- a_nt-1 … a_nt-6 (29029, 29294, 29299 get `voc sg & pl`) follow `class_9/2_nt.md`;
- anta_prp-3 … anta_prp-5 (3603, 3604, 3605 lose `nt voc pl` on `-antā`) follow `class_10/2_prp.md`.

anta_prp 3606–3608 (`-anto` tagged `nt voc pl`) do **not** depend on this: `-anto` is never neuter. The other files (`a_pp`, `a_adj`, `a_ptp`, `ordin`, `mana_prp`) tag `nt voc pl` only on `-āni` forms, so they fit both readings.

Options:

- **A (recommended):** `-ā / -āni` is right (as in `class_9/2_nt.md`). Approve the a_nt findings, reject anta_prp-3 … -5, and treat the later tables as incomplete (a lesson fix, outside this thread). The dangling slash in the -tabba table points the same way. Confidence 6/10: the course is the source of truth, and its own tables disagree.
- **B:** only `-āni` is right. Reject the a_nt findings, approve anta_prp-3 … -5, and treat `citt**ā**` in `class_9/2_nt.md` as a lesson error.

Owner ruling: 

### 2. Suspected lesson-page errors (no change in this thread; `docs/` is read-only here)

- `class_12/3_card.md`: the `ti` table has `t**īni**` (`| 1.nom | t**ayo** | t**isso** | t**īni** |`); the summary table in the same file and DPD have `tīṇi` (`| 3 | ti / (tayo / tisso / tīṇi / te) |`). New row card 41902 uses `tīṇi`.
- `class_8/2_abs_ger.md`: `atika**mma**` (one k). The TSV (18189 atikkamma, 18180 samatikkamma) and DPD have `atikkamma`.
- `class_14/4_ptp.md`, -tabba table, `8.voc` row: the cells `pac**itabbā** /` and `pac**itabbāni** /` end in a dangling ` / `; the -anīya table has no slash there.
- `class_11/3_adj.md`, -ī table: masc abl sg is `ātāp**inā** / ātāp**imhā**` (no `-ismā`, which the nt column has), and `-inaṃ` appears only in nt dat pl. The TSV follows the fuller paradigm in 3920 (`related` tādismā) and 3922 (`tādinaṃ` as masc & nt dat/gen pl). Finding i_adj-7/-8 (3922) follows the lesson as written; reject it if the lesson is the one that is incomplete.
- `class_8/3_fem.md` spells `paṭhavī`; the TSV has `pathavī` (26266). Both spellings exist; no change proposed.

### 3. Placement in Anki (warning only; you move cards by hand)

Whole TSVs whose subdeck is not their lesson's class:

- `abs`, `ger`, `adv_place`: taught in class 8, cards in subdeck 07;
- `inf`: taught in class 9, cards in subdeck 08;
- `roots`: taught in class 3, cards in subdeck 04.

Forms a subagent reported as missing that already have a row in another TSV (no new row drafted):

- `adv_time` `ciraṃ` → `adv.tsv` 2136 (subdeck 13);
- `adv` `kathaṃ`, `kuhiṃ`, `kva` → `adv_interr.tsv` 22022, 22220, 222222 (subdeck 09);
- `adv` `sabbattha`, `parito` → `adv_place.tsv` 1709, 17178 (subdeck 07);
- `adv_place` `kuhiṃ` → `adv_interr.tsv` 22220; `adv_place` `yatra` → `adv.tsv` 2144 (and `related` of 1705 after adv_place-2).

### 4. Questions without a lesson rule

These are not findings (no lesson line decides them). Write a verdict only if you want a change; empty means no change.

| Q | TSV | id | issue | proposed | owner |
| --- | --- | --- | --- | --- | --- |
| Q1 | uu_masc | 1407 | `eng` "those who has perfect knowledge" (lines 1 and 4) | "those who have perfect knowledge" (Russian unaffected) |  |
| Q2 | ant | 1530, 1532 | capital `O` in vocative `eng` and `О` in `native`; every other row uses `o` / `о` | lowercase, unless the capital is meant for the address to the Buddha |  |
| Q3 | aa_fem | 23234 | `eng` "O Ganges!" with capital O | "o Ganges!" |  |
| Q4 | ar2_masc | 13132 | `native` `О, брат!`; file style is `о брат!` | `о брат!` |  |
| Q5 | ar_fem | 2800, 2807 | `native` vocative line has no `о` (`мама(ы)!`, `дочь(и)!`) | add `о ` |  |
| Q6 | aor | 667 | `related` `nisīdisuṃ`: no lesson ending (`-iṃsu` / `-uṃ`), not a DPD headword | remove it |  |
| Q7 | aor | 638 (and 6036 `related`) | `vihāsuṃ`: the `-suṃ` ending is not taught for either aorist type | no change (pattern fixed in aor-5) |  |
| Q8 | pr_aor_be | 558, 527 | `atthu`, `hotu` `eng` "may it be!"; lesson imp 3rd sg "he must be" | no change (both are imperative senses) |  |
| Q9 | opt | 2409 | `bhāvetha` tagged `opt 2nd pl`; the lesson gives only `-eyyātha` | no change, or drop the `opt 2nd pl` reading |  |
| Q10 | ta_pron | 3200, 3202 | `sa` (masc nom sg): the lesson gives only `so` | no change |  |
| Q11 | i_adj | 3923 | `tādisu`: short `-isu` is only in the -i (uttari) table, not the -ī table | no change |  |
| Q12 | i_card | 4305, 43432, 43435, new 43901 | pattern label `ā card` (with a space); all other labels are hyphenated | rename to `ā-card` in all four (with i_card-2 … -5 this gives `i1-card` / `ā-card`) |  |
| Q13 | adv, adv_place | 2117, 2123, 2135, 2137, 2143, 2149, 2150, 2152, 2155, 2156; 1704, 1706, 1708, 171717, 17174, 17175, 17178 | `-so` / `-to` adverbs tagged `abl sg`; the lessons call them suffix formations and give no case | no change |  |
| Q14 | aor | i-aor 2nd sg | the alternate ending `-o` (`pac**o**`) has no row; no attested `-o` form was confirmed for a verb in the file | no new row |  |
| Q15 | anta_prp | new 36903, 36905 | `gaccha` (voc sg) and `gacchanti` (fem voc sg) have the same form as imp 2nd sg and pr 3rd pl of gacchati | keep, or use another stem (any stem has the same clash) |  |
| Q16 | abs, ger | new 19901, 18901 | `akātūna`, `ovariyāna` are the lesson's own examples but rare words | keep |  |

### 5. Conventions applied (why some subagent findings were dropped)

- **`related`:** an alternate is added only (a) to cover a missing slot, (b) to repair an asymmetric pair (A lists B, B does not list A), or (c) to complete a non-empty partial list. Multi-slot rows with empty `related` are the file convention and are left empty (dropped: aa_fem 23023, 23239; i_fem 2605, 26266, 26267; 9 opt `-e` alternates; many "related incomplete" notes).
- **Merged `eng` lines:** a row tagged `nom pl<br>acc pl<br>voc pl` may have fewer `eng` lines than tags when the meanings are the same (dropped: i_masc 704, 727, 772, 773, 778; ii_masc 820, 822, 828). A singular gloss on a plural reading is an error (kept: a_masc 305, 306).
- **`sg & pl` tags** (`nom sg & pl`) are used in many files and are not an error (dropped: anta_prp 3637–3639, a_pron 3407).
- **DPD root notation** `√kar 7 o (do, make)` (root, group, sign) is valid (dropped: roots 6661).

### 6. Taught-but-not-drilled and drilled-but-not-taught (information only)

- Untaught forms in the deck (no change): `pr` imperatives of āti/eti/oti verbs (`suṇātu`, `dhāretu`, `karohi`, `suṇohi`, `vadehi`) and oti 1st/3rd pl forms; `vuddhi` `bhāyati` (ī > āy) and `nibbindati`; `fut` `gahessasi`, `gahessati`, `gahessāmi` (an -e base of gaṇhāti the lesson does not show); abs/ger `disvā`, `vineyya`, `abhibhuyya`; `adv_place` `idha`, `iha`, `ittha`, `yato`, `katthaci`; `adv_interr` `nūna`, `kittāvatā`, `kudā`, `kva`; `inf` `kattuṃ`, `vatthuṃ`.
- The -i (uttari) and -ū (vidū) adjective tables of `class_11/3_adj.md` have no TSV (added to "BPC grammar topics with no TSV").

### 7. New ids ({N_NEW})

Each new row lands in the parent deck "Grammar Pali Class"; move it by hand into its TSV's subdeck after `update_decks.sh`.

{NEW_IDS}
