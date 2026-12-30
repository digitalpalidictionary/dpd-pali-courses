# Spec: mark subject, object(s) and predicate in the IPC keys (classes 23–29)

Origin: owner request; background in `kamma/drafts/key-syntax-underline.md`. Where the draft and this spec differ, this spec wins. No GitHub issue. Approved by the owner 2026-12-22.

## Overview

The keys `docs/ipc_key/23_class.md` … `29_class.md` ask the student to identify subject, object(s) and predicate, but do not show the answer. The original key showed it with background colours, lost in the migration to Markdown. This thread restores it with three text styles:

- subject: `**bold**`
- object: `*italic*`
- predicate: `^^underline^^`, a new reserved marker rendered by the build on the website and in PDF and DOCX

## What it should do

1. Render `^^text^^` (opened and closed on one line) as an underline: `<u>text</u>` for web and PDF, `[text]{.underline}` for DOCX.
2. Take the marking from `sources/IPC_Key_to_Exercises.docx`. The source decides, including absolutives as predicates and their objects as objects. Exceptions are only those the owner decides in phase 3 (decided 2026-12-30: `decisions.md`; among them, particles are never marked).
3. Remove the present bold from the key sentences. It means "break this word up" and stays in the tables. A piece that is bold only in the sentence first becomes bold in its table row.
4. Split sandhi words as the source does: `**jhāyino**'^^mhā^^`.
5. Turn the instruction line into the legend: only "subject", "object(s)" and "predicate" are styled, each in its own style; the rest of the line loses its bold. The wording ("identify") stays.
6. Class 29: follow the source for both the stanza and the line-by-line copy.

## Verified facts (2026-12-22)

- **Shading in the docx** (`w:shd` `w:fill` on runs), also in the PDF as colours:
  - subject: `fcd6d6`, `f1c9c9`, `efc2c2`, `f4cccc`
  - object: `fdf1cc`, `fff2cd`, `f9ebc3`, `fff2cc`
  - predicate: `bad3fc`, `d0e1ff`, `cbdeff`, `c9daf8`
  - `fffef2` occurs on root cells and is not a role.
- **Coverage:** all 120 numbered sentences were found in the docx by comparing letters only (lower case, `ṁ` → `ṃ`, no spaces, punctuation or footnote refs); 117 are coloured. Not coloured: class 25 Extra 5, class 26 Extra 1, class 28 item 7.
- **Items per class,** Extra included: 26, 20, 19, 20, 17, 18 (classes 23–28). Class 29 has 13 stanzas, each repeated line by line after `---`.
- Sentences of classes 23–28 sit inside docx table cells, so a reader of the docx must not skip tables.
- **Repeated text:** class 29 lines occur twice in the docx. The quick test took the best-coloured match, so whether both copies are coloured is not established. Align in document order.
- 98 words have more than one colour state, mostly sandhi, `'ti` or punctuation joins.
- **Bold:** 282 bold pieces in the sentences of classes 23–28: 88 subject, 58 object, 33 predicate, 103 no role. 16 were not found in bold in their own table: class 23 item 1 `pavisati`; class 24 item 4 `aññātāv`, item 6 `bhuttāvī`; class 25 item 1 `cātummahārājikānaṃ`, `tāvatiṃsā`, item 2 `pāsādikaṃ`, `tela`, item 3 `pemanīyā`, `hadayaṅ`, `porī`, item 4 `vevaṇṇiy`, Extra 1 `sāmaṇerassa`, `sāmaṇeriyā`, Extra 2 `indriyesu`, `bodhipakkhiyānaṃ`; class 26 item 7 `puttaka`. The match was loose (substring), so repeat it strictly.
- **Suspected source slips:** class 27 item 1 `vadāmi` coloured as subject; class 23 item 2 vocative `āyasmā` coloured as subject.
- **Rendering:** bold, italic and `<u>` side by side inside a word render in Python-Markdown; the same with `[text]{.underline}` in DOCX. `[text]{.underline}` prints literally in Python-Markdown, and `<u>` is dropped by Pandoc.
- `^^` does not occur in `docs/`. Single `^` occurs in `10^12`-type exponents and footnote refs.
- `sbs_sync.norm` already ignores `^^`.
- `verify_key.py` baseline: exit 0, warnings bpc 464, ipc 47 (on 2026-12-30, before any edit of this thread: bpc 468, ipc 50).

## Assumptions and uncertainties

- PDF is untested: WeasyPrint could not load its system libraries in a bare script. `scripts/generate_pdfs.py` sets the library path itself. The phase 1 sample settles it.
- `<u>` is expected to need no CSS. The phase 1 sample settles it.
- `tools/markup_hook.py` and `identity/extra.css` had uncommitted changes by someone else during planning; they were not opened. The owner has not said to build on them, so see the precondition in `plan.md`.

## Constraints

- Data preservation: only `*` and `^^` may change in the keys, never a letter, gloss or translation.
- No raw HTML or attr_list in `docs/`. Never edit `identity/dpd.css`.
- No syntax marking goes into the SBS table.
- Owner approval of `marking.md` before any key is edited (`kamma/edits/common.md` → Owner gate).
- Added by the owner 2026-12-30: the thread follows the `edit-all` skill. Every decision made here that concerns the course goes into `kamma/audit/decisions.md` (`kamma/edits/common.md` → Record of decisions). Where a decision here goes against a recorded one, show it to the owner first; both rows then name each other or the old one is replaced.

## How we'll know it's done

- All three styles show on the website and in PDF and DOCX; no literal `^^` in any output.
- The seven keys equal their old versions once `*` and `^^` are ignored.
- Every word that was bold in a sentence is bold in its table.
- `verify_key.py` exits 0 with ipc warnings still at 50.

## What's not included

Exercise pages, lesson pages, changing "identify" to "underline", the stray escapes in `docs/ipc_ex/23_class.md`, SBS edits.
