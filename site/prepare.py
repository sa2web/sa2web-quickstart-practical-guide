"""Add localized metadata to the assembled GitHub Pages site."""
from html import escape, unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

ROOT = "https://quickstart.sa2web.com/"


class PageHead(HTMLParser):
    """Read both the Quarto pages and the standalone exercises with implicit heads."""

    def __init__(self, document):
        super().__init__()
        self.lang = None
        self.canonical = []
        self.alternates = []
        self.descriptions = []
        self.feed(document.partition("</head>")[0].partition("<main>")[0])

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang = attrs.get("lang")
        elif tag == "link" and attrs.get("rel") == "canonical":
            self.canonical.append(attrs["href"])
        elif tag == "link" and attrs.get("rel") == "alternate" and "hreflang" in attrs:
            self.alternates.append((attrs["hreflang"], attrs["href"]))
        elif tag == "meta" and attrs.get("name") == "description":
            self.descriptions.append(attrs["content"])


def write_sitemap(folder, urls):
    # Checkout timestamps describe the build, not the last content update.
    root = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for url in urls:
        ET.SubElement(ET.SubElement(root, "url"), "loc").text = url
    ET.indent(root)
    ET.ElementTree(root).write(folder / "sitemap.xml", encoding="utf-8", xml_declaration=True)


def page_title(document):
    return unescape(document.split("<title>", 1)[1].split("</title>", 1)[0])


def prepare_page(path, lang, urls, book, description, cover):
    document = path.read_text(encoding="utf-8")
    title = page_title(document)
    if path.parent.name == "chapters":
        # Keep chapter numbers in the book itself, and shorten the search title.
        title = re.sub(r"^\d+\xa0\s*", "", title.removesuffix(f" – {book}"))
    if "Sa2web" not in title:
        title += " – Sa2web"

    tags = ["<!-- guide metadata -->"]
    if path.parent.name == "labs":
        # Standalone HTML exercises bypass Quarto's canonical-url setting.
        tags.append(f'<link rel="canonical" href="{urls[lang]}">')
    for code, url in urls.items():
        tags.append(f'<link rel="alternate" hreflang="{code}" href="{url}">')
    tags.append(f'<meta name="description" content="{escape(description)}">')
    kind = "article" if path.parent.name == "chapters" else "website"
    tags.extend([
        f'<meta property="og:type" content="{kind}">',
        f'<meta property="og:url" content="{urls[lang]}">',
        f'<meta property="og:site_name" content="{escape(book)}">',
        '<meta name="twitter:card" content="summary_large_image">',
    ])
    for key, value in [("title", title), ("description", description), ("image", cover), ("image:alt", book)]:
        tags.append(f'<meta property="og:{key}" content="{escape(value)}">')
        tags.append(f'<meta name="twitter:{key}" content="{escape(value)}">')
    tags.append("<!-- /guide metadata -->")

    # Replace only the generated head block, preserving Quarto scripts and the lesson body.
    before, after = document.split("</title>", 1)
    after = re.sub(r"^\s*<!-- guide metadata -->.*?<!-- /guide metadata -->", "", after, flags=re.S)
    prefix = before.split("<title>", 1)[0]
    document = prefix + f"<title>{escape(title)}</title>\n" + "\n".join(tags) + after
    # Match Quarto's breadcrumb, sidebar and pagination links to the directory canonical.
    document = re.sub(r'(<(?:a|link) href="\.\.?/)index\.html"', r'\1"', document)
    head = PageHead(document)
    if head.lang != lang or head.canonical != [urls[lang]] or head.descriptions != [description]:
        raise ValueError(f"{path}: check language, canonical URL and description")
    if head.alternates != list(urls.items()):
        raise ValueError(f"{path}: inconsistent language links")
    path.write_text(document, encoding="utf-8")


def prepare(folder):
    descriptions = json.loads(Path(__file__).with_name("descriptions.json").read_text(encoding="utf-8"))
    home = PageHead((folder / "index.html").read_text(encoding="utf-8"))
    editions = {code: ROOT + code.split("-")[0] + "/" for code in descriptions["index.html"]}
    expected = {**editions, "x-default": ROOT}
    if home.canonical != [ROOT] or sorted(home.alternates) != sorted(expected.items()):
        raise ValueError("Landing page URLs and edition languages disagree")

    all_urls = [ROOT]
    for lang, base in editions.items():
        edition = folder / base.removeprefix(ROOT)
        pages = {"index.html"}
        for section in ("chapters", "labs"):
            pages.update(p.relative_to(edition).as_posix() for p in (edition / section).glob("*.html"))
        if pages != descriptions.keys():
            raise ValueError(f"{lang}: check pages and descriptions for {sorted(pages ^ descriptions.keys())}")
        if not (edition / "images/cover.png").is_file():
            raise ValueError(f"{lang}: missing cover image")
        book = page_title((edition / "index.html").read_text(encoding="utf-8"))
        edition_urls = []
        for name, translations in descriptions.items():
            if not translations.get(lang, "").strip():
                raise ValueError(f"{lang}/{name}: missing description")
            suffix = "" if name == "index.html" else name
            urls = {code: url + suffix for code, url in editions.items()}
            urls["x-default"] = urls["en"] if suffix else ROOT
            prepare_page(edition / name, lang, urls, book, translations[lang], base + "images/cover.png")
            edition_urls.append(urls[lang])
        write_sitemap(edition, edition_urls)
        all_urls.extend(edition_urls)
    write_sitemap(folder, all_urls)
    print(f"Prepared {len(all_urls)} URLs across {len(editions)} editions")


if __name__ == "__main__":
    prepare(Path(sys.argv[1]))
