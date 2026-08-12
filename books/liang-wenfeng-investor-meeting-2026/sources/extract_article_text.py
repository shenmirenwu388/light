#!/usr/bin/env python3
"""Extract the main Coinlive transcript article from a saved HTML page."""

from pathlib import Path

from bs4 import BeautifulSoup


BASE = Path(__file__).resolve().parent
SOURCE = BASE / "coinlive-transcript.html"
OUTPUT = BASE / "coinlive-transcript.txt"

soup = BeautifulSoup(SOURCE.read_text(encoding="utf-8"), "html.parser")

article = soup.select_one("div[class*='detail_html']")
if article is None:
    candidates = soup.select("main, article, [class*='article'], [class*='content']")
    article = max(candidates, key=lambda element: len(element.get_text()), default=None)
if article is None:
    raise SystemExit("Could not locate article content")

for element in article.select("script, style, nav, footer, aside, form, button"):
    element.decompose()

lines = [line.strip() for line in article.get_text("\n").splitlines()]
text = "\n".join(line for line in lines if line)
OUTPUT.write_text(text + "\n", encoding="utf-8")
print(OUTPUT)
