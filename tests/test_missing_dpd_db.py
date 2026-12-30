"""Scripts that need the dpd-db database say so, and create nothing, when it is missing."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

from kamma.edits.scripts import sbs_sync
from scripts import check_frequencies, npc3_check

ROOT = Path(__file__).resolve().parents[1]


def test_dpd_lookup_without_database(tmp_path: Path) -> None:
    env = {**os.environ, "DPD_DB": str(tmp_path / "dpd.db")}
    script = ROOT / "kamma/edits/scripts/dpd_lookup.py"
    run = subprocess.run(
        [sys.executable, str(script), "dhamma"],
        capture_output=True,
        text=True,
        env=env,
    )
    assert run.returncode == 1
    assert "set $DPD_DB" in run.stdout + run.stderr
    assert "Traceback" not in run.stderr


@pytest.mark.parametrize("write", [False, True])
def test_sbs_sync_without_database(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, write: bool
) -> None:
    db = tmp_path / "dpd.db"
    monkeypatch.setattr(sbs_sync, "DB", str(db))
    with pytest.raises(SystemExit):
        sbs_sync.connect(write)
    assert not db.exists()


def test_npc3_without_database(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(npc3_check, "DPD_DB", tmp_path / "dpd.db")
    with pytest.raises(SystemExit):
        npc3_check.dpd_keys({"dhamma"})


def test_npc3_database_is_looked_for_beside_the_repo() -> None:
    assert npc3_check.DEFAULT_DB == ROOT.parent / "dpd-db" / "dpd.db"


def test_check_frequencies_without_database(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("DPD_DB", str(tmp_path / "dpd.db"))
    with pytest.raises(SystemExit, match="set \\$DPD_DB"):
        check_frequencies.load_data([])
