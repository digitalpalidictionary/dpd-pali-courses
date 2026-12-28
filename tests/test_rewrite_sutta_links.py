"""Tests for scripts/rewrite_sutta_links.py: old find.dhamma.gift URL -> s.dhamma.gift mapping."""

import pytest

from scripts.rewrite_sutta_links import map_url, rewrite_text

OLD = "https://find.dhamma.gift/bw/"
NEW = "https://s.dhamma.gift"


@pytest.mark.parametrize(
    "old, text, new",
    [
        ("an/an4.196.html", "AN4.196", "/an/an4/index.html#an4.196"),
        ("snp/snp1.4.html", "SNP1.4", "/kn/snp/index.html#snp1.4"),
        ("dhp/dhp334-359.html", "DHP334", "/kn/dhp/index.html#dhp334"),
        ("it/it.html", "ITI1", "/kn/iti/index.html"),
        ("tha/tha4.html", "THA4", "/kn/thag/index.html#thag4.1"),
        ("thi/thi7.html", "THI7", "/kn/thig/index.html#thig7.1"),
        ("mn/mn39.html", "MN39", "/mn/mn39/index.html"),
        ("dn/dn1.html", "DN1", "/dn/dn1/index.html"),
        ("sn/sn1.13.html", "SN1.13", "/sn/sn1/index.html#sn1.13"),
        ("ud/ud1.10.html", "UD1.10", "/kn/ud/index.html#ud1.10"),
        ("kp/kp7.html", "KP7", "/kn/kp/index.html#kp7"),
        (
            "vi/bu-vb-pj1.html",
            "VIN1.0",
            "/vin/tv/pli-tv-bu-vb-pj/index.html#pli-tv-bu-vb-pj1",
        ),
        (
            "vi/bu-vb-sn6.html",
            "VIN1.2.6",
            "/vin/tv/pli-tv-bu-vb-ss/index.html#pli-tv-bu-vb-ss6",
        ),
        (
            "vi/bu-vb-np18.html",
            "VIN1.4.2.8",
            "/vin/tv/pli-tv-bu-vb-np/index.html#pli-tv-bu-vb-np18",
        ),
        (
            "vi/bu-vb-pc2.html",
            "VIN2.5.1.2",
            "/vin/tv/pli-tv-bu-vb-pc/index.html#pli-tv-bu-vb-pc2",
        ),
        ("vi/bu-vb-an1.html", "VIN1.3.1", "/vin/tv/pli-tv-bu-vb-as/index.html"),
        (
            "vi/bu-pt.html#pc",
            "VIN PAT PC 54",
            "/vin/tv/pli-tv-bu-pm/index.html#pli-tv-bu-pm7",
        ),
        (
            "vi/bu-pt.html#sk",
            "VIN PAT SE 26",
            "/vin/tv/pli-tv-bu-pm/index.html#pli-tv-bu-pm9",
        ),
        (
            "an/an1.html",
            "VIN PAT AN 1",
            "/vin/tv/pli-tv-bu-pm/index.html#pli-tv-bu-pm5",
        ),
        ("vi/kd.html", "VIN4.1.14", "/vin/tv/pli-tv-kd1/index.html"),
        ("vi/kd.html", "VIN5.1.1", "/vin/tv/pli-tv-kd11/index.html"),
        ("vi/kd.html", "VIN5.4.7", "/vin/tv/pli-tv-kd14/index.html"),
    ],
)
def test_map_url(old: str, text: str, new: str) -> None:
    assert map_url(OLD + old, text) == NEW + new


@pytest.mark.parametrize(
    "old, text",
    [
        ("xx/xx1.html", "X"),
        ("vi/bu-pt.html#zz", "X"),
        ("vi/kd.html", "no number here"),
        ("mn/mn39.html?x=1", "MN39"),
    ],
)
def test_unmapped(old: str, text: str) -> None:
    assert map_url(OLD + old, text) is None


def test_rewrite_text_changes_only_url() -> None:
    src = f"see ([MN39]({OLD}mn/mn39.html)) and [x](https://example.com/a)\n"
    out, n, bad = rewrite_text(src)
    assert (
        out
        == f"see ([MN39]({NEW}/mn/mn39/index.html)) and [x](https://example.com/a)\n"
    )
    assert n == 1 and bad == []


def test_rewrite_text_reports_unmapped() -> None:
    src = f"[X]({OLD}zz/zz1.html)"
    out, n, bad = rewrite_text(src)
    assert out == src and n == 0 and bad == [f"{OLD}zz/zz1.html"]
