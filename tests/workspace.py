"""A temporary project folder with its own mkdocs.yaml, so the generator tests write nothing into the repo."""

import contextlib
import subprocess
import sys
import tempfile
from collections.abc import Generator
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


@contextlib.contextmanager
def workspace() -> Generator[Path]:
    """Work inside a temporary folder that reads the repo's docs and takes all output."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for name in ("docs", "identity"):
            (root / name).symlink_to(REPO / name, target_is_directory=True)
        subprocess.run(
            [sys.executable, str(REPO / "scripts" / "generate_mkdocs_yaml.py")],
            cwd=root,
            check=True,
            capture_output=True,
        )
        with contextlib.chdir(root):
            yield root
