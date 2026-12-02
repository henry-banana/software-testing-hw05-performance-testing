"""Export the HW05 Markdown documents with Vietnamese fonts and clickable links."""

import argparse
import re
from html import escape, unescape
from pathlib import Path
from urllib.parse import unquote, urlsplit

import fitz
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "ai-audit"
SOURCES = [
    ROOT / "23120262_Report.md",
    AUDIT / "AI-Audit-Report.md",
    AUDIT / "AI-Critique.md",
    *sorted(AUDIT.glob("[[]AI-0[345]]*_Vn.md")),
]
CSS = """
@font-face {font-family: Course; src: url(arial.ttf);}
@font-face {font-family: Course; src: url(arialbd.ttf); font-weight: bold;}
@font-face {font-family: Course; src: url(ariali.ttf); font-style: italic;}
body {font-family: Course; font-size: 9.8pt; line-height: 1.34; color: #253648;}
h1, h2, h3 {color: #173451; page-break-after: avoid;}
h1 {font-size: 19pt;}
h2 {font-size: 14pt;}
h3 {font-size: 11.5pt;}
p {margin: 0 0 6pt;}
table {border-collapse: collapse; width: 100%; font-size: 9pt; margin-bottom: 10pt;}
th, td {border: 0.6pt solid #bac8d5; padding: 4pt; vertical-align: top;}
th {color: #173451; text-align: left;}
a {color: #0a5488; text-decoration: underline;}
img {max-width: 100%; max-height: 205pt;}
blockquote {color: #354c62; margin-left: 10pt;}
pre, code {font-family: Course; font-size: 9pt; color: #173451;}
pre {white-space: pre-wrap;}
"""


def render(parser, source):
    body = source.read_text(encoding="utf-8")
    body = re.sub(r"^(?:\\_){45,}$", r"\\_ " * 20, body, flags=re.MULTILINE)
    html = parser.render(body)

    def image_src(match):
        relative = unquote(match.group(1))
        if "://" in relative:
            return match.group(0)
        path = (source.parent / relative).resolve().relative_to(ROOT)
        size = ' width="120"' if path == Path("ai-audit/signature.png") else ""
        return f'src="{escape(path.as_posix(), quote=True)}"{size}'

    def link_href(match):
        url = urlsplit(unescape(match.group(1)))
        if url.scheme or url.netloc or not url.path:
            return match.group(0)
        target = (source.parent / unquote(url.path)).resolve()
        if target in SOURCES:
            destination = target.with_suffix(".pdf").name
        else:
            destination = "../" + target.relative_to(ROOT).as_posix()
        return f'href="{escape(destination, quote=True)}"'

    html = re.sub(r'src="([^"]+)"', image_src, html)
    return re.sub(r'href="([^"]+)"', link_href, html)


def export(source, output, fonts, review):
    parser = MarkdownIt("gfm-like", {"html": False, "linkify": False})
    archive = fitz.Archive(str(ROOT))
    archive.add(str(fonts.resolve()))
    html = render(parser, source)
    if source.name == "AI-Audit-Report.md":
        appendix = ["AI-LOG.md"]
        for name in appendix:
            html += render(parser, AUDIT / name)
    if review:
        html = '<p style="color:#945023;font-weight:bold">BẢN REVIEW</p>' + html
    story = fitz.Story(html=html, user_css=CSS, archive=archive)
    page_rect = fitz.paper_rect("a4")

    def content_box(_index, _filled):
        return page_rect, fitz.Rect(44, 42, page_rect.width - 44, page_rect.height - 44), None

    doc = story.write_with_links(content_box)
    try:
        for index, page in enumerate(doc, 1):
            page.insert_text((44, page_rect.height - 24), "CSC13003  /  HW05  /  23120262",
                             fontsize=8, color=(.32, .4, .49))
            page.insert_text((page_rect.width - 57, page_rect.height - 24), str(index),
                             fontsize=8, color=(.32, .4, .49))
        doc.subset_fonts()
        target = output / (source.stem + ".pdf")
        doc.save(target, garbage=4, deflate=True, use_objstms=1)
        print(f"{target.name}: {len(doc)} pages")
    finally:
        doc.close()


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--output", type=Path, required=True)
    args.add_argument("--fonts", type=Path, default=Path("C:/Windows/Fonts"))
    args.add_argument("--final", action="store_true",
                      help="export PDFs without a draft label")
    values = args.parse_args()
    values.output.mkdir(parents=True, exist_ok=True)
    for source in SOURCES:
        export(source, values.output, values.fonts, review=not values.final)


if __name__ == "__main__":
    main()
