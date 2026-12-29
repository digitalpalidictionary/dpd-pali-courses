"""Tests for scripts/npc3_check.py: folding, lookup normalisation, flags, assembly and page order."""

from pathlib import Path

from scripts.npc3_check import (
    Row,
    assemble_text,
    build_rows,
    finished_rows,
    fold_ascii,
    keep_item_numbers,
    normalise_lookup,
    ocr_flags,
    unknown_flags,
)


def test_fold_ascii_removes_diacritics_and_hook() -> None:
    assert fold_ascii("Saŋ, santaŋ") == "san, santan"
    assert fold_ascii("Ānanda, ṭhāna, ñāṇa") == "ananda, thana, nana"
    assert fold_ascii("MAHĀRĀJĀ") == "maharaja"


def test_lookup_normalisation_matches_key_and_probe() -> None:
    printed = normalise_lookup("Saŋ")
    dpd_key = normalise_lookup("saṃ")
    assert printed == dpd_key == "saṃ"
    assert normalise_lookup("SANTĀNAŊ") == normalise_lookup("santānaṃ")


def test_unknown_flags_flags_only_the_invented_word() -> None:
    text = "Nom. Saŋ, santaŋ santaŋx"
    flags = unknown_flags(text, "p012", {"san", "santa", "nom"}, {"saṃ", "santaṃ"})
    assert [flag.word for flag in flags] == ["santaŋx"]
    assert flags[0].kind == "unknown"
    assert "santaŋ" in flags[0].context


def test_ocr_flags_near_miss_is_flagged_with_ocr_word() -> None:
    flags, ratio = ocr_flags("The antithethics here", "The antithetics here", "f07")
    assert [flag.word for flag in flags] == ["antithethics"]
    assert flags[0].kind == "ocr"
    assert flags[0].context.startswith("ocr: antithetics | ")
    assert ratio < 1.0


def test_ocr_flags_ignores_low_similarity_garbage() -> None:
    flags, _ = ocr_flags("the Sānaŋ here", "the Xqz here", "p003")
    assert flags == []


def test_ocr_flags_ignores_one_sided_ocr_word() -> None:
    flags, _ = ocr_flags("the quick fox", "the quick brown fox", "p001")
    assert flags == []


def test_assemble_text_keeps_row_order_and_markers(tmp_path: Path) -> None:
    rows = [
        Row("p002", 8, 10, 2, "temp/npc3/img/leaf008.jpg"),
        Row("p001", 7, 9, 1, "temp/npc3/img/leaf007.jpg"),
        Row("f01", 1, 3, None, "temp/npc3/img/leaf001.jpg"),
    ]
    for name, text in [
        ("p001", "first page"),
        ("p002", "second page"),
        ("f01", "front"),
    ]:
        (tmp_path / f"{name}.md").write_text(text + "\n", encoding="utf-8")
    text, missing = assemble_text(rows, tmp_path)
    assert missing == []
    assert text == "[p. 2]\n\nsecond page\n\n[p. 1]\n\nfirst page\n\n[f. 1]\n\nfront\n"


def test_build_rows_places_pdf_only_pages_in_book_order() -> None:
    pairs = {1: (3, 0.9), 2: (4, 0.9)}
    numbers = {1: 1, 2: 2}
    rows, warnings = build_rows(pairs, numbers, pdf_pages=4)
    assert [(row.file, row.leaf, row.pdf_page, row.printed_page) for row in rows] == [
        ("f01", None, 1, None),
        ("f02", None, 2, None),
        ("p001", 1, 3, 1),
        ("p002", 2, 4, 2),
    ]
    assert rows[0].image == "temp/npc3/pdf/pdf001.png"
    assert all(row.file != "p284" for row in rows)
    assert warnings == []


def test_build_rows_flags_an_unexpected_pdf_only_page() -> None:
    pairs = {1: (3, 0.9), 2: (5, 0.9)}
    numbers = {1: 1, 2: 2}
    rows, warnings = build_rows(pairs, numbers, pdf_pages=5)
    assert [row.file for row in rows] == ["f01", "f02", "p001", "x004", "p002"]
    assert any("unexpected PDF-only page 4" in warning for warning in warnings)


def test_item_numbers_survive_markdown_rendering() -> None:
    import markdown  # pyrefly: ignore [untyped-import]

    rendered = markdown.markdown(
        keep_item_numbers("4. a\n\n6. b"), extensions=["tables"]
    )
    assert "<ol" not in rendered
    assert "4. a" in rendered and "6. b" in rendered


def test_finished_rows_drops_missing_and_empty_page_files(tmp_path: Path) -> None:
    rows = [
        Row("p001", 7, 9, 1, "a.jpg"),
        Row("p002", 8, 10, 2, "b.jpg"),
        Row("p003", 9, 11, 3, "c.jpg"),
    ]
    (tmp_path / "p001.md").write_text("text\n", encoding="utf-8")
    (tmp_path / "p002.md").write_text("", encoding="utf-8")
    assert [row.file for row in finished_rows(rows, tmp_path)] == ["p001"]
