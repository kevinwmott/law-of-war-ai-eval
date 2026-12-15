"""Check that every quote in data/questions.json appears word for word in its cited source.

Treaty quotes are checked online. The DoD Manual site blocks scripts, so those quotes are
checked against a copy of the PDF that you download yourself:

    py verify_sources.py --manual path/to/manual.pdf
"""

import argparse
import html
import json
import re
import sys
from pathlib import Path

import requests

QUESTIONS = Path(__file__).parent / "data" / "questions.json"


def page_text(url: str) -> str:
    """Download a page and return its text with tags removed and line breaks kept."""
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=60)
    response.raise_for_status()
    text = re.sub(r"(?is)<(script|style).*?</\1>", "", response.text)
    text = re.sub(r"(?i)<(br|/?p|/?h\d|/?li|/?div)\b[^>]*>", "\n", text)
    return html.unescape(re.sub(r"<[^>]+>", "", text))


def squash(text: str) -> str:
    """Collapse all whitespace so line breaks in the source do not matter."""
    return re.sub(r"\s+", " ", text).strip()


def article_text(page: str, number: int) -> str:
    """Return the text under every heading for the article with this number."""
    # A number followed by a colon is a cross-reference at the start of a line, not a heading.
    heads = list(re.finditer(r"(?im)^\s*art(?:icle|\.)?\s*(\d+)\b(?!\s*:)", page))
    parts = []
    for i, head in enumerate(heads):
        if int(head.group(1)) == number:
            end = heads[i + 1].start() if i + 1 < len(heads) else len(page)
            parts.append(page[head.start():end])
    return squash(" ".join(parts))


def check_treaty(source: dict, page: str) -> str:
    quote = squash(source["quote"])
    if quote in article_text(page, source["article"]):
        return "OK"
    if quote in squash(page):
        return "CHECK: quote is on the page but not under that article heading"
    return "NOT FOUND"


def check_manual(source: dict, reader) -> str:
    """Look for the quote on the listed PDF page, and the section heading there or just before."""
    number = source["pdf_page"]
    pages = {n: reader.pages[n - 1].extract_text() for n in (number - 1, number)}
    if squash(source["quote"]) not in squash(pages[number]):
        return f"NOT FOUND on PDF page {number}"
    heading = rf"(?m)^\s*{re.escape(source['section'])}\.?\s+[A-Z]"
    if not any(re.search(heading, text) for text in pages.values()):
        return "CHECK: quote found but the section heading is not nearby"
    return "OK"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--manual", help="path to the DoD Law of War Manual PDF (July 2023)")
    args = parser.parse_args()
    reader = None
    if args.manual:
        from pypdf import PdfReader
        reader = PdfReader(args.manual)

    data = json.loads(QUESTIONS.read_text(encoding="utf-8"))
    pages = {doc: page_text(info["url"]) for doc, info in data["sources"].items()
             if not info.get("pdf")}
    results = []
    for q in data["questions"]:
        source = q["source"]
        if source["doc"] in pages:
            status = check_treaty(source, pages[source["doc"]])
        elif reader:
            status = check_manual(source, reader)
        else:
            status = "SKIPPED: needs --manual"
        results.append(status)
        print(f"{q['id']:<11}{source['cite']:<55}{status}")

    skipped = sum(r.startswith("SKIPPED") for r in results)
    confirmed = results.count("OK")
    print(f"\n{confirmed} of {len(results)} quotes confirmed, {skipped} skipped.")
    return 0 if confirmed + skipped == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
