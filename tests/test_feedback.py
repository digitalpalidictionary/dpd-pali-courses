"""Tests for kamma/edits/scripts/feedback.py on made-up answers; nothing here goes online."""

import csv
import fcntl
import hashlib
import io
import os
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from urllib.error import HTTPError, URLError

import pytest

from kamma.edits.scripts import feedback

COURSES = [
    "Timestamp",
    "Name",
    "Email",
    "Which Course?",
    "Which page?\nFill it manually if it’s empty, or keep autofill.",
    "What needs to be corrected?",
    "Please provide additional references or links to support your suggestions.",
    "Column 7",
]
SBS = [
    "Timestamp",
    "Name",
    "Which Tool",
    "What is your suggestion to correct it?",
    "What is the question?",
    "Email",
    "Update date (Autofilled)",
    "Most Common Pāli Roots",
    "",
]
VOCAB = [
    "Timestamp",
    "Name",
    "",
    "What is the headword?",
    "What section is the problem in?",
    "What is your suggestion to correct it?",
    "Can you provide reasons or reference from other sources?",
    "Do you have any other comments or suggestions?",
    "[DO NOT CHANGE] type",
    "Email",
]
PAT = [
    "Timestamp",
    "What is the headword?",
    "What section is the problem in?",
    "What is your suggestion to correct it?",
    "Can you provide reasons or reference from other sources?",
    "Name",
    "Email",
    "[DO NOT CHANGE] Version",
    "comment",
    "",
]
RUS = [
    "Timestamp",
    "Имя",
    "Слово на Пали",
    "В каком разделе ошибка?",
    "Какие ваши предложения?",
    "По возможности укажите причины или ссылку на источник.",
    "Дополнительные комментарии или предложения.",
    "[не нужно заполнять] Версия",
    "Email address",
]
HEADINGS = {"courses": COURSES, "sbs": SBS, "vocab": VOCAB, "pat": PAT, "rus": RUS}
ADDRESS = "https://sheets.invalid/secret-{}"


def row(sheet: str, *values: str, **named: str) -> list[str]:
    """A row of a sheet: `named` maps the start of a heading to its cell."""
    headings = HEADINGS[sheet]
    cells = [""] * len(headings)
    for i, value in enumerate(values):
        cells[i] = value
    for start, value in named.items():
        cells[next(i for i, h in enumerate(headings) if h.startswith(start))] = value
    return cells


def course(when: str = "06/01/2026 14:03:22", **named: str) -> list[str]:
    cells = row("courses", when, "Ann Sample", "ann@example.org", "BPC", **named)
    cells[4] = cells[4] or "bpc_key/1_class"
    cells[5] = named.get("What", "a wrong ending")
    return cells


def sbs(tool: str, when: str = "9/30/2026 9:05:00", **named: str) -> list[str]:
    cells = row("sbs", when, "Bo Sample", tool, "fix this", "card front")
    for start, value in named.items():
        cells[next(i for i, h in enumerate(SBS) if h.startswith(start))] = value
    return cells


def vocab(kind: str, when: str = "06/01/2026 10:00:00", text: str = "fix") -> list[str]:
    cells = row("vocab", when, "Cy Sample")
    cells[3], cells[5], cells[8] = "dhamma", text, kind
    return cells


def pat(when: str = "9/30/2026 11:00:00") -> list[str]:
    return row("pat", when, "sīla", "Meaning", "say virtue")


def rus(when: str = "06/01/2026 12:00:00") -> list[str]:
    cells = row("rus", when, "Дея Пример", "citta", "Значение", "ум")
    cells[8] = "dee@example.org"
    return cells


@dataclass
class Online:
    """Stands in for the network: one list of rows per sheet, or an error to raise."""

    repo: Path
    rows: dict[str, list[list[str]]] = field(default_factory=dict)
    raw: dict[str, bytes | Exception] = field(default_factory=dict)
    headings: dict[str, list[str]] = field(default_factory=dict)
    timeouts: list[float] = field(default_factory=list)

    def urlopen(self, url: str, timeout: float) -> io.BytesIO:
        self.timeouts.append(timeout)
        name = url.rsplit("-", 1)[1]
        if name in self.raw:
            answer = self.raw[name]
            if isinstance(answer, Exception):
                raise answer
            return io.BytesIO(answer)
        out = io.StringIO()
        writer = csv.writer(out)
        writer.writerow(self.headings.get(name, HEADINGS[name]))
        writer.writerows(self.rows.get(name, []))
        return io.BytesIO(out.getvalue().encode("utf-8-sig"))


@pytest.fixture
def online(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Online:
    (tmp_path / "kamma/edits").mkdir(parents=True)
    env = [f"{s.env}={ADDRESS.format(s.name)}" for s in feedback.SHEETS]
    (tmp_path / ".env").write_text("\n".join(env) + "\n", encoding="utf-8")
    fake = Online(tmp_path)
    monkeypatch.setattr(feedback, "urlopen", fake.urlopen)
    return fake


def run(online: Online, *argv: str) -> int:
    return feedback.main(list(argv), repo=online.repo)


def rows(online: Online) -> dict[str, dict]:
    return {r["id"]: r for r in feedback.read_file(online.repo)}


def data(online: Online) -> bytes:
    return (online.repo / feedback.FILE).read_bytes()


def shown(capsys: pytest.CaptureFixture[str]) -> str:
    """The output as one line, so that the wrapping of the printer does not matter."""
    return " ".join(capsys.readouterr().out.split())


def one_of_each(online: Online) -> None:
    online.rows = {
        "courses": [course()],
        "sbs": [sbs("Other")],
        "vocab": [vocab("CLASS-06-29")],
        "pat": [pat()],
        "rus": [rus()],
    }


# ---------- update ----------


def test_first_import_takes_all_five_sheets(
    online: Online, capsys: pytest.CaptureFixture[str]
) -> None:
    one_of_each(online)
    assert run(online, "update") == 0
    assert {(r["id"], r["repo"]) for r in rows(online).values()} == {
        ("courses-2026-01-06T14:03:22", "pali"),
        ("sbs-2026-09-30T09:05:00", "sbs"),
        ("vocab-2026-01-06T10:00:00", "pali"),
        ("pat-2026-09-30T11:00:00", "sbs"),
        ("rus-2026-01-06T12:00:00", "dpd"),
    }
    assert "new rows: pali 2, sbs 2, dpd 1" in shown(capsys)
    assert online.timeouts == [30] * 5


def test_second_run_leaves_the_file_byte_identical(online: Online) -> None:
    one_of_each(online)
    run(online, "update")
    first = data(online)
    assert run(online, "update") == 0
    assert data(online) == first
    assert not (online.repo / feedback.BACKUPS).exists() or not list(
        (online.repo / feedback.BACKUPS).glob("feedback_*")
    )


def test_marks_notes_and_a_changed_repo_survive_an_update(online: Online) -> None:
    online.rows = {"courses": [course()]}
    run(online, "update")
    key = "courses-2026-01-06T14:03:22"
    assert run(online, "mark", key, "no", "--repo", "dpd", "--note", "kept") == 0
    online.rows = {
        "courses": [course(What="changed in the sheet"), course("07/01/2026 1:00:00")]
    }
    assert run(online, "update") == 0
    kept = rows(online)[key]
    assert (kept["done"], kept["repo"], kept["note"]) == ("no", "dpd", "kept")
    assert kept["correction"] == "a wrong ending"
    assert len(rows(online)) == 2


def test_every_filled_cell_is_in_the_file(online: Online) -> None:
    filled = [f"cell {i}" for i in range(len(VOCAB))]
    filled[0] = "06/01/2026 10:00:00"
    online.rows = {"vocab": [filled]}
    run(online, "update")
    (stored,) = rows(online).values()
    text = "\n".join(stored.values())
    assert all(cell in text for cell in filled[1:])


def test_name_and_email_are_only_in_sender(online: Online) -> None:
    one_of_each(online)
    run(online, "update")
    for stored in rows(online).values():
        rest = "".join(v for k, v in stored.items() if k != "sender")
        assert "Sample" not in rest and "Пример" not in rest and "@" not in rest
    assert rows(online)["courses-2026-01-06T14:03:22"]["sender"] == (
        "Ann Sample, ann@example.org"
    )
    assert rows(online)["rus-2026-01-06T12:00:00"]["sender"] == (
        "Дея Пример, dee@example.org"
    )


def test_a_new_column_and_one_without_a_heading_land_in_details(online: Online) -> None:
    online.headings["pat"] = [*PAT, "A new question"]
    online.rows = {"pat": [[*pat()[:-1], "various reading", "new answer"]]}
    run(online, "update")
    (stored,) = rows(online).values()
    assert stored["details"].splitlines() == [
        "What section is the problem in?: Meaning",
        "remark: various reading",
        "A new question: new answer",
    ]


def test_line_breaks_tabs_and_quotes_round_trip(online: Online) -> None:
    text = 'first "line"\nsecond\tline\r\nthird\rfourth'
    online.rows = {"courses": [course(What=text)]}
    run(online, "update")
    (key,) = rows(online)
    run(online, "mark", key, "yes")
    assert rows(online)[key]["correction"] == text


def test_answers_with_one_time_are_numbered_also_past_a_left_out_row(
    online: Online,
) -> None:
    online.rows = {"pat": [pat(), pat(), pat()]}
    online.rows["pat"][1][3] = ""
    run(online, "update")
    base = "pat-2026-09-30T11:00:00"
    assert list(rows(online)) == [base, f"{base}-3"]
    online.rows["pat"][1][3] = "filled in later"
    run(online, "update")
    assert list(rows(online)) == [base, f"{base}-3", f"{base}-2"]


@pytest.mark.parametrize(
    ("sheet", "when", "day"),
    [
        ("sbs", "9/30/2026 9:05:00", "2026-09-30"),
        ("pat", "06/01/2026 9:05:00", "2026-06-01"),
        ("courses", "06/01/2026 09:05:00", "2026-01-06"),
        ("vocab", "06/01/2026 09:05:00", "2026-01-06"),
        ("rus", "06/01/2026 09:05:00", "2026-01-06"),
    ],
)
def test_each_sheet_has_its_date_form(
    online: Online, sheet: str, when: str, day: str
) -> None:
    made = {
        "sbs": sbs("Other", when),
        "pat": pat(when),
        "courses": course(when),
        "vocab": vocab("SBS", when),
        "rus": rus(when),
    }
    online.rows = {sheet: [made[sheet]]}
    run(online, "update")
    assert list(rows(online)) == [f"{sheet}-{day}T09:05:00"]


def test_a_time_with_only_the_day_counts_as_midnight(online: Online) -> None:
    online.rows = {"pat": [pat("2022-11-09")]}
    assert run(online, "update") == 0
    assert list(rows(online)) == ["pat-2022-11-09T00:00:00"]


@pytest.mark.parametrize(
    ("tool", "repo"),
    [
        ("Anki Deck Grammar", "pali"),
        ("Anki Deck Grammar Beginner Pāli Course", "pali"),
        ("Anki Deck Grammar Pāli Class", "pali"),
        ("Anki Deck Grammar Pāli Course", "pali"),
        ("SBS Beginner Pāli Course", "pali"),
        ("SBS Intermediate Pāli Course", "pali"),
        ("Most Common Pāli Roots", "pali"),
        ("Other", "sbs"),
        ("A new tool", "dpd"),
    ],
)
def test_each_tool_gets_its_repo(online: Online, tool: str, repo: str) -> None:
    online.rows = {"sbs": [sbs(tool)]}
    run(online, "update")
    (stored,) = rows(online).values()
    assert stored["repo"] == repo


@pytest.mark.parametrize(
    ("kind", "repo"),
    [
        ("CLASS", "pali"),
        ("class-02-01", "pali"),
        ("Vocab", "pali"),
        ("common-roots-26-07-10", "pali"),
        ("Roots", "pali"),
        ("Rootsv", "pali"),
        ("ROOT-PHONETIC-06-29", "pali"),
        ("SBS-02-08-24", "sbs"),
        ("Suttas-02-08-24", "sbs"),
        ("sutta", "sbs"),
        ("DHP-26-06-02", "dpd"),
        ("VIBHANGA-04-20", "dpd"),
        ("GoldenDict 2022-05-10", "dpd"),
        ("Parittas-21-05-24", "dpd"),
        ("paritta", "dpd"),
        ("dpdict.net 2026-01-01", "dpd"),
        ("Anki", "dpd"),
        ("NEW-DECK", "dpd"),
        ("", "dpd"),
    ],
)
def test_each_deck_type_gets_its_repo(online: Online, kind: str, repo: str) -> None:
    online.rows = {"vocab": [vocab(kind)]}
    run(online, "update")
    (stored,) = rows(online).values()
    assert stored["repo"] == repo
    assert ("source unknown" in stored["details"]) is (kind == "")


def test_an_empty_suggestion_is_taken_only_from_the_vocabulary_sheet(
    online: Online, capsys: pytest.CaptureFixture[str]
) -> None:
    one_of_each(online)
    online.rows["vocab"] = [vocab("CLASS", text="")]
    online.rows["pat"][0][3] = ""
    assert run(online, "update") == 0
    ids = list(rows(online))
    assert "vocab-2026-01-06T10:00:00" in ids
    assert not any(i.startswith("pat-") for i in ids)
    assert "pat row 2 left out: empty the correction" in shown(capsys)


@pytest.mark.parametrize(
    ("sheet", "index", "name"),
    [
        ("vocab", 3, "place or headword"),
        ("courses", 4, "place or headword"),
        ("sbs", 2, "tool"),
    ],
)
def test_a_row_with_an_empty_required_cell_is_named_and_left_out(
    online: Online,
    capsys: pytest.CaptureFixture[str],
    sheet: str,
    index: int,
    name: str,
) -> None:
    one_of_each(online)
    online.rows[sheet][0][index] = ""
    assert run(online, "update") == 0
    assert len(rows(online)) == 4
    assert f"{sheet} row 2 left out: empty the {name}" in shown(capsys)


SIGN_IN = b"<!DOCTYPE html><html><body>Sign in</body></html>"
SECRET_ERRORS = [
    URLError("no route to " + ADDRESS.format("pat")),
    TimeoutError("timed out on " + ADDRESS.format("pat")),
    HTTPError(ADDRESS.format("pat"), 401, "no", None, None),  # type: ignore[arg-type]
    ValueError("unknown url type: " + ADDRESS.format("pat")),
]


@pytest.mark.parametrize(
    ("answer", "reason"),
    [
        (SECRET_ERRORS[0], "cannot be downloaded (URLError)"),
        (SECRET_ERRORS[1], "cannot be downloaded (TimeoutError)"),
        (SECRET_ERRORS[2], "cannot be downloaded (HTTPError 401)"),
        (SECRET_ERRORS[3], "cannot be downloaded (ValueError)"),
        (SIGN_IN, "a web page instead of CSV"),
        (b"", "the download is empty"),
        (b"Timestamp,Name,Email\r\n", "no column `What is the headword?"),
        (",".join(PAT).replace("Email", "Mail").encode(), "no column `Email"),
        (
            (",".join(PAT) + "\r\nyesterday,sila,x,y,,,,,,\r\n").encode(),
            "row 2: unreadable time",
        ),
    ],
)
def test_a_sheet_that_fails_is_named_and_the_others_go_in(
    online: Online,
    capsys: pytest.CaptureFixture[str],
    answer: bytes | Exception,
    reason: str,
) -> None:
    one_of_each(online)
    online.raw["pat"] = answer
    assert run(online, "update") == 1
    assert len(rows(online)) == 4
    output = shown(capsys)
    assert f"pat: {reason}" in output
    assert "secret" not in output and "sheets.invalid" not in output


def test_a_missing_key_is_a_failed_sheet(
    online: Online, capsys: pytest.CaptureFixture[str]
) -> None:
    one_of_each(online)
    env = online.repo / ".env"
    env.write_text(env.read_text(encoding="utf-8").replace("FEEDBACK_RUS", "OTHER"))
    assert run(online, "update") == 1
    assert len(rows(online)) == 4
    assert "rus: FEEDBACK_RUS_URL is not in .env" in shown(capsys)


def test_a_failed_sheet_keeps_its_old_rows(online: Online) -> None:
    one_of_each(online)
    run(online, "update")
    before = data(online)
    online.raw["pat"] = SIGN_IN
    assert run(online, "update") == 1
    assert data(online) == before


def test_only_the_newest_20_copies_are_kept(online: Online) -> None:
    online.rows = {"courses": [course()]}
    run(online, "update")
    (key,) = rows(online)
    other = online.repo / feedback.BACKUPS
    other.mkdir(parents=True, exist_ok=True)
    (other / "sbs_backup.json").write_text("{}")
    (other / "feedback_by_hand.tsv").write_text("mine")
    before = b""
    for number in range(25):
        before = data(online)
        run(online, "mark", key, "open", "--note", f"n{number}")
    copies = sorted(other.glob("feedback_2*.tsv"))
    assert len(copies) == 20
    assert copies[-1].read_bytes() == before
    assert (other / "sbs_backup.json").exists()
    assert (other / "feedback_by_hand.tsv").exists()


# ---------- list ----------


def test_list_shows_open_rows_by_repo_with_their_text(
    online: Online, capsys: pytest.CaptureFixture[str]
) -> None:
    one_of_each(online)
    online.rows["courses"] = [
        course(),
        course(
            "07/01/2026 1:00:00",
            What="[/x] odd",
            **{"Which page": "the page about [verbs]"},
        ),
    ]
    (online.repo / "docs/bpc_key").mkdir(parents=True)
    (online.repo / "docs/bpc_key/1_class.md").write_text("x")
    run(online, "update")
    run(online, "mark", "vocab-2026-01-06T10:00:00", "yes")
    capsys.readouterr()
    assert run(online, "list") == 0
    output = shown(capsys)
    assert "pali | courses | bpc_key/1_class courses-" in output
    assert "pali | courses | the page about [verbs] [no such page]" in output
    assert "correction: [/x] odd" in output
    assert "details: Which Course?: BPC" in output
    assert "vocab-" not in output
    assert "Sample" not in output and "@" not in output
    assert "pali: 2 open sbs: 2 open dpd: 1 open" in output


def test_list_all_sender_and_one_repo(
    online: Online, capsys: pytest.CaptureFixture[str]
) -> None:
    one_of_each(online)
    run(online, "update")
    run(online, "mark", "vocab-2026-01-06T10:00:00", "yes")
    capsys.readouterr()
    run(online, "list", "pali", "--all", "--sender")
    output = shown(capsys)
    assert "vocab-2026-01-06T10:00:00 [yes]" in output
    assert "sender: Ann Sample, ann@example.org" in output
    assert "rus-" not in output
    assert output.endswith("pali: 1 open, 1 yes, 0 no")


def test_list_count_gives_one_line_per_repo(
    online: Online, capsys: pytest.CaptureFixture[str]
) -> None:
    one_of_each(online)
    run(online, "update")
    capsys.readouterr()
    run(online, "list", "--count")
    assert capsys.readouterr().out.splitlines() == [
        "pali: 2 open",
        "sbs: 2 open",
        "dpd: 1 open",
    ]


def test_the_printer_writes_no_log_file() -> None:
    assert feedback.pr.logger is None


def test_a_broken_hand_edit_is_reported_and_left_alone(
    online: Online, capsys: pytest.CaptureFixture[str]
) -> None:
    online.rows = {"courses": [course()]}
    run(online, "update")
    path = online.repo / feedback.FILE
    path.write_bytes(data(online).replace(b"\tpali\t", b"\tpaali\t"))
    before = data(online)
    assert run(online, "update") == 1
    assert run(online, "list") == 1
    assert data(online) == before
    assert "broken row ending on line 2" in shown(capsys)


# ---------- mark ----------


def test_mark_takes_several_ids_and_shows_old_and_new(
    online: Online, capsys: pytest.CaptureFixture[str]
) -> None:
    one_of_each(online)
    run(online, "update")
    before = rows(online)
    keys = ["courses-2026-01-06T14:03:22", "rus-2026-01-06T12:00:00"]
    capsys.readouterr()
    assert run(online, "mark", *keys, "yes", "--note", "first") == 0
    assert "done open → yes, note added" in shown(capsys)
    assert (
        run(online, "mark", keys[0], "open", "--repo", "sbs", "--note", "second") == 0
    )
    assert "done yes → open, repo pali → sbs, note added" in shown(capsys)
    after = rows(online)
    assert after[keys[0]] == before[keys[0]] | {"repo": "sbs", "note": "first; second"}
    assert after[keys[1]] == before[keys[1]] | {"done": "yes", "note": "first"}
    assert after["pat-2026-09-30T11:00:00"] == before["pat-2026-09-30T11:00:00"]


def test_mark_with_an_unknown_id_writes_nothing(
    online: Online, capsys: pytest.CaptureFixture[str]
) -> None:
    online.rows = {"courses": [course()]}
    run(online, "update")
    (key,) = rows(online)
    before = data(online)
    assert run(online, "mark", key, "courses-1999", "yes") == 1
    assert data(online) == before
    assert "unknown id: courses-1999" in shown(capsys)


def test_mark_that_changes_nothing_writes_nothing(online: Online) -> None:
    online.rows = {"courses": [course()]}
    run(online, "update")
    (key,) = rows(online)
    assert run(online, "mark", key, "open") == 0
    assert not list((online.repo / feedback.BACKUPS).glob("feedback_*"))


# ---------- processes ----------


def linked_call(online: Online, tmp_path: Path) -> list[str]:
    """A copy of the script in the made-up repo, called through a linked scripts folder of another one."""
    real = online.repo / "kamma/edits/scripts"
    real.mkdir(parents=True)
    shutil.copy(feedback.__file__, real / "feedback.py")
    other = tmp_path / "other/kamma/edits"
    other.mkdir(parents=True)
    (other / "scripts").symlink_to(real)
    return [sys.executable, str(other / "scripts/feedback.py")]


def start(command: list[str], cwd: Path, *args: str) -> subprocess.Popen:
    root = Path(__file__).resolve().parents[1]
    return subprocess.Popen(
        [*command, *args],
        cwd=cwd,
        env=os.environ | {"PYTHONPATH": str(root)},
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )


def test_a_call_through_a_linked_folder_works_on_the_real_file(
    online: Online, tmp_path: Path
) -> None:
    online.rows = {"courses": [course()]}
    run(online, "update")
    (key,) = rows(online)
    command = linked_call(online, tmp_path)
    process = start(command, tmp_path / "other", "mark", key, "yes")
    process.communicate(timeout=30)
    assert process.returncode == 0
    assert rows(online)[key]["done"] == "yes"
    assert not (tmp_path / "other" / feedback.FILE).exists()


def test_two_processes_that_mark_at_once_both_keep_their_mark(
    online: Online, tmp_path: Path
) -> None:
    online.rows = {"courses": [course(), course("07/01/2026 1:00:00")]}
    run(online, "update")
    keys = list(rows(online))
    command = linked_call(online, tmp_path)
    before = hashlib.sha256(data(online)).hexdigest()
    with open(online.repo / feedback.LOCK, "a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        processes = [start(command, tmp_path, "mark", key, "yes") for key in keys]
        time.sleep(2)
        assert [p.poll() for p in processes] == [None, None]
        assert hashlib.sha256(data(online)).hexdigest() == before
    for process in processes:
        process.communicate(timeout=30)
        assert process.returncode == 0
    assert [r["done"] for r in rows(online).values()] == ["yes", "yes"]


# ---------- add ----------


def add(online: Online, monkeypatch: pytest.MonkeyPatch, text: str, *argv: str) -> int:
    monkeypatch.setattr(sys, "stdin", io.StringIO(text))
    return run(online, "add", *argv)


def test_add_puts_a_note_at_the_end_as_an_open_row(
    online: Online, monkeypatch: pytest.MonkeyPatch
) -> None:
    one_of_each(online)
    run(online, "update")
    before = rows(online)
    text = 'fix `this` $HOME "quoted"\n\tsecond line'
    assert add(online, monkeypatch, f"{text}\n", "dpd", "--place", "sīla") == 0
    after = rows(online)
    assert list(after)[:-1] == list(before)
    assert all(after[i] == before[i] for i in before)
    new = list(after.values())[-1]
    assert new["id"].startswith("note-")
    assert (new["repo"], new["place"], new["correction"]) == ("dpd", "sīla", text)
    assert not any(new[c] for c in ["details", "sender", "done", "note"])
    assert run(online, "update") == 0
    assert rows(online) == after


def test_add_twice_gives_one_row_and_two_notes_get_two_ids(
    online: Online, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    assert add(online, monkeypatch, "one", "sbs") == 0
    before = data(online)
    assert add(online, monkeypatch, "one", "sbs") == 0
    assert data(online) == before
    assert "already in the file" in shown(capsys)
    assert add(online, monkeypatch, "two", "sbs") == 0
    assert add(online, monkeypatch, "one", "sbs", "--place", "x") == 0
    assert len(rows(online)) == 3


def test_add_without_text_writes_nothing(
    online: Online, monkeypatch: pytest.MonkeyPatch
) -> None:
    assert add(online, monkeypatch, " \n", "pali") == 1
    assert not (online.repo / feedback.FILE).exists()


def test_add_keeps_copies_of_the_pictures(
    online: Online, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    pictures = [tmp_path / "New Note.PNG", tmp_path / "b.jpg"]
    for i, picture in enumerate(pictures):
        picture.write_bytes(bytes([i, 1, 2]))
    names = [str(picture) for picture in pictures]
    argv = ["pali", "--details", "shows a table", "--image", *names]
    assert add(online, monkeypatch, "see picture", *argv) == 0
    new = list(rows(online).values())[-1]
    first, *lines = new["details"].split("\n")
    assert first == "shows a table"
    copies = [online.repo / line.removeprefix("picture: ") for line in lines]
    assert [c.read_bytes() for c in copies] == [p.read_bytes() for p in pictures]
    assert [c.suffix for c in copies] == [".png", ".jpg"]


def test_add_with_a_missing_picture_writes_nothing(
    online: Online, monkeypatch: pytest.MonkeyPatch
) -> None:
    assert add(online, monkeypatch, "text", "pali", "--image", "nowhere.png") == 1
    assert not (online.repo / feedback.FILE).exists()


def test_add_takes_a_new_note_that_has_the_text_of_an_old_one(
    online: Online, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    a, b = tmp_path / "a.png", tmp_path / "b.png"
    a.write_bytes(b"a")
    b.write_bytes(b"b")
    text = "see picture"
    calls = [
        ["pali", "--image", str(a)],
        ["pali", "--image", str(b)],
        ["pali", "--image", str(a), str(b)],
        ["pali", "--details", "another day", "--image", str(a)],
        ["pali"],
    ]
    for argv in calls:
        assert add(online, monkeypatch, text, *argv) == 0
    assert len(rows(online)) == len(calls)
    before = data(online)
    for argv in calls:
        assert add(online, monkeypatch, text, *argv) == 0
    assert data(online) == before


def test_a_missing_file_with_copies_is_not_taken_for_a_first_run(
    online: Online, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    one_of_each(online)
    run(online, "update")
    assert add(online, monkeypatch, "one", "sbs") == 0
    (online.repo / feedback.FILE).unlink()
    capsys.readouterr()
    assert run(online, "update") == 1
    assert "Restore the newest one" in " ".join(shown(capsys).split())
    assert not (online.repo / feedback.FILE).exists()


def test_mark_adds_the_same_note_only_once(online: Online) -> None:
    one_of_each(online)
    run(online, "update")
    name = next(iter(rows(online)))
    run(online, "mark", name, "yes", "--note", "done")
    before = data(online)
    run(online, "mark", name, "yes", "--note", "done")
    assert data(online) == before
    run(online, "mark", name, "yes", "--note", "more")
    assert rows(online)[name]["note"] == "done; more"
