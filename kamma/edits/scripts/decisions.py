"""Find the owner's decisions on a word, check the decisions table for faults, and say when the skills need maintenance.

One decisions file serves both repos; study-tools links it, and this folder too. The audit files are
one per class (`kamma/audit/classes`) in dpd-pali-courses and one per unit (`kamma/audit/units`) in
study-tools.

Usage (from the root of the repo whose audit files are meant):
    uv run python kamma/edits/scripts/decisions.py find <word> [<word> …]
    uv run python kamma/edits/scripts/decisions.py check
    uv run python kamma/edits/scripts/decisions.py status

- find: every decision in which the word occurs. Apostrophes, hyphens, bold and case do not matter.
  A word of up to 3 letters must stand alone. If nothing is found, the ending is cut off letter by
  letter (`ottappaṃ` finds `ottappa`), and the output names the stem that was used.
- check: a wrong maintenance date, broken rows, two decisions on one word that do not name each other
  (in one section by date, otherwise by date or section), and notes on open audit rows,
  "(open audit rows 17-03, 18-05 until applied)", that name no row or a row that is gone. A row whose
  class or unit has no audit file in this repo is skipped. Exit 1 if there is a finding.
- status: one line when a limit is reached (see LIMITS), otherwise nothing.
"""

import argparse
import re
import sys
import unicodedata
from dataclasses import dataclass
from datetime import date
from itertools import combinations
from pathlib import Path

from tools.printer import printer as pr

DECISIONS = Path("kamma/audit/decisions.md")
CLASSES = Path("kamma/audit/classes")
UNITS = Path("kamma/audit/units")
IMPROVEMENTS = Path("kamma/edits/improvements.md")
HANDOFF = Path("kamma/edits/handoff.md")
LIMITS = {"improvements": 10, "notes": 10, "decisions": 40}

SHORT = 3
MANY = "Many classes"
VERDICTS = ("kept", "changed", "refused")
CELL = re.compile(r"(?<!\\)\|")
CODE = re.compile(r"`([^`]+)`")
# A row of an audit file starts with its unit and a number: `17-03`, `per-03-01`, `sn22.59-01`.
AUDIT_ROW = re.compile(r"^\| ((?:[\w.]+-)+\d+) ", re.M)
MAINTENANCE = re.compile(r"^Last maintenance: (\d{4}-\d{2}-\d{2})\b", re.M)
OPEN_NOTE = re.compile(r"open audit rows?\b(.*?)\buntil applied")
ROW_NUMBER = re.compile(r"(?:[\w.]+-)+\d+")


@dataclass
class Decision:
    line: int
    section: str
    date: str
    place: str
    decision: str
    why: str

    @property
    def text(self) -> str:
        return f"{self.place} | {self.decision} | {self.why}"

    @property
    def words(self) -> set[str]:
        """The words the row is about: the code spans of the place, without file names."""
        spans = (s for s in CODE.findall(self.place) if ".md" not in s)
        return {n for s in spans if len(n := normalise(s)) > 1}


def normalise(text: str) -> str:
    """Drop what may differ between two spellings of one word; used on both sides of every comparison."""
    text = unicodedata.normalize("NFC", text)
    return re.sub(r"['’‘\-*\\]", "", text).casefold().strip()


def split_cells(row: str) -> list[str]:
    return [c.strip() for c in CELL.split(row.strip())[1:-1]]


def valid_date(text: str) -> bool:
    try:
        return date.fromisoformat(text).isoformat() == text
    except ValueError:
        return False


def parse(text: str) -> tuple[list[Decision], list[str]]:
    """Return the rows and the faults of the rows that cannot be read."""
    rows: list[Decision] = []
    faults: list[str] = []
    section = ""
    for n, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            section = line[3:].strip()
        if not line.startswith("|") or not section:
            continue
        cells = split_cells(line)
        if cells[:1] == ["Date"] or all(re.fullmatch(r":?-+:?", c) for c in cells):
            continue
        if len(cells) != 4:
            faults.append(f"line {n}: {len(cells)} columns, not 4: {line[:80]}")
            continue
        row = Decision(n, section, *cells)
        rows.append(row)
        if not valid_date(row.date):
            faults.append(f"line {n}: wrong date `{row.date}`")
        if not row.decision.startswith(VERDICTS):
            faults.append(
                f"line {n}: the decision does not start with {', '.join(VERDICTS)}: {row.decision[:60]}"
            )
    return rows, faults


def find(rows: list[Decision], word: str) -> list[Decision]:
    wanted = normalise(word)
    if not wanted:
        return []
    pattern = re.escape(wanted)
    if len(wanted) <= SHORT:
        pattern = rf"\b{pattern}\b"
    return [r for r in rows if re.search(pattern, normalise(r.text))]


def find_stem(rows: list[Decision], word: str) -> tuple[str, list[Decision]]:
    """Cut up to 4 letters off the end until a decision is found; at least 4 letters stay."""
    wanted = normalise(word)
    for n in range(1, 5):
        stem = wanted[:-n]
        if len(stem) <= SHORT:
            break
        if found := find(rows, stem):
            return stem, found
    return "", []


def names(a: Decision, b: Decision) -> bool:
    """True if row a points to row b by its date, or by its section if that is another one.

    In one section the section name proves nothing: nearly every place says "class 17".
    """
    if b.date in a.text:
        return True
    section = rf"\b{re.escape(b.section)}\b"
    return a.section != b.section and bool(re.search(section, a.text, re.I))


def double_decisions(rows: list[Decision]) -> list[str]:
    """Rows on the same words, in one section or in one class and in all classes, that do not name each other."""
    out = []
    for a, b in combinations(rows, 2):
        if a.section != b.section and MANY not in (a.section, b.section):
            continue
        common = a.words & b.words
        if not common or names(a, b) or names(b, a):
            continue
        shared = ", ".join(sorted(common))
        out.append(
            f"lines {a.line} and {b.line}: two decisions on `{shared}` that do not name each other"
        )
    return out


def open_rows(repo: Path, number: str) -> set[str] | None:
    """The open rows of the class or unit of an audit row; None if it has no audit file in this repo."""
    unit = number.rpartition("-")[0]
    path = repo / UNITS / f"{unit}.md"
    if (repo / CLASSES).is_dir():
        path = repo / CLASSES / f"class_{unit}.md"
    if not path.is_file():
        return None
    return set(AUDIT_ROW.findall(path.read_text(encoding="utf-8")))


def stale_notes(rows: list[Decision], repo: Path) -> list[str]:
    out = []
    for r in rows:
        for note in OPEN_NOTE.findall(r.text):
            numbers = [n.strip() for n in note.split(",") if n.strip()]
            if not numbers:
                out.append(f"line {r.line}: the note on open audit rows names no row")
            unread = [n for n in numbers if not ROW_NUMBER.fullmatch(n)]
            if unread:
                out.append(
                    f"line {r.line}: cannot read {', '.join(map(repr, unread))} in the note on open audit rows: write full row numbers with commas between them"
                )
            gone = [
                n
                for n in numbers
                if n not in unread
                and (rows_here := open_rows(repo, n)) is not None
                and n not in rows_here
            ]
            if gone:
                out.append(
                    f"line {r.line}: no open audit row {', '.join(gone)}: take it out of the note, or the whole note if no other is left"
                )
    return out


def check(repo: Path) -> list[str]:
    text = (repo / DECISIONS).read_text(encoding="utf-8")
    rows, faults = parse(text)
    last = MAINTENANCE.search(text)
    if not last or not valid_date(last[1]):
        faults.insert(0, "no valid date in the line `Last maintenance: YYYY-MM-DD`")
    return faults + double_decisions(rows) + stale_notes(rows, repo)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def count_entries(text: str) -> int:
    return len(re.findall(r"^- \d{4}-\d{2}-\d{2}\b", text, re.M))


def status(repo: Path) -> str:
    """One line when a limit is reached, otherwise an empty string."""
    noticed = re.search(r"^## Noticed.*?(?=^## |\Z)", read(repo / HANDOFF), re.M | re.S)
    text = read(repo / DECISIONS)
    last = MAINTENANCE.search(text)
    since = last[1] if last else ""
    counts = {
        "improvements": count_entries(read(repo / IMPROVEMENTS)),
        "notes": count_entries(noticed[0]) if noticed else 0,
        "decisions": sum(r.date > since for r in parse(text)[0]),
    }
    label = {
        "improvements": "open improvements",
        "notes": '"Noticed" notes',
        "decisions": f"decisions since {since or 'the start'}",
    }
    due = [f"{counts[k]} {label[k]}" for k in LIMITS if counts[k] >= LIMITS[k]]
    return f"Maintenance of the skills is due: {', '.join(due)}." if due else ""


def print_found(rows: list[Decision], words: list[str]) -> None:
    for word in words:
        pr.green_title(word)
        found = find(rows, word)
        if not found:
            stem, found = find_stem(rows, word)
            pr.white(f"none; found with the stem `{stem}`:" if found else "none")
        for r in found:
            mark = ""
            if 'Owner: "' in r.text or 'owner: "' in r.text:
                mark = " [owner's words]"
            elif "not recorded" in r.why:
                mark = " [reason not recorded]"
            pr.white(f"{r.date} | {r.section} | {r.place} | {r.decision}{mark}")


def main() -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("find", help="decisions on a word").add_argument("words", nargs="+")
    sub.add_parser("check", help="faults in the decisions table")
    sub.add_parser("status", help="one line when maintenance is due")
    args = ap.parse_args()
    repo = Path.cwd()

    if args.command == "status":
        if line := status(repo):
            pr.amber(line)
        return 0
    if not (repo / DECISIONS).exists():
        pr.red(f"{DECISIONS} not found; run this from the root of the repo")
        return 2
    if args.command == "find":
        rows, _ = parse((repo / DECISIONS).read_text(encoding="utf-8"))
        print_found(rows, args.words)
        return 0
    pr.green_tmr("checking the decisions")
    findings = check(repo)
    if not findings:
        pr.yes("ok")
        return 0
    pr.no(f"{len(findings)} findings")
    for f in findings:
        pr.amber(f)
    return 1


if __name__ == "__main__":
    sys.exit(main())
