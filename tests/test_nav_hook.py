"""Tests for the course value that tools/nav_hook.py pre-fills in the feedback form link."""

import re
import unittest
from types import SimpleNamespace
from urllib.parse import parse_qs, urlsplit

from tools.nav_hook import on_post_page

COURSE = "entry.957833742"
PAGE = "entry.390426412"


def feedback_query(src_path: str) -> dict[str, list[str]]:
    page = SimpleNamespace(
        previous_page=None,
        next_page=None,
        url=src_path.removesuffix(".md") + "/",
        file=SimpleNamespace(src_path=src_path),
    )
    html = on_post_page("<body></body>", page, None)
    link = re.search(r'<div class="feedback"><a href="([^"]+)"', html)
    assert link
    return parse_qs(urlsplit(link.group(1)).query)


class TestFeedbackLink(unittest.TestCase):
    def test_course_pages_name_their_course(self):
        for src_path, course in (
            ("bpc_ex/1_class.md", "Beginner Pāḷi Course (BPC)"),
            ("ipc/class_16/index.md", "Intermediate Pāḷi Course (IPC)"),
        ):
            query = feedback_query(src_path)
            self.assertEqual(query[COURSE], [course], src_path)
            self.assertEqual(query[PAGE], [src_path.removesuffix(".md")])

    def test_other_pages_have_no_course_value(self):
        for src_path in ("index.md", "anki/index.md", "generated/abbreviations.md"):
            query = feedback_query(src_path)
            self.assertNotIn(COURSE, query, src_path)
            self.assertEqual(query[PAGE], [src_path.removesuffix(".md")])


if __name__ == "__main__":
    unittest.main()
