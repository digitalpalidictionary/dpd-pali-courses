"""Verify that every root the course names with a meaning (table cell, bracketed gloss, key analysis) carries exactly the root_meaning of dpd-db's dpd_roots table, and write a TSV report with a suggested text for each difference.

Run (read-only; DB path from $DPD_DB or the default below):
    uv run python kamma/edits/scripts/verify_roots.py                  # all six course folders
    uv run python kamma/edits/scripts/verify_roots.py --folder docs/ipc --report temp/roots.tsv

Exit 0 when every mention equals the DB; exit 1 otherwise. The rule is in kamma/edits/common.md → Rules, Root meanings.

Which dpd_roots row a mention means (a root can have several rows, e.g. √har 1 … √har 4), in this order:
    UNIQUE / SAME-MEANING  the root has one row, or all rows have the same meaning
    BY-WORD     a table row or key line names Pāli words; the DPD headwords of these words give one root_key
                (in a key row only the headwords with the row's part of speech count, if there are any)
    EXACT-GLOSS the text's gloss equals one row's meaning
    BY-GROUP    the text gives the root group and sign (`√har 1 a`) and one row has them
    BY-GLOSS    one row's meaning shares the most words with the text's gloss
(When the words give several rows, EXACT-GLOSS / BY-GROUP / BY-GLOSS run inside that set first, then on all rows.)
    AMBIGUOUS   none of these gives one row: the owner decides
A bracketed gloss on a prose line of a lesson page (docs/bpc, docs/ipc) names the root without a word: for
such a mention with several rows the status is GENERIC and the word link is not used: the gloss is accepted when it is one
row's meaning, or several joined with "; " (`carry; take, seize`), each verbatim; otherwise the owner selects the senses.

Report columns (TSV): category, status, how, sense, kind, file, line, root, current, suggested, row, candidates.
sense is REVIEW when the current gloss shares no word with the suggested one (a different sense, not wording).
category, first match: GENERIC = D-generic; AMBIGUOUS = E-ambiguous; NO-ROOT = F-no-root; how CONFLICT = G-word-vs-gloss-conflict; sense REVIEW = B-other-sense;
how BY-GLOSS / BY-GROUP / EXACT-GLOSS = C-picked-by-gloss-or-group; current without a leading "to " equals suggested =
A1-only-leading-to; otherwise A2-wording.

Coverage: a table cell that gives only the root (`√x`, bold or with a footnote ref) next to a gloss is a mention. A cell
gloss with no leading "to" and no word in common with any DPD meaning of that root is not detected (filter in
find_mentions). A cell with a prefix before the root (`vi + ā + √kar`, `pa √as`) is a mention too; its homonym is
picked by the word in the row. An inline bracketed gloss whose root is directly preceded by `+ ` or by a
prefix word (`ā + √har (to bring)`) is skipped for the same reason.
"""

import argparse
import json
import os
import re
import sqlite3
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from kamma.edits.scripts.dpd_check import headword_key_pos
from tools.printer import printer as pr

DB = os.environ.get(
    "DPD_DB", str(Path(__file__).resolve().parents[4] / "dpd-db" / "dpd.db")
)
FOLDERS = ["bpc", "bpc_ex", "bpc_key", "ipc", "ipc_ex", "ipc_key"]
LESSON_FOLDERS = {"bpc", "ipc"}
INLINE = re.compile(
    r"(√[^\s|,;()\[\]･]+)(?:[ ･](\d))?(?: (\\?\*?[^\s()]+))? ?\(([^()]*)\)"
)
CELL_ROOT = re.compile(r"(?:[^\W\d_]+(?: \+ | ))*(√[^\s|+]+?)(?:\[\^\d+\])?")
# "see class 5" is a cross-reference, "see" and "see, mark" are meanings.
EXCLUDED = re.compile(r"(Sanskrit|e\.g|lit|see\s+\S|from)")
HEADER = [
    "category",
    "status",
    "how",
    "sense",
    "kind",
    "file",
    "line",
    "root",
    "current",
    "suggested",
    "row",
    "candidates",
]


ROW_POS = {"noun", "adj", "verb", "pron", "ind", "pp", "prp", "ptp", "card", "ordin"}


@dataclass
class Mention:
    file: str
    line: int
    kind: str  # cell | inline
    root: str
    group: str | None
    sign: str | None
    gloss: str
    words: list[str]
    generic: bool
    paren: bool = False  # cell gloss was written in brackets: `(to hide)`
    pos: str = ""  # part of speech of a key row, "" elsewhere


Root = tuple[str, int, str, str]  # root, group, sign, root_meaning


def clean(text: str) -> str:
    """Strip bold, escapes and footnote refs from a Markdown fragment."""
    return re.sub(r"\*+|\\|\[\^\d+\]", "", text).strip()


def norm(root: str) -> str:
    return root.replace("Ñ", "ñ")


def tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z]+", text.lower())) - {"to"}


def load_roots(con: sqlite3.Connection) -> dict[str, list[Root]]:
    roots: dict[str, list[Root]] = {}
    for root, group, sign, meaning in con.execute(
        "select root, root_group, root_sign, root_meaning from dpd_roots order by root"
    ):
        roots.setdefault(norm(re.sub(r"\s+\d+$", "", root)), []).append(
            (root, group, sign, meaning)
        )
    return roots


class WordRoots:
    """root_key set of the DPD headwords of a form, cached; a part of speech narrows it if any headword has it."""

    def __init__(self, con: sqlite3.Connection) -> None:
        self.con = con
        self.cache: dict[str, set[tuple[str, str]]] = {}

    def get(self, word: str, pos: str = "") -> set[str]:
        word = word.lower()
        if word not in self.cache:
            found: set[tuple[str, str]] = set()
            row = self.con.execute(
                "select headwords from lookup where lookup_key = ?", (word,)
            ).fetchone()
            if row and row[0]:
                ids = json.loads(row[0])
                marks = ",".join("?" * len(ids))
                found = {
                    (r[0], headword_key_pos(r[1]))
                    for r in self.con.execute(
                        f"select root_key, pos from dpd_headwords where id in ({marks}) and root_key != ''",
                        ids,
                    )
                }
            self.cache[word] = found
        found = self.cache[word]
        return {r for r, p in found if p == pos} or {r for r, _ in found}


def pali_words(text: str) -> list[str]:
    return [w for w in re.findall(r"[^\W\d_]+", clean(text)) if len(w) > 2]


def form_words(cell: str) -> list[str]:
    """Lookup forms of a table row's Pāli cell: no hyphens; `assā'ti` gives `assāti` and `assā`."""
    forms: list[str] = []
    for token in clean(cell).split():
        token = token.strip("-")
        joined = re.sub(r"['’]", "", token)
        for form in (joined, re.split(r"['’]", token)[0]):
            for w in re.findall(r"[^\W\d_]+", form):
                if len(w) > 2 and w not in forms:
                    forms.append(w)
    return forms


def row_pos(cells: list[str]) -> str:
    """The part of speech in the second cell of a key row (`pp (as adj)` gives `pp`), "" if there is none."""
    first = re.match(r"[a-z]+", cells[1]) if len(cells) > 1 else None
    return first[0] if first and first[0] in ROW_POS else ""


def find_mentions(path: Path, rel: str, roots: dict[str, list[Root]]) -> list[Mention]:
    """Every root mention with a gloss in one Markdown file."""
    folder = rel.split("/")[1] if rel.startswith("docs/") else ""
    found: list[Mention] = []
    seen: set[tuple[int, str, str]] = set()
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if "√" not in line:
            continue
        is_table = line.startswith("|")
        cells: list[str] = []
        if is_table:
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
            for j, cell in enumerate(cells[:-1]):
                m = CELL_ROOT.fullmatch(clean(cell))
                gloss = clean(cells[j + 1])
                paren = gloss.startswith("(") and gloss.endswith(")")
                if paren:
                    gloss = gloss[1:-1].strip()
                    if "√" in gloss or EXCLUDED.match(gloss):
                        continue
                if not m or not gloss or gloss.startswith("("):
                    continue
                candidates = roots.get(norm(m.group(1)), [])
                if not (
                    gloss.lower().startswith("to ")
                    or any(tokens(gloss) & tokens(c[3]) for c in candidates)
                ):
                    continue
                words = [
                    w
                    for k, other in enumerate(cells)
                    if k not in (j, j + 1)
                    for w in pali_words(other)
                ]
                seen.add((number, m.group(1), gloss))
                found.append(
                    Mention(
                        rel,
                        number,
                        "cell",
                        m.group(1),
                        None,
                        None,
                        gloss,
                        words,
                        False,
                        paren,
                    )
                )
        if is_table:
            first = form_words(cells[0]) if cells else []
            spans = [(c, first if i else []) for i, c in enumerate(cells)]
            pos = row_pos(cells)
        else:
            pos = ""
            spans = [(line, [w for w in pali_words(re.sub(r"\(.*?\)", "", line))][:12])]
        for text, words in spans:
            text = clean_keep_group(text)
            for m in INLINE.finditer(text):
                gloss = m.group(4).strip()
                if (
                    not gloss
                    or "√" in gloss
                    or EXCLUDED.match(gloss)
                    or (number, m.group(1), gloss) in seen
                ):
                    continue
                sign = (
                    m.group(3).replace("\\", "").replace("*", "")
                    if m.group(3)
                    else None
                )
                if sign and (len(sign) > 3 or re.search(r"[A-Z]", sign)):
                    sign = None
                found.append(
                    Mention(
                        rel,
                        number,
                        "inline",
                        m.group(1),
                        m.group(2),
                        sign,
                        gloss,
                        words,
                        folder in LESSON_FOLDERS and not is_table,
                        pos=pos,
                    )
                )
    return found


def clean_keep_group(line: str) -> str:
    return re.sub(r"\*+|\\", "", line)


def pick(
    mention: Mention, roots: dict[str, list[Root]], word_roots: WordRoots
) -> tuple[str, list[Root]]:
    """Return (how, rows): one row when resolved, several for AMBIGUOUS / GENERIC, none for NO-ROOT."""
    rows = roots.get(norm(mention.root))
    if not rows:
        return "NO-ROOT", []
    if len(rows) == 1:
        return "UNIQUE", rows
    if len({r[3] for r in rows}) == 1:
        return "SAME-MEANING", rows[:1]
    gloss = clean(mention.gloss)
    by_word: list[Root] = []
    if mention.words and not mention.generic:
        keys: set[str] = set()
        for word in mention.words:
            keys |= word_roots.get(word, mention.pos)
        by_word = [r for r in rows if r[0] in keys]
        if len(by_word) == 1:
            if conflicting(by_word[0], rows, mention, gloss):
                return "CONFLICT", by_word
            return "BY-WORD", by_word
    pools = [by_word, rows] if by_word else [rows]
    for pool in pools:
        found = resolve(pool, mention, gloss)
        if found:
            return found
    return "AMBIGUOUS", rows


def conflicting(word_row: Root, rows: list[Root], mention: Mention, gloss: str) -> bool:
    """True when the text's gloss, or its group and sign, point to another row than the word does."""
    if gloss == word_row[3]:
        return False
    others = [r for r in rows if r[3] != word_row[3]]
    if any(r[3] == gloss for r in others):
        return True
    if mention.group is None and mention.sign is None:
        return False
    narrowed = [
        r
        for r in rows
        if (mention.group is None or str(r[1]) == mention.group)
        and (mention.sign is None or mention.sign in r[2].replace("*", "").split(", "))
    ]
    return len(narrowed) == 1 and narrowed[0] in others


def resolve(
    pool: list[Root], mention: Mention, gloss: str
) -> tuple[str, list[Root]] | None:
    """Pick one row of the pool by the text's gloss, or by its group and sign; None if that is not enough."""
    exact = [r for r in pool if r[3] == gloss]
    if len(exact) == 1:
        return "EXACT-GLOSS", exact
    narrowed = [
        r
        for r in pool
        if (mention.group is None or str(r[1]) == mention.group)
        and (mention.sign is None or mention.sign in r[2].split(", "))
    ]
    if len(narrowed) == 1:
        return "BY-GROUP", narrowed
    narrowed = narrowed or pool
    scores = [(len(tokens(gloss) & tokens(r[3])), r) for r in narrowed]
    best = max(s for s, _ in scores)
    top = [r for s, r in scores if s == best]
    if best > 0 and (len(top) == 1 or len({r[3] for r in top}) == 1):
        return "BY-GLOSS", top[:1]
    return None


def category(row: list[str]) -> str:
    """Category of a report row [status, how, sense, kind, file, line, root, current, suggested, ...]."""
    status, how, sense, current, suggested = row[0], row[1], row[2], row[7], row[8]
    if status == "GENERIC":
        return "D-generic"
    if status == "AMBIGUOUS":
        return "E-ambiguous"
    if status == "NO-ROOT":
        return "F-no-root"
    if how == "CONFLICT":
        return "G-word-vs-gloss-conflict"
    if sense == "REVIEW":
        return "B-other-sense"
    if how in {"BY-GLOSS", "BY-GROUP", "EXACT-GLOSS"}:
        return "C-picked-by-gloss-or-group"
    if re.sub(r"^to ", "", current.strip("()")) == suggested.strip("()"):
        return "A1-only-leading-to"
    return "A2-wording"


def check(
    mentions: list[Mention], roots: dict[str, list[Root]], word_roots: WordRoots
) -> list[list[str]]:
    """Report rows for every mention that differs from dpd_roots (and every unresolved one)."""
    report: list[list[str]] = []
    for m in mentions:
        how, rows = pick(m, roots, word_roots)
        current = clean(m.gloss)
        shown = f"({current})" if m.paren else current
        where = [m.kind, m.file, str(m.line), m.root, shown]
        candidates = "; ".join(f"{r[0]}={r[3]}" for r in roots.get(norm(m.root), []))
        generic = m.generic and len({r[3] for r in roots.get(norm(m.root), [])}) > 1
        if how == "NO-ROOT":
            report.append(["NO-ROOT", how, "", *where, "", "", ""])
        elif generic:
            meanings = {r[3] for r in roots[norm(m.root)]}
            if all(part in meanings for part in current.split("; ")):
                continue
            default = rows[0] if how != "AMBIGUOUS" else None
            report.append(
                [
                    "GENERIC",
                    how,
                    "",
                    *where,
                    default[3] if default else "",
                    default[0] if default else "",
                    candidates,
                ]
            )
        elif how == "AMBIGUOUS":
            report.append(["AMBIGUOUS", how, "", *where, "", "", candidates])
        elif current != rows[0][3]:
            sense = "" if tokens(current) & tokens(rows[0][3]) else "REVIEW"
            suggested = f"({rows[0][3]})" if m.paren else rows[0][3]
            report.append(
                ["DIFF", how, sense, *where, suggested, rows[0][0], candidates]
            )
    return [[category(r), *r] for r in report]


def main() -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    ap.add_argument("--folder", action="append", help="docs folder (default: all six)")
    ap.add_argument("--report", default="temp/root_meanings_report.tsv")
    args = ap.parse_args()
    folders = args.folder or [f"docs/{f}" for f in FOLDERS]

    pr.green_tmr("open DPD database")
    if not Path(DB).exists():
        pr.no(DB)
        return 2
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    roots = load_roots(con)
    word_roots = WordRoots(con)
    pr.yes(f"{len(roots)} root spellings")

    pr.green_tmr("scan root mentions")
    mentions: list[Mention] = []
    for folder in folders:
        for path in sorted(Path(folder).rglob("*.md")):
            mentions += find_mentions(path, path.as_posix(), roots)
    pr.yes(len(mentions))

    pr.green_tmr("compare with dpd_roots")
    report = check(mentions, roots, word_roots)
    counts = Counter(r[1] for r in report)
    (pr.no if report else pr.yes)(f"{len(report)} of {len(mentions)}")
    for status in sorted(counts):
        pr.summary(f"  {status}", counts[status])
    pr.summary("  REVIEW (other sense)", sum(1 for r in report if r[3] == "REVIEW"))
    for cat, n in sorted(Counter(r[0] for r in report).items()):
        pr.summary(f"  {cat}", n)

    pr.green_tmr("write report")
    out = Path(args.report)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        "\n".join("\t".join(r) for r in [HEADER, *report]) + "\n", encoding="utf-8"
    )
    pr.yes(str(out))
    return 1 if report else 0


if __name__ == "__main__":
    raise SystemExit(main())
