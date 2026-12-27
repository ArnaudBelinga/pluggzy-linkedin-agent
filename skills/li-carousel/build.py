#!/usr/bin/env python3
"""
build.py - slides.json -> a 1080x1350 PDF for a LinkedIn document post.

  python3 build.py slides.json -o carousel.pdf
  python3 build.py slides.json --html slides.html     (no browser needed)

Needs Chrome, Edge, Brave or Chromium. Nothing is uploaded.
"""
import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BROWSERS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge",
]
TITLE_MAX = {"cover": 8, "point": 7, "recap": 7, "cta": 10}
CSS = """
@page { size: 1080px 1350px; margin: 0 }
* { box-sizing: border-box; margin: 0; padding: 0 }
body { font-family: Inter, "Helvetica Neue", Arial, sans-serif; color: #1f1f1f;
       -webkit-print-color-adjust: exact; print-color-adjust: exact }
section { width: 1080px; height: 1350px; padding: 96px; background: #fdf9f4; overflow: hidden;
          display: flex; flex-direction: column; break-after: page }
section:last-child { break-after: auto }
main { flex: 1; display: flex; flex-direction: column; justify-content: center }
h1 { font-size: 92px; line-height: 1.06; letter-spacing: -.03em; font-weight: 800; text-wrap: balance }
p { font-size: 46px; line-height: 1.4; margin-top: 40px; color: #4a4a4a; text-wrap: pretty }
.bar { width: 120px; height: 14px; border-radius: 7px; background: var(--accent); margin-bottom: 48px }
.cover h1 { font-size: 124px } .cover, .cta { background: var(--accent); color: var(--on) }
.cover p, .cta p { color: var(--on) } .cover .bar, .cta .bar { background: var(--on) }
ol { list-style: none; margin-top: 48px }
li { font-size: 44px; line-height: 1.3; padding: 22px 0; border-top: 2px solid #1f1f1f1f; display: flex; gap: 28px }
li b { color: var(--accent); min-width: 48px }
footer { display: flex; justify-content: space-between; font-size: 30px; font-weight: 600 }
"""


def on_colour(accent):
    """Black or white text, whichever is easier to read on the accent."""
    rgb = [int(accent[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    lum = 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]
    return "#ffffff" if 1.05 / (lum + 0.05) > (lum + 0.05) / 0.0622 else "#1f1f1f"


def check(deck):
    warn, slides = [], deck["slides"]
    if not 6 <= len(slides) <= 12:
        warn.append(f"{len(slides)} slides. 6 to 12 works best.")
    for i, s in enumerate(slides, 1):
        if s.get("kind", "point") not in TITLE_MAX:
            sys.exit(f"Slide {i}: kind must be one of {', '.join(TITLE_MAX)}")
        n, limit = len(s["title"].split()), TITLE_MAX[s.get("kind", "point")]
        if n > limit:
            warn.append(f"Slide {i}: title is {n} words, aim for {limit}.")
        if len(s.get("body", "").split()) > 25:
            warn.append(f"Slide {i}: body is over 25 words. Split it.")
        if len(s.get("items", [])) > 9:
            warn.append(f"Slide {i}: more than 9 items will not fit.")
        if "{{" in json.dumps(s):
            warn.append(f"Slide {i}: a {{{{placeholder}}}} is still there.")
    return warn


def render(deck):
    accent = deck.get("accent", "#F6821F")
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", accent):
        sys.exit("accent must look like #F6821F")
    esc, total, out = html.escape, len(deck["slides"]), []
    for i, s in enumerate(deck["slides"], 1):
        body = f"<p>{esc(s['body'])}</p>" if s.get("body") else ""
        items = "".join(f"<li><b>{n}</b><span>{esc(t)}</span></li>" for n, t in enumerate(s.get("items", []), 1))
        out.append(f"<section class=\"{s.get('kind', 'point')}\"><main><div class=\"bar\"></div>"
                   f"<h1>{esc(s['title'])}</h1>{body}{'<ol>' + items + '</ol>' if items else ''}</main>"
                   f"<footer><span>{esc(deck.get('handle', ''))}</span><span>{i}/{total}</span></footer></section>")
    return (f"<!doctype html><html><head><meta charset=\"utf-8\"><style>:root{{--accent:{accent};"
            f"--on:{on_colour(accent)}}}{CSS}</style></head><body>{''.join(out)}</body></html>")


def find_browser():
    for b in BROWSERS:
        path = b if os.path.isfile(b) else shutil.which(b)
        if path:
            return path
    sys.exit("No Chrome, Edge, Brave or Chromium found. Use --html and print it to PDF from any browser.")


def main():
    ap = argparse.ArgumentParser(description="Build a LinkedIn carousel PDF.")
    ap.add_argument("slides")
    ap.add_argument("-o", "--out", default="carousel.pdf")
    ap.add_argument("--html", help="write the HTML here and stop")
    args = ap.parse_args()

    deck = json.loads(Path(args.slides).read_text(encoding="utf-8"))
    for line in check(deck):
        print("warning:", line, file=sys.stderr)
    page = render(deck)
    if args.html:
        Path(args.html).write_text(page, encoding="utf-8")
        print(args.html)
        return
    out = Path(args.out).resolve()
    before = out.stat().st_mtime_ns if out.exists() else None
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        src = Path(tmp, "slides.html")
        src.write_text(page, encoding="utf-8")
        cmd = [find_browser(), "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={tmp}/profile",
               "--no-pdf-header-footer", f"--print-to-pdf={out}", src.as_uri()]
        try:
            subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
        except subprocess.TimeoutExpired:
            pass                      # the browser can hang after the file is written
    if not out.exists() or out.stat().st_mtime_ns == before:
        sys.exit("The browser did not write a PDF. Try --html.")
    pages = len(re.findall(rb"/Type\s*/Page\b", out.read_bytes()))
    print(f"{out}  ({pages} pages)")
    if pages != len(deck["slides"]):
        sys.exit(f"Expected {len(deck['slides'])} pages.")


if __name__ == "__main__":
    main()
