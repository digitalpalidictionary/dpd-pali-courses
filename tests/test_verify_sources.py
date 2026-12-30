"""Tests for the skip list of scripts/verify_sources.py."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.verify_sources import load_ignored, verify_source

PHRASE = "translation assignment"


class TestGlobalIgnoreList(unittest.TestCase):
    def reported(self, stored: object) -> list[str]:
        """Return the phrases asked about when `stored` is the skip list file."""
        phrases = [
            {"orig": text, "norm": text, "heading": "Class 2", "page": 1}
            for text in (PHRASE, "another missing phrase")
        ]
        asked: list[str] = []
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ignored.json"
            path.write_text(json.dumps(stored), encoding="utf-8")
            with (
                patch("scripts.verify_sources.os.path.exists", return_value=True),
                patch(
                    "scripts.verify_sources.extract_docx_phrases", return_value=phrases
                ),
                patch("scripts.verify_sources.extract_docx_full_text", return_value=""),
                patch("scripts.verify_sources.get_keystroke", return_value="ok") as key,
                patch("scripts.verify_sources.console.print") as out,
            ):
                ignored = load_ignored(str(path))
                verify_source(
                    "source.docx", "target.docx", "", ignored, str(path), False
                )
                for call in out.call_args_list:
                    line = str(call.args[0]) if call.args else ""
                    if "Phrase:" in line:
                        asked.append(line.split('"')[1])
                self.assertEqual(key.call_count, len(asked))
        return asked

    def test_global_phrases_are_not_reported(self):
        shapes = {
            "dict": {"global": [PHRASE]},
            "list": [PHRASE],
            "docx keys": {"Course.docx": [PHRASE]},
        }
        for shape, stored in shapes.items():
            with self.subTest(shape=shape):
                self.assertEqual(self.reported(stored), ["another missing phrase"])


if __name__ == "__main__":
    unittest.main()
