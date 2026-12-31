"""Check that every backtick excerpt in the `Current` cell of audit rows exists in the cited source file within 2 lines of the cited line.

Usage, from the root of the project being audited:
    uv run python kamma/audit/scripts/verify_rows.py <source root> <audit file> [<audit file> …]

<source root> is the folder the Location paths are relative to (e.g. docs/ipc_key, or . for repo-relative paths).
Audit files are slice files (6 columns, Cat first) or a final file (5 columns).

- NOT FOUND, WRONG LINE: the excerpt is not in the file, or not near the cited line. The number of a
  footnote mark (`[^27]`) is ignored, because it changes when a footnote is added before it.
- NO SOURCE: the Location names no file under the source root.
- SAME CELL: two rows quote the same words of a line, so both may change one cell. Only a list, for
  Markdown sources. Merge the rows or delete one.

A .tsv file is read as a table: a record may cover several lines, and `""` in the file is `"`.
Exits 1 if there is a finding other than SAME CELL.
"""

import csv
import re
import sys
from functools import cache
from itertools import combinations
from pathlib import Path

FILE_RE = re.compile(r"(?:[\w\-.]+/)*[\w\-.]+\.(?:md|tsv|csv|txt)")
NEAR = 2

# An audit row: its file, and how it is printed (two files in different folders may have the same name).
Row = tuple[Path, str]
# (source file, line) -> the audit rows that quote it, each with the start and end of the quoted words
Quotes = dict[tuple[Path, int], list[tuple[Row, int, int]]]


def norm(s: str) -> str:
    s = s.replace("¦", "|").replace("\\|", "|")
    s = re.sub(r"\[\^\d+\]", "[^n]", s)
    s = re.sub(r"\s*\|\s*", "|", s)
    return re.sub(r"\s+", " ", s).strip()


def cells(line: str) -> list[str]:
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def lines_of(spec: str) -> list[int]:
    out: list[int] = []
    for part in re.findall(r"\d+(?:[–\-]\d+)?", spec):
        a, _, b = (
            re.split(r"([–\-])", part)
            if re.search(r"[–\-]", part)
            else (part, "", part)
        )
        out.extend(range(int(a), int(b) + 1))
    return out


def resolve(root: Path, name: str, last_dir: str) -> Path | None:
    """A bare file name after a `dir/file` in the same cell is looked up in that dir too."""
    for cand in (root / name, root / last_dir / name):
        if cand.is_file():
            return cand
    return None


@cache
def source(path: Path) -> list[tuple[int, int, str]]:
    """First line, last line and normalised text of every line, or of every record of a table."""
    if path.suffix != ".tsv":
        lines = path.read_text(encoding="utf-8").splitlines()
        return [(n, n, norm(text)) for n, text in enumerate(lines, 1)]
    out: list[tuple[int, int, str]] = []
    first = 1
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.reader(f, delimiter="\t")
        for record in reader:
            out.append((first, reader.line_num, norm("\t".join(record))))
            first = reader.line_num + 1
    return out


def targets_of(root: Path, loc: str) -> list[tuple[Path, list[int]]]:
    """The source files of a Location, each with the line numbers written after its name."""
    out: list[tuple[Path, list[int]]] = []
    last_dir = ""
    parts = re.split(f"({FILE_RE.pattern})", loc)
    for name, spec in zip(parts[1::2], parts[2::2]):
        p = resolve(root, name, last_dir)
        if "/" in name:
            last_dir = name.rsplit("/", 1)[0]
        if p:
            out.append((p, lines_of(spec)))
    return out


def add_quotes(quotes: Quotes, row: Row, frag: str, path: Path, cited: list[int]):
    """Note where a row quotes a Markdown line it cites; the pipes around a cell do not count."""
    words = frag.strip("| ")
    if path.suffix != ".md" or not words:
        return
    text = source(path)
    for n in cited:
        if not 0 < n <= len(text):
            continue
        for m in re.finditer(re.escape(frag), text[n - 1][2]):
            start = m.start() + frag.index(words)
            quotes.setdefault((path, n), []).append((row, start, start + len(words)))


def same_cell(quotes: Quotes, root: Path) -> list[str]:
    """Every pair of rows with overlapping quotes, with the first place."""
    found: dict[tuple[Row, Row], str] = {}
    for (path, n), spans in quotes.items():
        for (a, a1, a2), (b, b1, b2) in combinations(spans, 2):
            if a != b and a1 < b2 and b1 < a2:
                found.setdefault((a, b), f"{path.relative_to(root)}:{n}")
    return [f"SAME CELL {a[1]} and {b[1]} [{place}]" for (a, b), place in found.items()]


def check(root: Path, src: Path, quotes: Quotes) -> tuple[int, int, int]:
    ok = bad = unresolved = 0
    for n, line in enumerate(src.read_text(encoding="utf-8").splitlines(), 1):
        if not line.startswith("|") or line.startswith("| ---"):
            continue
        c = cells(line)
        if len(c) == 6:
            loc, cur = c[1], c[2]
        elif len(c) == 5:
            loc, cur = c[0], c[1]
        else:
            continue
        if loc in ("Location", "Cat"):
            continue
        row = f"{src.name}:{n}"
        targets = targets_of(root, loc)
        if not targets:
            unresolved += 1
            print(f"{row} NO SOURCE [{loc[:60]}]")
            continue
        # every number in the cell that is not part of a file name counts as a cited line
        nums = lines_of(FILE_RE.sub("", loc))
        for snip in re.findall(r"`([^`]+)`", cur):
            for frag in re.split(r"…|\.\.\.", snip):
                f = norm(frag)
                if len(f) < 3:
                    continue
                hit = near = False
                for p, cited in targets:
                    for first, last, text in source(p):
                        if f in text:
                            hit = True
                            if not nums or any(
                                first - NEAR <= k <= last + NEAR for k in nums
                            ):
                                near = True
                    add_quotes(quotes, (src, f"{row} ({c[0][:12]})"), f, p, cited)
                if near:
                    ok += 1
                else:
                    bad += 1
                    state = "WRONG LINE" if hit else "NOT FOUND"
                    print(f"{row} {state} [{loc[:60]}] «{frag.strip()}»")
    return ok, bad, unresolved


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        raise SystemExit(__doc__)
    root = Path(argv[0])
    if not root.is_dir():
        raise SystemExit(f"not a folder: {root}")
    quotes: Quotes = {}
    ok = bad = unresolved = 0
    for name in argv[1:]:
        o, b, u = check(root, Path(name), quotes)
        ok, bad, unresolved = ok + o, bad + b, unresolved + u
    pairs = same_cell(quotes, root)
    for pair in pairs:
        print(pair)
    print(
        f"OK {ok}  FAIL {bad}  (rows with no source file found: {unresolved}; pairs of rows on the same cell: {len(pairs)})"
    )
    return 1 if bad or unresolved else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
