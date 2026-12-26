# Audit skill improvements

Shared by the audit skills of the projects that use this folder. Improvements to the audit skill itself (guides, structure of `kamma/audit/`, scripts in `kamma/audit/scripts/`), not content of the texts. One line each: date, repo, what, where (no line numbers). Name the open points at the start of a run; remove a line when it is done or dropped.

- 2026-12-25, study-tools: give study-tools the same skill after it has been tested here (it already links `audit-guide.md` and `scripts/`; it needs a link to `improvements.md`, its own `guide.md`, decisions file and skill file).
- 2026-12-25, both: an audit row that cites a precedent ("same treatment as class N") has been wrong once; the second check must open the cited place. Where: `audit-guide.md` → Apply one unit, Sure row.
- 2026-12-26, both: in apply bulk, Sonnet checkers that write their verdicts (with exact line edits) to a scratch file keep the lead's context small; the guide says they return text. Where: `audit-guide.md` → Models.
- 2026-12-26, both: in audit all, the Opus reader wrote its findings file once, at the end, although the job text asked for a save after each file; a stop in the middle would have lost everything. Idea: the job starts by creating the file, and one Opus job covers only part of the unit (lesson pages, then key and exercise). Where: `audit-guide.md` → Models, `audit-reader` agent file.
- 2026-12-26, both: "oldest audit first" does not say what comes first when several units have the same date; unit order would settle it. Where: `audit-guide.md` → Audit all, step 2.
- 2026-12-26, both: the reader proposed a gloss change against a DPD headword that quotes the sentence (`sa ve`), and the Sonnet DPD job had not listed that example. The lead's check with `--sentence` caught it. Where: `audit-guide.md` → Models (lead checks every A, B, C row with `--sentence`).
- 2026-12-27, both: a decision that says "(open audit row until applied)" keeps the note after the row is applied, and an open row can go out of date when another row changes the same sentence. Seven such notes and one row were corrected by hand. Where: `audit-guide.md` → Apply one unit, step 8.
