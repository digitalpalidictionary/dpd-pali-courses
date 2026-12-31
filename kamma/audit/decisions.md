# Audit decisions

The owner's decisions on the texts of two repos: the courses (dpd-pali-courses, where this file lives) and the pali-class material (study-tools, which has a link to it). What was kept, changed or refused. A later audit or edit must not go against them without new evidence.

`## Many classes` holds the general decisions. In study-tools those for "all courses", "all keys" or the IPC keys hold too; those for the BPC keys, the exercises or the lesson pages alone do not (`kamma/edits/common.md` → Which key style).

Read one unit, with the general section:
- courses, class 17: `awk -v n=17 '/^## /{p=($2=="Many"||$3==n)} p' kamma/audit/decisions.md`
- study-tools, `per-03`: `awk -v u=per-03 '/^## /{p=($2=="Many"||$2==u)} p' kamma/audit/decisions.md`

Places name file, item and word, never a line number.
A rule already in `common.md`, `guide.md` or `AGENTS.md` is not repeated here.

Last maintenance: 2026-12-27

## Many classes

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-12 | class 6 + class 11, `vidu` declension (`viduno, vidussa`) | refused: adding `vidussa` to the dative; kept: dat `viduno`, gen `viduno, vidussa` | not recorded; bpc-audit, removed in commit e1429fbc |
| 2026-11-12 | bpc classes 8, 10, 14, root `√ādā` | refused: `ā + √dā`; kept: `√ādā` | `√ādā` is a DPD root (ipc-audit 30e67cbe); bpc-audit, removed in commit e1429fbc |
| 2026-11-13 | all courses, running text, Pāli / Pāḷi | changed: Pāḷi; not Pāli. Owner: "Pāḷi everywhere" | not recorded; bpc-audit, commit 2db4e9c1; applied by history 20261203_02 |
| 2026-11-29 | ipc lesson pages, H1 with a Pāḷi term | changed: plain; not italic | not recorded; ipc-audit, commit f0ff412a |
| 2026-11-29 | bpc_key + bpc_ex, grammar cell of `seyyathāpi` (classes 10, 11, 12) | changed: `-`; not another tag. The IPC keys differ: 2026-12-27, `seyyathā'pi` (below) | not recorded; `kamma/edits/history/20261129_01` (F 10:224, F 11:52) |
| 2026-11-29 | bpc_key + bpc_ex, `*a` in a root cell | kept: DPD's own mark for a strengthened root vowel | DPD notation, an auditor's note, not the owner's word; bpc-key-audit, commit 222f751a |
| 2026-11-29 | bpc_key + bpc_ex, POS and grammar notation | changed: governed case `(+x)`; `(loc abs)` / `(gen abs)`; end-quote notes dropped; never `in comp`. The label `interr` on pronouns is optional since 2026-12-26 (below); until then this row asked for `pron, interr` | owner's decisions for the bpc key audit; `kamma/edits/history/20261129_01` |
| 2026-11-29 | all courses, root cells | changed: `√x 1`; no `･` / `×` root marks | not recorded; `kamma/edits/history/20261129_01`, history 20261129_02 (IPC), commit 0bbdb704 |
| 2026-11-29 | all keys, particles | changed: one tag per particle, except where DPD has several meanings and context separates them; the tag of each particle: 2026-12-27, small words (below) | owner's words in `kamma/edits/history/20261129_01`; IPC keys added on 2026-12-27 |
| 2026-11-29 | bpc, bpc_key + bpc_ex, sutta reference labels | changed: DHP unpadded (DN and MN labels: `kamma/edits/common.md` → Reference labels) | not recorded; `kamma/edits/history/20261129_01`, history 20261129_02 |
| 2026-11-29 | all BPC keys, recurring terms | changed: `dhammavinaya` "teaching and discipline"; `samaṇa` "ascetic"; `mettā` "goodwill"; "Venerable Sir"; diacritics in names | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-12-02 | ipc_key, empty table cells | changed: left blank; not `-` | not recorded; `kamma/edits/history/20261202_01` (N3) |
| 2026-12-02 | ipc_key, grammar cell of a `sandhi` row | changed: blank; the sub-rows carry the tags | not recorded; `kamma/edits/history/20261202_01` (N4) |
| 2026-12-02 | ipc_key, grammar of closing `iti` / `'ti` (`iti` "thus" is `ind \| adv`) | changed: `quotation mark` | not recorded; `kamma/edits/history/20261202_01` (N5) |
| 2026-12-02 | ipc_key, `na` | changed: alone, and as the first part of a sandhi, `ind \| neg`; as negative prefix in a compound `prefix \| neg`, only in classes 19 and 20 (`kamma/edits/common.md` → Words with `na`) | not recorded; `kamma/edits/history/20261202_01` (N6); limited to classes 19 and 20 on 2026-12-27 |
| 2026-12-02 | all keys, verb tags | changed: tense before voice (`pr.pass`, `aor.pass`, `opt.pass.reflx.3rd.sg`); `-eyyaṃ` optative `opt.reflx.1st.sg`. Passive and causative in all keys: 2026-12-27 (below) | DPD for `-eyyaṃ`, otherwise not recorded; `kamma/edits/history/20261202_01` (N8, N9); BPC keys added on 2026-12-27 |
| 2026-12-02 | ipc_key, root cells | changed: bare root, no prefix (`√har 1`, not `vi√har 1`) | not recorded; `kamma/edits/history/20261202_01` (N12) |
| 2026-12-02 | ipc_key + ipc_ex, `<` and `>` | changed: plain, not escaped | not recorded; `kamma/edits/history/20261202_01` (N13), commit 46222f08 |
| 2026-12-02 | ipc_key, second published translation | changed: `**(Name): …**` | not recorded; `kamma/edits/history/20261202_01` (N16) |
| 2026-12-02 | ipc_key + ipc_ex, translations, verse lines and footnotes (one pāda per line: also bpc_key + bpc_ex) | changed: start with a capital; full stop inside the quotation mark for a whole quoted sentence; footnotes are full sentences; a gāthā has one pāda per line | not recorded; `kamma/edits/history/20261202_01` (N17, G1) |
| 2026-12-02 | ipc_key, footnotes | changed: no first person (`An alternative reading is …`) | not recorded; `kamma/edits/history/20261202_01` (N20) |
| 2026-12-02 | ipc_key, inserted consonants (`[m]`, `[d]`, `[r]` …) | changed: a footnote gives the split (`sabbattha + [m] + aparājita`) | not recorded; `kamma/edits/history/20261202_01` (N21) |
| 2026-12-02 | ipc home-work pages (all classes), title | kept: "Homeless work", a pun on "homework"; not "Homework" | treated as intended; ipc-audit, commit 495ca771 |
| 2026-12-03 | all courses, Kaccāyana citations | changed: `**Kaccāyana (n, n)**: **rule.**[^n]` | owner chose this style; history 20261203_02 |
| 2026-12-03 | all courses, renderings of `āsava`, `hirottappa`, `domanassa` | changed: effluent; conscience and concern; displeasure; not taint or the other forms. `ottappa` alone is "shame in wrongdoing" (Many classes, 2026-12-27) | owner's choice; history 20261203_02; the note on `ottappa`: 2026-12-27 |
| 2026-12-16 | ipc lesson pages classes 16–18, sandhi symbols | changed: one image per process; blast lengthening, snowflake shortening, merge, turn (also ā + e > ari), insert, ×2 doubling | owner chose; history 20261216_03, _04, _05 |
| 2026-12-25 | ipc_key, sandhi part before a hyphen | changed: no consonant except `ṃ` before the hyphen; reveal the sandhi (`bhāvan'ānuyogaṃ-`). Only exception: `sat-` (2026-12-27, below). An inserted consonant gets no row of its own, only the footnote (2026-12-02, above). Owner: "make sure we do not have anywhere consonant before the `-` , the sandhi should be revealed" | owner's words in ipc-key-audit (committed 7ab03b9a, written earlier; date of writing not recorded) |
| 2026-12-25 | all courses, grammar tag of pubbakiriyā forms | changed: `abs` for `-tvā`, `-itvā`, `-tvāna`; `ger` for `-ya`, `-iya`, `-tya`; not one tag for both. Forms with another ending take DPD's tag: `disvā`, `disvāna`, `laddhāna` `abs`; `paṭisaṅkhā`, `abhiññā` `ger`. Owner: "very clear where it is ger where it is abs" | `docs/bpc/class_8/2_abs_ger.md`, Practical Distinction; class 17 apply run; index question 1 |
| 2026-12-25 | lesson pages, name of the Anki vocabulary deck | changed: `Vocab Pali Class`; not `Vocab Pāli Class` or `Vocab Pāḷi Class` | deck name in the dpd-db deck config; class 17 apply run; index question 13 |
| 2026-12-25 | all courses, ellipsis | changed: `…`; not `...` | not recorded; class 17 apply run; index question 14 |
| 2026-12-25 | ipc keys and exercises, Thag and Thig links | kept: link to the first poem of the nipāta | not recorded; class 17 apply run; index question 16 |
| 2026-12-26 | all ipc keys, words in `-maya` (`manomayā` class 17, `tammayo` class 29) | changed: compound type empty, part rows kept; not `kammadhāraya`, not `alutta dutiyā tappurisa` | `maya` is a taddhita suffix (lesson class 25); class 25 key `sovaṇṇamayaṃ` etc. have no type; DPD `manomaya 1`, `tammaya` have none; audit row 17-17 |
| 2026-12-26 | all keys and exercises, label `interr` on pronouns (`ko`, `kiṃ`, `katama`, `kati`) | kept: optional, a missing label is no error; when it is used, it stands after the case: `masc.nom.sg, interr`; not `(interr)`. Owner: "make interr optional for pronouns" | the gloss shows that it is a question; indeclinable `kiṃ` ("why", "how") is always `ind`, `interr`, not `adv` (DPD `kiṃ 2`; 2026-12-27); owner, check of decisions.md |
| 2026-12-26 | BPC review pages, the word under review | changed: bold where the page reviews one topic, classes 3 to 9; not italics. Classes 10–14 stay without bold. Owner: "bold only in classes 4, 8 and 9" (3, 5, 6 and 7 have it) | the sentences in 10–14 mix several topics; first decided 2026-11-13 ("bold"; bpc-audit, commit 2db4e9c1); owner, check of decisions.md |
| 2026-12-26 | all courses and Anki pages, name of the Anki grammar deck | changed: `Grammar Pali Class`; not `Grammar Pāli Class` or `Grammar Pāḷi Class` (open audit rows 23-72, 24-45, 25-46, 27-42 until applied) | deck name in the dpd-db deck config, as `Vocab Pali Class`; owner, check of decisions.md |
| 2026-12-26 | all courses, `aññadatthu` | changed: `aññadatthu`, `aññadatthudaso`; not `añña'd'atthu` (bpc class 5, `6_say_no.md`; ipc_key class 28; open audit row 28-45 until applied) | DPD headword; decided for bpc_key and bpc_ex class 5 on 2026-11-29; owner, check of decisions.md |
| 2026-12-26 | all courses, English punctuation, capitals, grammar and syntax | changed: fix them without asking, then report. Owner: "All those things you need to correct without even my attention!" | the course is about Pāḷi; audit row 17-10 |
| 2026-12-27 | all courses, and the Anki grammar deck (`a_masc.tsv` in dpd-db, seven forms), `brāhmaṇa` | changed: "brahmin", Russian `брахман`; not "Brahman", `Брахман` | the lessons and keys of classes 1–22 say "brahmin"; owner, review of thread 20261225_audit-decisions; the open audit row for class 25 follows it |
| 2026-12-27 | ipc_key, `n'atthi` | kept: `sandhi` with the part rows `na-` and `-atthi`; not one word `natthi`. Replaces the row of 2026-12-02, which wrote the parts as `#na`, `#atthi` | a sandhi with an apostrophe stays split, unlike a word with `na` (`kamma/edits/common.md`); owner, thread 20261227_skill_maintenance |
| 2026-12-27 | all keys, passive sign after the root group | changed: the sign DPD gives for the word: `ya`, `iya` or `īya`; not `ya` everywhere. Replaces the decision of 2026-11-29. Owner: "i dont even remember approving that noncence!" | DPD; lesson bpc class 13, `3_pass_verb.md` (`√dhā + iya`); the old rule came from one approval for a whole list; owner, thread 20261227_skill_maintenance |
| 2026-12-27 | ipc_key, dvanda members | changed: `[ca]` on every member; `[and]` in every gloss except the last ("happiness [and]", "sorrow"); not `(ca)` or `(+ca)`. Replaces the decision of 2026-12-02 | owner, thread 20261227_skill_maintenance; index question 18 |
| 2026-12-27 | all keys, opening quotation mark before a sentence that ends in `X'ti` | changed: in new text only where the quotation starts in the middle of a sentence; old text stays as it is, no audit rows for it | owner, thread 20261227_skill_maintenance; index question 4 |
| 2026-12-27 | all keys, `tad`, `etad`, `yad`, `sat` as the first part before a hyphen | changed: `ta-`, `eta-` in a kammadhāraya (dictionary form); `taṃ-`, `etaṃ-`, `yaṃ-` in a sandhi; not `tad-`, `etad-`, `yad-` (open audit rows 19-18, 23-12, 23-22, 28-36 until applied); kept: `sat-`, the only exception to "no consonant except `ṃ` before the hyphen". Replaces the decision of 2026-12-26. Owner (2026-12-26): "limit it to sat- only, and show taṃ-, yaṃ- and etaṃ" | `sat` is a prefix in ipc class 23, `21_nipata.md`; ipc class 17, `13_nig_6.md`, teaches `ṃ` > `d` before a vowel; owner, thread 20261227_skill_maintenance |
| 2026-12-27 | all keys, POS of participles used as noun or adjective, and other POS notation | changed: plain `noun` or `adj` if DPD has that headword, otherwise `ptp (as noun)`, `pp (as noun)`, `pp (as adj)`, `prp (as adj)`; not `noun (ptp)`, `adj (pp)`. A plain `adj` that stands in a key stays, also where DPD has only the participle (`kupitā`, `suddhaṃ`): no audit rows for it. As before: `adj (as noun)`, `noun (as adj)`, `agent noun`; `noun or adj` takes DPD's reading. Replaces the decision of 2026-12-02 | BPC students meet participles only in later classes; `kamma/edits/history/20261202_01` (N10, N11); owner, thread 20261227_skill_maintenance |
| 2026-12-27 | ipc_key, `seyyathā'pi` | changed: `sandhi` with part rows; not `ind`. The BPC keys keep one row (2026-11-29, above) | DPD `seyyathāpi`: sandhi, `se + yathā + api`; owner, thread 20261227_skill_maintenance; index question 5 |
| 2026-12-27 | bpc_key, `n'eva` | changed: `ind \| neg+emph`; not `ind`, not `ind+neg` | `na` comes first, then `eva`; owner, thread 20261227_skill_maintenance; index question 6 |
| 2026-12-27 | all keys, small words | changed: `ca`, `vā`, `pana` `conj`; `eva`, `kho`, `hi` `emph` (`hi` "because; for" `conj`); `ce`, `sace` `cond`; `api` `emph` ("even, also, just"), `conj` ("but, if"), `interr` in a question; not blank, not `ind \| ind`. Includes `vā` `conj` in the BPC keys (2026-11-29) | owner, thread 20261227_skill_maintenance; index questions 7 and 8 |
| 2026-12-27 | all keys, `sakkā` "it is possible" | changed: `ind \| adv (+inf)`; not a blank grammar cell | DPD `sakkā 1`: ind, adv; owner, thread 20261227_skill_maintenance; index question 9 |
| 2026-12-27 | ipc_key, fifth column | kept: root in classes 16 to 22, construction in classes 23 to 29; not one kind for all | owner, thread 20261227_skill_maintenance; index question 15 |
| 2026-12-27 | all keys, passive and causative | changed: one style, that of the IPC keys: POS `verb`, voice after the tense in the grammar cell (`pr.pass.3rd.sg`, `pr.caus.3rd.sg`, `pr.caus.pass.3rd.sg`, `abs (caus)`, `inf (caus)`); participles `prp pass`, `prp caus`, `prp caus pass`, `ptp caus`, `pp caus`; not `verb.pass`, `verb.caus`, `prp.pass` (open audit rows 09-49, 13-48, 14-61, 15-23 until applied). Replaces `verb.pass` for `dissanti` (class 13, 2026-11-25) and the use of `verb.caus` as POS in class 14. Owner: "unified style!" | the abbreviation list has `pass` and `caus` as tags of their own; tense before voice since 2026-12-02; owner, thread 20261227_skill_maintenance |
| 2026-12-27 | all courses, `vitakka`, `vicāra` | changed: in the jhāna formula, and in `avitakka`, `avicāra`, `savitakka`, `savicāra` everywhere, "thinking" / "examining", "free from thinking" / "free from examining"; not "without thought", "discursive thought", "investigation" (open audit rows 26-29, 26-57 until applied); kept: `vitakka` as a single thing or in the plural (`vitakko`, `vitakke`, `vitakkāni`) is "thought(s)". Replaces the decision of 2026-12-26 ("use thinking and examining everywhere") | DPD `vitakka 3` "thought" quotes two key sentences (`tayo vitakke`, `vitakkāni vicāritāni`); owner, thread 20261227_skill_maintenance |
| 2026-12-27 | all keys, indeclinable used as an adverb | changed: `ind`, `adv`; the origin may follow in brackets: `adv (ger)`, `adv (acc.sg)`; not the origin alone. Exceptions: `avecca` and `avecca-` stay `ind`, `ger`; `kiṃ` ("why", "how") is `ind`, `interr` (2026-12-26). Replaces the decision of 2026-12-26, which put the origin in the grammar cell | about 570 rows of the keys have `adv`; DPD: `ind, adv`; owner, thread 20261227_skill_maintenance |
| 2026-12-27 | all keys, `evaṃ` and `atha kho` | changed: `evaṃ` "thus; so" `ind`, `adv`, not `emph`, not blank; `atha kho` one row, `ind`, `adv`, "and then", not split (`atha` alone is not "after") (open audit rows 06-34, 08-48, 21-45, 21-46, 22-50, 22-51, 23-81, 24-53, 25-31, 25-52, 25-53 until applied) | was decided for single classes on 2026-11-25 and 2026-11-29; owner, thread 20261227_skill_maintenance |
| 2026-12-27 | all keys, numerals | changed: `card`; not `adj`. `eka` is `adj` only in the senses "a certain", "alone", "same" (open audit rows 19-16, 23-82, 25-54, 26-28, 28-24 until applied) | DPD `eka 1` `card`, `eka 2` to `5` `adj`; was decided for single words on 2026-11-25; owner, thread 20261227_skill_maintenance |
| 2026-12-27 | all courses, `ottappa` and `ottappiya` | changed: "shame in wrongdoing", everywhere; not "remorse", not "fear of wrongdoing". With `hirī` as a separate word: `hirī` "conscience". In the pair `hirottappa`: "conscience and concern" (Many classes, 2026-12-03). Owner: "we need to keep in line as we translate ottappa in decisions" | DPD has the same meaning for both words; `ottappa` first decided on 2026-11-13 (bpc-audit, commit 4c19c276); owner, thread 20261227_skill_maintenance |
| 2026-12-27 | all keys, `ubho` | changed: `pl` (`masc.acc.pl`, `nt.acc.pl`); not `dual`. Replaces `masc.acc.dual` in bpc_key class 15 (2026-11-29) (open audit rows 15-24, 28-28 until applied) | DPD `ubho`: nom and acc pl; `dual` is not in the abbreviation list; owner, thread 20261227_skill_maintenance |
| 2026-12-27 | `yāvadeva`: bpc_key class 7, ipc_key | changed: one word `yāvadeva` in the BPC keys; `yāva'd'eva`, as a sandhi, in the IPC keys (open audit row 24-52 until applied) | one word is easier for beginners; the IPC keys mark every sandhi (`kamma/edits/common.md`), and DPD has it as a sandhi. For BPC first decided on 2026-11-29; owner, thread 20261227_skill_maintenance |
| 2026-12-27 | all keys, translation of a sentence that is split over several tables | kept: each line starts with a capital, also in the middle of a sentence; no audit rows for it | a habit of the layout, about 200 places; owner, thread 20261227_skill_maintenance |
| 2026-12-27 | all keys, apostrophe inside a compound | changed: it marks every sandhi, also a consonant sandhi (`analaṅ'katā`, `atthaṅ'gamā`, `pāraṅ'gatassa`, `bhottu'kamyatā` keep it); only set terms go without; `uttar'āsaṅga` and `lok'uttara` are not set terms (open audit rows 06-36, 07-38, 08-50, 09-51, 10-52, 11-52, 14-62, 15-26, 18-39, 19-42, 20-45, 21-47, 22-53, 23-85, 25-57, 26-62, 28-52, 29-54 until applied) | owner: "cons sandhi also sandhi - `'` indicate sandhi"; rule in `kamma/edits/common.md` → Apostrophe inside a compound; owner, thread 20261227_skill_maintenance |
| 2026-12-27 | all courses, glossary for words with several glosses (`vyākaraṇa`, `senāsana`, `ruppati` and others) | refused: no glossary, no single gloss per word | the glosses differ by context and are all in DPD; owner, thread 20261227_skill_maintenance |
| 2026-12-28 | pali-class pages, bold Pāḷi lines | changed: a Pāḷi chant line is plain; bold marks the translation. Kept: titles in bold (`**Khandha-Parittaṃ**`) | one form on all pages; owner, thread 20261228_shared_audit_skill (study-tools); index question 1 |
| 2026-12-28 | all courses and the pali-class pages, quotation marks and apostrophes | changed: straight everywhere, in Pāḷi and English: `"…"`, `'…'` only inside another quotation, apostrophe `'`; no curly marks. By script in each repo, no audit rows for single places. Owner: "i prefer course and here have the same style - no curly marks" | the IPC and BPC keys have no curly marks; other pages of both repos still do; owner, thread 20261228_shared_audit_skill (study-tools); index question 2 |
| 2026-12-28 | pali-class pages, exclamations | changed: `handa`, `namo` `ind`, `excl`; `vata`, `addhā` by the gloss: "indeed", "certainly" `emph`, "oh!", "for sure!" `excl`; not blank | DPD `handa`, `namo`, `vata 1.1`, `vata 1.2`, `addhā 1`, `addhā 2`; owner, thread 20261228_shared_audit_skill (study-tools); index question 3 |
| 2026-12-28 | pali-class pages, prepositions | changed: `saha`, `saddhiṃ`, `pāram-` `ind`, `prep`; `yāva` `prep` where it governs a case, otherwise `adv`; not blank | DPD `saha 1.2`, `saddhiṃ`, `pāraṃ`; DPD has `yāva` only as `adv`, the IPC keys have both; owner, thread 20261228_shared_audit_skill (study-tools); index question 4 |
| 2026-12-28 | pali-class pages, fused words without an apostrophe | changed: `sandhi` with an apostrophe and part rows where DPD has the word as sandhi: `yad'idaṃ`, `kiñ'c'āpi`, `c'āpi`, `seyyath'īdaṃ`; also `y'eva`, with the one part row `-eva` and no row for the inserted `y`; not `ind`, not `adv` | `kamma/edits/common.md` → Sandhi apostrophes; DPD; inserted consonants: 2026-12-25 (above); owner, thread 20261228_shared_audit_skill (study-tools); index question 5 |
| 2026-12-28 | pali-class material, hyphen notation of the parts | changed: by script, only in `docs/6-pali-class/` and the Pātimokkha TSV; no explaining footnote; `- - ` is depth 2, `- - - ` depth 3; also `\>` rows, and the last part that has no mark after `x-` rows; doubtful groups go to the owner as one list | method: `kamma/archive/drafts/sandhi-comp-parts-marking.md` in study-tools; owner, thread 20261228_shared_audit_skill (study-tools); index question 6 |
| 2026-12-28 | Pātimokkha TSV, part rows and Anki | changed: the TSV gets the hyphens; `pat_for_anki.py` (dpd-db) turns them back into `- word`, so the Anki notes and their review history stay the same (one exception: `theyya- 2`, 2026-12-31, section patimokkha); this change comes before the conversion. `- paripucchāmi`, `- paṭidesemi` become `paripucchāmi-`, `paṭidesemi-` | the `pali` cell is the key of the Anki note; the two words are the first part of a sandhi with `iti`, which has no row; owner, thread 20261228_shared_audit_skill (study-tools); index question 7 |
| 2026-12-28 | pali-class pages, header of the word tables, Pāli / Pāḷi | changed: `Pāḷi`; not `Pāli`. By script with the other notation, no audit rows for single places | "Pāḷi everywhere" (2026-11-13, above) also holds for the table headers; owner, thread 20261228_shared_audit_skill (study-tools); index question 8 |
| 2026-12-29 | ipc_key classes 16, 22, 23, compound type of `viharitukāmo`, `sotukāmo`, `kattukāmo` | changed: `tuṃpaccaya tappurisa > bahubbīhi`; not `tuṃpaccaya tappurisa` | DPD; audit row 16-17 |
| 2026-12-30 | ipc_key classes 23 to 29, syntax marking of the sentences | changed: the marking follows the colours of the source `sources/IPC_Key_to_Exercises.docx`, except where a row of 2026-12-30 (syntax marking) in this table or in classes 23 to 29 says otherwise; absolutives and participles of necessity are predicate; the line-by-line copies in class 29 stay unmarked | the source key showed the answer with colours, lost in the move to Markdown; the source does not colour the copies; owner, thread 20261222_key_syntax_underline |
| 2026-12-30 | ipc_key classes 23 to 29, syntax marking, what counts as object | changed: accusatives, datives with their verb (`gilānassa dānaṃ deti`, `na tassa hoti`) and cases the verb governs (`ramāma vane`, `ottappati kāyaduccaritena`); not possessive genitives, not the genitive absolute, not place or time | the lesson page of class 24, `3_caus.md`, teaches indirect objects; owner, thread 20261222_key_syntax_underline |
| 2026-12-30 | ipc_key classes 23 to 29, syntax marking, particles | changed: particles (`ca`, `vā`, `na`, `pana`, `nu`, `ve`, `mā`, `nāma`, `eva`, `'pi`, `'ti`) are never marked, also where the source colours them inside a phrase; `n'atthi` marks only `atthi`. A negative written as one word (`nappaṭikkosiṃsu`, `nacchādesi`) is marked whole. Owner: "do not keep particles" | not recorded; owner, thread 20261222_key_syntax_underline |
| 2026-12-31 | pali-class pages, a word with only some of its parts listed (`mahāsobbhe`, `musāvādā`, `adinnādānā`) | changed: the hyphen shows the place of the part in the whole word: `-sobbhe`, `musā-`, `-dinna-`. Kept: lists of first parts only (`cakkhu-`, `rūpa-`) | a missing part is not an error, and the side of the hyphen is not a mistake; owner, thread 20261229_notation_conversion (study-tools) |
| 2026-12-31 | pali-class pages, `evaṃ me` | changed: `evaṃ`, `me` without hyphens; not `evaṃ-`, `me` | the text has two separate words, not a sandhi; owner, thread 20261229_notation_conversion (study-tools) |
| 2026-12-31 | pali-class pages, single opening mark before a Pāḷi quotation (`'idaṃ dukkhan'ti`) | kept: `'`; not `"`. English text: the outer marks are `"…"`. Owner: "agree with 1" | old text stays (2026-12-27, opening quotation mark), and `"idaṃ dukkhan'ti` would have marks that do not match; owner, thread 20261231_old_page_leftovers (study-tools) |

## Class 1

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-13 | bpc class 1, `index.md`, course structure | changed: "Class meeting once per two weeks". Owner: "once per two week" | not recorded; bpc-audit, commit 4c19c276 |

## Class 2

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-13 | bpc class 2, `3_decl_nouns.md`, definition of the dative | changed: "Refers to the person or thing to which something is given or directed."; not "to an object …" | not recorded; bpc-audit, commit 2db4e9c1 |
| 2026-11-13 | bpc class 2, `3_decl_nouns.md`, frequency table | changed: the rows name the stem ending (`-a`), not `-aṃ`; heading "Number of nouns in DPD", not "Frequency of appearance in Tipiṭaka" | not recorded; bpc-audit, commit 2db4e9c1 |
| 2026-11-13 | bpc class 2, `2_alphabet.md`, `ñāṇa` | changed: "understanding"; not "wisdom", not "knowledge". Only this alphabet example: "knowledge" stays in the keys and in the IPC lessons | DPD `ñāṇa`: "knowing; understanding; insight"; bpc-audit, commit 2db4e9c1 |
| 2026-11-13 | bpc class 2, `2_alphabet.md`, `diṣṭa` | kept: `diṣṭa` with its real meaning | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 2, `3_decl_nouns.md`, "The lay devotee …" | changed: "goes"; not "walks" | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-15 | bpc class 2, `2_alphabet.md`, `avadhyai` | changed: glossed as a root, "(to disregard)"; not "(disregards)", not `avadhyāyati` | not recorded; bpc-audit, commit f15ba363 |
| 2026-11-15 | bpc class 2, `2_alphabet.md`, captions such as `**8 Vowels (sara) …**` | kept: bold paragraphs as captions; H2 headings refused | not recorded; bpc-audit, removed in commit f15ba363 |
| 2026-11-29 | bpc_key class 2, `kira` | changed: "it is said; reportedly"; not "indeed, truly" | DPD `kira` 2; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key class 2, `jarā`, `domanassa`, `upāyāsā` | changed: "old age", "displeasure", "afflictions"; one rendering per word within an item | not recorded; bpc-key-audit, commit 112f36e6; `domanassa` agrees with Many classes |
| 2026-11-29 | bpc_key + bpc_ex class 2, `iti'pi` | changed: one spelling `iti'pi`; not `itipi` | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key + bpc_ex class 2, sentence `aparena samayena …` | changed: `aparena samayena ābādhā` (`ābādhā` 2 in DPD); not `… buddho` | not recorded; bpc-key-audit, commit 112f36e6 |

## Class 3

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-13 | bpc class 3, `8_root_5.md` | kept: no `√kī + nā > kiṇā` example added | not recorded; bpc-audit, removed in commit 2db4e9c1 |
| 2026-11-13 | bpc class 3, `10_root_8.md`, `√cit (think, intend)` | kept: `√cit`; `√cint` refused | not recorded; bpc-audit, removed in commit 2db4e9c1 |
| 2026-11-13 | bpc class 3, `10_root_8.md`, `√mant` | kept: "(counsel, invite)"; "counsel, advise" refused | not recorded; bpc-audit, removed in commit 2db4e9c1 |
| 2026-11-13 | bpc class 3, `5_roots.md`, `√car` | kept: two entries, `√car (move, walk)` and `√car (act, behave)`; one merged entry refused | not recorded; bpc-audit, removed in commit 2db4e9c1 |
| 2026-11-13 | bpc class 3, `5_roots.md`, strengthening of the root vowel | changed: one notation with `*` (`e \> c**o**re` with `*`) in all places | not recorded; bpc-audit, commit 2db4e9c1 |
| 2026-11-13 | bpc class 3, `7_root_4.md`, `√sak` | changed: root and example removed from this group; not to be restored | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 3, `13_tricky_base.md`, `nisīdati` | changed: `ni + √sad + a`; not without `ni` | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 3, `13_tricky_base.md`, `sayati` | changed: "(strengthening)"; not "(vuddhi)" | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 3, `12_help_with_ex.md`, genitive before its noun | changed: "usually"; not "always" | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-15 | bpc class 3, `2_conjug.md`, conjugation overview table | changed: split into two tables, existing numbering kept | not recorded; bpc-audit, commit f15ba363 |
| 2026-11-15 | bpc class 3, `10_root_8.md`, heading of the conjugation table | changed: `-ayati pr`, pronouns in both tables; not `-ati pr` | not recorded; bpc-audit, commit f15ba363 |
| 2026-11-15 | bpc class 3, `3_preset.md`, table header | changed: `\| \| Singular \| \| Plural \| \|`; one layout | not recorded; bpc-audit, commit f15ba363 |
| 2026-11-29 | bpc_key + bpc_ex class 3, "You see that offence." and the example `passasi taṃ āpattiṃ` | changed: both removed; not to be restored | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key + bpc_ex class 3, `parikkhāraṃ paṭisevati` | changed: 3rd person; not `paṭisevāmi` | not recorded; bpc-key-audit, commit 112f36e6 |

## Class 4

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-13 | bpc class 4, `4_vuddhi.md`, example of guṇa + `a` | changed: `√nī 1 a (lead) > naya > nayati`; not `√bhī … bhayati` | DPD has no `bhayati`; bpc-audit, commit 2db4e9c1 |
| 2026-11-13 | bpc class 4, `4_vuddhi.md`, names of the three grades | changed: `*weak* \| *strong* \| *long*` in the tables | not recorded; bpc-audit, commit 2db4e9c1 |
| 2026-11-13 | bpc class 4, `11_root_as.md`, note `Root: √as (be)` … `Construction: a + √as + i > āsi` | kept: the construction note stays on the √as page only | not recorded; bpc-audit, removed in commit 2db4e9c1 |
| 2026-11-13 | bpc class 4, `5_root_2.md`, `bhuñjati` | changed: `bhuñja + ti`; not `bhunja` | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 4, `10_aor.md`, 1st plural aorist | changed: `-imha` and `-imhā` both given everywhere | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-15 | bpc class 4, `9_masc_i.md` and the other declension tables | changed: a `Singular` / `Plural` header row is added everywhere | not recorded; bpc-audit, commit f15ba363 |
| 2026-11-25 | bpc_key class 4, `tilā` and the `ime` before it | changed: `nt.nom.pl`; not `masc.nom.pl` | DPD `tila` nt.; `ime` is also neuter plural (DPD `ima`); `ime` added on 2026-12-27; bpc-key-audit, commit d35b4299 |
| 2026-11-26 | bpc_key class 4, `chinda` | kept: "cross (lit. cut)"; "cut" refused | not recorded; owner-approved verdict, archive thread 20261126_dpd_example_match; bpc-key-audit, commit ffa1b5a0 |
| 2026-11-29 | bpc_key + bpc_ex class 4, sentence `saccaṃ bhavantaṃ gotamaṃ apucchimha` | changed: no `mayaṃ` in the key | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key + bpc_ex class 4, `ime taṇḍulā` | changed: `taṇḍulā (honti)` in sentence and table of both files | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key class 4, `vāṇijo` and `pessako` | changed: `vāṇijo` "merchant"; `pessako` stays "messenger", not "servant" | not recorded; bpc-key-audit, commit 112f36e6 |

## Class 5

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-12 | bpc class 5, `5_trans.md`, `√pis (send)` | kept: `√pis (send)` | not recorded; bpc-audit, removed in commit e1429fbc |
| 2026-11-12 | bpc class 5, `6_say_no.md`, `mā pamādā attha` as an example of mā + imperative | kept: the example and its split; replacing it refused (also old bpc key row 5.1) | not recorded; bpc-audit, removed in commit e1429fbc |
| 2026-11-13 | bpc class 5, `2_pers_pron.md`, bold `me`, `no`, `te`, `vo` | kept: no line added that explains the bold | not recorded; bpc-audit, removed in commit 2db4e9c1 |
| 2026-11-13 | bpc class 5, `2_pers_pron.md`, `me` / `te` in the accusative singular | kept: `me` and `te` are valid accusative forms; shown consistently | not recorded; beside the other row of 2026-11-13; bpc-audit, commit 2db4e9c1 |
| 2026-11-13 | bpc class 5, `2_pers_pron.md`, two declension tables | changed: same layout in both, bold, no `8. Vocative` | not recorded; bpc-audit, commit 2db4e9c1 |
| 2026-11-13 | bpc class 5, `6_say_no.md`, `so naro …` | changed: `so naro hoti` / `so naro na hoti`, footnote removed; not `so naro atthi` | not recorded; bpc-audit, commit 2db4e9c1 |
| 2026-11-13 | bpc class 5, `4_masc_ii.md`, agent nouns in `-ī` | changed: "possessive nouns" | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc classes 5 and 8, vocative singular (`pakkhī`, `kumārī`) | kept: short and long forms everywhere | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-15 | bpc class 5, `5_trans.md`, `bhikkhu paṭhaviṃ na khaṇati` | changed: `paṭhaviṃ`; no capital at the start of the Pāḷi sentence | not recorded; bpc-audit, commit f15ba363 |
| 2026-11-29 | bpc_key + bpc_ex class 5, `viññāṇaṃ na tumhākaṃ, taṃ pajahatha.` | changed: this wording in all places | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-12-26 | bpc_key class 5, `dhammo ca vinayo ca` (DN16) | kept: "the Doctrine and Discipline"; not "teaching and discipline" | two separate words, glossed "the Doctrine" and "the Discipline" in their rows; owner, check of decisions.md |

## Class 6

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-12 | bpc class 6, `2_masc_u.md`, `√dhar + tar > dhātar` | kept: `√dhar`; replacing the row refused | not recorded; bpc-audit, removed in commit e1429fbc |
| 2026-11-13 | bpc class 6, `2_masc_u.md`, `satthar` | changed: `√sās + tar > satthar`; not `√sās > sass + tar` | DPD; bpc-audit, commit 2db4e9c1 |
| 2026-11-13 | bpc class 6, `2_masc_u.md`, names of the two classes | changed: `-u / -ar (1)` and `-u / -ar (2)`; not `tu1` / `tu2` | not recorded; bpc-audit, commit 2db4e9c1 |
| 2026-11-13 | bpc class 6, `4_subst.md`, title | changed: "Possessives (atthyattha)"; not "Substantives (guṇanāma)". Asked for a better name, since they can be nouns and adjectives, depending on the context | see the footnote on the page; bpc-audit, commit 2db4e9c1 |
| 2026-11-13 | bpc class 6, `2_masc_u.md`, comparison table of `bhātar` | changed: the values of the standalone table | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 6, `5_and_or.md`, `ajā eḷakā` | changed: "goats and sheep" (`ajā` goats, `eḷakā` sheep); not the reverse | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 6, `4_subst.md`, `cakkhumanto rūpāni dakkhanti` | changed: "will see" | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-25 | bpc_key class 6, `mānaṃ` | changed: `masc.acc.sg` "pride; conceit"; not `nt.acc.sg` | DPD `māna` 1.1; bpc-key-audit, commit d35b4299 |
| 2026-11-26 | bpc_key class 6, `paricara` | kept: "you must minister; enjoy"; "attend on; serve" refused | not recorded; owner-approved verdict, archive thread 20261126_dpd_example_match; bpc-key-audit, commit ffa1b5a0 |
| 2026-11-29 | bpc_key class 6, `sukhit'attā` | changed: one form `sukhit'attā` | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key class 6, footnote on `mātāpitu upaṭṭhānaṃ, puttassa ca dārassa saṅgaho` | changed: `(simpl)` with the footnote "Originally puttadārassa saṅgaho"; the compound is not restored in the sentence | not recorded; bpc-key-audit, commit 112f36e6 |

## Class 7

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-12 | bpc class 7, `3_opt.md`, wish: "he wants to go" | kept: "he **wants to** go"; "may he go" refused | not recorded; bpc-audit, removed in commit e1429fbc |
| 2026-11-13 | bpc class 7, `3_opt.md`, `āhareyyāmi` | changed: "I could bring" (`āharati` "bring"); not "I could eat" | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-26 | bpc_key class 7, `rājāno` | kept: "king's men"; "kings [i.e. the king's men]" refused | not recorded; owner-approved verdict, archive thread 20261126_dpd_example_match; bpc-key-audit, commit ffa1b5a0 |
| 2026-11-26 | bpc_key class 7, `haneyyuṃ` | kept: "they could punish"; "they could execute" refused | not recorded; owner-approved verdict, archive thread 20261126_dpd_example_match; bpc-key-audit, commit ffa1b5a0 |
| 2026-11-26 | bpc_key class 7, `avaṅkatā` | kept: `adj` "not dishonest"; `noun` "straightness; honesty" refused | not recorded; owner-approved verdict, archive thread 20261126_dpd_example_match; bpc-key-audit, commit ffa1b5a0 |
| 2026-11-29 | bpc_key + bpc_ex class 7, `anāgatam'addhānaṃ` | changed: one spelling `anāgatam'addhānaṃ`; not `anāgatamaddhānaṃ` | not recorded; bpc-key-audit, commit 112f36e6 |

## Class 8

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-12 | bpc class 8, `2_abs_ger.md`, title and "completed or continuing action" | kept: absolutive and gerund named together before the distinction section | not recorded; bpc-audit, removed in commit e1429fbc |
| 2026-11-12 | bpc class 8, `2_abs_ger.md`, `√vad + tvā > vatvā` | kept: `√vad` | not recorded; bpc-audit, removed in commit e1429fbc |
| 2026-11-13 | bpc class 8, `3_fem.md`, `mātar` plural `mātūhi / mātarehi` | kept: both sets of forms | not recorded; bpc-audit, removed in commit 2db4e9c1 |
| 2026-11-13 | bpc class 8, `3_fem.md`, vocative `māta / mātā`, `mātā / mātaro` | kept: `mātā` in the vocative plural | not recorded; bpc-audit, removed in commit 2db4e9c1 |
| 2026-11-13 | bpc class 8, `2_abs_ger.md`, first sentence | changed: "verbal forms"; not "verbal adjectives" | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 8, `2_abs_ger.md`, `chinditvā` | changed: `chinda + itvā` | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 8, `2_abs_ger.md`, `-tya` examples | changed: `saṃ` in both; `anu + √vid` | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 8, `3_fem.md`, row `sappī / sappinī` | changed: row removed; not to be restored | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 8, `4_adv_place.md` | changed: "that is a delightful place" | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-25 | bpc_key class 8, `hotī'ti` | changed: `hotī'ti`; not `hotī"ti`. The opening quotation mark in the sentence stays as old text (Many classes, 2026-12-27, opening quotation mark). Class 15 left: there `"` closes a real quotation | not recorded; bpc-key-audit, commit d35b4299 |
| 2026-11-26 | bpc_key class 8, `uṭṭhānasaññaṃ` | kept: "wake-up time"; "the thought of getting up" refused | not recorded; owner-approved verdict, archive thread 20261126_dpd_example_match; bpc-key-audit, commit ffa1b5a0 |
| 2026-11-28 | bpc_key class 8, footnote 1 (alternative analysis `masc.instr.sg`) | changed: footnote removed; not to be restored | not recorded; bpc-key-audit, commit 2d96617d |
| 2026-11-28 | bpc_key + bpc_ex class 8, `nārisu` | changed: `nārisu`; not `nārīsu` | not recorded; bpc-key-audit, commit 2d96617d |
| 2026-11-29 | bpc_key class 8, sentence "some matter (dispute) could arise" | changed: "some matter (dispute) could arise"; `dhammo` glossed to match, not "the teaching" | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key class 8, `nikkhipeyya` | changed: "could set it aside"; not "can set aside" | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-12-27 | bpc_ex class 8, `loke` in the `dhammānupassī` sentence | changed: `noun`, `masc.loc.sg`, "in the world"; not `n`, "worlds / in the world" | as in the key; audit row 08-45 |

## Class 9

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-13 | bpc class 9, `2_nt.md`, `ādi` in the neuter word list | kept: "beginning, and so on, etc"; dropping "beginning" refused | not recorded; bpc-audit, removed in commit 2db4e9c1 |
| 2026-11-13 | bpc class 9, `3_inf.md`, table of `-ituṃ` infinitives, `√bhind` | changed: the row `bhindituṃ` removed; not to be restored | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 9, `3_inf.md`, how the infinitive is formed | changed: no "Very rarely" before the sentence | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 9, `3_inf.md`, `jegucchī` | changed: "who detests"; not "who disgusted (to)" | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 9, `4_dat_purpose.md`, the DN5 example | changed: the bold is on `dassanāya`, the dative of purpose; not on `upasaṅkamituṃ` | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 9, `3_inf.md`, two headings on verbs and words with an infinitive | changed: "often take" in both headings | not recorded; bpc-audit, commit 4c19c276 |
| 2026-11-25 | bpc_key class 9, `dassanāya` | changed: `nt.dat.sg`; not `masc.dat.sg` | DPD: the noun `dassana` is nt; bpc-key-audit, commit d35b4299 |
| 2026-11-25 | bpc_key class 9, `ajjhāvasatā` | changed: `prp`, `masc.instr.sg (+acc)`, "by one living in (a house)"; not a noun, `masc.nom.sg` | not recorded; bpc-key-audit, commit d35b4299 |
| 2026-11-29 | bpc_key class 9, `kiṃ` | changed: `pron`, `nt.nom.sg` / `nt.acc.sg` by the sentence; not `ind`, `interr` | not recorded; bpc-key-audit, commit 112f36e6; agrees with the general row in Many classes |
| 2026-11-29 | bpc_key + bpc_ex class 9, `n'ālaṃ` | changed: one spelling `n'ālaṃ`; not `nālaṃ` | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key + bpc_ex class 9, simplified sentences (TH251, VIN PAT SA 6) | kept: the simplified text, marked `(simpl)` | not recorded; bpc-key-audit, commit 112f36e6 |

## Class 10

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-13 | bpc class 10, `2_prp.md`, declension of `-anta` participles | changed: masculine "almost like bhagavant"; feminine "like kumārī", not "like nadī"; neuter vocative plural `gacchantāni` | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 10, `3_pron.md`, comparison table | changed: no `sa` and no `anena`; `yad` and `yāya` added | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 10, `3_pron.md`, `aññatara`, `kataro`, `katamo` | changed: `aññataro` "a certain, a"; `kataro` "which (of two)?"; `katamo` "which (of the many)?" | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 10, `5_emph.md`, `dissanti ca eva suyyanti ca` | changed: plural, "are seen as well as heard" | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 10, `2_prp.md`, the monkey simile | changed: "wandering in a forest, in wilderness" | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-15 | bpc class 10, `2_prp.md`, `iriyāna` | kept: the example `iriyāna` under `√īr` | not recorded; bpc-audit, removed in commit f15ba363 |
| 2026-11-15 | bpc class 10, `3_pron.md`, dative `tassā` | kept: `tassā` | not recorded; bpc-audit, removed in commit f15ba363 |
| 2026-12-27 | bpc_key class 10, `haritabbāni` | changed: gloss "they can be carried"; not "it can be carried" (decision of 2026-11-26), not "are to be carried". The translation may keep the singular | the word is `nt.nom.pl`; DPD `haritabba` "can be taken"; owner, thread 20261227_skill_maintenance |
| 2026-11-29 | bpc_key class 10, `sahatthā` | changed: `ind`, `adv`; not `ind` with a case | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-12-27 | all keys, `purato` "in front", `pacchato` "behind" | changed: `ind`, `prep`; not `adv` (`adv` was the decision of 2026-11-29 for `purato`, class 10) (open audit row 10-49 until applied) | DPD `purato 1`, `pacchato 2`; owner, thread 20261227_skill_maintenance |
| 2026-11-29 | bpc_key class 10, `anekajāti` | kept: `anekajāti saṃsāraṃ` in the sentence; a footnote gives the original compound `anekajātisaṃsāraṃ` | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key + bpc_ex class 10, `passeyyāmi` | changed: `passeyyāmi` "I could see", marked `(simpl)`; not `passeyyaṃ` | owner's wording in the audit row; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key class 10, `āpajjato` | changed: "for engaging in / or / when exhibiting"; not "for arousing" | not recorded; bpc-key-audit, commit 112f36e6 |

## Class 11

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-13 | bpc class 11, `2_pp.md`, voice of the past participle | changed: "usually passive" in meaning; active for intransitive verbs | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 11, `2_pp.md`, table of past participles, `ṭhahati`, `parisedati`, `muyhati` | changed: the three rows removed; not to be restored | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 11, `2_pp.md`, `jīrati`, `khīṇa` | changed: `jīrati`, `khīṇa`; not `jirati`, `khīna` | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 11, `2_pp.md`, `bhūta` | changed: participle "become, been" | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 11, `3_adj.md`, declension tables of `uttari`, `ātāpī`, `bahu` | changed: the forms follow the noun declension tables (`-iyaṃ`, `ātāpīni`, `vidūni`); short and long vocatives kept | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-15 | bpc class 11, `2_pp.md`, `vindati` | changed: `vindati` `√vid` `vidita`, "found"; not "to know", "known" | not recorded; bpc-audit, commit f15ba363 |
| 2026-11-15 | bpc class 11, `2_pp.md`, DN14 cloth example | kept: the shortened sentence, marked `(simpl)`; lit. "purified" cloth; not "cleaned" or "clean" | not recorded; bpc-audit, commit f15ba363 |
| 2026-11-15 | bpc class 11, `3_adj.md`, `√bal` example | changed: the row removed; not to be restored | not recorded; bpc-audit, commit f15ba363 |
| 2026-11-15 | bpc class 11, `4_abl_sep.md`, title | changed: "Ablative of View-Point" with a footnote on §133; not "Ablative of Separation" | not recorded; bpc-audit, commit f15ba363 |
| 2026-11-25 | bpc_key class 11, `Bhikkhus you should dwell …` | changed: "Monks, you should dwell …" | not recorded; bpc-key-audit, commit d35b4299 |
| 2026-11-26 | bpc_key class 11, `sallato` | kept: "as an arrow; a dagger"; "as a dart" refused | not recorded; owner-approved verdict, archive thread 20261126_dpd_example_match; bpc-key-audit, commit ffa1b5a0 |
| 2026-11-29 | bpc_key class 11, `ādittacelo` | changed: `adj`; not a noun | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key + bpc_ex class 11, `sammāsaṅkappagocar…` | kept: the exercise's spelling in the key; a footnote gives the original `sammāsaṅkappagocarā` | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key + bpc_ex class 11, `lok'āmisena paṭisaṃyuttānaṃ` | kept: the simplified wording, marked `(simpl)`, with a footnote giving `lokāmisapaṭisaṃyuttānaṃ` | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-12-27 | bpc_key class 11, `‘so loko so attā` | changed: "that is the world, that is the self"; not "that [which is] the world, that [is] the self" (decision of 2026-11-29), not "(world = self)" (open audit row 11-50 until applied) | no brackets around the copula (`kamma/edits/common.md` → Supplied words in square brackets); owner, thread 20261227_skill_maintenance |

## Class 12

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-13 | bpc class 12, `3_card.md`, `pañca kāmaguṇā`, `aṭṭhārasa` | changed: `pañca kāmaguṇā` (not `pañca-kāma-guṇāni`); `aṭṭhārasa` in the heading (not `aṭṭharasa`) | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-15 | bpc class 12, `3_card.md`, `ababa` | kept: `ababa`, 10^76 | not recorded; bpc-audit, removed in commit f15ba363 |
| 2026-11-15 | bpc class 12, `3_card.md`, sentence on the numbers DPD covers | kept: "…that have been *actually* covered by DPD so far" | not recorded; bpc-audit, removed in commit f15ba363 |
| 2026-11-26 | bpc_key class 12, `sarena` | kept: `ind \| adv`; `noun \| masc.instr.sg` refused | not recorded; owner-approved verdict, archive thread 20261126_dpd_example_match; bpc-key-audit, commit ffa1b5a0 |
| 2026-11-29 | bpc_key class 12, numerals `chattiṃsa`, `caturāsītiyā` | changed: feminine singular (`fem.nom.sg`, `fem.dat.sg`); not plural | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key class 12, `satehi` | changed: `card`, `nt.instr.pl`; not `adj`, `masc` | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key class 12, `vīsatiṃ` | changed: `vīsatiṃ` `fem.acc.sg`; not `vīsati` | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key class 12, `parābhavato` | changed: `prp`, `masc.gen.sg`, "of one who is declining"; not a noun, `masc.abl.sg` | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key + bpc_ex class 12, `yathayidaṃ` sentence | changed: the missing words restored; not left out and marked `(simpl)` | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key class 12, `samantapāsādiko` | changed: `samantapāsādiko`; not `samanta'pāsādiko` | not recorded; bpc-key-audit, commit 112f36e6 |

## Class 13

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-12 | bpc class 13, `3_pass_verb.md`, root of `bajjhati` | kept: `√badh`; `√bandh` refused | not recorded; bpc-audit, removed in commit e1429fbc |
| 2026-11-13 | bpc class 13, `3_pass_verb.md`, `uddisati` | changed: "he points out"; not "points up" | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 13, `3_pass_verb.md`, `dhīyati` | changed: "is placed" | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 13, `3_pass_verb.md`, 1st plural aorist of `dīyati` | changed: `dīyimha` and `dīyimhā` both given | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 13, `2_adv.md`, `ajjatana`, `ka` | changed: `ajjatana` "of today", not "modern"; `ka` is `pron`, not `adj` | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-15 | bpc class 13, `3_pass_verb.md`, `dīyati`, 2nd singular and 3rd plural aorist | changed: `dīyi` (2nd sg) and `dīyiṃsu` (3rd pl) added | not recorded; beside the row of 2026-11-13; bpc-audit, commit f15ba363 |
| 2026-11-26 | bpc_key class 13, `tasmiṃ` (loc abs) with `vante` | kept: `masc.loc.sg`, "when that"; `nt.loc.sg` refused | not recorded; owner-approved verdict, archive thread 20261126_dpd_example_match; bpc-key-audit, commit ffa1b5a0 |
| 2026-11-26 | bpc_key class 13, `kulāni` | kept: "householders; supporters"; "families" refused | not recorded; owner-approved verdict, archive thread 20261126_dpd_example_match; bpc-key-audit, commit ffa1b5a0 |
| 2026-11-26 | bpc_key class 13, `jayaṃ` | kept: `noun \| nt.nom.sg` "victory"; `prp \| masc.nom.sg` "the victor" refused | not recorded; owner-approved verdict, archive thread 20261126_dpd_example_match; bpc-key-audit, commit ffa1b5a0 |
| 2026-12-27 | all keys, `uddhaṃ` "above", `adho` "below" | changed: `ind`, `prep`; not `adv` (`adv` was the decision of 2026-11-29 for `uddhaṃ`, class 13); `tiriyaṃ` stays `adv` (open audit row 13-49 until applied) | DPD `uddhaṃ 1` quotes the Mettasutta sentence of class 13; DPD `adho 1`; owner, thread 20261227_skill_maintenance |
| 2026-11-29 | bpc_key class 13, `sallaviddhānaṃ` | changed: `dat.pl`, no `(gen abs)`; not `gen.pl (gen abs)` | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key + bpc_ex class 13, `taṃ ce bhikkhuṃ …` | changed: `taṃ ce bhikkhuṃ` with a `taṃ` row | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key class 13, reference of the `piyarūpaṃ sātarūpaṃ` passage | changed: DN22; not MN10 | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key + bpc_ex class 13, `chakkhattuṃ paramaṃ` | kept: the simplified wording; a footnote gives the original `chakkhattuparamaṃ` | not recorded; bpc-key-audit, commit 112f36e6 |

## Class 14

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-13 | bpc class 14, `2_caus_verb.md`, example of the causative with `*e` | changed: `√dis` … `deseti`; not `√sam` … `sāmeti` | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-13 | bpc class 14, `3_caus_pass.md`, causative passive of `√bhū` | changed: one form, `bhāviyati`; not `bhāvīyati` | owner decision recorded in the audit row; bpc-audit, commit 4c19c276 |
| 2026-11-15 | bpc class 14, `4_ptp.md`, `vyākaraṇīya` | kept: `vyākaraṇīya`, "answered" | not recorded; bpc-audit, removed in commit f15ba363 |
| 2026-11-15 | bpc class 14, `4_ptp.md`, note on the number of ptp | changed: owner's wording "…DPD has around 800 unique entries", the list in the footnote; not the count of 1000 examples | owner's words in the audit row; bpc-audit, commit f15ba363 |
| 2026-12-27 | bpc_key class 14, `abhiññā` | changed: `verb`, `ger`; not `adj`, not `abs` (`abs` was the decision of 2026-11-25) | DPD `abhiññā 3`: ger of `abhijānāti`; rule on `abs` and `ger` (Many classes, 2026-12-25); owner, thread 20261227_skill_maintenance |
| 2026-11-29 | bpc_key + bpc_ex class 14, `divasaṃ santatte` | changed: the key follows the exercise, `divasaṃ santatte`; not one compound | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key + bpc_ex class 14, `paṭikūlasaññāya paricitena` | kept: the simplified wording; a footnote gives the original `paṭikūlasaññāparicitena` | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-12-27 | bpc_key class 14, `dukkhasamudayaṃ` | changed: `noun`, `nt.nom.sg`, "origin of suffering", with a footnote on the gender; translation "this noble truth, the origin of suffering, should be abandoned", no `[of]`; not `adj` (decision of 2026-11-29) (open audit row 14-31 until applied) | DPD has only the masculine noun; two nouns side by side, no genitive in the Pāli; owner, thread 20261227_skill_maintenance |
| 2026-11-29 | bpc_key class 14, `āvuso` to several monks | changed: `voc.pl`, "friends"; not `voc.sg`, "friend" | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key + bpc_ex class 14, `es'ev'anto paṭigh'ānusayānaṃ` passage | changed: `…` marks the left-out text | not recorded; bpc-key-audit, commit 112f36e6 |
| 2026-12-27 | bpc class 14 key, class 15 key and exercise, sentences with the parts in round brackets `(x + y)` | kept: as they are; not removed from class 15, not added to the class 14 exercise | owner, thread 20261227_skill_maintenance; index question 11 |

## Class 15

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-25 | bpc_key class 15, `yathābhūtaṃ` | changed: `ind`, `adv`; not `adj` | not recorded; bpc-key-audit, commit d35b4299 |
| 2026-11-29 | bpc_key class 15, `yathādhammaṃ` | changed: `ind`, `adv`, one row; the compound is not split | owner's words in the audit row; bpc-key-audit, commit 112f36e6 |
| 2026-11-29 | bpc_key class 15, "Everything does not exist" | changed: "'Nothing exists': this is the second extreme." | not recorded; bpc-key-audit, commit 112f36e6 |

## Class 16

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-25 | ipc_key class 16, rows `-anusaya` (`taṇh'ānusaye`, `rāgānusayānaṃ`, `paṭighānusayānaṃ`, `diṭṭhānusayānaṃ`) | changed: `catutthī tappurisa` for every `X-anusaya` row; not mixed types | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 16, `brahmacariyaṃ`, `brahmacariyassa-` | changed: type `kammadhāraya`; not empty | DPD `brahma + cariya`; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 16, `āvuso` in `na c'āhaṃ, āvuso` | changed: `ind \| voc.sg` "friend"; not `noun \| masc.voc.pl` "friends" | DPD; ipc-key-audit, commit b4df24ea |
| 2026-12-02 | ipc class 16, `4_vowel_2.md`, Kaccāyana (13, 15) | kept: `vā paro asarūpo`; not `asarūpā` | CST Kaccāyana has both readings (audit row; text unchanged, not the owner's word); ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc class 16, `7_vowel_5.md`, `ā + ī > e` table, `mahesī` | changed: glosses added; `mahā` + `īsī` > `mahesī` "chief queen"; not `mahā` + `isi` (sage) | DPD `mahesī` 1.1; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc class 16, `10_vowel_8.md`, `ca mavajānāti`, `kālass'eva vuṭṭhahanto` | kept: a space between the two words, inserted consonant on the second; not joined | CST keeps the space in `pare ca mavajānāti` (audit row; text unchanged, not the owner's word); `kālass'eva vuṭṭhahanto` not confirmed in CST; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc_key class 16, `vutti + assa` | changed: `vutyassa`; not `vuttassa` | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 16, `sambhavesīnaṃ` | kept: `masc.gen.pl`, gloss "of those seeking birth"; not `masc.dat.pl` | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-26 | ipc class 16, `11_vowel_9.md`, closing line | changed: `sara-sandhi-niṭṭhito`; not `-niṭṭhitaṃ` or `sara-sandhi-vidhānaṃ niṭṭhitaṃ`. No recap added. Owner: "sara-sandhi-niṭṭhito better" | word play on the line that ends sections in the Nikāyas; `sandhi` is masculine and `niṭṭhita` agrees with its noun; owner, check of decisions.md |
| 2026-12-26 | ipc class 16, `12_vowel_ref_table.md`, `yena midhekacco` | kept: two words; not `yenamidhekacco`. Owner: "keep 2 words for emphases" | students see it so in the Pāli readers; CST mūla has two words 112 times, joined 2; owner, check of decisions.md |
| 2026-12-29 | ipc class 16, `1_sandhi.md`, English examples, `Mayday` | refused: no `Mayday` (French *m'aidez*) example; the list stays as it is | enough examples on the page; owner's note of 2025-07-26, rejected by the owner |
| 2026-12-29 | ipc_key + ipc_ex class 16, sandhi table, `migīva` | changed: `migī + iva`; not `miga + iva` | `a + i` gives no `ī` in the lesson; pattern `kikī + iva`; DPD `migī`; audit row 16-06 |
| 2026-12-29 | ipc_key class 16, translation of `āvi c'eva raho ca` | refused: "both openly and privately"; "openly and even privately" stands | DPD `āvi ceva raho ca` "openly and even in private"; audit row 16-08, refused |
| 2026-12-29 | ipc_key class 16, compound type of `tāl'āvatthukato` | changed: `kammadhāraya`; not `kammadhāraya > bahubbīhi` | DPD `tālāvatthukata`; audit row 16-12 |
| 2026-12-29 | ipc_key class 16, part `taṃ-` of `ta'y'idaṃ` | changed: `taṃ-` `pron`, `nt.nom.sg`; not `ta-` `nt`; footnote `ta + [y] + idaṃ` stays | a sandhi part keeps its declined form (decision of 2026-12-27); audit row 16-13 |
| 2026-12-29 | ipc_key class 16, `jīviten'ūpapannaṃ` and its translation | changed: "having a way of life", "by way of life", "[because of] having a [certain] way of life"; not "having lifestyle", "by lifestyle" | "having lifestyle" is not English; DPD `jīvita` "way of life"; audit row 16-14 |
| 2026-12-29 | ipc_key class 16, `-api` glossed "even if" | changed: `emph`; not `conj`, not blank | it stresses the word it follows; general row on small words (2026-12-27); audit row 16-43 |
| 2026-12-29 | ipc_key class 16, `maraṇadhammo'mhi` | changed: a row `maraṇadhammo-` `adj` "of the nature to die" (`kammadhāraya > bahubbīhi`), parts `maraṇa--`, `--dhammo`, then `-amhi`; not parts level with `-amhi` | DPD `maraṇadhamma`; audit row 16-19 |
| 2026-12-29 | ipc_key class 16, parts of `aṅgam'aṅgāni` | changed: `aṅga- [ca]` `nt` "limb [and]", `-aṅgāni [ca]`; not without `[ca]`. Owner: "DPD use ca there" | DPD `aṅgamaṅgāni`: `dvanda`, `aṅga ca aṅga ca`; audit row 16-32 |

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
| 2026-11-25 | ipc class 17, `2_cons.md` + page titles, the term for doubling | changed: Reduplication; not "Re-duplication" | not recorded; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc_key class 17, `yāva-` in `yāvañ'c'idaṃ` | changed: `ind \| adv` "as far as"; not adj "as many as" | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, `paccayā` construction | changed: `paccaya`; not `paccayā` | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, `mahabbhayaṃ` | changed: `mahā + bhayaṃ`; not `mahanta + bhayaṃ` | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, `sabba-` | changed: pron in both places; not another POS | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, `alobho` | changed: "non-greed"; not "not greed" | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, `ten'añjaliṃ` | changed: "there palms placed together" (plural) | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, `āvuso` | changed: `voc.sg` "friend"; not `voc.pl` | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, item with `maṅgalam'uttaman'ti`, translation | changed: "this is the highest blessing for them." | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 17, `sāla` | changed: "sāl tree"; not "sal tree" | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-26 | ipc_key class 17, `abyāpajjhena` | changed: adj "free from ill-will"; not noun "good heartedness; benevolence" | DPD `abyāpajjha` 2.2; ipc-key-audit, commit ffa1b5a0 |
| 2026-12-02 | ipc class 17, `1_alphabet_analys.md`, 8 letters after the vaggas | changed: "Ungrouped (avagga)"; not "Semi-Vowels (antaṭṭha)" | `antaṭṭha` is not a DPD headword; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc class 17, `3_cons_1.md`, `paṭippharati` | kept: `pati` in the first column; not `paṭi` | DPD: pati + phara + ti; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc_key class 17, `tathā tathā` | changed: one `idiom` row "in that manner; just like that" | as `tato tato`; history 20261202_01 (B17) |
| 2026-12-27 | ipc_key class 17, last part `rūpa` "kind; type" | changed: in `tathārūpaṃ` (nt) `-rūpaṃ`, `noun`, `nt.acc.sg`; in `evarūpaṃ` (fem) `-rūpa`, `noun`, no grammar tag. Corrects the row of 2026-12-02, which had `nt.acc.sg` in both | DPD; `kamma/edits/common.md` → Form of the parts; owner, thread 20261227_skill_maintenance |
| 2026-12-02 | ipc_key class 17, `m'ānubyañjanaggāhī` | changed: `sandhi` row with compound rows below | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 17, translation "fathom-long body" (`byāmamatte`) | changed: "I also declare, friend, the world, the source of the world, the end of the world, and the path of practice leading to the end of the world, in this very fathom-long body with its perception and mind." | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 17, `idappaccayā` | kept: `ind` (a compound); not a `sandhi` row | compound, not sandhi (note in the audit row); ipc-key-audit, commit 5f18c375 |
| 2026-12-25 | ipc_key class 17, `ev'āhaṃ` | changed: `evaṃ- \| ind \| adv` "so; thus", sandhi gloss "so I; thus I"; not `eva- \| emph` | DPD `evāhaṃ` = evaṃ + ahaṃ; audit row 17-09 |
| 2026-12-27 | ipc_key class 17, `abyāpajjhena`, part rows | changed: one row, no `na-` and `-byāpajjhena` rows, no compound type; root `√pad 3 ya`, not `√bādh`. Replaces the split kept on 2026-12-25 | word with `na` (`kamma/edits/common.md`); root: DPD `abyāpajjha 2.2`; beside the row of 2026-11-26 (gloss); audit row 17-21; owner, thread 20261227_skill_maintenance |
| 2026-12-25 | ipc_key class 17, `phalam'icchaṃ'va` | changed: `-iva` "like; as", "Like a monkey wishing for fruit in a forest grove."; not `-eva` "only" | the lesson page lists it under `iva`; audit row 17-24 |
| 2026-12-26 | ipc_key class 17, `lok'āmis'ādhimutto` | changed: two levels, `lokāmise-` (`chaṭṭhī tappurisa`) with `lokassa--`, `--āmise`; not three equal parts | DPD `lokāmisa 1`; audit row 17-08 |
| 2026-12-26 | ipc_key class 17, `etādisāni` | changed: `etaṃ- \| nt.acc.sg`, `-disāni` "like"; not `eta-`, `-ādisāni`; type `alutta` kept | DPD `etādisa` = etaṃ + disa; audit row 17-13 |
| 2026-12-26 | ipc_key class 17, first parts of `nimittaggāhī`, `mahaggatena`, `bhojaputto` | changed: `nimittaṃ- \| nt.acc.sg`, `mahantaṃ- \| nt.acc.sg`, `bhojānaṃ- \| masc.gen.pl`; not bare stems, not `bhojassa` | tappurisa parts are declined; DPD compound types; audit row 17-14 |
| 2026-12-26 | ipc_key class 17, `ariyasāvako`, `jarādhammo`, `kusalamūlaṃ` | changed: compound type and part rows added (`chaṭṭhī tappurisa`; `kammadhāraya > bahubbīhi`; `chaṭṭhī tappurisa`) | DPD types; audit row 17-16 |
| 2026-12-26 | ipc_key class 17, `sālarājamūle` | changed: two levels, `sālarañño-` (`chaṭṭhī tappurisa`) with `sālānaṃ--`, `--rañño`; not three equal parts, not `sālarājassa` | DPD `sālarājamūla` = sālarañño + mūla; audit row 17-19 |
| 2026-12-26 | ipc_key class 17, `lokasamudayañ'ca`, `lokanirodhañ'ca`, `lokanirodhagāminiñ'ca` | changed: a row with type for the compound inside the sandhi, its parts one level deeper; not parts level with `-ca` | DPD compound types; audit row 17-25 |
| 2026-12-27 | ipc class 17, `8_nig_1.md`, `ṃ` before dental `th` | changed: `āyasmantaṃ theraṃ` "the venerable elder"; not `catutthasmiṃ ṭhāne`, not `catutthasmiṃ thane`. Owner: "I dont want have anything funny and spend time on explaining context" | SN41.2; a plain example that needs no context; audit row 17-34 |
| 2026-12-27 | ipc class 17 lesson pages, second rule of a Kaccāyana citation | changed: both numbers, `(29, 42)`, `(26, 38)`, `(28, 40)`, `(15, 17)`; not one number | the citation style `(n, n)` of 2026-12-03; audit row 17-31 |
| 2026-12-27 | ipc class 17, `13_nig_6.md`, `yaññadeva` in the `ṃ` > `d` table; Anki card `m_sandhi` 47271 | changed: `yaṃ yaṃ` + `eva`; not `yaṃ yad` + `eva` | the table must show the change from `ṃ`; audit row 17-38 |
| 2026-12-27 | ipc class 17, `17_nig_10.md`, rule of ṃ insertion, example `ekamāsīna` | changed: "according to **Possibility #2** or **Possibility #6**"; not #2 alone | the example `ekamāsīna` shows #6; audit row 17-39 |
| 2026-12-27 | ipc class 17, `17_nig_10.md`, gloss of `yāvañc'idha` | changed: "and as far as here"; not "and as long as" | `idha` "here" was missing; audit row 17-40 |
| 2026-12-27 | ipc_key class 17, translation "This raft, indeed" (MN22) | changed: "was extremely helpful" without brackets; not `[was]` | implied `hoti` takes no brackets; audit row 17-42 |
| 2026-12-27 | ipc_key class 17, translation "Not knowing [this]" (MN70) | changed: "Not knowing [this], I could myself say thus, …"; not `Not knowing thus`, not "[then] say" | `thus` covers `evaṃ` and belongs to the quoted words; audit row 17-44 |
| 2026-12-27 | ipc_key class 17, part `-idaṃ` of `yāvañ'c'idaṃ` | changed: `nt.nom.sg`; not `nt` alone, not `nt.acc.sg` | as most `-idaṃ` rows of the IPC keys; beside the row of 2026-11-25 on `yāva-`; audit row 17-47 |
| 2026-12-27 | ipc_key class 17, translation "Having heard the Blessed One's teaching" (AN8.53) | changed: "Having heard that teaching of the Blessed One"; not "whichever teaching", not `the Blessed One's teaching` | `yaṃ` points back to the teaching; audit row 17-50 |
| 2026-12-27 | ipc_key class 17, `manopubbaṅgamā` (DHP2) | changed: two levels, `-pubbaṅ'gamā` (`alutta dutiyā tappurisa`) with `pubbaṃ--`, `--gamā`; not three equal parts, not `-pubba(ṃ)-` | DPD `pubbaṅgama 1` = pubbaṃ + gama; audit row 17-51 |
| 2026-12-27 | ipc_key class 17, gloss of `paṭipadan'ti` (AN4.45) | changed: "path of practice, way\"" with the closing quote mark | as the other `'ti` rows; audit row 17-54 |
| 2026-12-27 | ipc_key class 17, subhagavane (MN49) | changed: "in the Subhaga Wood; lit. in the blessed wood", translation "in the Subhaga Wood"; not `in the blessed wood`; no "(a name)" note | DPD `subhagavana`: name of a wood; audit row 17-58 |
| 2026-12-27 | ipc_key class 17, translation of `abyāpajjhena` (DN13) | changed: "[and] not malicious"; not `not with malevolence` | adjective, DPD `abyāpajjha 2.2`; beside the rows of 2026-11-26 (gloss) and 2026-12-27 (part rows); audit row 17-63 |
| 2026-12-27 | ipc_key class 17, `iddhimā` (SN2.26) | kept: `adj` "with psychic powers"; not `noun` "who has psychic powers". Owner: "no, keep it as adj" | it describes the sage, as `satimā`, `balavā`; audit row 17-66, refused |
| 2026-12-27 | ipc_ex class 17, `atha ca pana` (AN10.61) | changed: one row `atha ca pana`; not three rows `atha`, `ca`, `pana` | as the key and bpc_ex class 10; audit row 17-68 |
| 2026-12-27 | ipc_key class 17, `etad'avoca`, `idam'avoca` | changed: "he said this" in both; not `this said`, not `said that; this`, not "said this" | as the other `etad'avoca` rows of the IPC keys; audit row 17-46 |
| 2026-12-29 | ipc class 17, `10_nig_3.md`, `sallekha`, ṃ + l > ll under Kaccāyana (31, 49) | changed: added that the change is not in Kaccāyana's rule itself and comes from the Padarūpasiddhi, rule 49; not the Kaccāyana citation alone | owner: "this rule is not inkaccayana but in the rupasidi under the rule mentioned"; Rūpasiddhi 49 |

## Class 18

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-25 | ipc_key class 18, first heading | changed: "Disjoin the following words"; not "Dis-join the sandhis" | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-12-02 | ipc class 18, `2_as_ya.md` + `6_as_sum.md`, `sākacchā` | kept: `saṃ + √kath + yā` under `th + y` | DPD `saṃ > sā + √kath + yā` (audit row); ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc class 18, `10_irreg_masc.md`, `tejodhātu` | changed: "fire element"; not "fire state" (lesson page). The key of class 18 keeps "fire state", beside "earth state", "liquid state" (2026-12-27) | literal meaning; DPD `tejodhātu 1` has "fiery state", `tejodhātu 2` "element of heat"; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc_key class 18, `-cetaso` in `appamāṇacetaso` | kept: `adj` "having an immeasurable mind"; not `noun` "mind" | DPD: `cetasa` is adj in compounds (text unchanged; not the owner's word); ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 18, `saṅghādiseso` | changed: "offence requiring communal rehabilitation"; not "offence requiring suspension" | DPD (audit row); ipc-key-audit, commit 5f18c375 |
| 2026-12-26 | ipc class 18, `10_irreg_masc.md`, `vayoanuppatto` | kept: one word, as the example of a compound in `-o`; a footnote on the missing sandhi is added | "also like this in canon": CST mūla has one word 57 times, never two; owner, check of decisions.md |

## Class 19

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-25 | ipc class 19, `4_tap.md`, `cāvetukāma` | changed: "wanting **to** make fall"; not "wanting to distract" | DPD; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc class 19, `4_tap.md`, `bhūmaṭṭha` | changed: `bhūmasmiṃ + ṭha`; not `bhūmiyaṃ + ṭha` | DPD `bhūma + ṭha`; ipc-audit, commit a70fb0af |
| 2026-12-02 | ipc class 19, `2_kamm.md`, `pa-ādi-pubba-pada` example | changed: `pa + vacana > pāvacana`; not `pa + vagga > pavagga` | `pavagga` is the letter group; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc class 19, `4_tap.md`, `hetusamuppanna` under the ablative | kept: `hetunā + samuppanna`; not `hetuto` / `hetusmā`, not moved to tatiyā | DPD: pañcamī tappurisa `hetunā + samuppanna` (text unchanged; not the owner's word); ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc class 19, `6_comp_rules.md`, `dīgharattaṃ` | kept: `dīgha + ratta + aṃ`; not `dīgha + ratti` | DPD (text unchanged; not the owner's word); ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc class 19, `1_comp.md`, `pātimokkhasaṃvarasaṃvuta` | changed: both readings, "controlled by restraint of the Pātimokkha; or restrained and controlled by the Pātimokkha precepts"; not only "restrained and controlled by the precepts" | DPD; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc class 19, lesson pages, the term for the uninflected form | changed: "stem form (dictionary form)"; not "vocative / dictionary / stem form / lemma" | not recorded; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc_key class 19, `kīva dūr'ev'ime`, `dūre-` | changed: `ind \| adv`; not adj `dūrā` | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 19, analysis line of `atthaveda` (and `dhammaveda`) | changed: ablative written `atthasmā`, `dhammasmā`; not `atthā`, `dhammā` | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 19, `sīlakathāya kacchamānāya` | changed: `fem.loc.sg (loc abs)`; not `fem.gen.sg (gen abs)` | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-16 | ipc class 19, `2_kamm.md`, `sambhāvanā-pubba-pada` | changed: "(supposition before word)"; not "(origin before word)" | not recorded; `kamma/edits/history/20261216_02`, commit 9d386e45 |
| 2026-12-26 | ipc class 19, `6_comp_rules.md`, rule 5 (`go-`) | changed: example `go + maya > gomaya` removed; `gopāla`, `gavassa` stay. Owner: "we have already 2 other examples" | `-maya` words are not treated as compounds; `gomaya` stays in the class 25 suffix table; found with audit row 17-17 |
| 2026-12-26 | ipc_key class 19, `dhammavinaya` | kept: "doctrine and discipline"; the term "teaching and discipline" is only for the BPC keys | owner, check of decisions.md |

## Class 20

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-25 | ipc_key class 20, `udakorohakā` | kept: `noun`, with plural glosses ("bathers") | DPD (masc, agent); ipc-key-audit, commit b4df24ea |
| 2026-12-02 | ipc class 20, `2_bahub.md`, `sapattabhāro` | changed: example removed from the `sa-` list; not moved to `saka > sa` | not recorded; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc class 20, `1_abya.md`, list of prefixes and indeclinables, `paccūsa` | changed: removed from the list; not kept with a noun mark | DPD: `paccūsa` is a masc. noun; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc_key classes 19–20, `jhānaṃ` | changed: "stage of meditation"; not "state of deep meditative calm" | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 20, `vivekaja` | changed: "born from separation"; not "born from solitude" | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 20, `uttarimanussadhammā` (MN12 sentence) | changed: `masc.abl.sg`; not `nom.pl` or an empty case | DPD reads the sentence with `uttarimanussadhamma`; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 20, type column `abyayībhāva` | changed: no explanation in brackets (`(adverbial compound)`) | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-26 | ipc class 20, `3_mis.md`, `kāyagatāsati < kāyagata + sati` | kept: `kāyagata + sati` | DPD: kammadhāraya kāyagata + sati; owner, check of decisions.md |

## Class 21

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-25 | ipc class 21, `3_pass_refl.md`, Sanskrit example | changed: `ucyate`; not `vācyate` | not recorded; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc class 21, `3_pass_refl.md`, Sanskrit endings | changed: passive verbs must take attanopada endings; not "passive and intransitive verbs" | not recorded; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc_key class 21, `paraṃ` (another) | changed: `pron`; not `adj` | DPD `para` 1; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 21, `vippariṇāmadhammaṃ` | changed: `kammadhāraya > bahubbīhi`, member `dhamma` as `noun`; not `kammadhāraya` alone | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 21, `paramuggahītaṃ` | changed: `adj`, `pañcamī tappurisa`; not an untagged row | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 21, `n'ātimaññetha`, part `-atimaññetha` | changed: "he should despise" (the `na-` row carries the negation); not "he should not despise" | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-12-02 | ipc class 21, `7_perf.md`, opposite of `parokkhā` | changed: `paccakkha` ("before the eyes"); not `sammukhā` | not recorded; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc class 21, `6_opt.md` and `10_sum.md`, optative reflexive 1st pl | changed: `dameyyāmhe`, `nīyeyyāmhe`; not `damemase`, `nīyemase` | not recorded; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc class 21, `9_aor.md`, aorist reflexive sutta example | changed: `dhaniyo abhāsatha` (SNP2); not `bhagavantaṃ gāthāya ajjhabhāsatha` | CST has no `ajjhabhāsatha` in SN; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc_key class 21, item 3 (VIN PAT NP 10), "regain" sentence | changed: "Venerables, regain what is yours; do not let what is yours get lost."; not "Let the venerables regain what is your own …" | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 21, `vicāritāni` | changed: "examined", translation to match | not recorded; `kamma/edits/history/20261202_01` (C21, C32) |
| 2026-12-03 | ipc class 21, `10_sum.md`, heading and index link | changed: "Traditional Parassapada & Attanopada Conjugations"; not "Summary of …" | owner wording; `kamma/edits/history/20261203_01` |
| 2026-12-26 | ipc_key class 21, `kiñci` in `n'ātimaññetha katthaci naṃ kiñci` | kept: `naṃ kiñci`; not `na kañci` (CST) or `naṃ kañci`; a footnote with the other readings is added | Thai reading, and SBS follows it; owner, check of decisions.md |
| 2026-12-26 | ipc_key class 21, footnote quoting Cone on `pāva` | kept: the quotation, with its `;?`; changed: Cone's numbers as superscripts, `pa⁵` and `avati²`; not `pa5`, `avati2` | exact quotation of Cone s.v. `pāvā`, checked in the digital edition; owner, check of decisions.md |

## Class 22

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-25 | ipc class 22, `3_root_groups.md`, group 1 name | changed: `bhūvādigaṇa`; not `bhuvādigaṇa` | the DPD headword; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc class 22, `3_root_groups.md`, `√ṭhā` row | changed: `tiṭṭha`, `tiṭṭhati`; not `tiṭṭhā`, `tiṭṭhāti` | `tiṭṭhāti` is not in DPD; ipc-audit, commit a70fb0af |
| 2026-12-27 | ipc class 22, `3_root_groups.md`, `ay`, `av` and `āy`, `āv` | changed: `ay`, `av` `guṇa`; `āy`, `āv` (`bhāyati`) `vuddhi`; not `guṇa` for all four (open audit row 22-49 until applied). Extends the decision of 2026-11-25, which had only `ay` and `av` | bpc class 4, `4_vuddhi.md`; owner, thread 20261227_skill_maintenance |
| 2026-11-25 | ipc class 22, `4_irreg_base.md`, `palehiti` | changed: root `√palā`; not `√pal` | DPD: fut of `paleti`; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc_key class 22, `settha` (`dukkhaṃ vata settha`) | changed: `aor.reflx.1st.sg`, "I slept"; not `aor.2nd.pl`, "you slept" | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 22, `-cārī` in `aniketacārī` | changed: `√car 1` (move, walk); not (act, behave) | DPD `cārī` 2.1; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 22, `asaṃhiraṃ`, `asaṅkuppaṃ` | changed: `asaṅkuppaṃ` is `ptp` with `√kup`, like `asaṃhiraṃ`; not `adj` | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 22, `piṇḍapātamattaṃ` | changed: `kammadhāraya`, "mere alms food"; not `chaṭṭhī tappurisa`, "morsel of alms food" | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 22, `pārimaṃ` | changed: "furthest"; not "far shore" | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-26 | ipc_key class 22, `maññitaṃ`, second and third row | changed: `noun`; not `pp (as noun)` | owner-approved verdict; commit ffa1b5a0 |
| 2026-11-26 | ipc_key class 22, `dārā` (wives) | kept: `fem.nom.pl`; not `masc.nom.pl` | owner-approved verdict; commit ffa1b5a0 |
| 2026-11-26 | ipc_key class 22, `ajeḷakā` | kept: `masc.nom.pl`; not `nt.nom.pl` | owner-approved verdict; commit ffa1b5a0 |
| 2026-12-02 | ipc class 22, `2_cond.md`, reflexive 3rd pl | changed: `abhavissisu`; not `abhavissiṃsu` | matches the class 21 summary; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc class 22, `√pā` > `piva` | changed: listed in `4_irreg_base.md`; not among the group 1 roots in `3_root_groups.md` | not recorded; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc class 22, `4_irreg_base.md`, `paṭihaṅkhati` | changed: "will destroy; will put an end to"; not "will kill" | DPD: fut of `paṭihanati`; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc class 22, `4_irreg_base.md`, `kurute` | changed: "does (for oneself)"; not "he himself does" | not recorded; ipc-audit, commit 495ca771 |
| 2026-12-02 | ipc_key class 22, `evaṃ-` in `ev'āhaṃ` | kept: `evaṃ` with a footnote on `eva + ahaṃ`; not `eva` | owner's words override the suggestion; `kamma/edits/history/20261202_01` (A11); agrees with the general row in Many classes |
| 2026-12-02 | ipc_key class 22, `sakhā` (`ñātimittā sakhā ca me`) | changed: `masc.nom.sg`, "companion"; not `masc.nom.pl` | DPD `sakha`; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 22, `sabbaṃ` | kept: `pron`, "all", with a footnote for the indeclinable reading; not `pron or ind` in the cell | not recorded; `kamma/edits/history/20261202_01` (B78) |
| 2026-12-02 | ipc_key class 22, `mā ahesun'ti` | changed: `sandhi` with sub-rows, `mā ahesuṃ` as `idiom`; not one `verb` row | not recorded; `kamma/edits/history/20261202_01` (B86) |
| 2026-12-27 | ipc_key class 22, `kiñcimattaṃ`, both places | changed: whole word `noun`, `nt.acc.sg`; `kiñci-` `pron`, `nt`; `-mattaṃ` `noun`, `nt.acc.sg`. Replaces the decision of 2026-12-02, which gave `kiñci-` a case (open audit row 22-48 until applied) | kammadhāraya: first part without case (`kamma/edits/common.md` → Form of the parts); owner, thread 20261227_skill_maintenance |
| 2026-12-02 | ipc_key class 22, and exercise, target verb in every item | changed: bold in all items and extras; not only in some | not recorded; `kamma/edits/history/20261202_01` (F71) |
| 2026-12-02 | ipc_key class 22, "I am as on fire" verse, last line | changed: "When will I, yoked to serenity, see this with wisdom as ablaze?"; not "I am as on fire, [although] engaged in serenity …" | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 22, `asaṅkhataṃ` | changed: "unconditioned" in table and translation; not "unfabricated", "uncreated" | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 22, `devo`, translation | changed: singular "the rain cloud"; not "the rain clouds" | not recorded; `kamma/edits/history/20261202_01` (C74) |
| 2026-12-02 | ipc_key class 22, `evañ'ca` | changed: "and thus"; not "and if" | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-02 | ipc_key class 22, `saṅkhārā` | changed: "mental processes"; not "mental intentions; thought processes" | not recorded; ipc-key-audit, commit 5f18c375 |
| 2026-12-26 | ipc class 22, `3_root_groups.md`, `vindati` | changed: "finds; gets"; not "feels, likes" | DPD; owner agreed in the Phase 4b check |
| 2026-12-26 | ipc_key + ipc_ex class 22, link of `TH206` | changed: `#thag5.1`; not `#thag5.9` | first poem of the nipāta (Many classes, 2026-12-25); owner, check of decisions.md |

## Class 23

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-25 | ipc_key class 23, `aṭṭhaṅgikaṃ`, compound type | changed: `digu`; not `kammadhāraya > bahubbīhi` | DPD; ipc-key-audit, commit b4df24ea |
| 2026-12-27 | ipc_key class 23, `tapparāyaṇā` | changed: `kammadhāraya > bahubbīhi`, first part `ta-`, `pron \| nt`; not `tad-` (decision of 2026-11-25), not `dutiyā tappurisa` with `taṃ` | type: DPD; `ta-`: Many classes, 2026-12-27; ipc-key-audit, commit b4df24ea; owner, thread 20261227_skill_maintenance |
| 2026-11-25 | ipc_key class 23, `iddhividhaṃ` | changed: `chaṭṭhī tappurisa`, `-vidhaṃ` noun; not `kammadhāraya` with an adj | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 23, `āvibhāvaṃ`, compound type | changed: `kammadhāraya`; not `abyayībhāva` | as DPD `tirobhāva`, the next word of the sentence; DPD `āvibhāva` has no type; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 23, `kāyakammaṃ`, compound type | changed: `tatiyā tappurisa`; not `kammadhāraya` | DPD; ipc-key-audit, commit b4df24ea |
| 2026-12-27 | ipc_key class 23, `analaṅ'katā` | changed: one row without part rows and without compound type; the construction column keeps `na + …`. Replaces `kammadhāraya` of 2026-11-25 | word with `na` (`kamma/edits/common.md`); owner, thread 20261227_skill_maintenance |
| 2026-11-25 | ipc_key class 23, `upādānakkhandhānaṃ` | changed: `chaṭṭhī tappurisa`, "of the grasping aggregates"; not `kammadhāraya`, "of these grasping aggregates" | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 23, wealthy persons passage, translation | changed: "The greedy make a stockpile of wealth"; not "[And] because of greed, they make a stockpile [of] wealth" | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-12-02 | ipc_key class 23, `asaṅkhāditvā` (mouse and cat passage) | kept: `asaṅkhāditvā` in key and exercise | owner answered "asaṅkhāditvā" to "verify the reading"; ipc-key-audit, `kamma/edits/history/20261202_01`; owner's word in commit 7ab03b9a |
| 2026-12-03 | ipc class 23, `22_dur_su_nir.md`, `nibbana` under `√van` | changed: marked `nibbana (adj)` "without craving", with a footnote, so that it is not read as `nibbāna` | DPD `nibbana` adj; ipc-audit, commit fd66a023 |
| 2026-12-03 | ipc class 23, `21_nipata.md`, `sat-` | changed: stays on the page under the subheading "Participle Used as a Prefix"; not moved to class 19 or 20 | not recorded; ipc-audit, commit fd66a023 |
| 2026-12-03 | ipc class 23, `4_adhi.md` `ajjhattaṃ` and `15_pati.md` `patirūpaka` | refused: moving them below the tables as extra examples; kept: in the tables | not recorded; ipc-audit, commit 40f75299 |
| 2026-12-30 | ipc_key class 23, marking of the vocatives `āyasmā` (item 2) and `idh'āvuso` (item 10) | changed: not marked; not subject as in the source | vocative; owner, thread 20261222_key_syntax_underline |
| 2026-12-30 | ipc_key class 23, marking of `kulesu` (item 6) | changed: not marked; not subject as in the source | locative of place; owner, thread 20261222_key_syntax_underline |
| 2026-12-30 | ipc_key class 23, marking of the second `jhāyī bhikkhū` (item 10) | changed: object; not subject as in the source | `masc.acc.pl`, object of `apasādenti`; owner, thread 20261222_key_syntax_underline |
| 2026-12-30 | ipc_key class 23, marking of words the source leaves without colour | changed: subject `yamakasālā` (item 12), `pāpakā akusalā` (item 13 and Extra 10), `idaṃ me kāyakammaṃ` without `me` (item 15); object `anekavihitaṃ` (item 14), `idaṃ kāyena kammaṃ` without `kāyena` (item 15); predicate `paccanubhaveyyaṃ` and the second `hutvā` (item 14); not unmarked | gaps in the source, by the grammar rows; owner, thread 20261222_key_syntax_underline |

## Class 24

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-25 | ipc_key class 24, `aññindriyaṃ` and `aññātāvindriyaṃ`, compound type | changed: `chaṭṭhī tappurisa`; not `kammadhāraya` | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 24, `appaṭivāniṃ` | changed: `masc.acc.sg`; not `fem.acc.sg` | DPD `appaṭivānī` masc; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 24, `brahmacariyānuggahāya`, compound type | changed: `catutthī tappurisa`; not `chaṭṭhī tappurisa` | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 24, `adiṭṭhapubbo`, governed case | changed: `(+gen)`; not `(+dat)` | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 24, `me pariciṇṇo`, translation | changed: "the teacher will have been served by me"; not "my teacher will (have) be(en) served" | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-12-03 | ipc class 24, `dhāriyati` and `√dis` `dassiya` (`sandassiyamāna`) | changed: in `5_caus_pass.md`; not in the passive pages | not recorded; ipc-audit, commit fd66a023 |
| 2026-12-03 | ipc class 24, `6_app.md`, declension of app. | changed: one sentence and a link to the `-ī` adjective table in `bpc/class_11/3_adj.md`; no own table | not recorded; ipc-audit, commit fd66a023 |
| 2026-12-30 | ipc_key class 24, marking of `vacanīyaṃ` (Extra 5, twice) | changed: predicate; not subject as in the source | the source marks other participles of necessity as predicate (`karaṇīyā`, `paccavekkhitabbaṃ`); owner, thread 20261222_key_syntax_underline |
| 2026-12-30 | ipc_key class 24, marking of `paṭisaṅkhā` (item 15) | changed: predicate; not unmarked as in the source | other absolutives are predicate; owner, thread 20261222_key_syntax_underline |

## Class 25

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-25 | ipc_key class 25, `kusalānaṃ` | changed: `adj`; not `noun` | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 25, four gates of Kusāvatī, translation | changed: "there were gates of four colours"; not "four gates of four colours" | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 25, `mahākassapo`, translation | changed: "the venerable Mahākassapa"; not "the great venerable Kassapa" | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 25, `tassa` in `tassa me kāḷī nāma bhaginī` (Dūsī Māra passage) | changed: "of that [me]"; not "to him; to that one" | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-12-03 | ipc class 25, `2_nouns.md`, agent-noun table | changed: the row `māra` "death" removed; do not add it back as an agent noun | "let's find some other example which is better fit agent-noun"; ipc-audit, commit fd66a023 |
| 2026-12-26 | ipc class 25, `5_taddh_2.md`, `*ika` table | kept: the row `vinaya + *ika > venayika` "vinaya student" stays removed (fd66a023). Owner: "is just not fit there anymore" | owner, in the Phase 4 run |
| 2026-12-30 | ipc_key class 25, marking of `aho vata re amhākaṃ paṇḍitaka` (Extra 5) | kept: not marked, as in the source | exclamation with vocatives, no subject or predicate; owner, thread 20261222_key_syntax_underline |

## Class 26

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-25 | ipc class 26, `4_ind.md`, heading of the "times" suffix | changed: `kkhattuṃ`; not `khattuṃ` | one form, matching the table; DPD lists the suffix as `khattuṃ`, the double `kk` is in every example; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc_key class 26, `sukham'asmī'ti` sentence, part `sukhaṃ-` | changed: `ind` `adv`, "comfortably"; not `adj` `nt.nom.sg`, "comfortable" | DPD `sukhaṃ` ind, adv; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 26, `diṭṭhapadassa` | changed: `adj`, `dutiyā tappurisa > bahubbīhi`; not `noun`, plain `dutiyā tappurisa` | DPD; ipc-key-audit, commit b4df24ea |
| 2026-12-03 | ipc_key class 26, `sat--` in `sappurisa` compounds | kept: `ind`; not `adj` | DPD: `sat` is ind (in comps, abbrev of `santa`); row removed, text unchanged; ipc-key-audit, commit fd66a023; agrees with the general row in Many classes |
| 2026-12-03 | ipc class 26, `1_having.md`, `ila` table, `kumbhīla` | kept: `kumbhīla` as the example, with a footnote on the long `ī`; not replaced by `sakhila` or a separate suffix | not recorded; `kamma/edits/history/20261203_04` (B9); ipc-audit, commit fd66a023 |
| 2026-12-03 | ipc class 26, `3_state.md`, `brahmañña` | changed: "brahmin state, holy life"; not "brahman state, celibacy" | DPD; ipc-audit, commit fd66a023 |
| 2026-12-03 | ipc class 26, `3_state.md`, `*a (state of)` table | changed: `tāpasa` (austere state, ascetic) and `sorata` (mild state, politeness) removed; `āneñja` stands as an example | ipc-audit, commit fd66a023 |
| 2026-12-27 | ipc_key class 26, MN39 sentence, `nacchādesi` | kept: one `verb` row; not `sandhi` with sub-rows. Confirms the decision of 2026-12-25 | DPD lists it as one word; word with `na` (`kamma/edits/common.md`); ipc-key-audit, commit 7ab03b9a; owner, thread 20261227_skill_maintenance |
| 2026-12-30 | ipc_key class 26, marking of `bhattañ'ca` (item 10) | changed: `bhattañ` subject; not object as in the source | `nt.nom.sg`, subject of `nacchādesi`; owner, thread 20261222_key_syntax_underline |
| 2026-12-30 | ipc_key class 26, marking of the second `me` (item 10) | changed: not marked; not object as in the source | `1st.gen.sg`, belongs to `kāye`; owner, thread 20261222_key_syntax_underline |
| 2026-12-30 | ipc_key class 26, marking of `ambil'aggehi'pi` and the rest of Extra 1 | kept: not marked, as in the source | only instrumentals; the main clause is not quoted; owner, thread 20261222_key_syntax_underline |

## Class 27

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-25 | ipc class 27, `2_kicca.md`, `gantabba` | changed: "to be gone"; not "to be followed" | not recorded; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc class 27, `2_kicca.md`, `pāṭidesanīya` | changed: "to be acknowledged"; not "to cause to be pointed out" | DPD; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc class 27, `2_kicca.md`, `mohanīya` | changed: "able to cause delusion"; not "to be deluded" | DPD; ipc-audit, commit a70fb0af |
| 2026-11-25 | ipc_key class 27, `vo` in `yathāpaṭipannānaṃ vo` | changed: `pron` `2nd.gen.pl`, "of you; your"; not `ind` `emph`, "indeed; surely" | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 27, `vīsatigaṇo` | changed: `adj`, "with a quorum of twenty", `digu > bahubbīhi`; not `noun`, "group of twenty" | DPD; ipc-key-audit, commit b4df24ea |
| 2026-12-27 | ipc_key class 27, `pānīyaṃ` and `paribhojanīyaṃ` | changed: both plain `noun`; not `noun (ptp)` (decision of 2026-11-25), not `adj (ptp)` | DPD has both as nt nouns (`pānīya 1`, `paribhojanīya`); Many classes, 2026-12-27, participles; owner, thread 20261227_skill_maintenance |
| 2026-11-25 | ipc_key class 27, `vodāniyā` | changed: "purifying mental states" in the translation, to match the gloss "purifying; cleansing (lit. to be purified)"; not "mental states to be purified" | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-12-03 | ipc_key class 27, `sat-` in the `sappurisa` sentence | kept: `ind`; not `adj` | DPD: `sat` is ind (in comps, abbrev of `santa`); row removed, text unchanged; ipc-key-audit, commit fd66a023; agrees with the general row in Many classes |
| 2026-12-03 | ipc class 27, `2_kicca.md`, `gahetabba` | changed: `gahe` has a footnote as an irregular base of `√gah`; not left unmarked | ipc-audit, commit fd66a023 |
| 2026-12-03 | ipc class 27, `3_kita.md`, `dadamāna` and `jānamāna` | changed: bases `dada`, `jāna` with a footnote on the irregular base; not `dadā`, `jānā` with a bolded vowel | ipc-audit, commit fd66a023 |
| 2026-12-30 | ipc_key class 27, marking of `vadāmi` (item 1) | changed: predicate; not subject as in the source | finite verb; owner, thread 20261222_key_syntax_underline |
| 2026-12-30 | ipc_key class 27, marking of `yathāpaṭipannānaṃ vo` (item 5) | changed: not marked; not object as in the source | `vo` is `2nd.gen.pl` (2026-11-25, above); owner, thread 20261222_key_syntax_underline |
| 2026-12-30 | ipc_key class 27, marking of `abbheyya` (item 11) | changed: predicate; not object as in the source | finite verb; owner, thread 20261222_key_syntax_underline |

## Class 28

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-25 | ipc_key class 28, `bhante` | changed: `bhava + nta + e`; not `√bhad + anta + e` | DPD (voc of `bhavant`); ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 28, `aṭṭhapadakatā` | changed: `adj`, `masc.nom.pl`, `kammadhāraya`; not `sandhi`, `dutiyā tappurisa` | DPD `aṭṭhapada + kata`; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 28, part `yena-` | changed: "where; wherever"; not "because of" | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 28, `pāragavesino` | changed: `masc.dat.sg`; not `masc.nom.pl` | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-12-02 | ipc class 28, `1_kita_1.md`, causative examples (`dassetar`, `ghātetar`, `nhāpaka`, `dūsī`) | changed: the causative base added in a footnote; the root stays in column 1; not the base in column 1 (`dasse \| + tar`) | not recorded; ipc-audit, commit 495ca771 |
| 2026-12-03 | ipc class 28, `2_kita_less.md`, suffix `as` | changed: "masculine & neuter nouns of the mano group"; not "masculine nouns" only | owner's decision on a review point; `kamma/edits/history/20261203_04` |
| 2026-12-30 | ipc_key class 28, marking of `dubbhikkhe` (item 5) | changed: not marked; not object as in the source | locative of time, not a receiver; owner, thread 20261222_key_syntax_underline |
| 2026-12-30 | ipc_key class 28, marking of `tassa mayhaṃ` (item 6) | changed: not marked; not object as in the source | genitive of the owner; owner, thread 20261222_key_syntax_underline |
| 2026-12-30 | ipc_key class 28, marking of `dānaṃ` (item 6) | changed: subject; not object as in the source | subject of the passive `dīyittha`; owner, thread 20261222_key_syntax_underline |
| 2026-12-30 | ipc_key class 28, marking of `eso hi, bhikkhu, brahmā` (item 7) | changed: all nominatives subject; not unmarked as in the source | as the source does in other sentences without a verb; owner, thread 20261222_key_syntax_underline |
| 2026-12-30 | ipc_key class 28, marking of `dakkhiṇā` (item 8) | changed: subject; not unmarked as in the source | `fem.nom.sg`; owner, thread 20261222_key_syntax_underline |
| 2026-12-30 | ipc_key class 28, marking of `te evaṃ viharato` (item 13) | changed: not marked; not object as in the source | genitive absolute; the other absolutes have no colour; owner, thread 20261222_key_syntax_underline |

## Class 29

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-11-25 | ipc_key class 29, `muttakarīsapuṇṇaṃ` | changed: `adj`, `nt.nom.sg`, `chaṭṭhī tappurisa`; not `sandhi`, `kammadhāraya` | DPD `muttakarīsassa + puṇṇa`; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 29, `niccheyya` | changed: `nī + √ci + *ya`; not `nis + √ci` | DPD; ipc-key-audit, commit b4df24ea |
| 2026-11-25 | ipc_key class 29, `maññatī` | changed: the verse form `maññatī` in the row, marked m.c. for `maññati`; not `maññati` | not recorded; ipc-key-audit, commit b4df24ea |
| 2026-12-25 | ipc_key class 29, `vedaṃ` | kept: `nt.acc.sg`; not `masc.acc.sg` | DPD `veda 3` is nt, "knowledge; understanding"; row removed, text unchanged; ipc-key-audit, commit 7ab03b9a |
| 2026-12-30 | ipc_key class 29, marking of `suddhim'āha` (stanza 5) | changed: `suddhim` object; not subject as in the source | accusative; the source has it as object in stanza 6; owner, thread 20261222_key_syntax_underline |

## patimokkha

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-12-31 | Pātimokkha TSV, part `theyya` | changed: `theyya- 2` for "theft" (nt); `theyya-` stays for "thief" (masc); not merged into one | two different words. Exception to the decision of 2026-12-28 (Pātimokkha TSV, part rows and Anki): the Anki card for "theft" gets a new key and loses its review history; owner, thread 20261229_notation_conversion (study-tools) |
| 2026-12-31 | Pātimokkha TSV, two readings of one part (`kacci-`, `-ettha`, `-attha`) | changed: both readings get the hyphen on the same side; not `-ettha-`, `-attha` | they are alternatives, not parts that follow each other; owner, thread 20261229_notation_conversion (study-tools) |
| 2026-12-31 | Pātimokkha TSV `samudācareyya` (PA 4), `-cāriṃ` (SA 4), `-cariyā` (SA 8), root | changed: `√car (act, behave)`; (move, walk) refused | the checker did not settle the root; owner, thread 20261231_root_meanings (study-tools) |
| 2026-12-31 | Pātimokkha TSV `cara-` (PC 70), `-nicchārakaṃ` (SE 49), `cārittaṃ` (PC 46), root | changed: `√car (move, walk)`; (act, behave) refused | the checker did not settle the root; owner, thread 20261231_root_meanings (study-tools) |
| 2026-12-31 | Pātimokkha TSV `obhāseyya` (SA 3), `bhāseyya` (SA 4), `bhāsati` (SA 11), root | changed: `√bhās (speak)`; (shine) refused | the checker did not settle the root; owner, thread 20261231_root_meanings (study-tools) |
| 2026-12-31 | Pātimokkha TSV `-dharaṃ` (PC 71), root | changed: `√dhar (hold, carry, endure)`; (wear, hold, carry) refused | the checker did not settle the root; owner, thread 20261231_root_meanings (study-tools) |
| 2026-12-31 | Pātimokkha TSV `doso` (SA 8, SA 9), root | changed: `√dus (be angry, be corrupt)`; (hate, dislike) refused | the checker did not settle the root; owner, thread 20261231_root_meanings (study-tools) |
| 2026-12-31 | Pātimokkha TSV `kappiyaṃ-` (NP 10), root | kept: `√kapp (be fit, be suitable)`; the checker's (think) refused | the checker's (think) is a false alarm; owner, thread 20261231_root_meanings (study-tools) |
| 2026-12-31 | Pātimokkha TSV `aṅgassa` (SA 2), root and construction | changed: `√añj (distinguish)`, `√añj > aṅg + a`; not `√añc` | DPD `aṅga`; owner, thread 20261231_root_meanings (study-tools) |

## pubbakicca-analysis

| Date | Place | Decision | Why / source |
| --- | --- | --- | --- |
| 2026-12-31 | parts of `chand'āharaṇañ'ca` | changed: `chanda-` "consent", `-āharaṇaṃ-` "bringing", `-ca`; not `chand'ārahānaṃ-` with the gloss "and [bringing] the consent of the monks entitled to vote by proxy" | `chand'ārahānaṃ` is another word of the sentence; DPD `chandāharaṇa` = chanda + āharaṇa; owner, thread 20261231_old_page_leftovers (study-tools) |
