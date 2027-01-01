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
    "sentence after a blank line": (0, 0),
    "another text after blank lines": (1, 0),
    "footnote marks": (0, 0),
    "only a table": (0, 0),
    "the next item follows": (1, 0),
    "another number of lines": (0, 1),
    "apostrophe beside the reference": (0, 0),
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
        "na bāhuṃ pacālakaṃ nisīdissāmi",
    ]


def test_an_item_missing_on_one_side_is_reported(tmp_path: Path) -> None:
    out = compare(tmp_path, "1. so nisīdi\n\n2. so tiṭṭhati\n", "1. so nisīdi\n")
    assert out[2] == "6_class.md: key items 2 vs ex items 1"
    assert out[3].startswith("items compared 1 ")
