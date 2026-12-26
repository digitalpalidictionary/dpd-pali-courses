# Audit decisions

The owner's decisions on course material: what was kept, changed or refused. A later audit or edit must not go against them without new evidence.
Read one class with: `awk -v n=17 '/^## /{p=($2=="Many"||$3==n)} p' kamma/audit/decisions.md`. Places name file, item and word, never a line number.
A rule already in `common.md`, `guide.md` or `AGENTS.md` is not repeated here.

## Many classes

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-13 | all courses, running text, Pāli / Pāḷi | changed: Pāḷi; not Pāli. Owner: "Pāḷi everywhere" | not recorded; bpc-audit, commit 2db4e9c1; applied by history 20261203_02 |
| 2026-11-13 | review pages, the word under review | changed: bold; not italics or nothing. Owner: "bold" | not recorded; bpc-audit, commit 2db4e9c1 |
| 2026-11-13 | class 6 + class 11, `vidu` declension (`viduno, vidussa`) | refused: adding `vidussa` to the dative; kept: dat `viduno`, gen `viduno, vidussa` | not recorded; bpc-audit, removed in commit e1429fbc |
| 2026-11-13 | classes 1, 8, 10, root `√ādā` | refused: `ā + √dā`; kept: `√ādā` | `√ādā` is a DPD root (ipc-audit 30e67cbe); bpc-audit, removed in commit e1429fbc |
| 2026-11-29 | ipc lesson pages, H1 with a Pāḷi term | changed: plain; not italic | not recorded; ipc-audit, commit f0ff412a |
| 2026-11-29 | bpc_key + bpc_ex, grammar cell of `seyyathāpi` (classes 10, 11, 12) | changed: `-`; not another tag | not recorded; `kamma/edits/history/20261129_01` (F 10:224, F 11:52) |
| 2026-11-29 | bpc_key + bpc_ex, class 11, rows `seyyathā'pi` and `vigat'ūpakkilese` | changed: the row follows the sentence's spelling | not recorded; `kamma/edits/history/20261129_01` (F 11:237) |
| 2026-11-29 | bpc_key + bpc_ex, `vā` | changed: `vā` tagged conj | not recorded; `kamma/edits/history/20261129_01` |
| 2026-11-29 | bpc_key + bpc_ex, passive sign after the root group | changed: `ya`; not `iya` / `īya` | not recorded; `kamma/edits/history/20261129_01` (notation sweep); bpc-key-audit, commit 222f751a |
| 2026-11-29 | bpc_key + bpc_ex, `*a` in a root cell | kept: DPD's own mark for a strengthened root vowel | DPD notation; bpc-key-audit, commit 222f751a |
| 2026-11-29 | bpc_key + bpc_ex, POS and grammar notation | changed: `pron, interr`; governed case `(+x)`; `(loc abs)` / `(gen abs)`; end-quote notes dropped; never `in comp` | owner's decisions for the bpc key audit; `kamma/edits/history/20261129_01` |
| 2026-11-29 | all courses, root cells | changed: `√x 1`; no `･` / `×` root marks | not recorded; `kamma/edits/history/20261129_01`, history 20261129_02 (IPC), commit 0bbdb704 |
| 2026-11-29 | all courses, particles | changed: one tag per particle, except where DPD has several meanings and context separates them | owner's words in `kamma/edits/history/20261129_01` |
| 2026-11-29 | all courses, sutta reference labels | changed: DN / MN labels without sub-numbers (`DN22`, not `DN22.5`); DHP unpadded | not recorded; `kamma/edits/history/20261129_01`, history 20261129_02 |
| 2026-12-02 | ipc_key, `natthi` | changed: `n'atthi` as sandhi with rows `#na` and `#atthi` | not recorded; `kamma/edits/history/20261202_01` (N2) |
| 2026-12-02 | ipc_key, empty table cells | changed: left blank; not `-` | not recorded; `kamma/edits/history/20261202_01` (N3) |
| 2026-12-02 | ipc_key, grammar cell of a `sandhi` row | changed: blank; the sub-rows carry the tags | not recorded; `kamma/edits/history/20261202_01` (N4) |
| 2026-12-02 | ipc_key, grammar of `iti` | changed: `quotation mark` | not recorded; `kamma/edits/history/20261202_01` (N5) |
| 2026-12-02 | ipc_key, `na` | changed: alone `ind \| neg`; as negative prefix in a compound `prefix \| neg` | not recorded; `kamma/edits/history/20261202_01` (N6) |
| 2026-12-02 | ipc_key, dvanda members | changed: `[ca]` with `[and]` in the gloss; not `(ca)` or `(+ca)` | not recorded; `kamma/edits/history/20261202_01` (N7) |
| 2026-12-02 | ipc_key, verb tags | changed: tense before voice (`pr.pass`, `aor.pass`, `opt.pass.reflx.3rd.sg`); `-eyyaṃ` optative `opt.reflx.1st.sg` | DPD for `-eyyaṃ`, otherwise not recorded; `kamma/edits/history/20261202_01` (N8, N9) |
| 2026-12-02 | ipc_key, POS notation | changed: `prp pass`; `adj (as noun)`, `pp (as noun)`, `noun (as adj)`, `agent noun`; `noun or adj` takes DPD's reading | not recorded; `kamma/edits/history/20261202_01` (N10, N11) |
| 2026-12-02 | ipc_key, root cells | changed: bare root, no prefix (`√har 1`, not `vi√har 1`) | not recorded; `kamma/edits/history/20261202_01` (N12) |
| 2026-12-02 | ipc_key + ipc_ex, `<` and `>` | changed: plain, not escaped | not recorded; `kamma/edits/history/20261202_01` (N13), commit 46222f08 |
| 2026-12-02 | all keys, second published translation | changed: `**(Name): …**` | not recorded; `kamma/edits/history/20261202_01` (N16) |
| 2026-12-02 | all courses, translations, verse lines and footnotes | changed: start with a capital; full stop inside the quotation mark for a whole quoted sentence; footnotes are full sentences; a gāthā has one pāda per line | not recorded; `kamma/edits/history/20261202_01` (N17, G1) |
| 2026-12-02 | all courses, footnotes | changed: no first person (`An alternative reading is …`) | not recorded; `kamma/edits/history/20261202_01` (N20) |
| 2026-12-02 | ipc_key, inserted consonants (`[m]`, `[d]`, `[r]` …) | changed: a footnote gives the split (`sabbattha + [m] + aparājita`) | not recorded; `kamma/edits/history/20261202_01` (N21) |
| 2026-12-02 | all courses, SNP, UD, TH, THI, DHP, ITI labels | changed: running number (`UD45`), not `UD5.10`; link targets unchanged | not recorded; `kamma/edits/history/20261202_01` (N22) |
| 2026-12-02 | all courses, SBS example text | kept: the key sentence, with its apostrophes | not recorded; `kamma/edits/history/20261202_01` (G2) |
| 2026-12-03 | all courses, Kaccāyana citations | changed: `**Kaccāyana (n, n)**: **rule.**[^n]` | owner chose this style; history 20261203_02 |
| 2026-12-03 | all courses, renderings of `āsava`, `hirottappa`, `domanassa` | changed: effluent; conscience and concern; displeasure; not taint or the other forms | owner's choice; history 20261203_02 |
| 2026-12-16 | ipc lesson pages classes 16–18, sandhi symbols | changed: one image per process; blast lengthening, snowflake shortening, merge, turn (also ā + e > ari), insert, ×2 doubling | owner chose; history 20261216_03, _04, _05 |
| 2026-12-25 | ipc_key, sandhi part before a hyphen | changed: no consonant except `ṃ` before the hyphen; reveal the sandhi (`bhāvan'ānuyogaṃ-`). Owner: "make sure we do not have anywhere consonant before the `-` , the sandhi should be revealed" | owner's words in ipc-key-audit (committed 7ab03b9a, written earlier; date of writing not recorded) |
| 2026-12-25 | all courses, grammar tag of pubbakiriyā forms | changed: `abs` for `-tvā`, `-itvā`, `-tvāna`; `ger` for `-ya`, `-iya`, `-tya`; not one tag for both. Owner: "very clear where it is ger where it is abs" | `docs/bpc/class_8/2_abs_ger.md`, Practical Distinction; class 17 apply run; index question 1 |
| 2026-12-25 | all keys, first part of a dvanda | kept: dictionary form with gender; not declined | not recorded; class 17 apply run; index question 2 |
| 2026-12-25 | all keys and exercises, gender tag of a stem part | changed: `masc`, `fem`, `nt`; not `masc.`, `fem.`, `nt.`. Owner: "no fullstop" | not recorded; class 17 apply run; index question 3 |
| 2026-12-25 | lesson pages, name of the Anki vocabulary deck | changed: `Vocab Pali Class`; not `Vocab Pāli Class` or `Vocab Pāḷi Class` | deck name in the dpd-db deck config; class 17 apply run; index question 13 |
| 2026-12-25 | all courses, ellipsis | changed: `…`; not `...` | not recorded; class 17 apply run; index question 14 |
| 2026-12-25 | ipc keys and exercises, Thag and Thig links | kept: link to the first poem of the nipāta | not recorded; class 17 apply run; index question 16 |
| 2026-12-25 | all courses, UK or US spelling | changed: British English (`metre`); not American (`meter`). Apply such fixes without asking. Owner: "BR EN always wins - no need to ask for those in the future" | the courses already use British spelling; audit row 17-03 |
| 2026-12-26 | all courses, English punctuation, capitals, grammar and syntax | changed: fix them without asking, then report. Owner: "All those things you need to correct without even my attention!" | the course is about Pāḷi; audit row 17-10 |
| 2026-12-26 | all keys, last part of a compound whose gender differs from the whole word (`pahitattā`: `-atta`) | changed: dictionary form, grammar cell empty; not a declined form or tag. Owner: "we just keep the dictionary form and no grammar" | to avoid confusion; audit row 17-15 |
| 2026-12-26 | all keys and exercises, gender of the first part of a compound | changed: gender only for a noun or pronoun; none for a `pp`, `adj` or other participle (`pahita-`: empty). Owner: "gender for the first part of comp need to be only for nouns/pronouns" | not recorded; audit row 17-15 |
| 2026-12-26 | all ipc keys, words in `-maya` (`manomayā` class 17, `tammayo` class 29) | changed: compound type empty, part rows kept; not `kammadhāraya`, not `alutta dutiyā tappurisa` | `maya` is a taddhita suffix (lesson class 25); class 25 key `sovaṇṇamayaṃ` etc. have no type; DPD `manomaya 1`, `tammaya` have none; audit row 17-17 |

## Class 1

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 2

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 3

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 4

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 5

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 6

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 7

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 8

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 9

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 10

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 11

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 12

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 13

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 14

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 15

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 16

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 17

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-25 | ipc class 17, `3_cons_1.md`, `sakuṇagghi` | changed: fem. "hawk"; not masc. | DPD; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc class 17, `3_cons_1.md`, `pajjhāyati` | changed: "broods; is anxious"; not "contemplates, thinks" | DPD; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc class 17, `3_cons_1.md`, `giribbaja` | changed: "mountain enclosure"; not "mountain cave" | DPD; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc class 17, `15_nig_8.md`, `buddhāna sāsanaṃ`, `ariyasaccāna dassanaṃ` | changed: written as two words; gloss "teaching of the Buddhas" | written as in the texts; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc class 17, `9_nig_2.md`, `saṇṭhāna` | changed: "nt. shape; form"; not "standing still" | DPD; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc class 17, `13_nig_6.md`, `yadidaṃ` | changed: "namely; that is"; not "whichever this" | DPD; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc class 17, `12_nig_5.md` + `4_cons_2.md`, counter-example labels | changed: `**Counter-examples:**` in bold | not recorded; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc class 17, `2_cons.md` + page titles, the term for doubling | changed: Reduplication; not Re-duplication / Consonant Reduplication | not recorded; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc class 17, `1_alphabet_analys.md`, 8 letters after the vaggas | changed: "Ungrouped (avagga)"; not "Semi-Vowels (antaṭṭha)" | `antaṭṭha` is not a DPD headword; ipc-audit, commit 495ca771 |
| 2026-11-25 | ipc_key class 17, `yāva-` in `yāvañ'c'idaṃ` | changed: `ind \| adv` "as far as"; not adj "as many as" | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, `paccayā` construction | changed: `paccaya`; not `paccayā` | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, `mahabbhayaṃ` | changed: `mahā + bhayaṃ`; not `mahanta + bhayaṃ` | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, `sabba-` | changed: pron in both places; not another POS | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, `alobho` | changed: "non-greed"; not "not greed" | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, `ten'añjaliṃ` | changed: "there palms placed together" (plural) | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, `evaṃ` rows | changed: `ind \| adv`; not `emph` | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, `āvuso` | changed: `voc.sg` "friend"; not `voc.pl` | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, item with `maṅgalam'uttaman'ti`, translation | changed: "this is the highest blessing for them." | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, `sāla` | changed: "sāl tree"; not "sal tree" | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-26 | ipc_key class 17, `abyāpajjhena` | changed: adj "free from ill-will"; not noun "good heartedness; benevolence" | DPD `abyāpajjha` 2.2; ipc-key-audit, commit ffa1b5a0 |
| 2026-12-02 | ipc class 17, `3_cons_1.md`, `paṭippharati` | kept: `pati` in the first column; not `paṭi` | DPD: pati + phara + ti; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc_key class 17, `tathā tathā` | changed: one `idiom` row "in that manner; just like that" | as `tato tato`; history 20261202_01 (B17) |
| 2026-12-02 | ipc_key class 17, member `rūpa` in `tathārūpaṃ`, `evarūpaṃ` | changed: `noun \| nt.acc.sg` "kind; type" in both | DPD; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 17, `m'ānubyañjanaggāhī` | changed: `sandhi` row with compound rows below | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 17, translation "fathom-long body" (`byāmamatte`) | changed: "in this very fathom-long body, with its perception and mind, I declare the world, …" | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 17, `idappaccayā` | kept: `ind` (a compound); not a `sandhi` row | compound, not sandhi (note in the audit row); ipc-key-audit, commit 5f18c375 |
| 2026-12-25 | ipc_key class 17, `ev'āhaṃ` | changed: `evaṃ- \| ind \| adv` "so; thus", sandhi gloss "so I; thus I"; not `eva- \| emph` | DPD `evāhaṃ` = evaṃ + ahaṃ; audit row 17-09 |
| 2026-12-25 | ipc_key class 17, `-byāpajjhena` in `abyāpajjhena` | changed: `adj \| masc.instr.sg` "malicious", `√pad 3 ya`; split kept; not noun "with malevolence", `√bādh`. Owner: "use the recommended row" | DPD `abyāpajjha 2.2` = na + byāpajjha; audit row 17-21 |
| 2026-12-25 | ipc_key class 17, `phalam'icchaṃ'va` | changed: `-iva` "like; as", "Like a monkey wishing for fruit in a forest grove."; not `-eva` "only" | the lesson page lists it under `iva`; audit row 17-24 |
| 2026-12-26 | ipc_key class 17, `lok'āmis'ādhimutto` | changed: two levels, `lokāmise-` (`chaṭṭhī tappurisa`) with `lokassa--`, `--āmise`; not three equal parts | DPD `lokāmisa 1`; audit row 17-08 |
| 2026-12-26 | ipc_key class 17, `etādisāni` | changed: `etaṃ- \| nt.acc.sg`, `-disāni` "like"; not `eta-`, `-ādisāni`; type `alutta` kept | DPD `etādisa` = etaṃ + disa; audit row 17-13 |
| 2026-12-26 | ipc_key class 17, first parts of `nimittaggāhī`, `mahaggatena`, `bhojaputto` | changed: `nimittaṃ- \| nt.acc.sg`, `mahantaṃ- \| nt.acc.sg`, `bhojānaṃ- \| masc.gen.pl`; not bare stems, not `bhojassa` | tappurisa parts are declined; DPD compound types; audit row 17-14 |
| 2026-12-26 | ipc_key class 17, `ariyasāvako`, `jarādhammo`, `kusalamūlaṃ` | changed: compound type and part rows added (`chaṭṭhī tappurisa`; `kammadhāraya > bahubbīhi`; `chaṭṭhī tappurisa`) | DPD types; audit row 17-16 |
| 2026-12-26 | ipc_key class 17, `sālarājamūle` | changed: two levels, `sālarañño-` (`chaṭṭhī tappurisa`) with `sālānaṃ--`, `--rañño`; not three equal parts, not `sālarājassa` | DPD `sālarājamūla` = sālarañño + mūla; audit row 17-19 |
| 2026-12-26 | ipc_key class 17, `lokasamudayañ'ca`, `lokanirodhañ'ca`, `lokanirodhagāminiñ'ca` | changed: a row with type for the compound inside the sandhi, its parts one level deeper; not parts level with `-ca` | DPD compound types; audit row 17-25 |

## Class 18

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 19

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-12-26 | ipc class 19, `6_comp_rules.md`, rule 5 (`go-`) | changed: example `go + maya > gomaya` removed; `gopāla`, `gavassa` stay. Owner: "we have already 2 other examples" | `-maya` words are not treated as compounds; `gomaya` stays in the class 25 suffix table; found with audit row 17-17 |

## Class 20

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 21

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 22

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 23

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 24

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 25

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 26

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 27

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 28

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |

## Class 29

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |