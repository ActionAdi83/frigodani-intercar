# -*- coding: utf-8 -*-
"""Static site generator: renders index.html for ES (root), CA (/ca/) and EN (/en/).
Run:  python site/tools/build.py
Change SITE_URL when the final domain is connected."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from i18n import T

SITE_URL = "https://danielbota.es/"
PHONE_INTL = "34643168694"
PHONE_HUMAN = "+34 643 16 86 94"
EMAIL = "dorina.bota87@yahoo.com"
OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SIZES = json.load(open(os.path.join(OUT, "assets", "img", "sizes.json")))
LANGS = ["es", "ca", "en"]

# ---------------------------------------------------------------- icons
_I = {
    "snow": '<path d="M12 2v20M4.2 6.5l15.6 11M4.2 17.5l15.6-11M9.5 3.5 12 6l2.5-2.5M9.5 20.5 12 18l2.5 2.5M3.5 10.2l3.4.8-1 3.3M20.5 13.8l-3.4-.8 1-3.3"/>',
    "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94z"/>',
    "flame": '<path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.07-2.14-.22-4.05 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.15.43-2.29 1-3a2.5 2.5 0 0 0 2.5 2.5z"/>',
    "home": '<path d="M3 10 12 3l9 7v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1z"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
    "building": '<path d="M3 21h18M5 21V7l7-4 7 4v14M9 9h1M14 9h1M9 13h1M14 13h1M9 17h1M14 17h1"/>',
    "hook": '<path d="M9 2h6M12 2v9"/><path d="M12 11a4 4 0 1 1-4 4"/><path d="M2 21h20"/>',
    "car": '<path d="M5 17H3v-4l2.2-5.1A2 2 0 0 1 7 6.7h10a2 2 0 0 1 1.8 1.2L21 13v4h-2M9 17h6M3 13h18"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
    "lift": '<path d="M4 3h16v3H4zM4 3V1.5M20 3V1.5M7 6l10 5M17 6 7 11M7 11l10 5M17 11 7 16M3 16h18v3H3z"/><circle cx="7" cy="21.5" r="1"/><circle cx="17" cy="21.5" r="1"/>',
    "alert": '<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0zM12 9v4M12 17h.01"/>',
    "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
    "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    "truck": '<path d="M1 4h13v12H1zM14 8h4l4 4v4h-8z"/><circle cx="5.5" cy="18" r="2"/><circle cx="18" cy="18" r="2"/>',
    "pin": '<path d="M12 22s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="10" r="2.5"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.13.96.36 1.9.7 2.8a2 2 0 0 1-.45 2.1L8.1 9.9a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.1-.45c.9.34 1.84.57 2.8.7A2 2 0 0 1 22 16.9z"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
    "wa": '<path d="M3.5 20.5 4.8 16.3A8.5 8.5 0 1 1 8 19.4z"/><path d="M9 8.6c0 3.4 3 6.4 6.4 6.4l1.1-1.5-2-1.1-1 .9c-1-.4-2.4-1.8-2.8-2.8l.9-1-1.1-2z"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "x": '<path d="M18 6 6 18M6 6l12 12"/>',
    "left": '<path d="m15 18-6-6 6-6"/>',
    "right": '<path d="m9 18 6-6-6-6"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
}

def ic(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_I[name]}</svg>')

# ---------------------------------------------------------------- gallery data
GALLERY = [  # (file, category, alt-key)
    ("aire-acondicionado-cassette-tienda-barcelona", "ac", "acinst"),
    ("grua-suv", "veh", "car"),
    ("aire-acondicionado-trabajo-altura", "ac", "acout"),
    ("transporte-plataforma-elevadora-barcelona", "lift", "lifttr"),
    ("diagnostico-averia-aire-acondicionado", "ac", "acrep"),
    ("grua-furgoneta", "veh", "van"),
    ("mantenimiento-vrf-cubierta", "ac", "acmaint"),
    ("grua-coche-barcelona", "veh", "car"),
    ("aire-acondicionado-cubierta", "ac", "acinst"),
    ("trabajo-altura-plataforma", "lift", "work"),
    ("instalacion-aire-acondicionado-techo", "ac", "acinst"),
    ("grua-inter-car-skyline", "veh", "truck"),
    ("unidad-exterior-aire-acondicionado", "ac", "acout"),
    ("transporte-plataforma-tijera", "lift", "lifttr"),
    ("instalacion-conductos-climatizacion", "ac", "acinst"),
    ("grua-coche-24h", "veh", "car"),
    ("mantenimiento-aire-acondicionado", "ac", "acmaint"),
    ("plataforma-tijera-tienda", "lift", "lift"),
    ("cassette-aire-acondicionado-comercio", "ac", "acinst"),
    ("grua-coche-plata", "veh", "car"),
    ("reparacion-placa-aire-acondicionado", "ac", "acrep"),
    ("trabajo-altura-climatizacion", "lift", "work"),
    ("instalacion-aire-acondicionado-terraza", "ac", "acout"),
    ("grua-inter-car", "veh", "truck"),
    ("split-aire-acondicionado-instalado", "ac", "acinst"),
    ("transporte-plataforma-elevadora-ciudad", "lift", "lifttr"),
    ("revision-aire-acondicionado", "ac", "acmaint"),
    ("grua-coche-gasolinera", "veh", "car"),
    ("cuadro-electrico-climatizacion", "ac", "acrep"),
    ("carga-plataforma-elevadora", "lift", "lifttr"),
    ("carga-gas-aire-acondicionado", "ac", "acmaint"),
    ("plataforma-tijera-parking", "lift", "lift"),
    ("instalacion-climatizacion-local", "ac", "acinst"),
    ("trabajo-altura-tienda", "lift", "work"),
    ("carga-gas-balcon", "ac", "acmaint"),
    ("transporte-plataforma-elevadora-azul", "lift", "lifttr"),
    ("plataforma-tijera-roja", "lift", "lift"),
    ("plataforma-tijera-exterior", "lift", "lift"),
    ("plataformas-tijera", "lift", "lift"),
    ("plataformas-elevadoras", "lift", "lift"),
]

TOWNS = ["Barcelona", "L'Hospitalet de Llobregat", "Badalona", "Santa Coloma de Gramenet", "Sant Adrià de Besòs",
         "Cornellà de Llobregat", "Esplugues de Llobregat", "Sant Boi de Llobregat", "El Prat de Llobregat",
         "Sant Joan Despí", "Castelldefels", "Gavà", "Viladecans", "Sant Cugat del Vallès", "Sabadell", "Terrassa",
         "Rubí", "Cerdanyola del Vallès", "Mataró", "Montgat", "Granollers", "Martorell", "Molins de Rei", "Sant Feliu de Llobregat"]

RADAR = [("Sabadell", 47, 14), ("Terrassa", 22, 20), ("Sant Cugat", 34, 33), ("Mataró", 86, 24), ("Badalona", 70, 40),
         ("L'Hospitalet", 38, 62), ("Cornellà", 26, 56), ("El Prat", 36, 78), ("Castelldefels", 14, 82), ("Granollers", 72, 12)]

AC_UNIT_SVG = """<svg class="ac-unit" viewBox="0 0 420 300" aria-hidden="true">
  <defs>
    <linearGradient id="acBody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#d9e6f1"/></linearGradient>
    <linearGradient id="acFlap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c3d3e2"/><stop offset="1" stop-color="#eef4f9"/></linearGradient>
    <linearGradient id="breeze" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9fe7ff" stop-opacity="0"/><stop offset=".5" stop-color="#9fe7ff"/><stop offset="1" stop-color="#33c4ff" stop-opacity="0"/></linearGradient>
  </defs>
  <rect x="20" y="20" width="380" height="132" rx="30" fill="url(#acBody)"/>
  <rect x="20" y="20" width="380" height="132" rx="30" fill="none" stroke="#fff" stroke-opacity=".8"/>
  <path d="M44 120h332a10 10 0 0 1 10 10v2a20 20 0 0 1-20 20H54a20 20 0 0 1-20-20v-2a10 10 0 0 1 10-10z" fill="url(#acFlap)"/>
  <rect x="60" y="128" width="300" height="3" rx="1.5" fill="#9fb3c6" opacity=".7"/>
  <rect x="60" y="138" width="300" height="3" rx="1.5" fill="#9fb3c6" opacity=".5"/>
  <text x="52" y="62" font-family="Bricolage Grotesque, sans-serif" font-weight="800" font-size="17" fill="#0d1d38" letter-spacing="-.3">Frigo Dani</text>
  <rect x="300" y="44" width="72" height="34" rx="10" fill="#0d1d38"/>
  <text x="336" y="68" text-anchor="middle" font-family="Bricolage Grotesque, sans-serif" font-weight="700" font-size="19" fill="#9fe7ff">21°</text>
  <circle cx="288" cy="61" r="4" fill="#33c4ff"><animate attributeName="opacity" values="1;.3;1" dur="2.4s" repeatCount="indefinite"/></circle>
  <g fill="none" stroke="url(#breeze)" stroke-width="3" stroke-linecap="round">
    <path d="M70 170c40 30 60 60 30 110"><animate attributeName="stroke-dashoffset" from="160" to="0" dur="2.6s" repeatCount="indefinite"/><animate attributeName="stroke-dasharray" values="0 200;80 200;0 200" dur="2.6s" repeatCount="indefinite"/></path>
    <path d="M150 170c30 40 50 70 30 115"><animate attributeName="stroke-dashoffset" from="160" to="0" dur="3s" begin=".4s" repeatCount="indefinite"/><animate attributeName="stroke-dasharray" values="0 200;80 200;0 200" dur="3s" begin=".4s" repeatCount="indefinite"/></path>
    <path d="M230 170c20 40 40 70 30 115"><animate attributeName="stroke-dashoffset" from="160" to="0" dur="2.8s" begin=".9s" repeatCount="indefinite"/><animate attributeName="stroke-dasharray" values="0 200;80 200;0 200" dur="2.8s" begin=".9s" repeatCount="indefinite"/></path>
    <path d="M310 170c10 40 30 70 30 115"><animate attributeName="stroke-dashoffset" from="160" to="0" dur="3.2s" begin="1.3s" repeatCount="indefinite"/><animate attributeName="stroke-dasharray" values="0 200;80 200;0 200" dur="3.2s" begin="1.3s" repeatCount="indefinite"/></path>
  </g>
</svg>"""

AIRFLOW_SVG = """<svg class="airflow" viewBox="0 0 800 900" preserveAspectRatio="none" aria-hidden="true">
  <defs><linearGradient id="airGrad" x1="0" x2="1"><stop offset="0" stop-color="#9fe7ff" stop-opacity="0"/><stop offset=".5" stop-color="#9fe7ff"/><stop offset="1" stop-color="#33c4ff" stop-opacity="0"/></linearGradient></defs>
  <path d="M-50 180C150 120 300 260 480 200S760 120 860 180"/>
  <path d="M-50 300C120 260 320 380 520 320S760 260 860 300"/>
  <path d="M-50 420C180 380 300 500 500 440S720 380 860 430"/>
  <path d="M-50 540C140 500 340 620 540 560S760 500 860 540"/>
  <path d="M-50 660C160 620 320 740 520 680S740 620 860 660"/>
  <path d="M-50 780C180 740 320 860 520 800S760 740 860 790"/>
</svg>"""



# ================================================================ multi-page layout
from content_pages import UI, SERVICES, LOCAL, LOCAL_PATH, LEGAL

SVC = {s["id"]: s for s in SERVICES}
LOC = {l["id"]: l for l in LOCAL}
LOCAL_LANGS = ["es", "ca"]
ADDRESS = {"street": "C/ Estanys de Colomer", "zip": "08186", "city": "Lliçà d'Amunt", "region": "Barcelona"}

# service ids shown on the home page cards/list -> link to their page
HOME_CARD_LINK = {"snow": "ac-install", "wrench": "ac-repair", "shield": "ac-maint", "hook": "tow", "lift": "lifts"}

# all towns shown on the home page (local pages first)
TOWNS = [l["name"] for l in LOCAL] + ["Barcelona", "Montmeló", "Les Franqueses del Vallès", "Canovelles", "La Roca del Vallès",
         "Santa Perpètua de Mogoda", "Montornès del Vallès", "Badalona", "L'Hospitalet de Llobregat", "Sant Cugat del Vallès",
         "Rubí", "Cerdanyola del Vallès", "Mataró", "Santa Coloma de Gramenet"]


# radar centred on the base (Lliçà d'Amunt), positions from real coordinates (sqrt-scaled distance)
import math
_BASE = (41.603, 2.240)
_GEO = [("Granollers", 41.608, 2.288), ("Parets", 41.574, 2.233), ("Mollet", 41.540, 2.213), ("Caldes", 41.633, 2.167),
        ("Sabadell", 41.548, 2.107), ("Terrassa", 41.563, 2.010), ("Barcelona", 41.389, 2.170), ("Mataró", 41.538, 2.445),
        ("Badalona", 41.450, 2.247), ("Sant Cugat", 41.472, 2.086)]
RADAR = []
for _n, _la, _lo in _GEO:
    _dx, _dy = (_lo - _BASE[1]) * 83.4, (_la - _BASE[0]) * 111.0
    _d = math.hypot(_dx, _dy); _r = 46 * math.sqrt(_d / 27)
    RADAR.append((_n, round(50 + _r * _dx / _d, 1), round(50 - _r * _dy / _d, 1)))


def rel(path):
    """relative prefix from a page path (e.g. 'ca/zona/granollers/') to the site root"""
    return "../" * path.count("/")


def wa_link(lang):
    return f"https://wa.me/{PHONE_INTL}?text=" + T[lang]["wa_default"].replace(" ", "%20").replace("/", "%2F").replace(",", "%2C").replace("'", "%27")


def svc_path(sid, lang):
    return SVC[sid]["slug"][lang]


def loc_path(lid, lang):
    return LOCAL_PATH[lang] + lid + "/"


REVIEWS = {"frigodani": "https://g.page/r/CWwp1kuhuTMKEBM/review", "intercar": "https://g.page/r/CfWWbYjogXwpEBM/review"}
REV_UI = {"es": ("¿Ya has trabajado con nosotros? Déjanos tu reseña en Google", "Reseñas en Google"),
          "ca": ("Ja has treballat amb nosaltres? Deixa'ns la teva ressenya a Google", "Ressenyes a Google"),
          "en": ("Already worked with us? Leave us a Google review", "Google reviews")}


def business_graph(url):
    def biz(id_, type_, name, desc, img):
        return {"@type": type_, "@id": SITE_URL + "#" + id_, "name": name, "description": desc, "image": SITE_URL + "assets/img/" + img,
                "telephone": "+" + PHONE_INTL, "email": EMAIL, "url": SITE_URL, "priceRange": "€€",
                "address": {"@type": "PostalAddress", "streetAddress": ADDRESS["street"], "postalCode": ADDRESS["zip"],
                            "addressLocality": ADDRESS["city"], "addressRegion": ADDRESS["region"], "addressCountry": "ES"},
                "areaServed": [{"@type": "City", "name": n} for n in TOWNS[:14]],
                "founder": {"@type": "Person", "name": "Daniel Bota"},
                "sameAs": [REVIEWS[id_].rsplit("/review", 1)[0]]}
    return [biz("frigodani", "HVACBusiness", "Frigo Dani", T["es"]["h_frigo_lead"], "aire-acondicionado-cassette-tienda-barcelona.webp"),
            biz("intercar", "AutomotiveBusiness", "Inter-Car", T["es"]["h_ic_lead"], "grua-suv.webp")]


def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n.replace("&amp;", "&"), "item": SITE_URL + u} for i, (n, u) in enumerate(items)]}


def head(lang, path, title, desc, alternates, graph, preload=None, noindex=False):
    t, p = T[lang], rel(path)
    url = SITE_URL + path
    alt = "\n".join(f'  <link rel="alternate" hreflang="{T[l]["html_lang"]}" href="{SITE_URL + u}">' for l, u in alternates.items())
    if "es" in alternates:
        alt += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE_URL + alternates["es"]}">'
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("&amp;", "&")
    pre = f'\n  <link rel="preload" as="image" href="{p}assets/img/{preload}.webp">' if preload else ""
    robots = '\n  <meta name="robots" content="noindex">' if noindex else ""
    return f"""<!doctype html>
<html lang="{t['html_lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{desc}">{robots}
  <link rel="canonical" href="{url}">
{alt}
  <meta name="theme-color" content="#0a111f">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="{t['locale']}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE_URL}assets/img/og-image.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">{pre}
  <link rel="stylesheet" href="{p}assets/css/style.css">
  <script type="application/ld+json">{ld}</script>
</head>
<body data-wa="{PHONE_INTL}">
<a class="skip" href="#main">{t['skip']}</a>
"""


def header(lang, path, lang_paths, home=False):
    t, p = T[lang], rel(path)
    root = p + t["path"]
    langs = "".join(
        f'<a href="{p}{lang_paths.get(l, T[l]["path"])}" hreflang="{T[l]["html_lang"]}" lang="{T[l]["html_lang"]}" aria-current="{"true" if l == lang else "false"}">{T[l]["label"]}</a>'
        for l in LANGS)
    if home:
        nav = (f'<a href="#climatizacion">{t["nav_frigo"]}</a><a href="#grua">{t["nav_ic"]}</a>'
               f'<a href="#galeria">{t["nav_gallery"]}</a><a href="#contacto">{t["nav_contact"]}</a>')
        brand_href = "#top"
    else:
        nav = (f'<a href="{p}{svc_path("ac-install", lang)}">{t["nav_frigo"]}</a><a href="{p}{svc_path("tow", lang)}">{t["nav_ic"]}</a>'
               f'<a href="{root}#galeria">{t["nav_gallery"]}</a><a href="#contacto">{t["nav_contact"]}</a>')
        brand_href = root or "./"
    return f"""
<header class="header">
  <div class="wrap header__in">
    <a class="brandmark" href="{brand_href}" aria-label="Frigo Dani &amp; Inter-Car">
      <span class="brandmark__item"><span class="brandmark__icon brandmark__icon--ice">{ic('snow')}</span><span>Frigo Dani</span></span>
      <span class="brandmark__sep"></span>
      <span class="brandmark__item"><span class="brandmark__icon brandmark__icon--amber">{ic('truck')}</span><span>Inter-Car</span></span>
    </a>
    <nav class="nav" aria-label="Main">{nav}</nav>
    <div class="langs" role="navigation" aria-label="Language">{langs}</div>
    <a class="btn btn--ice" href="tel:+{PHONE_INTL}">{ic('phone')}<span>{PHONE_HUMAN}</span></a>
  </div>
</header>
"""


def contact_section(lang, path):
    t, p = T[lang], rel(path)
    wa = wa_link(lang)
    tel = f"tel:+{PHONE_INTL}"
    return f"""
  <section class="contact" id="contacto">
    <div class="wrap">
      <div class="contact-box reveal">
        <div>
          <span class="kicker" style="color:var(--ice-2)">{t['c_kicker']}</span>
          <h2 class="h2">{t['c_title']}</h2>
          <p class="section-lead">{t['c_lead']}</p>
          <div class="contact-person">
            <img class="avatar" src="{p}assets/img/daniel-bota.webp" alt="Daniel Bota" width="54" height="54" loading="lazy">
            <div><b>Daniel Bota</b><small>{t['c_role']}</small></div>
          </div>
          <div class="channels">
            <a class="channel" href="{tel}"><i style="background:var(--ice);color:#04263a">{ic('phone')}</i><div><small>{t['c_phone']}</small><b>{PHONE_HUMAN}</b></div></a>
            <a class="channel" href="{wa}" target="_blank" rel="noopener"><i style="background:var(--wa);color:#04330f">{ic('wa')}</i><div><small>{t['c_wa']}</small><b>{t['c_wa_v']}</b></div></a>
            <a class="channel" href="mailto:{EMAIL}"><i style="background:var(--amber);color:#2b1a00">{ic('mail')}</i><div><small>{t['c_mail']}</small><b>{EMAIL}</b></div></a>
          </div>
          <div class="reviews"><p>{ic('star')}{REV_UI[lang][0]}</p>
            <div><a class="rev rev--ice" href="{REVIEWS['frigodani']}" target="_blank" rel="noopener">{ic('snow')}Frigo Dani</a><a class="rev rev--amber" href="{REVIEWS['intercar']}" target="_blank" rel="noopener">{ic('truck')}Inter-Car</a></div>
          </div>
        </div>
        <form class="form" id="quote" data-hello="{t['wa_hello']}" data-lname="{t['wa_lname']}" data-lsvc="{t['wa_lsvc']}" data-lwhere="{t['wa_lwhere']}">
          <h3>{t['form_title']}</h3>
          <p>{t['form_sub']}</p>
          <div class="field"><label for="f-name">{t['form_name']}</label><input id="f-name" name="name" autocomplete="name" placeholder="{t['form_name_ph']}"></div>
          <div class="field"><span style="font-size:.85rem;font-weight:600">{t['form_svc']}</span>
            <div class="seg">
              <input type="radio" name="svc" id="svc-ac" data-label="{t['form_svc_ac']}" checked><label for="svc-ac">{ic('snow')}{t['form_svc_ac']}</label>
              <input type="radio" name="svc" id="svc-ic" data-label="{t['form_svc_ic']}"><label for="svc-ic">{ic('truck')}{t['form_svc_ic']}</label>
            </div>
          </div>
          <div class="field"><label for="f-where">{t['form_where']}</label><input id="f-where" name="where" placeholder="{t['form_where_ph']}"></div>
          <div class="field"><label for="f-msg">{t['form_msg']}</label><textarea id="f-msg" name="msg" placeholder="{t['form_msg_ph']}"></textarea></div>
          <button class="btn btn--wa" type="submit">{ic('wa')}{t['form_btn']}</button>
          <small class="note">{t['form_note']}</small>
        </form>
      </div>
    </div>
  </section>
"""


def footer(lang, path):
    t, u, p = T[lang], UI[lang], rel(path)
    wa = wa_link(lang)
    svc_links = "".join(f'<li><a href="{p}{svc_path(s["id"], lang)}">{s[lang]["crumb"]}</a></li>' for s in SERVICES)
    if lang in LOCAL_LANGS:
        zone_links = "".join(f'<li><a href="{p}{loc_path(l["id"], lang)}">{l["name"]}</a></li>' for l in LOCAL)
        zones_col = f'<div><h4>{u["areas"]}</h4><ul>{zone_links}</ul></div>'
    else:
        zones_col = ""
    langs = "".join(f'<li><a href="{p}{T[l]["path"]}" lang="{T[l]["html_lang"]}">{ {"es": "Español", "ca": "Català", "en": "English"}[l] }</a></li>' for l in LANGS)
    return f"""
<footer class="footer">
  <div class="wrap">
    <div class="footer__grid{' footer__grid--5' if zones_col else ''}">
      <div>
        <a class="brandmark" href="{p}{t['path'] or './'}">
          <span class="brandmark__item"><span class="brandmark__icon brandmark__icon--ice">{ic('snow')}</span><span>Frigo Dani</span></span>
          <span class="brandmark__sep"></span>
          <span class="brandmark__item"><span class="brandmark__icon brandmark__icon--amber">{ic('truck')}</span><span>Inter-Car</span></span>
        </a>
        <p>{t['ft_about']}</p>
        <p class="footer__addr">{ic('pin')}<span>{ADDRESS['zip']} {ADDRESS['city']} ({ADDRESS['region']})</span></p>
      </div>
      <div><h4>{u['services']}</h4><ul>{svc_links}</ul></div>
      {zones_col}
      <div><h4>{t['ft_contact']}</h4><ul>
        <li><a href="tel:+{PHONE_INTL}">{PHONE_HUMAN}</a></li><li><a href="{wa}" target="_blank" rel="noopener">WhatsApp</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{REV_UI[lang][1]}: <a href="{REVIEWS['frigodani']}" target="_blank" rel="noopener">Frigo Dani</a> · <a href="{REVIEWS['intercar']}" target="_blank" rel="noopener">Inter-Car</a></li></ul></div>
      <div><h4>{t['ft_lang']}</h4><ul>{langs}</ul></div>
    </div>
    <div class="footer__bottom"><span>© <span data-year>2026</span> Frigo Dani &amp; Inter-Car · Daniel Bota</span>
      <span><a href="{p}aviso-legal/">{UI['es']['legal']}</a> · <a href="{p}privacidad/">{UI['es']['privacy']}</a> · Web: <a href="https://adriandragota.com/web/es/">Adrian Dragota</a></span></div>
  </div>
</footer>
"""


def page_tail(lang, path):
    t, p = T[lang], rel(path)
    wa = wa_link(lang)
    return f"""
<a class="fab" href="{wa}" target="_blank" rel="noopener" aria-label="WhatsApp">{ic('wa')}</a>
<div class="mbar">
  <a class="btn btn--ice" href="tel:+{PHONE_INTL}">{ic('phone')}{t['call']}</a>
  <a class="btn btn--wa" href="{wa}" target="_blank" rel="noopener">{ic('wa')}{t['whatsapp']}</a>
</div>

<div class="lightbox" role="dialog" aria-modal="true" aria-label="{t['nav_gallery']}">
  <img src="" alt="">
  <button class="lb-close" type="button" aria-label="Close">{ic('x')}</button>
  <button class="lb-prev" type="button" aria-label="Previous">{ic('left')}</button>
  <button class="lb-next" type="button" aria-label="Next">{ic('right')}</button>
  <div class="lb-count"></div>
</div>

<script src="{p}assets/js/main.js" defer></script>
</body>
</html>
"""


def crumbs_html(items):
    out = []
    for i, (name, href) in enumerate(items):
        if i < len(items) - 1:
            out.append(f'<a href="{href}">{name}</a><span aria-hidden="true">/</span>')
        else:
            out.append(f'<span aria-current="page">{name}</span>')
    return f'<nav class="crumbs" aria-label="Breadcrumb">{"".join(out)}</nav>'


def faq_html(items):
    return "".join(f"""
          <details class="reveal"{' open' if i == 0 else ''}><summary>{q}<i>{ic('plus')}</i></summary><p>{a}</p></details>"""
                   for i, (q, a) in enumerate(items))


def photo_grid(lang, path, names, alt):
    p = rel(path)
    return "".join(f"""
          <figure data-cat="all" data-full="{p}assets/img/{n}.webp" tabindex="0" role="button">
            <img src="{p}assets/img/thumb/{n}.webp" alt="{alt}" loading="lazy" width="{SIZES[n][0]}" height="{SIZES[n][1]}">
          </figure>""" for n in names)


# ---------------------------------------------------------------- home
def render_home(lang):
    t, u = T[lang], UI[lang]
    path = t["path"]
    p = rel(path)
    tel = f"tel:+{PHONE_INTL}"
    wa = wa_link(lang)
    alternates = {l: T[l]["path"] for l in LANGS}
    graph = business_graph(SITE_URL + path) + [faq_ld(t["faq"])]

    def more(icon):
        sid = HOME_CARD_LINK.get(icon)
        return f'<a class="more" href="{p}{svc_path(sid, lang)}">{u["more"]}{ic("arrow")}</a>' if sid else ""

    f_cards = "".join(f"""
        <article class="card reveal" style="--d:{i * 0.07:.2f}s">
          <span class="card__num">0{i + 1}</span>
          <div class="card__icon">{ic(icon)}</div>
          <h3>{h}</h3><p>{d}</p>{more(icon)}
        </article>""" for i, (icon, h, d) in enumerate(t["f_services"]))

    strip_imgs = ["aire-acondicionado-cassette-tienda-barcelona", "mantenimiento-vrf-cubierta", "diagnostico-averia-aire-acondicionado"]
    strip = "".join(f"""
        <figure class="strip__item reveal" style="--d:{i * 0.1:.1f}s">
          <img src="{p}assets/img/thumb/{n}.webp" alt="{t['alts']['acinst']}" loading="lazy" width="{SIZES[n][0]}" height="{SIZES[n][1]}">
          <figcaption>{cap}</figcaption>
        </figure>""" for i, (n, cap) in enumerate(zip(strip_imgs, t["strip"])))

    steps = "".join(f"""
          <div class="step reveal" style="--d:{i * 0.1:.1f}s"><div class="step__n">{i + 1}</div><h4>{h}</h4><p>{d}</p></div>"""
                    for i, (h, d) in enumerate(t["steps"]))

    i_list = "".join(f"""
          <div class="li reveal"><div class="li__icon">{ic(icon)}</div><div><h3>{h}</h3><p>{d}</p>{more(icon)}</div></div>"""
                     for icon, h, d in t["i_services"])
    stats = "".join(f'<div class="stat"><b>{a}</b><span>{b}</span></div>' for a, b in t["stats"])

    gallery = "".join(f"""
        <figure data-cat="{cat}" data-full="{p}assets/img/{n}.webp" tabindex="0" role="button">
          <img src="{p}assets/img/thumb/{n}.webp" alt="{t['alts'][alt]}" loading="lazy" width="{SIZES[n][0]}" height="{SIZES[n][1]}">
        </figure>""" for n, cat, alt in GALLERY)

    if lang in LOCAL_LANGS:
        towns = "".join(f'<li><a href="{p}{loc_path(l["id"], lang)}">{l["name"]}</a></li>' for l in LOCAL)
        towns += "".join(f"<li>{x}</li>" for x in TOWNS[len(LOCAL):])
    else:
        towns = "".join(f"<li>{x}</li>" for x in TOWNS)
    radar = "".join(f'<div class="radar__dot" style="left:{x}%;top:{y}%;animation-delay:{i * 0.3:.1f}s"><span>{n}</span></div>'
                    for i, (n, x, y) in enumerate(RADAR))
    marquee = "".join(f"<span>{m}</span>" for m in t["marquee"]) * 2

    body = f"""
<main id="main">
  <section class="hero" id="top">
    <div class="panel panel--frigo">
      {AIRFLOW_SVG}
      <div class="flakes" aria-hidden="true"></div>
      <div class="panel__content">
        {AC_UNIT_SVG}
        <span class="eyebrow"><i class="brandmark__icon--ice">{ic('snow')}</i>{t['h_frigo_eyebrow']}</span>
        <h1>{t['h_frigo_title']}</h1>
        <p class="lead">{t['h_frigo_lead']}</p>
        <div class="panel__ctas">
          <a class="btn btn--ice" href="#contacto">{t['h_frigo_cta']}{ic('arrow', 'arrow')}</a>
          <a class="btn btn--ghost" href="#climatizacion">{t['h_more']}</a>
        </div>
      </div>
    </div>
    <div class="panel panel--ic">
      <div class="panel__bg"><img src="{p}assets/img/grua-furgoneta.webp" alt="{t['alts']['truck']}" fetchpriority="high"></div>
      <div class="beacon" aria-hidden="true"></div>
      <div class="panel__content">
        <span class="eyebrow"><i class="brandmark__icon--amber">{ic('truck')}</i>{t['h_ic_eyebrow']}</span>
        <h2 class="h1">{t['h_ic_title']}</h2>
        <p class="lead">{t['h_ic_lead']}</p>
        <div class="panel__ctas">
          <a class="btn btn--amber" href="{tel}">{ic('phone')}{t['call_now']}</a>
          <a class="btn btn--ghost" href="#grua">{t['h_more']}</a>
        </div>
      </div>
    </div>
    <div class="hero__divider" aria-hidden="true">&amp;</div>
    <div class="hero__scroll" aria-hidden="true"></div>
  </section>

  <div class="marquee" aria-hidden="true"><div class="marquee__track">{marquee}</div></div>

  <section class="section frigo" id="climatizacion">
    <div class="wrap">
      <div class="section-head">
        <div class="reveal"><span class="kicker">{t['f_kicker']}</span><h2 class="h2">{t['f_title']}</h2></div>
        <p class="section-lead reveal">{t['f_lead']}</p>
      </div>
      <div class="cards">{f_cards}
      </div>

      <div class="showcase">
        <div class="thermo reveal" data-cool="{t['th_mode_cool']}" data-heat="{t['th_mode_heat']}">
          <div>
            <h3>{t['th_title']}</h3>
            <p>{t['th_text']}</p>
            <div class="toggle" role="group">
              <button type="button" data-mode="cool" aria-pressed="true">{ic('snow')}{t['th_cool']}</button>
              <button type="button" data-mode="heat" aria-pressed="false">{ic('sun')}{t['th_heat']}</button>
            </div>
          </div>
          <div class="dial" aria-hidden="true">
            <svg viewBox="0 0 220 220"><circle class="track" cx="110" cy="110" r="100"/><circle class="value" cx="110" cy="110" r="100"/></svg>
            <div class="dial__read"><div><div class="dial__temp"><b>21</b><sup>°C</sup></div><div class="dial__mode">{t['th_mode_cool']}</div></div></div>
          </div>
          <div class="thermo__glow"></div>
        </div>
        <div class="photo-card reveal" style="--d:.1s">
          <img src="{p}assets/img/aire-acondicionado-trabajo-altura.webp" alt="{t['alts']['acout']}" loading="lazy">
          <div class="photo-card__txt"><span class="tag">{t['ph_tag']}</span><h3>{t['ph_title']}</h3><p>{t['ph_text']}</p></div>
        </div>
      </div>

      <div class="strip">{strip}
      </div>

      <div class="process">
        <div class="process__head reveal">
          <h3>{t['pr_title']}</h3>
          <a class="btn btn--dark" href="#contacto">{t['pr_cta']}{ic('arrow', 'arrow')}</a>
        </div>
        <div class="steps">{steps}
        </div>
      </div>
    </div>
  </section>

  <section class="section ic" id="grua">
    <div class="wrap ic-grid">
      <div class="ic-visual reveal">
        <div class="ic-visual__main"><img src="{p}assets/img/grua-suv.webp" alt="{t['alts']['car']}" loading="lazy"></div>
        <div class="ic-visual__float"><img src="{p}assets/img/thumb/transporte-plataforma-tijera.webp" alt="{t['alts']['lifttr']}" loading="lazy"></div>
        <div class="ic-badge"><i>{ic('truck')}</i><div><b>{t['badge_t']}</b><small>{t['badge_s']}</small></div></div>
      </div>
      <div>
        <div class="reveal"><span class="kicker">{t['i_kicker']}</span><h2 class="h2">{t['i_title']}</h2><p class="section-lead">{t['i_lead']}</p></div>
        <div class="list">{i_list}
        </div>
        <div class="stats reveal">{stats}</div>
        <div class="ic-cta reveal">
          <a class="btn btn--amber" href="{tel}">{ic('phone')}{t['call_now']}</a>
          <a class="btn btn--wa" href="{wa}" target="_blank" rel="noopener">{ic('wa')}{t['whatsapp']}</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section gallery" id="galeria">
    <div class="wrap">
      <div class="section-head">
        <div class="reveal"><span class="kicker">{t['g_kicker']}</span><h2 class="h2">{t['g_title']}</h2><p class="section-lead">{t['g_lead']}</p></div>
        <div class="filters reveal" role="group">
          <button type="button" data-filter="all" aria-pressed="true">{t['g_all']}</button>
          <button type="button" data-filter="ac" aria-pressed="false">{t['g_ac']}</button>
          <button type="button" data-filter="veh" aria-pressed="false">{t['g_veh']}</button>
          <button type="button" data-filter="lift" aria-pressed="false">{t['g_lift']}</button>
        </div>
      </div>
      <div class="masonry">{gallery}
      </div>
      <div class="gallery__more"><button type="button" class="btn btn--dark">{t['g_more']}{ic('plus')}</button></div>
    </div>
  </section>

  <section class="section zone" id="zona">
    <div class="wrap zone-grid">
      <div>
        <div class="reveal"><span class="kicker">{t['z_kicker']}</span><h2 class="h2">{t['z_title']}</h2><p class="section-lead">{t['z_lead']}</p></div>
        <ul class="towns reveal">{towns}</ul>
      </div>
      <div class="radar reveal" aria-hidden="true">
        <div class="radar__ring" style="--i:0"></div><div class="radar__ring" style="--i:12%"></div>
        <div class="radar__ring" style="--i:24%"></div><div class="radar__ring" style="--i:36%"></div>
        <div class="radar__sweep"></div>
        {radar}
        <div class="radar__center">Lliçà<br>d'Amunt</div>
      </div>
    </div>
  </section>

  <section class="section faq" id="faq">
    <div class="wrap faq-grid">
      <div class="reveal"><span class="kicker">{t['q_kicker']}</span><h2 class="h2">{t['q_title']}</h2></div>
      <div>{faq_html(t['faq'])}
      </div>
    </div>
  </section>
{contact_section(lang, path)}
</main>
"""
    return (head(lang, path, t["title"], t["desc"], alternates, graph, preload="grua-furgoneta")
            + header(lang, path, alternates, home=True) + body + footer(lang, path) + page_tail(lang, path))


# ---------------------------------------------------------------- service page
def render_service(s, lang):
    t, u, c = T[lang], UI[lang], s[lang]
    path = s["slug"][lang]
    p = rel(path)
    root = p + t["path"]
    alternates = {l: s["slug"][l] for l in LANGS}
    brand = s["brand"]
    provider = "frigodani" if brand == "frigo" else "intercar"
    brand_name = "Frigo Dani" if brand == "frigo" else "Inter-Car"
    graph = business_graph(SITE_URL + path) + [
        {"@type": "Service", "name": c["h1"], "serviceType": c["crumb"].replace("&amp;", "&"), "description": c["desc"],
         "provider": {"@id": SITE_URL + "#" + provider}, "areaServed": [{"@type": "City", "name": n} for n in TOWNS[:14]],
         "url": SITE_URL + path},
        crumbs_ld([(u["home"], t["path"]), (c["crumb"], path)]),
        faq_ld(c["faq"]),
    ]
    btn = "btn--ice" if brand == "frigo" else "btn--amber"
    icon_tile = "brandmark__icon--ice" if brand == "frigo" else "brandmark__icon--amber"
    alt = t["alts"]["acinst" if brand == "frigo" else "car"]
    if s["id"] == "lifts":
        alt = t["alts"]["lifttr"]
    includes = "".join(f"""
        <article class="card reveal" style="--d:{i * 0.06:.2f}s"><div class="card__icon">{ic(s['icon'])}</div><h3>{h}</h3><p>{d}</p></article>"""
                       for i, (h, d) in enumerate(c["includes"]))
    prose = "".join(f'<h2>{h}</h2><p>{para}</p>' for h, para in c["sections"])
    related = "".join(f"""
        <a class="rel reveal rel--{SVC[r]['brand']}" href="{p}{svc_path(r, lang)}"><i>{ic(SVC[r]['icon'])}</i><span>{SVC[r][lang]['crumb']}</span>{ic('arrow')}</a>"""
                      for r in s["related"])
    zones = ""
    if lang in LOCAL_LANGS:
        chips = "".join(f'<a href="{p}{loc_path(l["id"], lang)}">{l["name"]}</a>' for l in LOCAL)
        zones = f'<div class="chips reveal"><h3>{u["zones"]}</h3><div>{chips}</div></div>'
    body = f"""
<main id="main">
  <section class="subhero subhero--{brand}">
    <div class="wrap subhero__grid">
      <div class="subhero__txt">
        {crumbs_html([(u['home'], root or './'), (c['crumb'], '')])}
        <span class="eyebrow"><i class="{icon_tile}">{ic(s['icon'])}</i>{brand_name}</span>
        <h1>{c['h1']}</h1>
        <p class="lead">{c['lead']}</p>
        <div class="panel__ctas">
          <a class="btn {btn}" href="tel:+{PHONE_INTL}">{ic('phone')}{t['call_now']}</a>
          <a class="btn btn--ghost" href="#contacto">{u['quote']}{ic('arrow', 'arrow')}</a>
        </div>
      </div>
      <figure class="subhero__img"><img src="{p}assets/img/{s['photos'][0]}.webp" alt="{alt}" fetchpriority="high"></figure>
    </div>
  </section>

  <section class="section svc svc--{brand}">
    <div class="wrap">
      <div class="reveal"><span class="kicker">{brand_name}</span><h2 class="h2">{u['inc']}</h2></div>
      <div class="cards svc__cards">{includes}
      </div>
      <div class="svc__body">
        <div class="prose reveal">{prose}</div>
        <div class="svc__photos">
          <h3 class="reveal">{u['photos']}</h3>
          <div class="masonry masonry--2">{photo_grid(lang, path, s['photos'][1:], alt)}
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section faq">
    <div class="wrap faq-grid">
      <div class="reveal"><span class="kicker">{u['faq']}</span><h2 class="h2">{c['crumb']}</h2></div>
      <div>{faq_html(c['faq'])}
      </div>
    </div>
    <div class="wrap more-links">
      <div class="reveal"><h3>{u['related']}</h3><div class="rels">{related}</div></div>
      {zones}
    </div>
  </section>
{contact_section(lang, path)}
</main>
"""
    return (head(lang, path, c["title"], c["desc"], alternates, graph, preload=s["photos"][0])
            + header(lang, path, alternates) + body + footer(lang, path) + page_tail(lang, path))


# ---------------------------------------------------------------- local page
def render_local(l, lang):
    t, u = T[lang], UI[lang]
    path = loc_path(l["id"], lang)
    p = rel(path)
    root = p + t["path"]
    town = l["name"]
    alternates = {x: loc_path(l["id"], x) for x in LOCAL_LANGS}
    faq = [(q.format(t=town, km=l["km"]), a.format(t=town, km=l["km"])) for q, a in u["local_faq"]]
    title = u["local_title"].format(t=town)
    desc = u["local_desc"].format(t=town)
    h1 = u["local_h1"].format(t=town)
    graph = business_graph(SITE_URL + path) + [
        {"@type": "Service", "name": u["local_ac_h"].format(t=town), "provider": {"@id": SITE_URL + "#frigodani"},
         "areaServed": {"@type": "City", "name": town}},
        {"@type": "Service", "name": u["local_ic_h"].format(t=town), "provider": {"@id": SITE_URL + "#intercar"},
         "areaServed": {"@type": "City", "name": town}},
        crumbs_ld([(u["home"], t["path"]), (u["areas"], t["path"] + "#zona"), (town, path)]),
        faq_ld(faq),
    ]
    ac_links = "".join(f'<li><a href="{p}{svc_path(x, lang)}">{SVC[x][lang]["crumb"]}{ic("arrow")}</a></li>' for x in ["ac-install", "ac-repair", "ac-maint"])
    ic_links = "".join(f'<li><a href="{p}{svc_path(x, lang)}">{SVC[x][lang]["crumb"]}{ic("arrow")}</a></li>' for x in ["tow", "lifts"])
    near = "".join(f'<a href="{p}{loc_path(n, lang)}">{LOC[n]["name"]}</a>' for n in l["near"])
    body = f"""
<main id="main">
  <section class="subhero subhero--mix">
    <div class="wrap subhero__grid">
      <div class="subhero__txt">
        {crumbs_html([(u['home'], root or './'), (u['areas'], root + '#zona'), (town, '')])}
        <span class="eyebrow"><i class="brandmark__icon--ice">{ic('pin')}</i>{u['local_kicker']} · {town}</span>
        <h1>{h1}</h1>
        <p class="lead">{u['local_lead'].format(t=town)}</p>
        <div class="panel__ctas">
          <a class="btn btn--ice" href="tel:+{PHONE_INTL}">{ic('phone')}{t['call_now']}</a>
          <a class="btn btn--ghost" href="#contacto">{u['quote']}{ic('arrow', 'arrow')}</a>
        </div>
      </div>
      <div class="subhero__duo">
        <figure><img src="{p}assets/img/thumb/aire-acondicionado-cassette-tienda-barcelona.webp" alt="{u['local_ac_h'].format(t=town)}" fetchpriority="high"></figure>
        <figure><img src="{p}assets/img/thumb/grua-suv.webp" alt="{u['local_ic_h'].format(t=town)}"></figure>
      </div>
    </div>
  </section>

  <section class="section local">
    <div class="wrap">
      <p class="local__intro reveal">{l[lang]}</p>
      <div class="duo">
        <article class="duo__card duo__card--frigo reveal">
          <div class="card__icon">{ic('snow')}</div>
          <span class="kicker">Frigo Dani</span>
          <h2>{u['local_ac_h'].format(t=town)}</h2>
          <p>{u['local_ac_p'].format(t=town)}</p>
          <ul class="duo__links">{ac_links}</ul>
        </article>
        <article class="duo__card duo__card--ic reveal" style="--d:.1s">
          <div class="card__icon">{ic('truck')}</div>
          <span class="kicker">Inter-Car</span>
          <h2>{u['local_ic_h'].format(t=town)}</h2>
          <p>{u['local_ic_p'].format(t=town)}</p>
          <ul class="duo__links">{ic_links}</ul>
        </article>
      </div>
    </div>
  </section>

  <section class="section faq">
    <div class="wrap faq-grid">
      <div class="reveal"><span class="kicker">{u['faq']}</span><h2 class="h2">{town}</h2><p class="section-lead">{u['base']}</p></div>
      <div>{faq_html(faq)}
      </div>
    </div>
    <div class="wrap more-links">
      <div class="chips reveal"><h3>{u['near']}</h3><div>{near}</div></div>
    </div>
  </section>
{contact_section(lang, path)}
</main>
"""
    return (head(lang, path, title, desc, alternates, graph)
            + header(lang, path, alternates) + body + footer(lang, path) + page_tail(lang, path))


# ---------------------------------------------------------------- legal page (ES)
def render_legal(g):
    lang, u, t = "es", UI["es"], T["es"]
    path = g["path"]
    p = rel(path)
    body_html = g["body"].replace("{phone}", PHONE_HUMAN).replace("{email}", EMAIL)
    body = f"""
<main id="main">
  <section class="subhero subhero--legal">
    <div class="wrap">
      {crumbs_html([(u['home'], p or './'), (g['title'], '')])}
      <h1>{g['title']}</h1>
    </div>
  </section>
  <section class="section legal">
    <div class="wrap"><div class="prose prose--legal">{body_html}</div></div>
  </section>
</main>
"""
    return (head(lang, path, g["title"] + " | Frigo Dani &amp; Inter-Car", g["title"], {"es": path}, business_graph(SITE_URL + path))
            + header(lang, path, {"es": path}) + body + footer(lang, path) + page_tail(lang, path))


# ---------------------------------------------------------------- build everything
def write(path, html):
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(html)


def main():
    pages = []  # (path, alternates, priority)
    for lang in LANGS:
        write(T[lang]["path"], render_home(lang))
        pages.append((T[lang]["path"], {l: T[l]["path"] for l in LANGS}, "1.0"))
    for s in SERVICES:
        for lang in LANGS:
            write(s["slug"][lang], render_service(s, lang))
            pages.append((s["slug"][lang], dict(s["slug"]), "0.9"))
    for l in LOCAL:
        for lang in LOCAL_LANGS:
            write(loc_path(l["id"], lang), render_local(l, lang))
            pages.append((loc_path(l["id"], lang), {x: loc_path(l["id"], x) for x in LOCAL_LANGS}, "0.7"))
    for g in LEGAL:
        write(g["path"], render_legal(g))
        pages.append((g["path"], {"es": g["path"]}, "0.2"))

    urls = ""
    for path, alts, prio in pages:
        links = "".join(f'    <xhtml:link rel="alternate" hreflang="{T[x]["html_lang"]}" href="{SITE_URL + u}"/>\n' for x, u in alts.items()) if len(alts) > 1 else ""
        urls += f"  <url><loc>{SITE_URL + path}</loc><priority>{prio}</priority>\n{links}  </url>\n"
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{urls}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    print(f"built {len(pages)} pages")


if __name__ == "__main__":
    main()
