# Plan: BPC audit [TODO] items — content fixes

Spec: `kamma/threads/20261113_bpc_audit_todos/spec.md` (read it first; it holds the exact replacement strings and their sources).

## Architecture Decisions
- Content-only edits; no scripts or hooks. The `<br>` / `{: }` TODO is deferred to its own thread; its audit bullet is not touched.
- Nav titles are never hand-edited: they derive from the H1 via `scripts/generate_indexes.py` (tracked index.md files) and `scripts/generate_mkdocs_yaml.py` (gitignored `mkdocs.yaml`).
- Pāḷi term *atthyattha* (DPD headword; already used in IPC classes 25/26), not *tadassatthi* (not a dictionary term).
- New exercise headers keep the existing `<br>` so the file format stays consistent until the `<br>` thread.
- Out of scope: `docs/bpc_hi*`, IPC "substantive" wording, audit Summary counts (already stale), `kamma/threads/20261113_ipc_reaudit/` (untracked, not ours — do not touch).
- Line numbers were valid on 2026-11-13; if they shifted, locate by the quoted text.

## Phase 1 — Lesson, exercise and key edits

- [x] 1.1 Replace the transitive example (3 files)
  - `docs/bpc/class_5/5_trans.md`
    - line 15 `pupph**ā** tathāgatassa sarīr**aṃ** okiranti ([DN16.27](https://s.dhamma.gift/dn/dn16/index.html) simpl)` → `mitt**o** saggassa magg**aṃ** ācikkhati ([DN31.13](https://s.dhamma.gift/dn/dn31/index.html) simpl)`
    - line 17 `Flowers scatter down onto the body of the Tathagata.` → `A friend points out the path to heaven.`
  - `docs/bpc_ex/5_class.md` exercise 29 (lines 346–354): header → `29. [DN31.13](https://s.dhamma.gift/dn/dn31/index.html) (simpl) <br>mitto saggassa maggaṃ ācikkhati`; replace the 4 word rows (`pupphā | | nt. |…`, `tathāgatassa`, `sarīraṃ | | nt. |…`, `okiranti`) with:
    ```
    | mitto | | | | |
    | saggassa | | | | |
    | maggaṃ | | | | |
    | ācikkhati | | | | |
    ```
    Keep the empty header row, the `| --- |` separator and the trailing `| |` line.
  - `docs/bpc_key/5_class.md` exercise 29 (lines 374–383): same header; replace the 4 word rows with:
    ```
    | mitto | noun | masc.nom.sg | a friend | √mitt･1 a (be friendly) |
    | saggassa | noun | masc.gen.sg | of heaven; to heaven | √sar･1 a (shine) |
    | maggaṃ | noun | masc.acc.sg | the path; the way | √magg･1 a (seek, search) |
    | ācikkhati | verb | pr.3rd.sg | points out; shows | √cikkh･1 a (show, tell) |
    ```
    and `**Flowers are sprinkled on the dead body of the Tathāgata.**` → `**A friend points out the path to heaven.**`
    Note: `･` is U+FF65 (halfwidth katakana middle dot), the same character the existing key rows use — copy it from an existing row.
  → verify: `grep -rn "pupph\|okiranti" docs/bpc docs/bpc_ex docs/bpc_key` → no output; `uv run python scripts/verify_key.py` exits 0; `uv run python scripts/check_sutta_links.py docs/bpc`, `… docs/bpc_ex`, `… docs/bpc_key` each exit 0.

- [x] 1.2 Replace "cathouse"
  - `docs/bpc/class_2/2_alphabet.md:60`: `ca**th**ouse` → `boa**th**ouse` (nothing else in the cell changes).
  → verify: `grep -n "boa\*\*th\*\*ouse" docs/bpc/class_2/2_alphabet.md` → line 60; `grep -rn "ca\*\*th\*\*ouse" docs/bpc` → no output.

- [x] 1.3 Rename "Substantives" to "Possessives (atthyattha)"
  - `docs/bpc/class_6/4_subst.md`:
    - line 1 → `# Possessives (atthyattha)`
    - line 3 → `Possessives are formed by taking a noun and adding a suffix at the end.[^18]`
    - line 5 (whole line) → `[^18]: Traditional grammar counts -vant / -mant among the *atthyattha* (possession) secondary derivatives. English grammars often call these words **possessive adjectives**. The term *guṇanāma* is used for ordinary adjectives (see class 11).`
    - line 17: `Substantives are formed` → `Possessives are formed`
    - line 37: `When a substantive stands alone` → `When a possessive stands alone`
    - line 47: `A substantive can also` → `A possessive can also`
  - `docs/bpc/class_11/4_abl_sep.md:3`: `any noun or adjective or substantive` → `any noun or adjective`
  - Run `uv run python scripts/generate_indexes.py`, then `uv run python scripts/generate_mkdocs_yaml.py`.
  → verify: `grep -rni "substantive" docs/bpc` → no output; `docs/bpc/index.md:48` and `docs/bpc/class_6/index.md:6` read `Possessives (atthyattha)`; `git diff --stat -- '*index.md'` shows only those two files — if any other index changed, `git checkout` that file and report it.

- [x] 1.4 Phase 1 verification
  → verify: `git diff --stat` lists exactly `docs/bpc/class_2/2_alphabet.md`, `docs/bpc/class_5/5_trans.md`, `docs/bpc/class_6/4_subst.md`, `docs/bpc/class_11/4_abl_sep.md`, `docs/bpc/index.md`, `docs/bpc/class_6/index.md`, `docs/bpc_ex/5_class.md`, `docs/bpc_key/5_class.md`; `uv run python scripts/verify_key.py` exits 0.

## Phase 2 — Audit clean-up

- [x] 2.1 Remove the done rows from the audit
  - In `kamma/audit/bpc-audit.md`, delete the 4 table rows whose Location cell is `class_5/5_trans.md:15` (§A), `class_2/2_alphabet.md:60`, `class_6/4_subst.md:1`, `class_11/4_abl_sep.md:3` (§I). Do not touch the `<br>` bullet under "Decisions for the owner" or the Summary table.
  → verify: `grep -c "\[TODO\]" kamma/audit/bpc-audit.md` → 1; §A and §I tables keep header + separator and have no blank line inside.

- [x] 2.2 Final verification
  → verify: rerun the greps from 1.1–1.3 (no output), `uv run python scripts/verify_key.py` (exit 0), `check_sutta_links.py` on the 3 folders (exit 0); `git diff --stat` = the 8 files from 1.4 + `kamma/audit/bpc-audit.md`. Paste outputs here. Draft a commit message for the user; do not commit.
