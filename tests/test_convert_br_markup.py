"""Tests for scripts/convert_br_markup.py: one test per conversion rule plus the safety checks."""

from pathlib import Path

import pytest

import scripts.convert_br_markup as converter

COUNTS = dict.fromkeys(converter.RULES, 0)


def convert(text: str) -> str:
    return converter.convert_text(text, dict(COUNTS))


def test_rule_a_table_cell_br_becomes_spaced_slash():
    assert convert("| a<br>b |\n") == "| a / b |\n"


def test_rule_b_item_header_sentence_moves_to_indented_line():
    out = convert("13. [DN16.27](x) (simpl) <br>sentence here\n")
    assert out == "13. [DN16.27](x) (simpl)\n    sentence here\n"


def test_rule_b_single_digit_indent_is_three_spaces():
    out = convert("1. [AN1.1](x) <br>sentence\n")
    assert out == "1. [AN1.1](x)\n   sentence\n"


def test_rule_b_aborts_when_continuation_would_be_a_list_item():
    with pytest.raises(converter.ConversionError):
        convert("1. [AN1.1](x) <br>2. second\n")


def test_rule_c_whole_bold_line_splits_into_bold_lines():
    out = convert("**A<br>(or)<br>B**\n")
    assert out == "**A**\n**(or)**\n**B**\n"


def test_rule_d_other_line_splits():
    assert convert("one<br>two\n") == "one\ntwo\n"


def test_rule_e_align_marker_becomes_em_dash_prefix():
    out = convert("Some ref\n{: .align-right }\n")
    assert out == "— Some ref\n"


def test_rule_e_keeps_italic_and_link_after_dash():
    out = convert("*[AN8.53](x)*\n{: .align-right }\n")
    assert out == "— *[AN8.53](x)*\n"


def test_rule_e_replaces_escaped_dash_prefix():
    out = convert("\\- Charles Duroiselle\n{: .align-right }\n")
    assert out == "— Charles Duroiselle\n"


def test_rule_f_heading_id_is_removed():
    out = convert("## Declension of -i masc {: #declension-of-i-masc}\n")
    assert out == "## Declension of -i masc\n"


def test_rule_f_link_fragment_follows_the_generated_slug(tmp_path: Path):
    page = tmp_path / "class_5" / "4_masc_ii.md"
    page.parent.mkdir()
    page.write_text("# Declension of -ī masc {: #declension-of-ii-masc}\n")
    other = tmp_path / "class_11" / "3_adj.md"
    other.parent.mkdir()
    target = tmp_path / "class_5" / "4_masc_ii.md"
    slug_maps = {target.resolve(): {"declension-of-ii-masc": "declension-of-i-masc"}}
    counts = dict.fromkeys(converter.RULES, 0)
    out = converter.rewrite_links(
        "[**(-ī)**](../class_5/4_masc_ii.md#declension-of-ii-masc)\n",
        other,
        slug_maps,
        counts,
    )
    assert out == "[**(-ī)**](../class_5/4_masc_ii.md#declension-of-i-masc)\n"
    assert counts["links"] == 1


def test_existing_spaced_slash_is_left_alone():
    text = "| a / b |\n"
    assert convert(text) == text


def test_conversion_is_idempotent():
    text = (
        "13. [DN16.27](x) (simpl) <br>sentence here\n\n"
        "| a<br>b |\n\n"
        "**A<br>B**\n\n"
        "Ref\n{: .align-right }\n\n"
        "## Heading {: #heading}\n"
    )
    once = convert(text)
    assert converter.convert_text(once, dict(COUNTS)) == once


def test_invariant_rejects_data_loss(monkeypatch: pytest.MonkeyPatch):
    def lossy(text: str, counts: dict[str, int]) -> str:
        return text.replace("keep", "")

    monkeypatch.setattr(converter, "convert_text", lossy)
    with pytest.raises(converter.ConversionError):
        converter.convert_file("keep me\n", Path("x.md"), {}, dict(COUNTS))


def test_invariant_accepts_the_equivalent_shapes():
    assert converter.normalise("a<br>b") == converter.normalise("a / b")
    assert converter.normalise("Ref\n{: .align-right }\n") == converter.normalise(
        "— Ref\n"
    )
    assert converter.normalise("a<br>b") != converter.normalise("a<br>c")


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v"]))
