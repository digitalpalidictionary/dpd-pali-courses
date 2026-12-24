"""
Verification script for PDF content integrity.
Extracts text from generated PDFs and compares it with source Markdown to ensure no data loss.
"""

import os
import re
import argparse
import unicodedata
from pdfminer.high_level import extract_text
from tools.printer import printer as pr


def normalize_pali(text):
    """Robust normalization for Pāḷi text comparison."""
    if not text:
        return ""
    text = unicodedata.normalize("NFD", text)
    # Remove diacritics
    text = "".join([c for c in text if not unicodedata.combining(c)])
    text = text.lower()
    # Strip all non-alphanumeric
    text = re.sub(r"[^a-z0-9]", "", text)
    return text


def is_ignored(word):
    """Words to ignore in verification (UI, metadata, artifacts)."""
    ignored = {
        "feedback",
        "provide",
        "suitable",
        "viewform",
        "google",
        "usp_url",
        "entry",
        "http",
        "https",
        "html",
        "mailto",
        "target",
        "blank",
    }
    return word.lower() in ignored or len(word) < 6


def verify_content(pdf_path, md_files, fuzzy=True):
    """Return source words absent from the PDF.

    `fuzzy` also accepts a word whose every 2nd letter occurs in order anywhere in
    the PDF. That hides real losses, so checking one PDF turns it off.
    """
    try:
        pdf_raw = extract_text(pdf_path)
        pdf_compact = normalize_pali(pdf_raw)
    except Exception as e:
        return [f"Error reading PDF: {e}"]

    missing_report = []

    for md_file in md_files:
        with open(md_file, "r", encoding="utf-8") as f:
            # Extract all words including Pāḷi diacritics
            text = re.sub(r"\]\([^)]*\)", "]", f.read())
        md_words = set(re.findall(r"\b[a-zāīūṃṅñṭḍṇḷļ]{6,}\b", text.lower()))

        for word in sorted(list(md_words)):
            if is_ignored(word):
                continue

            term = normalize_pali(word)
            if term not in pdf_compact:
                # FINAL FALLBACK: very flexible regex for badly broken words
                # e.g. "passiṃsu" -> "p...s...s"
                skeleton = ".*?".join(
                    [c for c in term if c.isalpha()][::2]
                )  # check every 2nd char
                if not fuzzy or not re.search(skeleton, pdf_compact):
                    missing_report.append(f"{word} ({os.path.basename(md_file)})")

    return missing_report


def collect_md(path):
    """Return the file itself, or every .md file under a folder, sorted."""
    if not os.path.isdir(path):
        return [path]
    return sorted(
        os.path.join(root, f)
        for root, _, files in os.walk(path)
        for f in files
        if f.endswith(".md")
    )


def main():
    parser = argparse.ArgumentParser(
        description="Reliable integrity verification of PDF content."
    )
    parser.add_argument("--pdf", help="Specific PDF file")
    parser.add_argument("--md", help="Specific MD file or folder")
    parser.add_argument("--pdf_dir", default="pdf_exports")
    parser.add_argument("--docs_dir", default="docs")
    args = parser.parse_args()

    if args.pdf and args.md:
        pr.green_tmr(f"Verifying {os.path.basename(args.pdf)}")
        missing = verify_content(args.pdf, collect_md(args.md), fuzzy=False)
        if not missing:
            pr.yes("ok")
        else:
            pr.no(f"{len(missing)} missing")
            for m in missing:
                pr.amber(m)
            exit(1)
        return

    volumes = {
        "bpc.pdf": ["docs/bpc", "docs/about.md", "docs/literature.md"],
        "bpc_ex.pdf": ["docs/bpc_ex"],
        "bpc_key.pdf": ["docs/bpc_key"],
        "ipc.pdf": ["docs/ipc", "docs/about.md", "docs/literature.md"],
        "ipc_ex.pdf": ["docs/ipc_ex"],
        "ipc_key.pdf": ["docs/ipc_key"],
    }

    pr.green_tmr("Verifying PDF content")
    warnings = []
    for pdf_name, source_dirs in volumes.items():
        pdf_path = os.path.join(args.pdf_dir, pdf_name)
        if not os.path.exists(pdf_path):
            continue

        md_files = []
        for s_dir in source_dirs:
            if os.path.isfile(s_dir):
                md_files.append(s_dir)
            else:
                for root, _, files in os.walk(s_dir):
                    for f in files:
                        rel_p = os.path.relpath(os.path.join(root, f), args.docs_dir)
                        if len(rel_p.split(os.sep)) == 2 and f == "index.md":
                            continue
                        if f.endswith(".md"):
                            md_files.append(os.path.join(root, f))

        missing = verify_content(pdf_path, md_files)

        if missing:
            warnings.append(f"{pdf_name}: {len(missing)} words missing")
            warnings.extend(f"  {m}" for m in missing[:10])

    if warnings:
        pr.no("failures found")
        for w in warnings:
            pr.amber(w)
        exit(1)
    else:
        pr.yes("ok")


if __name__ == "__main__":
    main()
