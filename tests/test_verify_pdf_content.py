"""Tests for checking one PDF against a Markdown folder in scripts/verify_pdf_content.py."""

import sys
from pathlib import Path

import pytest

from scripts import verify_pdf_content

PDF_TEXT = "paragraph sentence vocabulary"


def run_main(md: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(verify_pdf_content, "extract_text", lambda _path: PDF_TEXT)
    monkeypatch.setattr(verify_pdf_content, "find_clipped_text", lambda _path: [])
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


def write_pdf(path: Path, x: int) -> Path:
    """Write a one-page PDF, 200 points wide, with one word starting at `x`."""
    stream = f"BT /F1 12 Tf {x} 100 Td (vocabulary) Tj ET"
    path.write_bytes(
        (
            "%PDF-1.4\n"
            "1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n"
            "2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj\n"
            "3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 200 200]"
            "/Resources<</Font<</F1 5 0 R>>>>/Contents 4 0 R>>endobj\n"
            f"4 0 obj<</Length {len(stream)}>>stream\n{stream}\nendstream endobj\n"
            "5 0 obj<</Type/Font/Subtype/Type1/BaseFont/Helvetica>>endobj\n"
            "trailer<</Root 1 0 R>>\n%%EOF\n"
        ).encode("latin-1")
    )
    return path


def test_text_inside_the_page_is_not_reported(tmp_path: Path) -> None:
    pdf = write_pdf(tmp_path / "inside.pdf", 10)
    assert verify_pdf_content.find_clipped_text(str(pdf)) == []


def test_text_beyond_the_page_edge_is_reported(tmp_path: Path) -> None:
    pdf = write_pdf(tmp_path / "over.pdf", 180)
    report = verify_pdf_content.find_clipped_text(str(pdf))
    assert len(report) == 1
    assert report[0].startswith("page 1: ")
