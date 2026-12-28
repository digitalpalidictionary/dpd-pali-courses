# Plan: shared edit guide (common.md) + study-tools local guide and skill

Spec: `spec.md` (this folder). Source draft: `../sasanarakkha/study-tools/kamma/draft/6-edit-guide.md`.
`C/` = `/Users/deva/Documents/dpd-pali-courses` (run from here), `S/` = `/Users/deva/Documents/sasanarakkha/study-tools`.
Execution model: Sonnet for all phases (no Pro phase: all decisions were made at planning). A decision the plan does not cover: stop and write it to `C/kamma/edits/handoff.md`; do not guess.

## Architecture Decisions

- **One home per rule.** Shared text lives in `C/kamma/edits/common.md`; S gets it through a relative symlink, the pattern of `S/kamma/audit/audit-guide.md`. Each local `guide.md` opens with "Read `common.md` first".
- **Skills are local real files**, not links: their descriptions differ, and `.claude/` is gitignored in both repos.
- **"No line numbers" stays in AGENTS.md** (always loaded); S adopts it in its own AGENTS.md. It is not an edit-skill rule.
- **No audit-apply section.** The archived batch prompt conflicts with the owner gate.
- **No script changes.** A gap in `sbs_sync.py` for S groups is logged in `improvements.md`, not fixed.
- **Sibling-skill reminder** in `common.md` and the `improvements.md` header: both shared, so both skills see one text.
- **No pending decisions from handoffs 3–5** (checked 2026-11-28); the S guide has no such section.

## Phase 1 — Split the courses guide (C) — *Fast*

- [x] 1.1 Coverage table. List every rule sentence / step of the current `C/kamma/edits/guide.md` (section + first words) with its target: `common.md` or local `guide.md`. Paste it under "Coverage" below.
  → verify: the table has a row for every bullet, numbered step and paragraph of the old guide (compare with `grep -c -E '^- |^[0-9]+\. |^\*\*' C/kamma/edits/guide.md` plus the plain paragraphs, counted by eye); each row has exactly one target.
- [x] 1.2 Write `C/kamma/edits/common.md`, repo-neutral:
  - title, then the sibling-skill note (wording in spec item 1);
  - Start of session (reads `guide.md`, `common.md`, `handoff.md`, `learnings.md`, `improvements.md`; never `history/`), Owner gate, Steps skeleton (generic shape; each local guide fills in the commands);
  - Rules: SBS sync (general), SBS write safety, Not in SBS (keep `abhinanduṃ`), Analysis and translation tell one story (keep the `vo` case), DPD example (owner rule; "the text sentence"), Quotative `ti` (text in spec item 1);
  - Record, Handoff, Learnings, Improvements (Improvements: log skill improvements here; mark "both" when the sibling may need it).
  - Use "the text sentence" / "the SBS group of the text" instead of "key sentence" / `class_*`. Courses examples stay, labelled as courses; the only study-tools example is `paramatāyā'ti`. Add no other examples.
  → verify: `grep -n -i "key sentence\|class_\|bpc\|ipc" C/kamma/edits/common.md` shows only labelled courses examples; `grep -c "strong evidence for" C/kamma/edits/common.md` = 1; `grep -c "No line numbers" C/kamma/edits/common.md` = 0; the sibling note is in the first lines.
- [x] 1.3 Rewrite `C/kamma/edits/guide.md` as local: opening line "Read `common.md` first; this file adds what is specific to this repo", then Scope, Places, exercise sync, main↔Extra move, Steps 1–7 with course commands, "Rules in AGENTS.md" (unchanged, incl. the no-line-numbers link). Remove "Rule copied from the audit guide".
  → verify: each row of the 1.1 table is found in its target file (grep one distinctive phrase per row); `grep -c "strong evidence for" C/kamma/edits/guide.md` = 0.
- [x] 1.4 `C/kamma/audit/audit-guide.md` step 2: replace the owner-rule text with one line "DPD example (owner rule): see `kamma/edits/common.md` → Rules", keep the `dpd_lookup.py --sentence` command and the `inflections` hint, remove "(also in … keep in sync)".
  → verify: `grep -rn "strong evidence for\|keep in sync" C/kamma --include='*.md' | grep -v -E "archive|draft|threads"` shows only `kamma/edits/common.md`.
- [x] 1.5 `C/kamma/edits/learnings.md`, `improvements.md`: repo-neutral headers; each entry names its repo; the improvements header adds the sibling-skill note ("both" for improvements that may affect both skills).
  → verify: `cat` both; no course-only words in the headers.
- [x] 1.6 Phase check: every backtick path in `common.md` and C `guide.md` exists from C's root; every command flag appears in the script's `--help`.
  → verify: a loop over the extracted paths prints no MISSING; `--help` outputs pasted here, flags checked against them.

## Phase 2 — Study-tools side (S) — *Fast*

- [x] 2.1 Symlinks in S: `kamma/edits/common.md`, `learnings.md`, `improvements.md` → `../../../../dpd-pali-courses/kamma/edits/<same name>`; `git -C S add` them (stage only; no commit).
  → verify: `readlink -f` resolves all three; `git -C S ls-files -s kamma/edits/` shows 120000; `test -e S/kamma/edits/common.md` (the audit guide's pointer resolves in S).
- [x] 2.2 SBS command check, from S's root, read-only (never `--apply`):
  - `sbs_1`: take the first bold word of `docs/6-pali-class/sbs-per-analysis/per-03-homage-to-the-buddha.md`; run `uv run python kamma/edits/scripts/sbs_sync.py find "<word>" --group sbs_1`, then `show "<headword from find>" --group sbs_1`.
  - `sbs_2`: `find "bhagavā" --group sbs_2`; take the first row returned; `show` it.
  - `discourses`: the first bold word of `docs/6-pali-class/suttas/sn-22/22-12.md`; `find` + `show` with `--group discourses`.
  - Dry runs (no `--apply`) of `set`, `replace`, `move`, `clear` on one row per group, using that row's current values (a no-op `set` to the same value; `replace` old→old; `move`/`clear` dry run only). `restore`: `--help` only.
  - Read the touched rows with `sqlite3 -json /Users/deva/Documents/dpd-db/dpd.db "select * from sbs where id in (…)"` before and after.
  Paste all outputs below under "SBS check".
  → verify: each command exits 0 and returns the expected row; before/after JSON identical. A misfit: note it for 2.3 and add a line to `improvements.md` ("study-tools: …").
- [x] 2.3 Write `S/kamma/edits/guide.md` (local), contents per spec item 5: opening line; Scope; Places; repo rules (TSV → regenerate → commit together; `scripts/sbs_check.py <path> --since <rev>` per/sutta specifics; pointer to `kamma/tech.md` → Pātimokkha Data); Steps 1–7 with S commands (`scripts/verify_key.py`, `scripts/check_sutta_links.py`, `scripts/sbs_check.py`, the `sbs_sync.py` commands confirmed in 2.2, with `--group`); "Rules in AGENTS.md" links (data preservation, clean Markdown, no line numbers, chant names without spaces). No "pending decisions" section.
  → verify: every backtick path `test -e` from S's root; every flag appears in `--help`; `git -C S check-ignore -v kamma/edits/guide.md` prints nothing.
- [x] 2.4 Skill `S/.claude/skills/edit-all/SKILL.md` (create folders): frontmatter `name: edit-all` and the description from spec item 8; body: "Read `kamma/edits/guide.md` and follow it. It says which other files to read and what to do."
  → verify: `git -C S check-ignore -v .claude/skills/edit-all/SKILL.md` shows the `.claude` rule; the body line equals C's (`diff <(tail -1 …) <(tail -1 …)` empty); `md5` of C's skill unchanged from before the thread.
- [x] 2.5 Phase check: `git -C S check-ignore -v kamma/edits/handoff.md kamma/edits/history/x kamma/edits/backups/x` → all ignored; `git -C S check-ignore kamma/edits/guide.md kamma/edits/common.md kamma/edits/learnings.md kamma/edits/improvements.md` → none ignored.
  → verify: paste the output.

## Phase 3 — AGENTS.md, README, final checks — *Fast*

- [x] 3.1 `C/AGENTS.md`: Course Edits — shared `common.md` / `learnings.md` / `improvements.md` live here and are symlinked into study-tools; guide and skill are local; when improving the skill, check the sibling (see `common.md`). Course Audits — the SBS-rules pointer names `kamma/edits/common.md`. Leave "No line numbers" untouched.
  → verify: `git -C C diff AGENTS.md` shows only these lines.
- [x] 3.2 `S/AGENTS.md`: new `## Pali-class Edits` after Material Audits (routing to the `edit-all` skill and `kamma/edits/guide.md`; `common.md`, learnings, improvements live in dpd-pali-courses and are symlinked; skill is local; sibling reminder). Project Principles: add "No line numbers in lasting documents" (adapted from C's: pali-class files change, so name the file and, if needed, the chant/sutta, word or quoted text).
  → verify: `git -C S diff AGENTS.md` shows only these; `readlink S/CLAUDE.md` = `AGENTS.md`.
- [x] 3.3 `S/README.md`: one line for `kamma/edits/` next to the `kamma/audit/` entry.
  → verify: `git -C S diff README.md` shows one added line.
- [x] 3.4 Final verification, both repos:
  - `grep -Rn "strong evidence for" kamma/ | grep -v -E "archive|draft|scratch|threads"` in each repo → only `kamma/edits/common.md`;
  - every path in `common.md`, both `guide.md` files and both skills resolves;
  - `grep -c "No line numbers" C/kamma/edits/common.md` = 0; `grep -c "No line numbers" S/AGENTS.md` = 1;
  - `head -10 S/kamma/edits/common.md` shows the sibling note;
  - `git status --short` in both repos lists only the intended files;
  - draft one commit message per repo here.
  → verify: outputs pasted here. Manual (owner): `edit-all` appears in a new S session's skill list.

## Phase 4 — Owner read-through, then re-review — *Pro*

Added 2026-11-28 after the first review (PASSED, see `review.md`). The owner reads the instructions in full and discusses adjustments with the agent; changes are made only as the owner decides.

- [x] 4.1 Owner read-through, with discussion, of: C `kamma/edits/common.md`, C `kamma/edits/guide.md`, S `kamma/edits/guide.md`, both `edit-all` skills, `learnings.md` / `improvements.md` headers, the AGENTS.md sections (C Course Edits / Course Audits; S Pali-class Edits, no-line-numbers principle), C `kamma/audit/audit-guide.md` step 2. Log each agreed change here (file, what, why).
  - Owner point 3 — `common.md` → Start of session 3, Drop: was "reset `handoff.md` to the template (keep Postponed and Noticed lines)"; now "remove only the open request: reset the top block to "Nothing open." (the rest of `handoff.md` stays as it is)". Why: the old wording read as resetting the whole handoff when dropping one item.
  - Owner point — `common.md`: new section "Model" after Owner gate (skill runs on Sonnet; agent suggests Pro for a grammatical question, an unclear point or a proposed edit that does not make sense grammatically; on agreement writes the handoff and stops; Pro only decides, changes no files or SBS rows, suggests switching back; fast session does the work). Handoff template: new field "Decision for Pro (question / decision)". Why: owner wants the cheap model to do the work and the advanced model only for decisions. Then removed "never switch without the owner's agreement" (only the owner can switch models).
  - Owner point — C `AGENTS.md` and S `AGENTS.md` opening line: "…your baseline global instructions `~/.claude/CLAUDE.md`." → "Apply these in addition to your global instructions." Why: the Claude-specific path confuses non-Claude agents and means nothing to other cloners; every agent loads its own global file anyway (on this machine all four are symlinks to `~/.agents/AGENTS.md`). Outside the original scope; added at the owner's request.
  - Owner point — C `AGENTS.md` and S `AGENTS.md` → Pre-Completion Validation: removed "Sync Tracking" (no sync registry or Russian/DPS exporters in either repo; copied from dpd-db); Research "Always perform Google Search…" → "Search the web for framework/OS quirks."; Verification "Readme MUST be updated." → "Update the README when a regularly run script is added or changed (see Script Registry)." Steps 1–5 unchanged. Why: the section was copied from dpd-db; one line did not apply, two were overbroad or tool-specific. Outside the original scope; added at the owner's request.
  - Side output (not part of this thread's commits): owner asked for a draft for a future S thread on clean Markdown and the reserved ` / ` cell break → new `S/kamma/draft/7-clean-markdown.md` (survey, design, owner decisions, verification). Tracked folder in S; the owner decides when to commit it.
- [x] 4.2 Re-check after the changes: the 3.4 checks again (paths resolve, flags in `--help`, "strong evidence for" only in `common.md`, no line numbers, `git status` in both repos lists only intended files).
  - Result 2026-11-28: "strong evidence for" only in `kamma/edits/common.md` (once, both repos' view); no "keep in sync". "No line numbers": 0 in `common.md`, 1 in S `AGENTS.md`. Paths: all resolve except the expected ones (runtime `backups/` / `history/` / S `handoff.md`, filename templates, courses example paths seen from S, bare names that resolve from `kamma/edits/`, S `sbs-per-analysis/` and `suttas/` relative to `docs/6-pali-class/`, `sbs_index.csv` = dpd-db `shared_data/sbs_csvs/`). `sbs_sync.py find`/`clear` `--help` show `--group`/`--apply` (from S). C skill md5 unchanged (`2f04c61c…`). `git status`: C = intended files plus `kamma/audit/bpc-key-audit.md` (someone else's); S = intended files plus `kamma/draft/7-clean-markdown.md` (side output, owner commits separately).
- [x] 4.3 Fresh `/kamma:3-review` of the whole thread; it replaces `review.md`. Only then `/kamma:4-finalize`.
  - Result 2026-11-28: PASSED. One minor fixed (S guide → Places, sutta page names the full text at the top of the page); four nits then fixed at the owner's request (see `review.md`).

Changes made before this phase, during the first review (already in `review.md`): `--group` in shared `sbs_sync.py` commands; exercise row in courses Locate; "Verify files" title; handoff resume / postpone / drop.

## Coverage

| Old guide | Target |
| --- | --- |
| Intro (single home, entry point) | guide (entry point kept; 'single home' sentence dropped, now common+guide) |
| Scope: English folders only | guide |
| Scope: One edit = one owner request | common |
| Scope: Never write DPD headwords / SBS only part written | common |
| Scope: Use this guide for | guide |
| Scope: Edits come in large numbers, read four files | common (Start of session) |
| Start of session 1–4 | common |
| Places: intro, 6-row table, lesson-page 0/409, generated | guide |
| Exercise sync (+ BPC, IPC bullets) | guide |
| SBS sync: general procedure, find/show/replace/set/move/clear, dry run, owner approval | common |
| SBS sync: `class_*`, `class_anki`, `check <key file> --since <rev>` | guide ('SBS sync, courses') |
| SBS write safety | common |
| Not in SBS (+ `abhinanduṃ`) | common |
| Analysis and translation tell one story (+ 3 bullets, `vo` case) | common |
| Moving an item between main and Extra (steps 1–4) | guide |
| Rule copied from the audit guide: DPD example | common (audit guide now points there) |
| Rules in AGENTS.md (8 bullets) | guide |
| Owner gate (2 paragraphs) | common |
| Steps 1, 2, 3, 4, 7 (generic text) | common; guide adds course specifics for 1, 2, 3 |
| Steps 5, 6 (generic text, backup guard) | common; guide adds `verify_key.py`, `--class/--source`, `check` |
| Record (4 bullets incl. restore) | common |
| Handoff (template, marker) | common |
| Learnings | common |
| Improvements | common |

New: Quotative `ti` rule → common. Checked by script: one distinctive phrase per row found in its target; `strong evidence for` once (common), 0 in guide.

## SBS check

Run 2026-11-28 from S's root, read-only. Rows: sbs_1 = 465 (found with `find handa`, the first Pāli word of per-03; its bold text is translation), sbs_2 = 2794 (first row of `find bhagavā`), discourses = 4127 (first row of `find "rūpaṃ, bhikkhave, aniccaṃ"`, sn-22/22-12). `sqlite3 -json` of rows 465, 4922, 2794, 34108, 4127, 56770 before and after the first batch, and of 465, 2794, 4127, 1 before and after the `move` batch: `cmp` IDENTICAL both times.

Result: `find`, `show`, `set`, `replace`, `clear`, `move` (all with `--group` where they take it) work on `sbs_1`, `sbs_2`, `discourses`; `restore` `--help` only. `set` and `replace` take no `--group`: use the group's field names (`sbs_source_1`, `discourses_source`, …). `move` refuses a destination that already has data in the group (exit 1, needs `--force`): a no-op, not a misfit. `replace` with `--field` lists every row of that source, not only the page's rows.

~~~
$ show 465 --group sbs_1
465 | akhema | adj
   sbs_source_1: Thai
   sbs_example_1: handa mayaṃ khema-<b>akhema</b>-saraṇa-gamana-paridīpikā-gāthāyo / bhaṇāmase
   sbs_chant_pali_1: Khem'ākhema-saraṇa-gamana
   sbs_chant_eng_1: Going to True and False Refuges
   sbs_chapter_1: Verses
exit=0

$ show 2794 --group sbs_2
2794 | atha 1 | ind
   sbs_source_2: SNP16
   sbs_sutta_2: maṅgalasuttaṃ / cūḷavaggo 4
   sbs_example_2: <b>atha</b> kho aññatarā devatā abhikkantāya rattiyā abhikkantavaṇṇā kevalakappaṃ jetavanaṃ obhāsetvā yena bhagavā ten'upasaṅkami
   sbs_chant_pali_2: Maṅgala-sutta
   sbs_chant_eng_2: The Discourse on Blessings
   sbs_chapter_2: Protective Recitations
exit=0

$ show 4127 --group discourses
4127 | anicca 1 | adj
   discourses_source: SN22.12
   discourses_sutta: aniccasuttaṃ
   discourses_example: rūpaṃ, bhikkhave, <b>aniccaṃ</b>, vedanā aniccā, saññā aniccā, saṅkhārā aniccā, viññāṇaṃ aniccaṃ.
exit=0

$ set 465 sbs_source_1=Thai
465 | akhema | adj
   sbs_source_1: 'Thai'
               → 'Thai'
-- dry run, add --apply to write
exit=0

$ set 2794 sbs_source_2=SNP16
2794 | atha 1 | ind
   sbs_source_2: 'SNP16'
               → 'SNP16'
-- dry run, add --apply to write
exit=0

$ set 4127 discourses_source=SN22.12
4127 | anicca 1 | adj
   discourses_source: 'SN22.12'
                    → 'SN22.12'
-- dry run, add --apply to write
exit=0

$ replace Thai Thai --field sbs_source_1 --source Thai
465 | akhema | adj
   - 'Thai'
   + 'Thai'
936 | accanta 1 | adj
   - 'Thai'
   + 'Thai'
2004 | aṇṇava | masc
   - 'Thai'
   + 'Thai'
2569 | attānaṃ | masc
   - 'Thai'
   + 'Thai'
3666 | ananta | adj
   - 'Thai'
   + 'Thai'
4292 | anīgha 1 | adj
exit=0

$ replace SNP16 SNP16 --field sbs_source_2 --source SNP16
2433 | atta 1.1 | masc
   - 'SNP16'
   + 'SNP16'
2794 | atha 1 | ind
   - 'SNP16'
   + 'SNP16'
23432 | khantī | fem
   - 'SNP16'
   + 'SNP16'
28899 | ñātaka 1 | masc
   - 'SNP16'
   + 'SNP16'
32107 | dassana 2 | nt
   - 'SNP16'
   + 'SNP16'
34631 | dhamma 1.06 | masc
exit=0

$ replace SN22.12 SN22.12 --field discourses_source --source SN22.12
4127 | anicca 1 | adj
   - 'SN22.12'
   + 'SN22.12'
13539 | itthatta 1 | nt
   - 'SN22.12'
   + 'SN22.12'
56770 | saṅkhāra 3 | masc
   - 'SN22.12'
   + 'SN22.12'
57393 | saññā 1 | fem
   - 'SN22.12'
   + 'SN22.12'
63798 | sutavant 1 | adj
   - 'SN22.12'
   + 'SN22.12'
71483 | hoti 1 | pr
exit=0

$ move 465 4922 --group sbs_1
!! 4922 already has sbs_1 data (use --force to overwrite):
4922 | anuppanna | pp
   sbs_source_1: DN22
   sbs_sutta_1: vibhaṅgasuttaṃ
   sbs_example_1: bhikkhu <b>anuppannānaṃ</b> pāpakānaṃ akusalānaṃ dhammānaṃ anuppādāya chandaṃ janeti vāyamati vīriyaṃ ārabhati cittaṃ paggaṇhāti padahati
   sbs_chant_pali_1: Ariy'aṭṭhaṅgika-magga
   sbs_chant_eng_1: The Noble Eightfold Path
   sbs_chapter_1: Teachings
exit=1

$ move 2794 34108 --group sbs_2
!! 34108 already has sbs_2 data (use --force to overwrite):
34108 | devamanussā | masc
   sbs_source_2: SN55.7
   sbs_sutta_2: veḷudvāreyyasuttaṃ
   sbs_example_2: arahaṃ sammāsambuddho vijjācaraṇasampanno sugato lokavidū anuttaro purisadammasārathi satthā <b>devamanussānaṃ</b> buddho bhagavā
   sbs_chant_pali_2: Buddh'ābhitthuti
   sbs_chant_eng_2: Homage to the Buddha
   sbs_chapter_2: Homage to the Triple Gem
exit=1

$ move 4127 56770 --group discourses
!! 56770 already has discourses data (use --force to overwrite):
56770 | saṅkhāra 3 | masc
   discourses_source: SN22.12
   discourses_sutta: aniccasuttaṃ
   discourses_example: rūpaṃ, bhikkhave, aniccaṃ, vedanā aniccā, saññā aniccā, <b>saṅkhārā</b> aniccā, viññāṇaṃ aniccaṃ.
exit=1

$ clear 465 --group sbs_1
CLEAR 465 | akhema | adj
   sbs_source_1: Thai
   sbs_example_1: handa mayaṃ khema-<b>akhema</b>-saraṇa-gamana-paridīpikā-gāthāyo / bhaṇāmase
   sbs_chant_pali_1: Khem'ākhema-saraṇa-gamana
   sbs_chant_eng_1: Going to True and False Refuges
   sbs_chapter_1: Verses
-- dry run, add --apply to write
exit=0

$ clear 2794 --group sbs_2
CLEAR 2794 | atha 1 | ind
   sbs_source_2: SNP16
   sbs_sutta_2: maṅgalasuttaṃ / cūḷavaggo 4
   sbs_example_2: <b>atha</b> kho aññatarā devatā abhikkantāya rattiyā abhikkantavaṇṇā kevalakappaṃ jetavanaṃ obhāsetvā yena bhagavā ten'upasaṅkami
   sbs_chant_pali_2: Maṅgala-sutta
   sbs_chant_eng_2: The Discourse on Blessings
   sbs_chapter_2: Protective Recitations
-- dry run, add --apply to write
exit=0

$ clear 4127 --group discourses
CLEAR 4127 | anicca 1 | adj
   discourses_source: SN22.12
   discourses_sutta: aniccasuttaṃ
   discourses_example: rūpaṃ, bhikkhave, <b>aniccaṃ</b>, vedanā aniccā, saññā aniccā, saṅkhārā aniccā, viññāṇaṃ aniccaṃ.
-- dry run, add --apply to write
exit=0

$ restore --help
usage: sbs_sync.py restore [-h] [--apply] backup

positional arguments:
  backup      backup file, e.g. kamma/edits/backups/….json

options:
  -h, --help  show this help message and exit
  --apply
exit=0


$ move 465 1 --group sbs_1
FROM 465 | akhema | adj
   sbs_source_1: Thai
   sbs_example_1: handa mayaṃ khema-<b>akhema</b>-saraṇa-gamana-paridīpikā-gāthāyo / bhaṇāmase
   sbs_chant_pali_1: Khem'ākhema-saraṇa-gamana
   sbs_chant_eng_1: Going to True and False Refuges
   sbs_chapter_1: Verses
TO   1 | a 1.1 | letter
-- dry run, add --apply to write
exit=0

$ move 2794 1 --group sbs_2
FROM 2794 | atha 1 | ind
   sbs_source_2: SNP16
   sbs_sutta_2: maṅgalasuttaṃ / cūḷavaggo 4
   sbs_example_2: <b>atha</b> kho aññatarā devatā abhikkantāya rattiyā abhikkantavaṇṇā kevalakappaṃ jetavanaṃ obhāsetvā yena bhagavā ten'upasaṅkami
   sbs_chant_pali_2: Maṅgala-sutta
   sbs_chant_eng_2: The Discourse on Blessings
   sbs_chapter_2: Protective Recitations
TO   1 | a 1.1 | letter
-- dry run, add --apply to write
exit=0

$ move 4127 1 --group discourses
FROM 4127 | anicca 1 | adj
   discourses_source: SN22.12
   discourses_sutta: aniccasuttaṃ
   discourses_example: rūpaṃ, bhikkhave, <b>aniccaṃ</b>, vedanā aniccā, saññā aniccā, saṅkhārā aniccā, viññāṇaṃ aniccaṃ.
TO   1 | a 1.1 | letter
-- dry run, add --apply to write
exit=0
~~~

## Final verification (3.4, 2026-11-28)

- `strong evidence for`: once in each repo's view, `kamma/edits/common.md` (S via symlink, `grep -R`); no "keep in sync" left.
- All backtick paths resolve in both repos; only `kamma/edits/backups/`, `history/`, `history/YYYYMMDD_NN_slug.md` are absent (gitignored runtime paths / filename template).
- `No line numbers`: 0 in `common.md`, 1 in S `AGENTS.md`. Sibling note visible via S symlink.
- S: three links staged (120000); `guide.md`, `AGENTS.md`, `README.md` unstaged; `.claude/skills/edit-all/SKILL.md` ignored by `.claude`. C skill md5 unchanged (`2f04c61c…`).
- Smoke (no Python or docs changed): S `scripts/verify_key.py` ran to its summary with 0 findings; C `verify_key.py` ran, summary printed (exit code not captured through `tail`).
- Not in this thread: `kamma/audit/bpc-key-audit.md` is modified in C by someone else; left untouched.
- Manual (owner): `edit-all` appears in a new S session's skill list.

### Draft commit messages

C: `docs: split the edit guide into shared common.md and a local guide`
  (new `kamma/edits/common.md`; guide.md local; audit-guide step 2 points to common.md; neutral learnings/improvements headers; AGENTS.md Course Edits/Audits, tool-neutral opening line, Pre-Completion lines fitted to this repo)
  Stage only: `AGENTS.md`, `kamma/audit/audit-guide.md`, `kamma/edits/{common,guide,improvements,learnings}.md`, `kamma/threads/20261128_shared_edit_guide/`.

S: `docs: add pali-class edit guide, shared edit rules and skill routing`
  (symlinks `kamma/edits/{common,learnings,improvements}.md`; new local `kamma/edits/guide.md`; AGENTS.md Pali-class Edits, no-line-numbers principle, tool-neutral opening line, Pre-Completion lines fitted to this repo; README line)
  Stage: the three already-staged links plus `kamma/edits/guide.md`, `AGENTS.md`, `README.md`.
