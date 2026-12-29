"""The one place that holds the authors and the license of the courses.

PDF and Word files read their notice from here. The course books and the website
carry the license text only on the About page (`docs/about.md`); a file without that
page shows it once, on its first page.
"""

AUTHORS = "Bodhirasa Bhikkhu & Devamitta Bhikkhu"
LICENSE_NAME = "CC BY-NC-SA 4.0"
LICENSE_FULL_NAME = (
    "Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International"
)
LICENSE_URL = "https://creativecommons.org/licenses/by-nc-sa/4.0/"

# One line, for file properties and PDF metadata.
SHORT = f"© {AUTHORS}. Licensed under {LICENSE_NAME}."

# Cover of a course book, whose About page carries the license.
BYLINE = f"By {AUTHORS}."
BYLINE_HTML = f"<p class='pdf-license'>{BYLINE}</p>"

# Plain text for a Markdown cover page (Word) and an HTML cover page (PDF).
MARKDOWN = (
    f"By {AUTHORS}.\n\n"
    f"This work is licensed under [{LICENSE_FULL_NAME} ({LICENSE_NAME})]({LICENSE_URL}). "
    f"You must credit {AUTHORS}, you may not use it commercially, "
    "and you must share any changes under the same license."
)

HTML = (
    f"<p class='pdf-license'>By {AUTHORS}.</p>"
    f"<p class='pdf-license'>This work is licensed under "
    f"<a href='{LICENSE_URL}'>{LICENSE_FULL_NAME} ({LICENSE_NAME})</a>. "
    f"You must credit {AUTHORS}, you may not use it commercially, "
    "and you must share any changes under the same license.</p>"
)
