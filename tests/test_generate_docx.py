import argparse
import tempfile
import unittest
import unittest.mock
import os

from tests.workspace import workspace
from tools import license_notice
from scripts.generate_docx import (
    get_markdown_files,
    clean_markdown_content,
    escape_part_hyphens,
    generate_docx,
)


class TestGenerateDocx(unittest.TestCase):
    def test_escape_part_hyphens(self):
        """Hyphen runs on a table word are escaped; separator rows and prose stay."""
        text = "\n".join(
            [
                "| Pāli | POS |",
                "| --- | --- |",
                "|---|---|",
                "| brahma-- | n |",
                "| --cariyassa | n |",
                "| x--- | n |",
                "| ---y [ca] | n |",
                "| na- | n |",
                "wait -- or --- here",
            ]
        )
        want = "\n".join(
            [
                "| Pāli | POS |",
                "| --- | --- |",
                "|---|---|",
                "| brahma\\-\\- | n |",
                "| \\-\\-cariyassa | n |",
                "| x\\-\\-\\- | n |",
                "| \\-\\-\\-y [ca] | n |",
                "| na- | n |",
                "wait -- or --- here",
            ]
        )
        self.assertEqual(escape_part_hyphens(text), want)

    def test_escape_part_hyphens_leaves_aligned_separator_rows(self):
        """A separator row with colons must stay, or pandoc loses the whole table."""
        text = "\n".join(["| :--- | ---: |", "|:---|:---:|", "| :-- | --: |"])
        self.assertEqual(escape_part_hyphens(text), text)

    def test_escaped_hyphens_survive_pandoc(self):
        """Pandoc smart would turn -- and --- into dashes; the escape keeps them literal."""
        import pypandoc

        md = escape_part_hyphens("| W |\n| --- |\n| brahma-- |\n| ---y |")
        out = pypandoc.convert_text(md, "plain", format="markdown+hard_line_breaks")
        self.assertIn("brahma--", out)
        self.assertIn("---y", out)

    def test_get_markdown_files(self):
        """Test that get_markdown_files returns a dictionary with the expected folders."""
        with workspace():
            f_by_dir = get_markdown_files("docs")
        expected_folders = ["bpc", "bpc_ex", "bpc_key", "ipc", "ipc_ex", "ipc_key"]
        for folder in expected_folders:
            self.assertIn(folder, f_by_dir)
            self.assertIsInstance(f_by_dir[folder], list)

    def test_clean_markdown_content(self):
        """Test that clean_markdown_content removes UI elements."""
        content = """
# Title
<div class="nav-links"><a href="prev.md">Prev</a></div>
Some text.
<div class="feedback">Feedback</div>
<a class="next" href="next.md">Next</a>
"""
        cleaned = clean_markdown_content(content)
        self.assertNotIn("nav-links", cleaned)
        self.assertNotIn("feedback", cleaned)
        self.assertNotIn('class="next"', cleaned)
        self.assertIn("# Title", cleaned)
        self.assertIn("Some text.", cleaned)

    def test_generate_docx(self):
        """Test generating a simple .docx file."""
        md_text = "# Test Title\nThis is a test paragraph."
        with tempfile.TemporaryDirectory() as tmp:
            output_file = os.path.join(tmp, "test_output.docx")
            generate_docx(md_text, output_file)
            self.assertTrue(os.path.exists(output_file))

    def test_links_between_files_with_the_same_name(self):
        """Each class has its own 1_review.md: a link goes to the file it names by path."""
        from scripts.generate_docx import aggregate_markdown

        files_data = [
            ("docs/bpc/class_1/1_review.md", "# Review 1\n[own](1_review.md)"),
            (
                "docs/bpc/class_2/1_review.md",
                "# Review 2\n[own](1_review.md) [other](../class_1/1_review.md#top)",
            ),
        ]
        aggregated = aggregate_markdown("Course", files_data)
        first, second = aggregated.split("# Review 2")
        self.assertIn("[]{#class_1_1_review_md}", first)
        self.assertIn("[own](#class_1_1_review_md)", first)
        self.assertIn("[]{#class_2_1_review_md}", first)
        self.assertIn("[own](#class_2_1_review_md)", second)
        self.assertIn("[other](#class_1_1_review_md)", second)

    def test_link_to_a_page_outside_the_document(self):
        """A page that is not in the document is linked on the published site."""
        from scripts.generate_docx import aggregate_markdown

        content = (
            "[key](../../bpc_key/2_class.md#x) [index](../../ipc/index.md) "
            "[web](http://google.com/a.md)"
        )
        aggregated = aggregate_markdown(
            "Course", [("docs/bpc/class_2/1_review.md", content)]
        )
        site = "https://digitalpalidictionary.github.io/dpd-pali-courses/"
        self.assertIn(f"[key]({site}bpc_key/2_class/#x)", aggregated)
        self.assertIn(f"[index]({site}ipc/)", aggregated)
        self.assertIn("[web](http://google.com/a.md)", aggregated)

    def test_main_with_data(self):
        """Test the main function with mock data."""
        from scripts.generate_docx import main

        mock_files = {
            "bpc": ["docs/bpc/class_1/index.md", "docs/bpc/class_1/1_intro.md"]
        }

        with (
            workspace(),
            unittest.mock.patch(
                "scripts.generate_docx.argparse.ArgumentParser"
            ) as mock_ap,
            unittest.mock.patch(
                "scripts.generate_docx.get_markdown_files", return_value=mock_files
            ),
            unittest.mock.patch("scripts.generate_docx.generate_docx") as mock_gen,
            unittest.mock.patch("scripts.generate_docx.post_process_docx"),
            unittest.mock.patch("subprocess.run"),
        ):
            mock_ap.return_value.parse_args.return_value = argparse.Namespace(
                folder=None
            )
            with (
                unittest.mock.patch(
                    "builtins.open", unittest.mock.mock_open(read_data="# Content")
                ),
                unittest.mock.patch("os.path.exists", return_value=True),
            ):
                main()
            mock_gen.assert_called()

    def test_aggregate_markdown(self):
        """Test the aggregation logic."""
        from scripts.generate_docx import aggregate_markdown

        files_data = [
            ("class_1/topic.md", "# Topic 1\nContent 1"),
            ("class_2/topic.md", "# Topic 2\nContent 2"),
        ]
        aggregated = aggregate_markdown(
            "Test Course", files_data, about_content="About", lit_content="Literature"
        )
        self.assertIn("# Test Course", aggregated)
        self.assertIn("About", aggregated)
        self.assertIn("Literature", aggregated)
        self.assertIn("# Topic 1", aggregated)
        self.assertIn("# Topic 2", aggregated)
        self.assertIn("[]{#class_1_topic_md}", aggregated)
        self.assertIn("[]{#class_2_topic_md}", aggregated)

    def test_empty_aggregation(self):
        """Test aggregation with no files."""
        from scripts.generate_docx import aggregate_markdown

        aggregated = aggregate_markdown("Empty", [])
        self.assertEqual(aggregated, f"# Empty\n\n{license_notice.MARKDOWN}\n\n")

    def test_stacked_table_cell_and_right_aligned_attribution(self):
        """A spaced cell slash becomes a real cell break and an em-dash line is right-aligned."""
        from scripts.generate_docx import (
            aggregate_markdown,
            generate_docx,
            post_process_docx,
        )
        from docx import Document
        from docx.enum.text import WD_ALIGN_PARAGRAPH

        md = "| h |\n| --- |\n| a / b |\n\n— AN4.180\n"
        aggregated = aggregate_markdown("Test", [("class_1/topic.md", md)])
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "out.docx")
            generate_docx(aggregated, out)
            post_process_docx(out, "bpc")
            doc = Document(out)

            cell_xml = doc.tables[0].rows[1].cells[0]._tc.xml
            self.assertIn("<w:br/>", cell_xml)
            self.assertNotIn(" / ", doc.tables[0].rows[1].cells[0].text)
            para = next(p for p in doc.paragraphs if p.text.startswith("— "))
            self.assertEqual(para.alignment, WD_ALIGN_PARAGRAPH.RIGHT)

    def test_exercise_table_borders_and_widths(self):
        """Exercise tables get all borders and fixed full widths; other folders do not."""
        from docx import Document
        from docx.oxml.ns import qn

        from scripts.generate_docx import post_process_docx

        def table(cols: int) -> str:
            head = "|" + " h |" * cols
            rule = "|" + " --- |" * cols
            long_row = "|" + f" {'word ' * 30}|" + " |" * (cols - 1)
            return "\n".join([head, rule, long_row, "| |"])

        md = "\n\n".join(f"Table {n}\n\n{table(n)}" for n in (5, 4, 2, 3))
        want = {
            5: [2600, 917, 1303, 3225, 1183],
            4: [2600, 917, 1303, 4408],
            2: [4614, 4614],
            3: [3076, 3076, 3076],
        }
        sides = ["top", "left", "bottom", "right", "insideH", "insideV"]

        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "out.docx")
            generate_docx(md, out, folder="ipc_ex")
            post_process_docx(out, "ipc_ex")
            tables = Document(out).tables
            self.assertEqual(len(tables), len(want))

            for tbl, widths in zip(tables, want.values()):
                tbl_pr = tbl._tbl.tblPr
                borders = tbl_pr.findall(qn("w:tblBorders"))
                self.assertEqual(len(borders), 1)
                self.assertEqual(
                    [(b.tag, b.get(qn("w:val"))) for b in borders[0]],
                    [(qn(f"w:{side}"), "single") for side in sides],
                )
                for tag, attr, value in (
                    ("w:tblW", "w:w", "9228"),
                    ("w:tblW", "w:type", "dxa"),
                    ("w:tblLayout", "w:type", "fixed"),
                    ("w:tblInd", "w:w", "-108"),
                ):
                    found = tbl_pr.findall(qn(tag))
                    self.assertEqual(len(found), 1, tag)
                    self.assertEqual(found[0].get(qn(attr)), value, tag)
                grid = tbl._tbl.tblGrid.findall(qn("w:gridCol"))
                self.assertEqual([int(g.get(qn("w:w"))) for g in grid], widths)
                for row in tbl._tbl.tr_lst:
                    cells = [int(tc.width or 0) // 635 for tc in row.tc_lst]
                    merged = len(cells) == 1
                    self.assertEqual(cells, [sum(widths)] if merged else widths)

            key_out = os.path.join(tmp, "key.docx")
            generate_docx(md, key_out, folder="ipc_key")
            post_process_docx(key_out, "ipc_key")
            for tbl in Document(key_out).tables:
                self.assertIsNone(tbl._tbl.tblPr.find(qn("w:tblBorders")))

    def test_book_license_is_only_on_the_about_page(self):
        """With an About page the generator adds no notice of its own."""
        from scripts.generate_docx import aggregate_markdown

        about = "# About\n\nThis work is licensed under X."
        book = aggregate_markdown("Test", [], about_content=about)
        self.assertEqual(book.count("This work is licensed under"), 1)
        self.assertIn(license_notice.BYLINE, book)

    def test_license_appears_only_on_the_cover(self):
        """Without an About page the license is in the opening text only."""
        from docx import Document

        from scripts.generate_docx import aggregate_markdown, post_process_docx

        md = aggregate_markdown("Test", [("class_1/topic.md", "# One\nText")])
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "out.docx")
            generate_docx(md, out)
            post_process_docx(out, "bpc")
            doc = Document(out)

            body = "\n".join(p.text for p in doc.paragraphs)
            self.assertEqual(body.count("This work is licensed under"), 1)
            footers = "".join(p.text for s in doc.sections for p in s.footer.paragraphs)
            self.assertNotIn(license_notice.AUTHORS, footers)


if __name__ == "__main__":
    unittest.main()
