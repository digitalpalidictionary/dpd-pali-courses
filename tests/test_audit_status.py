"""Tests for kamma/improve/scripts/audit_status.py on small git repos made in a temporary folder."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from kamma.improve.scripts import audit_status
from kamma.improve.scripts.audit_status import (
    IDEAS,
    LESSONS,
    LOG,
    SUGGESTIONS,
    next_lines,
    read_state,
    sibling_lines,
    status_lines,
)

PROGRAM = Path(audit_status.__file__)
CODE = "print(1)\n"


@pytest.fixture(autouse=True)
def no_git_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    """Inside a git hook these variables would point the test repos at the real one."""
    for name in list(os.environ):
        if name.startswith("GIT_"):
            monkeypatch.delenv(name)


def git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=root, stdout=subprocess.PIPE, text=True, check=True
    ).stdout


def write(root: Path, path: str, text: str) -> None:
    file = root / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text, encoding="utf-8")


def commit(root: Path, files: dict[str, str], message: str = "files") -> None:
    for path, text in files.items():
        write(root, path, text)
    git(root, "add", "--all")
    git(root, "commit", "-q", "-m", message)


def make_repo(root: Path, files: dict[str, str]) -> Path:
    root.mkdir(parents=True)
    git(root, "init", "-q")
    git(root, "config", "user.name", "Test")
    git(root, "config", "user.email", "test@example.com")
    git(root, "config", "commit.gpgsign", "false")
    commit(root, files)
    return root.resolve()


def version(root: Path, path: str) -> str:
    return git(root, "rev-parse", f"HEAD:{path}")[:10]


def log_line(path: str, audited: str, result: str = "passed") -> str:
    return f"2027-01-01 | {path} | {result} | note | {audited}\n"


def suggestion(audited: str, **fields: str) -> str:
    header = {
        "Version": audited,
        "Kind": "change",
        "Summary": "shorter",
        "Behaviour": "same",
        "Live run": "none",
    } | fields
    lines = [f"{key}: {value}" for key, value in header.items() if value]
    return "\n".join([*lines, "", "## What it does", "Version: not a header", ""])


def waiting(root: Path, home: Path | None = None) -> list[str]:
    return [script.path for script in read_state(root, home or root).waiting]


def test_which_files_are_scripts(tmp_path: Path) -> None:
    root = make_repo(
        tmp_path / "repo",
        {
            "scripts/a.py": CODE,
            "scripts/b.sh": CODE,
            "scripts/command": "#!/bin/sh\n",
            "Makefile": "all:\n",
            "notes.md": CODE,
            "empty.py": "",
            "tests/test_a.py": CODE,
            "archive/old.py": CODE,
            "scripts/archive/old.py": CODE,
            "kamma/archive/old.py": CODE,
            "kamma/threads/draft.py": CODE,
        },
    )
    (root / "link.py").symlink_to("scripts/a.py")
    commit(root, {})
    assert waiting(root) == ["scripts/a.py", "scripts/b.sh", "scripts/command"]


def test_changed_script_waits_again(tmp_path: Path) -> None:
    root = make_repo(tmp_path / "repo", {"a.py": CODE, "b.py": CODE + CODE})
    first = version(root, "a.py")
    archived = log_line("b.py", "-", "archived")
    write(root, LOG, log_line("a.py", first) + archived)
    assert waiting(root) == ["b.py"]

    write(root, "a.py", "print(2)\n")
    assert "In work, left out: a.py" in status_lines(read_state(root, root))
    assert waiting(root) == ["b.py"]

    commit(root, {})
    # Never reviewed ones come first.
    assert waiting(root) == ["b.py", "a.py"]
    older = log_line("a.py", "0000000000") + log_line("a.py", first)
    write(root, LOG, older + log_line("b.py", version(root, "b.py")))
    assert next_lines(read_state(root, root)) == [
        "Script: a.py",
        f"Version: {version(root, 'a.py')}",
        f"Audited before: {first}",
        "Lines: 1",
        f"Suggestion file: {SUGGESTIONS}/a.py.md",
    ]


def test_staged_changes_are_in_work(tmp_path: Path) -> None:
    root = make_repo(tmp_path / "repo", {"a.py": CODE, "b.py": CODE, "old.py": CODE})
    write(root, "a.py", "print(2)\n")
    git(root, "add", "a.py")
    git(root, "mv", "old.py", "new.py")
    assert waiting(root) == ["b.py"]


def test_what_the_owner_sees_of_a_suggestion(tmp_path: Path) -> None:
    names = ["archive", "ask", "maybe"]
    root = make_repo(tmp_path / "repo", {f"{name}.py": CODE for name in names})
    now = version(root, "ask.py")
    only_three = {"Kind": "archive", "Behaviour": "", "Live run": ""}
    order = {"Behaviour": "same, but a new order", "Live run": "ask, writes to Anki"}
    write(root, f"{SUGGESTIONS}/archive.py.md", suggestion(now, **only_three))
    write(root, f"{SUGGESTIONS}/ask.py.md", suggestion(now, **order))
    unknown = suggestion(now, **{"Live run": "maybe"})
    write(root, f"{SUGGESTIONS}/maybe.py.md", unknown)
    write(root, "ask.py", "print(2)\n")

    assert status_lines(read_state(root, root)) == [
        "Saved suggestions: 2",
        "  1. archive.py: archive: shorter",
        "  2. ask.py: shorter",
        "     Behaviour: same, but a new order",
        "     Live run: ask, writes to Anki",
        "     In work: the script has changes that are not committed",
        "Scripts waiting for the audit: 1 (1 lines)",
        "In work, left out: ask.py",
        f'Invalid: {SUGGESTIONS}/maybe.py.md: the line "Live run:" must begin with '
        "none, run, ask, never",
    ]


def test_states_of_a_suggestion(tmp_path: Path) -> None:
    names = ["ready", "old", "failed", "bad", "done"]
    root = make_repo(tmp_path / "repo", {f"scripts/{name}.py": CODE for name in names})
    now = version(root, "scripts/ready.py")
    files = {
        "ready": suggestion(now, Behaviour="new message", Approved="yes"),
        "old": suggestion("0000000000"),
        "failed": suggestion("failed"),
        "bad": suggestion(now, Summary=""),
        "done": suggestion(now),
        "gone": suggestion(now),
    }
    for name, text in files.items():
        write(root, f"{SUGGESTIONS}/scripts__{name}.py.md", text)
    write(root, LOG, log_line("scripts/done.py", now))
    write(root, IDEAS, "# Ideas\n\n- one idea\n")

    state = read_state(root, root)
    assert [script.path for script in state.waiting] == [
        "scripts/bad.py",
        "scripts/failed.py",
        "scripts/old.py",
    ]
    assert status_lines(state) == [
        "Saved suggestions: 1",
        "  1. scripts/ready.py: shorter",
        "     Approved: yes",
        "     Behaviour: new message",
        "Ideas for later: 1",
        "  2. one idea",
        "Scripts waiting for the audit: 3 (3 lines)",
        "Back to the audit: scripts/failed.py (came back)",
        "Back to the audit: scripts/old.py (the script has changed)",
        f'Invalid: {SUGGESTIONS}/scripts__bad.py.md: no line "Summary:"',
        f"Leftover: {SUGGESTIONS}/scripts__done.py.md",
        f"Leftover: {SUGGESTIONS}/scripts__gone.py.md",
    ]


def test_counting_the_lessons(tmp_path: Path) -> None:
    root = make_repo(tmp_path / "repo", {"a.py": CODE})

    def lessons(text: str) -> str:
        write(root, LESSONS, f"# Lessons\n\n{text}")
        return status_lines(read_state(root, root))[-1]

    assert lessons("- one\n- two, again 2027-01-02\n") == "Lessons about this skill: 3"
    assert "recommended" in lessons("- one\n" * 5)
    assert "1 serious (recommended" in lessons("- **Serious:** lost a file\n")


GUIDE = "kamma/improve/guide.md"
SENT = "improve\n\nSibling: sent"


def change(root: Path, path: str, message: str) -> str:
    """Commit a change of this file; return the short name of the commit."""
    old = (root / path).read_text(encoding="utf-8") if (root / path).is_file() else ""
    commit(root, {path: f"{old}more\n"}, message)
    return git(root, "rev-parse", "--short", "HEAD").strip()


def test_forgotten_changes_of_the_skill_are_named(tmp_path: Path) -> None:
    root = make_repo(tmp_path / "repo", {GUIDE: "before the rule\n"})
    assert sibling_lines(root) == []
    change(root, GUIDE, SENT)
    change(root, GUIDE, "improve\n\nSibling: nothing, only for this repo")
    for path in (LOG, IDEAS, LESSONS, f"{SUGGESTIONS}/a.py.md", "a.py"):
        change(root, path, "no change of the skill")
    assert sibling_lines(root) == []
    first = change(root, GUIDE, "forgotten guide")
    second = change(root, ".claude/skills/pipeline-improvement/SKILL.md", "its start")
    assert sibling_lines(root) == [
        f"Not passed on to the other skill: {first} forgotten guide",
        f"Not passed on to the other skill: {second} its start",
    ]
    change(root, LOG, f"audit\n\nSibling: sent, also {first}")
    assert sibling_lines(root) == [
        f"Not passed on to the other skill: {second} its start"
    ]


def test_what_waits_in_the_other_skill(tmp_path: Path) -> None:
    root = make_repo(tmp_path / "courses", {GUIDE: "text\n"})
    change(root, GUIDE, SENT)
    late = change(root, GUIDE, "passed on, not recorded yet")
    write(
        root,
        audit_status.OTHER_LESSONS,
        "# Lessons\n\n- 2027-01-05, apply.md, step 3: its own lesson\n"
        f"- 2027-01-05, from courses {late}, adapt: one\n"
        "- 2027-01-05, from courses 1234567, answer to 89abcde: dropped, two\n",
    )
    assert sibling_lines(root) == ["Waiting in the other skill: 2"]
    write(root, audit_status.OTHER_LESSONS, "# Lessons\n")
    assert sibling_lines(root) == [
        f"Not passed on to the other skill: {late} passed on, not recorded yet"
    ]


def test_started_through_a_folder_link(tmp_path: Path) -> None:
    scripts = "kamma/improve/scripts"
    home = make_repo(
        tmp_path / "courses", {"tools/equal.py": CODE, "tools/differs.py": CODE}
    )
    (home / scripts).mkdir(parents=True)
    shutil.copy(PROGRAM, home / scripts)
    commit(home, {})
    sibling = make_repo(
        tmp_path / "study",
        {"tools/equal.py": CODE, "tools/differs.py": "print(2)\n", "own.py": CODE},
    )
    (sibling / "kamma/improve").mkdir(parents=True)
    (sibling / scripts).symlink_to(home / scripts)
    commit(sibling, {})

    def start(root: Path, *args: str) -> str:
        return subprocess.run(
            [sys.executable, str(root / scripts / PROGRAM.name), *args],
            cwd=root,
            stdout=subprocess.PIPE,
            text=True,
            check=True,
        ).stdout

    assert waiting(sibling, home) == ["own.py", "tools/differs.py"]
    assert "Script: own.py\n" in start(sibling, "--next")
    assert f"Script: {scripts}/{PROGRAM.name}\n" in start(home, "--next")
    change(home, GUIDE, SENT)
    change(home, GUIDE, "forgotten")
    assert "Not passed on" in start(home)
    assert "Not passed on" not in start(sibling)
