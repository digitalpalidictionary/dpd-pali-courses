"""MkDocs hook that renders the clean-markup conventions and marks exercise pages on <body>."""

# Same idea as tools/markup_hook.py in study-tools, with a different folder scope: change both.

import re

from tools.clean_markup import mark_attributions, mark_underlines, stack_table_cells

# Spaced slashes only mean "stacked" in the hand-written course sources;
# docs/generated/ comes from the dpd-db exporter and uses ` / ` as plain text.
COURSE_FOLDERS = ("bpc/", "bpc_ex/", "bpc_key/", "ipc/", "ipc_ex/", "ipc_key/")

# Folders whose name goes on <body>, so identity/extra.css can left-align their
# tables. generate_pdfs.py writes the same class into the PDF HTML.
BODY_CLASS_FOLDERS = ("bpc_ex", "ipc_ex")


def on_page_markdown(markdown, page, config, files):
    """Stack cell slashes, underline `^^` pairs and right-align attributions."""
    if page.file.src_path.replace("\\", "/").startswith(COURSE_FOLDERS):
        markdown = stack_table_cells(markdown, "<br>")
    markdown = mark_underlines(markdown, "<u>", "</u>")
    return mark_attributions(markdown)


def on_post_page(output, page, config):
    """Add the exercise folder's name as a class on <body>."""
    folder = page.file.src_path.replace("\\", "/").split("/")[0]
    if folder not in BODY_CLASS_FOLDERS:
        return output
    return re.sub(r"<body\b", f'<body class="{folder}"', output, count=1)
