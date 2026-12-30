"""Link targets shared by the PDF and Word builds: one anchor per source file, found by full path."""

import os
import re

SITE_URL = "https://digitalpalidictionary.github.io/dpd-pali-courses/"
DOCS_ROOT = os.path.abspath("docs")


def file_anchor_id(file_path: str) -> str:
    """Anchor id unique per file: parent dir + filename (class_2/1_review.md -> class_2_1_review_md)."""
    parent = os.path.basename(os.path.dirname(file_path))
    return f"{parent}_{os.path.basename(file_path)}".replace(".", "_")


def resolve_md_links(content: str, file_path: str, known_ids: dict[str, str]) -> str:
    """Rewrite relative .md links to per-file anchors, resolved against the linking file's directory.
    Basenames repeat across classes (1_review.md), so they must be resolved by full path."""
    file_dir = os.path.dirname(os.path.abspath(file_path))

    def replacer(m: re.Match[str]) -> str:
        text, href = m.group(1), m.group(2)
        if href.startswith("http"):
            return m.group(0)
        path_part, _, fragment = href.partition("#")
        target = os.path.normpath(os.path.join(file_dir, path_part))
        anchor = known_ids.get(target)
        if anchor:
            return f"[{text}](#{anchor})"
        # Target is not in this document: link to the published site instead.
        rel = os.path.relpath(target, DOCS_ROOT).replace(os.sep, "/")
        if rel.startswith(".."):
            return m.group(0)
        page = (
            rel[: -len("index.md")]
            if rel.endswith("index.md")
            else rel[: -len(".md")] + "/"
        )
        url = SITE_URL + page + (f"#{fragment}" if fragment else "")
        return f"[{text}]({url})"

    return re.sub(
        r"(?<!!)\[([^\]]*)\]\(([^)\s]*\.md(?:#[^)\s]*)?)\)", replacer, content
    )
