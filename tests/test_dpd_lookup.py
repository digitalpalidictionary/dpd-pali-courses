"""Tests for kamma/edits/scripts/dpd_lookup.py against a small temporary SQLite DB."""

import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "kamma/edits/scripts/dpd_lookup.py"

COLS = "id, lemma_1, pos, grammar, root_key, root_sign, compound_type, compound_construction, construction, meaning_1, meaning_2, example_1, example_2"

SENT_KEY = "pallaṅkena nisīdi, ujuṃ kāyaṃ paṇidhāya, parimukhaṃ satiṃ upaṭṭhapetvā"
SENT_DPD = (
    "pallaṅkena nisīdi, ujuṃ kāyaṃ paṇidhāya, parimukhaṃ satiṃ upaṭṭhapetvā, bhante"
)

HEADWORDS = [
    (1, "pallaṅka 1", "masc", "masc", "√añc", "a", "", "", "", "couch", "", "", ""),
    (
        2,
        "pallaṅka 2",
        "masc",
        "masc",
        "√añc",
        "a",
        "",
        "",
        "",
        "cross-legged",
        "",
        SENT_DPD,
        "",
    ),
    (
        3,
        "pallaṅkena",
        "ind",
        "ind, adv",
        "√añc",
        "a",
        "",
        "",
        "",
        "(sitting) cross-legged",
        "",
        "",
        "",
    ),
] + [
    (10 + i, f"so {i}", "pron", "", "", "", "", "", "", f"he {i}", "", "", "")
    for i in range(1, 9)
]


@pytest.fixture
def db(tmp_path: Path) -> Path:
    path = tmp_path / "dpd.db"
    con = sqlite3.connect(path)
    con.execute(f"create table dpd_headwords ({COLS})")
    con.execute("create table lookup (lookup_key, headwords)")
    con.execute(
        "create table dpd_roots (root, root_group, root_sign, root_meaning, sanskrit_root_meaning)"
    )
    con.executemany(
        "insert into dpd_roots values (?, ?, ?, ?, ?)",
        [
            ("√gam", 1, "a", "go", "go"),
            ("√har 1", 1, "a", "carry", "carry"),
            ("√har 2", 1, "a", "take, seize", "seize"),
        ],
    )
    con.executemany(
        f"insert into dpd_headwords ({COLS}) values ({','.join('?' * 13)})", HEADWORDS
    )
    con.execute(
        "insert into lookup values (?, ?)", ("pallaṅkena", json.dumps([1, 2, 3]))
    )
    # DPD leaves headwords empty for lookup keys that only have deconstructor data.
    con.execute("insert into lookup values (?, ?)", ("sandhiform", ""))
    con.commit()
    con.close()
    return path


def _run(db: Path, *args: str) -> list[str]:
    out = subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        env={**os.environ, "DPD_DB": str(db)},
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    return out.splitlines()


def test_inflected_form_lists_every_headword_from_lookup(db: Path) -> None:
    lemmas = [line.split(" | ")[0] for line in _run(db, "pallaṅkena")]
    assert lemmas == ["pallaṅka 1", "pallaṅka 2", "pallaṅkena"]


def test_more_than_six_headwords_are_all_printed(db: Path) -> None:
    assert len(_run(db, "so")) == 8


def test_unknown_form_reports_no_headword(db: Path) -> None:
    assert _run(db, "xyz") == ["-- xyz: no headword"]


def test_lookup_key_with_empty_headwords_reports_no_headword(db: Path) -> None:
    assert _run(db, "sandhiform") == ["-- sandhiform: no headword"]


def test_sentence_flag_marks_only_the_quoting_headword(db: Path) -> None:
    lines = _run(db, "pallaṅkena", "--sentence", SENT_KEY)
    marked = [line.split(" | ")[0] for line in lines if line.startswith("EXAMPLE ")]
    assert marked == ["EXAMPLE pallaṅka 2"]
    assert len(lines) == 3


def test_no_flag_output_has_no_example_marker(db: Path) -> None:
    assert not any(line.startswith("EXAMPLE ") for line in _run(db, "pallaṅkena"))


def test_root_flag_accepts_root_with_or_without_sign(db: Path) -> None:
    assert _run(db, "--root", "gam") == _run(db, "--root", "√gam")
    assert _run(db, "--root", "gam") == ["√gam | group 1 | sign a | go | sanskrit: go"]


def test_root_flag_lists_every_homonym(db: Path) -> None:
    meanings = [line.split(" | ")[3] for line in _run(db, "--root", "har")]
    assert meanings == ["carry", "take, seize"]


def test_root_flag_reports_unknown_root(db: Path) -> None:
    assert _run(db, "--root", "xyz") == ["-- xyz: no root"]
