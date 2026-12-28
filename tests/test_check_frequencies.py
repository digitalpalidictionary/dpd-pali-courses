"""Tests for scripts/check_frequencies.py using small in-memory fixtures only."""

from scripts.check_frequencies import (
    Claim,
    apply_precision,
    clean,
    floor10,
    floor1000,
    join_sections,
    locate_claim,
    pct,
    replace_group,
    round10,
    round100,
    split_sections,
)


def test_precision_functions() -> None:
    assert round100(380) == 400
    assert round100(2649) == 2600
    assert floor1000(10465) == 10000
    assert floor10(168) == 160
    assert pct(9223, 10076) == 92
    assert round10(40) == 40
    assert apply_precision("exact", 7) == 7
    assert apply_precision("round100", 2649) == 2600


def test_replace_keeps_markup() -> None:
    row = "| **no** | **us, by us** / (no, isn’t it?) | **3591** / (Including ind) |"
    claim = Claim(
        "f.md",
        "no",
        r"^\| (\*\*)?no(\*\*)? \|.*\| (\*\*)?(?P<n>\d+)(\*\*)?( / \(Including [^)]*\))? \|$",
        "x",
    )
    assert replace_group(row, claim, 3524) == row.replace("3591", "3524")
    kn = Claim(
        "f.md",
        "kn",
        r"^\| KN \| (\\>)?(?P<n1>\d+) \| (?P<n2>\d+) \| (?P<n3>\d+) \|$",
        "x",
        group="n1",
    )
    assert (
        replace_group(r"| KN | \>1000 | 4 | 17 |", kn, 1000)
        == r"| KN | \>1000 | 4 | 17 |"
    )
    kn3 = Claim("f.md", "kn", kn.regex, "x", group="n3")
    assert (
        replace_group(r"| KN | \>1000 | 4 | 17 |", kn3, 6) == r"| KN | \>1000 | 4 | 6 |"
    )
    tot = Claim("f.md", "t", r"^\| \*\*total\*\* \| \*\*(?P<n>\d+)\*\* \|$", "x")
    assert (
        replace_group("| **total** | **2014** |", tot, 1442)
        == "| **total** | **1442** |"
    )
    plain = Claim("f.md", "t", r"^\| \*\*total\*\* \| (?P<n>\d+) \|$", "x")
    assert replace_group("| **total** | 95 |", plain, 94) == "| **total** | 94 |"


def test_after_anchor_picks_second_share() -> None:
    lines = [
        "| masculine nouns total | **13383** |",
        "| share of **-a** | **88%** |",
        "| neuter nouns total | **15199** |",
        "| share of **-a** | **97%** |",
    ]
    share = r"^\| share of \*\*-a\*\* \| \*\*(?P<n>\d+)%\*\* \|$"
    first = Claim(
        "f.md", "s1", share, "x", after=r"^\| masculine nouns total \| \*\*\d+\*\* \|$"
    )
    second = Claim(
        "f.md", "s2", share, "x", after=r"^\| neuter nouns total \| \*\*\d+\*\* \|$"
    )
    assert locate_claim(lines, first) == 1
    assert locate_claim(lines, second) == 3


def test_not_found_on_zero_or_two_matches() -> None:
    claim = Claim("f.md", "c", r"^abc (?P<n>\d+)$", "x")
    assert locate_claim(["abc 1"], claim) == 0
    assert locate_claim(["zzz"], claim) is None
    assert locate_claim(["abc 1", "abc 2"], claim) is None


def test_split_join_round_trip() -> None:
    text = "# Title\n\nintro\n\n## a\n\nx\n\n## \\*b\n\ny\n"
    pre, secs = split_sections(text)
    assert pre == ["# Title", "", "intro", ""]
    assert [s[0] for s in secs] == ["## a", "## \\*b"]
    assert join_sections(pre, secs) == text
    pre2, secs2 = split_sections("no headings\n")
    assert secs2 == []
    assert join_sections(pre2, secs2) == "no headings\n"


def test_clean_strips_homonym_number() -> None:
    assert clean("avaca 2.1") == "avaca"
    assert clean("avaca") == "avaca"


# --------------------------------------------------------------------- write mode

import scripts.check_frequencies as cf  # noqa: E402


def _kita_fixture() -> tuple[str, str, dict[tuple[str, str], int]]:
    names = [f"s{i}" for i in range(19)]
    rank_rows = "\n".join(
        f"| {i + 1} | **+ {n}** | 100 |" for i, n in enumerate(names[:18])
    )
    pre1 = (
        "# More\n\nintro\n\n| | | |\n| --- | --- | --- |\n"
        + rank_rows
        + "\n\nHere are most of the *kita* suffixes in DPD\n\n"
        + " ".join(names)
        + "\n\nxx zz yy\n\n"
    )

    def sec(n: str, bold: bool) -> str:
        lab = (lambda p: f"**{p}**") if bold else (lambda p: p)
        return (
            f"## {n}\n\ntext of {n}\n\n| | |\n| --- | --- |\n"
            f"| {lab('adj')} | 1 |\n| {lab('pp')} | 2 |\n| **total** | **3** |\n\nmore {n}\n"
        )

    t1 = pre1 + "\n".join(sec(n, i % 2 == 0) for i, n in enumerate(names[:18]))
    t2 = "# Less\n\n" + sec("s18", False)
    kpos: dict[tuple[str, str], int] = {}
    for i, n in enumerate(names):
        kpos[(n, "pp")] = 100 - i
        kpos[(n, "adj")] = 5 + i
    kpos[("s18", "pp")] = 500
    kpos[("zz", "pp")] = 1  # a plain-list suffix with a count
    return t1, t2, kpos


def test_write_moves_section_and_rebuilds_tables() -> None:
    t1, t2, kpos = _kita_fixture()
    plan = cf.plan_kita(t1, t2, kpos)
    assert plan.ranking[0] == "s18"
    assert "s17" not in cf.split_sections(plan.new1)[1][0][0]
    heads1 = [s[0] for s in cf.split_sections(plan.new1)[1]]
    heads2 = [s[0] for s in cf.split_sections(plan.new2)[1]]
    assert "## s18" in heads1 and "## s17" in heads2 and len(heads1) == 18
    assert cf.guard_kita(t1, t2, plan.new1, plan.new2) == []
    # POS table rebuilt sorted by count, one standard style (also for s1, which was plain)
    assert "| **pp** | 100 |\n| **adj** | 5 |\n| **total** | **105** |" in plan.new1
    assert "| **pp** | 99 |\n| **adj** | 6 |\n| **total** | **105** |" in plan.new1
    # non-table lines are kept
    assert "text of s18" in plan.new1 and "more s17" in plan.new2
    # ranking table and suffix lists are rebuilt; zero counts keep order at the end
    assert "| 1 | **+ s18** | 523 |" in plan.new1
    assert "\ns18 s0 s1" in plan.new1
    assert "**s18 s0" not in plan.new1
    assert "\nzz xx yy\n" in plan.new1  # counted suffix first, zeros keep order


def test_guard_aborts_on_altered_section_line() -> None:
    t1, t2, kpos = _kita_fixture()
    plan = cf.plan_kita(t1, t2, kpos)
    tampered = plan.new1.replace("text of s3", "text of s3 EDITED")
    assert cf.guard_kita(t1, t2, tampered, plan.new2) != []
    assert cf.guard_kita(t1, t2, plan.new1, plan.new2) == []


def test_year_sentence_rewritten() -> None:
    text = "a[^1]\n\n[^1]: All DPD counts and frequency data in this course are relevant for the year 2026.\n"
    assert cf.rewrite_years(text, 2031) == (
        "a[^1]\n\n[^1]: All DPD counts and frequency data in this course are relevant for the year 2031.\n"
    )


def _process_fixture(monkeypatch) -> tuple[dict[str, str], dict[tuple[str, str], int]]:  # type: ignore[no-untyped-def]
    monkeypatch.setattr(cf, "EXPECTED_SECTIONS", 19)
    monkeypatch.setattr(cf, "EXPECTED_TOTAL_ROWS", 19)
    monkeypatch.setattr(cf, "YEAR_FILES", ("a.md",))
    t1, t2, kpos = _kita_fixture()
    texts = {cf.KITA1: t1, cf.KITA2: t2}
    return texts, kpos


def test_process_updates_claim_and_years(monkeypatch) -> None:  # type: ignore[no-untyped-def]
    texts, kpos = _process_fixture(monkeypatch)
    texts["a.md"] = (
        "about 380 words[^1]\n\n[^1]: All DPD counts and frequency data in this course are relevant for the year 2025.\n"
    )
    claims = [cf.Claim("a.md", "c", r"about (?P<n>\d+) words", "V", "round100")]
    res = cf.process(texts, cf.Data({"V": 381}, kpos), claims, 2031)
    assert res.errors == []
    row = next(r for r in res.rows if r.label == "c")
    assert (row.old, row.new, row.status) == ("380", "400", "CHANGED")
    assert res.new_texts["a.md"].startswith("about 400 words[^1]")
    years = [r for r in res.rows if r.label == "year"]
    assert len(years) == 1 and years[0].status == "CHANGED"
    assert "year 2031." in res.new_texts["a.md"] and "2025" not in res.new_texts["a.md"]


def test_process_errors_without_year_sentence(monkeypatch) -> None:  # type: ignore[no-untyped-def]
    texts, kpos = _process_fixture(monkeypatch)
    texts["a.md"] = "about 400 words\n"
    claims = [cf.Claim("a.md", "c", r"about (?P<n>\d+) words", "V", "round100")]
    res = cf.process(texts, cf.Data({"V": 400}, kpos), claims, 2031)
    assert any("a.md: no 'All DPD counts" in e for e in res.errors)
    assert cf.report(res) == 1


def test_process_errors_on_year_sentence_in_other_file(monkeypatch) -> None:  # type: ignore[no-untyped-def]
    texts, kpos = _process_fixture(monkeypatch)
    texts["a.md"] = (
        "about 400 words\n\n[^1]: All DPD counts and frequency data in this course are relevant for the year 2025.\n"
    )
    texts["b.md"] = (
        "about 400 words[^1]\n\n[^1]: This data is relevant for the year 2025.\n"
    )
    claims = [
        cf.Claim("a.md", "c", r"about (?P<n>\d+) words", "V", "round100"),
        cf.Claim("b.md", "d", r"about (?P<n>\d+) words", "V", "round100"),
    ]
    res = cf.process(texts, cf.Data({"V": 400}, kpos), claims, 2031)
    assert any(e.startswith("b.md: must not have") for e in res.errors)
    assert not any(e.startswith("a.md") for e in res.errors)


def test_load_data_counts_from_fixture_db(tmp_path, monkeypatch) -> None:  # type: ignore[no-untyped-def]
    import json
    import sqlite3

    db = tmp_path / "dpd.db"
    conn = sqlite3.connect(db)
    conn.executescript(
        "CREATE TABLE dpd_headwords (id INTEGER, lemma_1 TEXT, pos TEXT, pattern TEXT,"
        " suffix TEXT, root_key TEXT, construction TEXT, meaning_1 TEXT, source_1 TEXT);"
        "CREATE TABLE dpd_roots (root_group INTEGER);"
        "CREATE TABLE lookup (lookup_key TEXT, headwords TEXT);"
        "INSERT INTO dpd_roots VALUES (1), (1), (2);"
        "INSERT INTO lookup VALUES ('gantvā', '[4]'), ('katvā', '');"
    )
    rows = [
        (1, "deva 1", "masc", "a masc", "", "", "", "god", ""),
        (2, "deva 2", "masc", "a masc", "", "", "", "king", ""),  # same word
        (3, "kāya", "masc", "a masc", "", "", "", "", ""),  # no meaning
        (4, "gantvā", "abs", "", "", "", "", "having gone", ""),
        (5, "gata 1", "pp", "", "ta", "√gam", "√gam + ta", "gone", ""),
        (6, "gata 2", "adj", "", "ta", "√gam", "√gam + ta", "went", ""),
        (7, "gatatta", "nt", "", "ta", "√gam", "√gam + ta\n+ tta", "x", ""),  # taddhita
        (8, "phala", "nt", "a nt", "", "", "", "fruit", ""),
    ]
    conn.executemany("INSERT INTO dpd_headwords VALUES (?,?,?,?,?,?,?,?,?)", rows)
    conn.commit()
    conn.close()
    freq_dir = tmp_path / "shared_data" / "frequency"
    freq_dir.mkdir(parents=True)
    freq = {
        "s0101m.mul.xml": {"gantvā": 3, "katvā": 5, "ahaṃ": 2},
        "s0501m.mul.xml": {"gantvā": 7},
        "s0101a.att.xml": {"ahaṃ": 100},  # commentary: not in any set
    }
    (freq_dir / "cst_file_freq.json").write_text(json.dumps(freq), encoding="utf-8")
    monkeypatch.setenv("DPD_DB", str(db))
    claims = [
        cf.Claim("x", "a", "x", "form:NIK4:ahaṃ"),
        cf.Claim("x", "b", "x", "abs:DN:tvā"),
        cf.Claim("x", "c", "x", "abs:KN:tvā"),
    ]
    data = cf.load_data(claims)
    v = data.values
    assert v["MASC_A"] == 1 and v["NT_ALL"] == 2 and v["NT_A"] == 1
    assert (v["ROOTS_G1"], v["ROOTS_ALL"], v["ROOTS_PCT"]) == (2, 3, 67)
    assert v["form:NIK4:ahaṃ"] == 2
    assert (
        v["abs:DN:tvā"] == 3 and v["abs:KN:tvā"] == 7
    )  # katvā is not a DPD absolutive
    assert data.kpos == {("ta", "pp"): 1, ("ta", "adj"): 1}
    assert v["KITA_WORDS"] == 1 and v["SUFFIX_COUNT"] == 1


def test_multiline_description_aborts_table_insert() -> None:
    import pytest

    kpos = {("x", "pp"): 3}
    sec = ["## x", "", "first line of a", "second line of a paragraph", "", "text"]
    with pytest.raises(ValueError, match="not one line"):
        cf.update_pos_table(sec, "x", kpos)


def test_table_added_where_missing() -> None:
    kpos = {("x", "pp"): 3, ("x", "adj"): 5}
    table = [
        "| | |",
        "| --- | --- |",
        "| **adj** | 5 |",
        "| **pp** | 3 |",
        "| **total** | **8** |",
    ]
    with_desc = [
        "## x",
        "",
        "suffix **x** forms things",
        "",
        "**+ x nouns**",
        "",
        "| a | b |",
    ]
    out = cf.update_pos_table(with_desc, "x", kpos)
    assert out[:4] == with_desc[:4] and out[4:9] == table and out[9] == ""
    assert out[10:] == with_desc[4:]
    no_desc = ["## x", "", "**+ x nouns**", "", "| a | b |"]
    out2 = cf.update_pos_table(no_desc, "x", kpos)
    assert out2[:2] == ["## x", ""] and out2[2:7] == table and out2[8:] == no_desc[2:]
    total_only = ["## x", "", "| | |", "| --- | --- |", "| **total** | 9 |", "", "text"]
    out3 = cf.update_pos_table(total_only, "x", kpos)
    assert out3 == ["## x", "", *table, "", "text"]
    # a table without a total row (old `ā` style) gets one
    no_total = ["## x", "", "| | |", "| --- | --- |", "| **fem** | 2 |", "", "text"]
    assert cf.update_pos_table(no_total, "x", kpos) == out3
    assert cf.update_pos_table(out3, "x", kpos) == out3  # idempotent
