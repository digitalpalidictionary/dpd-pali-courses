"""Tests for scripts/update_dpd_lists.py using fixture rows and text, not the DB."""

import pytest

from scripts.update_dpd_lists import (
    Row,
    cardinal_rows,
    clean,
    group_digits,
    large_rows,
    pali_key,
    replace_after_marker,
    word_line,
)


def test_pali_key_aspirate_is_one_letter_after_base():
    assert pali_key("kuta") < pali_key("khaha")
    assert pali_key("khaha") < pali_key("gaha")


def test_pali_key_prefix_order():
    assert pali_key("anuppabandha") < pali_key("anubandha")


def test_pali_key_long_vowel_after_short():
    assert pali_key("a") < pali_key("ā") < pali_key("i")


def test_clean_strips_homonym_number():
    assert clean("aṭṭha 1.1") == "aṭṭha"
    assert clean("eka") == "eka"


def test_group_digits():
    assert group_digits(999) == "999"
    assert group_digits(1000) == "1 000"
    assert group_digits(10**14) == "100 000 000 000 000"


def test_cardinal_rows_rejects_bad_meanings():
    rows: list[Row] = [
        ("a1", "a1", "five or six (5 or 6)"),
        ("a2", "a2", "ninety plus (90+)"),
        ("a3", "a3", "seven and a half (7.5)"),
        ("a4", "a4", "huge 10⁵⁶"),
        ("a5", "a5", "of eight"),
        ("eka", "ek", "one (1)"),
    ]
    lines, words = cardinal_rows(rows)
    assert lines == ["| 1 | eka |"]
    assert words == {"eka"}


def test_cardinal_rows_irregular_filter_and_parentheses():
    rows: list[Row] = [
        ("catu", "catu", "four (4)"),
        ("cattāro", "!cattār", "four (4)"),
        ("caturo", "!catur", "four (4)"),
        ("pañcabhi", "!pañcabh", "by five; with five (5)"),
        ("pañca", "pañc", "five (5)"),
    ]
    lines, _ = cardinal_rows(rows)
    assert lines == ["| 4 | catu / (caturo / cattāro) |", "| 5 | pañca |"]


def test_cardinal_rows_homonym_lowest_value_and_numeric_order():
    rows: list[Row] = [
        ("dasa", "das", "ten (10)"),
        ("ekasata 2", "ekasat", "one hundred and one (101)"),
        ("ekasata 1", "ekasat", "one hundred (100)"),
        ("eka", "ek", "one (1)"),
        ("sahassa", "sahass", "thousand (1000)"),
    ]
    lines, _ = cardinal_rows(rows)
    assert lines == [
        "| 1 | eka |",
        "| 10 | dasa |",
        "| 100 | ekasata |",
        "| 1 000 | sahassa |",
    ]


def test_large_rows_meaning_2_join_exclude_and_digits():
    rows: list[Row] = [
        ("akkhobhinī 1", "", "10⁴²"),
        ("akkhohinī", "army (10⁴²)", ""),
        ("nahuta", "", "10⁴"),
        ("pakoṭi", "a lot", "10¹⁴"),
        ("plain", "an army of ten", "nothing"),
    ]
    lines = large_rows(rows, exclude={"nahuta"})
    assert len(lines) == 2
    assert lines[0] == "| pakoṭi | 10^14 | 100 000 000 000 000 |"
    assert lines[1].startswith("| akkhobhinī / akkhohinī | 10^42 | 1 000 000 000")
    assert "nahuta" not in "".join(lines)


def test_word_line_separators():
    assert word_line(["bha", "ka", "kha"], " ") == "ka kha bha"
    assert word_line(["bha", "ka"], ", ") == "ka, bha"


TABLE = "intro\n\nmarker line here\n\n| | |\n| --- | --- |\n| 1 | old |\n\nafter\n"


def test_replace_table_only():
    out = replace_after_marker(
        TABLE, "marker line", ["| 1 | new |", "| 2 | two |"], "table"
    )
    assert out == (
        "intro\n\nmarker line here\n\n| | |\n| --- | --- |\n"
        "| 1 | new |\n| 2 | two |\n\nafter\n"
    )


def test_replace_line_only():
    text = "head\nderived from **x**\n\nold words\n\ntail\n"
    out = replace_after_marker(text, "derived from **x**", "new words", "line")
    assert out == "head\nderived from **x**\n\nnew words\n\ntail\n"


@pytest.mark.parametrize("prefix", ["[^7]: ptp - ", "[^31]: ptp - ", "ptp - "])
def test_replace_inline_keeps_prefix(prefix):
    text = f"above\n{prefix}old, list\nbelow\n"
    out = replace_after_marker(text, "ptp - ", "new, list", "inline")
    assert out == f"above\n{prefix}new, list\nbelow\n"


def test_missing_marker_raises():
    with pytest.raises(ValueError):
        replace_after_marker("nothing\n", "ptp - ", "x", "inline")


def test_duplicate_marker_raises():
    with pytest.raises(ValueError):
        replace_after_marker("ptp - a\nptp - b\n", "ptp - ", "x", "inline")


def test_idempotent():
    once = replace_after_marker(TABLE, "marker line", ["| 1 | new |"], "table")
    twice = replace_after_marker(once, "marker line", ["| 1 | new |"], "table")
    assert once == twice
