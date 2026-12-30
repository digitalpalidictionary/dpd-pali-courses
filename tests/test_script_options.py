"""Quit, code fences, output paths and arguments of the shared content scripts."""

import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from scripts import grammar_check, rewrite_english, verify_pdf_content


def _two_files(tmp_path: Path) -> None:
    for name in ("a.md", "b.md"):
        (tmp_path / name).write_text("teh text\n", encoding="utf-8")


def test_grammar_quit_ends_the_folder_run(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    _two_files(tmp_path)
    match = SimpleNamespace(
        offset=0, error_length=3, replacements=["the"], rule_id="R", message="m"
    )
    keys: list[str] = []

    def quit_key() -> str:
        keys.append("q")
        return "q"

    tool = SimpleNamespace(check=lambda text: [match])
    monkeypatch.setattr(
        grammar_check.language_tool_python, "LanguageTool", lambda lang: tool
    )
    monkeypatch.setattr(grammar_check, "get_key", quit_key)
    monkeypatch.setattr(grammar_check, "load_exceptions", lambda: set())
    monkeypatch.setattr(sys, "argv", ["grammar_check.py", str(tmp_path)])
    grammar_check.main()
    assert keys == ["q"]


def test_rewrite_quit_ends_the_folder_run(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    _two_files(tmp_path)
    keys: list[str] = []

    def quit_key() -> str:
        keys.append("q")
        return "q"

    monkeypatch.setattr(rewrite_english, "OPENROUTER_API_KEY", "unused")
    monkeypatch.setattr(rewrite_english, "get_key", quit_key)
    monkeypatch.setattr(rewrite_english, "load_state", lambda: set())
    monkeypatch.setattr(sys, "argv", ["rewrite_english.py", str(tmp_path)])
    rewrite_english.main()
    assert keys == ["q"]


@pytest.mark.parametrize("module", [grammar_check, rewrite_english])
def test_tilde_fence_is_not_prose(module) -> None:
    """A backtick line inside a tilde block does not close it."""
    text = "~~~\ncode\n```\n\nmore code\n~~~\nprose\n"
    chunks = module.split_into_chunks_lossless(text)
    assert "".join(c["text"] for c in chunks) == text
    assert [c["text"] for c in chunks if c["type"] == "prose"] == ["prose\n"]


def test_dash_does_not_join_words() -> None:
    words = grammar_check.extract_pali_words("Nibbāna—teh and teh…ñāṇa")
    assert "Nibbāna" in words
    assert not [w for w in words if "teh" in w]


def test_report_never_overwrites_a_checked_file(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    _two_files(tmp_path)
    argv = ["grammar_check.py", "--report", str(tmp_path / "a.md"), str(tmp_path)]
    monkeypatch.setattr(sys, "argv", argv)
    with pytest.raises(SystemExit) as stop:
        grammar_check.main()
    assert stop.value.code == 1
    assert (tmp_path / "a.md").read_text(encoding="utf-8") == "teh text\n"


@pytest.mark.parametrize("option", ["--pdf", "--md"])
def test_pdf_and_md_go_together(monkeypatch: pytest.MonkeyPatch, option: str) -> None:
    monkeypatch.setattr(sys, "argv", ["verify_pdf_content.py", option, "x"])
    with pytest.raises(SystemExit) as stop:
        verify_pdf_content.main()
    assert stop.value.code == 2


def test_batch_mode_reads_sources_from_docs_dir(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    docs, pdfs = tmp_path / "other_docs", tmp_path / "pdfs"
    (docs / "bpc" / "unit").mkdir(parents=True)
    (docs / "bpc" / "unit" / "a.md").write_text("text\n", encoding="utf-8")
    pdfs.mkdir()
    (pdfs / "bpc.pdf").touch()
    seen: list[str] = []
    monkeypatch.setattr(
        verify_pdf_content,
        "verify_content",
        lambda pdf, files: seen.extend(files) or [],
    )
    monkeypatch.setattr(verify_pdf_content, "find_clipped_text", lambda pdf: [])
    argv = ["x", "--pdf_dir", str(pdfs), "--docs_dir", str(docs)]
    monkeypatch.setattr(sys, "argv", argv)
    verify_pdf_content.main()
    assert seen == [str(docs / "bpc" / "unit" / "a.md")]
