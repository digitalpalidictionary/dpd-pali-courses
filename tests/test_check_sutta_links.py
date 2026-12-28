"""Tests for scripts/check_sutta_links.py helpers (no network)."""

from scripts.check_sutta_links import extract_ids, fragment_ok

HTML = (
    '<script>{"id": "an4.196", "x": 1}, {"id": "dhp334/0"}</script><div id="top"></div>'
)


def test_extract_ids() -> None:
    assert extract_ids(HTML) == {"an4.196", "dhp334/0", "top"}


def test_fragment_ok() -> None:
    ids = extract_ids(HTML)
    assert fragment_ok("an4.196", ids)
    assert fragment_ok("dhp334", ids)
    assert not fragment_ok("an4.99999", ids)


def test_fragment_in_merged_range() -> None:
    ids = {"sn35.192-194", "sn35.195-197"}
    assert fragment_ok("sn35.194", ids)
    assert not fragment_ok("sn35.198", ids)
    assert not fragment_ok("sn36.194", ids)
