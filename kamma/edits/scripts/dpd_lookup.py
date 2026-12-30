"""Print every DPD headword row (pos, grammar, root, compound, construction, meaning) for the lemmas or inflected forms given as arguments; with --sentence, mark headwords whose DPD example quotes that sentence; with --root, print the dpd_roots rows (group, sign, root_meaning) instead; read-only audit helper, DB path from $DPD_DB or the default below."""

import argparse
import os
import re
import sqlite3
import sys
from pathlib import Path

from sbs_sync import example_matches

DB = os.environ.get(
    "DPD_DB", str(Path(__file__).resolve().parents[4] / "dpd-db" / "dpd.db")
)

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("words", nargs="+", help="lemmas or inflected forms")
ap.add_argument(
    "--sentence",
    help="key sentence (Pāli); headwords whose example_1/example_2 matches get an EXAMPLE prefix",
)
ap.add_argument(
    "--root",
    action="store_true",
    help="treat the arguments as roots (with or without √) and print the dpd_roots rows",
)
args = ap.parse_args()

if not Path(DB).exists():
    sys.exit(f"DPD database not found: {DB} (set $DPD_DB)")
con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
if args.root:
    for w in args.words:
        key = w if w.startswith("√") else "√" + w
        rows = con.execute(
            "select root, root_group, root_sign, root_meaning, sanskrit_root_meaning from dpd_roots"
            " where root = ? or root like ? order by root",
            (key, key + " %"),
        ).fetchall()
        if not rows:
            print(f"-- {w}: no root")
        for r in rows:
            print(f"{r[0]} | group {r[1]} | sign {r[2]} | {r[3]} | sanskrit: {r[4]}")
    raise SystemExit(0)
for w in args.words:
    rows = con.execute(
        "select lemma_1, pos, grammar, root_key, root_sign, compound_type, compound_construction, construction, meaning_1, meaning_2, example_1, example_2 from dpd_headwords"
        " where lemma_1 = ? or lemma_1 like ?"
        " or id in (select j.value from lookup, json_each(lookup.headwords) j where lookup.lookup_key = ? and lookup.headwords != '')"
        " order by lemma_1",
        (w, w + " %", w),
    ).fetchall()
    if not rows:
        print(f"-- {w}: no headword")
    for r in rows:
        cons = re.sub(r"\s+", " ", (r[7] or "").replace("\n", " / "))
        quoted = args.sentence and any(
            example_matches(e or "", args.sentence) for e in (r[10], r[11])
        )
        print(
            f"{'EXAMPLE ' if quoted else ''}{r[0]} | {r[1]} | {r[2]} | {r[3]} {r[4]} | {r[5]} {r[6]} | {cons} | {(r[8] or r[9] or '')[:90]}"
        )
