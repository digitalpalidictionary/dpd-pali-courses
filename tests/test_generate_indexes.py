"""Tests for index title cleanup, including the anubandha asterisk."""

from scripts.generate_indexes import clean_title


def test_clean_title_preserves_leading_anubandha_asterisk():
    assert clean_title("*a (dyed with)") == "*a (dyed with)"


def test_clean_title_strips_paired_italics():
    assert clean_title("*sara-sandhi*") == "sara-sandhi"


def test_clean_title_strips_bold():
    assert clean_title("**More Primary Derivatives**") == "More Primary Derivatives"
