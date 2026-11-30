"""Add LinkedIn / Facebook / X share tags to every .html page in this folder.

1. Set SITE_URL below to your live site address (no trailing slash).
2. Put og-image.png in the assets/ folder.
3. Run from the site folder:  python add_og_tags.py

Each page keeps its own <title> and meta description as its share title and text.
Safe to run again: tags it added earlier are replaced, not duplicated.
"""
import html
import pathlib
import re

SITE_URL = "https://YOUR-SITE-URL"  # e.g. https://ginnocitra.github.io  (must be absolute)
IMAGE_PATH = "assets/og-image.png"
IMAGE_ALT = "Ginno Citra, Power BI Developer: business intelligence and automation"

START, END = "<!-- share-tags:start -->", "<!-- share-tags:end -->"
block_re = re.compile(re.escape(START) + r".*?" + re.escape(END) + r"\n?", re.S)
title_re = re.compile(r"<title>(.*?)</title>", re.S | re.I)
desc_re = re.compile(r'<meta\s+name="description"\s+content="(.*?)"\s*/?>', re.S | re.I)


def esc(text):
    return html.escape(html.unescape(text.strip()), quote=True)


for page in sorted(pathlib.Path(".").glob("*.html")):
    src = page.read_text(encoding="utf-8")
    src = block_re.sub("", src)

    title = title_re.search(src)
    desc = desc_re.search(src)
    if not title or not desc:
        print(f"skipped {page.name}: needs a <title> and a meta description")
        continue

    url = SITE_URL + "/" if page.name == "index.html" else f"{SITE_URL}/{page.name}"
    tags = f"""{START}
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ginno Citra">
<meta property="og:title" content="{esc(title.group(1))}">
<meta property="og:description" content="{esc(desc.group(1))}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/{IMAGE_PATH}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(IMAGE_ALT)}">
<meta name="twitter:card" content="summary_large_image">
{END}
"""
    src = src[: desc.end()] + "\n" + tags + src[desc.end() :].lstrip("\n")
    page.write_text(src, encoding="utf-8")
    print(f"updated {page.name}")
