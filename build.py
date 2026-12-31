#!/usr/bin/env python3
"""Toolboxar static site generator.
Usage: python3 build.py  -> writes the full site into ./dist
Add a tool: append a dict to TOOLS in one of the tools_*.py files, then rebuild.
"""
import json, os, shutil, html, datetime, importlib, glob
from icons import logo, tool_icon, cat_icon
from quick_answers import QA

SITE = "https://toolboxar.com"
NAME = "Toolboxar"
ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
CONFIG = json.load(open(os.path.join(ROOT, "config.json")))
TODAY = datetime.date.today().isoformat()
import hashlib, re

# ---- Real "last updated" dates -------------------------------------------------------------
# Pages put LASTMOD (ISO) or LASTMOD_LONG ("12 December 2026") where a date is shown. write() hashes the
# page's <main> content and keeps the stored date while that content is unchanged, so rebuilding the site
# never moves a page's "Last updated" date or its sitemap lastmod. Stored in data/page_dates.json (in git).
LASTMOD, LASTMOD_LONG = "@@LASTMOD@@", "@@LASTMOD_LONG@@"
DATES_FILE = os.path.join(ROOT, "data", "page_dates.json")
PAGE_DATES = json.load(open(DATES_FILE)) if os.path.exists(DATES_FILE) else {}
SEED_DATE = os.environ.get("SEED_DATE")  # only for the first run: date to give pages that have no entry yet

def long_date(iso):
    return datetime.date.fromisoformat(iso).strftime("%-d %B %Y")

def page_lastmod(path, content):
    m = re.search(r"<main[\s\S]*</main>", content)
    key = re.sub(r"\?v=[0-9a-f]{8}", "", m.group(0) if m else content)
    h = hashlib.sha1(key.encode("utf-8")).hexdigest()[:16]
    e = PAGE_DATES.get(path)
    if not (e and e["h"] == h):
        e = {"h": h, "d": TODAY if e or not SEED_DATE else SEED_DATE}
        PAGE_DATES[path] = e
    return e["d"]

def save_page_dates():
    with open(DATES_FILE, "w") as f:
        json.dump(dict(sorted(PAGE_DATES.items())), f, indent=0, sort_keys=True)
        f.write("\n")
def _h(f): return hashlib.md5(open(os.path.join(ROOT, "static", "assets", f), "rb").read()).hexdigest()[:8]
CSS_V, JS_V = _h("style.css"), _h("app.js")
def asset(rel):
    """URL for a file under static/assets with a content-hash version."""
    return f"/assets/{rel}?v={_h(rel)}"

CATS = [
    ("finance", "Finance Calculators", "💰", "Mortgage, loan, interest, debt and salary calculators."),
    ("everyday", "Everyday & Date Calculators", "📅", "Percentages, ages, dates, hours and grades."),
    ("health", "Health & Fitness", "❤️", "BMI, calories, macros and pregnancy due date calculators."),
    ("image", "Image Tools", "🖼️", "Compress, resize and convert images in your browser."),
    ("pdf", "PDF Tools", "📄", "Merge, create and compress PDF files privately."),
    ("developer", "Developer Tools", "🧑‍💻", "JSON, Base64, hashes and other dev utilities."),
    ("text", "Text Tools", "✍️", "Count, convert and clean up text."),
    ("generators", "Generators", "✨", "QR codes, passwords, UUIDs and more."),
    ("converters", "Unit Converters", "📏", "Length, weight, temperature and more."),
]
CAT = {c[0]: c for c in CATS}

TOOLS = []
for f in sorted(glob.glob(os.path.join(ROOT, "tools_*.py"))):
    mod = importlib.import_module(os.path.basename(f)[:-3])
    TOOLS.extend(mod.TOOLS)
from seo_upgrades import apply_upgrades
apply_upgrades(TOOLS)
BY_SLUG = {t["slug"]: t for t in TOOLS}

esc = html.escape
def attr(v):
    # Double-quoted attribute: escape &, <, > and ", leave apostrophes as typed (shorter, and audit tools count them as 1 character)
    return html.escape(v, quote=False).replace('"', "&quot;")

def ga_snippet():
    gid = CONFIG.get("ga4_id", "").strip()
    if not gid:
        return ""
    # Tool inputs kept in the URL (u, q, c, cron, t, p) are removed by the GA4
    # stream's "Redact data" setting; history-change page views are off there too.
    # page_type comes from static/assets/app.js (loaded earlier in <head>), which also sends
    # the interaction events (tool_use, tool_result, internal_link, faq_open, ...).
    return (f'<script async src="https://www.googletagmanager.com/gtag/js?id={gid}"></script>'
            f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{gid}',{{page_type:window.TBX_PT||'other'}});</script>")

def adsense_head():
    pub = CONFIG.get("adsense_client", "").strip()
    if not pub:
        return ""
    return f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={pub}" crossorigin="anonymous"></script>'

def ad(slot_key, cls=""):
    pub = CONFIG.get("adsense_client", "").strip()
    slot = CONFIG.get("ad_slots", {}).get(slot_key, "")
    if not pub or not slot:
        return f'<div class="ad-slot {cls}"></div>'
    return (f'<div class="ad-slot {cls}"><ins class="adsbygoogle" style="display:block;width:100%" data-ad-client="{pub}" '
            f'data-ad-slot="{slot}" data-ad-format="auto" data-full-width-responsive="true"></ins>'
            f'<script>(adsbygoogle=window.adsbygoogle||[]).push({{}});</script></div>')

def head(title, desc, path, extra_ld=None, noindex=False, extra_head=""):
    # SEO playbook: titles of 60 characters or fewer, so drop the brand when it would overflow
    if title.endswith(" | " + NAME) and len(title) > 60:
        title = title[: -len(" | " + NAME)]
    LOGO = logo(30)
    url = SITE + path
    ld = [{
        "@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE + "/",
        "potentialAction": {"@type": "SearchAction", "target": SITE + "/?q={search_term_string}", "query-input": "required name=search_term_string"}
    }]
    if extra_ld:
        ld.extend(extra_ld)
    meta_verify = ""
    if CONFIG.get("google_site_verification"):
        meta_verify = f'<meta name="google-site-verification" content="{esc(CONFIG["google_site_verification"])}">'
    if CONFIG.get("bing_site_verification") and path == "/":
        meta_verify += f'<meta name="msvalidate.01" content="{esc(CONFIG["bing_site_verification"])}">'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{attr(desc)}">
<link rel="canonical" href="{url}">
{'<meta name="robots" content="noindex">' if noindex else ''}
{meta_verify}
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{attr(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#111111">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css?v={CSS_V}">
{extra_head}
<script src="/assets/app.js?v={JS_V}"></script>
{ga_snippet()}
{adsense_head()}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="site-header"><div class="wrap">
<a class="logo" href="/" aria-label="Toolboxar home">{LOGO}<span>toolboxar</span></a>
<button class="menu-btn" id="menuBtn" aria-label="Menu">☰</button>
<nav class="nav" id="nav">
<a href="/category/finance/">Finance</a><a href="/category/everyday/">Everyday</a><a href="/category/image/">Image</a>
<a href="/category/pdf/">PDF</a><a href="/category/developer/">Developer</a><a href="/holidays/">Holidays 2027</a><a href="/all-tools/">All tools</a>
<button class="theme-btn" id="themeBtn" aria-label="Toggle dark mode"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 0 0 18z" fill="currentColor"/></svg></button>
</nav></div></header>
"""

def footer():
    cols = []
    for key in ["finance", "everyday", "image"]:
        items = [t for t in TOOLS if t["cat"] == key][:6]
        lis = "".join(f'<li><a href="/{t["slug"]}/">{esc(t["name"])}</a></li>' for t in items)
        cols.append(f'<div><h4>{esc(CAT[key][1])}</h4><ul>{lis}</ul></div>')
    return f"""<footer class="site-footer"><div class="wrap">
<div class="foot-grid">
<div><a class="logo" href="/" aria-label="Toolboxar home">{logo(28)}<span>toolboxar</span></a>
<p style="color:var(--muted);margin-top:10px">Free, fast online tools and calculators. Most tools run entirely in your browser, so your files and numbers never leave your device.</p>
<ul><li><a href="/holidays/">Public holidays 2027</a></li><li><a href="/about/">About</a> · <a href="/contact/">Contact</a> · <a href="/privacy-policy/">Privacy</a> · <a href="/terms/">Terms</a> · <a href="/disclaimer/">Disclaimer</a></li></ul></div>
{''.join(cols)}
</div>
<div class="copy">© {datetime.date.today().year} Toolboxar.com — Free online tools. Results are for informational purposes only. · Built by <a href="https://www.faisalwahab.com/" rel="nofollow">Faisal Wahab</a></div>
</div></footer>
</body></html>"""

def card(t):
    kw = (t["name"] + " " + t["short"] + " " + " ".join(t.get("keywords", []))).lower()
    return (f'<a class="card" href="/{t["slug"]}/" data-tool="{esc(kw)}"><span class="ic">{tool_icon(t["slug"], t["cat"])}</span>'
            f'<h3>{esc(t["name"])}</h3><p>{esc(t["short"])}</p></a>')

def write(path, content):
    d = page_lastmod(path, content)
    # Machine-readable dates (after hashing, so markup changes never move a page's date)
    content = content.replace("Last updated " + LASTMOD, f'Last updated <time datetime="{d}">{d}</time>')
    content = content.replace("Dates checked " + LASTMOD_LONG, f'Dates checked <time datetime="{d}">{long_date(d)}</time>')
    m = re.match(r"^/(holidays|currency)/[^/]+/$", path)
    if m and '"Article"' not in content:
        t = re.search(r"<title>([^<]*)</title>", content)
        art = {"@context": "https://schema.org", "@type": "Article",
               "headline": html.unescape(t.group(1)) if t else NAME,
               "datePublished": "2026-12-09" if m.group(1) == "holidays" else "2026-12-10",
               "dateModified": d, "mainEntityOfPage": SITE + path, "image": SITE + "/assets/og.png",
               "author": {"@type": "Organization", "name": NAME, "url": SITE + "/"},
               "publisher": {"@type": "Organization", "name": NAME, "url": SITE + "/",
                             "logo": {"@type": "ImageObject", "url": SITE + "/assets/logo-512.png"}}}
        content = content.replace("</head>", '<script type="application/ld+json">' + json.dumps(art, ensure_ascii=False) + "</script>\n</head>", 1)
    content = content.replace(LASTMOD_LONG, long_date(d)).replace(LASTMOD, d)
    full = os.path.join(DIST, path.strip("/"), "index.html") if not path.endswith(".html") else os.path.join(DIST, path.strip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    # Searchgrain page audit range: meta descriptions 120-155 characters as written in the HTML
    m = re.search(r'<meta name="description" content="([^"]*)"', content)
    if m and not (120 <= len(m.group(1)) <= 155) and "noindex" not in content[:3000]:
        print(f"WARNING meta description {len(m.group(1))} chars (want 120-155): {path}")

ORG_LD = {"@context": "https://schema.org", "@type": "Organization", "name": "Toolboxar", "url": "https://toolboxar.com/",
          "logo": {"@type": "ImageObject", "url": "https://toolboxar.com/assets/logo-512.png", "width": 512, "height": 512},
          "image": "https://toolboxar.com/assets/og.png",
          "description": "Toolboxar is a free collection of online calculators, PDF, image, text and developer tools that run in the browser, with no sign-up.",
          "founder": {"@type": "Person", "name": "Faisal Wahab", "url": "https://www.faisalwahab.com/"},
          "email": "contact@toolboxar.com",
          "contactPoint": [
              {"@type": "ContactPoint", "contactType": "customer support", "email": "techsupport@toolboxar.com"},
              {"@type": "ContactPoint", "contactType": "partnerships", "email": "partnerships@toolboxar.com"},
              {"@type": "ContactPoint", "contactType": "privacy", "email": "privacy@toolboxar.com"}]}

def build_home():
    import holidays_pages as hp
    top = [c for c in hp.COUNTRIES if c[0] in ("SA","AE","PK","IN","US","GB","EG","PH")]
    HOL_HOME = ('<section><div class="section-title"><h2><span class="sec-ic">' + cat_icon("everyday", 20) + '</span>Public holidays 2027</h2>'
                '<a href="/holidays/">All 44 countries →</a></div><div class="grid">' +
                "".join(f'<a class="card" href="{hp.country_url(c[1], 2027)}" data-tool="{esc(c[2].lower())} public holidays 2027"><span class="ic" style="font-size:26px">{hp.flag(c[0])}</span>'
                        f'<h3>{esc(c[2])} holidays 2027</h3><p>Dates, long weekends and countdown.</p></a>' for c in top) + '</div></section>')
    import currency_pages as cp
    fx_pairs = [("sar","pkr"),("aed","inr"),("usd","pkr"),("usd","inr"),("aed","pkr"),("sar","inr"),("gbp","pkr"),("usd","eur")]
    FX_HOME = ('<section><div class="section-title"><h2><span class="sec-ic">' + tool_icon("currency-converter", "finance", 20) + '</span>Exchange rates</h2>'
               '<a href="/currency-converter/">All 149 currencies →</a></div><div class="grid">' +
               "".join(f'<a class="card" href="{cp.pair_url(a, b)}" data-tool="{a} to {b} {esc(cp.CUR[a]["name"].lower())} {esc(cp.CUR[b]["name"].lower())} exchange rate currency"><span class="ic">{tool_icon("currency-converter", "finance")}</span>'
                       f'<h3>{a.upper()} to {b.upper()}</h3><p>{esc(cp.CUR[a]["name"])} to {esc(cp.CUR[b]["name"])}: today\'s rate and 30-day chart.</p></a>' for a, b in fx_pairs) + '</div></section>')
    groups = ""
    for key, title, emoji, desc in CATS:
        items = [t for t in TOOLS if t["cat"] == key]
        if not items:
            continue
        groups += (f'<section data-group="{key}"><div class="section-title"><h2><span class="sec-ic">{cat_icon(key, 20)}</span>{esc(title)}</h2>'
                   f'<a href="/category/{key}/">View all →</a></div><div class="grid">{"".join(card(t) for t in items)}</div></section>')
    body = f"""<main class="wrap">
<section class="hero">
<h1>Every tool you need.</h1>
<p>{len(TOOLS)} free calculators, converters and file tools. Instant, no sign-up — and your files never leave your device.</p>
<div class="search"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
<input id="q" type="search" placeholder="Search tools — e.g. mortgage, compress image, JSON" autocomplete="off" aria-label="Search tools"></div>
<div class="badges"><span>Private — files stay on your device</span><span>Instant results</span><span>100% free</span></div>
</section>
{ad("home_top")}
{groups}
{HOL_HOME}
{FX_HOME}
<section><div class="section-title"><h2>Browse by category</h2></div><div class="cat-tiles">
{''.join(f'<a class="cat-tile" href="/category/{k}/"><span class="e">{cat_icon(k, 22)}</span><h3>{esc(n)}</h3><p>{esc(d)}</p></a>' for k,n,e,d in CATS if any(t["cat"]==k for t in TOOLS))}
</div></section>
<section class="content"><article>
<h2>About Toolboxar</h2>
<p>Toolboxar is a free collection of online calculators and utilities built for everyday tasks: working out a mortgage payment, checking how many days are left until a deadline, shrinking a photo so it fits an upload limit, merging PDFs, or formatting a block of JSON. Every tool is designed to load fast, work on phones and computers, and give you a clear answer without making you create an account.</p>
<p>Where possible, tools run entirely inside your web browser. That means images, PDFs and the numbers you type are processed on your own device and are never uploaded to our servers. Each tool page also explains how the calculation works, shows a worked example and answers common questions, so you can understand and double-check the result.</p>
</article></section>
</main>"""
    write("/", head(f"{NAME} — Free Online Tools, Calculators & Converters",
                    f"{len(TOOLS)}+ free online tools: mortgage and loan calculators, image compressor, PDF merger, JSON formatter, QR code generator and more. Fast, private, no sign-up.", "/", [ORG_LD]) + body + footer())

def build_all():
    lis = ""
    for key, title, emoji, desc in CATS:
        items = [t for t in TOOLS if t["cat"] == key]
        if items:
            lis += f'<h2 class="cat-h"><span class="sec-ic">{cat_icon(key, 20)}</span>{esc(title)}</h2><div class="grid">{"".join(card(t) for t in items)}</div>'
    write("/all-tools/", head(f"All Free Online Tools | {NAME}", f"Browse all {len(TOOLS)} free Toolboxar tools in one list: finance and date calculators, PDF and image tools, unit converters, generators and developer utilities.", "/all-tools/") +
          f'<main class="wrap"><div class="crumbs"><a href="/">Home</a> › All tools</div><div class="tool-head"><h1>All tools</h1><p>Every calculator, converter and utility on Toolboxar.</p></div>{lis}</main>' + footer())

CAT_NOTE = {
    "developer": '<p class="note" style="margin-top:24px">Building for Smart TVs or streaming apps? Faisal Wahab, who builds Toolboxar, keeps '
                 'tools for TV and streaming developers on <a href="https://www.faisalwahab.com/tools/" rel="nofollow">his own site</a>.</p>',
}

# About-this-category text for categories with few tools (SEO audit, 30 Dec 2026: these pages had 41-139 words).
CAT_INTRO = {
    "health": ("About these health calculators", [
        "These calculators answer common questions about weight, eating and pregnancy: is my weight in a healthy range, how much should I eat, how should I split those calories, and when is my baby due?",
        "The <a href=\"/bmi-calculator/\">BMI calculator</a> works in kilograms and centimetres or pounds, feet and inches. It shows your Body Mass Index, the World Health Organization weight category it falls in, and the weight range that counts as healthy for your height. BMI is a quick screening number. It does not measure body fat directly, so very muscular people, older adults and pregnant women should read it with care.",
        "The <a href=\"/calorie-calculator/\">calorie and TDEE calculator</a> estimates your basal metabolic rate with the Mifflin-St Jeor equation, then multiplies it by your activity level to give total daily energy expenditure. It shows calorie targets to keep your weight steady, lose weight slowly or gain weight. The <a href=\"/macro-calculator/\">macro calculator</a> turns that target into grams of protein, carbohydrate and fat, with protein set per kilogram of body weight.",
        "The <a href=\"/due-date-calculator/\">pregnancy due date calculator</a> works from the first day of the last period, a conception date or an IVF transfer date, and shows how many weeks pregnant you are and the dates of each trimester and of full term.",
        "All of these tools run in your browser and nothing you enter is saved or sent anywhere. The results are estimates for general information, not medical advice. If you have a health condition, are pregnant or plan a big change in diet, talk to a doctor, midwife or registered dietitian first.",
    ]),
    "text": ("About these text tools", [
        "These tools help with everyday writing and editing jobs: checking length, fixing capitalisation, previewing formatting and comparing two versions of a document.",
        "The <a href=\"/word-counter/\">word and character counter</a> counts words, characters with and without spaces, sentences and paragraphs, and estimates reading and speaking time. It also shows how close you are to common limits such as a post on X, an Instagram caption or a meta description. The <a href=\"/case-converter/\">case converter</a> switches text between UPPERCASE, lowercase, Title Case and Sentence case, and into the camelCase, snake_case and kebab-case styles programmers use.",
        "The <a href=\"/markdown-preview/\">Markdown previewer</a> renders Markdown as you type, including tables, task lists and code blocks, and lets you copy clean HTML. The <a href=\"/diff-checker/\">diff checker</a> compares two texts or JSON files line by line and highlights the words that changed, which is useful for reviewing edits to contracts, essays or configuration files.",
        "All four tools work in your browser. The text you paste stays on your device and is not uploaded or stored.",
    ]),
    "converters": ("About these converters", [
        "Converters turn a value from one format into another without a manual formula. This category covers measurements, colours, timestamps and data files.",
        "The <a href=\"/unit-converter/\">unit converter</a> handles length, weight, temperature, volume, area, speed and more, for example centimetres to inches, kilograms to pounds or Celsius to Fahrenheit, and shows the formula it used. The <a href=\"/color-converter/\">colour converter</a> translates between HEX, RGB, HSL, HSV, HWB, CMYK and OKLCH and checks WCAG contrast, so designers can confirm that text is readable on a background.",
        "For developers, the <a href=\"/unix-timestamp-converter/\">Unix timestamp converter</a> turns epoch seconds or milliseconds into readable dates in any time zone and back again. The <a href=\"/csv-to-json-converter/\">CSV to JSON converter</a> moves spreadsheet data into JSON, back to CSV, or into SQL INSERT statements for PostgreSQL, MySQL, SQLite and SQL Server.",
        "Every conversion runs in your browser, so the values and files you enter are never uploaded. Looking for money instead? The <a href=\"/currency-converter/\">currency converter</a> is in the finance section.",
    ]),
    "generators": ("About these generators", [
        "Generators create something new for you in one click: a code to scan, a secure password, a unique identifier or placeholder text.",
        "The <a href=\"/qr-code-generator/\">QR code generator</a> makes codes for website links, Wi-Fi logins, email, phone numbers and text messages, and downloads them as PNG or SVG. The codes are static, so they keep working for as long as the link inside them does, with no sign-up or expiry. If you need to read a code instead, the <a href=\"/qr-code-scanner/\">QR code scanner</a> uses your camera or an image file.",
        "The <a href=\"/password-generator/\">password generator</a> uses your browser's cryptographic random number generator to create strong passwords or easy-to-type passphrases. Passwords are made on your device and never sent to a server. The <a href=\"/uuid-generator/\">UUID generator</a> produces random version 4 or time-ordered version 7 identifiers in bulk for databases and APIs.",
        "The <a href=\"/lorem-ipsum-generator/\">lorem ipsum generator</a> fills mockups and page layouts with placeholder paragraphs, sentences or words, as plain text or HTML.",
    ]),
    "pdf": ("About these PDF tools", [
        "These tools cover the PDF jobs people need most often: joining files, splitting them, making them smaller, turning images into a PDF and back, and adding a signature.",
        "Use <a href=\"/merge-pdf/\">Merge PDF</a> to combine several files into one and put the pages in order, and <a href=\"/split-pdf/\">Split PDF</a> to pull out single pages or page ranges. <a href=\"/compress-pdf/\">Compress PDF</a> reduces file size so a document fits email attachment limits or an upload form. <a href=\"/jpg-to-pdf/\">JPG to PDF</a> turns photos and scans into one PDF on A4 or Letter pages, and <a href=\"/pdf-to-jpg/\">PDF to JPG</a> saves each page as an image at 72, 150 or 300 DPI.",
        "<a href=\"/sign-pdf/\">Sign PDF</a> lets you type, draw or upload a signature, place it on the page and add the date. It adds a visible signature, not a certified digital signature, so check what the person asking for your signature accepts.",
        "Most online PDF sites upload your file to their servers. These tools process the file inside your browser instead, so contracts, bank statements and other private documents stay on your device. Large files may take a little longer on older phones.",
    ]),
    "image": ("About these image tools", [
        "These tools edit and convert pictures for websites, social media, email and forms, without installing an app.",
        "The <a href=\"/image-compressor/\">image compressor</a> shrinks JPG, PNG and WebP files to a quality level or a target size such as 100 KB, which helps with upload limits on job and government forms. The <a href=\"/image-resizer/\">image resizer</a> sets exact pixel sizes or a percentage and has presets for Instagram, YouTube and passport photos. Use <a href=\"/crop-image/\">Crop Image</a> to cut a picture to a ratio like 1:1 or 16:9, and <a href=\"/rotate-image/\">Rotate Image</a> to turn or flip photos that came out sideways.",
        "The <a href=\"/image-converter/\">image converter</a> changes files between JPG, PNG and WebP, and the <a href=\"/heic-to-jpg/\">HEIC to JPG converter</a> opens iPhone photos on Windows and older software. The <a href=\"/favicon-generator/\">favicon generator</a> builds a full icon set for a website from a logo, a letter or an emoji.",
        "Every image tool works on your device. Your photos are not uploaded, and nothing adds a watermark to the result.",
    ]),
}

# Category meta descriptions, 120-155 characters (Searchgrain page audit, 30 Dec 2026)
CAT_META = {
    "finance": "{n} free finance calculators for mortgages, loans, interest, debt payoff, salary, paycheck and tax refunds, with the formula shown for each result.",
    "everyday": "{n} free everyday calculators for percentages, age, dates, hours worked, GPA, grades, fractions and averages. Instant answers with the working shown.",
    "health": "Free health calculators: BMI and WHO weight category, daily calories (TDEE), macros in grams, and your pregnancy due date and weeks pregnant.",
    "image": "{n} free image tools to compress, resize, crop, rotate and convert JPG, PNG, WebP and HEIC photos, plus a favicon maker. Your photos are not uploaded.",
    "pdf": "{n} free PDF tools to merge, split, compress and sign PDFs and convert JPG to PDF or PDF to JPG. Files are processed in your browser, never uploaded.",
    "developer": "{n} free developer tools: JSON formatter, Base64, JWT decoder, regex tester, hash generator, cURL to code, SQL formatter and more, all in your browser.",
    "text": "Free text tools: count words and characters, change text case, preview Markdown as HTML, and compare two texts or JSON files to see what changed.",
    "generators": "Free generators for QR codes, strong passwords, UUIDs and lorem ipsum placeholder text, plus a QR code scanner. Nothing you create is stored.",
    "converters": "Free converters for units (cm to inches, kg to lbs, °C to °F), colours (HEX, RGB, HSL), Unix timestamps, and CSV to JSON or SQL. Runs in your browser.",
}

def cat_intro(key):
    if key not in CAT_INTRO:
        return ""
    h, paras = CAT_INTRO[key]
    return '<section class="content"><article><h2>' + esc(h) + '</h2>' + "".join(f"<p>{p}</p>" for p in paras) + '</article></section>'

def build_categories():
    for key, title, emoji, desc in CATS:
        items = [t for t in TOOLS if t["cat"] == key]
        if not items:
            continue
        path = f"/category/{key}/"
        write(path, head(f"{title} — Free Online | {NAME}", CAT_META[key].format(n=len(items)), path) +
              f'<main class="wrap"><div class="crumbs"><a href="/">Home</a> › {esc(title)}</div>'
              f'<div class="tool-head"><h1>{esc(title)}</h1><p>{esc(desc)}</p></div>{ad("cat_top")}'
              f'<div class="grid">{"".join(card(t) for t in items)}</div>'
              + cat_intro(key) + (CAT_NOTE.get(key, "")) + '</main>' + footer())

def build_tool(t):
    path = f"/{t['slug']}/"
    c = CAT[t["cat"]]
    related = [BY_SLUG[s] for s in t.get("related", []) if s in BY_SLUG]
    if len(related) < 5:
        related += [x for x in TOOLS if x["cat"] == t["cat"] and x is not t and x not in related][:6 - len(related)]
    faq = t.get("faq", [])
    ld = [{
        "@context": "https://schema.org", "@type": "WebApplication", "name": t["name"], "url": SITE + path,
        "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any (web browser)",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD",
                   "availability": "https://schema.org/InStock", "url": SITE + path}, "description": t["meta"]
    }, {
        "@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": c[1], "item": f"{SITE}/category/{c[0]}/"},
            {"@type": "ListItem", "position": 3, "name": t["name"], "item": SITE + path}]
    }]
    qa = QA.get(t["slug"])
    qa_html = (f'<div class="qa"><p class="qa-q">{esc(qa[0])}</p><p>{esc(qa[1])}</p></div>') if qa else ""
    faq_ld = ([qa] if qa else []) + [(q, a) for q, a in faq]
    if faq_ld:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a)}} for q, a in faq_ld]})
    faq_html = "".join(f'<details class="faq"><summary>{esc(q)}</summary><p>{a}</p></details>' for q, a in faq)
    libs = "".join(f'<script src="{asset(u[8:]) if u.startswith("/assets/") else u}"></script>' for u in t.get("libs", []))
    css = "".join(f'<link rel="stylesheet" href="{asset(u[8:]) if u.startswith("/assets/") else u}">' for u in t.get("css", []))
    rel_html = "".join(f'<li><a href="/{r["slug"]}/"><span class="mini-ic">{tool_icon(r["slug"], r["cat"], 16)}</span>{esc(r["name"])}</a></li>' for r in related[:6])
    privacy = '<div class="privacy-note"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg>Runs in your browser — nothing is uploaded.</div>' if t.get("private", True) else ""
    body = f"""<main class="wrap">
<div class="crumbs"><a href="/">Home</a> › <a href="/category/{c[0]}/">{esc(c[1])}</a> › {esc(t['name'])}</div>
<div class="tool-head"><span class="tool-ic">{tool_icon(t['slug'], t['cat'], 26)}</span><h1>{esc(t['h1'])}</h1><p>{esc(t['sub'])}</p></div>
<div class="layout">
<div>
<div class="panel" id="tool">{t['ui']}{privacy}</div>
{qa_html}
{ad("tool_below")}
<section class="content"><article>
{t['content']}
{('<h2>Frequently asked questions</h2>' + faq_html) if faq else ''}
<p class="note">{t.get("note") or f"Last updated {LASTMOD}. Results are estimates for informational purposes and are not professional financial, medical or legal advice."}</p>
</article></section>
</div>
<aside class="sidebar">
<div class="panel"><h3>Related tools</h3><ul class="side-links">{rel_html}</ul></div>
{ad("sidebar", "side")}
<div class="panel" style="margin-top:16px"><h3>More {esc(c[1])}</h3><a href="/category/{c[0]}/">Browse all →</a></div>
</aside>
</div>
</main>
{libs}
{('<script>' + t['js'] + '</script>') if t.get('js') else ''}
"""
    write(path, head(t["title"], t["meta"], path, ld, extra_head=css) + body + footer())

PAGES = {}
def build_pages():
    import pages
    for slug, (title, desc, content) in pages.PAGES.items():
        path = f"/{slug}/"
        write(path, head(f"{title} | {NAME}", desc, path) +
              f'<main class="wrap page"><div class="crumbs"><a href="/">Home</a> › {esc(title)}</div><article><h1>{esc(title)}</h1>{content}</article></main>' + footer())
    write("/404.html", head(f"Page not found | {NAME}", "Page not found", "/404.html", noindex=True) +
          '<main class="wrap page"><article><h1>Page not found</h1><p>That page does not exist. Try the <a href="/all-tools/">full list of tools</a> or search from the <a href="/">home page</a>.</p></article></main>' + footer())

def build_meta(extra=()):
    urls = list(extra) + ["/", "/all-tools/"] + [f"/category/{k}/" for k, *_ in CATS if any(t["cat"] == k for t in TOOLS)] + \
           [f"/{t['slug']}/" for t in TOOLS] + ["/about/", "/contact/", "/privacy-policy/", "/terms/", "/disclaimer/"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u in urls:
        pr = "1.0" if u == "/" else ("0.9" if u.count("/") == 2 and not u.startswith("/category") else "0.6")
        sm += f"<url><loc>{SITE}{u}</loc><lastmod>{PAGE_DATES[u]["d"] if u in PAGE_DATES else TODAY}</lastmod><priority>{pr}</priority></url>\n"
    sm += "</urlset>\n"
    open(os.path.join(DIST, "sitemap.xml"), "w").write(sm)
    open(os.path.join(DIST, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    pub = CONFIG.get("adsense_client", "").replace("ca-", "")
    open(os.path.join(DIST, "ads.txt"), "w").write(
        f"google.com, {pub}, DIRECT, f08c47fec0942fa0\n" if pub else "# ads.txt — AdSense publisher line will be added after approval\n")

def main():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    shutil.copytree(os.path.join(ROOT, "static"), DIST)
    slugs = set()
    for t in TOOLS:
        assert t["slug"] not in slugs, "duplicate slug " + t["slug"]
        slugs.add(t["slug"])
        build_tool(t)
    import sys, holidays_pages, currency_pages
    hol_urls = holidays_pages.build(sys.modules[__name__])
    fx_urls = currency_pages.build(sys.modules[__name__])
    build_home(); build_all(); build_categories(); build_pages(); build_meta(hol_urls + fx_urls)
    save_page_dates()
    print(f"Built {len(hol_urls)} holiday pages and {len(fx_urls)} currency pair pages")
    print(f"Built {len(TOOLS)} tools into {DIST}")

if __name__ == "__main__":
    main()
