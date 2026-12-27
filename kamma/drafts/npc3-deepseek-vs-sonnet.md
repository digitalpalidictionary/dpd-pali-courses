# NPC III — DeepSeek Flash vs Sonnet on 5 Pāli-heavy pages

**Status:** read-only test, complete (2026-12-08; filed 2026-12-13).
**Context:** `kamma/threads/20261207_npc3_transcription/` — Phase 4 transcription of A. P. Buddhadatta, *The New Pali Course, Part III*. This test checks the quality of the current Sonnet output; it is **not** part of the pipeline output and changes nothing in `sources/npc3/`.
**Result in one line:** Sonnet's final files have **14 word/diacritic errors on 5 pages** (~1.6% of ~900 words), **9 of them added diacritics** the print does not have, plus **33 missed bold item numbers/quotes**. All 14 survived the Phase 4 resolver pass unflagged.

---

## 1. Why this test

The thread records two persistent worries:

- resolvers record almost no fixes ("0 flags" is not "0 errors");
- bold calls are the main inconsistency, especially on uniformly heavy pages.

The owner asked for the same 5-random-Pāli-heavy-page check that had been discussed for DeepSeek Flash, to see whether Sonnet's final files hold up on exactly the kind of page where diacritics matter.

## 2. Sample

Drawn from the 157 finished Sonnet page files at the time of the test.

1. Score every page by diacritic density: count of `ā ī ū ṭ ḍ ṇ ḷ ñ ṅ ṃ ṁ ŋ` (both cases) per 1,000 characters.
2. Keep the top half (median 37.7 marks/1,000 chars; 79 pages).
3. Random sample, seed `20261207`, 5 pages.

Selected pages and density:

| file | printed page | density (marks/1,000 chars) |
|---|---|---|
| p038 | 38 | 85.3 |
| p048 | 48 | 39.4 |
| p050 | 50 | 69.1 |
| p082 | 82 | 76.0 |
| p090 | 90 | 102.6 |

p048 is the least dense of the five but still sits in the heavy half. The five span the pilot and waves 1–2, so they are not clustered in one batch.

## 3. Method

- DeepSeek Flash transcribed each page **blind** to Sonnet's file, following `kamma/threads/20261207_npc3_transcription/transcribe_prompt.md`:
  - main source: processed scan `temp/npc3/img/leafNNN.jpg`;
  - bold source: PDF render `temp/npc3/pdf/pdfNNN.png`;
  - crops at 3×–14× for every doubtful Pāli word and every bold call;
  - same rules as the pipeline (keep book spellings, ŋ vs ṁ, reflow, verse lines, no invented headers).
- After the draft was written, Sonnet's final file was opened and compared word by word.
- Every difference was re-checked on a zoomed crop before being counted. This matters: several initial "differences" turned out to be my misreadings (see §6).
- Sonnet's files are the final Phase 4 output, after the resolver round that recorded 0 fixes on these pages.

## 4. Headline comparison

| | Sonnet (final) | DeepSeek (first pass) |
|---|---|---|
| Word/diacritic errors remaining | **14** (2.8/page) | 13 in first draft; all caught by zoom; **0 known** after correction |
| Systematic bold errors | **33 missed** (quotes on p038; item numbers on p048, p082, p090) + 2 over-bold glosses | none found |
| Italic errors | 5 | none found |
| Structure vs prompt | verse reflowed on p038; some reference placement | none material |

Approximate Sonnet word accuracy: **98.4%** (~900 words, 14 errors). This is far above the pilot's 0.45 errors/page because the sample is deliberately Pāli-dense and the check is stricter than the pilot review.

## 5. Sonnet errors (all verified on zoomed images)

### p038 — 5 word/diacritic + bold

| # | Sonnet | Print | Kind |
|---|---|---|---|
| 1 | `Katīhi` (item 5, 1st) | `Katihi` | over-macron |
| 2 | `Katīhi` (item 5, 2nd) | `Katihi` | over-macron |
| 3 | `dhītā` (item 10) | `dhitā` | over-macron |
| 4 | `satasahassenā` (item 4) | `satasahassena` | over-macron on final a |
| 5 | `dadeyyan’` (item 8) | `dadeyyaŋ’` | eng lost (n for ŋ) |

- **Bold:** the print sets every quoted Pāli passage on this page in bold (verified in `pdf046`: quotes are visibly heavier than `ti.` and the references). Sonnet's p038 has **no bold at all**. This is the pilot's old "bold missing" failure.
- **Structure:** Sonnet reflowed verse items 5, 6, 7, 10 and 12 into single prose lines; the print is line-per-line. Item 12 (a)/(b) is one paragraph with a hard break; the print has two indented sub-items.
- **Evidence:** `chk_katihi1.png`, `chk_dhita_zoom.png`, `chk_sahassena2.png`; PDF bold in `p038_pdf_i4.png`, `p038_pdf_i5.png`.

### p048 — 1 word + 2 bold

| # | Sonnet | Print | Kind |
|---|---|---|---|
| 1 | `(what? which !).` | `(what? which?).` | question mark misread as `!` |
| 2 | `18.` plain | `**18.**` | item-number bold missed |
| 3 | gloss `(what? which !).` bold | gloss regular | over-bold |

- All paradigm cells (masculine, feminine, neuter) match exactly, including `Kassa, kissa, kissassa`, `Kesaŋ, kesānaŋ`, `Kāsaŋ, kāsānaŋ`, `Kaŋ, kiŋ`. No word errors in the tables.
- **Evidence:** `p048_head.png`, `p048_pdf_i18b.png`.

### p050 — 1 word + 1 bold

| # | Sonnet | Print | Kind |
|---|---|---|---|
| 1 | `seldom to *nā*` | `seldom to *ñā*` | ñ tilde lost |
| 2 | gloss `(to know).` bold | gloss regular | over-bold |

- All conjugation tables match exactly (present, potential, aorist, future), including `jaññā`, `Jāneyyuŋ`, `Ajāniŋsu, jāniŋsu, aññāsuŋ`.
- **Evidence:** `p050_body.png`, `p050_pdf_head36b.png`.

### p082 — 0 word + bold/italic

- **Bold:** item numbers 6–16 are plain in Sonnet; the print bolds them.
- **Italic:** `jātisaŋsāraŋ` (item 7) is regular in Sonnet but italic in the print; `pīti-somanassajātā` (item 13) is regular but italic in the print. The verbs `jāyati / jīyati / mīyati` in item 12 are italicised separately, leaving `ca` regular; the print italicises the whole phrase.
- Word accuracy is otherwise perfect, including the hard cases `Gaṅgam` (plain m), `Tāvatiŋsā` (eng), `ahaṁsu` (dot above), `bhogahetu`, `viharemu`, `Paṭipannā` (ṭ).
- **Evidence:** `p082_i7.png`, `p082_i13.png`, `chk_viharemu.png`, `chk_gangam.png`.

### p090 — 7 word/diacritic + bold/italic

| # | Sonnet | Print | Kind |
|---|---|---|---|
| 1 | `kāmavegena` (item 7) | `kāmarāgena` | wrong word (rā → ve) |
| 2 | `taṭa-taṭāyati` (item 9) | `tata-taṭāyati` | over-dot on first t |
| 3 | `natthī` (item 9) | `natthi` | over-macron |
| 4 | `Guṇavantānañ` (item 10) | `Guṇavantānaṁ` | ñ for ṁ |
| 5 | `Mettāyatī` (item 11) | `Mettāyati` | over-macron |
| 6 | `kusalī` (item 11) | `kusali` | over-macron |
| 7 | `ādīnavaŋ` (item 14) | `ādinavaŋ` | over-macron |

- **Bold:** item numbers 4–14 plain in Sonnet; print bolds them.
- **Italic:** item 5, only `Bubhukkhito` is italic in Sonnet; the print italicises the whole last line `Bubhukkhito no visahāmi bhottuŋ`. Item 8, `viharāmi` is regular in Sonnet but italic in the print.
- Good calls by Sonnet on this page: `Kevaṭṭa` (ṭṭ), `lola-makkaṭo` (ṭ), `kiḷi` (short i), `jigiṁse`, `jigiṁsaṁ`, `bhottuŋ`. I initially got all six wrong and corrected them against the image.
- **Evidence:** `v_karagena.png`, `v_tatayat.png`, `v_natthi.png`, `v_gunavant.png`, `v_mettayati.png`, `v_kevatta2.png`, `v_adinavam3.png`.

## 6. My own errors (found and fixed before comparison)

The DeepSeek draft was not clean either: **13 errors in the first pass**, every one caught by the same zoom check.

- p038: `Tiṇamutthiŋ` (missing second ṭ), `sata-sahassena` (hyphen should be joined).
- p082: `Gaṅgaṃ` (over-marked; print `Gaṅgam`), `Tāvatiṃsā` (wrong nasal; print `Tāvatiŋsā`), `viharanti` (print `viharemu`), `bhogahotu` (print `bhogahetu`).
- p090: `makkato` (missing ṭ), `kīḷi` (over-macron), `ūragāṇaŋ` (over-dot), `bhattuŋ` (print `bhottuŋ`), `jigimse` (missing ṁ), `jigimsaṃ` (missing medial ṁ), `Kevatta` (missing ṭṭ).
- Also a systematic Unicode slip: I first wrote dot-below `ṃ` where the print has dot-above `ṁ`; corrected globally.

The important point: model choice mattered less than the verification loop. My first pass had a similar error count to Sonnet's final output, but the errors were caught because every doubtful mark was zoomed. Sonnet's errors survived its resolver round.

## 7. Interpretation

1. **The bold failure is not fixed.** Sonnet missed bold on 33 item numbers/quotes and over-bolded 2 glosses. The prompt's "check each page" rule is not being followed reliably where the scan is uniformly heavy, even though the PDF render shows the difference.
2. **Over-marking diacritics is the dominant word error.** 9 of 14 Sonnet errors are added macrons/dots the print does not have (`Katīhi` ×2, `dhītā`, `satasahassenā`, `taṭa-`, `natthī`, `Mettāyatī`, `kusalī`, `ādīnavaŋ`). This is the opposite of the pilot's dropped-diacritic errors and is harder for a non-Pāli reviewer to see.
3. **Real word errors are rare but serious:** `kāmavegena` for `kāmarāgena`, `Guṇavantānañ` for `Guṇavantānaṁ`, `dadeyyan` for `dadeyyaŋ`, `nā` for `ñā`, `which !` for `which?`.
4. **The resolver pass added no value here.** All 14 errors were unflagged; the Phase 4 resolver rounds recorded 0 fixes for these pages. The human review will have to catch them by eye.
5. **Recommendation before Phase 6:**
   - run a targeted **diacritic audit** on Pāli-heavy pages: only marks visible at ≥8× count; re-check every *added* macron/dot as strictly as every missing one;
   - add a **bold pass** over item numbers and quoted passages against the PDF render;
   - do not read "0 flags" as "0 errors"; spot-check a random Pāli-dense page per wave.

## 8. Caveats

- Five pages only; this is a spot check, not a book-wide accuracy estimate. Confidence in the direction of the findings: **8/10**; confidence in the exact error rate: **5/10**.
- "Word error" counts spelling/diacritic differences only, not italic style or layout.
- My final DeepSeek pages had the benefit of a slow, single-page pass and a self-correction round. Sonnet's pages were produced in batches of 3 and are final. The comparison is therefore about **output quality**, not a controlled model benchmark.
- Bold/italic calls are judged from the PDF render; on a few uniformly heavy pages the print is genuinely ambiguous. The p038 quote bold is not ambiguous: the weight difference is clear.
- The page texts and crops are not copied into this tracked file because the book is still in copyright. They remain in gitignored `temp/`.

## 9. Artifacts

| path | contents |
|---|---|
| `temp/npc3_deepseek/pages/p038.md` … `p090.md` | DeepSeek transcriptions, corrected (5 files) |
| `temp/npc3_deepseek/zoom/` | all evidence crops (216 PNGs) |

Reference files, not changed:

- `kamma/threads/20261207_npc3_transcription/transcribe_prompt.md` — rules used;
- `sources/npc3/pages/` — Sonnet output compared against;
- `temp/npc3/img/`, `temp/npc3/pdf/` — source images.

## 10. Reproduce

```sh
# 1. list finished pages and score diacritic density
uv run python - <<'PY'
import random, statistics
from pathlib import Path
DIA = set('āīūṭḍṇḷñṅṃṁŋĀĪŪṬḌṆḶÑṄṂṀŊ')
scores=[]
for p in sorted(Path('sources/npc3/pages').glob('*.md')):
    t=p.read_text(); n=sum(c in DIA for c in t)
    scores.append((p.stem, n/len(t)*1000))
med=statistics.median(s for _,s in scores)
heavy=[x for x in scores if x[1]>=med]
print(random.Random(20261207).sample(sorted(heavy),5))
PY

# 2. transcribe each chosen page per transcribe_prompt.md into temp/npc3_deepseek/pages/
# 3. diff against sources/npc3/pages/<file>.md and zoom every difference
```

Do not run `report`, `assemble` or `pack` from this test: the DeepSeek pages are deliberately outside `sources/npc3/pages/` and must not enter the book.
