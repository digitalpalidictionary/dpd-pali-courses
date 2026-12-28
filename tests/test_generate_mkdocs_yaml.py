"""Tests that the mkdocs nav builders tolerate missing folders and still build real ones."""

from scripts.generate_mkdocs_yaml import build_class_nav, build_file_nav


def test_missing_dir_yields_empty_nav(tmp_path):
    missing = (tmp_path / "nope").as_posix()
    assert build_class_nav(missing) == []
    assert build_file_nav(missing) == []


def test_present_dir_builds_class_nav(tmp_path):
    base = tmp_path / "base"
    (base / "class_1").mkdir(parents=True)
    (base / "class_2").mkdir()
    (base / "class_1" / "index.md").write_text("# Index\n", encoding="utf-8")
    (base / "class_1" / "1_intro.md").write_text("# 1. Intro\n", encoding="utf-8")
    (base / "class_2" / "1_a.md").write_text("# A\n", encoding="utf-8")

    b = base.as_posix()
    assert build_class_nav(b) == [
        {
            "Class 1": [
                {"Index": f"{b}/class_1/index.md"},
                {"Intro": f"{b}/class_1/1_intro.md"},
            ]
        },
        {"Class 2": f"{b}/class_2/1_a.md"},
    ]
