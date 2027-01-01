# kamma/audit/scripts/key_vs_ex.py

Version: 8126680665
Kind: change
Summary: The check of the keys against the exercises reads every sentence (today it skips 31, in classes 6 and 15) and drops 44 false reports out of 80.
Approved: 2027-01-01
Behaviour: Footnote marks and an apostrophe beside the reference no longer count as a difference; the last line lists the sentences that have another number of lines in the key than in the exercise (today two, both in class 12).
Live run: none

## What it does

It pairs the numbered items of each key file with those of the exercise file of the same name and prints every pair whose text differs.
An auditor reads that list. It only reads files. Run on the real files on 2027-01-01, it has these faults:

- **It skips sentences.** It reads a sentence only on an indented line directly below the item. In `docs/bpc_ex/6_class.md`, items 5 to
  31 have a blank line in between, so 27 sentences are reported as different with an empty exercise side. 23 of them are equal; the four
  real differences do not stand out (item 30: `bāhu-ppacālakaṃ` against `bāhuṃ pacālakaṃ`). In class 15 the four texts stand below a
  blank line in both files: they are never compared, and nothing says so.
- **It reports footnote numbers.** Each folder numbers its own footnotes (`kamma/edits/guide.md`, "Step 5, Verify files"), so a marked
  sentence always looks different: 8 of 9 reports for the IPC, 13 for the BPC. A footnote in only one of the two is normal: those in the
  keys explain the analysis, those in the exercises explain the sentence.
- **The last line misses line breaks.** It asks only whether there is a break at all, and the break after the reference always is one.
  So it misses `12_class.md` #3, two lines in the key and one in the exercise. What it does name for the IPC is an apostrophe beside the
  reference (class 23 #9), which the owner's rule allows (`kamma/edits/guide.md`, "Sandhi apostrophes, IPC").

`items()` also counts sections and repeated numbers, and `flat()` throws both away again. The change takes them out: 75 lines, not 99.

## Exact change

Seven places in `kamma/audit/scripts/key_vs_ex.py`, from top to bottom.

**1. The import**

Old:

```python
from collections import Counter
```

New:

```python
from itertools import dropwhile, takewhile
```

**2. The patterns**

Old:

```python
ITEM = re.compile(r"^(\d+)\\?\.\s")
```

New:

```python
ITEM = re.compile(r"^(\d+)\\?\.\s")
# A blank line, a table or the next item ends a sentence.
END = re.compile(r"\s*$|\||\d+\\?\.\s")
```

**3. The functions: from `def items` to the end of `has_break`, one block**

Old:

```python
def items(p: Path) -> dict[tuple[str, int, int], tuple[int, str]]:
    out: dict[tuple[str, int, int], tuple[int, str]] = {}
    sec = "main"
    seen: Counter[tuple[str, int]] = Counter()
    lines = p.read_text().splitlines()
    for i, line in enumerate(lines, 1):
        if line.startswith("#") or re.match(r"^\*\*.*\*\*\s*$", line):
            if not ITEM.match(line):
                sec = re.sub(r"[#*]", "", line).strip().lower()
        m = ITEM.match(line)
        if m:
            k = (sec, int(m.group(1)))
            seen[k] += 1
            text = ITEM.sub("", line, count=1).strip()
            # The converted header puts the sentence on an indented line below it.
            j = i
            while j < len(lines) and lines[j].strip() and lines[j][:1] in (" ", "\t"):
                text = f"{text}\n{lines[j].strip()}"
                j += 1
            out[(sec, int(m.group(1)), seen[k])] = (i, text)
    return out


def flat(d: dict[tuple[str, int, int], tuple[int, str]]) -> list[tuple[int, int, str]]:
    return [(k[1], v[0], v[1]) for k, v in sorted(d.items(), key=lambda kv: kv[1][0])]


BREAK = r"\s+/\s+|\n"


def unmark(t: str) -> str:
    return t.replace("^^", "").replace("*", "")


def norm(t: str) -> str:
    t = unmark(re.sub(rf"\s*{BREAK}", " ", t)).replace("ṁ", "ṃ")
    t = re.sub(r"['’‘\"“”]", "", t)
    return re.sub(r"\s+", " ", t).strip()


def label(t: str) -> str:
    return unmark(re.split(BREAK, t)[0]).strip()


def has_break(t: str) -> bool:
    return bool(re.search(BREAK, t))
```

New:

```python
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
```

**4. The call in the loop**

Old:

```python
    ki, ei = flat(items(f)), flat(items(e))
```

New:

```python
    ki, ei = items(f), items(e)
```

**5. The second condition in the loop**

Old:

```python
        if has_break(ks) != has_break(es) or label(ks) != label(es):
```

New:

```python
        if ks.count("\n") != es.count("\n"):
```

**6. The text of the first result line**

Old:

```python
    "different after normalising quotes, marking, line-break spacing, ṁ:",
```

New:

```python
    "different after normalising quotes, marking, footnote marks, line breaks, ṁ:",
```

**7. The last line**

Old:

```python
print("label / line-break differences:", len(fmt), " ".join(fmt))
```

New:

```python
print("items with another number of lines:", len(fmt), " ".join(fmt))
```

## Callers checked

- `README.md` ("Course Audits") and `kamma/audit/guide.md` ("Course checks") name only the command. Its arguments stay the same, and what
  they say about it stays true.
- `kamma/edits/guide.md` ("Sandhi apostrophes, IPC") says that the script ignores apostrophes. That stays true.
- No program reads the output: outside this file, only archived notes contain its wording.
- study-tools has the folder `kamma/audit/scripts` as a link to this one. Nothing there uses this script, and it has no exercises.
  dpd-db does not use it.
- No sibling version. `kamma/edits/scripts/verify_key.py` has a similar fault; it stands in `kamma/improve/ideas.md`.
- No caller has tests that would have to run again.

## Test cases

A new file, `tests/test_key_vs_ex.py`. It runs the script as a command on two small files in a temporary folder.

| Case | In | Today (different, last line) | After |
| --- | --- | --- | --- |
| marking and quotes | the same sentence with `**`, `^^`, an apostrophe and `ṁ` in the key | 0, 0 | 0, 0 |
| sentence after a blank line | the same two lines, in the exercise below a blank line | 1, 1 | 0, 0 |
| another text after blank lines | two different texts, in both files below two blank lines | 0, 0 | 1, 0 |
| footnote marks | the same sentence with other footnote numbers | 1, 1 | 0, 0 |
| only a table | an item with a table and no sentence | 0, 0 | 0, 0 |
| the next item follows | two items without a blank line, the second one differs | 1, 1 | 1, 0 |
| another number of lines | the same words, two lines in the key and one in the exercise | 0, 0 | 0, 1 |
| apostrophe beside the reference | `tiṇ'avatthārakaṃ` against `tiṇavatthārakaṃ` | 0, 1 | 0, 0 |
| another item number | the same sentence as item 1 and as item 2 | 1, 0 | 1, 0 |
| the report | two different sentences, in the exercise below a blank line | place, key sentence, only the reference of the exercise | also the sentence of the exercise |
| a missing item | two items in the key, one in the exercise | `key items 2 vs ex items 1`, one compared | the same |

The complete file with the results of today:

```python
"""Tests for kamma/audit/scripts/key_vs_ex.py, run as a command on one small key file and exercise file."""

import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "kamma/audit/scripts/key_vs_ex.py"
REF = "1. [MN2](https://s.dhamma.gift/mn/mn2/index.html)"
TABLE = "\n\n| | |\n| --- | --- |\n"

# name: the key file, the exercise file
TEXTS = {
    "marking and quotes": (
        f"{REF}\n   **so** ^^evaṁ^^ ekam'antaṃ nisīdi{TABLE}| so | pron |\n",
        f"{REF}\n   so evaṃ ekamantaṃ nisīdi{TABLE}| so | |\n",
    ),
    "sentence after a blank line": (
        f"{REF}\n   so nisīdi,\n   so tiṭṭhati{TABLE}| so | pron |\n",
        f"1. **{REF[3:]}**\n\n**so** nisīdi,\nso tiṭṭhati{TABLE}| so | |\n",
    ),
    "another text after blank lines": (
        f"{REF}\n\n\nso nisīdi{TABLE}| so | pron |\n",
        f"{REF}\n\n\nso tiṭṭhati{TABLE}| so | |\n",
    ),
    "footnote marks": (
        f"{REF} (modif)\n   so[^6] nisīdi{TABLE}| so | pron |\n",
        f"{REF} (modif) [^13]\n   so nisīdi[^14]{TABLE}| so | |\n",
    ),
    "only a table": (
        f"8. kāyassa bhedā{TABLE}| kāyassa | noun |\n",
        f"8. kāyassa bhedā{TABLE}| kāyassa | |\n",
    ),
    "the next item follows": (
        "1. so nisīdi\n2. so tiṭṭhati",
        "1. so nisīdi\n2. so gacchati",
    ),
    "another number of lines": (
        f"{REF}\n   so nisīdi,\n   so tiṭṭhati\n",
        f"{REF}\n   so nisīdi, so tiṭṭhati\n",
    ),
    "apostrophe beside the reference": (
        f"{REF} tiṇ'avatthārakaṃ\n   so nisīdi\n",
        f"{REF} tiṇavatthārakaṃ\n   so nisīdi\n",
    ),
    "another item number": ("1. so nisīdi\n", "2. so nisīdi\n"),
}

# name: items reported as different, items in the last line
EXPECTED = {
    "marking and quotes": (0, 0),
    "sentence after a blank line": (1, 1),
    "another text after blank lines": (0, 0),
    "footnote marks": (1, 1),
    "only a table": (0, 0),
    "the next item follows": (1, 1),
    "another number of lines": (0, 0),
    "apostrophe beside the reference": (0, 1),
    "another item number": (1, 0),
}


def compare(root: Path, key: str, ex: str) -> list[str]:
    """The output lines for one key file and one exercise file."""
    for folder, text in (("key", key), ("ex", ex)):
        (root / folder).mkdir()
        (root / folder / "6_class.md").write_text(text, encoding="utf-8")
    done = subprocess.run(
        [sys.executable, str(SCRIPT), str(root / "key"), str(root / "ex")],
        capture_output=True,
        text=True,
        check=True,
    )
    return done.stdout.splitlines()


@pytest.mark.parametrize("name", TEXTS)
def test_what_counts_as_a_difference(tmp_path: Path, name: str) -> None:
    out = compare(tmp_path, *TEXTS[name])
    different = int(out[-2].rsplit(" ", 1)[1])
    listed = int(out[-1].split(": ")[1].split(" ")[0])
    assert (different, listed) == EXPECTED[name]


def test_a_report_names_the_place_and_shows_both_sentences(tmp_path: Path) -> None:
    out = compare(
        tmp_path,
        f"# Key\n\n{REF}\n   na bāhu-ppacālakaṃ nisīdissāmi\n",
        f"{REF}\n\nna bāhuṃ pacālakaṃ nisīdissāmi\n",
    )
    assert out[2:-2] == [
        "6_class.md:3 (ex:1) #1/1",
        f"   KEY {REF[3:]}",
        "na bāhu-ppacālakaṃ nisīdissāmi",
        f"   EX  {REF[3:]}",
    ]


def test_an_item_missing_on_one_side_is_reported(tmp_path: Path) -> None:
    out = compare(tmp_path, "1. so nisīdi\n\n2. so tiṭṭhati\n", "1. so nisīdi\n")
    assert out[2] == "6_class.md: key items 2 vs ex items 1"
    assert out[3].startswith("items compared 1 ")
```

After the change, two places in the test file get new results.

**1. The results**

Old:

```python
EXPECTED = {
    "marking and quotes": (0, 0),
    "sentence after a blank line": (1, 1),
    "another text after blank lines": (0, 0),
    "footnote marks": (1, 1),
    "only a table": (0, 0),
    "the next item follows": (1, 1),
    "another number of lines": (0, 0),
    "apostrophe beside the reference": (0, 1),
    "another item number": (1, 0),
}
```

New:

```python
EXPECTED = {
    "marking and quotes": (0, 0),
    "sentence after a blank line": (0, 0),
    "another text after blank lines": (1, 0),
    "footnote marks": (0, 0),
    "only a table": (0, 0),
    "the next item follows": (1, 0),
    "another number of lines": (0, 1),
    "apostrophe beside the reference": (0, 0),
    "another item number": (1, 0),
}
```

**2. The exercise side of the report**

Old:

```python
        f"   EX  {REF[3:]}",
    ]
```

New:

```python
        f"   EX  {REF[3:]}",
        "na bāhuṃ pacālakaṃ nisīdissāmi",
    ]
```

## Live run

None: the script writes nothing. The audit ran the changed version on the real files, from a throwaway copy, on 2027-01-01:

| Folders | Compared | Different, before | Different, after | Last line, after |
| --- | --- | --- | --- | --- |
| `docs/ipc_key docs/ipc_ex` | 271 | 9 | 1 | 0 |
| `docs/bpc_key docs/bpc_ex` | 464 | 71 | 35 | 2 (class 12 #3, class 12 Extra #1) |

Each of the 44 reports that go away is a footnote mark (21) or a sentence that was not read (23). The numbers change with the course files.

## Not changing

- The remaining 36 reports are real differences of the text and stay. The owner keeps those with parts in round brackets in the key of
  class 14 (`kamma/audit/decisions.md`, 2026-12-27); for the others, such as a written-out `iti` in BPC exercises, no decision was found.
- ` / ` no longer counts as a line break in an item. No item has one since the course files use indented lines; a new one would be reported.
- Items are paired by their order. `kamma/edits/scripts/verify_key.py` already fails if the numbers of a key and its exercise differ.
- An exercise file without a key file is not reported. Today every file has its partner.
- The layout of class 6 in `docs/bpc_ex/` is row 06-28 in `kamma/audit/classes/class_06.md`. If it is applied, this change is still
  needed for class 15.
