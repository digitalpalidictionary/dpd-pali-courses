"""Tests for scripts/fix_heading_hierarchy.py — bold-to-heading and heading level normalization."""


class TestBoldToHeading:
    def test_bold_first_line_becomes_heading(self, tmp_path):
        from scripts.fix_heading_hierarchy import process_file

        md = tmp_path / "test.md"
        md.write_text("**Present Tense Verbs**\n\nSome content here.\n")
        process_file(str(md))
        assert md.read_text() == "# Present Tense Verbs\n\nSome content here.\n"

    def test_bold_with_colon(self, tmp_path):
        from scripts.fix_heading_hierarchy import process_file

        md = tmp_path / "test.md"
        md.write_text("**Please construct and deconstruct:**\n\n| a | b |\n")
        process_file(str(md))
        assert md.read_text() == "# Please construct and deconstruct:\n\n| a | b |\n"

    def test_heading_first_line_unchanged(self, tmp_path):
        from scripts.fix_heading_hierarchy import process_file

        md = tmp_path / "test.md"
        md.write_text("# Already a heading\n\nContent.\n")
        changed = process_file(str(md))
        assert changed is False
        assert md.read_text() == "# Already a heading\n\nContent.\n"


class TestSkipFrontmatter:
    def test_frontmatter_skipped(self, tmp_path):
        from scripts.fix_heading_hierarchy import process_file

        md = tmp_path / "test.md"
        md.write_text("---\ntitle: Test\n---\n**Bold Title**\n\nContent.\n")
        process_file(str(md))
        assert md.read_text() == "---\ntitle: Test\n---\n# Bold Title\n\nContent.\n"


class TestHeadingLevelNormalization:
    def test_skipped_level_fixed(self, tmp_path):
        from scripts.fix_heading_hierarchy import process_file

        md = tmp_path / "test.md"
        md.write_text("# Top\n\n### Skipped to h3\n\nContent.\n")
        process_file(str(md))
        assert md.read_text() == "# Top\n\n## Skipped to h3\n\nContent.\n"

    def test_no_skip_unchanged(self, tmp_path):
        from scripts.fix_heading_hierarchy import process_file

        md = tmp_path / "test.md"
        md.write_text("# Top\n\n## Sub\n\n### Sub-sub\n")
        changed = process_file(str(md))
        assert changed is False

    def test_multiple_skips_fixed(self, tmp_path):
        from scripts.fix_heading_hierarchy import process_file

        md = tmp_path / "test.md"
        md.write_text("# Top\n\n#### Deep skip\n\nContent.\n")
        process_file(str(md))
        assert md.read_text() == "# Top\n\n## Deep skip\n\nContent.\n"


class TestPlainTextFirstLine:
    def test_plain_text_skipped(self, tmp_path):
        from scripts.fix_heading_hierarchy import process_file

        md = tmp_path / "test.md"
        original = "Just some plain text.\n\nMore content.\n"
        md.write_text(original)
        changed = process_file(str(md))
        assert changed is False
        assert md.read_text() == original


class TestNoChanges:
    def test_returns_false_when_unchanged(self, tmp_path):
        from scripts.fix_heading_hierarchy import process_file

        md = tmp_path / "test.md"
        md.write_text("# Heading\n\n## Sub\n\nContent.\n")
        assert process_file(str(md)) is False

    def test_returns_true_when_changed(self, tmp_path):
        from scripts.fix_heading_hierarchy import process_file

        md = tmp_path / "test.md"
        md.write_text("**Bold Title**\n\nContent.\n")
        assert process_file(str(md)) is True
