"""Read-only static integrity checks for this informational site.
No external requests, secrets or browser required. Python standard library only.
"""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import sys

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("index.html", "terms.html", "privacy.html")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.duplicates = set()
        self.links = []
        self.assets = []
        self.image_alts = []
        self.tags = []
        self.meta = {}
        self.lang = ""
        self.title = ""
        self.title_open = False

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        a = dict(attrs)
        ident = a.get("id")
        if ident:
            if ident in self.ids:
                self.duplicates.add(ident)
            self.ids.add(ident)
        if tag == "html":
            self.lang = a.get("lang", "")
        if tag == "title":
            self.title_open = True
        if tag == "a":
            self.links.append(a.get("href", ""))
        if tag == "img":
            self.image_alts.append("alt" in a)
            self.assets.append(a.get("src", ""))
        if tag == "link":
            self.assets.append(a.get("href", ""))
        if tag == "meta":
            key = a.get("name") or a.get("http-equiv")
            if key:
                self.meta[key.lower()] = a.get("content", "")

    def handle_endtag(self, tag):
        if tag == "title":
            self.title_open = False

    def handle_data(self, data):
        if self.title_open:
            self.title += data


def main():
    pages = {}
    errors = []
    for name in PAGES:
        source = ROOT / name
        if not source.is_file():
            errors.append(f"{name}: missing page")
            continue
        p = Page()
        p.feed(source.read_text(encoding="utf-8"))
        p.close()
        pages[name] = p

    for name, p in pages.items():
        def require(condition, label):
            if not condition:
                errors.append(f"{name}: {label}")

        require(p.lang == "es", "expected Spanish document")
        require(bool(p.title.strip()), "empty title")
        require(p.tags.count("h1") == 1, "expected exactly one H1")
        require(p.tags.count("main") == 1 and "contenido" in p.ids, "content landmark missing")
        require("#contenido" in p.links, "skip link missing")
        require("nav" in p.tags, "navigation missing")
        require(not p.duplicates, "duplicate IDs")
        require(all(p.image_alts), "image without alt attribute")
        require(not ({"script", "form", "iframe", "object", "embed"} & set(p.tags)), "unexpected active content")
        require({"noindex", "nofollow"} <= {x.strip() for x in p.meta.get("robots", "").split(",")}, "robots restrictions changed")
        require(p.meta.get("referrer") == "no-referrer", "referrer declaration changed")
        require("default-src 'none'" in p.meta.get("content-security-policy", ""), "restrictive CSP declaration missing")
        require(all(page in p.links for page in PAGES), "main page links missing")

        for href in p.links + p.assets:
            parsed = urlsplit(href)
            if parsed.scheme or parsed.netloc:
                require(href in p.links and parsed.scheme in {"https", "mailto"}, "unexpected external dependency/link")
                continue
            path = unquote(parsed.path)
            resolved = (ROOT / (path or name)).resolve()
            require(resolved.is_relative_to(ROOT) and resolved.is_file(), f"broken internal path: {path or name}")
            if parsed.fragment:
                target = pages.get(path or name)
                require(target is not None and unquote(parsed.fragment) in target.ids, "missing internal fragment")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"PASS: {len(pages)} static pages, {sum(len(p.links) for p in pages.values())} links, "
          f"{sum(len(p.assets) for p in pages.values())} assets; local references and document declarations verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
