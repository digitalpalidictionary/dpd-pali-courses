# Spec: Key verification tooling for BPC + IPC (stages 10a + 10b)

Thread: `20261103_verify_bpc_key` (folder name kept; scope now BPC **and** IPC).
Type: feature (tooling) + data fix (tag-only, to reach a green baseline). No GitHub issue.
Sources: `temp/bpc_key_review.md` §10a/§10b (origin of the checks); `temp/ipc_key_review.md`
§A2/§A3 (IPC tag & compound-name conventions). Downstream thread:
`20261103_bpc_key_sentence_review` (10c) — consumes this thread's report (see "Hand-off").

## Overview
One script, `scripts/verify_key.py`, verifies the answer keys against their exercise files and a
tag vocabulary:
- **10a (structural, gating):** key-vs-ex numbering, POS/Grammar tag vocabulary, root-cell format,
  IPC compound-type spelling, stray characters. Non-zero exit on any error.
- **10b (DPD form check, `--dpd`, advisory):** each row's form/tag/root checked against the local
  DPD SQLite DB, bucketed into a TSV report. Never gates.
- This thread also applies the **tag-only fixes** (listed below) so both keys exit 0, then adds an
  AGENTS.md rule making the verifier mandatory before key commits.

## Current state (verified 2026-11-04 by scratch spikes on the live repo)
- Review fixes applied: BPC §1–9 (commit ee5af2f), IPC A–C (592e8e9, 69c1e6f). Known-error grep
  `aor.2rd|masc.ac.sg|pr .3rd|1nd.|…` on `docs/bpc_key/` is clean.
- Files: `docs/bpc_key|bpc_ex/{1..15}_class.md`, `docs/ipc_key|ipc_ex/{16..29}_class.md` (+ `index.md`).
- Item marker `^(\d+)\\?\.\s`; Extra section starts at first `^##.*Extra`.
- **Numbering:** BPC matches in all 15 classes. IPC: one mismatch — class 23. `ipc_ex` main has 15
  items (MN107 is main #13 *and* Extra #10); `ipc_key` main has 14 (MN107 only as Extra #10, key
  lines 759–811, no footnote refs). Class 29 has no numbered items in either file (heading-based)
  → passes trivially.
- **Table shapes:** BPC classes 1–4 use 4-column tables without Root (567 rows, legitimate);
  5–15 use 5 columns (4,337 rows). IPC: 5 columns (6,040 rows), plus 2-column sandhi break-up
  tables (classes 16–19, 154 rows) and one 4-column break-up table in class 23 (20 rows) — both
  skipped (no grammar to check).
- IPC column 5 is mixed: root cells (`√x･1 a (meaning)`), derivations (`pa + √vis + a + ti`),
  compound types (`chaṭṭhī tappurisa`), free notes.
- Root-cell mark `×` = DPD `root_has_verb` "×" (root without finite verb) — legitimate.
- Course conventions the checker must accept: `imperf`, `opt.reflx.1st.sg`, `abs` (BPC, all
  absolutives) vs `ger` (IPC, -ya/-cca), `x.nom.pl`, stem-only tags `masc`/`masc.`/`nt.` (IPC
  compound members, ≈300 rows), slash alternatives `masc.dat/gen.sg`, `masc./nt.acc.sg`, `dual`,
  annotations in `(…)`/`[…]` (`(+acc)`, `[loc abs]`, `(reflexive)`), `<br>`/`or` alternatives,
  composite sandhi tags `pron+ind+pron.1st.nom.sg`, quote rows `quote` (BPC) and `quotation mark`
  (IPC), root sign `*e` used for causatives.
- DPD: `/Users/deva/Documents/dpd-db/dpd.db` (2.4 GB, outside repo).
  `lookup(lookup_key PK, headwords JSON ids, grammar JSON [[lemma,pos,"masc nom sg"],…])`.
  Indeclinables/absolutives have empty `grammar` → POS from `dpd_headwords.pos` via `headwords`.
  DPD writes -ya absolutives as `ger`, -tvā as `abs`; reflexives `reflx opt 1st sg`; dual
  `dual nom sg`. Roots: `dpd_headwords.root_key` (e.g. `√kam 1`) joins `dpd_roots.root`
  (`root_group`, `root_sign`).
- 10b spike runtime on all rows: < 1 s per course.

## What it should do

### CLI
`uv run python scripts/verify_key.py [--course bpc|ipc|all] [--warnings] [--dpd [PATH]] [--report PATH]`
- `--course` default `all`. Hindi dirs (`bpc_hi_*`) not covered.
- `--warnings` lists warning items (default: count only).
- `--dpd` without PATH = `/Users/deva/Documents/dpd-db/dpd.db`; `--report` default
  `temp/key_dpd_report.tsv` (`temp/` is git-ignored).
- Output via `tools/printer.py`: one `pr.green_tmr(step)` per check per course → `pr.yes`/`pr.no`;
  findings via `pr.amber` after the result line. No `print()`.
- Exit 1 on any 10a error; warnings and 10b buckets never affect exit code; missing DB with
  `--dpd` → `pr.no` + exit 1.

### 10a checks (errors unless noted)
1. **Numbering:** per class, key main and Extra number sequences equal the exercise file's.
2. **POS vocabulary:** after removing `(…)`, `[…]`, footnote refs `[^n]`, `<br>`; split on
   ` or `, `,`, `;`, `+`, `.`, whitespace; every token ∈ {noun, ind, verb, pron, adj, pp, prp, ptp,
   app, card, ordin, idiom, sandhi, prefix, suffix, consonant, proper, caus, pass, interr, comp,
   comparative, as, agent, `-`, empty}.
3. **Grammar vocabulary:** after removing annotations (`(…)`, `[…]`, `[^n]`, `+ end quote`
   variants, `+case`), split into alternatives (`<br>`, ` or `, `,`, `;`) and composite parts
   (`+`); each part must be one of:
   - inflection `G.C.N` — G ∈ masc|fem|nt|x|1st|2nd|3rd, C ∈ nom|acc|instr|dat|abl|gen|loc|voc,
     N ∈ sg|pl|dual; `/` alternatives allowed inside a slot; G may be omitted (`voc.sg`);
     optional POS prefix in composites (`pron.1st.nom.sg`);
   - verb `[mods.]T[.mods].P.N` — T ∈ pr|aor|fut|opt|imp|imperf|perf|cond,
     mods ∈ caus|pass|reflx (any order, dot-separated);
   - stem tag `masc|fem|nt|x` with optional single trailing dot;
   - simple word: adv, conj, neg, emph, abs, ger, inf, interr, prep, quote, quotation mark,
     question marker, excl, cond, disj, impers, ind, idiom, prohib, gen abs, loc abs, POS words,
     tense words, `-`, empty.
   No trailing dot on full tags; no internal spaces inside a tag.
4. **Root format:** applies to every BPC Root cell and to IPC column-5 cells that contain
   `･`/`×` followed by a digit or start with `√` without ` + `. Must match
   `^[^\s√]*√\S+[･×]\d+ [^()]+ \([^()]+\).*$` (after unescaping `\*`).
5. **IPC compound-type spelling:** in column 5, every word matching
   `tapp|kammadh|bahubb|dvand|abyay|avyay|digu|chaṭṭ|sattam|dutiy|tatiy|catut|pañcam` must be one of
   tappurisa, kammadhāraya, bahubbīhi, dvanda, abyayībhāva, digu, dutiyā, tatiyā, catutthī,
   pañcamī, chaṭṭhī, sattamī.
6. **Stray characters:** no cell with ≥3 consecutive spaces; no ASCII letter in the Pāli cell
   outside the allowed set.
7. **Warnings only:** (a) row Pāli word not found in the item sentence; (b) sentence word with no
   row. Normalisation: strip `**`, `'`, `‘’`, `-`; ṁ→ṃ; final `m`/`ṃ` and final long/short vowel
   before `ti` compared leniently. `\#` sub-rows excluded.

### 10b DPD check (`--dpd`)
- Rows checked: 4/5-column key rows whose Grammar core is an inflection or verb tag, or
  `abs`/`ger`/`inf`. Skipped (counted SKIPPED): word contains `'`, space, `-`, `<br>`, `(`, `[`;
  tag is stem/simple/composite.
- Form: strip `**`, `\#`, footnotes, edge punctuation; ṁ→ṃ; if not found retry final `m`→`ṃ`.
- Match rules: key `x` matches any DPD gender and DPD `x` matches any key gender; slot alternatives
  valid if any branch valid; `reflx` ↔ DPD `reflx ` prefix; `caus`/`pass` mods ignored (DPD
  encodes them as separate headwords); key `abs`/`ger` ↔ DPD pos `abs`|`ger`; `inf` ↔ DPD pos
  `inf`; indeclinable readings from `dpd_headwords.pos`.
- Buckets: **IMPOSSIBLE** (form found, tag not among readings); **AMBIGUOUS** (tag valid and >1
  distinct reading among readings whose DPD pos = key POS, or among all readings if none match);
  **CONFIRMED** (only reading); **NOT-FOUND**; **SKIPPED**.
- Root check (rows with a parseable root cell): **ROOT-MISMATCH** if (a) bare √root not in
  `dpd_roots`, (b) no homonym with the key's group, or (c) the form is found, its headwords have
  `root_key`, and none equals the key's bare root. Root sign and meaning are **not** compared (key
  uses `*e` for causatives — 166 sign "mismatches" in spike; DPD meanings reworded "be X, be Y" —
  65 rows).
- Report: `temp/key_dpd_report.tsv` (UTF-8 TSV, header row, rows sorted by course → class →
  section → item → table order, so reruns are diffable). Columns:
  `row_key course file line section item occ word pos grammar root gloss sentence translation check bucket dpd_readings`
  - `row_key` = `course/file/section/item/word/occ` — stable ID that survives line shifts;
    `occ` = nth occurrence of that word within the item.
  - `gloss` = row English cell; `sentence` = item's Pāli line (link/markup stripped);
    `translation` = item's bold English line(s) — so the 10c reviewer needs no second file read.
  - One row per non-CONFIRMED, non-SKIPPED finding; `check` = form|root;
    `dpd_readings` = `;`-joined `lemma pos grammar`.
  Console shows counts per bucket per course.
- Expected magnitudes (spike, before abs↔ger rule): BPC IMPOSSIBLE ≈52, AMBIGUOUS ≈2,000,
  NOT-FOUND ≈47; IPC IMPOSSIBLE ≈99, AMBIGUOUS ≈2,160, NOT-FOUND ≈40.

### Hand-off to thread 10c (`20261103_bpc_key_sentence_review`)
- 10c consumes only `temp/key_dpd_report.tsv`; its spec ("Input from thread
  `20261103_verify_bpc_key`" section) lists path, columns and the regenerate command. Any change
  to report columns must update that spec section too.
- `temp/` is git-ignored: the report is not committed; 10c regenerates it with
  `uv run python scripts/verify_key.py --course bpc --dpd --report temp/key_dpd_report.tsv`.

### Data fixes (tag-only, in place)
Only POS/Grammar cells change (plus the IPC 23 addition). Pāli, glosses, translations, roots and
row counts stay unchanged.

**IPC 23 MN107 (user decision):** copy key Extra #10 (full block from the `10. [MN107]…` line up to
the line before `11. [SN22.26]`) into key main as item 13, before `13. [AN5.23]`; renumber main
AN5.23 → 14, MN61 → 15.

**Deterministic tag fixes:**
| Pattern (current) | Fix | Measured |
|---|---|---|
| full tag + trailing dot (`fem.nom.sg.`, `abs.`, `cond.`, `opt.3rd.sg.`) | drop the dot (stem tags `masc.`/`nt.` stay) | IPC ≈95 rows |
| space inside tag (`x nom.pl`, `pr.2nd sg`, `imp 2nd.sg`, `masc.gen sg`, `masc.nom .pl`, `nt.loc. sg`, `opt.caus. 3rd.sg`, `pr.pass. 3rd.sg`, BPC `pr.1st sg`) | dots | IPC ≈15, BPC 1 |
| reflexive variants (`X (reflex) P.N`, `X. (reflex) P.N`, `X.(reflex) P.N`, `X.reflex.`, `aor.rflx`, `pr. (reflex)<br>3rd.sg`, `opt. reflex.pass. 3rd.g`) | `X.reflx.P.N` (`opt.reflx.pass.3rd.sg`) | IPC ≈20 |
| caus after/apart (`pr.3rd.sg. caus`, `pr caus 3rd.sg`, `pr.3rd.pl <br>caus`) | `pr.caus.3rd.sg` / `pr.caus.3rd.pl` | IPC 3 |
| `masc.gen.(or dat.) sg`, `masc. or nt. instr.sg` | `masc.gen/dat.sg`, `masc/nt.instr.sg` | IPC 2 |
| `-<br>masc.gen.sg.` | `-<br>masc.gen.sg` | IPC 1 |

**Per-row fixes:**
| Row | Current → Fix |
|---|---|
| bpc 15:53,65,204,208,222 (`hoti`, `gacchati`) | POS `v` → `verb` |
| bpc 15:88 `ānisaṃsā` / 15:234 `aṅgehi` | POS `n` / `nom` → `noun` |
| bpc 12:343 `evam'eva` | POS `sandh` → `sandhi` |
| bpc 5:157, 5:219, 5:590 (`na`, `mā`) | `part \| ind` → `ind \| neg` |
| bpc 3:278 `handa` | `excl \| ind` → `ind \| excl` |
| bpc 2:99 `iti'pi`, 2:342 `tv'eva` | POS `iti + api` / `tu + eva` → `sandhi (iti + api)` / `sandhi (tu + eva)` |
| ipc 16:699 `nibbattati` | POS `pr` → `verb` |
| ipc 18:244 `\#imaṃ`, 22:365 `tassa` | POS `pr` → `pron` |
| ipc 19:320, 19:365 | POS `pprp` → `prp pass` |
| ipc 19:485 `santike` | POS `nt` → `noun` |
| ipc 20:552 `pahūtajivhatāya` | POS `fem` → `noun` |
| ipc 20:578 `ca` | `conj \| and` → `ind \| conj` |
| ipc 21:307 `pana` | POS `ind-` → `ind` |
| ipc 28:98 `\#paṭhama` | POS `ord` → `ordin` |
| ipc 24:80,113,126 | POS `app (as adj)` → `adj (app)` (existing IPC form) |
| ipc POS `adv`/`adv.` with empty grammar (25:81, 25:104, 25:421, 25:424) | `ind \| adv` |
| ipc POS `adv`/`adv.` with case grammar (20:203, 25:393, 25:396) | POS `ind`, grammar `adv (<case tag>)` |
| ipc 25:420 `adv; sandhi` | POS `sandhi`, grammar `adv` |
| ipc 24:391 `ehi` | `imp.2rd.sg` → `imp.2nd.sg` (DPD: imp 2nd sg) |
| ipc 17:317, 19:399, 19:446, 19:449 | grammar `m` → `masc` |
| ipc 23:567 `\#ahaṃ` `1st.sg`; 27:119 `1st.sg.nom` | → `1st.nom.sg` |
| ipc 17:132 `vadeyyaṃ` `opt.1st.nom.sg (reflex)` | → `opt.reflx.1st.sg` |
| ipc 23:201 `masc(fem?).nom.sg` | → `masc.nom.sg (fem?)` |
| ipc grammar `pot.3rd.sg` | → `opt.3rd.sg` |
| ipc grammar `interrog` | → `interr` |

**Additional fixes (found by the implemented checker; user-approved 2026-11-04):**
| Row / pattern | Current → Fix |
|---|---|
| bpc 8:412, 10:594 `āvuso` | `voc. sg or pl` / `voc.sg or pl` → `voc.sg or voc.pl` |
| bpc 9:223 `nanu` | `neg emph` → `neg+emph` |
| bpc 9:385 `kiñ'ca` | `pron+ind interr` → `pron+ind+interr` |
| bpc 11:254–262 (9 rows) | `fem.loc.sg loc abs` → `fem.loc.sg (loc abs)` |
| bpc 13:44 `yaṃnūn'āhaṃ` | `pron+ind+pron 1st.nom.sg` → `pron+ind+pron.1st.nom.sg` |
| bpc 14:537 `pabbājentī"ti` | `caus pr.3rd.pl +endquote` → `pr.caus.3rd.pl +endquote` |
| ipc 19:554 `vipācenti` | `pr.3rd.pl <br>caus` → `pr.caus.3rd.pl` (listed pattern) |
| ipc 16:219 / 16:598 `iti` | `end quote` → `quote`; `quotation` → `quotation mark` |
| ipc 17:202, 24:57 | `abs caus` → `abs (caus)` |
| ipc 21:166, 22:13 | `adv interr` → `adv+interr` (POS stays) |
| ipc 20:113 `tasmā` | `adv, abl sg of ta` → `adv (abl sg of ta)` |
| ipc 23:666 `sakkacca` | `adv;<br>ger of sakkaroti` → `adv (ger of sakkaroti)` |
| ipc reflex family `reflex`/`rflx` → `reflx` (27:165,373; 28:138,275,397; 19:347) | tag-only |
| **Root cells (user-approved exception to "POS/Grammar only")** | |
| bpc 10:382, 12:571; ipc 16:76,242,800,801; 18:544; 19:147 | `√x 1 a (to m)` → `√x･1 a (m)` (insert `･`, drop leading "to") |
| ipc 16:476, 18:381, 22:546 | add missing `√` |
| ipc 22:109 | `√dis ･･1 a` → `√dis･1 a` |
| ipc 20:540, 20:544, 22:403 | spaced prefixes → `na+adhi√muc･2 ya`, `saṃ+pa√sad･1 a`, `abhi+ud√gam･1 a` |
| ipc 16:699 `nibbattati` | `√vatt (be, proceed)` → `√vatt･1 a (be, proceed)` (DPD: √vatt group 1) |
| bpc 13:507 `aṇuṃ` | root cell `pl in meaning` → moved into English cell `small; miniscule (pl in meaning)`; root cell empty (aṇu has no root) |

Line numbers are from 2026-11-04 HEAD (69c1e6f); locate by quoted cell text. Any finding the
implemented checker reports that is **not** covered by these tables is a stop-and-ask item: list it
for the user, do not edit.

### Repo integration
- README.md "Content Verification & Validation": `verify_key.py` entry with usage, `--course`,
  `--warnings`, `--dpd`, `--report`, note that `--dpd` is local-only and advisory.
- AGENTS.md (tracked; `CLAUDE.md` is a git-ignored symlink to it): new section after
  "Output & Debugging": "Before any commit touching `docs/bpc_key/`, `docs/bpc_ex/`, `docs/ipc_key/`
  or `docs/ipc_ex/`, run `uv run python scripts/verify_key.py`; it must exit 0. `--dpd` is optional,
  local-only and advisory."
- Tests: `tests/test_verify_key.py`, inline fixtures (`tests/` is git-ignored in this repo — tests
  are local).

## Assumptions & uncertainties
Verified (spikes 2026-11-04; scripts kept in the session scratchpad, not the repo): numbering state,
column shapes, POS/Grammar inventories (BPC 52 POS / 248 grammar values; IPC 70 / 339), DPD schema
and notation, root join, bucket magnitudes, runtime, AGENTS.md tracked, `tests/` and `temp/`
git-ignored.
Remaining (low risk):
- Fix-table counts are approximate (±5); the implemented checker's list is authoritative;
  unlisted findings → ask.
- Sentence-word normalisation will leave some warnings; they don't gate, so no threshold is needed.
- DPD DB path is fixed on this machine; other machines pass PATH.

## Constraints
- Data preservation: no row, gloss, translation or Pāli removed; tag-only edits + IPC 23 copy.
- Only `docs/bpc_key/*.md` and `docs/ipc_key/*.md` change in `docs/`; never `*_ex/`.
- Verifier is read-only on `docs/` and opens the DB read-only (`file:…?mode=ro`).
- New `.py` starts with a one-sentence purpose docstring; `tools/printer.py`, `icecream`, no `print()`.
- `uv run python scripts/…`; validation: `ruff check --fix`, `ruff format`, `pyright`,
  `uv run --with pyrefly pyrefly check --min-severity warn`, `uv run pytest tests/test_verify_key.py -v`
  (never the full suite).

## How we'll know it's done
- Fixture tests flag every historical error class (`masc.ac.sg`, `aor.2rd.sg`, `pr .3rd.sg`,
  `1nd.instr.sg`, trailing-dot tag, missing `√`, missing `)`, `chaṭṭhi tappurisa`, 3-space cell,
  numbering mismatch) and do not flag valid ones (`√gam･1 a (go)`, `masc.dat/gen.sg`,
  `opt.reflx.1st.sg`, `masc.`, `x.nom.pl`).
- A test asserts the exact report header columns and the `row_key` format (the 10c contract).
- `uv run python scripts/verify_key.py` on the live repo exits 0 for both courses.
- `git diff` on `docs/` shows only POS/Grammar cell changes plus the IPC 23 block addition and
  renumbering; per-file row counts unchanged except ipc 23 (+ exactly the copied block).
- `--dpd` writes the TSV; `asmi` (bpc 10) is not IMPOSSIBLE; -ya absolutives (`uṭṭhāya`,
  `nisajja`) are not IMPOSSIBLE.
- README entry and AGENTS.md rule present; ruff/pyright/pyrefly/targeted pytest clean.

## What's not included
- Fixing 10b IMPOSSIBLE / ROOT-MISMATCH findings and triaging AMBIGUOUS rows → thread 10c.
  **Note for 10c:** AMBIGUOUS is ≈2,000 rows per course, not "a few dozen" (already recorded in the
  10c spec).
- Item citation-label differences between ex and key (e.g. bpc 6 #1 `SN22.59` vs `DN2.9`, ipc 24
  #14 `SN46.53` vs `SN46.52`) — same sentences, different refs; reported only.
- Hindi keys, CI/pre-commit hooks, auto-fix mode, column-order (POS/Grammar swap) heuristics.
