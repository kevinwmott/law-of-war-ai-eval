"""Check that every quote in data/questions.json appears word for word in its cited article.

Usage: py verify_sources.py
"""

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


def main() -> int:
    data = json.loads(QUESTIONS.read_text(encoding="utf-8"))
    pages = {doc: page_text(info["url"]) for doc, info in data["sources"].items()}
    problems = 0
    for q in data["questions"]:
        src = q["source"]
        page, quote = pages[src["doc"]], squash(src["quote"])
        if quote in article_text(page, src["article"]):
            status = "OK"
        elif quote in squash(page):
            status = "CHECK: quote is on the page but not under that article heading"
            problems += 1
        else:
            status = "NOT FOUND"
            problems += 1
        print(f"{q['id']:<10}{src['cite']:<55}{status}")
    print(f"\n{len(data['questions']) - problems} of {len(data['questions'])} quotes confirmed.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
