"""Tests for kamma/edits/scripts/decisions.py on small repos made in a temporary folder."""

import unicodedata
from pathlib import Path

import pytest

from kamma.edits.scripts.decisions import (
    CLASSES,
    DECISIONS,
    HANDOFF,
    IMPROVEMENTS,
    UNITS,
    check,
    find,
    find_stem,
    parse,
    status,
)

HEAD = "| Date | Place | Decision | Why / source |\n| --- | --- | --- | --- |\n"
CLEAN = [
    "| 2026-11-01 | all keys, `eva` | kept: `ind \\| emph` | DPD |",
    '| 2026-12-27 | ipc_key, `n\'atthi` | kept: `sandhi` | Owner: "keep it" |',
]


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def table(
    many: list[str], class_4: list[str] | None = None, last: str = "2026-12-27"
) -> str:
    return (
        f"# Audit decisions\n\nLast maintenance: {last}\n\n## Many classes\n\n{HEAD}"
        + "\n".join(many)
        + f"\n\n## Class 4\n\n{HEAD}"
        + "\n".join(class_4 or [])
        + "\n"
    )


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    write(tmp_path / DECISIONS, table(CLEAN))
    write(
        tmp_path / CLASSES / "class_04.md",
        "| 04-01 F | bpc_key/4_class.md:9 | `ta**m'e**naṃ` | x | y | 9 |\n",
    )
    return tmp_path


def test_clean_file_has_no_finding(repo: Path) -> None:
    assert check(repo) == []


@pytest.mark.parametrize(
    ("row", "expected"),
    [
        ("| 2026-12-01 | `x1` | kept: a | b |", None),
        ("| 2026-12-01 | `atta` | kept: a |", "3 columns, not 4"),
        ("| 2026-13-01 | `atta` | kept: a | b |", "wrong date `2026-13-01`"),
        ("| 20261201 | `atta` | kept: a | b |", "wrong date `20261201`"),
        ("| 2026-12-01 | `atta` | use a | b |", "does not start with kept"),
    ],
)
def test_check_reports_a_broken_row(repo: Path, row: str, expected: str | None) -> None:
    write(repo / DECISIONS, table([*CLEAN, row]))
    findings = check(repo)
    if expected is None:
        assert findings == []
    else:
        assert len(findings) == 1
        assert expected in findings[0]


def test_check_reports_two_decisions_on_one_word(repo: Path) -> None:
    """The class row differs in spelling and has a second word; only the shared word counts."""
    row = "| 2026-12-02 | bpc_key, `natthi`, `atthi` | changed: `verb` | DPD |"
    write(repo / DECISIONS, table(CLEAN, [row]))
    findings = check(repo)
    assert len(findings) == 1
    assert "two decisions on `natthi`" in findings[0]


@pytest.mark.parametrize(("why", "count"), [("DPD", 1), ("replaces 2026-11-02", 0)])
def test_check_compares_rows_of_one_class_that_name_their_own_class(
    repo: Path, why: str, count: int
) -> None:
    rows = [
        "| 2026-11-02 | bpc_key class 4, `idaṃ` | kept: `pron` | DPD |",
        f"| 2026-12-02 | bpc_key class 4, `idaṃ` | refused: `pron` | {why} |",
    ]
    write(repo / DECISIONS, table(CLEAN, rows))
    assert len(check(repo)) == count


def test_check_does_not_take_class_40_for_class_4(repo: Path) -> None:
    many = [*CLEAN, "| 2026-12-27 | `idaṃ` | kept: `pron` | as class 40 |"]
    row = "| 2026-12-02 | `idaṃ` | changed: `adj` | DPD |"
    write(repo / DECISIONS, table(many, [row]))
    assert len(check(repo)) == 1


def test_check_reports_a_wrong_maintenance_date(repo: Path) -> None:
    write(repo / DECISIONS, table(CLEAN, last="2026-13-40"))
    assert ["Last maintenance" in f for f in check(repo)] == [True]


@pytest.mark.parametrize("why", ["replaces 2026-12-27", "see Many classes"])
def test_check_accepts_two_decisions_that_name_each_other(repo: Path, why: str) -> None:
    row = f"| 2026-12-02 | bpc_key, `natthi` | changed: `verb` | {why} |"
    write(repo / DECISIONS, table(CLEAN, [row]))
    assert check(repo) == []


@pytest.mark.parametrize(("word", "stale"), [("tamenaṃ", False), ("taṃ", True)])
def test_check_reports_a_note_whose_audit_row_is_gone(
    repo: Path, word: str, stale: bool
) -> None:
    row = f"| 2026-12-02 | `{word}` | kept: a (open audit row until applied) | b |"
    write(repo / DECISIONS, table(CLEAN, [row]))
    findings = check(repo)
    assert len(findings) == int(stale)
    assert all("no open row has" in f for f in findings)


OPEN = "kept: a (open audit row until applied)"


def section(name: str, row: str) -> str:
    return f"\n## {name}\n\n{HEAD}{row}\n"


def unit_repo(tmp_path: Path, extra: str) -> Path:
    write(tmp_path / DECISIONS, table(CLEAN) + extra)
    return tmp_path


@pytest.mark.parametrize(
    ("unit", "number"), [("per-03", "per-03-01 F"), ("sn22.59", "sn22.59-01 F")]
)
@pytest.mark.parametrize(("word", "stale"), [("tamenaṃ", False), ("bhikkhu", True)])
def test_check_reads_the_rows_of_a_unit(
    tmp_path: Path, unit: str, number: str, word: str, stale: bool
) -> None:
    repo = unit_repo(tmp_path, section(unit, f"| 2026-12-02 | `{word}` | {OPEN} | b |"))
    write(repo / UNITS / f"{unit}.md", f"| {number} | x.md | `tamenaṃ` | a | b | 9 |\n")
    assert len(check(repo)) == int(stale)


def test_check_does_not_take_per_30_for_per_03(tmp_path: Path) -> None:
    repo = unit_repo(
        tmp_path, section("per-03", f"| 2026-12-02 | `tamenaṃ` | {OPEN} | b |")
    )
    write(repo / UNITS / "per-03.md", "no rows\n")
    write(
        repo / UNITS / "per-30.md", "| per-30-01 F | x.md | `tamenaṃ` | a | b | 9 |\n"
    )
    assert len(check(repo)) == 1


@pytest.mark.parametrize(("name", "stale"), [("per-03", True), ("index", False)])
def test_check_reads_all_units_but_not_the_index_for_many(
    tmp_path: Path, name: str, stale: bool
) -> None:
    many = [*CLEAN, f"| 2026-12-02 | `tamenaṃ` | {OPEN} | b |"]
    write(tmp_path / DECISIONS, table(many))
    write(tmp_path / UNITS / "per-04.md", "no rows\n")
    write(tmp_path / UNITS / f"{name}.md", "| per-03-01 F | `tamenaṃ` |\n")
    assert len(check(tmp_path)) == int(not stale)


def test_check_skips_a_note_of_a_unit_that_this_repo_does_not_have(repo: Path) -> None:
    row = f"| 2026-12-02 | `bhikkhu` | {OPEN} | b |"
    write(repo / DECISIONS, table(CLEAN) + section("Class 9", row))
    assert check(repo) == []


def test_check_skips_the_many_notes_when_the_decisions_are_a_link(
    tmp_path: Path,
) -> None:
    other = tmp_path / "courses" / "decisions.md"
    write(other, table([*CLEAN, f"| 2026-12-02 | `bhikkhu` | {OPEN} | b |"]))
    repo = tmp_path / "study"
    write(repo / UNITS / "per-03.md", "no rows\n")
    (repo / DECISIONS).parent.mkdir(parents=True, exist_ok=True)
    (repo / DECISIONS).symlink_to(other)
    assert check(repo) == []


@pytest.mark.parametrize("word", ["natthi", "N'atthi", "n’atthi", "**na**tthi"])
def test_find_ignores_marks_and_case(repo: Path, word: str) -> None:
    rows, _ = parse((repo / DECISIONS).read_text(encoding="utf-8"))
    assert [r.date for r in find(rows, word)] == ["2026-12-27"]


@pytest.mark.parametrize(
    ("word", "stem"),
    [("ottappaṃ", "ottappa"), ("ottappena", "ottapp"), ("bhikkhu", ""), ("ott", "")],
)
def test_find_stem_cuts_the_ending(word: str, stem: str) -> None:
    rows, _ = parse(table(["| 2026-12-27 | all keys, `ottappa` | kept: x | DPD |"]))
    assert find(rows, word) == []
    found_stem, found = find_stem(rows, word)
    assert (found_stem, len(found)) == (stem, int(bool(stem)))


def test_find_takes_a_short_word_only_as_a_whole_word() -> None:
    rows, _ = parse(
        table(
            [
                "| 2026-12-26 | all keys, `ca` | kept: x | DPD |",
                "| 2026-12-27 | all keys, `cakkhu` | kept: x | because |",
            ]
        )
    )
    assert [r.date for r in find(rows, "ca")] == ["2026-12-26"]


def test_find_does_not_depend_on_the_unicode_form() -> None:
    rows, _ = parse(table(["| 2026-12-27 | all keys, `ñāṇa` | kept: x | DPD |"]))
    assert len(find(rows, unicodedata.normalize("NFD", "ñāṇa"))) == 1


def test_find_returns_nothing_for_an_unknown_or_empty_word(repo: Path) -> None:
    rows, _ = parse((repo / DECISIONS).read_text(encoding="utf-8"))
    assert find(rows, "bhikkhu") == []
    assert find(rows, "''") == []


def entries(n: int) -> str:
    return "\n".join(f"- 2026-12-01: entry {i}" for i in range(n)) + "\n"


@pytest.mark.parametrize(("n", "due"), [(9, False), (10, True)])
def test_status_counts_the_open_improvements(repo: Path, n: int, due: bool) -> None:
    write(repo / IMPROVEMENTS, "# A\n\n- not an entry\n" + entries(n))
    assert ("10 open improvements" in status(repo)) is due
    assert bool(status(repo)) is due


@pytest.mark.parametrize(("n", "due"), [(9, False), (10, True)])
def test_status_counts_only_the_noticed_notes(repo: Path, n: int, due: bool) -> None:
    text = f"## Postponed\n\n{entries(5)}\n## Noticed in docs/\n\n{entries(n)}\n## Other\n\n{entries(5)}"
    write(repo / HANDOFF, text)
    assert ('10 "Noticed" notes' in status(repo)) is due
    assert bool(status(repo)) is due


@pytest.mark.parametrize(("n", "due"), [(39, False), (40, True)])
def test_status_counts_decisions_after_the_last_maintenance(
    repo: Path, n: int, due: bool
) -> None:
    old = ["| 2026-12-10 | `old` | kept: a | b |"] * 5
    new = ["| 2026-12-11 | `new` | kept: a | b |"] * n
    write(repo / DECISIONS, table(old + new, last="2026-12-10"))
    assert ("40 decisions since 2026-12-10" in status(repo)) is due
    assert bool(status(repo)) is due


def test_status_works_without_decisions(tmp_path: Path) -> None:
    assert status(tmp_path) == ""
    write(tmp_path / IMPROVEMENTS, entries(10))
    assert "10 open improvements" in status(tmp_path)
