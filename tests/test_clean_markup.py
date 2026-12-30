"""Tests for the shared Markdown markup transforms in tools/clean_markup.py."""

import unittest

from tools.clean_markup import mark_attributions, mark_underlines, stack_table_cells


class TestStackTableCells(unittest.TestCase):
    def test_well_formed_rows(self):
        """A spaced slash between table pipes becomes the supplied break string."""
        md = "| masc.abl.sg / masc.nom.pl |\n"
        self.assertEqual(
            stack_table_cells(md, "<br>"), "| masc.abl.sg<br>masc.nom.pl |\n"
        )

    def test_does_not_touch_tight_slashes_or_urls(self):
        """A tight slash (e/ay, URLs) is inline content and must survive untouched."""
        md = "| e/ay | https://example.com/a/b |\n"
        self.assertEqual(stack_table_cells(md, "<br>"), md)

    def test_does_not_touch_prose_lines(self):
        """Only lines that start with a pipe are table rows."""
        md = "This / that is prose.\n- a / b\n"
        self.assertEqual(stack_table_cells(md, "<br>"), md)


class TestMarkUnderlines(unittest.TestCase):
    def test_pairs_become_the_supplied_strings(self):
        """Two pairs on one line convert separately, also inside a word."""
        self.assertEqual(
            mark_underlines("**jhāyino**'^^mhā^^ ^^hoti^^", "<u>", "</u>"),
            "**jhāyino**'<u>mhā</u> <u>hoti</u>",
        )

    def test_nested_bold_and_footnote_ref(self):
        """Bold and a footnote ref survive inside an underline span."""
        self.assertEqual(
            mark_underlines("^^**hoti**[^5]^^", "[", "]{.underline}"),
            "[**hoti**[^5]]{.underline}",
        )

    def test_unpaired_marker_stays_literal(self):
        """A marker is never paired across lines."""
        md = "^^hoti\ngacchati^^\n"
        self.assertEqual(mark_underlines(md, "<u>", "</u>"), md)

    def test_single_carets_are_untouched(self):
        """Exponents and footnote refs use one caret."""
        md = "10^12 and 10^14[^1][^2]"
        self.assertEqual(mark_underlines(md, "<u>", "</u>"), md)


class TestMarkAttributions(unittest.TestCase):
    def test_standalone_em_dash_line_is_marked(self):
        """A bare `— ` paragraph gets the right-align marker after it."""
        md = "Text.\n\n— *[AN8.53](x.md)*\n\nMore.\n"
        self.assertEqual(
            mark_attributions(md),
            "Text.\n\n— *[AN8.53](x.md)*\n{: .align-right }\n\nMore.\n",
        )

    def test_last_line_of_file_is_marked(self):
        """The trailing paragraph is an attribution when nothing follows it."""
        self.assertEqual(mark_attributions("— AN4.180"), "— AN4.180\n{: .align-right }")

    def test_continuation_of_a_paragraph_is_not_marked(self):
        """An em-dash line directly under prose is part of that paragraph."""
        md = "Some prose\n— not an attribution\n\nNext.\n"
        self.assertEqual(mark_attributions(md), md)

    def test_em_dash_followed_by_text_is_not_marked(self):
        """An em-dash line followed by more text is not a paragraph of its own."""
        md = "Text.\n\n— not alone\nmore text here.\n"
        self.assertEqual(mark_attributions(md), md)

    def test_is_idempotent(self):
        """Running twice must not duplicate the marker."""
        once = mark_attributions("Text.\n\n— ref\n")
        self.assertEqual(mark_attributions(once), once)


if __name__ == "__main__":
    unittest.main()
