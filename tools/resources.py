"""Static Spanish resource library. No translated routes before the content exists."""
from html import escape as esc
import json

STORE = "https://apps.apple.com/es/app/pitagorin-mates-paso-a-paso/id6756659468"
LIBRARIES = {"es": "recursos"}
LABELS = {"es": "Recursos", "fr": "Fiches (ES)", "it": "Schede (ES)", "de": "Übungen (ES)"}
FEATURED = ["restar-con-ceros", "sumar-con-llevadas", "filas-iguales"]


def library_link(locale):
    target = "recursos/" if locale == "es" else "../es/recursos/"
    return f'<a href="{target}" hreflang="es">{LABELS[locale]}</a>'


def frame(c, home):
    current = ' aria-current="page"' if home else ''
    links = ''.join(f'<a href="../{key}.html">{esc(c[label])}</a>' for key, label in
                    (("features","features"), ("screenshots","screenshots"), ("parents","families")))
    links += f'<a href="./"{current}>Recursos</a><a href="../faq.html">Preguntas</a>'
    brand = '''<a class="brand" href="../" aria-label="Inicio de Pitagorin">
      <span class="brand-mark"><img src="../../assets/app-icon.png" width="44" height="44" alt=""></span>Pitagorin</a>'''
    privacy = '<a href="../privacy.html">Privacidad</a>'
    header = f'''<a href="#main" class="skip-link">Saltar al contenido</a>
    <header class="site-header"><nav class="nav" aria-label="Navegación principal">{brand}
    <div class="nav-links">{links}{privacy}</div>
    <details class="nav-menu"><summary>Menú</summary><div class="nav-menu-panel">{links}{privacy}
    <a href="{STORE}">App Store</a></div></details></nav></header>'''
    footer = f'''<footer class="site-footer"><div class="footer-inner">
    <div>{brand}<p class="footer-copy">Para familias y docentes · <a href="{STORE}">Ver Pitagorin en el App Store</a></p></div>
    <nav class="footer-links" aria-label="Enlaces del pie">{links}{privacy}</nav></div></footer>'''
    return header, footer


def page(c, base, title, description, body, schema, item=None):
    slug = item["slug"] if item else ""
    url = base + (slug + ".html" if item else "")
    header, footer = frame(c, not item)
    image = base + (slug or FEATURED[0]) + ".webp"
    structured = {"@context": "https://schema.org", "inLanguage": "es", "url": url,
                  "name": title, "description": description, "isAccessibleForFree": True, **schema}
    return f'''<!doctype html>
<html lang="es"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} | Pitagorin</title>
<meta name="description" content="{esc(description)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="es" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta property="og:title" content="{esc(title)}"><meta property="og:locale" content="es_ES">
<meta property="og:description" content="{esc(description)}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta property="og:image" content="{image}"><meta property="og:image:alt" content="Primera página de {esc(item['title']) if item else 'Restas con varios ceros'}">
<link rel="icon" href="../../assets/app-icon.png" type="image/png">
<link rel="stylesheet" href="../../styles.css"><link rel="stylesheet" href="recursos.css">
<script type="application/ld+json">{json.dumps(structured, ensure_ascii=False)}</script>
</head><body data-section="recursos">{header}
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="download-icon" viewBox="0 0 24 24">
<path fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"
d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/></symbol></svg>
<main id="main">{body}</main>{footer}
<script src="../../script.js"></script><script src="recursos.js"></script></body></html>
'''


def downloads(slug, title, label="Ficha"):
    return f'''<div class="downloads">
    <a href="{slug}.pdf" download aria-label="{label} PDF de {esc(title)}"><svg width="18" height="18" aria-hidden="true"><use href="#download-icon"/></svg>{label} PDF</a>
    <a href="{slug}-soluciones.pdf" download aria-label="Soluciones de {esc(title)} en PDF">Soluciones</a></div>'''


def thumb(item, lazy=False):
    load = 'loading="lazy"' if lazy else ''
    return f'''<img {load} src="{item["slug"]}.webp" width="680" height="962" alt="Primera página de {esc(item["title"])}">'''


def card(data, item, i):
    slug, title, topic = item["slug"], item["title"], item["topic"]
    return f'''<article class="sheet" data-search="{esc(item['keywords'])}" data-topic="{topic}" data-level="{item["level"]}">
    <a class="open-sheet" href="{slug}.html" aria-label="Ver {esc(title)}">
    <div class="sample">{thumb(item, i > 2)}<span>{item['sheets']} páginas</span></div>
    <div class="meta">{data['topics'][topic]}<span>{item['level']}</span></div>
    <h3>{esc(title)} <span aria-hidden="true">↗</span></h3>
    <p>{esc(item['goal'])}</p></a>{downloads(slug, title)}</article>'''


def overview(data, items):
    def options(pairs):
        return ''.join(f'<option value="{code}">{label}</option>' for code, label in pairs)

    names = data["topics"]
    books = []
    for key, name in names.items():
        subset = [i for i in items if i["topic"] == key]
        count = sum(i["sheets"] for i in subset)
        books.append(f'''<article class="bundle"><h3>{name}</h3>
        <p>{len(subset)} fichas · {count} páginas</p>{downloads("cuaderno-"+key, name, "Cuaderno")}</article>''')
    return f'''<div class="intro"><section class="wrap welcome">
    <div><p class="eyebrow">Recursos gratuitos · Primaria</p>
    <h1>Fichas de matemáticas <em>paso a paso</em></h1>
    <p>Ejemplos visuales, práctica guiada y un reto para resolver sin ayuda. Imprime en A4, en color o en blanco y negro.</p>
    <a class="jump" href="#cuadernos">Ver los {len(books)} cuadernos por tema <span aria-hidden="true">↓</span></a></div>
    <div class="companions" aria-hidden="true"><span>✦</span><span>✦</span>
    <img src="../../assets/recursos/AdventureFox.png" alt="" width="300" height="300">
    <img src="../../assets/recursos/AdventureDragon.png" alt="" width="384" height="384">
    <img src="../../assets/recursos/AdventurePanda.png" alt="" width="300" height="300"></div>
    </section></div>
    <section class="wrap collection" aria-labelledby="materials">
    <div id="filters" hidden>
      <label>Buscar una ficha<input type="search" placeholder="Ej. restas con ceros" id="query" autocomplete="off"></label>
      <label>Tema<select id="topic"><option value="">Todos los temas</option>{options(names.items())}</select></label>
      <label>Dificultad<select id="level"><option value="">Todos los niveles</option>{options((v,v) for v in data["levels"])}</select></label>
      <button type="button" id="clear">Limpiar filtros</button>
    </div>
    <h2 id="materials" aria-live="polite" aria-atomic="true">{len(items)} fichas</h2>
    <p id="empty" hidden>No hay fichas con esa combinación. Cambia el tema o el nivel, o limpia los filtros.</p>
    <div class="sheets">{''.join(card(data, x, i) for i,x in enumerate(items))}</div></section>
    <section class="wrap books" id="cuadernos"><h2>Cuadernos por tema</h2>
    <p><a class="jump" href="guia.pdf" download>Descargar la guía para docentes y familias (PDF)</a></p>
    <p>Cada cuaderno reúne las fichas de un tema en orden de dificultad. Las soluciones se imprimen aparte.</p>
    {''.join(books)}<a class="jump" href="#main">Volver a las fichas ↑</a></section>'''


def detail(data, item):
    slug, title, topic = item["slug"], item["title"], item["topic"]
    related = [i for i in data["items"] if i["topic"] == topic and i != item]
    question, *steps = item["explanation"]
    return f'''<div class="intro"><div class="wrap detail" data-topic="{topic}">
      <div><a class="back" href="./">← Todas las fichas</a>
      <p class="eyebrow">{data['topics'][topic]} · {item['level']}</p><h1>{esc(title)}</h1>
      <p>{esc(item['goal'])}</p>
      <p class="spec">{item['sheets']} páginas A4 · Español · Gratis</p>
      {downloads(slug, title, "Descargar ficha")}
      <p class="fine">Imprime solo la ficha para el alumno. Guarda las soluciones para corregir.</p></div>
      <a class="cover" href="{slug}.pdf" aria-label="Abrir la ficha completa en PDF">{thumb(item)}<span>Abrir vista previa PDF ↗</span></a>
    </div></div>
    <section class="wrap teaching"><div><p class="eyebrow">Ejemplo resuelto</p>
    <h2>{esc(question)}</h2><ol>{''.join('<li>'+esc(step)+'</li>' for step in steps)}</ol></div>
    <aside><h3>Para acompañar</h3><p>{esc(item["tip"])}</p>
    <a href="cuaderno-{topic}.pdf" download>Cuaderno de {data['topics'][topic].lower()} ↓</a>
    <a href="cuaderno-{topic}-soluciones.pdf" download>Soluciones del cuaderno ↓</a></aside></section>
    <section class="wrap more"><h2>Más fichas de {data['topics'][topic].lower()}</h2>
      {''.join(f'<a href="{i["slug"]}.html">{esc(i["title"])} →</a>' for i in related)}
    </section>'''


def build_resources(site, base_url, copy):
    routes = []
    for locale, path in LIBRARIES.items():
        folder = site/locale/path
        data = json.loads((folder/"catalogo.json").read_text())
        if data["locale"] != locale or any(i["locale"] != locale for i in data["items"]):
            raise ValueError(f"Untranslated catalogue in {folder}")
        items = sorted(data["items"], key=lambda i: FEATURED.index(i["slug"]) if i["slug"] in FEATURED else len(FEATURED))
        base = f"{base_url}/{locale}/{path}/"
        common = copy[locale]["common"]
        title = "Fichas de matemáticas para Primaria en PDF"
        description = "Descarga fichas gratis con ejemplos paso a paso, soluciones y cuadernos de numeración, cálculo mental, operaciones y problemas para Primaria."
        listing = [{"@type":"ListItem", "position":n, "name":i["title"], "url":base+i["slug"]+".html"}
                   for n,i in enumerate(items,1)]
        schema = {"@type":"CollectionPage", "mainEntity":{"@type":"ItemList", "itemListElement":listing}}
        (folder/"index.html").write_text(page(common,base,title,description,overview(data, items),schema), encoding="utf-8")
        routes.append((base, locale))
        for item in items:
            slug = item["slug"]
            title = item["title"]+" · Ficha de Primaria en PDF"
            schema = {"@type":"LearningResource", "learningResourceType":"Ficha imprimible",
                      "educationalLevel":"Educación Primaria", "teaches":item["goal"],
                      "encoding":{"@type":"MediaObject", "contentUrl":base+slug+".pdf", "encodingFormat":"application/pdf"}}
            output = page(common,base,title,item["goal"],detail(data,item),schema,item)
            (folder/f"{slug}.html").write_text(output, encoding="utf-8")
            routes.append((base+slug+".html", locale))
    return routes
