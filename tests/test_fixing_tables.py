"""Tests for scripts/fixing_tables.py — table normalization and bold footnote stripping."""


# --- Cell padding normalization ---


class TestNormalizeCellPadding:
    def test_excessive_padding_stripped(self):
        from scripts.fixing_tables import normalize_cell_padding

        line = "|     singular     |     plural  |"
        assert normalize_cell_padding(line) == "| singular | plural |"

    def test_single_space_unchanged(self):
        from scripts.fixing_tables import normalize_cell_padding

        line = "| singular | plural |"
        assert normalize_cell_padding(line) == "| singular | plural |"

    def test_preserves_br_tags(self):
        from scripts.fixing_tables import normalize_cell_padding

        line = "|  amhi<br>asmi  |  I am  |"
        assert normalize_cell_padding(line) == "| amhi<br>asmi | I am |"

    def test_preserves_inline_bold(self):
        from scripts.fixing_tables import normalize_cell_padding

        line = "|  pac**i**  |  he cooked  |"
        assert normalize_cell_padding(line) == "| pac**i** | he cooked |"

    def test_empty_cells_stay_empty(self):
        from scripts.fixing_tables import normalize_cell_padding

        line = "|  |  |  |"
        assert normalize_cell_padding(line) == "| | | |"

    def test_non_table_line_unchanged(self):
        from scripts.fixing_tables import normalize_cell_padding

        line = "This is a normal paragraph."
        assert normalize_cell_padding(line) == "This is a normal paragraph."


# --- Separator row normalization ---


class TestNormalizeSeparator:
    def test_long_dashes_normalized(self):
        from scripts.fixing_tables import normalize_separator_row

        line = "|-----|---------|------|"
        assert normalize_separator_row(line) == "| --- | --- | --- |"

    def test_already_normalized(self):
        from scripts.fixing_tables import normalize_separator_row

        line = "| --- | --- | --- |"
        assert normalize_separator_row(line) == "| --- | --- | --- |"

    def test_alignment_markers_preserved(self):
        from scripts.fixing_tables import normalize_separator_row

        line = "|:-----|--------:|:------:|"
        assert normalize_separator_row(line) == "| :--- | ---: | :---: |"

    def test_non_separator_unchanged(self):
        from scripts.fixing_tables import normalize_separator_row

        line = "| data | more data |"
        assert normalize_separator_row(line) == "| data | more data |"


# --- Bold footnote definition stripping ---


class TestStripBoldFootnotes:
    def test_fully_bold_footnote_stripped(self):
        from scripts.fixing_tables import strip_bold_footnote_defs

        line = "**[^12]: This statistic is relevant for the year 2023.**"
        assert (
            strip_bold_footnote_defs(line)
            == "[^12]: This statistic is relevant for the year 2023."
        )

    def test_partial_bold_preserved(self):
        from scripts.fixing_tables import strip_bold_footnote_defs

        line = "[^16]: text **n'atthi** more text"
        assert strip_bold_footnote_defs(line) == "[^16]: text **n'atthi** more text"

    def test_non_footnote_bold_unchanged(self):
        from scripts.fixing_tables import strip_bold_footnote_defs

        line = "**This is just bold text**"
        assert strip_bold_footnote_defs(line) == "**This is just bold text**"

    def test_normal_footnote_unchanged(self):
        from scripts.fixing_tables import strip_bold_footnote_defs

        line = "[^2]: h - aspirate sound"
        assert strip_bold_footnote_defs(line) == "[^2]: h - aspirate sound"


# --- Full file processing ---


class TestProcessFile:
    def test_all_fixes_applied(self, tmp_path):
        from scripts.fixing_tables import process_file

        md = tmp_path / "test.md"
        md.write_text(
            "|     singular     |     plural  |\n"
            "|-----|--------|\n"
            "| data | more |\n"
            "\n"
            "**[^12]: Bold footnote.**\n"
        )
        process_file(str(md))
        result = md.read_text()
        assert result == (
            "| singular | plural |\n"
            "| --- | --- |\n"
            "| data | more |\n"
            "\n"
            "[^12]: Bold footnote.\n"
        )

    def test_no_changes_returns_false(self, tmp_path):
        from scripts.fixing_tables import process_file

        md = tmp_path / "test.md"
        md.write_text("| a | b |\n| --- | --- |\n| c | d |\n")
        changed = process_file(str(md))
        assert changed is False

    def test_changes_returns_true(self, tmp_path):
        from scripts.fixing_tables import process_file

        md = tmp_path / "test.md"
        md.write_text("|-----|---------|\n")
        changed = process_file(str(md))
        assert changed is True
