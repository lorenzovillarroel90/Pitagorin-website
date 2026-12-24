#!/usr/bin/env python3
"""Generate Pitagorin's static localized pages.

English remains the editorial source at the website root. The four translated
locales are generated from reviewed, structured copy below so every route is
crawlable without JavaScript.
"""

from __future__ import annotations

import html
import json
from pathlib import Path

from locale_copy import (COPY, SCREENSHOT_VERSION, SCREENSHOT_KEYS, SCREENSHOT_LEGACY_KEYS,
                         HOME_SCREENSHOT_KEYS, SCREENSHOT_COPY)
from resources import build_resources, library_link


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "website"
BASE_URL = "https://lorenzovillarroel90.github.io/Pitagorin-website"
APP_ID = "6756659468"
PAGES = ("index", "features", "screenshots", "parents", "faq", "privacy")

LANGUAGES = {
    "en": {"name": "English", "store": "gb"},
    "es": {"name": "Español", "store": "es"},
    "de": {"name": "Deutsch", "store": "de"},
    "fr": {"name": "Français", "store": "fr"},
    "it": {"name": "Italiano", "store": "it"},
}

# These product names mirror the current iOS Localizable.strings values. The
# generator fails if translated website copy drifts away from the app labels.
APP_TERMS = {
    "es": ("Desafío de Velocidad", "Modo Aprendizaje", "La Academia", "Tablas de Multiplicar", "Repaso inteligente", "Sprint de fluidez"),
    "de": ("Blitz-Challenge", "Lernmodus", "Die Akademie", "Einmaleins", "Intelligente Wiederholung", "Flüssigkeits-Sprint"),
    "fr": ("Défi Vitesse", "Mode Apprentissage", "L’Académie", "Tables de multiplication", "Révision intelligente", "Sprint de fluidité"),
    "it": ("Sfida Velocità", "Modalità Studio", "L’Accademia", "Tabelline", "Ripasso intelligente", "Sprint di scioltezza"),
}


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def localized_url(locale: str, page: str) -> str:
    filename = "" if page == "index" else f"{page}.html"
    return f"{BASE_URL}/{locale}/{filename}"


def alternates(page: str) -> str:
    filename = "" if page == "index" else f"{page}.html"
    lines = [f'  <link rel="alternate" hreflang="en" href="{BASE_URL}/{filename}">']
    lines += [f'  <link rel="alternate" hreflang="{lang}" href="{BASE_URL}/{lang}/{filename}">' for lang in ("es", "de", "fr", "it")]
    lines.append(f'  <link rel="alternate" hreflang="x-default" href="{BASE_URL}/{filename}">')
    return "\n".join(lines)


def header(locale: str, current: str, c: dict[str, str]) -> str:
    def link(page: str, label: str) -> str:
        active = ' aria-current="page"' if page == current else ""
        return f'<a{active} href="{page}.html">{esc(label)}</a>'
    nav = "".join((link("features", c["features"]), link("screenshots", c["screenshots"]), link("parents", c["families"]), library_link(locale), link("faq", c["faq"])))
    mobile = nav + link("privacy", c["privacy"])
    store = f'https://apps.apple.com/{LANGUAGES[locale]["store"]}/app/pitagorin/id{APP_ID}'
    return f'''<a class="skip-link" href="#main">{esc(c["skip"])}</a>
  <header class="site-header"><nav class="nav" aria-label="{esc(c["primary"])}">
    <a class="brand" href="index.html" aria-label="{esc(c["home"])}"><span class="brand-mark"><img src="../assets/app-icon.png" width="44" height="44" alt=""></span><span>Pitagorin</span></a>
    <div class="nav-links">{nav}<a class="nav-cta" href="{store}">{esc(c["get"])}</a></div>
    <details class="nav-menu"><summary>{esc(c["menu"])}</summary><div class="nav-menu-panel">{mobile}<a href="{store}">{esc(c["get"])}</a></div></details>
  </nav></header>'''


def footer(locale: str, c: dict[str, str]) -> str:
    links = (("features", c["features"]), ("screenshots", c["screenshots"]), ("parents", c["families"]), ("faq", c["faq"]), ("privacy", c["privacy"]))
    nav = "".join(f'<a href="{page}.html">{esc(label)}</a>' for page, label in links) + library_link(locale)
    return f'''<footer class="site-footer"><div class="footer-inner"><div><a class="brand" href="index.html"><span class="brand-mark"><img src="../assets/app-icon.png" width="44" height="44" alt=""></span><span>Pitagorin</span></a><p class="footer-copy">{esc(c["footer"])}</p></div><nav class="footer-links" aria-label="{esc(c["footer_nav"])}">{nav}<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">{esc(c["terms"])}</a></nav></div><p class="footer-bottom">© <span data-year></span> {esc(c["available"])}</p></footer>'''


def document(locale: str, page: str, title: str, description: str, body: str, *, og_image: str = "07_home", schema_type: str = "WebPage", schema_extra: dict | None = None) -> str:
    c = COPY[locale]["common"]
    url = localized_url(locale, page)
    schema = {"@context": "https://schema.org", "@type": schema_type, "name": title.split("|")[0].strip(), "description": description, "url": url, "inLanguage": locale, "isPartOf": {"@id": f"{BASE_URL}/#website"}, "about": {"@id": f"{BASE_URL}/#app"}}
    if schema_extra:
        schema.update(schema_extra)
    image_url = f"{BASE_URL}/{screenshot(locale, og_image)}" if og_image != "app-icon" else f"{BASE_URL}/assets/app-icon.png"
    image_alt = f"{screenshot_copy(locale, og_image)[0]}: {screenshot_copy(locale, og_image)[1]}" if og_image != "app-icon" else title.split("|")[0].strip()
    return f'''<!doctype html>
<html lang="{locale}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
  <meta name="apple-itunes-app" content="app-id={APP_ID}">
  <link rel="canonical" href="{url}">
{alternates(page)}
  <meta property="og:title" content="{esc(title.split('|')[0].strip())}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="{'article' if page == 'privacy' else 'website'}">
  <meta property="og:url" content="{url}">
  <meta property="og:locale" content="{locale}_{locale.upper()}">
  <meta property="og:image" content="{image_url}">
  <meta property="og:image:alt" content="{esc(image_alt)}">
  <meta name="twitter:card" content="{'summary' if page == 'privacy' else 'summary_large_image'}">
  <meta name="theme-color" content="#101a3a">
  <link rel="icon" href="../assets/app-icon.png" type="image/png">
  <link rel="stylesheet" href="../styles.css">
  <script type="application/ld+json">{json.dumps(schema, ensure_ascii=False, separators=(',', ':'))}</script>
</head>
<body data-locale="{locale}" data-page="{page}">
  {header(locale, page, c)}
  <main id="main">{body}</main>
  {footer(locale, c)}
  <script src="../script.js"></script>
</body>
</html>
'''


def screenshot(locale: str, key: str) -> str:
    version = "v2.0" if key in SCREENSHOT_LEGACY_KEYS else SCREENSHOT_VERSION
    return f'assets/screenshots/{version}/{locale}/{key}.jpg'


def screenshot_copy(locale: str, key: str) -> tuple[str, str]:
    return SCREENSHOT_COPY[locale][(SCREENSHOT_KEYS + SCREENSHOT_LEGACY_KEYS).index(key)]


def phone(locale: str, image: str, alt: str, *, lazy: bool = False) -> str:
    loading = ' loading="lazy"' if lazy else ""
    return f'<div class="phone"><img src="../{screenshot(locale, image)}" width="736" height="1600"{loading} alt="{esc(alt)}"></div>'


def screen(locale: str, image: str, title: str, subtitle: str, alt: str, *, lazy: bool = True) -> str:
    loading = ' loading="lazy"' if lazy else ""
    return f'<figure class="screen-card"><div class="screen-frame"><img src="../{screenshot(locale, image)}" width="736" height="1600"{loading} alt="{esc(alt)}"></div><figcaption><strong>{esc(title)}</strong><span>{esc(subtitle)}</span></figcaption></figure>'


def gallery_card(locale: str, key: str, *, lazy: bool = True) -> str:
    title, caption = screenshot_copy(locale, key)
    return screen(locale, key, title, caption, f"{title}: {caption}", lazy=lazy)


def render_index(locale: str, d: dict, c: dict) -> str:
    proof = "".join(f'<div class="proof-item"><strong>{esc(a)}</strong><span>{esc(b)}</span></div>' for a, b in d["proof"])
    benefits = "".join(f'<article class="card"><div class="number-badge" aria-hidden="true">0{i}</div><h3>{esc(a)}</h3><p>{esc(b)}</p></article>' for i, (a, b) in enumerate(d["benefits"], 1))
    screens = "".join(gallery_card(locale, key) for key in HOME_SCREENSHOT_KEYS)
    audiences = "".join(f'<article class="card audience-card"><span class="tag">{esc(tag)}</span><h3>{esc(title)}</h3><p>{esc(text)}</p><div class="actions"><a class="button {"button-primary" if i == 0 else "button-dark"}" href="{"parents.html" if i == 0 else "features.html"}">{esc(action)}</a></div></article>' for i, (tag, title, text, action) in enumerate(d["audiences"]))
    return f'''<div class="hero-shell"><section class="hero"><div class="hero-copy"><p class="eyebrow">{esc(d["hero_kicker"])}</p><h1>{esc(d["hero_title"])}</h1><p class="lede">{esc(d["hero_text"])}</p><div class="actions"><a class="button button-primary" href="https://apps.apple.com/{LANGUAGES[locale]["store"]}/app/pitagorin/id{APP_ID}">{esc(d["download"])}</a><a class="button button-ghost" href="features.html">{esc(d["explore"])}</a></div><p class="hero-note">{esc(d["device"])}</p></div><div class="hero-visual" aria-label="Pitagorin"><div class="hero-orbit" aria-hidden="true"></div><div class="phone hero-phone-side"><img src="../{screenshot(locale, "01_carry")}" width="736" height="1600" alt="{esc(screenshot_copy(locale, "01_carry")[0])}"></div><div class="phone hero-phone-main"><img src="../{screenshot(locale, "07_home")}" width="736" height="1600" alt="{esc(screenshot_copy(locale, "07_home")[0])}"></div><div class="math-chip chip-one" aria-hidden="true">7 × 8</div><div class="math-chip chip-two" aria-hidden="true">✓</div></div></section></div>
<section class="proof-bar"><div class="proof-bar-inner">{proof}</div></section>
<section class="section"><div class="section-heading"><div><p class="eyebrow">{esc(d["why_kicker"])}</p><h2>{esc(d["why_title"])}</h2></div><p>{esc(d["why_text"])}</p></div><div class="grid">{benefits}</div></section>
<section class="section tint"><div class="section-heading"><div><p class="eyebrow">{esc(d["screens_kicker"])}</p><h2>{esc(d["screens_title"])}</h2></div><p>{esc(d["screens_text"])}</p></div><div class="screen-story">{screens}</div><div class="actions"><a class="button button-dark" href="screenshots.html">{esc(d["view_screens"])}</a><a class="button button-secondary" href="features.html">{esc(d["compare"])}</a></div></section>
<section class="section"><div class="section-heading"><div><p class="eyebrow">{esc(d["audience_kicker"])}</p><h2>{esc(d["audience_title"])}</h2></div><p>{esc(d["audience_text"])}</p></div><div class="audience-grid">{audiences}</div></section>
<section class="section section-compact mint-section"><div class="cta-panel"><div><p class="eyebrow">{esc(d["cta_kicker"])}</p><h2>{esc(d["cta_title"])}</h2><p>{esc(d["cta_text"])}</p></div><div class="actions"><a class="button button-primary" href="https://apps.apple.com/{LANGUAGES[locale]["store"]}/app/pitagorin/id{APP_ID}">{esc(c["store"])}</a></div></div></section>'''


def render_features(locale: str, d: dict, c: dict) -> str:
    modes = "".join(f'<article class="card feature-card"><span class="tag">{esc(tag)}</span><h3>{esc(title)}</h3><p>{esc(text)}</p></article>' for tag, title, text in d["modes"])
    loop = "".join(f'<li>{esc(item)}</li>' for item in d["loop"])
    path = "".join(f'<div class="path-step"><strong>{esc(a)}</strong><span>{esc(b)}</span></div>' for a, b in d["path"])
    pair = gallery_card(locale, "04_learning") + gallery_card(locale, "01_carry")
    return f'''<div class="dark-hero"><section class="page-hero hero-inline-shot"><div><p class="eyebrow">{esc(d["hero_kicker"])}</p><h1>{esc(d["hero_title"])}</h1><p class="lede">{esc(d["hero_text"])}</p><div class="actions"><a class="button button-primary" href="#modes">{esc(d["compare"])}</a><a class="button button-ghost" href="screenshots.html">{esc(d["real"])}</a></div></div>{phone(locale, "08_speed", screenshot_copy(locale, "08_speed")[0])}</section></div>
<section class="section" id="modes"><div class="section-heading"><div><p class="eyebrow">{esc(d["modes_kicker"])}</p><h2>{esc(d["modes_title"])}</h2></div><p>{esc(d["modes_text"])}</p></div><div class="feature-list">{modes}</div></section>
<section class="section tint"><div class="split"><div><p class="eyebrow">{esc(d["loop_kicker"])}</p><h2>{esc(d["loop_title"])}</h2><p class="lede">{esc(d["loop_text"])}</p><ul class="checklist">{loop}</ul></div><div class="screen-story screen-pair">{pair}</div></div></section>
<section class="section"><div class="section-heading"><div><p class="eyebrow">{esc(d["path_kicker"])}</p><h2>{esc(d["path_title"])}</h2></div><p>{esc(d["path_text"])}</p></div><div class="learning-path">{path}</div></section>
<section class="section section-compact mint-section"><div class="cta-panel"><div><p class="eyebrow">{esc(d["cta_kicker"])}</p><h2>{esc(d["cta_title"])}</h2><p>{esc(d["cta_text"])}</p></div><div class="actions"><a class="button button-primary" href="https://apps.apple.com/{LANGUAGES[locale]["store"]}/app/pitagorin/id{APP_ID}">{esc(c["store"])}</a></div></div></section>'''


def render_screenshots(locale: str, d: dict, c: dict) -> str:
    screens = "".join(gallery_card(locale, key, lazy=i > 0) for i, key in enumerate(SCREENSHOT_KEYS))
    focus = "".join(f'<div class="trust-item"><strong>{esc(a)}</strong><p>{esc(b)}</p></div>' for a, b in d["focus"])
    return f'''<div class="dark-hero"><section class="page-hero"><p class="eyebrow">{esc(d["hero_kicker"])}</p><h1>{esc(d["hero_title"])}</h1><p class="lede">{esc(d["hero_text"])}</p></section></div>
<section class="section"><div class="section-heading"><div><p class="eyebrow">{esc(d["gallery_kicker"])}</p><h2>{esc(d["gallery_title"])}</h2></div><p>{esc(d["gallery_text"])}</p></div><div class="screen-story">{screens}</div></section>
<section class="section tint"><div class="split"><div><p class="eyebrow">{esc(d["focus_kicker"])}</p><h2>{esc(d["focus_title"])}</h2><p class="lede">{esc(d["focus_text"])}</p></div><div class="trust-list">{focus}</div></div></section>
<section class="section section-compact"><div class="cta-panel"><div><p class="eyebrow">{esc(d["cta_kicker"])}</p><h2>{esc(d["cta_title"])}</h2><p>{esc(d["cta_text"])}</p></div><div class="actions"><a class="button button-primary" href="https://apps.apple.com/{LANGUAGES[locale]["store"]}/app/pitagorin/id{APP_ID}">{esc(c["store"])}</a><a class="button button-ghost" href="features.html">{esc(d["explore"])}</a></div></div></section>'''


def render_parents(locale: str, d: dict, c: dict) -> str:
    cards = "".join(f'<article class="card"><div class="number-badge">0{i}</div><h3>{esc(a)}</h3><p>{esc(b)}</p></article>' for i, (a, b) in enumerate(d["expect"], 1))
    practice = "".join(f'<li>{esc(item)}</li>' for item in d["practice"])
    care = "".join(f'<div class="trust-item"><strong>{esc(a)}</strong><p>{esc(b)}</p></div>' for a, b in d["care"])
    return f'''<div class="dark-hero"><section class="page-hero hero-inline-shot"><div><p class="eyebrow">{esc(d["hero_kicker"])}</p><h1>{esc(d["hero_title"])}</h1><p class="lede">{esc(d["hero_text"])}</p><div class="actions"><a class="button button-primary" href="https://apps.apple.com/{LANGUAGES[locale]["store"]}/app/pitagorin/id{APP_ID}">{esc(d["download"])}</a><a class="button button-ghost" href="#what-to-expect">{esc(d["expect_link"])}</a></div></div>{phone(locale, "04_learning", screenshot_copy(locale, "04_learning")[0])}</section></div>
<section class="section" id="what-to-expect"><div class="section-heading"><div><p class="eyebrow">{esc(d["expect_kicker"])}</p><h2>{esc(d["expect_title"])}</h2></div><p>{esc(d["expect_text"])}</p></div><div class="grid">{cards}</div></section>
<section class="section tint"><div class="split"><div><p class="eyebrow">{esc(d["practice_kicker"])}</p><h2>{esc(d["practice_title"])}</h2><p class="lede">{esc(d["practice_text"])}</p></div><div class="card"><ul class="checklist">{practice}</ul></div></div></section>
<section class="section"><div class="section-heading"><div><p class="eyebrow">{esc(d["care_kicker"])}</p><h2>{esc(d["care_title"])}</h2></div><p>{esc(d["care_text"])}</p></div><div class="trust-list">{care}</div></section>
<section class="section section-compact mint-section"><div class="cta-panel"><div><p class="eyebrow">{esc(d["cta_kicker"])}</p><h2>{esc(d["cta_title"])}</h2><p>{esc(d["cta_text"])}</p></div><div class="actions"><a class="button button-primary" href="features.html">{esc(c["all_features"])}</a></div></div></section>'''


def render_faq(d: dict, c: dict) -> tuple[str, dict]:
    items = "".join(f'<details class="faq-item"{" open" if i == 0 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for i, (q, a) in enumerate(d["questions"]))
    schema = {"mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["questions"]]}
    body = f'''<div class="dark-hero"><section class="page-hero"><p class="eyebrow">{esc(d["hero_kicker"])}</p><h1>{esc(d["hero_title"])}</h1><p class="lede">{esc(d["hero_text"])}</p></section></div><section class="section"><div class="faq-list">{items}</div></section><section class="section section-compact mint-section"><div class="cta-panel"><div><p class="eyebrow">{esc(d["cta_kicker"])}</p><h2>{esc(d["cta_title"])}</h2><p>{esc(d["cta_text"])}</p></div><div class="actions"><a class="button button-primary" href="features.html">{esc(c["features"])}</a><a class="button button-ghost" href="parents.html">{esc(c["families"])}</a></div></div></section>'''
    return body, schema


def render_privacy(d: dict) -> str:
    nav = "".join(f'<a href="#{ident}">{esc(label)}</a>' for ident, label in d["nav"])
    summary = "".join(f'<div><strong>{esc(a)}</strong><span>{esc(b)}</span></div>' for a, b in d["summary"])
    sections = "".join(f'<section class="policy-section" id="{ident}"><h2>{esc(title)}</h2>{"".join(f"<p>{esc(p)}</p>" for p in paragraphs)}</section>' for ident, title, paragraphs in d["sections"])
    return f'''<div class="dark-hero"><section class="page-hero"><p class="eyebrow">{esc(d["hero_kicker"])}</p><h1>{esc(d["hero_title"])}</h1><p class="lede">{esc(d["hero_text"])}</p><p class="policy-meta"><strong>{esc(d["updated"])}</strong> {esc(d["date"])}</p></section></div><section class="section policy-layout"><nav class="policy-nav"><strong>{esc(d["on_page"])}</strong>{nav}</nav><div><div class="policy-summary">{summary}</div>{sections}</div></section>'''


def build_locale(locale: str) -> None:
    data = COPY[locale]
    c = data["common"]
    destination = SITE / locale
    destination.mkdir(parents=True, exist_ok=True)
    renderers = {
        "index": lambda d: render_index(locale, d, c),
        "features": lambda d: render_features(locale, d, c),
        "screenshots": lambda d: render_screenshots(locale, d, c),
        "parents": lambda d: render_parents(locale, d, c),
    }
    for page in ("index", "features", "screenshots", "parents"):
        d = data[page]
        output = document(locale, page, d["title"], d["description"], renderers[page](d), og_image={"screenshots": "01_carry", "features": "08_speed", "parents": "04_learning"}.get(page, "07_home"))
        (destination / f"{page}.html").write_text(output, encoding="utf-8")
    d = data["faq_page"]
    body, schema = render_faq(d, c)
    (destination / "faq.html").write_text(document(locale, "faq", d["title"], d["description"], body, schema_type="FAQPage", schema_extra=schema), encoding="utf-8")
    d = data["privacy_page"]
    (destination / "privacy.html").write_text(document(locale, "privacy", d["title"], d["description"], render_privacy(d), og_image="app-icon"), encoding="utf-8")


def write_sitemap(resources) -> None:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    for page in PAGES:
        filename = "" if page == "index" else f"{page}.html"
        last_modified = "2026-09-03" if page == "privacy" else "2026-12-13"
        urls = {"en": f"{BASE_URL}/{filename}"}
        urls.update({locale: f"{BASE_URL}/{locale}/{filename}" for locale in ("es", "de", "fr", "it")})
        for locale, url in urls.items():
            alternates_xml = "".join(
                f'<xhtml:link rel="alternate" hreflang="{code}" href="{target}"/>'
                for code, target in urls.items()
            )
            alternates_xml += f'<xhtml:link rel="alternate" hreflang="x-default" href="{urls["en"]}"/>'
            lines.append(f'  <url><loc>{url}</loc><lastmod>{last_modified}</lastmod>{alternates_xml}</url>')
    for url, locale in resources:
        refs = "".join(f'<xhtml:link rel="alternate" hreflang="{code}" href="{url}"/>'
                       for code in (locale, "x-default"))
        lines.append(f'  <url><loc>{url}</loc>{refs}</url>')
    lines.append('</urlset>')
    (SITE / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")


def validate_app_terms() -> None:
    for locale, expected_terms in APP_TERMS.items():
        localized_copy = json.dumps(COPY[locale], ensure_ascii=False)
        missing = [term for term in expected_terms if term not in localized_copy]
        if missing:
            raise ValueError(f"{locale} website copy is missing app terms: {', '.join(missing)}")


if __name__ == "__main__":
    validate_app_terms()
    for code in COPY:
        build_locale(code)
    write_sitemap(build_resources(SITE, BASE_URL, COPY))
