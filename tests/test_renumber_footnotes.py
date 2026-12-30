"""Tests for scripts/renumber_footnotes.py — per-file sequential footnote renumbering."""

import re
import shutil
import pytest
from pathlib import Path
from scripts.renumber_footnotes import renumber_footnotes_in_files

FIXTURE = Path(__file__).parent / "fixtures" / "footnotes_fixture.md"


def _is_def(text: str, m: re.Match) -> bool:  # type: ignore[type-arg]
    line_start = text.rfind("\n", 0, m.start()) + 1
    prefix = text[line_start : m.start()]
    return bool(re.match(r"^[\s*_]*$", prefix)) and text[m.end() : m.end() + 1] == ":"


def refs(text: str) -> list[str]:
    """Extract all footnote reference numbers in text order (excludes line-start definitions)."""
    return [
        m.group(1) for m in re.finditer(r"\[\^(\d+)\]", text) if not _is_def(text, m)
    ]


def defs(text: str) -> list[str]:
    """Extract all footnote definition numbers in order (line-start definitions only)."""
    return [m.group(1) for m in re.finditer(r"\[\^(\d+)\]", text) if _is_def(text, m)]


def assert_none_lost(source: str, result: str) -> None:
    """Renumbering must keep every reference and every definition of the source."""
    assert len(refs(result)) == len(refs(source)), "a reference was lost or added"
    assert len(defs(result)) == len(defs(source)), "a definition was lost or added"


@pytest.fixture
def fixture_copy(tmp_path: Path) -> Path:
    dest = tmp_path / "test.md"
    shutil.copy(FIXTURE, dest)
    return dest


class TestPerFileRenumbering:
    def test_out_of_order_references_renumbered_sequentially(
        self, fixture_copy: Path
    ) -> None:
        """[^5], [^2], [^8] in text → should become [^1], [^2], [^3] in appearance order."""
        renumber_footnotes_in_files([str(fixture_copy)], [])
        result = fixture_copy.read_text()
        assert_none_lost(FIXTURE.read_text(), result)
        result_refs = refs(result)
        assert result_refs == [str(i) for i in range(1, len(result_refs) + 1)], (
            f"References not sequential: {result_refs}"
        )

    def test_definitions_match_their_references(self, fixture_copy: Path) -> None:
        """Each definition number must appear as a reference number."""
        renumber_footnotes_in_files([str(fixture_copy)], [])
        result = fixture_copy.read_text()
        assert_none_lost(FIXTURE.read_text(), result)
        result_refs = set(refs(result))
        result_defs = set(defs(result))
        assert result_defs == result_refs, (
            f"Def numbers {result_defs} don't match ref numbers {result_refs}"
        )

    def test_duplicate_number_split_into_unique(self, fixture_copy: Path) -> None:
        """Two [^41] references must become two distinct sequential numbers."""
        renumber_footnotes_in_files([str(fixture_copy)], [])
        result = fixture_copy.read_text()
        assert_none_lost(FIXTURE.read_text(), result)
        result_refs = refs(result)
        assert len(result_refs) == len(set(result_refs)), (
            f"Duplicate ref numbers remain: {result_refs}"
        )
        result_defs = defs(result)
        assert len(result_defs) == len(set(result_defs)), (
            f"Duplicate def numbers remain: {result_defs}"
        )

    def test_already_correct_file_not_written(self, tmp_path: Path) -> None:
        """A file with [^1], [^2], [^3] in order must not be rewritten."""
        content = "Word[^1] and word[^2] and word[^3].\n\n[^1]: First.\n[^2]: Second.\n[^3]: Third.\n"
        f = tmp_path / "correct.md"
        f.write_text(content)
        mtime_before = f.stat().st_mtime
        renumber_footnotes_in_files([str(f)], [])
        assert f.stat().st_mtime == mtime_before, (
            "Correct file was rewritten unnecessarily"
        )

    def test_global_counter_continues_across_files(self, tmp_path: Path) -> None:
        """Second file's [^1] must become [^2] — counter is global across the folder."""
        (tmp_path / "a.md").write_text("Word[^1].\n\n[^1]: Note A.\n")
        (tmp_path / "b.md").write_text("Word[^1].\n\n[^1]: Note B.\n")
        files = [str(tmp_path / "a.md"), str(tmp_path / "b.md")]
        renumber_footnotes_in_files(files, [])
        assert refs((tmp_path / "a.md").read_text()) == ["1"]
        assert refs((tmp_path / "b.md").read_text()) == ["2"]
        assert defs((tmp_path / "b.md").read_text()) == ["2"]

    def test_footnote_in_table_cell_renumbered(self, fixture_copy: Path) -> None:
        """Footnotes inside table cells (e.g. group[^41]) must be renumbered."""
        renumber_footnotes_in_files([str(fixture_copy)], [])
        result = fixture_copy.read_text()
        assert_none_lost(FIXTURE.read_text(), result)
        all_refs = refs(result)
        assert len(all_refs) == len(set(all_refs)), (
            "Duplicate ref numbers remain after renumbering"
        )

    def test_bold_definition_recognized(self, tmp_path: Path) -> None:
        """**[^N]: text** — definition wrapped in bold must be treated as a definition."""
        content = "There are 400 nouns[^12].\n\n**[^12]: This statistic is relevant for 2023.**\n"
        f = tmp_path / "bold_def.md"
        f.write_text(content)
        renumber_footnotes_in_files([str(f)], [])
        result = f.read_text()
        result_refs = refs(result)
        result_defs = defs(result)
        assert len(result_refs) == 1, f"Expected 1 ref, got {result_refs}"
        assert len(result_defs) == 1, f"Expected 1 def, got {result_defs}"
        assert result_refs == result_defs, "Ref and def numbers must match"

    def test_inline_colon_ref_counted_as_reference(self, tmp_path: Path) -> None:
        """[^N]: inline (colon is part of sentence) must be counted as a reference, not a definition."""
        content = "See rule[^41]: as stated. Also group[^41].\n\n[^41]: First def.\n[^41]: Second def.\n"
        f = tmp_path / "inline.md"
        f.write_text(content)
        renumber_footnotes_in_files([str(f)], [])
        result = f.read_text()
        assert_none_lost(content, result)
        result_refs = refs(result)
        result_defs = defs(result)
        assert len(set(result_refs)) == len(result_refs), (
            f"Duplicate refs remain: {result_refs}"
        )
        assert len(set(result_defs)) == len(result_defs), (
            f"Duplicate defs remain: {result_defs}"
        )
        assert set(result_refs) == set(result_defs), "Refs and defs don't match"
