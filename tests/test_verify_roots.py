"""Tests for kamma/edits/scripts/verify_roots.py against a small in-memory SQLite DB."""

import json
import sqlite3
from pathlib import Path

import pytest

from kamma.edits.scripts.verify_roots import (
    WordRoots,
    check,
    find_mentions,
    load_roots,
)


@pytest.fixture
def con() -> sqlite3.Connection:
    c = sqlite3.connect(":memory:")
    c.execute(
        "create table dpd_roots (root, root_group, root_sign, root_meaning, sanskrit_root_meaning)"
    )
    c.executemany(
        "insert into dpd_roots values (?, ?, ?, ?, '')",
        [
            ("√gam", 1, "a", "go"),
            ("√har 1", 1, "a", "carry"),
            ("√har 2", 1, "a", "take, seize"),
            ("√har 3", 1, "a", "live"),
            ("√kar", 7, "o", "do, make"),
            ("√ikkh", 1, "a", "see, mark"),
            ("√su 1", 5, "ṇā", "hear"),
            ("√su 2", 1, "a", "flow"),
            ("√dus 1", 4, "*a", "be angry"),
            ("√dus 2", 4, "a", "corrupt"),
            ("√mah 1", 1, "a", "be great"),
            ("√mah 2", 1, "a", "venerate"),
        ],
    )
    c.execute("create table dpd_headwords (id, lemma_1, pos, root_key)")
    c.executemany(
        "insert into dpd_headwords values (?, ?, ?, ?)",
        [
            (1, "vihāra 1", "masc", "√har 3"),
            (2, "hāra 1", "masc", "√har 1"),
            (3, "sota 1", "masc", "√su 2"),
            (4, "dosa 1", "masc", "√dus 1"),
            (5, "mahanta 1", "adj", "√mah 1"),
            (6, "mahati 1", "pr", "√mah 2"),
        ],
    )
    c.execute("create table lookup (lookup_key, headwords)")
    c.executemany(
        "insert into lookup values (?, ?)",
        [
            ("vihāra", json.dumps([1])),
            ("hāra", json.dumps([2])),
            ("soto", json.dumps([3])),
            ("dosa", json.dumps([4])),
            ("mahantaṃ", json.dumps([5, 6])),
        ],
    )
    return c


def run(
    con: sqlite3.Connection, tmp_path: Path, text: str, folder: str = "ipc"
) -> list[list[str]]:
    path = tmp_path / "page.md"
    path.write_text(text, encoding="utf-8")
    roots = load_roots(con)
    mentions = find_mentions(path, f"docs/{folder}/page.md", roots)
    return check(mentions, roots, WordRoots(con))


def test_equal_gloss_is_not_reported(con: sqlite3.Connection, tmp_path: Path) -> None:
    assert run(con, tmp_path, "| √gam | go | gaccha |\n") == []


def test_leading_to_is_a_difference(con: sqlite3.Connection, tmp_path: Path) -> None:
    rows = run(con, tmp_path, "| √gam | to go | gaccha |\n")
    assert [(r[1], r[8], r[9]) for r in rows] == [("DIFF", "to go", "go")]


def test_homonym_is_chosen_by_the_word_in_the_row(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    rows = run(con, tmp_path, "| √har | to live | vihāra |\n")
    assert [(r[2], r[9], r[10]) for r in rows] == [("BY-WORD", "live", "√har 3")]


def test_inline_gloss_in_a_key_is_compared(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    rows = run(con, tmp_path, "**√kar 7 o (do)**\n", folder="ipc_key")
    assert [(r[1], r[9]) for r in rows] == [("DIFF", "do, make")]


def test_group_and_sign_do_not_use_the_homonym_number(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    rows = run(con, tmp_path, "**√har 1 a (take, seize)**\n", folder="ipc_key")
    assert rows == []


def test_lesson_prose_with_several_rows_is_generic(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    rows = run(con, tmp_path, "The root √har (carry, take) is common.\n", folder="bpc")
    assert [r[1] for r in rows] == ["GENERIC"]
    assert "√har 2=take, seize" in rows[0][11]


def test_unresolvable_is_ambiguous(con: sqlite3.Connection, tmp_path: Path) -> None:
    rows = run(con, tmp_path, "**√har 1 a (be ashamed)**\n", folder="ipc_key")
    assert [r[1] for r in rows] == ["AMBIGUOUS"]


def test_other_sense_is_flagged_for_review(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    rows = run(con, tmp_path, "| √kar | to answer | x |\n")
    assert [(r[1], r[3]) for r in rows] == [("DIFF", "REVIEW")]


def test_generic_gloss_of_verbatim_meanings_is_accepted(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    text = "The root √har (carry; take, seize) is common.\n"
    assert run(con, tmp_path, text, folder="bpc") == []


def test_plus_prefixed_cell_is_reported(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    rows = run(con, tmp_path, "| vi + ā + √kar | to do | x |\n")
    assert [(r[0], r[9]) for r in rows] == [("A2-wording", "do, make")]


def test_space_prefixed_cell_is_reported(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    rows = run(con, tmp_path, "| pa √kar | to promote | x |\n")
    assert [(r[1], r[3]) for r in rows] == [("DIFF", "REVIEW")]


def test_prefixed_verb_meaning_without_to_is_not_detected(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    assert run(con, tmp_path, "| vi + ā + √kar | answer | x |\n") == []


def test_bare_root_cell_is_reported(con: sqlite3.Connection, tmp_path: Path) -> None:
    rows = run(con, tmp_path, "| **√kar**[^1] | to do | x |\n")
    assert [(r[1], r[9]) for r in rows] == [("DIFF", "do, make")]


def test_prefixed_inline_gloss_is_reported(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    rows = run(con, tmp_path, "**ni + √gam (to go) + a**\n", folder="ipc_key")
    assert [(r[0], r[9]) for r in rows] == [("A1-only-leading-to", "go")]


def test_bracketed_gloss_cell_after_bare_root_is_compared(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    rows = run(con, tmp_path, "| vi | √gam | (to go) | **+ ya** | x |\n")
    assert [(r[0], r[8], r[9]) for r in rows] == [
        ("A1-only-leading-to", "(to go)", "(go)")
    ]


def test_bracketed_cell_with_sanskrit_or_example_is_excluded(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    assert run(con, tmp_path, "| √gam | (Sanskrit gam) | x |\n") == []
    assert run(con, tmp_path, "| √gam | (e.g. to go) | x |\n") == []


def test_table_inline_words_come_only_from_the_first_cell(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    rows = run(con, tmp_path, "| gaccha | verb | vihāra | √har (to carry on) |\n")
    assert [(r[2], r[10]) for r in rows] == [("BY-GLOSS", "√har 1")]


def test_apostrophe_form_is_looked_up_without_the_ending(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    rows = run(con, tmp_path, "| -vihāra'ti | verb | x | √har (to live) |\n")
    assert [(r[2], r[10]) for r in rows] == [("BY-WORD", "√har 3")]


def test_word_row_against_exact_gloss_is_a_conflict(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    rows = run(con, tmp_path, "| vihāra | noun | √har 1 a (carry) |\n", "ipc_key")
    assert [(r[0], r[1], r[2], r[9], r[10]) for r in rows] == [
        ("G-word-vs-gloss-conflict", "DIFF", "CONFLICT", "live", "√har 3")
    ]


def test_word_row_against_group_and_sign_is_a_conflict(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    rows = run(con, tmp_path, "| -soto | adj | √su 5 ṇā (listen) |\n", "ipc_key")
    assert [(r[0], r[2], r[9], r[10]) for r in rows] == [
        ("G-word-vs-gloss-conflict", "CONFLICT", "flow", "√su 2")
    ]


def test_table_inline_gloss_uses_words_of_other_cells(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    rows = run(con, tmp_path, "| vihāra | noun | √har (to live) |\n")
    assert [(r[2], r[9], r[10]) for r in rows] == [("BY-WORD", "live", "√har 3")]


def cat(con: sqlite3.Connection, tmp_path: Path, text: str, folder: str = "ipc") -> str:
    rows = run(con, tmp_path, text, folder)
    assert len(rows) == 1
    return rows[0][0]


def test_category_a1(con: sqlite3.Connection, tmp_path: Path) -> None:
    assert cat(con, tmp_path, "| √gam | to go | x |\n") == "A1-only-leading-to"


def test_category_a2(con: sqlite3.Connection, tmp_path: Path) -> None:
    assert cat(con, tmp_path, "| √kar | to do, perform | x |\n") == "A2-wording"


def test_category_b(con: sqlite3.Connection, tmp_path: Path) -> None:
    assert cat(con, tmp_path, "| √kar | to answer | x |\n") == "B-other-sense"


def test_category_c(con: sqlite3.Connection, tmp_path: Path) -> None:
    text = "**√har 1 a (carry away)**\n"
    assert cat(con, tmp_path, text, "ipc_key") == "C-picked-by-gloss-or-group"


def test_category_d(con: sqlite3.Connection, tmp_path: Path) -> None:
    text = "The root √har (carry, take) is common.\n"
    assert cat(con, tmp_path, text, "bpc") == "D-generic"


def test_category_e(con: sqlite3.Connection, tmp_path: Path) -> None:
    assert cat(con, tmp_path, "**√har 1 a (be ashamed)**\n", "ipc_key") == "E-ambiguous"


def test_category_f(con: sqlite3.Connection, tmp_path: Path) -> None:
    assert cat(con, tmp_path, "**√xyz (to do)**\n", "ipc_key") == "F-no-root"


def test_starred_sign_of_the_word_row_is_no_conflict(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    rows = run(con, tmp_path, "| dosa | noun | √dus 4 a (grow angry) |\n", "ipc_key")
    assert [(r[0], r[2], r[10]) for r in rows] == [("A2-wording", "BY-WORD", "√dus 1")]


def test_middle_dot_separates_the_root_group(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    path = tmp_path / "page.md"
    path.write_text("| x | √kar･7 (do, make) |\n", encoding="utf-8")
    roots = load_roots(con)
    mentions = find_mentions(path, "docs/ipc/page.md", roots)
    assert [(m.root, m.group, m.gloss) for m in mentions] == [("√kar", "7", "do, make")]
    assert check(mentions, roots, WordRoots(con)) == []


def test_part_of_speech_chooses_between_two_headwords(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    """mahantaṃ is a form of mahanta (adj, √mah 1) and of mahati (verb, √mah 2)."""
    text = "| mahantaṃ- | adj | nt.acc.sg | great | √mah 1 a (venerate) |\n"
    rows = run(con, tmp_path, text, folder="ipc_key")
    assert [(r[2], r[9], r[10]) for r in rows] == [("CONFLICT", "be great", "√mah 1")]


def test_part_of_speech_accepts_the_right_root(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    text = "| mahantaṃ | verb | pr.3rd.sg | x | √mah 1 a (venerate) |\n"
    assert run(con, tmp_path, text, folder="ipc_key") == []


def test_part_of_speech_without_a_match_leaves_all_headwords(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    text = "| mahantaṃ | prp | masc.acc.sg | x | √mah 1 a (be great) |\n"
    assert run(con, tmp_path, text, folder="ipc_key") == []


def test_meaning_see_is_compared(con: sqlite3.Connection, tmp_path: Path) -> None:
    rows = run(con, tmp_path, "| apekkho | apa + √ikkh (see) + a |\n")
    assert [(r[8], r[9]) for r in rows] == [("see", "see, mark")]


def test_cross_reference_see_is_skipped(
    con: sqlite3.Connection, tmp_path: Path
) -> None:
    assert run(con, tmp_path, "The root √ikkh (see class 5) is rare.\n") == []
