"""Builds the sub-pages of sprigwren.com from pages/*.html bodies.

Each file in pages/ starts with a line "<!-- title | description | out/path/index.html -->"
followed by the page's <main> content. Run: python build.py
The home page (index.html) is hand-written and not generated.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).parent

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#ebe6da">
<meta property="og:site_name" content="Sprigwren">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://sprigwren.com/{url_path}">
<meta property="og:image" content="https://sprigwren.com/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Sprigwren: a small brown wren on a green sprig, with the words Small apps, made with care.">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/site.css">
</head>
<body>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="/">
      <svg viewBox="0 0 64 64" aria-hidden="true"><path d="M6 52c16-6 32-4 52-12" fill="none" stroke="#3f7a3a" stroke-width="4" stroke-linecap="round"/><path d="M15 30 7 12l5-2 10 17z" fill="#6e4529"/><ellipse cx="29" cy="34" rx="15" ry="12" fill="#8a5a3b"/><circle cx="43" cy="26" r="8" fill="#8a5a3b"/><path d="m50 25 8 2-8 2z" fill="#1e2b25"/><circle cx="45" cy="24.5" r="1.6" fill="#1e2b25"/></svg>
      Sprigwren
    </a>
    <nav class="site-nav" aria-label="Main">
      <a href="/hook-and-moss/"{app_current}>Hook &amp; Moss</a>
      <a href="/#contact">Contact</a>
    </nav>
  </div>
</header>
"""

FOOT = """
<footer class="site-foot">
  <div class="wrap">
    <span>© 2026 Sprigwren</span>
    <a href="/privacy/">Website privacy</a>
  </div>
</footer>
</body>
</html>
"""

for src in sorted((ROOT / "pages").glob("*.html")):
    text = src.read_text(encoding="utf8")
    m = re.match(r"<!--\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*-->\n", text)
    if not m:
        raise SystemExit(f"{src.name}: missing header comment")
    title, desc, out = m.groups()
    body = text[m.end():]
    current = ' aria-current="page"' if out == "hook-and-moss/index.html" else ""
    url_path = out.removesuffix("index.html")
    page = HEAD.format(title=title, desc=desc, app_current=current, url_path=url_path) + body + FOOT
    dest = ROOT / out
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(page, encoding="utf8")
    print("built", out)
