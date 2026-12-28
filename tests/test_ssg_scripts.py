import unittest
import shutil
import tempfile
import yaml  # pyrefly: ignore [untyped-import]
from pathlib import Path
from scripts.generate_indexes import main as generate_indexes
from tools.paths import SSGPaths


class TestSSGScripts(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory for the test
        self.test_dir = Path(tempfile.mkdtemp())
        self.docs_dir = self.test_dir / "docs"
        self.docs_dir.mkdir()

        # Create subdirectories and dummy markdown files
        self.bpc_dir = self.docs_dir / "bpc"
        self.bpc_dir.mkdir()
        self.class1_dir = self.bpc_dir / "class_1"
        self.class1_dir.mkdir()
        (self.class1_dir / "1_intro.md").write_text("# Intro\n")
        (self.class1_dir / "2_lesson.md").write_text("# Lesson\n")
        (self.class1_dir / "index.md").write_text("# Class 1 Index\n")

        self.class2_dir = self.bpc_dir / "class_2"
        self.class2_dir.mkdir()
        (self.class2_dir / "1_verbs.md").write_text("# Verbs\n")

        # Mock mkdocs.yaml
        self.mkdocs_yaml = self.test_dir / "mkdocs.yaml"
        config = {
            "nav": [
                {
                    "Beginner Course (BPC)": [
                        "bpc/class_1/index.md",
                        "bpc/class_1/1_intro.md",
                        "bpc/class_1/2_lesson.md",
                    ]
                }
            ]
        }
        with open(self.mkdocs_yaml, "w") as f:
            yaml.dump(config, f)

        self.paths = SSGPaths(self.test_dir)

    def tearDown(self):
        # Clean up the temporary directory
        shutil.rmtree(self.test_dir)

    def test_generate_indexes(self):
        # Run the generation script
        generate_indexes(self.paths)

        # The section index lists the lessons of each class
        section = (self.bpc_dir / "index.md").read_text()
        self.assertIn("- [Intro](class_1/1_intro.md)", section)
        self.assertIn("- [Verbs](class_2/1_verbs.md)", section)

        # Class 1 has a hand-written index; later class indexes are generated
        self.assertEqual(
            (self.class1_dir / "index.md").read_text(), "# Class 1 Index\n"
        )
        self.assertIn(
            "- [Verbs](1_verbs.md)", (self.class2_dir / "index.md").read_text()
        )


if __name__ == "__main__":
    unittest.main()
