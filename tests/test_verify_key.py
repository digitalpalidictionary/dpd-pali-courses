"""Tests for kamma/edits/scripts/verify_key.py: 10a structural checks (inline fixtures)."""

import importlib.util
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "kamma/edits/scripts/verify_key.py"
_spec = importlib.util.spec_from_file_location("verify_key", SCRIPT)
assert _spec and _spec.loader
vk = importlib.util.module_from_spec(_spec)
sys.modules["verify_key"] = vk  # dataclasses look up their module here
_spec.loader.exec_module(vk)

check_numbering = vk.check_numbering
check_words = vk.check_words
compound_problems = vk.compound_problems
grammar_problems = vk.grammar_problems
parse_doc = vk.parse_doc
pos_problems = vk.pos_problems
root_problems = vk.root_problems
stray_problems = vk.stray_problems

BAD_GRAMMAR = [
    "masc.ac.sg",
    "aor.2rd.sg",
    "pr .3rd.sg",
    "1nd.instr.sg",
    "fem.nom.sg.",
    "abs.",
    "x nom.pl",
    "pr.3rd.sg. caus",
]

GOOD_GRAMMAR = [
    "masc.dat/gen.sg",
    "masc./nt.acc.sg",
    "masc/nt.instr.sg",
    "opt.reflx.1st.sg",
    "opt.reflx.pass.3rd.sg",
    "pr.caus.3rd.sg",
    "masc.",
    "nt.",
    "x.nom.pl",
    "masc.loc.sg (loc abs)",
    "pron+ind+pron.1st.nom.sg",
    "quotation mark",
    "nt.acc.dual",
    "imperf.3rd.sg",
    "abs",
    "ger",
    "-",
    "",
    "voc.sg",
    "masc.nom.sg<br>fem.nom.sg",
    "masc.nom.sg / fem.nom.sg",
    "masc.nom.sg or nt.acc.sg",
    "masc.acc.sg (+acc)",
    "masc.nom.sg[^3]",
]


@pytest.mark.parametrize("cell", BAD_GRAMMAR)
def test_grammar_bad(cell: str) -> None:
    assert grammar_problems(cell), cell


@pytest.mark.parametrize("cell", GOOD_GRAMMAR)
def test_grammar_good(cell: str) -> None:
    assert grammar_problems(cell) == [], cell


def test_grammar_or_between_stacked_tags() -> None:
    """`(or)` between two alternatives disappears cleanly in both source formats."""
    assert grammar_problems("masc.dat.sg / (or) / masc.gen.sg") == []
    assert grammar_problems("masc.dat.sg<br>(or)<br>masc.gen.sg") == []


def test_pos_vocabulary() -> None:
    assert pos_problems("noun") == []
    assert pos_problems("adj (as noun)") == []
    assert pos_problems("adj. (pp)") == []
    assert pos_problems("prp pass") == []
    assert pos_problems("ind or verb") == []
    assert pos_problems("ind / verb") == []
    assert pos_problems("v") == ["v"]
    assert pos_problems("part") == ["part"]


@pytest.mark.parametrize(
    "cell",
    [
        "√gam･1 a (go)",
        "√vīr×8 \\*e (be heroic, hostile)",
        "pa√ṭhā･1 a (stand)+ ma",
        "√gam 1 a (go)",
        "pa√ṭhā 1 a (stand)+ ma",
    ],
)
def test_root_good(cell: str) -> None:
    assert root_problems(cell) == [], cell


@pytest.mark.parametrize(
    "cell",
    [
        "bhū･1 \\*e (be)",
        "√bhikkh･1 a (beg",
        "√gam･1 a go",
        "√bhikkh 1 a (beg",
        "√gam 1 a go",
    ],
)
def test_root_bad(cell: str) -> None:
    assert root_problems(cell), cell


def test_root_not_applicable() -> None:
    assert root_problems("kammadhāraya \\> bahubbīhi") is None
    assert root_problems("pa + √vis + a + ti") is None
    assert root_problems("") is None


def test_compound_spelling() -> None:
    assert compound_problems("chaṭṭhi tappurisa") == ["chaṭṭhi"]
    assert compound_problems("chaṭṭhī tappurisa") == []
    assert compound_problems("kammadhāraya \\> bahubbīhi") == []
    assert compound_problems("dvandva") == ["dvandva"]
    assert compound_problems("") == []


def test_stray() -> None:
    assert stray_problems("a   b", "")
    assert stray_problems("vā", "") == []
    assert stray_problems("\\#\\#byāpanna (or vyāpanna)", "") == []
    assert stray_problems("--byāpanna (or vyāpanna)", "") == []
    assert stray_problems("zebra", "pali")


KEY = """# Class 5 Key to Exercises

1. [AN1.1](https://x/y) <br>so gacchati

| Pāli | POS | Grammar | English | Root |
| --- | --- | --- | --- | --- |
| so | pron | masc.nom.sg | he | |
| gacchati | verb | pr.3rd.sg | goes | √gam･1 a (go) |

**He goes.**

2. second

3. third

## Class 5 Extra

1. extra one
"""

EX_OK = KEY.replace("| so | pron | masc.nom.sg | he | |", "| so | | | | |")
EX_BAD = KEY.replace("3. third\n", "")


def test_parse_doc() -> None:
    doc = parse_doc(KEY, "bpc", "5_class.md")
    assert doc.main == [1, 2, 3]
    assert doc.extra == [1]
    assert len(doc.rows) == 2
    row = doc.rows[1]
    assert row.item == 1
    assert row.section == "main"
    assert row.cells[0] == "gacchati"
    assert row.sentence == "so gacchati"
    assert row.translation == "He goes."
    assert row.line == 8


def test_parse_doc_two_line_header() -> None:
    """The converted header shape (sentence on an indented line) yields the same sentence."""
    two_line = KEY.replace(
        "1. [AN1.1](https://x/y) <br>so gacchati",
        "1. [AN1.1](https://x/y)\n   so gacchati",
    )
    assert two_line != KEY
    old = parse_doc(KEY, "bpc", "5_class.md").rows[0]
    new = parse_doc(two_line, "bpc", "5_class.md").rows[0]
    assert new.sentence == old.sentence == "so gacchati"


def test_sentence_of_ignores_syntax_marking() -> None:
    marked = "1\\. **jhāyino**'^^mhā^^ *dhammaṃ* ^^**hoti**^^"
    assert vk.sentence_of(marked) == vk.sentence_of("1\\. jhāyino'mhā dhammaṃ hoti")


def test_parse_doc_multi_line_sentence_continuation() -> None:
    """Every indented line before the next blank line stays part of the sentence."""
    two_line = KEY.replace(
        "1. [AN1.1](https://x/y) <br>so gacchati",
        "1. [AN1.1](https://x/y)\n   so gacchati\n   vā na gacchati",
    )
    assert two_line != KEY
    row = parse_doc(two_line, "bpc", "5_class.md").rows[0]
    assert row.sentence == "so gacchati vā na gacchati"


PARTS_KEY = """# Class 5 Key to Exercises

1. [AN1.1](https://x/y) <br>nāhaṃ gacchāmi

| Pāli | POS | Grammar | English | Root |
| --- | --- | --- | --- | --- |
| nāhaṃ | sandhi | | I not | |
| na- | ind | neg | not | |
| -ahaṃ | pn | 1.n.s | I | |
| **-ahaṃ** (ca) | pn | 1.n.s | I | |
| na- > n | ind | neg | not | |
| \\#ahaṃ | pn | 1.n.s | I | |
| gacchāmi | verb | pr.1st.sg | go | √gam･1 a (go) |

**I do not go.**
"""


def test_check_words_ignores_part_rows() -> None:
    """Hyphen- and `\\#`-marked part rows are not matched against the sentence."""
    doc = parse_doc(PARTS_KEY, "ipc", "5_class.md")
    assert check_words(doc.rows) == []


def test_check_words_still_flags_plain_row() -> None:
    doc = parse_doc(PARTS_KEY.replace("| gacchāmi |", "| zebra |"), "ipc", "5_class.md")
    messages = [f.message for f in check_words(doc.rows)]
    assert "row 'zebra' not in sentence" in messages


def test_check_words_bpc_hyphen_row_is_a_word_row() -> None:
    """In bpc a word like `na-` is a real row, so it is still checked."""
    doc = parse_doc(PARTS_KEY.replace("| na- |", "| zebra- |"), "bpc", "5_class.md")
    messages = [f.message for f in check_words(doc.rows)]
    assert "row 'zebra-' not in sentence" in messages


def test_numbering() -> None:
    key = parse_doc(KEY, "bpc", "5_class.md")
    assert check_numbering(key, parse_doc(EX_OK, "bpc", "5_class.md")) == []
    found = check_numbering(key, parse_doc(EX_BAD, "bpc", "5_class.md"))
    assert len(found) == 1
    assert "main" in found[0].message


# ---------------------------------------------------------------- 10b (DPD)

import json  # noqa: E402
import sqlite3  # noqa: E402

from kamma.edits.scripts import dpd_check  # noqa: E402
from kamma.edits.scripts.sbs_sync import (  # noqa: E402
    example_coverage,
    example_matches,
    strip_item_marks,
)

REPORT_COLUMNS = vk.REPORT_COLUMNS
DpdDb = dpd_check.DpdDb
classify_row = dpd_check.classify_row
parse_tag = dpd_check.parse_tag
reading_matches = dpd_check.reading_matches
row_key = vk.row_key
write_report = vk.write_report
Reading = dpd_check.Reading
Row = vk.Row


KALLAM_KEY = "yaṃ aniccaṃ dukkhaṃ vipariṇāmadhammaṃ, kallaṃ nu taṃ samanupassituṃ, etaṃ mama, esohamasmi, eso me attā'ti?"
KALLAM_DPD = "yaṃ pan'āniccaṃ dukkhaṃ vipariṇāmadhammaṃ, <b>kallaṃ</b> nu taṃ samanupassituṃ, etaṃ mama, eso'ham'asmi, eso me attā'ti? no h'etaṃ, bhante"


def make_db() -> DpdDb:
    con = sqlite3.connect(":memory:")
    con.executescript(
        """
        create table lookup (lookup_key text, headwords text, grammar text);
        create table dpd_headwords (id integer, lemma_1 text, pos text, root_key text, example_1 text default '', example_2 text default '');
        create table dpd_roots (root text, root_group integer);
        insert into dpd_roots values ('√gam', 1), ('√kam 1', 1), ('√kam 2', 8);
        insert into dpd_headwords (id, lemma_1, pos, root_key) values
          (1, 'gacchati', 'pr', '√gam'), (2, 'uṭṭhāya', 'ger', '√ṭhā'),
          (3, 'dhamma', 'masc', ''), (4, 'dhamma2', 'nt', '');
        """
    )

    def add(key: str, ids: list[int], gram: list[list[str]]) -> None:
        con.execute(
            "insert into lookup values (?,?,?)",
            (key, json.dumps(ids), json.dumps(gram)),
        )

    con.execute(
        "insert into dpd_headwords (id, lemma_1, pos, root_key, example_1) values (5, 'kallaṃ', 'ind', '', ?)",
        (KALLAM_DPD,),
    )
    con.execute(
        "insert into dpd_headwords (id, lemma_1, pos, root_key) values (6, 'kalla 1.1', 'adj', '')"
    )
    add("kallaṃ", [5, 6], [["kalla", "adj", "nt nom sg"]])
    add("gacchati", [1], [["gacchati", "verb", "pr 3rd sg"]])
    add("uṭṭhāya", [2], [])
    add("dhammo", [3], [["dhamma", "noun", "masc nom sg"]])
    add(
        "dhammaṃ",
        [3, 4],
        [["dhamma", "noun", "masc acc sg"], ["dhamma", "noun", "nt acc sg"]],
    )
    add("vāti", [], [["vāti", "verb", "reflx pr 1st sg"]])
    add("ubhe", [], [["ubha", "pron", "dual nom sg"]])
    add("seyyathāpi", [], [])
    return DpdDb(con, example_matches)


def mk_row(word: str, pos: str, gram: str, root: str = "") -> Row:
    cells = [word, pos, gram, "gloss", root]
    return Row(
        "bpc", "docs/bpc_key/5_class.md", 7, "main", 3, 1, cells, "sent", "trans"
    )


def buckets(word: str, pos: str, gram: str, root: str = "") -> list[tuple[str, str]]:
    return [
        (f.check, f.bucket)
        for f in classify_row(mk_row(word, pos, gram, root), make_db(), "tag")
    ]


def test_bucket_confirmed() -> None:
    assert buckets("gacchati", "verb", "pr.3rd.sg") == []


def test_bucket_impossible() -> None:
    assert buckets("gacchati", "verb", "pr.1st.sg") == [("form", "IMPOSSIBLE")]


def test_bucket_ambiguous() -> None:
    assert buckets("dhammaṃ", "noun", "nt.acc.sg") == [("form", "AMBIGUOUS")]


def test_bucket_not_found() -> None:
    assert buckets("zzz", "noun", "nt.acc.sg") == [("form", "NOT-FOUND")]


def test_bucket_empty_readings_is_not_found() -> None:
    assert buckets("seyyathāpi", "noun", "nt.nom.sg") == [("form", "NOT-FOUND")]


def test_bucket_skipped() -> None:
    assert buckets("na'pi", "noun", "nt.acc.sg") == []
    assert buckets("dhammo", "noun", "masc.") == []
    assert buckets("dhammo", "noun", "masc.nom.sg<br>fem.nom.sg") == []


def test_abs_ger_and_x_gender() -> None:
    assert buckets("uṭṭhāya", "verb", "abs") == []
    assert buckets("dhammo", "noun", "x.nom.sg") == []


def test_reflx_and_dual_and_normalisation() -> None:
    assert buckets("vāti", "verb", "pr.reflx.1st.sg") == []
    assert buckets("vāti", "verb", "pr.1st.sg") == [("form", "IMPOSSIBLE")]
    assert buckets("ubhe", "pron", "masc.nom.dual") == []
    assert buckets("dhammam", "noun", "masc.acc.sg") == [("form", "AMBIGUOUS")]
    assert buckets("dhammaṁ", "noun", "masc.acc.sg") == [("form", "AMBIGUOUS")]


def test_slash_alternatives() -> None:
    assert buckets("dhammo", "noun", "masc.nom/acc.sg") == []


def test_root_mismatch() -> None:
    assert buckets("gacchati", "verb", "pr.3rd.sg", "√gam･1 a (go)") == []
    assert buckets("gacchati", "verb", "pr.3rd.sg", "√xyz･1 a (go)") == [
        ("root", "ROOT-MISMATCH")
    ]
    assert buckets("gacchati", "verb", "pr.3rd.sg", "√gam･3 a (go)") == [
        ("root", "ROOT-MISMATCH")
    ]
    assert buckets("gacchati", "verb", "pr.3rd.sg", "√kam･8 \\*e (x)") == [
        ("root", "ROOT-MISMATCH")
    ]
    assert buckets("dhammo", "noun", "masc.nom.sg", "√kam･8 \\*e (love)") == []


def test_tag_parsing() -> None:
    tag = parse_tag("masc./nt.acc.sg (+acc)", "tag")
    assert tag is not None and tag.genders == {"masc", "nt"}
    assert parse_tag("pr.caus.3rd.sg", "tag") is not None
    assert parse_tag("masc.", "tag") is None
    assert reading_matches(
        parse_tag("pr.3rd.sg", "tag"),  # type: ignore[arg-type]
        Reading("a", "verb", "pr 3rd sg"),
    )


def test_report_contract(tmp_path: Path) -> None:
    assert REPORT_COLUMNS == [
        "row_key", "course", "file", "line", "section", "item", "occ", "word", "pos",
        "grammar", "root", "gloss", "sentence", "translation", "check", "bucket",
        "dpd_readings",
    ]  # fmt: skip
    row = mk_row("gacchati", "verb", "pr.1st.sg")
    assert row_key(row) == "bpc/5_class.md/main/3/gacchati/1"
    out = tmp_path / "r.tsv"
    write_report(classify_row(row, make_db(), "tag"), out)
    lines = out.read_text(encoding="utf-8").splitlines()
    assert lines[0].split("\t") == REPORT_COLUMNS
    cols = lines[1].split("\t")
    assert len(cols) == len(REPORT_COLUMNS)
    assert cols[0] == "bpc/5_class.md/main/3/gacchati/1"
    assert cols[-2:] == ["IMPOSSIBLE", "gacchati verb pr 3rd sg"]


def example_buckets(word: str, pos: str, gram: str, sentence: str) -> list[str]:
    row = mk_row(word, pos, gram)
    row.sentence = sentence
    return [
        f.bucket for f in classify_row(row, make_db(), "tag") if f.check == "example"
    ]


def test_example_matches_kallam_pair_and_rejects_others() -> None:
    assert example_matches(KALLAM_KEY, KALLAM_DPD)
    assert example_matches(KALLAM_DPD, KALLAM_KEY)
    assert not example_matches("kāyassa bhedā", "kāyassa bhedā param maraṇā apāyaṃ")
    assert not example_matches(KALLAM_KEY, "viññāṇaṃ na tumhākaṃ, taṃ pajahatha.")
    assert example_coverage("a b c d", "x a b c d y") == 1.0


def test_example_conflict_when_key_disagrees_with_quoting_headword() -> None:
    assert example_buckets("kallaṃ", "adj", "nt.nom.sg", KALLAM_KEY) == [
        "EXAMPLE-CONFLICT"
    ]


def test_example_agreement_gives_no_conflict() -> None:
    assert example_buckets("kallaṃ", "ind", "-", KALLAM_KEY) == []


def test_example_conflict_needs_matching_sentence() -> None:
    sent = "viññāṇaṃ na tumhākaṃ, taṃ pajahatha."
    assert example_buckets("kallaṃ", "adj", "nt.nom.sg", sent) == []


def test_example_conflict_reports_example_headword_reading() -> None:
    row = mk_row("kallaṃ", "adj", "nt.nom.sg")
    row.sentence = KALLAM_KEY
    f = next(f for f in classify_row(row, make_db(), "tag") if f.check == "example")
    assert [str(r) for r in f.readings] == ["kallaṃ ind"]


def test_strip_item_marks_cases() -> None:
    assert strip_item_marks("APA 3 (simpl) x y z w") == "x y z w"
    assert strip_item_marks("DNa2.3 therī ca") == "therī ca"
    assert strip_item_marks("yaṃ aniccaṃ dukkhaṃ") == "yaṃ aniccaṃ dukkhaṃ"


def test_example_coverage_ignores_item_marks() -> None:
    dpd = "so imameva kāyaṃ vivekajena pītisukhena paripūreti sukhena"
    plain = "so imameva kāyaṃ vivekajena pītisukhena paripūreti"
    assert example_coverage("(simpl) " + plain, dpd) == example_coverage(plain, dpd)
    assert example_coverage("(simpl) " + plain, dpd) == 1.0
    assert (
        example_coverage(
            "UD-a 43 ahaṃ te aparimitaṃ dhanaṃ dassāmi",
            "ahaṃ te aparimitaṃ dhanaṃ dassāmi buddho na buddho",
        )
        == 1.0
    )


def test_parse_tag_keeps_a_leading_reflexive_marker() -> None:
    tag = parse_tag("reflx.opt.1st.sg", "tag")
    assert tag is not None and tag.reflx and tag.tense == "opt"
    plain = parse_tag("opt.1st.sg", "tag")
    assert plain is not None and not plain.reflx


def test_course_gate_flags_braces() -> None:
    assert pos_problems("noun{bogus}") == ["noun{bogus}"]
    assert grammar_problems("masc.nom.sg{: .x }") == ["masc.nom.sg{: .x }"]
    assert stray_problems("{fqz}", "pali")
    assert dpd_check.strip_annotations("noun{bogus}") == "noun"
