# Spec: BPC audit [TODO] items — content fixes

## Overview
`kamma/audit/bpc-audit.md` has five `[TODO]` markers left by the owner. This thread implements the four content TODOs in `docs/bpc/`, `docs/bpc_ex/` and `docs/bpc_key/`, then deletes their four rows from the audit. The fifth (`<br>` / `{: … }` markup, bullet under "Decisions for the owner") is deferred to its own thread (owner decision, 2026-11-13) and stays in the audit untouched.

## What it should do

### 1. Transitive example uses a neuter noun (audit §A, row `class_5/5_trans.md:15`)
*puppha* is neuter; neuters are taught only in class 9. Replace it with DN31.13 (simplified) `mitto saggassa maggaṃ ācikkhati` — masculine subject, transitive present verb, masculine -a accusative object (owner choice). DPD text (`ācikkhati 2`, source DN31.13): `pāpā nivāreti kalyāṇe niveseti assutaṃ sāveti saggassa maggaṃ ācikkhati`; the subject in the passage is *mitto* (the friend who points out what is good). Three places change:

- `docs/bpc/class_5/5_trans.md`
  - line 15 → `mitt**o** saggassa magg**aṃ** ācikkhati ([DN31.13](https://s.dhamma.gift/dn/dn31/index.html) simpl)`
  - line 17 → `A friend points out the path to heaven.`
- `docs/bpc_ex/5_class.md`, exercise 29 (currently lines 346–354): header → `29. [DN31.13](https://s.dhamma.gift/dn/dn31/index.html) (simpl) <br>mitto saggassa maggaṃ ācikkhati`; word rows `mitto`, `saggassa`, `maggaṃ`, `ācikkhati` with empty cells (no `nt.` hints); the table header, separator and trailing `| |` line stay.
- `docs/bpc_key/5_class.md`, exercise 29 (currently lines 374–383): same header; word rows:
  ```
  | mitto | noun | masc.nom.sg | a friend | √mitt･1 a (be friendly) |
  | saggassa | noun | masc.gen.sg | of heaven; to heaven | √sar･1 a (shine) |
  | maggaṃ | noun | masc.acc.sg | the path; the way | √magg･1 a (seek, search) |
  | ācikkhati | verb | pr.3rd.sg | points out; shows | √cikkh･1 a (show, tell) |
  ```
  bold translation → `**A friend points out the path to heaven.**`
  Roots from DPD: `mitta 1` √mitt 1 a "be friendly"; `sagga 1.2` √sar 4 (group 1, a) "shine"; `magga` √magg 1 a "seek, search"; `ācikkhati` √cikkh 1 a "show, tell". Format `√root･<group> <sign> (<meaning>)` as in existing key rows (`√cikkh･1 a (show, tell)` bpc_key/13_class.md:555; `√sar･1 a (remember)` bpc_key/10_class.md:316; `√mitt･1 a (be friendly)` in the Hindi key mirror).

### 2. "cathouse" (audit §I, row `class_2/2_alphabet.md:60`)
`ca**th**ouse` → `boa**th**ouse` (owner choice). Nothing else in the cell changes.

### 3. "Substantives (guṇanāma)" → "Possessives (atthyattha)" (audit §I, row `class_6/4_subst.md:1`)
Owner choice. Rationale: DPD tags -vant/-mant words as adj (192) or masc (33), never as a separate class. *atthyattha* is a DPD headword ("(gram) secondary derivative denoting endowment, possession") and the course's own IPC term (`docs/ipc/class_25/4_taddh.md:29` "atthy'attha (possession)"; `docs/ipc/class_26/1_having.md:5` "Having & Possessing (atthyatthataddhita)", which covers `mant` and `vant`). *guṇanāma* clashes with class 11, where it means "adjective". *tadassatthi* was considered and rejected: it is not a DPD headword or dictionary term.

Changes in `docs/bpc/class_6/4_subst.md`:
- line 1 → `# Possessives (atthyattha)`
- line 3 → `Possessives are formed by taking a noun and adding a suffix at the end.[^18]`
- line 5 (footnote 18, full replacement) → `[^18]: Traditional grammar counts -vant / -mant among the *atthyattha* (possession) secondary derivatives. English grammars often call these words **possessive adjectives**. The term *guṇanāma* is used for ordinary adjectives (see class 11).`
- line 17: `Substantives are formed` → `Possessives are formed`
- line 37: `When a substantive stands alone` → `When a possessive stands alone`
- line 47: `A substantive can also` → `A possessive can also`

Navigation: `docs/bpc/index.md:48` and `docs/bpc/class_6/index.md:6` are regenerated from the H1 by `uv run python scripts/generate_indexes.py`; `mkdocs.yaml` (gitignored) by `uv run python scripts/generate_mkdocs_yaml.py` (titles come from H1, `generate_mkdocs_yaml.py:56`).

### 4. class_11/4_abl_sep.md:3 (audit §I, follows item 3)
`can be added to any noun or adjective or substantive` → `can be added to any noun or adjective`. Possessives are adjectives or nouns, so no third item is needed.

### 5. Audit clean-up
Delete the four table rows from `kamma/audit/bpc-audit.md` whose Location is `class_5/5_trans.md:15` (§A), `class_2/2_alphabet.md:60`, `class_6/4_subst.md:1`, `class_11/4_abl_sep.md:3` (§I). The `<br>` bullet under "Decisions for the owner" stays as is.

## Assumptions & uncertainties
- Verified from source/DB on 2026-11-13: every quoted line; the DPD rows and root groups; an exhaustive grep showing each target string occurs only in `docs/bpc*` and `docs/bpc_hi*`; nav titles generated from H1; `atthyattha` DPD headword; `tadassatthi` only a deconstructor entry (`tada + satthi`) in DPD's lookup table, no headword.
- The DN31 link follows the mn/dn page-per-sutta rule; `check_sutta_links.py` confirms it.
- The audit Summary counts already disagree with the rows (owner-approved fixes were removed earlier; e.g. §I has 8 rows vs 19 counted). Left unchanged.
- Line numbers were correct on 2026-11-13; if they shifted, match on the quoted text.

## Constraints
- Never remove data from `docs/` beyond the listed replacements. No raw HTML added; the existing `<br>` in exercise headers stays (deferred thread).
- `uv run python scripts/verify_key.py` must exit 0 (bpc_ex/bpc_key touched).
- No commit; prepare a draft commit message only.

## How we'll know it's done
- `grep -rn "pupph\|okiranti\|ca\*\*th\*\*ouse" docs/bpc docs/bpc_ex docs/bpc_key` → no output.
- `grep -rni "substantive" docs/bpc` → no output.
- `uv run python scripts/verify_key.py` exits 0; `uv run python scripts/check_sutta_links.py docs/bpc` (and `docs/bpc_ex`, `docs/bpc_key`) exits 0.
- `git diff --stat` lists only: `docs/bpc/class_2/2_alphabet.md`, `docs/bpc/class_5/5_trans.md`, `docs/bpc/class_6/4_subst.md`, `docs/bpc/class_11/4_abl_sep.md`, `docs/bpc/index.md`, `docs/bpc/class_6/index.md`, `docs/bpc_ex/5_class.md`, `docs/bpc_key/5_class.md`, `kamma/audit/bpc-audit.md`.
- `grep -c "\[TODO\]" kamma/audit/bpc-audit.md` → 1.

## What's not included
- `<br>` / `{: … }` replacement (separate thread).
- `docs/bpc_hi*` Hindi mirrors (out of scope; they keep the old text).
- IPC's general use of "substantive" (= noun) in ipc classes 19, 25, 27, 28.
- Updating the audit Summary counts.
- `kamma/threads/20261113_ipc_reaudit/` (untracked, another session's work).
