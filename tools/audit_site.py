"""Check the generated static site and optional local release packages."""
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.targets = []
        self.languages = {}
        self.headings = 0
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "html":
            self.lang = fields["lang"]
        if tag == "h1":
            self.headings += 1
        if tag == "img":
            assert "alt" in fields, fields
        if "id" in fields:
            assert fields["id"] not in self.ids, fields
            self.ids.add(fields["id"])
        if tag == "link" and fields.get("rel") == "alternate":
            self.languages[fields["hreflang"]] = fields["href"]
        self.targets.extend(fields[key] for key in ("href", "src", "poster") if key in fields)


def audit_pages():
    pages = {p: Page(p) for p in DIST.rglob("*.html")}
    for path, page in pages.items():
        assert page.headings == 1, path
        assert set(page.languages) == {"pt-BR", "en"}, path
        for lang, ref in page.languages.items():
            alternate = pages[(path.parent / ref).resolve()]
            assert alternate.lang == lang and alternate.languages == page.languages, path
        for ref in page.targets:
            url = urlsplit(ref)
            if url.scheme == "https" and url.hostname:
                continue
            assert not url.scheme and not url.netloc and not ref.startswith("/"), ref
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            assert target.is_relative_to(DIST) and target.is_file(), (path, ref)
            if url.fragment:
                assert unquote(url.fragment) in pages[target].ids, (path, ref)
    print(f"{len(pages)} HTML pages passed local link, heading, image and language checks.")


def audit_archives():
    products = json.loads((DIST / "data/plugins.json").read_text(encoding="utf-8"))
    folder = ROOT / "distribuicao"
    if not folder.exists():
        print("Local distribution packages unavailable.")
        return
    for product in products["plugins"]:
        archives = sorted((folder / product["id"]).glob("*.zip"))
        assert archives, product["id"]
        for archive in archives:
            with ZipFile(archive) as package:
                assert package.testzip() is None, archive
                names = package.namelist()
                assert "README.md" in names, archive
                assert any("/Contents/x86_64-win/" in n and n.endswith(".vst3") for n in names), archive
                for name in names:
                    member = Path(name)
                    assert not member.anchor and ".." not in member.parts, name
            print(hashlib.sha256(archive.read_bytes()).hexdigest(), archive.name)


if __name__ == "__main__":
    audit_pages()
    audit_archives()
