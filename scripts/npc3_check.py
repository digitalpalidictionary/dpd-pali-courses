"""Fetch, check, assemble and pack a faithful transcription of New Pali Course Part III."""

from __future__ import annotations

import argparse
import csv
import difflib
import html
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import markdown  # pyrefly: ignore [untyped-import]
from PIL import Image

from tools.printer import printer as pr

ROOT = Path(__file__).resolve().parent.parent
TEMP = ROOT / "temp" / "npc3"
SRC = ROOT / "sources" / "npc3"
PDF = ROOT / "sources" / "New Pali Course Part 3 - Ven. A.P. Buddhadatta.pdf"
PAGES_TSV = SRC / "pages.tsv"
NPC3_MD = SRC / "npc3.md"
DEFAULT_DB = ROOT.parent / "dpd-db" / "dpd.db"
DPD_DB = Path(os.environ.get("DPD_DB", DEFAULT_DB))
DICT_PATH = Path("/usr/share/dict/words")

IA_ITEM = "the-new-pali-course-a.-p.-buddhadatta"
IA_BASE = "The New Pali Course - Part III by A. P. Buddhadatta"
IA_DOWNLOAD = f"https://archive.org/download/{IA_ITEM}"
LEAF_COUNT = 294
PDF_PAGE_COUNT = 296
PAGES_PER_PART = 25

COLUMNS = ["file", "leaf", "pdf_page", "printed_page", "image"]
FLAG_COLUMNS = ["file", "kind", "word", "context"]
OCR_NEAR_MISS = 0.6
CORRECTION_COLUMNS = [
    "book page",
    "nearby words",
    "book says",
    "transcription says",
    "note",
]

WORD_RE = re.compile(r"[^\W_]+")
MARKDOWN_TAG_RE = re.compile(r"(<[^>]+>)")
FOLD_TABLE = str.maketrans(
    {
        "ŋ": "n",
        "Ŋ": "n",
        "’": "'",
        "‘": "'",
        "“": '"',
        "”": '"',
        "–": "-",
        "—": "-",
    }
)


@dataclass(frozen=True)
class Row:
    """One row of pages.tsv: a page file and the image it was transcribed from."""

    file: str
    leaf: int | None
    pdf_page: int
    printed_page: int | None
    image: str


@dataclass(frozen=True)
class Flag:
    """One automatic-check finding for a page file."""

    file: str
    kind: str
    word: str
    context: str


def fold_ascii(text: str) -> str:
    """Fold diacritics to ASCII and lowercase, so OCR and transcription compare fairly."""
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return text.translate(FOLD_TABLE).lower()


def tokens(text: str) -> list[str]:
    """Split text into letter/digit tokens, dropping punctuation and Markdown syntax."""
    return WORD_RE.findall(text)


def normalise_lookup(word: str) -> str:
    """Map print spelling ŋ (either case) to the DPD spelling ṃ before a lookup."""
    return word.replace("ŋ", "ṃ").replace("Ŋ", "ṃ").lower()


def file_url(name: str) -> str:
    """Build the archive.org download URL of one item file."""
    return f"{IA_DOWNLOAD}/{urllib.parse.quote(name)}"


def rel(path: Path) -> str:
    """Return a repo-relative POSIX path for pages.tsv."""
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def download(url: str, dest: Path, timeout: int = 180) -> bool:
    """Download url to dest unless dest already holds a file; True when data was fetched."""
    if dest.exists() and dest.stat().st_size > 0:
        return False
    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_name(dest.name + ".part")
    request = urllib.request.Request(url, headers={"User-Agent": "npc3-transcription"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        with part.open("wb") as handle:
            shutil.copyfileobj(response, handle)
    part.replace(dest)
    return True


def download_retry(url: str, dest: Path, tries: int = 3, timeout: int = 180) -> bool:
    """Retry a download a few times before giving up."""
    last: Exception | None = None
    for _ in range(tries):
        try:
            return download(url, dest, timeout=timeout)
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last = exc
    assert last is not None
    raise last


def fetch_page_numbers() -> dict[int, int]:
    """Download and read the leaf -> printed page map."""
    path = TEMP / "page_numbers.json"
    download_retry(file_url(f"{IA_BASE}_page_numbers.json"), path)
    data = json.loads(path.read_text(encoding="utf-8"))
    numbers: dict[int, int] = {}
    for page in data["pages"]:
        value = str(page.get("pageNumber", "")).strip()
        if value.isdigit():
            numbers[int(page["leafNum"])] = int(value)
    return numbers


def strip_html(raw: str) -> str:
    """Reduce one EPUB page's HTML body to a single line of text."""
    body = raw
    match = re.search(r"<body[^>]*>(.*?)</body>", raw, re.DOTALL | re.IGNORECASE)
    if match:
        body = match.group(1)
    body = re.sub(r"<[^>]+>", " ", body)
    body = html.unescape(body)
    return re.sub(r"\s+", " ", body).strip()


def fetch_epub_ocr() -> int:
    """Download the EPUB once and extract one OCR text file per leaf."""
    epub = TEMP / "npc3.epub"
    download_retry(file_url(f"{IA_BASE}.epub"), epub)
    ocr_dir = TEMP / "ocr"
    ocr_dir.mkdir(parents=True, exist_ok=True)
    written = 0
    with zipfile.ZipFile(epub) as archive:
        names = set(archive.namelist())
        for leaf in range(1, LEAF_COUNT + 1):
            name = f"EPUB/page_{leaf}.html"
            if name not in names:
                continue
            dest = ocr_dir / f"leaf{leaf:03d}.txt"
            if dest.exists() and dest.stat().st_size > 0:
                continue
            raw = archive.read(name).decode("utf-8", errors="replace")
            dest.write_text(strip_html(raw) + "\n", encoding="utf-8")
            written += 1
    return written


def fetch_leaf_images() -> tuple[int, list[str]]:
    """Create one processed JPEG per leaf from the JP2 archive, downloaded once."""
    img_dir = TEMP / "img"
    img_dir.mkdir(parents=True, exist_ok=True)
    missing = [
        leaf
        for leaf in range(1, LEAF_COUNT + 1)
        if not (img_dir / f"leaf{leaf:03d}.jpg").exists()
    ]
    if not missing:
        return 0, []
    archive_path = TEMP / "npc3_jp2.zip"
    download_retry(file_url(f"{IA_BASE}_jp2.zip"), archive_path, timeout=1800)
    failures: list[str] = []
    written = 0
    with zipfile.ZipFile(archive_path) as archive:
        names = {
            Path(name).name: name
            for name in archive.namelist()
            if name.endswith(".jp2")
        }
        for leaf in missing:
            name = names.get(f"{IA_BASE}_{leaf:04d}.jp2")
            if name is None:
                failures.append(f"{leaf:03d}: not in JP2 archive")
                continue
            dest = img_dir / f"leaf{leaf:03d}.jpg"
            try:
                with archive.open(name) as source:
                    image = Image.open(source)
                    image = image.resize(
                        (round(image.width / 2), round(image.height / 2)),
                        Image.Resampling.LANCZOS,
                    )
                    image.save(dest, "JPEG", quality=85)
            except OSError as exc:
                failures.append(f"{leaf:03d}: {exc}")
                continue
            written += 1
    return written, failures


def render_pdf_pages() -> int:
    """Render every PDF page to PNG with pdftoppm; return the number of pages present."""
    pdf_dir = TEMP / "pdf"
    pdf_dir.mkdir(parents=True, exist_ok=True)
    existing = sorted(pdf_dir.glob("pdf[0-9][0-9][0-9].png"))
    if len(existing) == PDF_PAGE_COUNT:
        return len(existing)
    raw_dir = pdf_dir / "_raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["pdftoppm", "-r", "150", "-png", str(PDF), str(raw_dir / "pdf")],
        check=True,
        capture_output=True,
    )
    for raw in sorted(raw_dir.glob("pdf-*.png")):
        page = int(raw.stem.split("-")[1])
        raw.replace(pdf_dir / f"pdf{page:03d}.png")
    return len(sorted(pdf_dir.glob("pdf[0-9][0-9][0-9].png")))


def ocr_pdf_pages() -> tuple[int, list[str]]:
    """Run Tesseract on every rendered PDF page; return the count and failures."""
    pdf_dir = TEMP / "pdf"
    ocr_dir = TEMP / "pdfocr"
    ocr_dir.mkdir(parents=True, exist_ok=True)
    failures: list[str] = []
    written = 0

    def one(page: int) -> tuple[int, bool, str]:
        source = pdf_dir / f"pdf{page:03d}.png"
        dest = ocr_dir / f"pdf{page:03d}.txt"
        if dest.exists():
            return page, False, ""
        if not source.exists():
            return page, False, f"pdf{page:03d}: image missing"
        try:
            subprocess.run(
                ["tesseract", str(source), str(dest.with_suffix("")), "-l", "eng"],
                check=True,
                capture_output=True,
                text=True,
            )
        except (subprocess.CalledProcessError, OSError) as exc:
            return page, False, f"pdf{page:03d}: {exc}"
        return page, True, ""

    with ThreadPoolExecutor(max_workers=6) as pool:
        for page, fetched, error in pool.map(one, range(1, PDF_PAGE_COUNT + 1)):
            if error:
                failures.append(error)
            elif fetched:
                written += 1
    return written, failures


def read_words(path: Path) -> list[str]:
    """Read a text file as folded lowercase words, or return [] when it is absent."""
    if not path.exists():
        return []
    return [
        fold_ascii(word)
        for word in tokens(path.read_text(encoding="utf-8", errors="replace"))
    ]


def pair_leaves(leaf_words: dict[int, list[str]]) -> dict[int, tuple[int, float]]:
    """Pair each leaf with the best-matching PDF page near the expected offset."""
    pdf_words = {
        page: read_words(TEMP / "pdfocr" / f"pdf{page:03d}.txt")
        for page in range(1, PDF_PAGE_COUNT + 1)
    }
    scores: dict[tuple[int, int], float] = {}
    for leaf in range(1, LEAF_COUNT + 1):
        expected = leaf + 2
        low = max(1, expected - 4)
        high = min(PDF_PAGE_COUNT, expected + 4)
        for page in range(low, high + 1):
            matcher = difflib.SequenceMatcher(
                None, leaf_words.get(leaf, []), pdf_words.get(page, []), autojunk=False
            )
            scores[(leaf, page)] = matcher.ratio()

    pairs: dict[int, tuple[int, float]] = {}
    used: set[int] = set()
    for (leaf, page), score in sorted(
        scores.items(), key=lambda item: item[1], reverse=True
    ):
        if leaf in pairs or page in used:
            continue
        pairs[leaf] = (page, score)
        used.add(page)

    for leaf in range(1, LEAF_COUNT + 1):
        if leaf in pairs:
            continue
        expected = leaf + 2
        choices = [
            page
            for page in range(
                max(1, expected - 4), min(PDF_PAGE_COUNT, expected + 4) + 1
            )
            if page not in used
        ]
        if choices:
            page = min(choices, key=lambda candidate: abs(candidate - expected))
            pairs[leaf] = (page, 0.0)
            used.add(page)
    return pairs


def build_rows(
    pairs: dict[int, tuple[int, float]],
    page_numbers: dict[int, int],
    pdf_pages: int = PDF_PAGE_COUNT,
) -> tuple[list[Row], list[str]]:
    """Turn leaf/PDF pairs into the ordered pages.tsv rows, naming PDF-only pages."""
    warnings: list[str] = []
    ordered_leaves = sorted(pairs.items(), key=lambda item: item[1][0])

    rows_by_page: dict[int, Row] = {}
    numbered: list[tuple[int, int]] = []  # (pdf_page, printed_page)

    for leaf, (page, score) in ordered_leaves:
        printed = page_numbers.get(leaf)
        if score < 0.5:
            warnings.append(
                f"leaf {leaf:03d} <-> pdf {page}: low OCR ratio {score:.2f}"
            )
        image = rel(TEMP / "img" / f"leaf{leaf:03d}.jpg")
        if printed is None:
            rows_by_page[page] = Row("", leaf, page, None, image)
        else:
            rows_by_page[page] = Row(f"p{printed:03d}", leaf, page, printed, image)
            numbered.append((page, printed))

    numbered.sort()
    for page in range(1, pdf_pages + 1):
        if page in rows_by_page:
            continue
        before = [item for item in numbered if item[0] < page]
        image = rel(TEMP / "pdf" / f"pdf{page:03d}.png")
        if not before:
            rows_by_page[page] = Row("", None, page, None, image)
            continue
        rows_by_page[page] = Row(f"x{page:03d}", None, page, None, image)
        warnings.append(f"unexpected PDF-only page {page}: named x{page:03d}")

    rows: list[Row] = []
    front_matter = 0
    for page in sorted(rows_by_page):
        row = rows_by_page[page]
        if row.printed_page is None and not row.file:
            front_matter += 1
            row = Row(f"f{front_matter:02d}", row.leaf, row.pdf_page, None, row.image)
        rows.append(row)
    for _, printed in numbered:
        if not 1 <= printed <= 289:
            warnings.append(f"printed page {printed} outside 1-289")
    return rows, warnings


def write_pages_tsv(rows: list[Row]) -> None:
    """Write pages.tsv, the single source of page order and image paths."""
    PAGES_TSV.parent.mkdir(parents=True, exist_ok=True)
    with PAGES_TSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(COLUMNS)
        for row in rows:
            writer.writerow(
                [
                    row.file,
                    "" if row.leaf is None else row.leaf,
                    row.pdf_page,
                    "" if row.printed_page is None else row.printed_page,
                    row.image,
                ]
            )


def read_pages_tsv() -> list[Row]:
    """Read pages.tsv into typed rows."""
    rows: list[Row] = []
    with PAGES_TSV.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        for item in reader:
            leaf = item["leaf"].strip()
            printed = item["printed_page"].strip()
            rows.append(
                Row(
                    file=item["file"],
                    leaf=int(leaf) if leaf else None,
                    pdf_page=int(item["pdf_page"]),
                    printed_page=int(printed) if printed else None,
                    image=item["image"],
                )
            )
    return rows


def cmd_fetch() -> None:
    """Download the source material, render the PDF and write pages.tsv."""
    TEMP.mkdir(parents=True, exist_ok=True)
    pr.green_tmr("page numbers")
    numbers = fetch_page_numbers()
    pr.yes(f"{len(numbers)} numbered leaves")

    pr.green_tmr("Leaf OCR text")
    written = fetch_epub_ocr()
    pr.yes(f"{written} new")

    pr.green_tmr("Leaf images")
    written, failures = fetch_leaf_images()
    pr.yes(f"{written} new")
    for failure in failures:
        pr.amber(failure)

    pr.green_tmr("PDF render")
    pages = render_pdf_pages()
    pr.yes(pages)
    if pages != PDF_PAGE_COUNT:
        pr.amber(f"expected {PDF_PAGE_COUNT} PDF renders, found {pages}")

    pr.green_tmr("PDF OCR")
    written, failures = ocr_pdf_pages()
    pr.yes(f"{written} new")
    for failure in failures:
        pr.amber(failure)

    pr.green_tmr("Leaf/PDF pairing")
    leaf_words = {
        leaf: read_words(TEMP / "ocr" / f"leaf{leaf:03d}.txt")
        for leaf in range(1, LEAF_COUNT + 1)
    }
    pairs = pair_leaves(leaf_words)
    rows, warnings = build_rows(pairs, numbers)
    write_pages_tsv(rows)
    pr.yes(f"{len(rows)} rows")
    for warning in warnings:
        pr.amber(warning)
    if len(rows) != PDF_PAGE_COUNT:
        pr.amber(f"expected {PDF_PAGE_COUNT} rows, wrote {len(rows)}")


def load_dict_words() -> set[str]:
    """Load the system word list, lowercased."""
    return {
        word.strip().lower()
        for word in DICT_PATH.read_text(encoding="utf-8").splitlines()
    }


def dpd_keys(words: set[str]) -> set[str]:
    """Return the subset of words that are DPD lookup keys."""
    if not words:
        return set()
    if not DPD_DB.exists():
        pr.red(f"DPD database not found: {DPD_DB} (set $DPD_DB)")
        sys.exit(1)
    connection = sqlite3.connect(f"file:{DPD_DB}?mode=ro", uri=True)
    try:
        found: set[str] = set()
        ordered = sorted(words)
        for start in range(0, len(ordered), 500):
            chunk = ordered[start : start + 500]
            placeholders = ",".join("?" for _ in chunk)
            rows = connection.execute(
                f"SELECT lookup_key FROM lookup WHERE lookup_key IN ({placeholders})",
                chunk,
            )
            found.update(row[0] for row in rows)
        return found
    finally:
        connection.close()


def unknown_flags(
    text: str, name: str, dict_words: set[str], known_dpd: set[str]
) -> list[Flag]:
    """Return tokens that are neither English words nor DPD lookup keys, with context."""
    result: list[Flag] = []
    seen: set[str] = set()
    words = tokens(text)
    for index, token in enumerate(words):
        key = normalise_lookup(token)
        if len(key) < 2 or key.isdigit():
            continue
        if key in dict_words or key in known_dpd or key in seen:
            continue
        seen.add(key)
        result.append(Flag(name, "unknown", token, context_of(words, index)))
    return result


def context_of(words: list[str], index: int) -> str:
    """Return the flagged word with about five words on each side."""
    start = max(0, index - 5)
    return " ".join(words[start : index + 6]).replace("\t", " ")


def ocr_flags(md_text: str, ocr_text: str, name: str) -> tuple[list[Flag], float]:
    """Flag page words that nearly match, but differ from, a word in the same OCR stretch."""
    md_original = tokens(md_text)
    md = [fold_ascii(word) for word in md_original]
    ocr_original = tokens(ocr_text)
    ocr = [fold_ascii(word) for word in ocr_original]
    matcher = difflib.SequenceMatcher(None, md, ocr, autojunk=False)
    ratio = matcher.ratio()
    found: list[Flag] = []
    seen: set[str] = set()

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag != "replace":
            continue
        for index in range(i1, i2):
            word = md[index]
            if len(word) < 3 or word in seen:
                continue
            best_ratio = 0.0
            best_index = j1
            for other in range(j1, j2):
                score = difflib.SequenceMatcher(None, word, ocr[other]).ratio()
                if score > best_ratio:
                    best_ratio, best_index = score, other
            if best_ratio < OCR_NEAR_MISS or ocr[best_index] == word:
                continue
            seen.add(word)
            context = (
                f"ocr: {ocr_original[best_index]} | {context_of(md_original, index)}"
            )
            found.append(Flag(name, "ocr", md_original[index], context))
    return found, ratio


def read_resolved() -> set[tuple[str, str]]:
    """Read resolved.tsv as (file, lowercased word) pairs, tolerating a missing file."""
    path = SRC / "resolved.tsv"
    resolved: set[tuple[str, str]] = set()
    if not path.exists():
        return resolved
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t")
        for index, item in enumerate(reader):
            if not item or (index == 0 and item[0].strip().lower() == "file"):
                continue
            if len(item) >= 2:
                resolved.add((item[0].strip(), item[1].strip().lower()))
    return resolved


def write_tsv(path: Path, columns: list[str], rows: list[list[str]]) -> None:
    """Write a tab-separated file with a header."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(rows)


def cmd_report() -> None:
    """Run the OCR and unknown-word checks over every existing page file."""
    rows = read_pages_tsv()
    page_dir = SRC / "pages"
    resolved = read_resolved()
    dict_words = load_dict_words()

    texts: dict[str, str] = {}
    missing: list[str] = []
    for row in rows:
        path = page_dir / f"{row.file}.md"
        if path.exists() and path.stat().st_size > 0:
            texts[row.file] = path.read_text(encoding="utf-8")
        else:
            missing.append(f"{row.file}.md")

    candidates: set[str] = set()
    for file, text in texts.items():
        for token in tokens(text):
            key = normalise_lookup(token)
            if len(key) < 2 or key.isdigit() or key in dict_words:
                continue
            if (file, token.lower()) in resolved:
                continue
            candidates.add(key)
    known_dpd = dpd_keys(candidates)

    flags: list[Flag] = []
    ratios: list[list[str]] = []
    for row in rows:
        text = texts.get(row.file)
        if text is None:
            continue
        for flag in unknown_flags(text, row.file, dict_words, known_dpd):
            if (flag.file, flag.word.lower()) in resolved:
                continue
            flags.append(flag)
        if row.leaf is None:
            continue
        ocr_path = TEMP / "ocr" / f"leaf{row.leaf:03d}.txt"
        if not ocr_path.exists():
            continue
        ocr_text = ocr_path.read_text(encoding="utf-8", errors="replace")
        page_flags, ratio = ocr_flags(text, ocr_text, row.file)
        ratios.append([row.file, f"{ratio:.3f}"])
        for flag in page_flags:
            if (flag.file, flag.word.lower()) in resolved:
                continue
            flags.append(flag)

    write_tsv(
        TEMP / "flags.tsv",
        FLAG_COLUMNS,
        [[flag.file, flag.kind, flag.word, flag.context] for flag in flags],
    )
    write_tsv(TEMP / "ratios.tsv", ["file", "ratio"], ratios)

    pr.green_tmr("report")
    if missing:
        pr.no(f"{len(missing)} pages missing")
        for name in missing:
            pr.amber(name)
    else:
        pr.yes(f"{len(flags)} flags")
    unknown = sum(1 for flag in flags if flag.kind == "unknown")
    pr.summary("unknown", unknown)
    pr.summary("ocr", len(flags) - unknown)
    if ratios:
        values = [float(item[1]) for item in ratios]
        pr.summary("OCR ratio min", f"{min(values):.3f}")
        pr.summary("OCR ratio max", f"{max(values):.3f}")


def marker(row: Row) -> str:
    """Return the plain page marker line used in the assembled book."""
    if row.printed_page is not None:
        return f"[p. {row.printed_page}]"
    return f"[f. {int(row.file[1:])}]"


def assemble_text(rows: list[Row], page_dir: Path) -> tuple[str, list[str]]:
    """Join page files in row order, each after its marker; report missing files."""
    parts: list[str] = []
    missing: list[str] = []
    for row in rows:
        path = page_dir / f"{row.file}.md"
        if not path.exists() or path.stat().st_size == 0:
            missing.append(path.name)
            continue
        parts.append(marker(row))
        parts.append(path.read_text(encoding="utf-8").strip())
    return "\n\n".join(parts) + "\n", missing


def cmd_assemble() -> None:
    """Join every page file into sources/npc3/npc3.md."""
    rows = read_pages_tsv()
    text, missing = assemble_text(rows, SRC / "pages")
    NPC3_MD.parent.mkdir(parents=True, exist_ok=True)
    NPC3_MD.write_text(text, encoding="utf-8")
    pr.green_tmr("assemble")
    if missing:
        pr.no(f"{len(missing)} pages missing")
        for name in missing:
            pr.amber(name)
    else:
        pr.yes(f"{len(rows)} pages")


def flags_by_file() -> dict[str, set[str]]:
    """Map each page file to its flagged words from flags.tsv and open_flags.tsv."""
    result: dict[str, set[str]] = {}
    for path in (TEMP / "flags.tsv", SRC / "open_flags.tsv"):
        if not path.exists():
            continue
        with path.open(encoding="utf-8", newline="") as handle:
            for index, item in enumerate(csv.reader(handle, delimiter="\t")):
                if not item or (index == 0 and item[0].strip().lower() == "file"):
                    continue
                if len(item) >= 3:
                    name, word = item[0].strip(), item[2].strip()
                elif len(item) == 2:
                    name, word = item[0].strip(), item[1].strip()
                else:
                    continue
                if name and word:
                    result.setdefault(name, set()).add(word)
    return result


def highlight(rendered: str, words: set[str]) -> str:
    """Wrap whole-word occurrences of flags in <mark> without touching HTML tags."""
    if not words:
        return rendered
    pattern = re.compile(
        r"(?<!\w)("
        + "|".join(re.escape(word) for word in sorted(words, key=len, reverse=True))
        + r")(?!\w)",
        re.IGNORECASE,
    )
    segments = MARKDOWN_TAG_RE.split(rendered)
    for index, segment in enumerate(segments):
        if segment.startswith("<") and segment.endswith(">"):
            continue
        segments[index] = pattern.sub(r"<mark>\1</mark>", segment)
    return "".join(segments)


def load_weasyprint() -> Any:
    """Import WeasyPrint, adding Homebrew's library directory on macOS when dyld needs it."""
    try:
        import weasyprint
    except OSError:
        if sys.platform != "darwin":
            raise
        library = Path("/opt/homebrew/lib")
        if not library.is_dir():
            raise
        os.environ["DYLD_FALLBACK_LIBRARY_PATH"] = str(library)
        import weasyprint
    return weasyprint


SHEET_CSS = """
@page { size: A4 landscape; margin: 8mm; }
body { font-family: "DejaVu Serif", serif; font-size: 8pt; color: #111; }
.sheet { page-break-after: always; }
.sheet:last-child { page-break-after: auto; }
table.layout { width: 100%; border-collapse: collapse; }
td.img { width: 44%; vertical-align: top; padding-right: 4mm; }
td.text { width: 56%; vertical-align: top; }
img.page { max-width: 100%; max-height: 180mm; display: block; }
.sheet h1 { font-family: "DejaVu Sans", sans-serif; font-size: 10pt; margin: 0 0 2mm 0; }
.md h1, .md h2, .md h3 { font-size: 10pt; margin: 2mm 0 1mm 0; }
.md p { margin: 0 0 1.2mm 0; text-align: left; }
.md ul, .md ol { margin: 0 0 1.2mm 0; padding-left: 4mm; }
.md table { border-collapse: collapse; width: 100%; font-size: 7.2pt; margin: 0 0 1.5mm 0; }
.md td, .md th { border: 0.3pt solid #999; padding: 0.6pt 1.6pt; vertical-align: top; }
.md em { font-style: italic; }
.md strong { font-weight: bold; }
mark { background: #ffe066; }
"""

HOW_TO_REVIEW = """
<h1>How to review this transcription</h1>
<p>You are comparing the book image on the left with our transcription on the right.
You do not need to know Pāḷi. Work page by page and trust your eyes.</p>

<h2>What to compare</h2>
<ul>
<li><b>Marks above and below letters:</b> ā ī ū ṭ ḍ ṇ ḷ ñ ṅ, and the hooked letter ŋ.
A missing or wrong mark is a correction.</li>
<li><b>Bold and italic:</b> the transcription should keep the same words bold or italic.</li>
<li><b>Numbering:</b> item numbers, exercise numbers, and the page number itself.</li>
<li><b>Missing or extra words:</b> read a sentence on both sides and check that every printed word appears once.</li>
<li><b>Tables:</b> each paradigm should have the same rows and cells, and the same words in each cell.
Compare the Sing. and Plu. columns too.</li>
</ul>

<h2>What to ignore</h2>
<ul>
<li><b>Line breaks.</b> The transcription reflows every paragraph into one continuous line.</li>
<li><b>Words split across lines.</b> A word hyphenated at a line end has been rejoined.</li>
<li><b>Running heads.</b> The book title and page number printed at the top of a page are dropped.</li>
<li><b>Spacing before punctuation.</b> The book sets a space before ; : ? and inside quotation marks; the transcription drops these spaces.</li>
<li><b>Highlighted words.</b> Yellow marks an automatic check that needs a human eye; they are not necessarily errors.</li>
</ul>

<p><b>One page is absent:</b> printed page 284 is missing from the scanned book, so it is not in this pack.
The transcription jumps from page 283 to page 285.</p>

<h2>How to report a correction</h2>
<p>Fill one row in <b>corrections.csv</b> for each problem:</p>
<table>
<tr><th>book page</th><th>nearby words</th><th>book says</th><th>transcription says</th><th>note</th></tr>
<tr><td>12</td><td>Nom. Saŋ, santo</td><td>Saŋ</td><td>San</td><td>the hooked ŋ is missing</td></tr>
</table>
<ul>
<li><b>book page:</b> the printed page number shown in the header above the image, e.g. 12.</li>
<li><b>nearby words:</b> a few words before or after the problem, so we can find it.</li>
<li><b>book says:</b> exactly what the book prints.</li>
<li><b>transcription says:</b> exactly what our text prints.</li>
<li><b>note:</b> optional. Write what is wrong if it is not obvious.</li>
</ul>
<h2>If you cannot type the marks (optional)</h2>
<p>Type the plain-letter code instead. You can also copy the word and describe the mark in the note column.</p>
<table>
<tr><th>ā ī ū</th><th>ṭ ḍ</th><th>ṇ ḷ</th><th>ṁ (dot above m)</th><th>ñ</th><th>ṅ</th><th>ŋ (hooked)</th></tr>
<tr><td>aa ii uu</td><td>.t .d</td><td>.n .l</td><td>m'</td><td>~n</td><td>"n</td><td>{ng}</td></tr>
</table>
<p>Example: <i>Saŋ</i> is typed <i>Sa{ng}</i>; <i>Brahmā</i> is typed <i>Brahmaa</i>.</p>
<p>If a whole line or table cell is missing, put <i>missing</i> in the transcription column.
Send the filled CSV back the same way you received it. Thank you.</p>
"""


def html_escape(value: str) -> str:
    """Escape text for direct insertion into HTML."""
    return html.escape(value, quote=False)


ITEM_NUMBER_RE = re.compile(r"^(\s*)(\d+)\.(?=\s)", re.MULTILINE)


def keep_item_numbers(page_text: str) -> str:
    """Escape a leading `N.` so Markdown shows the book's own item number, not a renumbered list."""
    return ITEM_NUMBER_RE.sub(r"\1\2\\.", page_text)


def build_sheet(row: Row, page_text: str, flagged: set[str]) -> str:
    """Build the review sheet for one page: image left, marked transcription right."""
    rendered = markdown.markdown(keep_item_numbers(page_text), extensions=["tables"])
    rendered = highlight(rendered, flagged)
    image = ROOT / row.image
    if image.exists():
        image_html = f'<img class="page" src="{image.as_uri()}">'
    else:
        image_html = f"<p>[image missing: {html_escape(row.image)}]</p>"
    if row.printed_page is not None:
        heading = f"Book page {row.printed_page}"
    elif row.file.startswith("f"):
        heading = f"Front matter {int(row.file[1:])}"
    else:
        heading = f"Unnumbered page {row.file}"
    return f"""
<div class="sheet">
<h1>{html_escape(heading)}</h1>
<table class="layout"><tr>
<td class="img">{image_html}</td>
<td class="text"><div class="md">{rendered}</div></td>
</tr></table>
</div>
"""


def finished_rows(rows: list[Row], page_dir: Path) -> list[Row]:
    """Keep only rows whose page file exists and is non-empty."""
    return [
        row
        for row in rows
        if (page_dir / f"{row.file}.md").exists()
        and (page_dir / f"{row.file}.md").stat().st_size > 0
    ]


def write_parts(weasyprint: Any, rows: list[Row], page_dir: Path) -> int:
    """Render one PDF per 25 pages; return the number of parts written."""
    pack_dir = TEMP / "review_pack"
    pack_dir.mkdir(parents=True, exist_ok=True)
    for stale in pack_dir.glob("part_*.pdf"):
        stale.unlink()
    by_file = flags_by_file()
    parts = 0
    for start in range(0, len(rows), PAGES_PER_PART):
        chunk = rows[start : start + PAGES_PER_PART]
        sheets: list[str] = []
        for row in chunk:
            path = page_dir / f"{row.file}.md"
            text = path.read_text(encoding="utf-8") if path.exists() else ""
            sheets.append(build_sheet(row, text, by_file.get(row.file, set())))
        document = (
            '<html><head><meta charset="utf-8"><style>'
            + SHEET_CSS
            + "</style></head><body>"
            + "".join(sheets)
            + "</body></html>"
        )
        parts += 1
        target = pack_dir / f"part_{parts:02d}.pdf"
        weasyprint.HTML(string=document).write_pdf(str(target))
    return parts


def write_how_to(weasyprint: Any) -> None:
    """Render the one-page reviewer instructions."""
    css = """
@page { size: A4 portrait; margin: 16mm; }
body { font-family: "DejaVu Serif", serif; font-size: 10pt; line-height: 1.35; color: #111; }
h1 { font-family: "DejaVu Sans", sans-serif; font-size: 16pt; margin: 0 0 4mm 0; }
h2 { font-family: "DejaVu Sans", sans-serif; font-size: 12pt; margin: 5mm 0 2mm 0; }
ul { margin: 0 0 2mm 0; padding-left: 5mm; }
li { margin: 0 0 1.2mm 0; }
table { border-collapse: collapse; width: 100%; font-size: 8.5pt; margin: 2mm 0; }
th, td { border: 0.5pt solid #777; padding: 1.5mm; text-align: left; vertical-align: top; }
th { background: #eee; }
"""
    document = f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>{HOW_TO_REVIEW}</body></html>'
    weasyprint.HTML(string=document).write_pdf(
        str(TEMP / "review_pack" / "HOW-TO-REVIEW.pdf")
    )


def cmd_pack() -> None:
    """Build the review pack: page sheets, instructions and the corrections CSV."""
    weasyprint = load_weasyprint()
    all_rows = read_pages_tsv()
    rows = finished_rows(all_rows, SRC / "pages")
    pack_dir = TEMP / "review_pack"
    pack_dir.mkdir(parents=True, exist_ok=True)
    pr.green_tmr("part PDFs")
    parts = write_parts(weasyprint, rows, SRC / "pages")
    pr.yes(f"{parts} parts, {len(rows)} of {len(all_rows)} pages")
    pr.green_tmr("HOW-TO-REVIEW")
    write_how_to(weasyprint)
    pr.yes("1 page")
    pr.green_tmr("corrections.csv")
    with (pack_dir / "corrections.csv").open(
        "w", encoding="utf-8-sig", newline=""
    ) as handle:
        csv.writer(handle, lineterminator="\n").writerow(CORRECTION_COLUMNS)
    pr.yes("header only")


def main() -> None:
    """Parse the subcommand and run it."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["fetch", "report", "assemble", "pack"])
    args = parser.parse_args()
    commands = {
        "fetch": cmd_fetch,
        "report": cmd_report,
        "assemble": cmd_assemble,
        "pack": cmd_pack,
    }
    commands[args.command]()


if __name__ == "__main__":
    main()
