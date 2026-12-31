"""Tests for kamma/audit/scripts/verify_rows.py, run as a command on small audit and source files."""

import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "kamma/audit/scripts/verify_rows.py"

HEAD = """| No. | Location | Current | Problem | Suggested | Conf. |
| --- | --- | --- | --- | --- | --- |
"""

KEY = """1. [MN2](https://s.dhamma.gift/mn/mn2/index.html)
   so ekam'antaṃ nisīdi

| Pāli | POS | Grammar | English | Type |
| --- | --- | --- | --- | --- |
| eka- | card | masc. | one[^72] | |
| antaṃ | noun | masc.acc.sg | side | |
"""

# lines 2, 3 to 4 and 5; a table program doubles the quotation marks in a cell
TABLE = """x\tpali\tmeaning
1\tparisuddhā\t"I will know the Venerables: ""(they are) pure""."
1\trājāno\t"kings
and rulers"
1\tbhikkhu\tmonk
"""


@pytest.fixture
def root(tmp_path: Path) -> Path:
    """A source root with two key pages of the same name and one table."""
    docs = tmp_path / "docs"
    for folder in ("ipc_key", "ipc_ex"):
        (docs / folder).mkdir(parents=True)
        (docs / folder / "27_class.md").write_text(KEY, encoding="utf-8")
    (docs / "words.tsv").write_text(TABLE, encoding="utf-8")
    return docs


def run(root: Path, *rows: str) -> tuple[int, list[str]]:
    """Exit code and output lines for an audit file; the first row is on line 3."""
    audit = root.parent / "class_27.md"
    text = HEAD + "".join(f"| {r} | problem | better | 8 |\n" for r in rows)
    audit.write_text(text, encoding="utf-8")
    done = subprocess.run(
        [sys.executable, str(SCRIPT), str(root), str(audit)],
        capture_output=True,
        text=True,
    )
    return done.returncode, done.stdout.splitlines()


def test_a_right_quote_passes_and_a_wrong_one_or_a_wrong_line_fails(root: Path) -> None:
    code, out = run(
        root,
        r"27-01 B | ipc_key/27_class.md:6 | `\| eka- \| card \| masc. \|`",
        r"27-02 B | ipc_key/27_class.md:6 | `\| eka- \| adj \| masc. \|`",
        r"27-03 B | ipc_key/27_class.md:1 | `\| antaṃ \| noun \|`",
    )
    assert code == 1
    assert [line.split(" [")[0] for line in out[:-1]] == [
        "class_27.md:4 NOT FOUND",
        "class_27.md:5 WRONG LINE",
    ]
    assert out[-1].startswith("OK 1  FAIL 2")


def test_a_row_without_a_source_file_fails(root: Path) -> None:
    code, out = run(root, r"27-01 B | ipc_key/72_class.md:6 | `\| eka- \|`")
    assert code == 1
    assert out[0] == "class_27.md:3 NO SOURCE [ipc_key/72_class.md:6]"


def test_a_file_without_rows_passes(root: Path) -> None:
    code, _ = run(root)
    assert code == 0


@pytest.mark.parametrize(
    ("place", "quote", "state"),
    [
        ("2", 'the Venerables: "(they are) pure".', None),
        ("2", 'the Venerables: "(they are) impure".', "NOT FOUND"),
        ("4", "kings and rulers", None),
        ("5", "monk", None),
        ("9", "monk", "WRONG LINE"),
    ],
)
def test_a_tsv_is_read_as_a_table(
    root: Path, place: str, quote: str, state: str | None
) -> None:
    code, out = run(root, f"words-01 D | words.tsv:{place} | `{quote}` (meaning)")
    assert code == int(state is not None)
    if state:
        assert out[0].startswith(f"class_27.md:3 {state} ")


@pytest.mark.parametrize(
    ("quote", "code"), [("one[^69]", 0), ("one[^n]", 0), ("side[^72]", 1)]
)
def test_the_number_of_a_footnote_mark_does_not_matter(
    root: Path, quote: str, code: int
) -> None:
    assert run(root, f"27-01 F | ipc_key/27_class.md:6 | `{quote}`")[0] == code


def test_two_rows_on_the_same_cell_are_listed_and_do_not_fail(root: Path) -> None:
    code, out = run(
        root,
        r"27-11 B | ipc_key/27_class.md:2, 6 | `ekam'antaṃ` / `eka- \| card \| masc.`",
        r"27-12 B | ipc_key/27_class.md:6 | `\| masc. \| one`",
    )
    assert code == 0
    assert out[0] == (
        "SAME CELL class_27.md:3 (27-11 B) and class_27.md:4 (27-12 B)"
        " [ipc_key/27_class.md:6]"
    )
    assert out[-1].endswith("pairs of rows on the same cell: 1)")


@pytest.mark.parametrize(
    "other",
    [
        r"ipc_key/27_class.md:6 | `\| card \|`",  # the next cell: they share a pipe
        r"ipc_ex/27_class.md:6 | `\| eka- \|`",  # a page of the same name
        r"ipc_key/27_class.md:7 | `\| antaṃ \|`",  # another line
    ],
)
def test_rows_on_different_cells_are_not_listed(root: Path, other: str) -> None:
    code, out = run(
        root,
        r"27-11 B | ipc_key/27_class.md:6 | `\| eka- \|`",
        f"27-12 B | {other}",
    )
    assert code == 0
    assert not any(line.startswith("SAME CELL") for line in out)


def test_rows_on_the_same_cell_of_a_table_are_not_listed(root: Path) -> None:
    code, out = run(
        root, "words-01 D | words.tsv:2 | `pure`", "words-02 D | words.tsv:2 | `pure`"
    )
    assert code == 0
    assert len(out) == 1


def test_audit_files_of_the_same_name_are_not_one_file(
    root: Path, tmp_path: Path
) -> None:
    files = [tmp_path / folder / "slice.md" for folder in ("a", "b")]
    for file in files:
        file.parent.mkdir()
        file.write_text(
            r"| D | ipc_key/27_class.md:6 | `\| eka- \|` | a | b | 9 |",
            encoding="utf-8",
        )
    result = subprocess.run(
        [sys.executable, str(SCRIPT), str(root), *map(str, files)],
        capture_output=True,
        text=True,
    )
    assert "pairs of rows on the same cell: 1)" in result.stdout
