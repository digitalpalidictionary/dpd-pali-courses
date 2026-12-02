# Edit skill improvements

Shared by the `edit-all` skill in dpd-pali-courses and study-tools. Improvements to the edit skill itself (the guides, the structure of `kamma/edits/`, the scripts in `kamma/edits/scripts/`) found during an edit and not done on the spot. Not content of the texts. One line each: date, repo, what, where (no line numbers). An improvement that may affect both skills says "both". Remove a line when it is done or dropped. Every session starts with a warning that names the open points; the edit can still go ahead.

Sibling-skill note: the skill exists in two repos. When you improve either skill (its local `guide.md` too, not only `common.md`), consider whether the sibling needs the same change, and log it here.
- 2026-12-02, both: `sbs_sync.py` `_is_boundary` treats an indented Pāli sentence line that starts and ends with `**` (e.g. `   **vihaṃsu** tap**parāyaṇā**`, a split gāthā line) as a bold translation boundary, so `parse_key` drops that line and `check` reports the SBS rows as ORPHAN. Fix: only unindented `**…**` lines are boundaries. Where: kamma/edits/scripts/sbs_sync.py.
