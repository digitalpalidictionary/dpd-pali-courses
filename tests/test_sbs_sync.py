"""Tests for kamma/edits/scripts/sbs_sync.py against a small temporary SQLite DB."""

import importlib.util
import sqlite3
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "kamma/edits/scripts/sbs_sync.py"


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("sbs_sync", SCRIPT)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m = _load()

EX1 = "viññāṇaṃ na tumhākaṃ, <b>taṃ</b> pajahatha."
EX1B = "viññāṇaṃ na <b>tumhākaṃ</b>, taṃ pajahatha."
TR1 = "Consciousness is not yours, you must abandon it!"

KEY = """# Class 5 Key to Exercises

1. [SN22.33](https://s.dhamma.gift/sn/sn22/index.html#sn22.33)
   viññāṇaṃ na tumhākaṃ, taṃ pajahatha.

| Pāli | POS | Grammar | English | Root |
| --- | --- | --- | --- | --- |
| viññāṇaṃ | noun | nt.nom.sg | consciousness | |
| na | ind | neg | not | |
| tumhākaṃ | pron | 2nd.gen.pl | yours | |
| taṃ | noun | nt.acc.sg | that, it | |
| pajahatha | verb | imp.2nd.pl | you must abandon | |

**Consciousness is not yours, you must give it up!**

2. [MN82](https://s.dhamma.gift/mn/mn82/index.html) (simpl)
   ahaṃ yathākammaṃ gamissāmi

| | | | | |
| --- | --- | --- | --- | --- |
| ahaṃ | pron | 1st.nom.sg | I | |

**I will go according to my actions.**
"""


@pytest.fixture
def db(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    path = tmp_path / "dpd.db"
    con = sqlite3.connect(path)
    con.execute(
        "create table dpd_headwords (id integer primary key, lemma_1 text, pos text, example_1 text default '', example_2 text default '')"
    )
    cols = [c for cols in m.GROUPS.values() for c in cols] + [
        "sbs_class",
        "sbs_meaning",
        "sbs_notes",
    ]
    defs = ", ".join(
        f"{c} {'integer not null' if c in m.INT_COLS else 'varchar not null'}"
        for c in cols
    )
    con.execute(f"create table sbs (id integer primary key, {defs}, sbs_index integer)")
    con.executemany(
        "insert into dpd_headwords (id, lemma_1, pos) values (?, ?, ?)",
        [
            (1, "taṃ 1.2", "pron"),
            (2, "tumhākaṃ 3", "pron"),
            (3, "ta 2", "nt"),
            (4, "orphan", "masc"),
        ],
    )
    blank = {c: (0 if c in m.INT_COLS else "") for c in cols}

    def add(hid: int, **vals: object) -> None:
        row = blank | vals
        names = ", ".join(row)
        con.execute(
            f"insert into sbs (id, {names}) values (?, {', '.join('?' * len(row))})",
            (hid, *row.values()),
        )

    add(
        1,
        class_source="SN22.33",
        class_example=EX1,
        class_example_translation=TR1,
        class_anki=5,
    )
    add(
        2,
        class_source="SN22.33",
        class_example=EX1B,
        class_example_translation=TR1,
        class_anki=5,
    )
    add(
        4,
        class_source="AN1.1",
        class_example="<b>gone</b> sentence",
        class_example_translation="x",
        class_anki=5,
    )
    con.commit()
    con.close()
    monkeypatch.setattr(m, "DB", str(path))
    return path


def row(db: Path, hid: int, col: str) -> object:
    con = sqlite3.connect(db)
    r = con.execute(f"select {col} from sbs where id = ?", (hid,)).fetchone()
    con.close()
    return r[0] if r else None


def test_norm_ignores_tags_apostrophes_punctuation() -> None:
    assert m.norm("n'eva <b>dānaṃ</b>, alattha!") == m.norm("neva dānaṃ alattha")


def test_find_matches_without_bold_and_punctuation(
    db: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    m.main(["find", "tumhākaṃ taṃ", "--class", "5"])
    out = capsys.readouterr().out
    assert "-- 2 rows" in out


def test_replace_dry_run_then_apply(db: Path) -> None:
    args = [
        "replace",
        "abandon it",
        "give it up",
        "--field",
        "class_example_translation",
        "--source",
        "SN22.33",
    ]
    m.main(args)
    assert row(db, 1, "class_example_translation") == TR1
    m.main([*args, "--apply"])
    assert row(db, 1, "class_example_translation") == row(
        db, 2, "class_example_translation"
    )
    assert "give it up" in str(row(db, 1, "class_example_translation"))


def test_move_creates_target_row_and_clears_source(db: Path) -> None:
    assert m.main(["move", "1", "3", "--apply"]) == 0
    assert row(db, 3, "class_example") == EX1
    assert row(db, 3, "class_anki") == 5
    assert row(db, 1, "class_example") == ""
    assert row(db, 1, "class_anki") == 0


def test_move_refuses_filled_target(db: Path) -> None:
    assert m.main(["move", "1", "2", "--apply"]) == 1
    assert row(db, 2, "class_example") == EX1B


def test_set_rejects_unknown_field(db: Path) -> None:
    assert m.main(["set", "1", "nope=1", "--apply"]) == 1


def test_clear_empties_group(db: Path) -> None:
    m.main(["clear", "4", "--apply"])
    assert row(db, 4, "class_example") == ""


def test_check_reports_translation_pos_orphan_and_missing(
    db: Path, tmp_path: Path
) -> None:
    con = m.connect(False)
    issues, _ = m.check_key(con, KEY, 5, "5_class.md")
    kinds = {(i.kind, i.ids) for i in issues}
    assert ("TRANS", "1,2") in kinds  # key says "give it up"
    assert ("POS", "1") in kinds  # taṃ: dpd pron vs key noun
    assert ("POS", "2") not in kinds  # tumhākaṃ: pron = pron
    assert ("ORPHAN", "4") in kinds
    assert any(i.kind == "NO-SBS" for i in issues)  # MN82 has no sbs rows


def test_split_sentence_tables_join_translation() -> None:
    text = "1. [X1](u)\n   a b\n\n| | |\n| --- | --- |\n| a | ind |\n\n**First half,**\n\n| | |\n| --- | --- |\n| b | ind |\n\n**second half.**\n"
    (s,) = m.parse_key(text)
    assert s.translation == "**First half,**\n**second half.**"
    assert [c for c, _ in s.table] == ["a", "b"]


def key_item(pali: str, below: str) -> str:
    """A key sentence with a table of its first word, and what stands below the table."""
    word = pali.split()[0]
    return f"1. [X1](u)\n   {pali}\n\n| | |\n| --- | --- |\n| {word} | ind |\n\n{below}\n\n"


@pytest.mark.parametrize(
    ("below", "translation"),
    [
        ("**Who is unhurt,**\n**By one and all.**",) * 2,
        ("**pema + anīya**\n***√raj > rajjanīya***\n\n**Unhurt.**", "**Unhurt.**"),
        ("**Unhurt.**\n\n**passive verbs:**", "**Unhurt.**"),
        ("   **yo ahiṃsito**\n\n**Unhurt.**", "**Unhurt.**"),
    ],
    ids=["several lines", "word analysis first", "heading after it", "indented Pāli"],
)
def test_translation_is_the_first_bold_paragraph_that_is_no_word_analysis(
    below: str, translation: str
) -> None:
    (s,) = m.parse_key(key_item("yo ahiṃsito", below))
    assert s.translation == translation


def test_a_sentence_without_a_translation_does_not_take_the_next_one() -> None:
    text = key_item("yo ahiṃsito", "") + key_item("so ahiṃsito", "**Unhurt.**")
    assert [s.translation for s in m.parse_key(text)] == ["", "**Unhurt.**"]


def set_card(db: Path, example: str, translation: str) -> None:
    """Leave one card in class 5, with this example and translation."""
    con = sqlite3.connect(db)
    con.execute("delete from sbs where id != 1")
    con.execute(
        "update sbs set class_example = ?, class_example_translation = ?",
        (example, translation),
    )
    con.commit()
    con.close()


def check_translations(text: str) -> tuple[list[str], str]:
    """The TRANS findings and the last line of a check of class 5."""
    issues, summary = m.check_key(m.connect(False), text, 5, "5_class.md")
    return [i.msg for i in issues if i.kind == "TRANS"], summary


@pytest.mark.parametrize(
    ("card", "found"),
    [
        ("Who is unhurt, by one and all, venerable sir.", 0),
        ("who is unhurt, By one and all, venerable sir.", 0),
        ("Who is unhurt, by one and all, Venerable sir.", 1),
        ("Who is unhurt by one and all, venerable sir.", 1),
    ],
)
def test_check_allows_either_case_only_at_the_start_of_a_key_line(
    db: Path, card: str, found: int
) -> None:
    set_card(db, "yo <b>ahiṃsito</b>", card)
    below = "**Who is unhurt,**\n**By one and all, venerable sir.**"
    assert len(check_translations(key_item("yo ahiṃsito", below))[0]) == found


@pytest.mark.parametrize(
    ("example", "translation", "found", "fragments"),
    [
        ("yo ahiṃsito, so <b>brāhmaṇo</b>", "Who is unhurt, he is a brahmin.", 0, 0),
        ("yo ahiṃsito, so <b>brāhmaṇo</b>", "Who is unhurt, he is a priest.", 1, 0),
        ("<b>ahiṃsito</b>", "not compared", 0, 1),
    ],
    ids=["same", "differs", "part of a sentence"],
)
def test_check_compares_a_card_of_several_key_sentences(
    db: Path, example: str, translation: str, found: int, fragments: int
) -> None:
    set_card(db, example, translation)
    text = key_item("yo ahiṃsito", "**Who is unhurt,**")
    text += key_item("so brāhmaṇo", "**He is a brahmin.**")
    msgs, summary = check_translations(text)
    assert len(msgs) == found
    assert all("key: Who is unhurt, He is a brahmin." in msg for msg in msgs)
    assert f"({fragments} fragment matches" in summary


def test_indented_pali_line_in_bold_is_part_of_the_sentence() -> None:
    """A gāthā line that starts and ends with bold is Pāli, not the translation of the item before."""
    text = "1. [X1](u)\n   ye ca\n   **vihaṃsu** tap**parāyaṇā**\n\n| | |\n| --- | --- |\n| ye | pron |\n\n**Those who.**\n"
    (s,) = m.parse_key(text)
    assert s.pali == "ye ca\n**vihaṃsu** tap**parāyaṇā**"
    assert s.translation == "**Those who.**"


def test_table_word_strips_part_hyphens() -> None:
    text = "1. [X1](u)\n   nāhaṃ\n\n| | |\n| --- | --- |\n| nāhaṃ | sandhi |\n| na- | ind |\n| -ahaṃ | pn |\n| brahma-- | n |\n\n**x.**\n"
    (s,) = m.parse_key(text)
    assert [c for c, _ in s.table] == ["nāhaṃ", "na", "ahaṃ", "brahma"]


def test_parse_key_skips_both_header_spellings() -> None:
    for head in ("Pāli", "Pāḷi"):
        text = f"1. [X1](u)\n   a\n\n| {head} | POS | Grammar | English | Root |\n| --- | --- | --- | --- | --- |\n| a | ind | | and | |\n\n**x.**\n"
        (s,) = m.parse_key(text)
        assert [c for c, _ in s.table] == ["a"]


def test_cli_runs_as_script(db: Path) -> None:
    r = subprocess.run(
        [sys.executable, str(SCRIPT), "show", "1"],
        capture_output=True,
        text=True,
        env={"DPD_DB": str(db), "PATH": "/usr/bin:/bin"},
    )
    assert r.returncode == 0 and "taṃ 1.2" in r.stdout


@pytest.mark.parametrize(
    ("val", "old", "new", "want"),
    [
        ("tam <b>naraṃ</b> x", "tam naraṃ", "taṃ naraṃ", "taṃ <b>naraṃ</b> x"),
        (
            "na <b>bāhu</b>-pacālakaṃ",
            "bāhu-pacālakaṃ",
            "bāhu-ppacālakaṃ",
            "na <b>bāhu</b>-ppacālakaṃ",
        ),
        (
            "na bāhu-<b>pacālakaṃ</b>",
            "bāhu-pacālakaṃ",
            "bāhu-ppacālakaṃ",
            "na bāhu-<b>ppacālakaṃ</b>",
        ),
        ("<b>uttarissa</b> m", "uttarissa", "uttari", "<b>uttari</b> m"),
    ],
)
def test_tag_replace_sees_through_bold(val: str, old: str, new: str, want: str) -> None:
    assert m.tag_replace(val, old, new) == (want, 1, False)


def test_tag_replace_refuses_change_across_bold_boundary() -> None:
    assert m.tag_replace("ab<b>cd</b>ef", "bcde", "XXXX") == ("ab<b>cd</b>ef", 0, True)


def test_replace_reaches_rows_with_bold_inside_the_match(db: Path) -> None:
    m.main(
        [
            "replace",
            "tumhākaṃ, taṃ",
            "tumhākaṃ taṃ",
            "--field",
            "class_example",
            "--apply",
        ]
    )
    assert row(db, 1, "class_example") == "viññāṇaṃ na tumhākaṃ <b>taṃ</b> pajahatha."
    assert row(db, 2, "class_example") == "viññāṇaṃ na <b>tumhākaṃ</b> taṃ pajahatha."


def test_check_pairs_spelling_variant_and_compares_translation(db: Path) -> None:
    con = sqlite3.connect(db)
    con.execute(
        "insert into dpd_headwords (id, lemma_1, pos) values (5, 'variant', 'nt')"
    )
    con.execute(
        "update sbs set id = 5, class_example = 'viññāṇaṃ na tumhākaṃ, tam <b>pajahatha</b>.' where id = 4"
    )
    con.commit()
    con.close()
    issues, _ = m.check_key(m.connect(False), KEY, 5, "5_class.md")
    kinds = {(i.kind, i.ids) for i in issues}
    assert ("PALI", "5") in kinds
    assert ("TRANS", "5") in kinds
    assert not any(i.kind == "ORPHAN" for i in issues)


def test_move_refuses_same_row(db: Path) -> None:
    assert m.main(["move", "1", "1", "--force", "--apply"]) == 1
    assert row(db, 1, "class_example") == EX1


def test_replace_refuses_int_field_and_bold_in_new(db: Path) -> None:
    assert m.main(["replace", "5", "6", "--field", "class_anki", "--apply"]) == 1
    assert (
        m.main(["replace", "taṃ", "<b>taṃ</b>", "--field", "class_example", "--apply"])
        == 1
    )
    assert row(db, 1, "class_anki") == 5


def test_norm_strips_footnote_markers() -> None:
    assert m.norm("ekam'antaṃ[^41] nisīdi") == m.norm("ekamantaṃ nisīdi")
    assert m.norm_tr("**Sat down.[^3]**") == "Sat down."


@pytest.mark.parametrize(
    ("old", "new", "finding"),
    [
        ("must give it up!", "must let it go!", ("TRANS", "1,2")),
        ("   viññāṇaṃ na", "   viññāṇam na", ("PALI", "4")),
        ("# Class 5", "One more line.\n\n# Class 5", None),
    ],
    ids=["translation", "Pāli", "only the line number"],
)
def test_since_reports_a_sentence_that_differs_in_another_way_than_before(
    db: Path, old: str, new: str, finding: tuple[str, str] | None
) -> None:
    con = sqlite3.connect(db)
    con.execute(
        "update sbs set class_example = 'viññāṇaṃ na tumhākaṃ, tam pajahatha.' where id = 4"
    )
    con.commit()
    con.close()
    then, _ = m.check_key(m.connect(False), KEY, 5, "5_class.md")
    assert {("TRANS", "1,2"), ("PALI", "4")} <= {(i.kind, i.ids) for i in then}
    now, _ = m.check_key(m.connect(False), KEY.replace(old, new), 5, "5_class.md")
    found = [(i.kind, i.ids) for i in m.new_since(now, then)]
    assert finding in found if finding else not found


def test_check_leaves_out_class_1(
    db: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    con = sqlite3.connect(db)
    con.execute("update sbs set class_anki = 1")
    con.commit()
    con.close()
    key = tmp_path / "1_class.md"
    key.write_text(KEY, encoding="utf-8")
    assert m.main(["check", str(key)]) == 0
    assert capsys.readouterr().out.startswith("-- class 1 is left out")


def test_check_since_unknown_rev_reports_instead_of_crashing(
    db: Path, tmp_path: Path
) -> None:
    key = tmp_path / "5_class.md"
    key.write_text(KEY, encoding="utf-8")
    assert m.main(["check", str(key), "--since", "no-such-rev"]) == 1


KALLAM_KEY = "yaṃ aniccaṃ dukkhaṃ vipariṇāmadhammaṃ, kallaṃ nu taṃ samanupassituṃ, etaṃ mama, esohamasmi, eso me attā'ti?"
KALLAM_DPD = "yaṃ pan'āniccaṃ dukkhaṃ vipariṇāmadhammaṃ, <b>kallaṃ</b> nu taṃ samanupassituṃ, etaṃ mama, eso'ham'asmi, eso me attā'ti? no h'etaṃ, bhante"


def test_example_matches_kallam_pair() -> None:
    assert m.example_matches(KALLAM_KEY, KALLAM_DPD)
    assert m.example_matches(KALLAM_DPD, KALLAM_KEY)


def test_example_matches_rejects_short_phrase_and_unrelated() -> None:
    assert not m.example_matches("kāyassa bhedā", "kāyassa bhedā param maraṇā apāyaṃ")
    assert not m.example_matches(KALLAM_KEY, "viññāṇaṃ na tumhākaṃ, taṃ pajahatha.")


def test_example_matches_containment_is_one() -> None:
    assert m.example_coverage("a b c d", "x a b c d y") == 1.0


def test_check_pos_issue_marks_matching_dpd_example(db: Path) -> None:
    con = m.connect(False)
    issues, _ = m.check_key(con, KEY, 5, "5_class.md")
    pos = next(i for i in issues if i.kind == "POS" and i.ids == "1")
    assert "question the key" not in pos.msg
    con.close()
    w = sqlite3.connect(db)
    w.execute("update dpd_headwords set example_1 = ? where id = 1", (EX1,))
    w.commit()
    w.close()
    con = m.connect(False)
    issues, _ = m.check_key(con, KEY, 5, "5_class.md")
    pos = next(i for i in issues if i.kind == "POS" and i.ids == "1")
    assert pos.msg.endswith(" | DPD example = this sentence: question the key")


def test_strip_item_marks_cases() -> None:
    assert m.strip_item_marks("APA 3 (simpl) x y z w") == "x y z w"
    assert m.strip_item_marks("DNa2.3 therī ca") == "therī ca"
    assert m.strip_item_marks("yaṃ aniccaṃ dukkhaṃ") == "yaṃ aniccaṃ dukkhaṃ"


def test_example_coverage_ignores_item_marks() -> None:
    dpd = "so imameva kāyaṃ vivekajena pītisukhena paripūreti sukhena"
    plain = "so imameva kāyaṃ vivekajena pītisukhena paripūreti"
    assert m.example_coverage("(simpl) " + plain, dpd) == m.example_coverage(plain, dpd)
    assert m.example_coverage("(simpl) " + plain, dpd) == 1.0
    assert (
        m.example_coverage(
            "UD-a 43 ahaṃ te aparimitaṃ dhanaṃ dassāmi",
            "ahaṃ te aparimitaṃ dhanaṃ dassāmi buddho na buddho",
        )
        == 1.0
    )


def json_backup(db: Path, ids: str, out: Path) -> Path:
    """The backup exactly as the guide makes it: sqlite3 -json select * … where id in (…)."""
    res = subprocess.run(
        ["sqlite3", "-json", str(db), f"select * from sbs where id in ({ids})"],
        capture_output=True,
        text=True,
        check=True,
    )
    out.write_text(res.stdout, encoding="utf-8")
    return out


def test_restore_dry_run_then_apply_puts_rows_back(db: Path, tmp_path: Path) -> None:
    backup = json_backup(db, "1, 2", tmp_path / "b.json")
    m.main(["set", "1", "class_example_translation=changed\nline", "--apply"])
    m.main(["move", "2", "3", "--apply"])
    assert row(db, 2, "class_example") == ""

    assert m.main(["restore", str(backup)]) == 0
    assert row(db, 1, "class_example_translation") == "changed\nline"

    assert m.main(["restore", str(backup), "--apply"]) == 0
    assert row(db, 1, "class_example_translation") == TR1
    assert row(db, 2, "class_example") == EX1B
    assert row(db, 2, "class_anki") == 5


def test_restore_reinserts_a_deleted_row(db: Path, tmp_path: Path) -> None:
    backup = json_backup(db, "4", tmp_path / "b.json")
    con = sqlite3.connect(db)
    con.execute("delete from sbs where id = 4")
    con.commit()
    con.close()

    assert m.main(["restore", str(backup), "--apply"]) == 0
    assert row(db, 4, "class_example") == "<b>gone</b> sentence"


def test_restore_unchanged_rows_report_zero(
    db: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    backup = json_backup(db, "1, 2, 4", tmp_path / "b.json")
    assert m.main(["restore", str(backup)]) == 0
    assert "-- 0 of 3 rows differ" in capsys.readouterr().out


def test_restore_refuses_unknown_field_and_bad_file(db: Path, tmp_path: Path) -> None:
    bad_field = tmp_path / "f.json"
    bad_field.write_text('[{"id": 1, "nope": "x"}]', encoding="utf-8")
    assert m.main(["restore", str(bad_field), "--apply"]) == 1
    assert row(db, 1, "class_example_translation") == TR1

    not_rows = tmp_path / "n.json"
    not_rows.write_text('{"id": 1}', encoding="utf-8")
    assert m.main(["restore", str(not_rows), "--apply"]) == 1


def test_load_rows_class_has_translation_and_discourses_has_none(db: Path) -> None:
    con = sqlite3.connect(db)
    con.execute(
        "update sbs set discourses_source = 'SN22.59', discourses_example = 'kallaṃ nu <b>taṃ</b> samanupassituṃ' where id = 4"
    )
    con.commit()
    con.close()
    c = m.connect(False)
    cls = m.load_rows(c, "class", "s.class_anki = ?", (5,))
    assert [r[0] for r in cls] == [1, 2, 4]
    assert cls[0][3:6] == ("SN22.33", EX1, TR1)
    dis = m.load_rows(c, "discourses", "s.discourses_source = ?", ("SN22.59",))
    assert dis == [
        (
            4,
            "orphan",
            "masc",
            "SN22.59",
            "kallaṃ nu <b>taṃ</b> samanupassituṃ",
            "",
            "",
            "",
        )
    ]


def test_compare_without_key_translation_gives_no_trans(db: Path) -> None:
    rows = m.load_rows(m.connect(False), "class", "s.class_anki = ?", (5,))
    pali = "viññāṇaṃ na tumhākaṃ, taṃ pajahatha."
    bare = m.Sentence(1, "SN22.33", pali, translation="")
    kinds = {i.kind for i in m.compare([bare], rows, "k.md", "class 5")[0]}
    assert "TRANS" not in kinds
    other = m.Sentence(1, "SN22.33", pali, translation="**Something else.**")
    kinds = {i.kind for i in m.compare([other], rows, "k.md", "class 5")[0]}
    assert "TRANS" in kinds


def test_compare_orphan_message_uses_scope(db: Path) -> None:
    rows = m.load_rows(m.connect(False), "class", "s.class_anki = ?", (5,))
    issues, _ = m.compare([], rows, "k.md", "discourses SN22.59")
    orphans = [i for i in issues if i.kind == "ORPHAN"]
    assert orphans
    assert all(i.msg.startswith("discourses SN22.59 ") for i in orphans)


def test_new_since_drops_old_issues_and_keeps_new_ones() -> None:
    old = m.Issue("POS", "1", "old")
    same_again = m.Issue("POS", "1", "text may change")
    new = m.Issue("POS", "2", "new")
    no_sbs = m.Issue("NO-SBS", "7", "line moved", "some pali")
    assert m.new_since([same_again, new], [old]) == [new]
    assert m.new_since([no_sbs], [m.Issue("NO-SBS", "9", "x", "some pali")]) == []


def test_text_at_raises_value_error_for_a_bad_rev(tmp_path: Path) -> None:
    key = tmp_path / "5_class.md"
    key.write_text("x", encoding="utf-8")
    with pytest.raises(ValueError):
        m.text_at(key, "no-such-rev")


def test_load_rows_filters_empty_examples_across_an_or_clause(db: Path) -> None:
    con = sqlite3.connect(db)
    con.execute("update sbs set class_anki = 6, class_example = '' where id = 4")
    con.commit()
    con.close()
    rows = m.load_rows(
        m.connect(False), "class", "s.class_anki = ? or s.class_anki = ?", (6, 5)
    )
    assert 4 not in [r[0] for r in rows]


def test_pos_ok_imperf_is_verb_cs_is_not() -> None:
    assert m.pos_ok("imperf", "verb")
    assert not m.pos_ok("cs", "verb pr.3rd.sg")  # cs = conjugational sign
    assert m.pos_ok("ger", "abs")
    assert not m.pos_ok("masc", "adj")
