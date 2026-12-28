import pytest
from scripts.generate_pdfs import deduplicate_vocab_table as dedup_pdf
from scripts.generate_docx import deduplicate_vocab_table as dedup_docx


@pytest.mark.parametrize("dedup", [dedup_pdf, dedup_docx])
def test_deduplicate_vocab_table_basic(dedup):
    content = (
        "| Pāḷi | Meaning |\n"
        "| --- | --- |\n"
        "| word1 | meaning1 |\n"
        "| word2 | meaning2 |\n"
    )
    seen_words = {"word1"}
    expected = "| Pāḷi | Meaning |\n| --- | --- |\n| word2 | meaning2 |\n"
    assert dedup(content, seen_words) == expected
    assert "word2" in seen_words


@pytest.mark.parametrize("dedup", [dedup_pdf, dedup_docx])
def test_deduplicate_vocab_table_multiple(dedup):
    content1 = "# Class 2\n\n| Pāḷi | Meaning |\n| --- | --- |\n| word1 | meaning1 |\n"
    content2 = (
        "# Class 3\n\n"
        "| Pāḷi | Meaning |\n"
        "| --- | --- |\n"
        "| word1 | meaning1 |\n"
        "| word2 | meaning2 |\n"
    )
    seen_words = set()

    result1 = dedup(content1, seen_words)
    assert "word1" in result1
    assert seen_words == {"word1"}

    result2 = dedup(content2, seen_words)
    assert "word1" not in result2
    assert "word2" in result2
    assert seen_words == {"word1", "word2"}


@pytest.mark.parametrize("dedup", [dedup_pdf, dedup_docx])
def test_deduplicate_vocab_table_edge_cases(dedup):
    # Empty content
    assert dedup("", set()) == ""

    # Header-only table
    content = "| Pāḷi | Meaning |\n| --- | --- |\n"
    assert dedup(content, set()) == content

    # Pipe-escaped word in col 1
    content = "| Pāḷi | Meaning |\n| --- | --- |\n| word\\|1 | meaning1 |\n"
    seen_words = set()
    result = dedup(content, seen_words)
    assert result == content
    assert "word|1" in seen_words  # Unescaped in set
