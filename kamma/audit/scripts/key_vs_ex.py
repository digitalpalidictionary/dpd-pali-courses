"""Read-only comparison of the numbered sentences in a key folder against the same-named files in an exercise folder, for an audit.

Usage, from the root of the project being audited:
    uv run python kamma/audit/scripts/key_vs_ex.py <key folder> <exercise folder> [--glob "*_class.md"]
"""

import argparse
import re
from itertools import dropwhile, takewhile
from pathlib import Path

ITEM = re.compile(r"^(\d+)\\?\.\s")
# A blank line, a table or the next item ends a sentence.
END = re.compile(r"\s*$|\||\d+\\?\.\s")

ap = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
ap.add_argument("key", type=Path)
ap.add_argument("ex", type=Path)
ap.add_argument("--glob", default="*.md", help="key files to compare (default *.md)")
args = ap.parse_args()

for d in (args.key, args.ex):
    if not d.is_dir():
        raise SystemExit(f"not a folder: {d}")
files = sorted(args.key.glob(args.glob))
print("FILES", len(files))


def items(p: Path) -> list[tuple[int, int, str]]:
    """Number, line and text of every numbered item, in the order of the file."""
    out: list[tuple[int, int, str]] = []
    lines = p.read_text().splitlines()
    for i, line in enumerate(lines, 1):
        m = ITEM.match(line)
        if m:
            # The sentence stands below its item, sometimes after a blank line.
            below = dropwhile(lambda s: not s.strip(), lines[i:])
            sentence = takewhile(lambda s: not END.match(s), below)
            text = "\n".join(s.strip() for s in [line[m.end() :], *sentence])
            out.append((int(m.group(1)), i, text))
    return out


def norm(t: str) -> str:
    """The text without marking, footnote marks (numbered per folder) and quotes."""
    t = re.sub(r"\[\^\d+\]|\^\^|\*", "", t).replace("ṁ", "ṃ")
    t = re.sub(r"['’‘\"“”]", "", t)
    return re.sub(r"\s+", " ", t).strip()


print("== key vs exercise sentences")
fmt: list[str] = []
tot = diff = 0
for f in files:
    e = args.ex / f.name
    if not e.exists():
        print("NO EXERCISE FILE", e)
        continue
    ki, ei = items(f), items(e)
    if len(ki) != len(ei):
        print(f"{f.name}: key items {len(ki)} vs ex items {len(ei)}")
    for (kn, kl, ks), (en, el, es) in zip(ki, ei):
        tot += 1
        if kn != en or norm(ks) != norm(es):
            diff += 1
            print(f"{f.name}:{kl} (ex:{el}) #{kn}/{en}\n   KEY {ks}\n   EX  {es}")
        if ks.count("\n") != es.count("\n"):
            fmt.append(f"{f.name}:{kl} (ex:{el})")
print(
    "items compared",
    tot,
    "different after normalising quotes, marking, footnote marks, line breaks, ṁ:",
    diff,
)
print("items with another number of lines:", len(fmt), " ".join(fmt))
