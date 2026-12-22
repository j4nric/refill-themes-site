#!/usr/bin/env python3
"""Baut die statische Website refill-themes.com nach _site/.

Aufruf:  python3 build.py
Abhängigkeit: Python 3.9+ und das Paket `markdown` (pip install markdown).

Seiten (en = Hauptsprache, de unter /de/):
    /                     /de/
    /docs/                /de/docs/              Handbuch-Übersicht
    /docs/<kapitel>/      /de/docs/<kapitel>/    ein Kapitel aus content/handbuch/<lang>/NN-<kapitel>.md
    /docs/blocks/         /de/docs/blocks/       Block-Galerie (content/blocks/index.json)
    /docs/blocks/<block>/ /de/docs/blocks/<block>/  Block-Seite (content/blocks/<block>.json + texts.json)
    /docs/sections/       /de/docs/sections/     Abschnitts-Galerie (content/sections/index.json)
    /docs/sections/<s>/   /de/docs/sections/<s>/ Abschnitts-Seite (content/sections/<s>.json + texts.json)
    /changelog/           /de/changelog/         aus 16-changelog.md
    /support/             /de/support/
    /privacy/             /de/datenschutz/
    /legal-notice/        /de/impressum/
    /404.html

Sprungmarken: Jede Überschrift bekommt eine `id` aus ihrem Text (klein, Umlaute als ae/oe/ue,
ß als ss, alles andere außer a–z und 0–9 wird zu einem Bindestrich). Diese ids sind
Schnittstelle (Info-Texte im Theme-Editor verlinken darauf) – Überschriften im Handbuch
daher nur mit Bedacht umbenennen.

Alle internen Links sind relativ, damit die Seite auch unter einer Unteradresse
(z. B. Vorschau unter github.io/<repo>/) funktioniert. Ausnahme: 404.html (Wurzelpfade).
"""
from __future__ import annotations

import html
import posixpath
import re
import shutil
import unicodedata
from datetime import date
from pathlib import Path
from urllib.parse import unquote

import json

import markdown

from editor_panel import mark_html, render_panel

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content" / "handbuch"
BLOCKS = ROOT / "content" / "blocks"
SECTIONS = ROOT / "content" / "sections"
SHOTS_MANIFEST = ROOT / "content" / "shots.json"
SHOTS_CONFIG = ROOT / "shots.config.json"
ASSETS = ROOT / "assets"
OUT = ROOT / "_site"
DOMAIN = "refill-themes.com"
BASE_URL = f"https://{DOMAIN}/"
SUPPORT_MAIL = "support@refill-themes.com"
SUPPORT_FORM = "https://refillthemes.atlassian.net/helpcenter/RTS/contact-us"  # Atlassian, auch theme_support_url im Theme
LANGS = ("en", "de")
CHANGELOG_SLUG = "changelog"
YEAR = date.today().year


# --------------------------------------------------------------------------- Sprungmarken

def slugify(value: str, separator: str = "-") -> str:
    """Stabile id aus einer Überschrift, z. B. „Überschriften“ → „ueberschriften“."""
    text = value.strip().lower()
    for src, dst in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        text = text.replace(src, dst)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^a-z0-9]+", separator, text).strip(separator)
    return text or "section"


# --------------------------------------------------------------------------- Texte

T = {
    "en": {
        "skip": "Skip to content",
        "nav_label": "Main",
        "nav_docs": "Guide",
        "nav_changelog": "Changelog",
        "nav_support": "Support",
        "lang_label": "Language",
        "footer_label": "Footer",
        "legal": "Legal notice",
        "privacy": "Privacy",
        "footer_note": "Refill – a Shopify theme for products people buy again.",
        "docs_title": "Merchant guide",
        "docs_lead": "Everything about setting up and running Refill: styles, sections and blocks, product data, subscriptions and mandatory information. All labels in quotation marks appear exactly like this in the theme editor.",
        "chapters": "Chapters",
        "on_page": "On this page",
        "prev": "Previous",
        "next": "Next",
        "chapter_nav": "Chapter navigation",
        "table": "Table",
        "version": "Version",
        "changelog_title": "Changelog",
        "home_title": "Refill – Shopify theme for subscriptions and refills",
        "all_blocks": "All blocks",
        "blocks": "Blocks",
        "blocks_title": "Blocks",
        "blocks_lead": "All blocks you see in the demo stores. Click a block to see what it looks like and how to set it up.",
        "blocks_card": "{n} blocks with pictures from the demo stores",
        "shot_zoom": "Show larger",
        "zoom_title": "Enlarged picture",
        "close": "Close",
        "markers_title": "Marked in the picture",
        "markers_intro": "The numbers in the computer picture show where each setting appears.",
        "block_marker": "{name} (own block)",
        "unavail_account": "Only signed-in customers with at least one order see this block. It shows their last order with its items and a button that adds everything to the cart again. Guests don’t see it – that’s why there is no picture here.",
        "unavail_devstore": "The demo stores show a page from Shopify instead of the theme’s password page. That’s why there is no picture here.",
        "unavail_nodemo": "The demo stores don’t use this block – that’s why there is no picture here. Add it in the theme editor and look at it in the preview.",
        "unavail_nodemo_section": "The demo stores don’t use this section – that’s why there is no picture here. Add it in the theme editor and look at it in the preview.",
        "no_picture": "No picture",
        "note_product": "This block shows data of the current product and only works on product pages. For a product on other pages, use [Featured product]({fp}).",
        "note_template": "This block belongs to the “{tpl}” template. Elsewhere it shows nothing or only a note in the editor.",
        "alt_desktop": "“{name}” on a computer, example from the demo store {shop}.",
        "alt_mobile": "“{name}” on a phone.",
        "page_named": "Choose the page at the top: “{page}”",
        "other": "Other",
        "tasks_title": "What do you want to do?",
        "lookup_title": "Look it up",
        "bp_look": "What it looks like",
        "bp_find": "Where do I find it?",
        "bp_setup": "How to set it up",
        "bp_tips": "Tips",
        "shot_desktop": "Computer",
        "shot_mobile": "Phone",
        "shot_source": "Example from the demo store {shop}.",
        "shot_missing": "Pictures follow.",
        "path_store": "Online Store",
        "path_themes": "Themes",
        "path_customize": "Customize",
        "path_page": "Choose the page at the top",
        "path_add_block": "Add block",
        "home_desc": "Refill is a Shopify theme for products people buy again and again: supplements, tea, coffee and spices, natural cosmetics, pet food. Subscriptions, pack sizes, reorder and clear product facts are built in.",
        "all_sections": "All sections",
        "sections": "Sections",
        "sections_title": "Sections",
        "sections_lead": "Sections are the large building blocks of a page: header and footer, the main sections of the templates and the “Section” that holds your blocks. Click a section to see what it looks like and how to set it up.",
        "sections_card": "{n} sections: header, footer, templates",
        "sec_groups": {"header": "Header area", "footer": "Footer area", "main": "Main sections of the templates", "add": "To add to any page"},
        "path_area": "“{area}” area in the sidebar",
        "areas": {"header": "Header", "footer": "Footer", "template": "Template"},
        "path_add_section": "Add section",
        "note_fixed": "This section is a fixed part of the “{tpl}” template; it is not offered under “Add section”.",
        "note_only_tpl": "Only available on “{tpl}” pages.",
        "unavail_disabled": "The section is hidden in the demo stores – that’s why there is no picture here.",
        "blocks_in_section": "Blocks in this section:",
        "sub_title": "“{name}” block",
        "sub_in": "inside the “{parent}” block",
        "sub_marker": "{name} (block)",
        "alt_desktop_sec": "“{name}” section on a computer, example from the demo store {shop}.",
        "alt_mobile_sec": "“{name}” section on a phone.",
    },
    "de": {
        "skip": "Zum Inhalt springen",
        "nav_label": "Hauptmenü",
        "nav_docs": "Handbuch",
        "nav_changelog": "Änderungen",
        "nav_support": "Support",
        "lang_label": "Sprache",
        "footer_label": "Fußzeile",
        "legal": "Impressum",
        "privacy": "Datenschutz",
        "footer_note": "Refill – ein Shopify-Theme für Produkte, die man nachkauft.",
        "docs_title": "Händler-Handbuch",
        "docs_lead": "Alles zum Einrichten und Betreiben von Refill: Stile, Abschnitte und Blöcke, Produktdaten, Abo und Pflichtangaben. Alle Bezeichnungen in Anführungszeichen sind genau so im Theme-Editor zu finden.",
        "chapters": "Kapitel",
        "on_page": "Auf dieser Seite",
        "prev": "Zurück",
        "next": "Weiter",
        "chapter_nav": "Kapitelnavigation",
        "table": "Tabelle",
        "version": "Version",
        "changelog_title": "Änderungsprotokoll",
        "home_title": "Refill – Shopify-Theme für Abo und Nachkauf",
        "all_blocks": "Alle Blöcke",
        "blocks": "Blöcke",
        "blocks_title": "Blöcke",
        "blocks_lead": "Alle Blöcke, die Sie in den Demo-Shops sehen. Klicken Sie auf einen Block: Sie sehen, wie er aussieht und wie Sie ihn einstellen.",
        "blocks_card": "{n} Blöcke mit Bildern aus den Demo-Shops",
        "shot_zoom": "Größer anzeigen",
        "zoom_title": "Bild vergrößert",
        "close": "Schließen",
        "markers_title": "Im Bild markiert",
        "markers_intro": "Die Nummern im Computer-Bild zeigen, wo welche Einstellung wirkt.",
        "block_marker": "{name} (eigener Block)",
        "unavail_account": "Diesen Block sieht nur angemeldete Kundschaft mit mindestens einer Bestellung. Er zeigt die letzte Bestellung mit ihren Artikeln und einen Knopf, der alles erneut in den Warenkorb legt. Gäste sehen ihn nicht – darum gibt es hier kein Bild.",
        "unavail_devstore": "Die Demo-Shops zeigen statt der Passwortseite des Themes eine Seite von Shopify. Darum gibt es hier kein Bild.",
        "unavail_nodemo": "Die Demo-Shops verwenden diesen Block nicht – darum gibt es hier kein Bild. Fügen Sie ihn im Theme-Editor hinzu und sehen Sie ihn sich in der Vorschau an.",
        "unavail_nodemo_section": "Die Demo-Shops verwenden diesen Abschnitt nicht – darum gibt es hier kein Bild. Fügen Sie ihn im Theme-Editor hinzu und sehen Sie ihn sich in der Vorschau an.",
        "no_picture": "Kein Bild",
        "note_product": "Dieser Block zeigt Daten des aktuellen Produkts und wirkt nur auf Produktseiten. Für ein Produkt auf anderen Seiten nehmen Sie [Hervorgehobenes Produkt]({fp}).",
        "note_template": "Dieser Block gehört zur Vorlage „{tpl}“. An anderer Stelle zeigt er nichts oder nur einen Hinweis im Editor.",
        "alt_desktop": "„{name}“ am Computer, Beispiel aus dem Demo-Shop {shop}.",
        "alt_mobile": "„{name}“ am Handy.",
        "page_named": "Oben die Seite wählen: „{page}“",
        "other": "Weitere",
        "tasks_title": "Was möchten Sie tun?",
        "lookup_title": "Nachschlagen",
        "bp_look": "So sieht es aus",
        "bp_find": "Wo finde ich das?",
        "bp_setup": "So stellen Sie es ein",
        "bp_tips": "Tipps",
        "shot_desktop": "Computer",
        "shot_mobile": "Handy",
        "shot_source": "Beispiel aus dem Demo-Shop {shop}.",
        "shot_missing": "Bilder folgen.",
        "path_store": "Onlineshop",
        "path_themes": "Themes",
        "path_customize": "Anpassen",
        "path_page": "Oben die Seite wählen",
        "path_add_block": "Block hinzufügen",
        "home_desc": "Refill ist ein Shopify-Theme für Produkte, die Kunden regelmäßig nachkaufen: Nahrungsergänzung, Tee, Kaffee und Gewürze, Naturkosmetik, Tiernahrung. Abo, Packungsgrößen, „Erneut bestellen“ und klare Produktangaben sind eingebaut.",
        "all_sections": "Alle Abschnitte",
        "sections": "Abschnitte",
        "sections_title": "Abschnitte",
        "sections_lead": "Abschnitte sind die großen Bausteine einer Seite: Kopf- und Fußzeile, die Hauptabschnitte der Vorlagen und der „Abschnitt“, der Ihre Blöcke aufnimmt. Klicken Sie auf einen Abschnitt: Sie sehen, wie er aussieht und wie Sie ihn einstellen.",
        "sections_card": "{n} Abschnitte: Kopfzeile, Fußzeile, Vorlagen",
        "sec_groups": {"header": "Bereich Kopfzeile", "footer": "Bereich Fußzeile", "main": "Hauptabschnitte der Vorlagen", "add": "Zum Hinzufügen auf jeder Seite"},
        "path_area": "Bereich „{area}“ in der Seitenleiste",
        "areas": {"header": "Kopfzeile", "footer": "Fußzeile", "template": "Vorlage"},
        "path_add_section": "Abschnitt hinzufügen",
        "note_fixed": "Dieser Abschnitt gehört fest zur Vorlage „{tpl}“; unter „Abschnitt hinzufügen“ gibt es ihn nicht.",
        "note_only_tpl": "Nur auf Seiten der Vorlage „{tpl}“ verfügbar.",
        "unavail_disabled": "In den Demo-Shops ist der Abschnitt ausgeblendet – darum gibt es hier kein Bild.",
        "blocks_in_section": "Blöcke in diesem Abschnitt:",
        "sub_title": "Block „{name}“",
        "sub_in": "im Block „{parent}“",
        "sub_marker": "{name} (Block)",
        "alt_desktop_sec": "Abschnitt „{name}“ am Computer, Beispiel aus dem Demo-Shop {shop}.",
        "alt_mobile_sec": "Abschnitt „{name}“ am Handy.",
    },
}

# Seite im Editor (Auswahl oben) je Vorlagenart; Vorlage der Blöcke „Seitenvorlagen“.
EDITOR_PAGE = {
    "en": {"index": "Home page", "product": "Products › Default product", "collection": "Collections › Default collection",
           "list-collections": "Collections list", "article": "Blog posts › Default blog post", "blog": "Blogs › Default blog",
           "page": "Pages › Default page", "cart": "Cart", "search": "Search", "password": "Password", "404": "404 page"},
    "de": {"index": "Startseite", "product": "Produkte › Standardprodukt", "collection": "Kollektionen › Standardkollektion",
           "list-collections": "Kollektionsliste", "article": "Blogbeiträge › Standard-Blogbeitrag", "blog": "Blogs › Standardblog",
           "page": "Seiten › Standardseite", "cart": "Warenkorb", "search": "Suche", "password": "Passwort", "404": "404-Seite"},
}
TEMPLATE_NAME = {
    "en": {"cart": "Cart", "collection": "Collection", "search": "Search", "article": "Blog post", "page": "Page", "password": "Password",
           "product": "Product"},
    "de": {"cart": "Warenkorb", "collection": "Kollektion", "search": "Suche", "article": "Beitrag", "page": "Seite", "password": "Passwort",
           "product": "Produkt"},
}
# Blöcke ohne Bild: Vorlage für den Klickweg
FALLBACK_TEMPLATE = {"reorder": "index.json", "password-form": "password.json"}

# Seitenpaare (en-Schlüssel, de-Schlüssel); Schlüssel = Pfad relativ zur Wurzel mit „/“ am Ende.
PAIRS = {
    "home": ("", "de/"),
    "docs": ("docs/", "de/docs/"),
    "changelog": ("changelog/", "de/changelog/"),
    "support": ("support/", "de/support/"),
    "privacy": ("privacy/", "de/datenschutz/"),
    "legal": ("legal-notice/", "de/impressum/"),
}


def key_of(page: str, lang: str) -> str:
    return PAIRS[page][LANGS.index(lang)]


# --------------------------------------------------------------------------- Links

def href(from_key: str | None, to_key: str, fragment: str = "") -> str:
    """Link von Seite `from_key` zu `to_key` (Verzeichnis mit „/“ oder Datei)."""
    frag = f"#{fragment}" if fragment else ""
    if from_key is None:  # 404.html: Wurzelpfade
        return "/" + to_key + frag
    from_dir = from_key.rstrip("/")
    if to_key.endswith("/") or to_key == "":
        target = to_key.rstrip("/") or "."
        rel = posixpath.relpath(target, from_dir or ".")
        rel = "./" if rel == "." else rel + "/"
    else:
        rel = posixpath.relpath(to_key, from_dir or ".")
    return rel + frag


def esc(text: str) -> str:
    return html.escape(text, quote=True)


# --------------------------------------------------------------------------- Handbuch

class Chapter:
    def __init__(self, lang: str, path: Path):
        self.lang = lang
        self.file = path.name
        self.number = int(path.name[:2])
        self.slug = path.stem[3:]
        self.source = path.read_text(encoding="utf-8")
        m = re.search(r"^# (.+)$", self.source, re.M)
        self.title = m.group(1).strip() if m else self.slug
        self.summary = ""
        self.html = ""
        self.toc: list[tuple[str, str]] = []  # (id, Text) der h2
        self.ids: set[str] = set()

    @property
    def key(self) -> str:
        prefix = "" if self.lang == "en" else "de/"
        if self.slug == CHANGELOG_SLUG:
            return f"{prefix}changelog/"
        return f"{prefix}docs/{self.slug}/"


def load_chapters(lang: str) -> list[Chapter]:
    files = sorted((CONTENT / lang).glob("[0-9][0-9]-*.md"))
    return [Chapter(lang, p) for p in files]


def chapter_summaries(chapters: list[Chapter]) -> None:
    """Kurzbeschreibungen aus der Tabelle „In this guide“ des ersten Kapitels."""
    by_file = {c.file: c for c in chapters}
    first = chapters[0]
    for m in re.finditer(r"^\|\s*\[[^\]]+\]\((\d{2}-[a-z0-9-]+\.md)\)\s*\|\s*(.+?)\s*\|\s*$", first.source, re.M):
        if m.group(1) in by_file:
            by_file[m.group(1)].summary = m.group(2)
    for c in chapters:
        if not c.summary:  # erster Satz des ersten Absatzes
            para = next((b for b in c.source.split("\n\n")[1:] if b.strip() and not b.startswith(("#", "|", ">"))), "")
            c.summary = re.split(r"(?<=[.!?])\s", para.strip().replace("\n", " "), maxsplit=1)[0]


def md_inline(text: str) -> str:
    out = markdown.markdown(text)
    return re.sub(r"^<p>(.*)</p>$", r"\1", out, flags=re.S)


DUP_ID = re.compile(r'id="([a-z0-9-]+_\d+)"')


def dup_id(value: str) -> str:
    m = re.fullmatch(r"([a-z0-9-]+)_(\d+)", value)
    return f"{m.group(1)}-{int(m.group(2)) + 1}" if m else value


MD_LINK = re.compile(r'href="(\d{2}-[a-z0-9-]+\.md)?(?:#([^"]*))?"')


def render_chapter(ch: Chapter, by_file: dict[str, Chapter], lang: str) -> None:
    src = ch.source
    # Platzhalter im Handbuch durch die Support-Adresse ersetzen.
    src = src.replace("[support e-mail]", f"[{SUPPORT_MAIL}](mailto:{SUPPORT_MAIL})")
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "sane_lists", "toc"],
        extension_configs={"toc": {"slugify": slugify, "toc_depth": "2-4"}},
    )
    body = md.convert(src)

    def fix_link(m: re.Match) -> str:
        file, frag = m.group(1), m.group(2)
        frag = slugify(unquote(frag)) if frag else ""
        if file is None:
            return f'href="#{frag}"'
        target = by_file.get(file)
        if target is None:
            raise SystemExit(f"{lang}/{ch.file}: Link auf unbekanntes Kapitel {file}")
        return f'href="{href(ch.key, target.key, frag)}"'

    body = MD_LINK.sub(fix_link, body)
    # h1 entfernen (steht im Seitenkopf), Tabellen scrollbar machen.
    body = re.sub(r"<h1[^>]*>.*?</h1>\s*", "", body, count=1, flags=re.S)
    label = T[lang]["table"]
    body = body.replace("<table>", f'<div class="table-wrap" role="region" aria-label="{label}" tabindex="0"><table>')
    body = body.replace("</table>", "</table></div>")
    # Externe Links kennzeichnen.
    body = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" rel="noopener"', body)
    # Doppelte Überschriften: zweite Fassung „-2“ statt „_1“ (markdown-toc).
    body = DUP_ID.sub(lambda m: f'id="{dup_id(m.group(1))}"', body)
    ch.html = body
    ch.ids = set(re.findall(r'id="([^"]+)"', body))

    def walk(tokens):
        for t in tokens:
            if t["level"] == 2:
                ch.toc.append((dup_id(t["id"]), html.unescape(t["name"])))
            walk(t["children"])

    walk(md.toc_tokens)


# --------------------------------------------------------------------------- Seitenrahmen

def layout(*, lang: str, key: str | None, page: str | None, title: str, description: str,
           body: str, alt_key: str | None, body_class: str = "") -> str:
    t = T[lang]
    k = key  # None bei 404
    other = "de" if lang == "en" else "en"
    canonical = BASE_URL + (key or "")
    head_alt = ""
    if key is not None and alt_key is not None:
        en_key, de_key = (key, alt_key) if lang == "en" else (alt_key, key)
        head_alt = (
            f'<link rel="canonical" href="{canonical}">\n'
            f'<link rel="alternate" hreflang="en" href="{BASE_URL + en_key}">\n'
            f'<link rel="alternate" hreflang="de" href="{BASE_URL + de_key}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{BASE_URL + en_key}">\n'
        )
    home = key_of("home", lang)

    def nav_item(name: str, label: str) -> str:
        target = key_of(name, lang)
        current = page == name
        if name == "docs" and page in ("chapter", "blocks", "block", "sections", "section"):
            current = True
        aria = ' aria-current="page"' if page == name else (' aria-current="true"' if current else "")
        return f'<li><a href="{href(k, target)}"{aria}>{esc(label)}</a></li>'

    switch_target = alt_key if alt_key is not None else key_of("home", other)
    if lang == "en":
        lang_links = (
            f'<span class="lang__current" aria-current="true">EN</span>'
            f'<a href="{href(k, switch_target)}" hreflang="de" lang="de" aria-label="Deutsch">DE</a>'
        )
    else:
        lang_links = (
            f'<a href="{href(k, switch_target)}" hreflang="en" lang="en" aria-label="English">EN</a>'
            f'<span class="lang__current" aria-current="true">DE</span>'
        )
    title_full = title if page == "home" else f"{title} – Refill"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title_full)}</title>
<meta name="description" content="{esc(description)}">
{head_alt}<meta name="color-scheme" content="light dark">
<link rel="icon" href="{href(k, 'favicon.svg')}" type="image/svg+xml">
<link rel="stylesheet" href="{href(k, 'assets/style.css')}">
</head>
<body class="{body_class}">
<a class="skip-link" href="#main">{esc(t['skip'])}</a>
<header class="site-header">
  <div class="wrap site-header__inner">
    <a class="brand" href="{href(k, home)}"><span class="brand__mark" aria-hidden="true"></span>Refill<span class="brand__sub">Themes</span></a>
    <nav class="site-nav" aria-label="{esc(t['nav_label'])}">
      <ul>
        {nav_item('docs', t['nav_docs'])}
        {nav_item('changelog', t['nav_changelog'])}
        {nav_item('support', t['nav_support'])}
      </ul>
    </nav>
    <div class="lang" role="group" aria-label="{esc(t['lang_label'])}">{lang_links}</div>
  </div>
</header>
<main id="main" tabindex="-1">
{body}
</main>
<footer class="site-footer">
  <div class="wrap site-footer__inner">
    <p class="site-footer__note">{esc(t['footer_note'])}</p>
    <nav aria-label="{esc(t['footer_label'])}">
      <ul>
        <li><a href="{href(k, key_of('docs', lang))}">{esc(t['nav_docs'])}</a></li>
        <li><a href="{href(k, key_of('support', lang))}">{esc(t['nav_support'])}</a></li>
        <li><a href="{href(k, key_of('legal', lang))}">{esc(t['legal'])}</a></li>
        <li><a href="{href(k, key_of('privacy', lang))}">{esc(t['privacy'])}</a></li>
      </ul>
    </nav>
    <p class="site-footer__meta label">© {YEAR} Refill Themes</p>
  </div>
</footer>
</body>
</html>
"""


# --------------------------------------------------------------------------- Seiten

STYLES = {
    "en": [
        ("Refill", "Supplements, sports nutrition", "Factual, lines instead of fills, square shapes. Headings in Geist.",
         ("#F7F7F5", "#16191C", "#1F4FD1")),
        ("Mortar", "Spices, tea, coffee", "Cream and brown with a paprika red accent and sage as a third scheme. Headings in Fraunces.",
         ("#F7F2E8", "#2B2118", "#A9431E")),
        ("Pumice", "Natural cosmetics, drugstore", "Light cool neutral with a dusty rose accent and mint as a third scheme. Headings in Gilda Display.",
         ("#FAF8F6", "#22201F", "#A64A60")),
    ],
    "de": [
        ("Refill", "Nahrungsergänzung, Sporternährung", "Sachlich, Linien statt Flächen, eckige Formen. Überschriften in Geist.",
         ("#F7F7F5", "#16191C", "#1F4FD1")),
        ("Mortar", "Gewürze, Tee, Kaffee", "Creme und Braun mit Paprikarot als Akzent, Salbei als drittes Schema. Überschriften in Fraunces.",
         ("#F7F2E8", "#2B2118", "#A9431E")),
        ("Pumice", "Naturkosmetik, Drogerie", "Helles, kühles Neutral mit Altrosa als Akzent, Mint als drittes Schema. Überschriften in Gilda Display.",
         ("#FAF8F6", "#22201F", "#A64A60")),
    ],
}

FEATURES = {
    "en": [
        ("Subscriptions and refills", "Purchase options with a delivery timeline, subscription items in the cart, “Reorder” for returning customers.", "subscriptions"),
        ("Product facts as design", "Key figures, facts table and ingredients from metafields – empty data is hidden cleanly.", "product-data"),
        ("Mandatory information", "Manufacturer details (GPSR), information per product type and unit prices.", "compliance"),
        ("Ingredient glossary", "A page per ingredient and an A–Z overview, linked from product pages.", "ingredient-glossary"),
        ("Accessible", "Keyboard, focus, contrast and reduced motion – plus an optional accessibility panel.", "accessibility"),
        ("Fast", "Pages load ahead, images are sized correctly, structured data is included.", "performance-and-seo"),
    ],
    "de": [
        ("Abo und Nachkauf", "Kaufoptionen mit Lieferzeitleiste, Abo-Positionen im Warenkorb, „Erneut bestellen“ für Stammkunden.", "subscriptions"),
        ("Produktangaben als Gestaltung", "Kennzahlen, Datentafel und Inhaltsstoffe aus Metafeldern – fehlende Daten werden sauber ausgeblendet.", "product-data"),
        ("Pflichtangaben", "Herstellerangaben (GPSR), Angaben je Produktart und Grundpreis.", "compliance"),
        ("Inhaltsstoff-Lexikon", "Eine Seite je Inhaltsstoff und eine Übersicht von A bis Z, verlinkt von den Produktseiten.", "ingredient-glossary"),
        ("Barrierearm", "Tastatur, Fokus, Kontrast und reduzierte Bewegung – dazu ein optionales Bedienhilfen-Panel.", "accessibility"),
        ("Schnell", "Seiten laden vor, Bilder in passender Größe, strukturierte Daten inklusive.", "performance-and-seo"),
    ],
}

HOME = {
    "en": {
        "eyebrow": "Shopify theme",
        "lead": "A Shopify theme for products people buy again and again: supplements, tea, coffee and spices, natural cosmetics and drugstore products, pet food. Subscriptions, pack sizes, reorder and clear product facts are built in.",
        "cta_docs": "Read the guide",
        "cta_support": "Get support",
        "figures": [("Styles", "3"), ("Guide chapters", "{chapters}"), ("Version", "{version}"), ("Languages", "EN · DE")],
        "figures_label": "Refill at a glance",
        "styles_title": "Three styles, one code base",
        "styles_lead": "All three styles share the same code, blocks and metafields. They differ in design, home page, product template and the terms used for servings and prices.",
        "styles_more": "Compare the styles",
        "features_title": "Built in",
        "demo_title": "Demo stores",
        "demo_status": "Coming soon",
        "demo_text": "The demo stores for Refill, Mortar and Pumice are being prepared and will be linked here. The theme will be available in the Shopify Theme Store; the link follows.",
    },
    "de": {
        "eyebrow": "Shopify-Theme",
        "lead": "Ein Shopify-Theme für Produkte, die Kunden regelmäßig nachkaufen: Nahrungsergänzung, Tee, Kaffee und Gewürze, Naturkosmetik und Drogerieartikel, Tiernahrung. Abo, Packungsgrößen, „Erneut bestellen“ und klare Produktangaben sind eingebaut.",
        "cta_docs": "Zum Handbuch",
        "cta_support": "Support",
        "figures": [("Stile", "3"), ("Handbuch-Kapitel", "{chapters}"), ("Version", "{version}"), ("Sprachen", "EN · DE")],
        "figures_label": "Refill in Zahlen",
        "styles_title": "Drei Stile, ein Code",
        "styles_lead": "Alle drei Stile teilen Code, Blöcke und Metafelder. Sie unterscheiden sich in Gestaltung, Startseite, Produktvorlage und den Begriffen für Portion und Preis.",
        "styles_more": "Stile vergleichen",
        "features_title": "Eingebaut",
        "demo_title": "Demo-Shops",
        "demo_status": "Folgen in Kürze",
        "demo_text": "Die Demo-Shops für Refill, Mortar und Pumice werden gerade vorbereitet und hier verlinkt. Das Theme erscheint im Shopify Theme Store; der Link folgt.",
    },
}


def page_home(lang: str, chapters: list[Chapter], version: str) -> str:
    h, t = HOME[lang], T[lang]
    key = key_of("home", lang)
    docs = key_of("docs", lang)
    prefix = "" if lang == "en" else "de/"
    figures = "".join(
        f'<div class="figures__cell"><dt class="label">{esc(l)}</dt><dd class="data">{esc(v.format(chapters=len(chapters), version=version))}</dd></div>'
        for l, v in h["figures"]
    )
    styles = "".join(
        f"""<li class="style">
  <div class="style__swatches" aria-hidden="true">{''.join(f'<span style="background:{c}"></span>' for c in colors)}</div>
  <h3 class="style__name">{esc(name)}</h3>
  <p class="label">{esc(industry)}</p>
  <p>{esc(text)}</p>
</li>"""
        for name, industry, text, colors in STYLES[lang]
    )
    features = "".join(
        f'<li class="feature"><h3 class="feature__title"><a href="{href(key, prefix + "docs/" + slug + "/")}">{esc(title)}</a></h3><p>{esc(text)}</p></li>'
        for title, text, slug in FEATURES[lang]
    )
    body = f"""<section class="hero wrap" aria-labelledby="hero-title">
  <p class="label">{esc(h['eyebrow'])}</p>
  <h1 id="hero-title" class="hero__title">Refill</h1>
  <p class="hero__lead">{esc(h['lead'])}</p>
  <p class="actions">
    <a class="button" href="{href(key, docs)}">{esc(h['cta_docs'])}</a>
    <a class="button button--secondary" href="{href(key, key_of('support', lang))}">{esc(h['cta_support'])}</a>
  </p>
  <dl class="figures" aria-label="{esc(h['figures_label'])}">{figures}</dl>
</section>
<section class="band wrap" aria-labelledby="styles-title">
  <h2 id="styles-title">{esc(h['styles_title'])}</h2>
  <p class="band__lead">{esc(h['styles_lead'])}</p>
  <ul class="styles">{styles}</ul>
  <p><a class="link-arrow" href="{href(key, prefix + 'docs/presets/')}">{esc(h['styles_more'])}</a></p>
</section>
<section class="band wrap" aria-labelledby="features-title">
  <h2 id="features-title">{esc(h['features_title'])}</h2>
  <ul class="features">{features}</ul>
</section>
<section class="band wrap" aria-labelledby="demo-title">
  <div class="notice">
    <h2 id="demo-title">{esc(h['demo_title'])} <span class="badge">{esc(h['demo_status'])}</span></h2>
    <p>{esc(h['demo_text'])}</p>
  </div>
</section>"""
    return layout(lang=lang, key=key, page="home", title=t["home_title"], description=t["home_desc"],
                  body=body, alt_key=key_of("home", "de" if lang == "en" else "en"), body_class="page-home")


def docs_sidebar(lang: str, key: str, chapters: list[Chapter], current: Chapter | None,
                 blocks: "BlockSet | None" = None, current_block: str | None = None,
                 sections: "SectionSet | None" = None, current_section: str | None = None) -> tuple[str, str]:
    t = T[lang]
    items = []
    for c in chapters:
        aria = ' aria-current="page"' if c is current else ""
        items.append(f'<li><a href="{href(key, c.key)}"{aria}><span class="data">{c.number:02d}</span> {esc(c.title)}</a></li>')
    lst = "<ol class=\"chapter-list\">" + "".join(items) + "</ol>"
    blk = ""
    if blocks is not None and blocks.slugs:
        gkey = blocks.gallery_key(lang)
        aria = ' aria-current="page"' if current_block == "" else ""
        b_items = [f'<li><a href="{href(key, gkey)}"{aria}><span class="data" aria-hidden="true">▦</span> '
                   f'{esc(t["all_blocks"])} <span class="data docs-nav__count">{len(blocks.slugs)}</span></a></li>']
        if current_block:
            b_items.append(f'<li><a href="{href(key, blocks.key(lang, current_block))}" aria-current="page">'
                           f'<span class="data" aria-hidden="true">□</span> {esc(blocks.name(lang, current_block))}</a></li>')
        blk = f'<p class="label docs-nav__sub">{esc(t["blocks"])}</p><ul class="chapter-list">{"".join(b_items)}</ul>'
    sections = sections if sections is not None else SITE_SECTIONS
    if sections is not None and sections.slugs:
        gkey = sections.gallery_key(lang)
        aria = ' aria-current="page"' if current_section == "" else ""
        s_items = [f'<li><a href="{href(key, gkey)}"{aria}><span class="data" aria-hidden="true">▤</span> '
                   f'{esc(t["all_sections"])} <span class="data docs-nav__count">{len(sections.slugs)}</span></a></li>']
        if current_section:
            s_items.append(f'<li><a href="{href(key, sections.key(lang, current_section))}" aria-current="page">'
                           f'<span class="data" aria-hidden="true">□</span> {esc(sections.name(lang, current_section))}</a></li>')
        blk += f'<p class="label docs-nav__sub">{esc(t["sections"])}</p><ul class="chapter-list">{"".join(s_items)}</ul>'
    desktop = (f'<nav class="docs-nav docs-nav--wide" aria-label="{esc(t["docs_title"])}"><p class="label">{esc(t["chapters"])}</p>'
               f'{lst}{blk}</nav>')
    mobile = (
        f'<nav class="docs-nav docs-nav--narrow" aria-label="{esc(t["docs_title"])}"><details><summary>'
        f'{esc(t["chapters"])}</summary>{lst}{blk}</details></nav>'
    )
    return desktop, mobile


# --------------------------------------------------------------------------- Blöcke

SHOTS_DATA = ROOT / "content" / "shots"
SITE_SECTIONS = None  # SectionSet, in main() gesetzt; erscheint in der Seitenleiste aller Handbuch-Seiten


class BlockSet:
    """Block-Daten aus content/blocks/ (editor_panel.py), Texte aus texts.json, Bilder und Markierungen aus
    content/shots/<block>.json (shots.mjs). Jeder Block der Galerie (index.json) bekommt eine Block-Seite."""

    def __init__(self):
        self.index = json.loads((BLOCKS / "index.json").read_text(encoding="utf-8"))
        self.texts = json.loads((BLOCKS / "texts.json").read_text(encoding="utf-8"))
        self.shops = json.loads(SHOTS_CONFIG.read_text(encoding="utf-8"))["shops"]
        self.by_slug = {b["slug"]: b for b in self.index}
        self.data = {}
        self.shots = {}
        self.slugs = []
        for b in self.index:
            slug = b["slug"]
            path = BLOCKS / f"{slug}.json"
            if not path.exists():
                raise SystemExit(f"content/blocks/{slug}.json fehlt (python3 editor_panel.py --theme ../cadence-theme)")
            if slug not in self.texts:
                raise SystemExit(f"content/blocks/texts.json: Texte für {slug} fehlen")
            self.data[slug] = json.loads(path.read_text(encoding="utf-8"))
            sp = SHOTS_DATA / f"{slug}.json"
            if sp.exists():
                self.shots[slug] = json.loads(sp.read_text(encoding="utf-8"))
            self.slugs.append(slug)

    @staticmethod
    def gallery_key(lang: str) -> str:
        return ("" if lang == "en" else "de/") + "docs/blocks/"

    def key(self, lang: str, slug: str) -> str:
        return self.gallery_key(lang) + slug + "/"

    def name(self, lang: str, slug: str) -> str:
        if slug in self.data:
            return self.data[slug][lang]["name"]
        return self.by_slug[slug]["name"][lang]

    def image(self, lang: str, slug: str, variant: str) -> dict | None:
        """Bild (desktop, desktop_small, mobile, thumb) mit Datei, Breite, Höhe – nur wenn die Datei existiert."""
        info = self.shots.get(slug, {}).get(lang, {}).get(variant)
        if info and (ASSETS / "shots" / info["file"]).exists():
            return info
        return None

    def template(self, slug: str) -> str | None:
        return self.shots.get(slug, {}).get("template") or FALLBACK_TEMPLATE.get(slug)

    def marker(self, lang: str, key: str, slug: str, m: dict) -> tuple[str, str | None]:
        """Markierung im Bild → (Text, Linkziel oder None)."""
        data = self.data[slug]
        ids = {s_["id"] for s_ in data[lang]["settings"] if "id" in s_}
        label = marker_label(m, data, lang, self)
        if m.get("setting") in ids:
            return label, f'#{m["setting"]}'
        if m.get("block") in self.by_slug:
            return label, href(key, self.key(lang, m["block"]))
        return label, None


def img_tag(key: str, info: dict, alt: str, cls: str = "", sizes: str = "", small: dict | None = None,
            lazy: bool = True) -> str:
    c = f' class="{cls}"' if cls else ""
    src = href(key, "assets/shots/" + info["file"])
    srcset = ""
    if small and small["width"] < info["width"]:
        srcset = (f' srcset="{href(key, "assets/shots/" + small["file"])} {small["width"]}w, {src} {info["width"]}w"'
                  f' sizes="{sizes or "100vw"}"')
        src = href(key, "assets/shots/" + small["file"])
    load = ' loading="lazy"' if lazy else ""
    return (f'<img{c} src="{src}"{srcset} width="{info["width"]}" height="{info["height"]}" '
            f'alt="{esc(alt)}"{load} decoding="async">')


# Kleines, optionales Skript der Block-Seite (die Seite funktioniert ohne):
# 1. Sprungmarke auf ein Feld in einem zugeklappten Bereich → Bereich öffnen und hinscrollen.
# 2. Klick auf ein Bild → größer in einem <dialog> (Escape schließt, Fokus zurück); ohne Skript öffnet der Link das Bild.
BLOCK_SCRIPT = """<script>
(function () {
  function reveal(hash) {
    if (!hash || hash.length < 2) return;
    var el;
    try { el = document.getElementById(decodeURIComponent(hash.slice(1))); } catch (e) { return; }
    if (!el) return;
    var opened = false;
    for (var d = el.closest('details'); d; d = d.parentElement && d.parentElement.closest('details')) {
      if (!d.open) { d.open = true; opened = true; }
    }
    if (opened) el.scrollIntoView();
  }
  window.addEventListener('hashchange', function () { reveal(location.hash); });
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (a) setTimeout(function () { reveal(a.getAttribute('href')); }, 0);
  });
  reveal(location.hash);
  var dlg = document.getElementById('zoom');
  if (!dlg || typeof dlg.showModal !== 'function') return;
  var img = dlg.querySelector('img'), last = null;
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[data-zoom]');
    if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return;
    e.preventDefault();
    last = a;
    img.src = a.getAttribute('href');
    img.alt = a.querySelector('img').alt;
    dlg.showModal();
  });
  dlg.addEventListener('click', function (e) {
    if (e.target === dlg || e.target.closest('.zoom__close')) dlg.close();
  });
  dlg.addEventListener('close', function () { img.removeAttribute('src'); if (last) last.focus(); });
})();
</script>"""


def marker_label(m: dict, data: dict, lang: str, blocks: BlockSet) -> str:
    if m.get("setting"):
        s = next((x for x in data[lang]["settings"] if x.get("id") == m["setting"]), None)
        return s["label"] if s else m["setting"]
    return T[lang]["block_marker"].format(name=blocks.name(lang, m["block"]) if m["block"] in blocks.by_slug else m["block"])


def look_html(lang: str, slug: str, blocks, key: str, name: str, tx: dict) -> str:
    """„So sieht es aus“ – für Block-Seiten (BlockSet) und Abschnitts-Seiten (SectionSet)."""
    t = T[lang]
    sec = isinstance(blocks, SectionSet)
    shot = blocks.shots.get(slug, {})
    if shot.get("unavailable"):
        return f'<p class="notice">{esc(t["unavail_" + shot["unavailable"]])}</p>'
    if not sec and not shot and blocks.by_slug[slug].get("demo_uses") == 0:
        return f'<p class="notice">{esc(t["unavail_nodemo"])}</p>'
    desk = blocks.image(lang, slug, "desktop")
    mob = blocks.image(lang, slug, "mobile")
    if not desk and not mob:
        return f'<p class="notice">{esc(t["shot_missing"])}</p>'
    shop = blocks.shops.get(shot.get("shop"), {}).get("name", "")
    markers = shot.get(lang, {}).get("markers", []) if desk else []
    zoom_sr = f'<span class="visually-hidden"> ({esc(t["shot_zoom"])})</span>'
    parts = []
    if desk:
        alt = tx.get("alt_desktop") or t["alt_desktop_sec" if sec else "alt_desktop"].format(name=name, shop=shop)
        small = blocks.image(lang, slug, "desktop_small")
        dots = []
        for m in markers:
            target = blocks.marker(lang, key, slug, m)[1]
            box = m.get("box")
            # Punkt liegt im Element (kein Platz links daneben): auf die Ecke oben links setzen, damit er keinen Text verdeckt
            if box and m["x"] > box[0]:
                style = f'left:{box[0]}%;top:{m["y"]}%'
                cls = "mk mk--out"
            else:
                style = f'left:{m["x"]}%;top:{m["y"]}%'
                cls = "mk"
            if target:
                dots.append(f'<a class="{cls}" href="{target}" style="{style}" tabindex="-1" aria-hidden="true">{m["n"]}</a>')
            else:
                dots.append(f'<span class="{cls}" style="{style}" aria-hidden="true">{m["n"]}</span>')
        big = href(key, "assets/shots/" + desk["file"])
        parts.append(
            f'<figure class="shot shot--desktop"><div class="shot__frame">'
            f'<a class="shot__zoom" href="{big}" data-zoom>{img_tag(key, desk, alt, sizes="(min-width: 1100px) 860px, 100vw", small=small, lazy=False)}{zoom_sr}</a>'
            f'{"".join(dots)}</div>'
            f'<figcaption class="label">{esc(t["shot_desktop"])}</figcaption></figure>')
    side = []
    if mob:
        alt = tx.get("alt_mobile") or t["alt_mobile_sec" if sec else "alt_mobile"].format(name=name)
        big = href(key, "assets/shots/" + mob["file"])
        side.append(f'<figure class="shot shot--mobile"><a class="shot__zoom" href="{big}" data-zoom>'
                    f'{img_tag(key, mob, alt, sizes="260px")}{zoom_sr}</a>'
                    f'<figcaption class="label">{esc(t["shot_mobile"])}</figcaption></figure>')
    legend = ""
    if markers:
        lis = []
        for m in markers:
            text, target = blocks.marker(lang, key, slug, m)
            label = f'<a href="{target}">{esc(text)}</a>' if target else esc(text)
            lis.append(f'<li><span class="ep-mark" aria-hidden="true">{m["n"]}</span> '
                       f'<span class="visually-hidden">{m["n"]} = </span>{label}</li>')
        legend = (f'<div class="markers"><h3 class="markers__title">{esc(t["markers_title"])}</h3>'
                  f'<p class="markers__intro">{esc(t["markers_intro"])}</p><ol class="markers__list">{"".join(lis)}</ol></div>')
    side_html = f'<div class="shots__side">{"".join(side)}{legend}</div>' if (side or legend) else ""
    return (f'<div class="shots">{"".join(parts)}{side_html}</div>'
            f'<p class="shots__source">{esc(t["shot_source"].format(shop=shop))}</p>')


def page_block(lang: str, slug: str, blocks: BlockSet, chapters: list[Chapter]) -> str:
    t = T[lang]
    key = blocks.key(lang, slug)
    other = "de" if lang == "en" else "en"
    data = blocks.data[slug]
    tx = blocks.texts[slug][lang]
    name = data[lang]["name"]
    look = look_html(lang, slug, blocks, key, name, tx)
    # Klickweg
    category = data[lang].get("category")
    tpl = blocks.template(slug)
    kind = tpl.split(".")[0] if tpl else None
    page_step = tx.get("page") or (t["page_named"].format(page=EDITOR_PAGE[lang][kind]) if kind in EDITOR_PAGE[lang] else t["path_page"])
    steps = [t["path_store"], t["path_themes"], t["path_customize"], page_step, tx.get("add", t["path_add_block"])]
    if category:
        steps.append(category)
    steps.append(name)
    path_html = "".join(f'<li><span class="path__t">{esc(s_)}</span></li>' for s_ in steps)
    note = tx.get("where_note")
    cat_en = blocks.data[slug]["en"].get("category") or ""
    if not note and cat_en.startswith("Product:") and slug != "featured-product":
        note = t["note_product"].format(fp=href(key, blocks.key(lang, "featured-product")))
    elif not note and cat_en == "Page templates" and kind in TEMPLATE_NAME[lang]:
        note = t["note_template"].format(tpl=TEMPLATE_NAME[lang][kind])
    where_note = f'<p class="block-page__note">{md_inline(note)}</p>' if note else ""
    tip_items = tx.get("tips", [])[:3]
    tips = "".join(f"<li>{md_inline(x)}</li>" for x in tip_items)
    # Markierungen neben den Feldern
    shot = blocks.shots.get(slug, {})
    markers = shot.get(lang, {}).get("markers", []) if blocks.image(lang, slug, "desktop") else []
    marks = {m["setting"]: m["n"] for m in markers if m.get("setting")}
    nested = [(m["n"], blocks.name(lang, m["block"]) if m["block"] in blocks.by_slug else m["block"],
               href(key, blocks.key(lang, m["block"])) if m["block"] in blocks.by_slug else None)
              for m in markers if m.get("block")]
    panel = render_panel(data, lang, prefix="", level=3, marks=marks, nested=nested)
    # Kollision: ids der Seite und ids der Einstellungen
    page_ids = {"main", "look", "find", "setup", "tips", "look-title", "find-title", "setup-title", "tips-title", "zoom", "zoom-title"}
    clash = page_ids & {s_["id"] for s_ in data[lang]["settings"] if "id" in s_}
    if clash:
        raise SystemExit(f"{slug}: Einstellungs-ids {clash} kollidieren mit Sprungmarken der Seite")
    more = tx.get("more")
    more_html = ""
    if more:
        ch = next((c for c in chapters if c.slug == more[0]), None)
        if ch is None or (more[1] and more[1] not in ch.ids):
            raise SystemExit(f"{slug} ({lang}): Verweis {more} gibt es nicht")
        more_html = f'<p><a class="link-arrow" href="{href(key, ch.key, more[1])}">{esc(more[2])}</a></p>'
    tips_part = ""
    if tips or more_html:
        tips_list = f'<ul class="tips">{tips}</ul>' if tips else ""
        tips_part = f"""<section class="block-page__part" aria-labelledby="tips-title" id="tips">
        <h2 id="tips-title">{esc(t['bp_tips'])}</h2>
        {tips_list}
        {more_html}
      </section>"""
    desktop, mobile = docs_sidebar(lang, key, chapters, None, blocks, slug)
    body = f"""<div class="wrap docs">
  {desktop}
  <div class="docs__main">
    {mobile}
    <article class="block-page">
      <p class="label"><a href="{href(key, key_of('docs', lang))}">{esc(t['docs_title'])}</a> · <a href="{href(key, blocks.gallery_key(lang))}">{esc(t['blocks'])}</a></p>
      <h1>{esc(name)}</h1>
      <p class="lead">{md_inline(tx['lead'])}</p>
      <section class="block-page__part block-page__part--wide" aria-labelledby="look-title" id="look">
        <h2 id="look-title">{esc(t['bp_look'])}</h2>
        {look}
      </section>
      <section class="block-page__part" aria-labelledby="find-title" id="find">
        <h2 id="find-title">{esc(t['bp_find'])}</h2>
        <ol class="path">{path_html}</ol>
        {where_note}
      </section>
      <section class="block-page__part" aria-labelledby="setup-title" id="setup">
        <h2 id="setup-title">{esc(t['bp_setup'])}</h2>
        {panel}
      </section>
      {tips_part}
    </article>
  </div>
</div>
<dialog id="zoom" class="zoom" aria-labelledby="zoom-title"><h2 id="zoom-title" class="visually-hidden">{esc(t['zoom_title'])}</h2><button type="button" class="zoom__close">{esc(t['close'])}</button><img alt=""></dialog>
{BLOCK_SCRIPT}"""
    return layout(lang=lang, key=key, page="block", title=name, description=re.sub(r"<[^>]+>", "", md_inline(tx["lead"])),
                  body=body, alt_key=blocks.key(other, slug))


def page_blocks(lang: str, blocks: BlockSet, chapters: list[Chapter]) -> str:
    t = T[lang]
    key = blocks.gallery_key(lang)
    other = "de" if lang == "en" else "en"
    groups: dict[str, list] = {}
    for b in blocks.index:
        cat = (b.get("category") or {}).get(lang) or t["other"]
        groups.setdefault(cat, []).append(b)
    parts = []
    for gi, (cat, items) in enumerate(groups.items()):
        tiles = []
        for b in sorted(items, key=lambda x: blocks.name(lang, x["slug"]).lower()):
            slug = b["slug"]
            info = blocks.image(lang, slug, "thumb")
            pic = (img_tag(key, info, "", "tile__img") if info else
                   f'<span class="tile__img tile__img--empty" aria-hidden="true"><span>{esc(t["no_picture"])}</span></span>')
            nm = esc(blocks.name(lang, slug))
            tiles.append(f'<li class="tile"><a href="{href(key, blocks.key(lang, slug))}">{pic}'
                         f'<span class="tile__name">{nm}</span></a></li>')
        gid = "cat-" + slugify(cat)
        parts.append(f'<section class="tiles-group" aria-labelledby="{gid}"><h2 id="{gid}">{esc(cat)}</h2>'
                     f'<ul class="tiles">{"".join(tiles)}</ul></section>')
    desktop, mobile = docs_sidebar(lang, key, chapters, None, blocks, "")
    body = f"""<div class="wrap docs">
  {desktop}
  <div class="docs__main">
    {mobile}
    <p class="label"><a href="{href(key, key_of('docs', lang))}">{esc(t['docs_title'])}</a></p>
    <h1>{esc(t['blocks_title'])}</h1>
    <p class="lead">{esc(t['blocks_lead'])}</p>
    {''.join(parts)}
  </div>
</div>"""
    return layout(lang=lang, key=key, page="blocks", title=t["blocks_title"], description=t["blocks_lead"],
                  body=body, alt_key=blocks.gallery_key(other))


# --------------------------------------------------------------------------- Abschnitte (Sections)

SEC_SHOTS = SHOTS_DATA / "sections"
SEC_GROUP_ORDER = ("header", "footer", "main", "add")


class SectionSet:
    """Abschnitts-Daten aus content/sections/ (editor_panel.py --sections), Texte aus content/sections/texts.json,
    Bilder und Markierungen aus content/shots/sections/<section>.json (shots.mjs --sections).

    Eigene (private) Blöcke einer Section – z. B. „Logo“, „Menü“ der Kopfzeile – stehen auf der Abschnitts-Seite als
    Unterabschnitte mit der Sprungmarke #<block ohne _> (z. B. #header-logo) und ihre Einstellungen als
    #<block ohne _>-<setting_id> (z. B. #header-logo-logo_height)."""

    def __init__(self, shops: dict, blocks: BlockSet):
        self.blocks = blocks
        self.index = json.loads((SECTIONS / "index.json").read_text(encoding="utf-8"))
        self.texts = json.loads((SECTIONS / "texts.json").read_text(encoding="utf-8"))
        self.shops = shops
        self.by_slug = {b["slug"]: b for b in self.index}
        self.data, self.shots, self.slugs = {}, {}, []
        for b in self.index:
            slug = b["slug"]
            path = SECTIONS / f"{slug}.json"
            if not path.exists():
                raise SystemExit(f"content/sections/{slug}.json fehlt (python3 editor_panel.py --sections)")
            if slug not in self.texts:
                raise SystemExit(f"content/sections/texts.json: Texte für {slug} fehlen")
            self.data[slug] = json.loads(path.read_text(encoding="utf-8"))
            sp = SEC_SHOTS / f"{slug}.json"
            if sp.exists():
                self.shots[slug] = json.loads(sp.read_text(encoding="utf-8"))
            self.slugs.append(slug)

    @staticmethod
    def gallery_key(lang: str) -> str:
        return ("" if lang == "en" else "de/") + "docs/sections/"

    def key(self, lang: str, slug: str) -> str:
        return self.gallery_key(lang) + slug + "/"

    def name(self, lang: str, slug: str) -> str:
        return self.data[slug][lang]["name"]

    def image(self, lang: str, slug: str, variant: str) -> dict | None:
        info = self.shots.get(slug, {}).get(lang, {}).get(variant)
        if info and (ASSETS / "shots" / info["file"]).exists():
            return info
        return None

    def group(self, slug: str) -> str:
        w = self.data[slug]["where"]
        if w["group"]:
            return w["group"]
        return "add" if w["has_preset"] else "main"

    def sub(self, slug: str, block_type: str) -> dict | None:
        return next((x for x in self.data[slug]["subblocks"] if x["type"] == block_type), None)

    def marker(self, lang: str, key: str, slug: str, m: dict) -> tuple[str, str | None]:
        """{"setting": id} → Einstellung des Abschnitts; {"block": "_x"} → eigener Block; {"block": "_x", "setting": id} →
        Einstellung im eigenen Block; {"block": "name"} → Block mit Block-Seite."""
        t = T[lang]
        if m.get("block") and not m["block"].startswith("_"):
            b = m["block"]
            if b in self.blocks.by_slug:
                return t["block_marker"].format(name=self.blocks.name(lang, b)), href(key, self.blocks.key(lang, b))
            return b, None
        if m.get("block"):
            sub = self.sub(slug, m["block"])
            if sub is None:
                return m["block"], None
            bname = sub[lang]["name"]
            if m.get("setting"):
                st = next((x for x in sub[lang]["settings"] if x.get("id") == m["setting"]), None)
                if st:
                    return f'{bname}: {st["label"]}', f'#{sub["anchor"]}-{m["setting"]}'
            return t["sub_marker"].format(name=bname), f'#{sub["anchor"]}'
        st = next((x for x in self.data[slug][lang]["settings"] if x.get("id") == m.get("setting")), None)
        if st:
            return st["label"], f'#{m["setting"]}'
        return m.get("setting", ""), None


def page_section(lang: str, slug: str, secs: SectionSet, blocks: BlockSet, chapters: list[Chapter]) -> str:
    t = T[lang]
    key = secs.key(lang, slug)
    other = "de" if lang == "en" else "en"
    data = secs.data[slug]
    tx = secs.texts[slug][lang]
    name = data[lang]["name"]
    where = data["where"]
    look = look_html(lang, slug, secs, key, name, tx)
    # Klickweg
    shot = secs.shots.get(slug, {})
    tpl = shot.get("template")
    kind = tpl.split(".")[0] if tpl else (where["templates"][0] if len(where["templates"]) == 1 else None)
    steps = [t["path_store"], t["path_themes"], t["path_customize"]]
    if where["group"]:
        steps.append(t["path_area"].format(area=t["areas"][where["group"]]))
    else:
        steps.append(tx.get("page") or (t["page_named"].format(page=EDITOR_PAGE[lang][kind]) if kind in EDITOR_PAGE[lang]
                                         else t["path_page"]))
        steps.append(t["path_area"].format(area=t["areas"]["template"]))
        if where["has_preset"]:
            steps.append(tx.get("add", t["path_add_section"]))
            if data[lang].get("category"):
                steps.append(data[lang]["category"])
    steps.append(tx.get("preset") or name)
    path_html = "".join(f'<li><span class="path__t">{esc(s_)}</span></li>' for s_ in steps)
    notes = []
    if tx.get("where_note"):
        notes.append(tx["where_note"])
    tpl_only = (where.get("enabled_on") or {}).get("templates") or []
    if not where["has_preset"] and not where["group"] and len(where["templates"]) == 1 and where["templates"][0] in TEMPLATE_NAME[lang]:
        notes.append(t["note_fixed"].format(tpl=TEMPLATE_NAME[lang][where["templates"][0]]))
    elif len(tpl_only) == 1 and tpl_only[0] in TEMPLATE_NAME[lang]:
        notes.append(t["note_only_tpl"].format(tpl=TEMPLATE_NAME[lang][tpl_only[0]]))
    where_note = "".join(f'<p class="block-page__note">{md_inline(n)}</p>' for n in notes)
    # Markierungen neben den Feldern
    markers = shot.get(lang, {}).get("markers", []) if secs.image(lang, slug, "desktop") else []
    marks = {m["setting"]: m["n"] for m in markers if m.get("setting") and not m.get("block")}
    nested = [(m["n"], *secs.marker(lang, key, slug, m)) for m in markers
              if m.get("block") and not m["block"].startswith("_")]
    nested = [(n, label, url) for n, label, url in nested]
    subs = data["subblocks"]
    blocks_note = None
    if subs:
        items = []
        for sub in subs:
            if sub["parent"]:
                continue
            n = next((m["n"] for m in markers if m.get("block") == sub["type"] and not m.get("setting")), None)
            mk = mark_html(n, lang) + " " if n else ""
            items.append(f'<li>{mk}<a href="#{sub["anchor"]}">{esc(sub[lang]["name"])}</a></li>')
        blocks_note = f'<p class="ep__para">{esc(t["blocks_in_section"])}</p><ul class="ep__nested">{"".join(items)}</ul>'
    panel = render_panel(data, lang, prefix="", level=3, marks=marks, nested=nested, blocks_note=blocks_note)
    sub_html = []
    for sub in subs:
        a = sub["anchor"]
        sub_marks = {m["setting"]: m["n"] for m in markers if m.get("block") == sub["type"] and m.get("setting")}
        title = t["sub_title"].format(name=sub[lang]["name"])
        if sub["parent"]:
            parent = secs.sub(slug, sub["parent"])
            title += " – " + t["sub_in"].format(parent=parent[lang]["name"] if parent else sub["parent"])
        lead = (tx.get("subs") or {}).get(a)
        sub_html.append(
            f'<div class="sub-block" id="{a}"><h3 class="sub-block__title" id="{a}--title">{esc(title)}</h3>'
            + (f'<p class="sub-block__lead">{md_inline(lead)}</p>' if lead else "")
            + render_panel(sub, lang, prefix=a + "-", level=4, marks=sub_marks) + "</div>")
    tip_items = tx.get("tips", [])[:3]
    tips = "".join(f"<li>{md_inline(x)}</li>" for x in tip_items)
    more = tx.get("more")
    more_html = ""
    if more:
        ch = next((c for c in chapters if c.slug == more[0]), None)
        if ch is None or (more[1] and more[1] not in ch.ids):
            raise SystemExit(f"Abschnitt {slug} ({lang}): Verweis {more} gibt es nicht")
        more_html = f'<p><a class="link-arrow" href="{href(key, ch.key, more[1])}">{esc(more[2])}</a></p>'
    tips_part = ""
    if tips or more_html:
        tips_list = f'<ul class="tips">{tips}</ul>' if tips else ""
        tips_part = f"""<section class="block-page__part" aria-labelledby="tips-title" id="tips">
        <h2 id="tips-title">{esc(t['bp_tips'])}</h2>
        {tips_list}
        {more_html}
      </section>"""
    desktop, mobile = docs_sidebar(lang, key, chapters, None, blocks, None, secs, slug)
    body = f"""<div class="wrap docs">
  {desktop}
  <div class="docs__main">
    {mobile}
    <article class="block-page">
      <p class="label"><a href="{href(key, key_of('docs', lang))}">{esc(t['docs_title'])}</a> · <a href="{href(key, secs.gallery_key(lang))}">{esc(t['sections'])}</a></p>
      <h1>{esc(name)}</h1>
      <p class="lead">{md_inline(tx['lead'])}</p>
      <section class="block-page__part block-page__part--wide" aria-labelledby="look-title" id="look">
        <h2 id="look-title">{esc(t['bp_look'])}</h2>
        {look}
      </section>
      <section class="block-page__part" aria-labelledby="find-title" id="find">
        <h2 id="find-title">{esc(t['bp_find'])}</h2>
        <ol class="path">{path_html}</ol>
        {where_note}
      </section>
      <section class="block-page__part" aria-labelledby="setup-title" id="setup">
        <h2 id="setup-title">{esc(t['bp_setup'])}</h2>
        {panel}
        {"".join(sub_html)}
      </section>
      {tips_part}
    </article>
  </div>
</div>
<dialog id="zoom" class="zoom" aria-labelledby="zoom-title"><h2 id="zoom-title" class="visually-hidden">{esc(t['zoom_title'])}</h2><button type="button" class="zoom__close">{esc(t['close'])}</button><img alt=""></dialog>
{BLOCK_SCRIPT}"""
    # Sprungmarken sind Schnittstelle (Info-Texte im Theme verlinken darauf): doppelte ids nicht zulassen
    ids = re.findall(r'\sid="([^"]+)"', body)
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        raise SystemExit(f"Abschnitt {slug} ({lang}): doppelte Sprungmarken {sorted(dup)}")
    return layout(lang=lang, key=key, page="section", title=name, description=re.sub(r"<[^>]+>", "", md_inline(tx["lead"])),
                  body=body, alt_key=secs.key(other, slug))


def page_sections(lang: str, secs: SectionSet, blocks: BlockSet, chapters: list[Chapter]) -> str:
    t = T[lang]
    key = secs.gallery_key(lang)
    other = "de" if lang == "en" else "en"
    groups: dict[str, list] = {g: [] for g in SEC_GROUP_ORDER}
    for slug in secs.slugs:
        groups[secs.group(slug)].append(slug)
    parts = []
    for g, items in groups.items():
        if not items:
            continue
        tiles = []
        for slug in items:
            info = secs.image(lang, slug, "thumb")
            pic = (img_tag(key, info, "", "tile__img") if info else
                   f'<span class="tile__img tile__img--empty" aria-hidden="true"><span>{esc(t["no_picture"])}</span></span>')
            tiles.append(f'<li class="tile"><a href="{href(key, secs.key(lang, slug))}">{pic}'
                         f'<span class="tile__name">{esc(secs.name(lang, slug))}</span></a></li>')
        gid = "group-" + g
        parts.append(f'<section class="tiles-group" aria-labelledby="{gid}"><h2 id="{gid}">{esc(t["sec_groups"][g])}</h2>'
                     f'<ul class="tiles">{"".join(tiles)}</ul></section>')
    desktop, mobile = docs_sidebar(lang, key, chapters, None, blocks, None, secs, "")
    body = f"""<div class="wrap docs">
  {desktop}
  <div class="docs__main">
    {mobile}
    <p class="label"><a href="{href(key, key_of('docs', lang))}">{esc(t['docs_title'])}</a></p>
    <h1>{esc(t['sections_title'])}</h1>
    <p class="lead">{esc(t['sections_lead'])}</p>
    {''.join(parts)}
  </div>
</div>"""
    return layout(lang=lang, key=key, page="sections", title=t["sections_title"], description=t["sections_lead"],
                  body=body, alt_key=secs.gallery_key(other))


# --------------------------------------------------------------------------- Block-Links im Handbuch

def link_blocks(body: str, lang: str, from_key: str, blocks: BlockSet) -> str:
    """Erwähnungen von Blöcken im Kapitel auf die Block-Seite verlinken – je Abschnitt (h2) nur das erste Vorkommen.

    Erkannt werden: erste Zelle einer Tabelle mit Spaltenkopf „Block“ und Namen in Anführungszeichen direkt neben dem
    Wort Block/Blöcke („Block „Gruppe““, „„Spalten“-Block“). Nicht in Überschriften und vorhandenen Links."""
    word = r"(?:Blocks?|Blöcke[n]?|Blockes)" if lang == "de" else r"(?:[Bb]locks?)"
    names = [(blocks.name(lang, s), s) for s in blocks.slugs]
    return link_names(body, lang, from_key, names, lambda s: blocks.key(lang, s), word, "Block", "-Block")


def link_sections(body: str, lang: str, from_key: str, secs: "SectionSet") -> str:
    """Wie link_blocks für Abschnitte: Abschnitt „Kopfzeile“, „Fußzeile“-Abschnitt, Section „Scroll-Story“,
    “Header” section; Tabellen mit Spaltenkopf „Abschnitt“/„Section“."""
    word = r"(?:Abschnitts?|Abschnitte[n]?|Section)" if lang == "de" else r"(?:[Ss]ections?)"
    names = [(secs.name(lang, s), s) for s in secs.slugs]
    head = "Abschnitt" if lang == "de" else "Section"
    return link_names(body, lang, from_key, names, lambda s: secs.key(lang, s), word, head, "-Abschnitt")


def link_names(body: str, lang: str, from_key: str, names: list, key_fn, word: str, table_head: str, suffix: str) -> str:
    qa, qb = ("„", "“") if lang == "de" else ("“", "”")
    names = sorted(names, key=lambda x: -len(x[0]))
    chunks = re.split(r"(?=<h2[ >])", body)
    out = []
    for chunk in chunks:
        done: set[str] = set()
        # Bereiche, in denen nicht verlinkt wird
        def blocked(pos: int, text: str) -> bool:
            for tag in ("a", "h1", "h2", "h3", "h4", "code"):
                o = text.rfind(f"<{tag}", 0, pos)
                if o >= 0 and (o + len(tag) + 1 < len(text)) and text[o + len(tag) + 1] in " >":
                    c = text.rfind(f"</{tag}>", 0, pos)
                    if c < o:
                        return True
            return False
        # 1. Tabellen mit Spaltenkopf „Block“
        def table_sub(tm: re.Match) -> str:
            tbl = tm.group(0)
            if not re.search(rf"<th[^>]*>\s*{table_head}\s*</th>", tbl):
                return tbl
            def cell(cm: re.Match) -> str:
                txt = html.unescape(cm.group(2))
                slug = next((s for n, s in names if n == txt), None)
                if not slug or slug in done:
                    return cm.group(0)
                done.add(slug)
                return f'{cm.group(1)}<a href="{href(from_key, key_fn(slug))}">{cm.group(2)}</a></td>'
            return re.sub(r"(<tr>\s*<td[^>]*>)([^<]+)</td>", cell, tbl)
        chunk = re.sub(r"<table>.*?</table>", table_sub, chunk, flags=re.S)
        # 2. Fließtext
        for n, slug in names:
            if slug in done:
                continue
            q = re.escape(esc(n).replace("&quot;", '"'))
            pat = re.compile(rf"({word}\s+(?:<strong>)?){qa}({q}){qb}|{qa}({q}){qb}((?:</strong>)?(?:{suffix}|\s+{word}))")
            for m in pat.finditer(chunk):
                if blocked(m.start(), chunk):
                    continue
                inner = m.group(2) or m.group(3)
                start = m.start(2) - len(qa) if m.group(2) else m.start(3) - len(qa)
                end = start + len(qa) + len(inner) + len(qb)
                link = f'<a href="{href(from_key, key_fn(slug))}">{qa}{inner}{qb}</a>'
                chunk = chunk[:start] + link + chunk[end:]
                done.add(slug)
                break
        out.append(chunk)
    return "".join(out)


# Aufgaben-Kacheln der Einstiegsseite: (Titel, Satz, [(Linktext, Ziel)]); Ziel = ("kapitel", "id") oder ("block", slug)
TASKS = {
    "de": [
        ("Startseite gestalten", "Bilder, Texte und Abschnitte der Startseite anpassen.",
         [("Startseite in 4 Schritten", ("getting-started", "startseite")), ("Bild mit Text", ("block", "image-banner")),
          ("Text", ("block", "text")), ("Produkte aus Kollektion", ("block", "product-grid")),
          ("Abschnitt", ("section", "custom-section")), ("Abschnitte und Blöcke", ("sections-and-blocks", ""))]),
        ("Farben und Schriften ändern", "Ihre Markenfarben und Schriften für den ganzen Shop.",
         [("Farben", ("getting-started", "farben")), ("Markenfarben", ("getting-started", "markenfarben")),
          ("Schriften", ("getting-started", "schriften")), ("Stile im Vergleich", ("presets", ""))]),
        ("Menü bauen", "Hauptmenü, Mega-Menü und Menü am Handy.",
         [("Menüs anlegen", ("getting-started", "menues")), ("Hauptmenü und Mega-Menü", ("header", "hauptmenue-und-mega-menue")),
          ("Menü am Handy", ("header", "mobiles-menue")), ("Block „Menü“ der Kopfzeile", ("section", "header#header-menu"))]),
        ("Kopf- und Fußzeile", "Logo, Ankündigungen, Fußzeile und Popup – auf jeder Seite.",
         [("Kopfzeile", ("section", "header")), ("Logo", ("section", "header#header-logo")),
          ("Ankündigungsleiste", ("section", "announcement-bar")), ("Fußzeile", ("section", "footer")),
          ("Popup", ("section", "popup")), ("Alle Abschnitte", ("section", ""))]),
        ("Abo anbieten", "Kundschaft bestellt regelmäßig – automatisch.",
         [("Abo-Plan anlegen", ("subscriptions", "1-abo-plan-anlegen")),
          ("Abo auf der Produktseite", ("subscriptions", "2-kaufoptionen-auf-der-produktseite")),
          ("Block „Kaufoptionen“", ("block", "purchase-options")),
          ("Abo ist nicht sichtbar", ("faq", "das-abo-ist-nicht-sichtbar"))]),
        ("Produktseite anpassen", "Bilder, Preis, Kaufknopf und Produktangaben.",
         [("Aufbau der Produktseite", ("product-page", "aufbau-der-vorlage")),
          ("Produktangaben einrichten", ("product-data", "uebersicht")),
          ("Produktbilder", ("block", "product-media")), ("Kennzahlen", ("block", "product-metrics")),
          ("Icon mit Text", ("block", "icon-with-text")), ("Abschnitt „Produktempfehlungen“", ("section", "product-recommendations"))],
         "Viele Angaben kommen aus Metafeldern. Ein Metafeld ist ein zusätzliches Feld am Produkt, z. B. für die Tagesdosis."),
        ("Pflichtangaben und Rechtliches", "Hersteller, Grundpreis, Rechtstexte – vor dem Start prüfen.",
         [("Hersteller (GPSR)", ("compliance", "1-hersteller-gpsr")), ("Grundpreis", ("compliance", "3-grundpreis")),
          ("Block „Pflichtangaben“", ("block", "mandatory-info")), ("Block „Produktsicherheit“", ("block", "product-safety")),
          ("Vor dem Start prüfen", ("compliance", "5-vor-dem-start-pruefen")),
          ("Altersabfrage", ("section", "age-verification")),
          ("Barrierefreiheitserklärung", ("accessibility", "barrierefreiheitserklaerung-anlegen"))]),
        ("Sprachen und Länder", "Shop in mehreren Sprachen, Auswahl von Land und Sprache.",
         [("Land und Sprache", ("header", "land-und-sprache")),
          ("Anrede: du oder Sie", ("getting-started", "anrede-der-kundschaft")),
          ("Auswahl fehlt", ("faq", "land-oder-sprachauswahl-fehlt"))]),
        ("Shop veröffentlichen", "Die letzten Prüfungen, bevor Kundschaft kommt.",
         [("Vor dem Veröffentlichen", ("getting-started", "3-vor-dem-veroeffentlichen")),
          ("Bilder und Ladezeit", ("performance-and-seo", "bilder")),
          ("Häufige Fragen", ("faq", ""))]),
    ],
    "en": [
        ("Design your home page", "Change images, texts and sections of your home page.",
         [("Home page in 4 steps", ("getting-started", "home-page")), ("Image with text", ("block", "image-banner")),
          ("Text", ("block", "text")), ("Products from collection", ("block", "product-grid")),
          ("Section", ("section", "custom-section")), ("Sections and blocks", ("sections-and-blocks", ""))]),
        ("Change colors and fonts", "Your brand colors and fonts for the whole store.",
         [("Colors", ("getting-started", "colors")), ("Brand colors", ("getting-started", "brand-colors")),
          ("Fonts", ("getting-started", "fonts")), ("Compare the styles", ("presets", ""))]),
        ("Build your menu", "Main menu, mega menu and the menu on phones.",
         [("Create menus", ("getting-started", "menus")), ("Main menu and mega menu", ("header", "main-menu-and-mega-menu")),
          ("Menu on phones", ("header", "mobile-menu")), ("Header “Menu” block", ("section", "header#header-menu"))]),
        ("Header and footer", "Logo, announcements, footer and popup – on every page.",
         [("Header", ("section", "header")), ("Logo", ("section", "header#header-logo")),
          ("Announcement bar", ("section", "announcement-bar")), ("Footer", ("section", "footer")),
          ("Popup", ("section", "popup")), ("All sections", ("section", ""))]),
        ("Offer subscriptions", "Customers order regularly – automatically.",
         [("Create a subscription plan", ("subscriptions", "1-create-a-subscription-plan")),
          ("Subscriptions on the product page", ("subscriptions", "2-purchase-options-on-the-product-page")),
          ("“Purchase options” block", ("block", "purchase-options")),
          ("Subscription not visible", ("faq", "the-subscription-is-not-visible"))]),
        ("Customize the product page", "Images, price, buy button and product facts.",
         [("How the product page is set up", ("product-page", "how-the-template-is-set-up")),
          ("Set up product data", ("product-data", "overview")),
          ("Product media", ("block", "product-media")), ("Key figures", ("block", "product-metrics")),
          ("Icon with text", ("block", "icon-with-text")), ("“Product recommendations” section", ("section", "product-recommendations"))],
         "Many facts come from metafields. A metafield is an extra field on a product, for example for the daily dose."),
        ("Mandatory information and legal", "Manufacturer, unit price, policies – check before launch.",
         [("Manufacturer (GPSR)", ("compliance", "1-manufacturer-gpsr")), ("Unit price", ("compliance", "3-unit-price")),
          ("“Mandatory information” block", ("block", "mandatory-info")), ("“Product safety” block", ("block", "product-safety")),
          ("Check before launch", ("compliance", "5-check-before-launch")),
          ("Age verification", ("section", "age-verification")),
          ("Accessibility statement", ("accessibility", "creating-an-accessibility-statement"))]),
        ("Languages and countries", "Store in several languages, country and language selector.",
         [("Country and language", ("header", "country-and-language")),
          ("Selector is missing", ("faq", "country-or-language-selector-is-missing"))]),
        ("Publish your store", "Final checks before customers arrive.",
         [("Before you publish", ("getting-started", "3-before-you-publish")),
          ("Images and loading speed", ("performance-and-seo", "images")),
          ("FAQ", ("faq", ""))]),
    ],
}


def page_docs_index(lang: str, chapters: list[Chapter], blocks: BlockSet, secs: "SectionSet") -> str:
    t = T[lang]
    key = key_of("docs", lang)
    by_slug = {c.slug: c for c in chapters}
    tiles = []
    for i, task in enumerate(TASKS[lang], 1):
        title, text, links = task[0], task[1], task[2]
        note = task[3] if len(task) > 3 else ""
        lis = []
        for label, (target, frag) in links:
            if target == "block":
                if frag not in blocks.slugs:
                    raise SystemExit(f"Aufgabe {title}: Block-Seite {frag} gibt es nicht")
                url = href(key, blocks.key(lang, frag))
            elif target == "section":
                slug_, _, anchor = frag.partition("#")
                if slug_ and slug_ not in secs.slugs:
                    raise SystemExit(f"Aufgabe {title}: Abschnitts-Seite {slug_} gibt es nicht")
                if anchor and not any(x["anchor"] == anchor for x in secs.data[slug_]["subblocks"]):
                    raise SystemExit(f"Aufgabe {title}: Sprungmarke {frag} gibt es nicht")
                url = href(key, secs.key(lang, slug_) if slug_ else secs.gallery_key(lang), anchor)
            else:
                ch = by_slug.get(target)
                if ch is None or (frag and frag not in ch.ids):
                    raise SystemExit(f"Aufgabe {title}: Verweis {target}#{frag} gibt es nicht")
                url = href(key, ch.key, frag)
            lis.append(f'<li><a href="{url}">{esc(label)}</a></li>')
        note_html = f'<p class="task__note">{esc(note)}</p>' if note else ""
        tid = f"task-{i}"
        tiles.append(f'<li class="task" aria-labelledby="{tid}"><span class="task__n data" aria-hidden="true">{i:02d}</span>'
                     f'<h2 id="{tid}" class="task__title">{esc(title)}</h2><p class="task__text">{esc(text)}</p>'
                     f'<ul class="task__links">{"".join(lis)}</ul>{note_html}</li>')
    rows = "".join(
        f'<li class="toc-card"><a href="{href(key, c.key)}"><span class="data">{c.number:02d}</span>'
        f'<span class="toc-card__title">{esc(c.title)}</span></a><p>{md_inline(c.summary)}</p></li>'
        for c in chapters
    )
    gallery_thumbs = ""
    thumbs = [blocks.image(lang, s, "thumb") for s in ("image-banner", "icon-with-text", "product-media", "text")]
    thumbs = [i for i in thumbs if i]
    if thumbs:
        gallery_thumbs = '<span class="gallery-card__imgs" aria-hidden="true">' + "".join(
            img_tag(key, i, "") for i in thumbs[:3]) + "</span>"
    gallery = (f'<a class="gallery-card" href="{href(key, blocks.gallery_key(lang))}">{gallery_thumbs}'
               f'<span class="gallery-card__body"><span class="toc-card__title">{esc(t["blocks_title"])}</span>'
               f'<span class="gallery-card__text">{esc(t["blocks_card"].format(n=len(blocks.index)))}</span></span></a>')
    sthumbs = [secs.image(lang, s_, "thumb") for s_ in ("header", "footer", "product")]
    sthumbs = [i for i in sthumbs if i]
    s_imgs = ('<span class="gallery-card__imgs" aria-hidden="true">' + "".join(img_tag(key, i, "") for i in sthumbs)
              + "</span>") if sthumbs else ""
    gallery += (f'<a class="gallery-card" href="{href(key, secs.gallery_key(lang))}">{s_imgs}'
                f'<span class="gallery-card__body"><span class="toc-card__title">{esc(t["sections_title"])}</span>'
                f'<span class="gallery-card__text">{esc(t["sections_card"].format(n=len(secs.slugs)))}</span></span></a>')
    desktop, mobile = docs_sidebar(lang, key, chapters, None, blocks)
    body = f"""<div class="wrap docs">
  {desktop}
  <div class="docs__main">
    <p class="label">{esc(t['docs_title'])}</p>
    <h1>{esc(t['tasks_title'])}</h1>
    <ul class="tasks">{''.join(tiles)}</ul>
    <section class="lookup" aria-labelledby="lookup-title">
      <h2 id="lookup-title">{esc(t['lookup_title'])}</h2>
      {gallery}
      <h3 class="lookup__sub">{esc(t['chapters'])}</h3>
      <ol class="toc-cards">{rows}</ol>
    </section>
  </div>
</div>"""
    return layout(lang=lang, key=key, page="docs", title=t["docs_title"], description=t["docs_lead"],
                  body=body, alt_key=key_of("docs", "de" if lang == "en" else "en"))


def page_chapter(lang: str, ch: Chapter, chapters: list[Chapter], alt: Chapter | None, blocks: BlockSet,
                 secs: "SectionSet") -> str:
    t = T[lang]
    key = ch.key
    i = chapters.index(ch)
    prev_c = chapters[i - 1] if i > 0 else None
    next_c = chapters[i + 1] if i + 1 < len(chapters) else None
    desktop, mobile = docs_sidebar(lang, key, chapters, ch, blocks)
    content = (ch.html if ch.slug == CHANGELOG_SLUG
               else link_sections(link_blocks(ch.html, lang, key, blocks), lang, key, secs))
    toc = ""
    if len(ch.toc) > 1 and ch.slug != CHANGELOG_SLUG:
        toc = (f'<nav class="on-page" aria-labelledby="on-page-title"><h2 id="on-page-title" class="label">{esc(t["on_page"])}</h2><ul>'
               + "".join(f'<li><a href="#{i_}">{esc(n)}</a></li>' for i_, n in ch.toc)
               + "</ul></nav>")
    pager = '<nav class="pager" aria-label="' + esc(t["chapter_nav"]) + '">'
    if prev_c:
        pager += f'<a class="pager__prev" href="{href(key, prev_c.key)}" rel="prev"><span class="label">{esc(t["prev"])}</span>{esc(prev_c.title)}</a>'
    if next_c:
        pager += f'<a class="pager__next" href="{href(key, next_c.key)}" rel="next"><span class="label">{esc(t["next"])}</span>{esc(next_c.title)}</a>'
    pager += "</nav>"
    page = "changelog" if ch.slug == CHANGELOG_SLUG else "chapter"
    body = f"""<div class="wrap docs">
  {desktop}
  <div class="docs__main">
    {mobile}
    <article class="prose">
      <p class="label"><a href="{href(key, key_of('docs', lang))}">{esc(t['docs_title'])}</a> · {ch.number:02d}</p>
      <h1>{esc(ch.title)}</h1>
      {toc}
      {content}
    </article>
    {pager}
  </div>
</div>"""
    return layout(lang=lang, key=key, page=page, title=ch.title, description=re.sub(r"<[^>]+>", "", md_inline(ch.summary)),
                  body=body, alt_key=alt.key if alt else None)


def page_simple(lang: str, page: str, title: str, description: str, inner: str) -> str:
    key = key_of(page, lang)
    body = f'<div class="wrap simple"><article class="prose">\n<h1>{esc(title)}</h1>\n{inner}\n</article></div>'
    return layout(lang=lang, key=key, page=page, title=title, description=description, body=body,
                  alt_key=key_of(page, "de" if lang == "en" else "en"))


def page_support(lang: str) -> str:
    key = key_of("support", lang)
    prefix = "" if lang == "en" else "de/"
    docs = href(key, key_of("docs", lang))
    faq = href(key, prefix + "docs/faq/")
    changelog = href(key, key_of("changelog", lang))
    policy_id = "support-policy" if lang == "en" else "support-richtlinie"
    code_id = "custom-code-and-custom-liquid" if lang == "en" else "eigener-code-und-eigenes-liquid"
    policy = href(key, prefix + "docs/support/", policy_id)
    code = href(key, prefix + "docs/support/", code_id)
    mail = f'<a href="mailto:{SUPPORT_MAIL}">{SUPPORT_MAIL}</a>'
    if lang == "en":
        title, desc = "Support", "Questions about the Refill theme? Submit a support request using our form – we reply within 2 business days."
        inner = f"""<p class="lead">Questions about Refill, something not working as described? Submit a support request – we reply within 2 business days.</p>
<div class="contact">
  <p class="label">Support form</p>
  <p class="actions contact__actions"><a class="button" href="{SUPPORT_FORM}" rel="noopener">Submit a support request</a></p>
  <p class="contact__alt">If the form does not load: {mail}</p>
</div>
<h2 id="what-to-include">What to include in your request</h2>
<ul>
  <li><strong>Store URL</strong> – your <code>…myshopify.com</code> address (not only your own domain).</li>
  <li><strong>Theme and version</strong> – for example <span class="data">Refill 1.0.0</span>. Changes per version are listed in the <a href="{changelog}">changelog</a>.</li>
  <li><strong>Description</strong> – what you expected and what happened instead, with a link to the page concerned. If it only happens on phones or in one browser, please say so.</li>
  <li><strong>Screenshots</strong> or a short screen recording, ideally with the theme editor open on the block or section concerned.</li>
</ul>
<p>Please do not send passwords or staff account access. If we need access to your store, we will ask for it as a collaborator request.</p>
<h2 id="support-policy">Support policy</h2>
<p>Support covers questions about settings and features, bugs in the theme and updates. Customizations, third-party apps and code you changed yourself are not included. We reply within <strong>2 business days</strong> (Monday to Friday), in English or German.</p>
<p><a class="link-arrow" href="{policy}">Read the full support policy</a></p>
<p>Adding your own code, for example in “Custom Liquid”? Duplicate the theme first. Support does not cover the code itself; for code changes we recommend a Shopify Partner. See <a href="{code}">Custom code and “Custom Liquid”</a>.</p>
<h2 id="before-you-write">Before you write</h2>
<p>Many questions are answered in the <a href="{docs}">merchant guide</a>. A good place to start is the <a href="{faq}">FAQ</a> – for example when a block does not appear or a metafield shows no value.</p>"""
    else:
        title, desc = "Support", "Fragen zum Theme Refill? Stellen Sie eine Support-Anfrage über unser Formular – wir antworten innerhalb von 2 Werktagen."
        inner = f"""<p class="lead">Fragen zu Refill, oder etwas funktioniert nicht wie beschrieben? Stellen Sie eine Support-Anfrage – wir antworten innerhalb von 2 Werktagen.</p>
<div class="contact">
  <p class="label">Support-Formular</p>
  <p class="actions contact__actions"><a class="button" href="{SUPPORT_FORM}" rel="noopener">Support-Anfrage stellen</a></p>
  <p class="contact__alt">Falls das Formular nicht lädt: {mail}</p>
</div>
<h2 id="was-in-die-anfrage-gehoert">Was in Ihre Anfrage gehört</h2>
<ul>
  <li><strong>Shop-URL</strong> – Ihre Adresse <code>…myshopify.com</code> (nicht nur die eigene Domain).</li>
  <li><strong>Theme und Version</strong> – zum Beispiel <span class="data">Refill 1.0.0</span>. Was sich je Version geändert hat, steht im <a href="{changelog}">Änderungsprotokoll</a>.</li>
  <li><strong>Beschreibung</strong> – was Sie erwartet haben und was stattdessen passiert ist, mit Link auf die betroffene Seite. Wenn es nur am Handy oder in einem Browser auftritt, schreiben Sie das bitte dazu.</li>
  <li><strong>Screenshots</strong> oder eine kurze Bildschirmaufnahme, am besten mit geöffnetem Theme-Editor beim betroffenen Block oder Abschnitt.</li>
</ul>
<p>Bitte senden Sie keine Passwörter oder Zugänge zu Mitarbeiterkonten. Brauchen wir Zugriff auf Ihren Shop, fragen wir über eine Mitarbeiteranfrage (Collaborator) an.</p>
<h2 id="support-richtlinie">Support-Richtlinie</h2>
<p>Der Support umfasst Fragen zu Einstellungen und Funktionen, Fehler im Theme und Updates. Individuelle Anpassungen, Apps von Drittanbietern und selbst geänderter Code sind nicht enthalten. Wir antworten innerhalb von <strong>2 Werktagen</strong> (Montag bis Freitag), auf Deutsch oder Englisch.</p>
<p><a class="link-arrow" href="{policy}">Zur vollständigen Support-Richtlinie</a></p>
<p>Sie fügen eigenen Code ein, zum Beispiel in „Eigenes Liquid“? Duplizieren Sie vorher das Theme. Den Code selbst deckt der Support nicht ab; für Code-Anpassungen empfehlen wir einen Shopify-Partner. Siehe <a href="{code}">Eigener Code und „Eigenes Liquid“</a>.</p>
<h2 id="bevor-sie-schreiben">Bevor Sie schreiben</h2>
<p>Viele Fragen beantwortet das <a href="{docs}">Händler-Handbuch</a>. Ein guter Einstieg sind die <a href="{faq}">häufigen Fragen</a> – zum Beispiel, wenn ein Block nicht erscheint oder ein Metafeld keinen Wert zeigt.</p>"""
    return page_simple(lang, "support", title, desc, inner)


def page_legal(lang: str) -> str:
    if lang == "de":
        inner = """<h2 id="angaben-gemaess-5-ddg">Angaben gemäß § 5 DDG</h2>
<p>Jan Richter<br>Landsberger Allee 212<br>10367 Berlin<br>Deutschland</p>
<h2 id="kontakt">Kontakt</h2>
<p>E-Mail: <a href="mailto:support@refill-themes.com">support@refill-themes.com</a></p>
<h2 id="verantwortlich-fuer-den-inhalt">Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
<p>Jan Richter, Anschrift wie oben</p>
<h2 id="verbraucherstreitbeilegung">Verbraucherstreitbeilegung</h2>
<p>Wir sind nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
"""
        return page_simple(lang, "legal", "Impressum", "Impressum von refill-themes.com.", inner)
    de_link = href(key_of("legal", "en"), key_of("legal", "de"))
    inner = f"""<p class="lead">The legal notice (Impressum) required by German law is published in German.</p>
<p><a class="link-arrow" href="{de_link}" hreflang="de">Impressum (German)</a></p>
<h2 id="contact">Contact</h2>
<p>E-mail: <a href="mailto:support@refill-themes.com">support@refill-themes.com</a></p>"""
    return page_simple(lang, "legal", "Legal notice", "Legal notice of refill-themes.com.", inner)


def page_privacy(lang: str) -> str:
    legal = href(key_of("privacy", lang), key_of("legal", lang))
    if lang == "de":
        inner = f"""<p class="lead">Diese Website ist bewusst schlicht: keine Cookies, kein Tracking, keine Analyse-Werkzeuge, keine Schriften oder Skripte von fremden Servern.</p>
<h2 id="verantwortlicher">Verantwortlicher</h2>
<p>Verantwortlich für die Datenverarbeitung auf dieser Website ist der im <a href="{legal}">Impressum</a> genannte Anbieter.</p>
<h2 id="hosting">Hosting bei GitHub Pages</h2>
<p>Die Website wird über GitHub Pages bereitgestellt, einen Dienst der GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. Beim Aufruf einer Seite verarbeitet GitHub technisch notwendige Daten, insbesondere Ihre IP-Adresse, Datum und Uhrzeit, die aufgerufene Adresse sowie Browser- und Systemangaben (Server-Logs). GitHub nutzt diese Daten, um die Seite auszuliefern und die Sicherheit des Dienstes zu gewährleisten. Dabei können Daten in die USA übermittelt werden.</p>
<p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO; unser berechtigtes Interesse liegt in einer sicheren und zuverlässigen Bereitstellung der Website. Einzelheiten: <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Datenschutzerklärung von GitHub</a>.</p>
<h2 id="keine-cookies-kein-tracking">Keine Cookies, kein Tracking</h2>
<p>Diese Website setzt keine Cookies, verwendet keine Analyse- oder Tracking-Dienste und lädt keine Inhalte von Drittanbietern (keine externen Schriften, Skripte oder eingebetteten Medien).</p>
<h2 id="support-formular">Support-Formular</h2>
<p>Für Support-Anfragen nutzen wir Jira Service Management, einen Dienst von Atlassian (Atlassian Pty Ltd, Australien, und Atlassian US, Inc., USA). Das Formular liegt auf Servern von Atlassian und öffnet sich erst, wenn Sie den Link anklicken. Atlassian setzt dort Cookies und schützt das Formular mit Google reCAPTCHA. Verarbeitet werden Ihre Angaben im Formular (Name, E-Mail-Adresse, Shop-Adresse, Beschreibung, Bilder) und technisch notwendige Daten wie Ihre IP-Adresse. Zu Ihrer E-Mail-Adresse wird ein Kundenkonto angelegt, damit Sie die Anfrage verfolgen können.</p>
<p>Dabei können Daten in Länder außerhalb der EU übermittelt werden; Grundlage sind die EU-Standardvertragsklauseln. Rechtsgrundlage der Verarbeitung ist Art. 6 Abs. 1 lit. b bzw. f DSGVO. Einzelheiten: <a href="https://www.atlassian.com/legal/privacy-policy" rel="noopener">Datenschutzerklärung von Atlassian</a>.</p>
<h2 id="kontakt-per-e-mail">Kontakt per E-Mail</h2>
<p>Wenn Sie uns per E-Mail schreiben, verarbeiten wir Ihre Angaben, um Ihre Anfrage zu beantworten (Art. 6 Abs. 1 lit. b bzw. f DSGVO). Wir löschen sie, wenn sie dafür nicht mehr nötig sind und keine gesetzlichen Aufbewahrungspflichten bestehen.</p>
<h2 id="ihre-rechte">Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch (Art. 15–21 DSGVO) sowie das Recht, sich bei einer Datenschutz-Aufsichtsbehörde zu beschweren.</p>
<p class="label">Stand: Dezember 2026</p>"""
        return page_simple(lang, "privacy", "Datenschutz", "Datenschutzerklärung von refill-themes.com: GitHub Pages, keine Cookies, kein Tracking.", inner)
    inner = f"""<p class="lead">This website is deliberately simple: no cookies, no tracking, no analytics, no fonts or scripts from third-party servers.</p>
<h2 id="controller">Controller</h2>
<p>The controller for data processing on this website is the provider named in the <a href="{legal}">legal notice</a>.</p>
<h2 id="hosting">Hosting on GitHub Pages</h2>
<p>This website is served by GitHub Pages, a service of GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. When you open a page, GitHub processes technically necessary data, in particular your IP address, date and time, the requested address and browser and system information (server logs). GitHub uses this data to deliver the page and to keep the service secure. Data may be transferred to the USA.</p>
<p>The legal basis is Art. 6(1)(f) GDPR; our legitimate interest is providing the website securely and reliably. Details: <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">GitHub's privacy statement</a>.</p>
<h2 id="no-cookies-no-tracking">No cookies, no tracking</h2>
<p>This website sets no cookies, uses no analytics or tracking services and loads no content from third parties (no external fonts, scripts or embedded media).</p>
<h2 id="support-form">Support form</h2>
<p>For support requests we use Jira Service Management, a service of Atlassian (Atlassian Pty Ltd, Australia, and Atlassian US, Inc., USA). The form is hosted by Atlassian and only opens when you click the link. Atlassian sets cookies there and protects the form with Google reCAPTCHA. We process what you enter in the form (name, e-mail address, store address, description, images) and technically necessary data such as your IP address. A customer account is created for your e-mail address so that you can follow your request.</p>
<p>Data may be transferred to countries outside the EU on the basis of the EU standard contractual clauses. The legal basis for the processing is Art. 6(1)(b) or (f) GDPR. Details: <a href="https://www.atlassian.com/legal/privacy-policy" rel="noopener">Atlassian's privacy policy</a>.</p>
<h2 id="contact-by-e-mail">Contact by e-mail</h2>
<p>If you write to us by e-mail, we process your details to answer your request (Art. 6(1)(b) or (f) GDPR). We delete them once they are no longer needed for this and no statutory retention obligations apply.</p>
<h2 id="your-rights">Your rights</h2>
<p>You have the right of access, rectification, erasure, restriction of processing, data portability and objection (Art. 15–21 GDPR), and the right to lodge a complaint with a data protection supervisory authority.</p>
<p class="label">Last updated: December 2026</p>"""
    return page_simple(lang, "privacy", "Privacy", "Privacy policy of refill-themes.com: GitHub Pages, no cookies, no tracking.", inner)


def page_404() -> str:
    body = """<div class="wrap simple"><article class="prose">
<p class="label">404</p>
<h1>Page not found</h1>
<p>This page does not exist (anymore). Try the <a href="/docs/">merchant guide</a> or go to the <a href="/">home page</a>.</p>
<p lang="de">Diese Seite gibt es nicht (mehr). Zum <a href="/de/docs/">Händler-Handbuch</a> oder zur <a href="/de/">Startseite</a>.</p>
</article></div>"""
    return layout(lang="en", key=None, page=None, title="Page not found", description="Page not found.",
                  body=body, alt_key=None)


# --------------------------------------------------------------------------- Build

def write(key: str, content: str) -> None:
    path = OUT / key / "index.html" if (key == "" or key.endswith("/")) else OUT / key
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ASSETS, OUT / "assets")
    shutil.copyfile(ASSETS / "favicon.svg", OUT / "favicon.svg")

    chapters = {lang: load_chapters(lang) for lang in LANGS}
    by_slug = {lang: {c.slug: c for c in chapters[lang]} for lang in LANGS}
    version = "0.0.0"
    log = by_slug["en"].get(CHANGELOG_SLUG)
    if log:
        m = re.search(r"^## (\d+\.\d+\.\d+)", log.source, re.M)
        version = m.group(1) if m else version

    global SITE_SECTIONS
    blocks = BlockSet()
    secs = SectionSet(blocks.shops, blocks)
    SITE_SECTIONS = secs
    pages: list[tuple[str, str]] = []  # (en_key, de_key) für die Sitemap
    for lang in LANGS:
        other = "de" if lang == "en" else "en"
        by_file = {c.file: c for c in chapters[lang]}
        chapter_summaries(chapters[lang])
        for c in chapters[lang]:
            render_chapter(c, by_file, lang)
        write(key_of("home", lang), page_home(lang, chapters[lang], version))
        write(key_of("docs", lang), page_docs_index(lang, chapters[lang], blocks, secs))
        write(secs.gallery_key(lang), page_sections(lang, secs, blocks, chapters[lang]))
        for slug in secs.slugs:
            write(secs.key(lang, slug), page_section(lang, slug, secs, blocks, chapters[lang]))
        write(blocks.gallery_key(lang), page_blocks(lang, blocks, chapters[lang]))
        for slug in blocks.slugs:
            write(blocks.key(lang, slug), page_block(lang, slug, blocks, chapters[lang]))
        for c in chapters[lang]:
            write(c.key, page_chapter(lang, c, chapters[lang], by_slug[other].get(c.slug), blocks, secs))
        write(key_of("support", lang), page_support(lang))
        write(key_of("legal", lang), page_legal(lang))
        write(key_of("privacy", lang), page_privacy(lang))

    for name, (en_key, de_key) in PAIRS.items():
        pages.append((en_key, de_key))
    pages.append((blocks.gallery_key("en"), blocks.gallery_key("de")))
    for slug in blocks.slugs:
        pages.append((blocks.key("en", slug), blocks.key("de", slug)))
    pages.append((secs.gallery_key("en"), secs.gallery_key("de")))
    for slug in secs.slugs:
        pages.append((secs.key("en", slug), secs.key("de", slug)))
    for c in chapters["en"]:
        if c.slug != CHANGELOG_SLUG and c.slug in by_slug["de"]:
            pages.append((c.key, by_slug["de"][c.slug].key))

    (OUT / "404.html").write_text(page_404(), encoding="utf-8")
    (OUT / "CNAME").write_text(DOMAIN + "\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}sitemap.xml\n", encoding="utf-8")

    urls = []
    for en_key, de_key in pages:
        alts = (f'<xhtml:link rel="alternate" hreflang="en" href="{BASE_URL + en_key}"/>'
                f'<xhtml:link rel="alternate" hreflang="de" href="{BASE_URL + de_key}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE_URL + en_key}"/>')
        for k in (en_key, de_key):
            urls.append(f"  <url><loc>{BASE_URL + k}</loc>{alts}</url>")
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8")
    count = len(list(OUT.rglob("*.html")))
    print(f"_site/: {count} HTML-Seiten, {len(urls)} URLs in sitemap.xml, Version {version}")


if __name__ == "__main__":
    main()
