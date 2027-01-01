import tempfile
import unittest
import unittest.mock
import os
from tests.workspace import workspace
from scripts.generate_pdfs import (
    get_markdown_files,
    build_html_document,
    remove_empty_thead,
    process_footnotes_for_pdf,
    equalize_table_columns,
)


class TestGeneratePDFs(unittest.TestCase):
    def test_get_markdown_files(self):
        # We expect a dictionary mapping folder names to a list of their md files
        with workspace():
            files_by_dir = get_markdown_files("docs")

        expected_dirs = ["bpc", "bpc_ex", "bpc_key", "ipc", "ipc_ex", "ipc_key"]
        for d in expected_dirs:
            self.assertIn(d, files_by_dir, f"Directory {d} not found in output")
            self.assertGreater(
                len(files_by_dir[d]), 0, f"No markdown files found for {d}"
            )

        # Verify specific file presence
        self.assertTrue(any("index.md" in f for f in files_by_dir["bpc"]))

    def test_build_html_document(self):
        files_data = [
            ("test_1.md", "# First Title\nContent 1"),
            ("test_2.md", "## Second Title\nContent 2"),
        ]

        html = build_html_document("Test Course", files_data)

        # Check for TOC
        self.assertIn('href="#first-title"', html.lower())
        self.assertIn('href="#second-title"', html.lower())

        # Check for content
        self.assertIn('id="first-title"', html.lower())
        self.assertIn('id="second-title"', html.lower())

        # Check for wrapper
        self.assertIn("<!doctype html>", html.lower())
        self.assertIn("Test Course", html)

    def test_generate_pdf_from_html(self):
        """generate_pdf writes a PDF that holds the text of the page."""
        from pdfminer.high_level import extract_text
        from scripts.generate_pdfs import generate_pdf

        html_content = "<html><body><h1>Hello World</h1></body></html>"
        with tempfile.TemporaryDirectory() as tmp:
            output_pdf = os.path.join(tmp, "test_output.pdf")
            generate_pdf(html_content, output_pdf, css_paths=[])
            self.assertTrue(os.path.exists(output_pdf), "no PDF was written")
            self.assertIn("Hello World", extract_text(output_pdf))

    def test_remove_empty_thead(self):
        # Empty thead should be removed
        html_with_empty = "<table><thead><tr><th></th><th> </th></tr></thead><tbody><tr><td>a</td><td>b</td></tr></tbody></table>"
        result = remove_empty_thead(html_with_empty)
        self.assertNotIn("<thead>", result)
        self.assertIn("<tbody>", result)
        self.assertIn("<td>a</td>", result)

        # Non-empty thead should be preserved
        html_with_header = "<table><thead><tr><th>Col1</th><th>Col2</th></tr></thead><tbody><tr><td>a</td><td>b</td></tr></tbody></table>"
        result = remove_empty_thead(html_with_header)
        self.assertIn("<thead>", result)
        self.assertIn("Col1", result)

    def test_footnote_html_structure(self):
        # Verify process_footnotes_for_pdf produces consistent CSS classes and bidirectional links
        html = """<div class="content">
            <p>Text<sup class="manual-fn-ref" data-fn="1">1</sup></p>
            <div class="manual-fn-def" data-fn="1"><p>Footnote text</p></div>
        </div>"""
        result = process_footnotes_for_pdf(html)
        self.assertIn("pdf-footnote", result)
        self.assertIn("pdf-footnote-label", result)
        # Original fn-def div should be removed after processing
        self.assertNotIn("manual-fn-def", result)
        # Forward link: sup should have id and <a href="#fn-1">
        self.assertIn('id="fnref-1"', result)
        self.assertIn('href="#fn-1"', result)
        # Back link: footnote span should have id and backref link
        self.assertIn('id="fn-1"', result)
        self.assertIn('href="#fnref-1"', result)
        self.assertIn("pdf-footnote-backref", result)
        self.assertIn("↩", result)

    def test_mark_standalone_images(self):
        # Paragraph with only an image gets the class (via process_footnotes_for_pdf)
        html = '<p><img src="photo.png" alt="photo"/></p>'
        result = process_footnotes_for_pdf(html)
        self.assertIn("standalone-image", result)

        # Paragraph with image AND text does not get the class
        html_inline = '<p>Some text <img src="arrow.png"/> more text</p>'
        result_inline = process_footnotes_for_pdf(html_inline)
        self.assertNotIn("standalone-image", result_inline)

    def test_footnote_gap_no_spurious_br(self):
        # repl_newlines runs before repl_def, so injected newlines from repl_def
        # must not create <br> tags between list items and headings.
        from scripts.generate_pdfs import pre_process_content

        md = "7. Be up-to-date.\n\n[^5]: A footnote.\n\n## Next section"
        result = pre_process_content(md)
        # The only <br> allowed is for actual extra blank lines in source, not from repl_def
        # Since source has exactly 2 newlines between each element, no <br> should appear
        self.assertNotIn("<br>", result.split("manual-fn-def")[0].split("7.")[-1])

    def test_pre_process_content_stacks_table_cells(self):
        """A spaced slash in a table row becomes a <br>, matching the web hook."""
        from scripts.generate_pdfs import pre_process_content

        result = pre_process_content("| a / b |\n")
        self.assertIn("a<br>b", result)

    def test_pre_process_content_generated_keeps_spaced_slash(self):
        """docs/generated/ pages opt out: a spaced slash there is plain text."""
        from scripts.generate_pdfs import pre_process_content

        result = pre_process_content("| (should / could) |\n", stack_cells=False)
        self.assertIn("should / could", result)

    def test_main_single_folder(self):
        """main() with a folder arg calls generate_pdf only for that folder."""
        from unittest.mock import patch

        with (
            workspace(),
            patch("sys.argv", ["generate_pdfs.py", "bpc"]),
            patch("scripts.generate_pdfs.generate_pdf") as mock_gen,
            patch("subprocess.run"),
        ):
            from scripts.generate_pdfs import main

            main()
        outputs = [call_args[0][1] for call_args in mock_gen.call_args_list]
        self.assertEqual(outputs, [os.path.join("pdf_exports", "bpc.pdf")])

    def test_main_html_only(self):
        """main() with --html-only writes debug HTML and does not call generate_pdf."""
        from unittest.mock import patch

        with (
            workspace(),
            patch("sys.argv", ["generate_pdfs.py", "bpc", "--html-only"]),
            patch("scripts.generate_pdfs.generate_pdf") as mock_gen,
            patch("subprocess.run"),
        ):
            from scripts.generate_pdfs import main

            main()
            debug_path = os.path.join("pdf_exports", "bpc_debug.html")
            self.assertTrue(
                os.path.exists(debug_path), f"Expected {debug_path} to be written"
            )
        mock_gen.assert_not_called()

    def test_topic_heading_shift(self):
        """Non-index file headings are shifted down 1 level; index file headings unchanged."""
        files_data = [
            ("docs/bpc/class_1/index.md", "# Class 1\nIntro text"),
            ("docs/bpc/class_1/topic.md", "# Topic Title\n## Section\n### Sub"),
        ]
        html = build_html_document("Test Course", files_data, folder_type="bpc")
        # index.md: h1 should remain h1
        self.assertIn('<h1 id="class-1">Class 1</h1>', html)
        # topic.md: h1 → h2, h2 → h3, h3 → h4
        self.assertIn("<h2", html)
        self.assertIn("<h3", html)
        self.assertIn("<h4", html)
        # topic.md: no h1 for "Topic Title"
        # (there may be other h1s from index, but topic title specifically should be h2)
        # topic.md heading must be shifted: id should appear under h2, not h1
        self.assertIn('<h2 id="topic-title">', html)
        self.assertNotIn('<h1 id="topic-title">', html)

        # ex/key folders: headings stay at h1 so classes appear as top-level bookmarks
        files_ex = [("docs/bpc_ex/1_class.md", "# Class 1 Exercises\n## Section")]
        html_ex = build_html_document("BPC Exercises", files_ex, folder_type="bpc_ex")
        self.assertIn('<h1 id="class-1-exercises">', html_ex)
        self.assertNotIn('<h2 id="class-1-exercises">', html_ex)

    def test_equalize_table_columns(self):
        """equalize_table_columns sets equal width on every cell based on column count."""
        html = "<table><tr><th>A</th><th>B</th><th>C</th><th>D</th></tr><tr><td>1</td><td>2</td><td>3</td><td>4</td></tr></table>"
        result = equalize_table_columns(html)
        # 4 columns → 25.0000% each
        self.assertEqual(result.count("width: 25.0000%"), 8)  # 4 th + 4 td

        html5 = (
            "<table><tr><th>A</th><th>B</th><th>C</th><th>D</th><th>E</th></tr></table>"
        )
        result5 = equalize_table_columns(html5)
        self.assertEqual(result5.count("width: 20.0000%"), 5)

        # bpc_ex build uses equalize_table_columns
        files = [
            (
                "docs/bpc_ex/1_class.md",
                "| A | B | C | D |\n|---|---|---|---|\n| 1 | 2 | 3 | 4 |",
            )
        ]
        html_doc = build_html_document("BPC Ex", files, folder_type="bpc_ex")
        self.assertIn("width: 25.0000%", html_doc)

        # bpc_key does NOT equalize
        files_key = [
            (
                "docs/bpc_key/1_class.md",
                "| A | B | C | D |\n|---|---|---|---|\n| 1 | 2 | 3 | 4 |",
            )
        ]
        html_key = build_html_document("BPC Key", files_key, folder_type="bpc_key")
        self.assertNotIn("width: 25.0000%", html_key)

    def test_pdf_copy_paste_pali_diacritics(self):
        """PDF text extraction must preserve Pāḷi diacritics and ligature chars (CMap/ToUnicode round-trip)."""
        import tempfile
        from weasyprint import HTML, CSS
        from weasyprint.text.fonts import FontConfiguration
        from pdfminer.high_level import extract_text

        # Ligature words: Inter's cl/fl/li/ll ligatures corrupt copy/paste without fix
        # Diacritic words: composed Pāḷi chars (ṭ, ṃ, ṅ, ḷ) corrupted by variable font CMap
        test_words = [
            "Class",
            "Skills",
            "develop",
            "finally",
            "Tipiṭaka",
            "saṅkhāra",
            "Pāḷi",
            "anāgāriyaṃ",
        ]
        html = (
            "<!doctype html><html><body>"
            + "".join(f"<p>{w}</p>" for w in test_words)
            + "</body></html>"
        )
        # Must match production: dpd-pdf-fonts.css first, shared FontConfiguration
        css_paths = [
            "identity/dpd-pdf-fonts.css",
            "identity/dpd-variables.css",
            "identity/dpd.css",
            "identity/extra.css",
        ]
        font_config = FontConfiguration()
        css_objs = [
            CSS(filename=p, font_config=font_config)
            for p in css_paths
            if os.path.exists(p)
        ]

        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
            tmp_path = tmp.name

        try:
            HTML(string=html, base_url=os.path.abspath(".")).write_pdf(
                tmp_path, stylesheets=css_objs, font_config=font_config
            )
            extracted = extract_text(tmp_path)
            for word in test_words:
                self.assertIn(
                    word, extracted, f"Word '{word}' corrupted in PDF copy/paste"
                )
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)

    def test_vocab_pdf_keeps_wide_table_inside_the_page(self):
        """Long words in all seven columns must not push a column into the margin."""
        from pdfminer.high_level import extract_pages
        from scripts.generate_pdfs import generate_reference_pdfs
        from scripts.verify_pdf_content import iter_chars

        # Long words from docs/generated/vocab.
        cells = [
            "samaṇabrāhmaṇakapaṇaddhikavanibbakayācakā",
            "sandhi",
            "questions-and-answers;",
            "(distinguish)",
            "saṃvara + saṃvuta",
            "karoti",
            "10",
        ]
        table = (
            "| Pāḷi | POS | Meaning | Root | Construction | Pattern | cl. |\n"
            "| --- | --- | --- | --- | --- | --- | --- |\n"
            f"| {' | '.join(cells)} |\n"
        )
        css_paths = [
            "identity/dpd-pdf-fonts.css",
            "identity/dpd-variables.css",
            "identity/dpd.css",
            "identity/extra.css",
        ]
        with tempfile.TemporaryDirectory() as tmp:
            vocab_dir = os.path.join(tmp, "generated", "vocab")
            os.makedirs(vocab_dir)
            path = os.path.join(vocab_dir, "class-02.md")
            with open(path, "w", encoding="utf-8") as f:
                f.write(table)
            generate_reference_pdfs(tmp, tmp, css_paths, target="vocab")
            page = next(iter(extract_pages(os.path.join(tmp, "vocab.pdf"))))

        right_margin = 10 * 72 / 25.4  # @page margin-right in extra.css
        text_end = max(c.x1 for c in iter_chars(page) if not c.get_text().isspace())
        self.assertLessEqual(text_end, page.width - right_margin + 1)

    def test_missing_font_file_stops_with_its_name(self):
        """A font named in the CSS but absent on disk stops the run, naming the file."""
        from scripts.generate_pdfs import check_font_files

        with tempfile.TemporaryDirectory() as tmp:
            css = os.path.join(tmp, "fonts.css")
            with open(css, "w", encoding="utf-8") as f:
                f.write('@font-face { src: url("fonts/Gone.ttf") format("truetype"); }')
            with self.assertRaises(SystemExit) as ctx:
                check_font_files(css)
        self.assertIn("Gone.ttf", str(ctx.exception.code))

    def test_pdf_page_footer_has_page_number_without_license(self):
        """The license is on the cover only; the page footer keeps the page number."""
        with open("identity/extra.css", encoding="utf-8") as f:
            css = f.read()
        footer = css.split("@bottom-center {", 1)[1].split("}", 1)[0]
        self.assertIn('content: "Page " counter(page);', footer)

    def test_pdf_book_license_is_only_on_the_about_page(self):
        """A book's cover has the byline only; other files keep the license there."""
        from html import unescape

        from scripts.generate_pdfs import build_html_document
        from tools import license_notice

        about = "# About\n\nThis work is licensed under X."
        book = build_html_document("Book", [], title_md_content=about)
        other = build_html_document("Exercises", [])
        for html in (book, other):
            self.assertEqual(html.count("This work is licensed under"), 1)
        self.assertIn(license_notice.BYLINE, unescape(book))


if __name__ == "__main__":
    unittest.main()
