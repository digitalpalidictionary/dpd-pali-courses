"""Tests for checking one PDF against a Markdown folder in scripts/verify_pdf_content.py."""

import sys
from pathlib import Path

import pytest

from scripts import verify_pdf_content

PDF_TEXT = "paragraph sentence vocabulary"


def run_main(md: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(verify_pdf_content, "extract_text", lambda _path: PDF_TEXT)
    monkeypatch.setattr(sys, "argv", ["verify", "--pdf", "x.pdf", "--md", str(md)])
    verify_pdf_content.main()


def write_folder(tmp_path: Path, nested: str) -> Path:
    (tmp_path / "one.md").write_text("paragraph sentence\n", encoding="utf-8")
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "two.md").write_text(nested, encoding="utf-8")
    return tmp_path


def test_folder_with_all_words_passes(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    run_main(write_folder(tmp_path, "vocabulary\n"), monkeypatch)


def test_folder_with_missing_word_exits_1_and_names_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    with pytest.raises(SystemExit) as exc:
        run_main(write_folder(tmp_path, "vocabulary xylophon\n"), monkeypatch)
    assert exc.value.code == 1
    assert "xylophon" in capsys.readouterr().out


def test_scattered_letters_do_not_count_as_a_word(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setitem(globals(), "PDF_TEXT", PDF_TEXT + " x... y... l... p... o...")
    with pytest.raises(SystemExit):
        run_main(write_folder(tmp_path, "vocabulary xylophon\n"), monkeypatch)


def test_words_in_link_urls_are_not_required(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    link = "[sentence](https://example.org/zzqqxxkk) vocabulary\n"
    run_main(write_folder(tmp_path, link), monkeypatch)
