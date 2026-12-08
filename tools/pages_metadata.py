"""Finalize the deployment copy using the URL returned by configure-pages."""
import sys
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

DIST = Path(__file__).resolve().parents[1] / "dist"


def prepare(base_url, directory):
    url = urlsplit(base_url)
    if url.scheme != "https" or not url.hostname or url.query or url.fragment or url.username or url.password:
        raise ValueError("Expected an HTTPS Pages base URL")
    base = base_url.rstrip("/") + "/"
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for page in sorted(directory.glob("*.html")):
        html = page.read_text(encoding="utf-8")
        if page.name.startswith("404"):
            html = html.replace('<head>', f'<head><base href="{escape(base)}">', 1)
        else:
            absolute = base + ("" if page.name == "index.html" else page.name)
            ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = absolute
            meta = f'<link rel="canonical" href="{escape(absolute)}"><meta property="og:url" content="{escape(absolute)}">'
            html = html.replace("</head>", meta + "</head>", 1)
        page.write_text(html, encoding="utf-8")
    ET.ElementTree(sitemap).write(directory / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    (directory / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    prepare(sys.argv[1], DIST)
