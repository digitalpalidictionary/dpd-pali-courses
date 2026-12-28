# Shared edit guide: common.md in dpd-pali-courses, local guide + skill in study-tools

**Source draft:** `../sasanarakkha/study-tools/kamma/draft/6-edit-guide.md` (handoff 6; handoffs 1–5 are done).
**Thread home:** `dpd-pali-courses/kamma/threads/` (this repo owns the shared files). The thread also edits `../sasanarakkha/study-tools` (owner allowed changes in both repos).
Paths below: `C/` = `/Users/deva/Documents/dpd-pali-courses`, `S/` = `/Users/deva/Documents/sasanarakkha/study-tools`.

## Overview

C has one edit guide (`C/kamma/edits/guide.md`) plus a local `edit-all` skill. S has none; its edit rules are spread across AGENTS.md → Material Audits, `kamma/tech.md` → Pātimokkha Data, the audit files and archived threads. Much of C's guide is not course-specific. This thread splits it into a shared, repo-neutral `C/kamma/edits/common.md` (symlinked into S), a local `kamma/edits/guide.md` in each repo, and a local one-line `edit-all` skill in each repo. `learnings.md` / `improvements.md` are shared through symlinks too.

## Current state (verified 2026-11-28)

- Both working trees are clean.
- `C/kamma/edits/`: `guide.md` (130 lines), `learnings.md`, `improvements.md` (headers only, no entries), `handoff.md` (gitignored), `scripts/`. Gitignored in C: `.claude/`, `kamma/edits/{handoff.md,history/,backups/}`.
- `C/.claude/skills/edit-all/SKILL.md`: frontmatter `name: edit-all`, a course description, one body line ("Read `kamma/edits/guide.md` and follow it. It says which other files to read and what to do.").
- `S/kamma/edits/` holds only `scripts` (symlink → `../../../../dpd-pali-courses/kamma/edits/scripts`) and `backups/`. `S/.gitignore` already ignores `.claude`, `kamma/edits/handoff.md`, `kamma/edits/history/`, `kamma/edits/backups/`; `git check-ignore` confirms `guide.md` and `common.md` are not ignored.
- `S/kamma/audit/audit-guide.md` is a tracked symlink to `C/kamma/audit/audit-guide.md`.
- **The DPD example rule text exists twice:** `C/kamma/edits/guide.md` → "Rule copied from the audit guide" and `C/kamma/audit/audit-guide.md` → Process step 2, each with a "keep in sync" note. `grep "strong evidence for"` finds nothing else outside archives/drafts.
- **No other duplicates:** the SBS-sync and gloss-vs-translation rules added in `5076c9f5` now live only in C's guide; the audit guide does not carry them, and C's AGENTS.md → Course Audits points to the guide.
- `S/kamma/audit/prompt.md` no longer exists. The archived `C/kamma/archive/audit/prompt-for-re-check.md` is not used (owner, 2026-11-28; see Not included).
- `kamma/edits/scripts/sbs_sync.py`: `show`/`find`/`set`/`replace`/`move`/`clear` take `--group`; the script defines groups `class`, `sbs_1`, `sbs_2`, `discourses`. `check` compares `class_*` rows only; S uses `scripts/sbs_check.py` for that comparison.
- S commands exist: `scripts/verify_key.py [--folder per|sutta|pat|tsv|all] [--dpd [PATH]] [--report REPORT]`, `scripts/sbs_check.py <path> [--since REV] [--only …] [--index …]`, `scripts/check_sutta_links.py`, `scripts/pat_preprocessing.sh` (run by the pre-commit hook `patimokkha-regen` when the TSV is committed). dpd-db reads the TSV in `scripts/work_with_csv/pat_for_anki.py`.
- **Pending decisions from handoffs 3–5:** checked 2026-11-28 in the archived handoff/review files of `20261127_dpd_example_rule`, `20261127_sbs_check`, `20261128_sbs_sync_preexisting` and `20261127_epub_alignment`: none open for the guide. Their settled rules (DPD example rule, stub-row rule, `sbs_check.py --since`, `sbs_sync.py --group` with backup, `pat_*` untouched, quotative `'ti`) go into the files below. Their open content items (`22-33` `no` dat vs gen, `35-247` ID, `abhikaṅkhata` DPD suggestion, audit overlaps, parser gaps) stay where they are tracked.

## What it should do

1. **`C/kamma/edits/common.md` (new, repo-neutral).**
   - Opens with the **sibling-skill note**: the `edit-all` skill exists in two repos (dpd-pali-courses, study-tools). When you improve either skill — its local guide too, not only `common.md` — consider whether the sibling needs the same change, and log it in `improvements.md`.
   - Start of session, Owner gate, Steps skeleton; Rules: SBS sync (general procedure), SBS write safety, Not in SBS, Analysis and translation tell one story, **DPD example (owner rule)**, **Quotative `ti`**; Record / Handoff / Learnings / Improvements.
   - Wording: "the text sentence", "the SBS group of the text" instead of "key sentence" / `class_*`. Keep the courses examples (`abhinanduṃ`, `vo`); the only study-tools example is `paramatāyā'ti` in the `ti` rule.
   - **Quotative `ti` (owner, 2026-11-28):** `ti` is always sandhi `iti > ti`, written `X'ti` (`paramatāyā'ti`), never `X ti` / `X' ti`. A table never has its own `| ti |` row: `'ti` joins the cell of the word before it (`| paramatāyā'ti |`, as `| phāsuvihāro cā'ti |`); merging deletes the `ti` row, so a fix is an owner-approved edit. SBS examples follow the same rule. Open S instances: `S/kamma/archive/20261127_epub_alignment/plan.md` task 7.3.
   - **Not** in `common.md`: "No line numbers in lasting documents" (stays in AGENTS.md).
2. **C local `guide.md`**: opens "Read `common.md` first; this file adds what is specific to this repo"; keeps Scope, Places (bpc/ipc), exercise sync, main↔Extra move, Steps with course commands, and "Rules in AGENTS.md" (unchanged, including the no-line-numbers link). Coverage table (in plan.md): every rule sentence of the old guide lands in exactly one of the two files.
3. **Audit guide** step 2: the owner-rule text becomes a one-line pointer to `kamma/edits/common.md` → Rules; the `dpd_lookup.py --sentence` command and the `inflections` hint stay; both "keep in sync" notes go.
4. **`learnings.md` / `improvements.md`**: repo-neutral headers; each entry names its repo. The improvements header carries the sibling-skill note; an improvement that may affect both skills says "both".
5. **S local `kamma/edits/guide.md`** (tracked):
   - Scope: `docs/6-pali-class/sbs-per-analysis/`, `docs/6-pali-class/suttas/`, `data/patimokkha_word_by_word.tsv` (and through it `bhikkhu-patimokkha/`). Other folders out of scope (owner).
   - Places: per page (row, Pāli line, bold translation, chant titles); sutta page (row with `ID` and Construction, Pāli paragraph, translation; stub pages SN 12, 43, 45, 46, 47 have only `ID` + word rows with empty analysis — future work, not errors; when a stub row gets its analysis, the `ID` headword and its DPD example settle POS and gloss); TSV is the source, pat pages are generated (`patimokkha-regen` hook / `scripts/pat_preprocessing.sh`), never hand-edited; dpd-db reads the TSV directly, so a Pātimokkha change is complete after TSV edit + regeneration, no SBS sync; SBS groups `sbs_1`/`sbs_2` (per) and `discourses` (sutta), with no translation columns; `pat_*` is not this repo's data, never touched; audit files are not edit places.
   - Repo rules: TSV → regenerate → commit together; per/sutta specifics of `scripts/sbs_check.py <path> --since <rev>`. Point to `kamma/tech.md` → Pātimokkha Data rather than copy it.
   - Steps 1–7 with S commands, naming only the `sbs_sync.py` commands confirmed by the read-only check (item 6).
   - "Rules in AGENTS.md" links: data preservation, clean Markdown, no line numbers, chant names without spaces.
6. **SBS command check (in this thread).** Each `sbs_sync.py` subcommand the S guide names runs once read-only against S's groups (`--group sbs_1|sbs_2|discourses`, no `--apply`); `restore` by `--help` only. A misfit is stated in the guide and logged in `improvements.md` (no script changes here).
7. **S symlinks** (tracked, mode 120000): `kamma/edits/common.md`, `learnings.md`, `improvements.md` → `../../../../dpd-pali-courses/kamma/edits/…`. This also makes the audit guide's pointer resolve in S.
8. **S skill** `.claude/skills/edit-all/SKILL.md` (gitignored, local): description — use for any owner-requested change to pali-class material (`docs/6-pali-class/sbs-per-analysis`, `suttas`, the Pātimokkha TSV): a table row, Pāli line, translation, SBS sync of a change, and when applying approved audit fixes. Body: "Read `kamma/edits/guide.md` and follow it. It says which other files to read and what to do." C's skill unchanged.
9. **AGENTS.md:**
   - C → Course Edits: `common.md`, learnings and improvements live here and are symlinked into study-tools; guide and skill are local; when improving the skill, check the sibling. Course Audits: SBS-rules pointer names `kamma/edits/common.md`. "No line numbers" untouched.
   - S: new `## Pali-class Edits` after Material Audits (routing, symlink note, sibling reminder); Project Principles gains "No line numbers in lasting documents" (adopted from C).
10. **S README.md:** one line for `kamma/edits/` next to `kamma/audit/`.

## Assumptions & uncertainties

- `sbs_sync.py` read/dry-run commands work on `sbs_1`/`sbs_2`/`discourses` (handoff 5 used them from S); confirmed only by item 6.
- The `inflections` sentence in the audit guide's step 2 is an auditor hint and stays there.
- Learnings/improvements are empty now; sharing them moves no content.
- The symlinks need both repos side by side at their current paths (already true for the audit links).

## Constraints

- No `docs/`, TSV or DB writes (item 6 is read-only/dry-run). No new scripts, no script changes.
- No rule lost in either repo (coverage table); each rule lives in exactly one file.
- Repo-neutral wording in shared files. Clean Markdown. No line numbers in the guide files.
- No commits; the owner commits each repo.
- Execution model: Sonnet. Any decision not covered by the plan: stop and write it to `kamma/edits/handoff.md`; do not guess.

## How we'll know it's done

- Every path in `common.md`, both `guide.md` files and both skills resolves (`readlink -f` for links, `test -e` for paths); every command flag appears in its `--help`.
- `git check-ignore -v` in S: `handoff.md`, `history/`, `backups/` ignored; `guide.md` and the three links not ignored; `git ls-files -s` shows 120000 for the links after `git add`.
- `grep -rn "strong evidence for"` over `kamma/` (following symlinks, minus archive/draft/scratch) shows only `kamma/edits/common.md` in each repo; no "keep in sync" notes left.
- S AGENTS.md has the no-line-numbers principle; `common.md` does not.
- The sibling-skill note is in `common.md` and the `improvements.md` header, visible from S through the symlinks.
- The read-only `sbs_sync.py` runs on S groups are pasted into plan.md.
- Coverage table complete, no rule unmapped.
- `edit-all` appears in a new S session's skill list (owner, manual).

## What's not included

- Merging the two local guides.
- An audit-apply section: the archived `prompt-for-re-check.md` stays archived; its batch rules (confidence tiers, fork agents, applying without a per-row proposal) conflict with the owner gate. Approved audit rows go through the normal Steps.
- Fixing the open `ti` instances in S, or the open content items of threads 3–5.
- Other `docs/` folders in S.
