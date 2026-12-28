"""Tests that the course restyle (palette, logo, favicon, tabs, auto scheme, dark images) is in place."""

import colorsys
import re
from pathlib import Path
from typing import Any, cast

from scripts.generate_mkdocs_yaml import config

ROOT = Path(__file__).resolve().parent.parent
IDENTITY = ROOT / "identity"

EXPECTED_TOKENS = {
    "--primary": "hsl(205, 100%, 40%)",
    "--primary-alt": "hsl(210, 100%, 32%)",
    "--link-on-light": "hsl(205, 100%, 35%)",
    "--link-on-dark": "hsl(198, 100%, 50%)",
    "--on-primary-muted": "hsl(205, 65%, 83.3%)",
}
BASE_TOKENS = ["--light", "--light-shade", "--dark", "--dark-shade"]


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def tokens(css: str) -> dict[str, str]:
    """Parse `--name: value;` pairs, ignoring comments."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)
    return {
        m.group(1): m.group(2).strip()
        for m in re.finditer(r"(--[\w-]+)\s*:\s*([^;]+);", css)
    }


def to_rgb(value: str) -> tuple[float, float, float]:
    """Convert `hsl(h, s%, l%)` to sRGB floats in 0..1."""
    m = re.fullmatch(r"hsl\(\s*([\d.]+),\s*([\d.]+)%,\s*([\d.]+)%\s*\)", value)
    assert m, f"not an hsl() value: {value}"
    h, s, light = (float(x) for x in m.groups())
    return colorsys.hls_to_rgb(h / 360, light / 100, s / 100)


def luminance(rgb: tuple[float, float, float]) -> float:
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(fg: str, bg: str) -> float:
    la, lb = luminance(to_rgb(fg)), luminance(to_rgb(bg))
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def rule_bodies(css: str, selector: str) -> list[str]:
    """Return the declaration bodies of every rule whose selector list contains `selector`."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)
    bodies = []
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        selectors = [s.strip() for s in m.group(1).split(",")]
        if selector in selectors:
            bodies.append(m.group(2))
    return bodies


def test_courses_variables_tokens():
    path = IDENTITY / "courses-variables.css"
    assert path.exists(), "identity/courses-variables.css is missing"
    css = read(path)
    root_block = re.search(r":root\s*\{([^}]*)\}", css)
    assert root_block, ":root block missing"
    assert tokens(root_block.group(1)) == EXPECTED_TOKENS
    for name in BASE_TOKENS:
        assert f"{name}:" not in css, f"{name} must stay DPD's"
    assert re.search(
        r'body\[data-md-color-scheme="default"\]\s*\{\s*--md-typeset-a-color:\s*var\(--link-on-light\);',
        css,
    )
    assert re.search(
        r'body\[data-md-color-scheme="slate"\]\s*\{\s*--md-typeset-a-color:\s*var\(--link-on-dark\);',
        css,
    )


def test_wcag_contrast_pairs():
    dpd = tokens(read(IDENTITY / "dpd-variables.css"))
    course = tokens(read(IDENTITY / "courses-variables.css"))
    pairs = {
        "link on light": (course["--link-on-light"], dpd["--light"]),
        "link on dark": (course["--link-on-dark"], dpd["--dark"]),
        "active tab": (dpd["--light"], course["--primary-alt"]),
        "inactive tab": (course["--on-primary-muted"], course["--primary-alt"]),
    }
    for name, (fg, bg) in pairs.items():
        assert contrast(fg, bg) >= 4.5, f"{name}: {contrast(fg, bg):.2f}"


def test_config_extra_css_font_and_palette_colours():
    css = config["extra_css"]
    assert css.index("courses-variables.css") == css.index("dpd-variables.css") + 1
    assert css[-1] == "extra.css"
    assert config["theme"]["font"] == {"text": "Inter"}
    for entry in config["theme"]["palette"]:
        assert entry["primary"] == "custom"
        assert entry["accent"] == "custom"


def test_extra_css_tabs_and_logo_rules():
    css = read(IDENTITY / "extra.css")
    assert "dpd-logo" not in css
    assert 'url("../assets/' not in css
    tabs = rule_bodies(css, ".md-tabs")
    assert any("background-color: var(--primary-alt)" in b for b in tabs)
    link = " ".join(rule_bodies(css, ".md-tabs__link"))
    assert "color: var(--on-primary-muted)" in link
    assert "opacity: 1" in link
    for body in rule_bodies(css, ".md-tabs__link"):
        assert "var(--dark)" not in body


def test_logo_svg_structure():
    import xml.etree.ElementTree as ET

    path = IDENTITY / "assets" / "courses-logo.svg"
    assert path.exists(), "identity/assets/courses-logo.svg is missing"
    svg = ET.parse(path).getroot()
    ns = "{http://www.w3.org/2000/svg}"
    assert svg.get("viewBox") == "0 0 132.29167 132.29167"
    circles = list(svg.iter(f"{ns}circle"))
    assert len(circles) == 1
    assert circles[0].get("fill") == "#0077cc"
    groups = [g for g in svg.iter(f"{ns}g") if g.get("fill") == "#e5f7ff"]
    assert len(groups) == 1
    assert len(groups[0].findall(f"{ns}path")) == 3
    assert not list(svg.iter(f"{ns}text"))


def test_logo_and_favicon_files():
    import struct

    theme = config["theme"]
    assert (IDENTITY / theme["logo"]).is_file()
    favicon = IDENTITY / theme["favicon"]
    assert favicon.is_file()
    data = favicon.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    assert struct.unpack(">II", data[16:24]) == (96, 96)


def test_palette_has_automatic_entry_first():
    palette = cast(list[dict[str, Any]], config["theme"]["palette"])
    assert [e["media"] for e in palette] == [
        "(prefers-color-scheme)",
        "(prefers-color-scheme: light)",
        "(prefers-color-scheme: dark)",
    ]
    assert "scheme" not in palette[0]
    assert palette[0]["toggle"]["icon"] == "material/brightness-auto"
    assert palette[2]["toggle"]["name"] == "Switch to system preference"


def test_dark_mode_image_rule():
    css = read(IDENTITY / "extra.css")
    assert "invert(" not in css
    selector = (
        '[data-md-color-scheme="slate"] .md-typeset img'
        ':not([src$="-b.png"]):not([src$="-d.png"])'
        ':not([src*="pacman"]):not([src*="sandhi-"])'
    )
    bodies = rule_bodies(css, selector)
    assert len(bodies) == 1
    assert "filter: brightness(.85)" in bodies[0]
