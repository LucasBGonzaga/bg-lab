"""Generate bilingual static catalog and product pages."""
import json
import math
import re
from urllib.parse import urlsplit
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
TEMPLATE = Template((ROOT / "tools/home.html").read_text(encoding="utf-8"))
LAYOUT = Template((ROOT / "tools/layout.html").read_text(encoding="utf-8"))
DETAIL = Template((ROOT / "tools/product.html").read_text(encoding="utf-8"))
CATALOG = json.loads((DIST / "data/plugins.json").read_text(encoding="utf-8"))
FEATURED = CATALOG.get("featuredPlugin")
PRODUCTS = sorted(CATALOG["plugins"], key=lambda p: p["id"] != FEATURED)
ids = [p["id"] for p in PRODUCTS]
if len(ids) != len(set(ids)) or any(not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", i) for i in ids):
    raise ValueError("Each plugin needs a unique lowercase slug.")
TONES = {"azul-ciano": "cyan", "dourado": "gold", "vermelho suave": "red", "verde": "mint"}
LOCALES = {code: json.loads((ROOT / "tools/locales" / f"{code}.json").read_text(encoding="utf-8"))
           for code in ("pt-BR", "en")}
for section, labels in LOCALES["pt-BR"].items():
    if labels.keys() != LOCALES["en"][section].keys():
        raise ValueError(f"Inconsistent translations in {section}")
COPY = {code: strings["site"] for code, strings in LOCALES.items()}
DETAIL_COPY = {code: strings["product"] for code, strings in LOCALES.items()}


def gallery(product, lang, cover=False):
    images = []
    for shot in (product["screenshots"][:1] if cover else product["screenshots"]):
        path = Path(shot["src"])
        if path.is_absolute() or ".." in path.parts or not (DIST / path).is_file():
            raise ValueError(f"Invalid screenshot path: {path}")
        src = escape(path.as_posix())
        preview = Path(shot.get("preview", shot["src"]))
        if preview.is_absolute() or ".." in preview.parts or not (DIST / preview).is_file():
            raise ValueError(f"Invalid preview path: {preview}")
        alt = escape(shot["alt"][lang])
        size = ""
        if shot.get("width") and shot.get("height"):
            size = f' width="{int(shot["width"])}" height="{int(shot["height"])}"'
        images.append(f'<a class="shot" href="./{src}" aria-label="{COPY[lang]["zoom"]}: {alt}">'
                      f'<img loading="lazy" src="./{escape(preview.as_posix())}" alt="{alt}"{size}></a>')
    return "".join(images)


def category(product, lang):
    return product.get("categoryLabels", {}).get(lang, product["category"])


def detail_page(product, lang):
    suffix = "-en" if lang == "en" else ""
    return f"plugin-{product['id']}{suffix}.html"


def wave(product):
    """Draw a decorative audio waveform, independent of the plugin interface."""
    phase = sum(map(ord, product["id"])) / 10
    lines = []
    for i in range(80):
        x = i / 79
        envelope = math.sin(math.pi * x) ** 0.6
        amplitude = 3 + 95 * envelope * abs(math.sin(x * 9 + phase) * .6 + math.sin(x * 23 + phase) * .4)
        lines.append(f'M{4+i*5} {100-amplitude:.1f}v{2*amplitude:.1f}')
    return ('<svg class="wave" viewBox="0 0 404 200" aria-hidden="true" focusable="false">'
            f'<path d="{" ".join(lines)}" fill="none" stroke="currentColor" stroke-width="2.7" '
            'stroke-linecap="round"/></svg>')


def product_card(product, lang):
    tone = TONES.get(product["accent"], "mint")
    features = "".join(f"<li>{escape(item)}</li>" for item in product["highlights"][lang])
    featured = product["id"] == FEATURED
    cover = gallery(product, lang, cover=True)
    art = f'<div class="product-cover">{cover}</div>' if cover else (wave(product) if featured else "")
    label = f'<p class="label">{DETAIL_COPY[lang]["featured"]}</p>' if featured else ""
    return f"""
      <article class="card {tone} {'featured' if featured else ''}">
        {art}{label}
        <div class="meta"><span>{escape(category(product, lang))}</span><span>{COPY[lang]['free']}</span></div>
        <h3>{escape(product['name'])}</h3>
        <p>{escape(product['description'][lang])}</p>
        <ul class="features">{features}</ul>
        <a class="product-link" href="./{detail_page(product, lang)}">{DETAIL_COPY[lang]["more"]} {escape(product['name'])}</a>
      </article>"""


def render_page(lang, paths, content, title, intro, guide=False):
    links = []
    for code, page in paths.items():
        current = ' aria-current="page"' if lang == code else ""
        name = "Português brasileiro" if code == "pt-BR" else "English"
        links.append(f'<a lang="{code}" hreflang="{code}" href="./{page}" aria-label="{name}"{current}>{code.upper()}</a>')
    base = "./" + pages[lang]
    if guide:
        brand = LOCALES[lang]["brand"]
        navigation = f'<a href="#cores">{brand["palette_nav"]}</a><a href="#assinatura">{brand["signature_nav"]}</a>'
    else:
        navigation = (f'<a href="{base}#plugins">Plugins</a><a href="{base}#about">{COPY[lang]["about"]}</a>'
                      f'<a href="{base}#support">{COPY[lang]["support"]}</a>')
    html = LAYOUT.substitute(COPY[lang], lang=lang, languages="".join(links), content=content,
                             title=title, intro=intro, home=base, navigation=navigation,
                             locale="pt_BR" if lang == "pt-BR" else "en_US",
                             pt_page="./"+paths["pt-BR"], en_page="./"+paths["en"])
    (DIST / paths[lang]).write_text(html, encoding="utf-8")


def product_content(product, lang):
    labels = DETAIL_COPY[lang]
    technical = product.get("technical", {}).get(lang, {})
    version = escape(technical.get("version") or labels["pending"])
    specs = f'<div><dt>{labels["version"]}</dt><dd id="release-version">{version}</dd></div>'
    specs += "".join(f'<div><dt>{labels[key]}</dt><dd>{escape(technical.get(key) or labels["pending"])}</dd></div>'
                     for key in ("systems", "formats", "daws", "minimum"))
    repository = product.get("releaseRepository")
    release_panel = f'<p>{labels["later"]}</p>'
    if repository:
        if not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+", repository) or repository.split("/")[1] in {".", ".."}:
            raise ValueError(f"Invalid releaseRepository for {product['id']}")
        messages = LOCALES[lang]["release"]
        direct = ""
        if asset := product.get("primaryAsset"):
            if not re.fullmatch(r"[A-Za-z0-9_.-]+\.zip", asset):
                raise ValueError("Invalid release filename")
            url = f"https://github.com/{repository}/releases/download/v{version}/{asset}"
            action = "Baixar" if lang == "pt-BR" else "Download"
            direct = (f'<a class="cta" data-primary-download href="{url}">'
                      f'{action} {escape(technical["formats"])} · {escape(technical["systems"])}</a>'
                      f'<p><strong>{escape(product["downloadNotice"][lang])}</strong></p>')
        release_panel = (
            f'<div id="release" data-repository="{repository}" data-later="{labels["later"]}" '
            f'data-error="{messages["error"]}" data-loading="{messages["loading"]}">'
            f'{direct}<p role="status"></p><ul class="release-assets" hidden></ul>'
            f'<p><a class="product-link" href="https://github.com/{repository}/releases">{messages["github"]}</a></p>'
            '</div><script defer src="./assets/releases.js"></script>'
        )
    report = escape(labels["later"])
    feedback_link = ""
    issue_url = product.get("issueUrl")
    if issue_url:
        url = urlsplit(issue_url)
        if url.scheme != "https" or not url.hostname:
            raise ValueError("Issue URL must use HTTPS")
        report = f'<a class="product-link" href="{escape(issue_url)}">{labels["report"]}</a>'
        feedback_link = f'<a class="cta feedback" href="{escape(issue_url)}">{labels["feedback"]}</a>'
    related = " ".join(f'<a href="./{detail_page(p, lang)}">{escape(p["name"])}</a>'
                       for p in PRODUCTS if p != product)
    items = "".join(f"<li>{escape(s)}</li>" for s in product.get("features", product["highlights"])[lang])
    art = gallery(product, lang, cover=True) or wave(product)
    if demo := product.get("demo"):
        if not re.fullmatch(r"[\w-]{11}", demo["youtubeId"], re.ASCII):
            raise ValueError(f"Invalid YouTube ID for {product['id']}")
        art = (
            '<div class="plugin-demo">'
            f'<video controls playsinline preload="none" width="1920" height="1080" '
            f'aria-label="{labels["demo"]}" poster="./{escape(demo["poster"])}" src="./{escape(demo["src"])}"></video>'
            f'<a class="demo-link" href="https://www.youtube.com/watch?v={demo["youtubeId"]}" '
            f'target="_blank" rel="noopener noreferrer">{labels["youtube"]}</a>'
            f'<small>{labels["download"]} · {escape(technical["formats"])} · {escape(technical["systems"])}</small></div>'
        )
    return DETAIL.substitute(labels, home=pages[lang], support=COPY[lang]["support_title"],
        name=escape(product["name"]), desc=escape(product["description"][lang]), category=escape(category(product, lang)),
        tone=TONES.get(product["accent"], "mint"), free=COPY[lang]["free"], art=art, items=items,
        screenshots=gallery(product, lang) or f'<p>{labels["later"]}</p>', specs=specs,
        installation=escape(technical.get("install") or labels["later"]), history=escape(technical.get("changes") or labels["later"]),
        issue_link=report, feedback_link=feedback_link, close_dialog=COPY[lang]["close"],
        related=related, release_panel=release_panel)


def support_options(settings, lang):
    choices = []
    names = {"koFi": "Apoiar em dólar pelo Ko-fi" if lang == "pt-BR" else "Support in USD on Ko-fi",
             "buyMeACoffee": "Buy Me a Coffee", "githubSponsors": "GitHub Sponsors",
             "campaign": "Campanha especial" if lang == "pt-BR" else "Special campaign"}
    pix = settings.get("pix")
    if isinstance(pix, dict):
        pt = lang == "pt-BR"
        title = "Apoiar via Pix" if pt else "Support via Pix"
        guide = "Escaneie pelo app do banco e escolha o valor." if pt else "Scan with your banking app and choose an amount."
        recipient = "Recebedor" if pt else "Recipient"
        copy = "Copiar código Pix" if pt else "Copy Pix code"
        done = "Código copiado." if pt else "Code copied."
        manual = "Selecione e copie o código abaixo." if pt else "Select and copy the code below."
        choices.append(f'<details class="pix-panel"><summary>{title}</summary><p>{guide}</p>'
                       f'<img src="./{escape(pix["image"])}" width="220" height="220" loading="lazy" alt="QR Code Pix">'
                       f'<p>{recipient}: {escape(pix["recipient"])}</p>'
                       f'<button type="button" hidden data-pix-copy data-done="{done}" data-manual="{manual}">{copy}</button>'
                       f'<span role="status"></span><code>{escape(pix["payload"])}</code></details>')
    elif pix:
        key = escape(pix)
        label = "Chave Pix" if lang == "pt-BR" else "Pix key"
        choices.append(f'<details><summary>Pix</summary><p>{label} · <code>{key}</code></p></details>')
    for method, name in names.items():
        url = settings.get(method)
        if url:
            dest = urlsplit(url)
            if dest.scheme != "https" or not dest.hostname or dest.username or dest.password:
                raise ValueError(f"Invalid HTTPS URL for {method}")
            style = "cta" if method == "koFi" else "product-link"
            choices.append(f'<a class="{style}" href="{escape(url)}">{name}</a>')
    if not choices:
        return f'<small>{COPY[lang]["soon"]}</small>'
    return '<div class="support-options">' + "".join(choices) + "</div>"


SUPPORT = json.loads((DIST / "data/links.json").read_text(encoding="utf-8"))["support"]
pages = {"pt-BR": "index.html", "en": "en.html"}
BRAND = Template((ROOT / "tools/brand.html").read_text(encoding="utf-8"))
guide_pages = {"pt-BR": "identidade.html", "en": "identity-en.html"}
missing_pages = {"pt-BR": "404.html", "en": "404-en.html"}
missing_template = Template((ROOT / "tools/not-found.html").read_text(encoding="utf-8"))
for lang in pages:
    missing = missing_template.substitute(COPY[lang], home=pages[lang])
    render_page(lang, missing_pages, missing, COPY[lang]["missing_title"] + " | BG Lab", COPY[lang]["missing_text"])
    home = TEMPLATE.substitute(COPY[lang], cards="".join(product_card(p, lang) for p in PRODUCTS),
                               support_options=support_options(SUPPORT, lang))
    render_page(lang, pages, home, COPY[lang]["title"], COPY[lang]["intro"])
    brand = LOCALES[lang]["brand"]
    guide = BRAND.substitute(brand)
    render_page(lang, guide_pages, guide, brand["title"], brand["intro"], guide=True)
    for product in PRODUCTS:
        paths = {code: detail_page(product, code) for code in pages}
        title = f"{escape(product['name'])} · {escape(category(product, lang))} | BG Lab"
        render_page(lang, paths, product_content(product, lang), title, escape(product["description"][lang]))
