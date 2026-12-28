"""Tests for the MkDocs markup hook's per-folder scope."""

import unittest
from types import SimpleNamespace

from tools.markup_hook import on_page_markdown, on_post_page


def page(src_path: str):
    return SimpleNamespace(file=SimpleNamespace(src_path=src_path))


class TestMarkupHookScope(unittest.TestCase):
    def test_course_page_stacks_cells(self):
        """A course page turns a spaced slash in a table row into <br>."""
        out = on_page_markdown("| a / b |\n", page("bpc/class_1/x.md"), None, None)
        self.assertEqual(out, "| a<br>b |\n")

    def test_generated_page_keeps_spaced_slash(self):
        """The exporter's abbreviations page uses ` / ` as plain text."""
        md = "| (should / could / may) |\n"
        self.assertEqual(
            on_page_markdown(md, page("generated/abbreviations.md"), None, None), md
        )

    def test_generated_page_still_marks_attributions(self):
        """Attribution marking is not folder-scoped."""
        out = on_page_markdown("— ref\n", page("generated/x.md"), None, None)
        self.assertIn("{: .align-right }", out)


class TestExerciseBodyClass(unittest.TestCase):
    HTML = '<html><body dir="ltr"><p>x</p></body></html>'

    def test_exercise_pages_get_folder_class(self):
        """Class pages and folder indexes carry the folder name on <body>."""
        for src, folder in (
            ("bpc_ex/1_class.md", "bpc_ex"),
            ("ipc_ex/index.md", "ipc_ex"),
        ):
            with self.subTest(src=src):
                self.assertEqual(
                    on_post_page(self.HTML, page(src), None),
                    f'<html><body class="{folder}" dir="ltr"><p>x</p></body></html>',
                )

    def test_other_pages_unchanged(self):
        """Lessons, keys and top-level pages keep their HTML as is."""
        for src in (
            "bpc/class_1/x.md",
            "bpc_key/1_class.md",
            "ipc/index.md",
            "ipc_key/16_class.md",
            "index.md",
        ):
            with self.subTest(src=src):
                self.assertEqual(on_post_page(self.HTML, page(src), None), self.HTML)


if __name__ == "__main__":
    unittest.main()
