"""Show which scripts of this repo wait for an audit and which saved suggestions wait for the owner.

The program is linked into study-tools. It works on the repo it is started in. The home of the
program is the repo where this file really lies: a script there with the same path and version
is reviewed there, so it is left out here.
"""

import argparse
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

HOME_FOLDER = Path(__file__).resolve().parent
LOG = "kamma/improve/log.md"
SUGGESTIONS = "kamma/improve/suggestions"
IDEAS = "kamma/improve/ideas.md"
# What went wrong with this skill itself. From this number on, the status recommends to improve it.
LESSONS = "kamma/improve/lessons.md"
ENOUGH_LESSONS = 5
AGAIN = re.compile(r"\bagain \d{4}-\d\d-\d\d")
# The skill of the same name in dpd-db. Each commit that changes this skill says in a line
# "Sibling: ..." what was passed on; a later commit can name a forgotten one in such a line.
OTHER_LESSONS = "../dpd-db/kamma/improve/lessons.md"
SKILL_FILES = [
    "kamma/improve",
    ".claude/skills/pipeline-improvement",
    *(f":!{path}" for path in (LOG, IDEAS, LESSONS, SUGGESTIONS)),
]
SIBLING_LINE = re.compile(r"^Sibling: .+", flags=re.MULTILINE)
COMMIT_NAME = re.compile(r"\b[0-9a-f]{7,40}\b")
# Old files and drafts. Tests are reviewed together with their script.
NOT_REVIEWED = (
    "tests/",
    "archive/",
    "scripts/archive/",
    "kamma/archive/",
    "kamma/threads/",
)
LINK_MODE = "120000"

# YYYY-MM-DD | <path> | <result> | <note> | <version>. The version "-" names no reviewed text.
LOG_LINE = re.compile(r"\d{4}-\d\d-\d\d \| ([^|]+) \| .+ \| ([0-9a-f]{10})")
HEADER_LINE = re.compile(r"(Version|Kind|Summary|Behaviour|Live run|Approved): *(\S.*)")
NEEDED = {
    "change": ["Version", "Summary", "Behaviour", "Live run"],
    "archive": ["Version", "Summary"],
}
LIVE_RUNS = ["none", "run", "ask", "never"]


@dataclass(frozen=True)
class Script:
    path: str
    version: str
    lines: int
    in_work: bool

    @property
    def name(self) -> str:
        """The name of its suggestion file."""
        return self.path.replace("/", "__") + ".md"


@dataclass(frozen=True)
class Suggestion:
    path: str
    header: dict[str, str]
    in_work: bool


@dataclass(frozen=True)
class State:
    scripts: list[Script]
    audited: dict[str, list[str]]
    saved: list[Suggestion]
    returned: list[str]
    invalid: list[str]
    leftover: list[str]
    ideas: list[str]
    lessons: list[str]

    @property
    def waiting(self) -> list[Script]:
        """The scripts not seen in their present version, never reviewed ones first."""
        held = {suggestion.path for suggestion in self.saved}
        waiting = [
            script
            for script in self.scripts
            if not script.in_work
            and script.version not in self.audited.get(script.path, [])
            and script.path not in held
        ]
        return sorted(waiting, key=lambda script: script.path in self.audited)


def git_output(folder: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args],
        cwd=folder,
        stdout=subprocess.PIPE,
        text=True,
        errors="replace",
        check=True,
    ).stdout


def repo_of(folder: Path) -> Path:
    return Path(git_output(folder, "rev-parse", "--show-toplevel").rstrip("\n"))


def committed_files(root: Path) -> dict[str, str]:
    """The blob of each committed file, without links and submodules."""
    blobs: dict[str, str] = {}
    for item in git_output(root, "ls-tree", "-r", "-z", "HEAD").split("\0"):
        info, _, path = item.partition("\t")
        if path:
            mode, kind, blob = info.split()
            if kind == "blob" and mode != LINK_MODE:
                blobs[path] = blob
    return blobs


def own_scripts(root: Path, home: Path) -> list[Script]:
    """The committed scripts that are reviewed in this repo, by path."""
    copies = {} if home == root else committed_files(home)
    changed = git_output(
        root, "diff", "--name-only", "--no-renames", "-z", "HEAD"
    ).split("\0")
    scripts: list[Script] = []
    for path, blob in committed_files(root).items():
        suffix = Path(path).suffix
        if suffix not in ("", ".py", ".sh") or path.startswith(NOT_REVIEWED):
            continue
        if copies.get(path) == blob:
            continue
        text = git_output(root, "cat-file", "blob", blob)
        if not text.strip() or (not suffix and not text.startswith("#!")):
            continue
        lines = len(text.splitlines())
        scripts.append(Script(path, blob[:10], lines, path in changed))
    return sorted(scripts, key=lambda script: script.path)


def read_lines(file: Path) -> list[str]:
    return file.read_text(encoding="utf-8").splitlines() if file.is_file() else []


def audited_versions(root: Path) -> dict[str, list[str]]:
    """All versions that the log names for each script, oldest line first."""
    versions: dict[str, list[str]] = {}
    for line in read_lines(root / LOG):
        if match := LOG_LINE.fullmatch(line.strip()):
            versions.setdefault(match[1], []).append(match[2])
    return versions


def read_items(file: Path) -> list[str]:
    """The list items of the ideas or the lessons."""
    return [line.removeprefix("- ") for line in read_lines(file) if line[:2] == "- "]


def read_header(file: Path) -> dict[str, str]:
    """The fields above the first section of a suggestion file."""
    head = file.read_text(encoding="utf-8").split("\n## ", maxsplit=1)[0]
    matches = (HEADER_LINE.fullmatch(line.strip()) for line in head.splitlines())
    return {match[1]: match[2] for match in matches if match}


def first_word(value: str) -> str:
    return re.split(r"[ ,.:;]", value, maxsplit=1)[0].lower()


def find_fault(header: dict[str, str]) -> str | None:
    """What makes a suggestion unusable."""
    kind = header.get("Kind", "")
    if kind not in NEEDED:
        return 'the line "Kind:" must be change or archive'
    for key in NEEDED[kind]:
        if key not in header:
            return f'no line "{key}:"'
    if kind == "change" and first_word(header["Live run"]) not in LIVE_RUNS:
        return f'the line "Live run:" must begin with {", ".join(LIVE_RUNS)}'
    return None


def read_state(root: Path, home: Path) -> State:
    scripts = own_scripts(root, home)
    audited = audited_versions(root)
    by_name = {script.name: script for script in scripts}
    saved: list[Suggestion] = []
    returned: list[str] = []
    invalid: list[str] = []
    leftover: list[str] = []
    for file in sorted((root / SUGGESTIONS).glob("[!.]*")):
        place = f"{SUGGESTIONS}/{file.name}"
        script = by_name.get(file.name)
        if script is None or script.version in audited.get(script.path, []):
            leftover.append(place)
            continue
        header = read_header(file)
        version = header.get("Version", script.version)
        if version != script.version:
            reason = "came back" if version == "failed" else "the script has changed"
            returned.append(f"{script.path} ({reason})")
        elif fault := find_fault(header):
            invalid.append(f"{place}: {fault}")
        else:
            saved.append(Suggestion(script.path, header, script.in_work))
    return State(
        scripts,
        audited,
        saved,
        returned,
        invalid,
        leftover,
        read_items(root / IDEAS),
        read_items(root / LESSONS),
    )


def lesson_line(lessons: list[str]) -> str:
    """How often the skill went wrong, and whether it is time to improve it. It is only a hint."""
    # "again <date>": the same lesson once more.
    count = len(lessons) + sum(len(AGAIN.findall(lesson)) for lesson in lessons)
    serious = sum(
        lesson.lstrip("*").lower().startswith("serious") for lesson in lessons
    )
    line = f"Lessons about this skill: {count}"
    if serious:
        line += f", {serious} serious"
    if serious or count >= ENOUGH_LESSONS:
        line += (
            " (recommended: /pipeline-improvement improve; nothing has to wait for it)"
        )
    return line


def sibling_lines(home: Path) -> list[str]:
    """Changes of this skill that the one in dpd-db was not told about, and what waits there."""
    sent = [
        item
        for item in read_items(home / OTHER_LESSONS)
        if f", from {home.name} " in item
    ]
    recorded = git_output(home, "log", "--grep=^Sibling: ", "--format=%B")
    told = COMMIT_NAME.findall("\n".join([*SIBLING_LINE.findall(recorded), *sent]))
    log = git_output(
        home, "log", "--no-merges", "--format=%H%n%h %s%n%B%x00", "--", *SKILL_FILES
    )
    commits = [entry.strip().split("\n", 2) for entry in log.split("\0")[:-1]]
    has_line = [bool(SIBLING_LINE.search(body)) for _, _, body in commits]
    # Newest first. What is older than the first commit with such a line is from before this rule.
    start = len(has_line) - has_line[::-1].index(True) if True in has_line else 0
    forgotten = [
        title
        for (commit, title, _), line in zip(commits[:start], has_line, strict=False)
        if not line and not commit.startswith(tuple(told))
    ]
    lines = [f"Not passed on to the other skill: {title}" for title in forgotten[::-1]]
    if sent:
        lines.append(f"Waiting in the other skill: {len(sent)}")
    return lines


def suggestion_lines(state: State) -> list[str]:
    """The saved suggestions and the ideas, numbered in one row."""
    lines = [f"Saved suggestions: {len(state.saved)}"]
    for number, suggestion in enumerate(state.saved, start=1):
        header = suggestion.header
        archive = "archive: " if header["Kind"] == "archive" else ""
        lines.append(f"  {number}. {suggestion.path}: {archive}{header['Summary']}")
        shown = ["Approved"]
        # "same, but ..." is a change, too.
        if header.get("Behaviour", "same").strip(" .").lower() != "same":
            shown.append("Behaviour")
        if first_word(header.get("Live run", "none")) != "none":
            shown.append("Live run")
        lines += [f"     {key}: {header[key]}" for key in shown if key in header]
        if suggestion.in_work:
            lines.append("     In work: the script has changes that are not committed")
    if state.ideas:
        lines.append(f"Ideas for later: {len(state.ideas)}")
    for number, idea in enumerate(state.ideas, start=len(state.saved) + 1):
        lines.append(f"  {number}. {idea}")
    return lines


def status_lines(state: State) -> list[str]:
    waiting = state.waiting
    size = sum(script.lines for script in waiting)
    lines = suggestion_lines(state)
    lines.append(f"Scripts waiting for the audit: {len(waiting)} ({size} lines)")
    if state.lessons:
        lines.append(lesson_line(state.lessons))
    lines += [
        f"In work, left out: {script.path}"
        for script in state.scripts
        if script.in_work
    ]
    lines += [f"Back to the audit: {item}" for item in state.returned]
    lines += [f"Invalid: {item}" for item in state.invalid]
    lines += [f"Leftover: {item}" for item in state.leftover]
    return lines


def next_lines(state: State) -> list[str]:
    if not state.waiting:
        return ["Nothing waits."]
    script = state.waiting[0]
    versions = state.audited.get(script.path, [])
    return [
        f"Script: {script.path}",
        f"Version: {script.version}",
        f"Audited before: {versions[-1] if versions else 'never'}",
        f"Lines: {script.lines}",
        f"Suggestion file: {SUGGESTIONS}/{script.name}",
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--next", action="store_true", help="the next script for the audit"
    )
    args = parser.parse_args()
    root, home = repo_of(Path.cwd()), repo_of(HOME_FOLDER)
    state = read_state(root, home)
    lines = next_lines(state) if args.next else status_lines(state)
    # The skill is committed in its home only, so a forgotten change is settled there.
    if root == home and not args.next:
        lines += sibling_lines(home)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
