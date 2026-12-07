#!/usr/bin/env python3
"""Builds the static site from content-drafts/*.md.

    python3 tools/diagrams.py && python3 tools/casediagrams.py && python3 tools/visuals.py   # only if a diagram changed
    python3 tools/build.py

The generated HTML is committed, so GitHub Pages serves the repo as-is: no build step runs on deploy.
Needs the `markdown` package locally only (pip install markdown).

Inputs
  content-drafts/home.md       sections (# name) with items (## name) and `key: value` lines
  content-drafts/<slug>.md     case studies: front matter, then Markdown, plus {{figure:...}} / {{image:...}} / ::: tldr
  tools/diagrams/*.svg         from tools/diagrams.py, tools/casediagrams.py and tools/visuals.py
Outputs
  index.html, work/<slug>/index.html, 404.html, sitemap.xml, robots.txt
"""
import html
import json
import re
from datetime import date
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
DRAFTS = ROOT / "content-drafts"
DIAGRAMS = ROOT / "tools" / "diagrams"
BASE = "https://kushajjee-tech.github.io"
EMAIL = "kushajagarwal1997@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/kushaj-agarwal"
GITHUB = "https://github.com/kushajjee-tech"
RESUME = "https://drive.google.com/file/d/11_dhDBW68yH5lYLaKUIwrvawIC04dm_6/view?usp=sharing"
SITE = "Kushaj Agarwal"
OG_IMAGE = f"{BASE}/assets/img/og.png"
OG_ALT = "Kushaj Agarwal. I build AI products enterprise leaders trust enough to act on."
CASES = ["ai-insights-platform", "ask-ax", "rest-api-connector", "handoff"]
TODAY = date.today().isoformat()

# Old v1 hash links keep working: this runs in <head> of "/" before first paint.
LEGACY_REDIRECT = (
    "(function(){var m={'axiamatic-aim':'/work/ai-insights-platform/','ai-onboarding':'/work/ai-insights-platform/#onboarding',"
    "'rest-connectors':'/work/rest-api-connector/','projects':'/#work'};var h=location.hash.slice(1);"
    "if(h&&Object.prototype.hasOwnProperty.call(m,h))location.replace(m[h]);})();"
)
THEME_INIT = ("document.documentElement.classList.add('js');"
              "try{var t=localStorage.getItem('theme');if(t==='dark'||t==='light')document.documentElement.setAttribute('data-theme',t)}catch(e){}")

MOON = '<svg class="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
SUN = ('<svg class="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true">'
       '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>')


# ---------------------------------------------------------------- helpers
def esc(s):
    return html.escape(s, quote=True)


def txt(s):
    """Escape text and use a typographic apostrophe."""
    return html.escape(s, quote=False).replace("'", "’")


def is_ext(href):
    return href.startswith("http")


def link(label, href, cls="lnk"):
    ext = ' target="_blank" rel="noopener"' if is_ext(href) else ""
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{esc(href)}"{ext}>{txt(label)}</a>'


COMPANIES = {"Axiamatic": "https://www.axiamatic.com/", "Hevo Data": "https://hevodata.com/"}


def co_txt(s):
    """txt(), with a company name turned into a link to the company's site."""
    out = txt(s)
    for name, url in COMPANIES.items():
        out = out.replace(name, f'<a class="co" href="{url}" target="_blank" rel="noopener">{name}</a>', 1)
    return out


def parse_links(s):
    out = []
    for part in s.split(" ; "):
        label, href = part.split("|", 1)
        out.append((label.strip(), href.strip()))
    return out


def inline_md(s):
    h = markdown.markdown(s, extensions=["smarty"])
    return re.sub(r"^<p>|</p>$", "", h.strip())


def svg(name):
    """Both drawings of a diagram: the wide one and the phone one. CSS shows one of them."""
    wide = (DIAGRAMS / f"{name}.svg").read_text(encoding="utf-8").strip().replace("<svg ", '<svg class="svg-d" ', 1)
    phone = (DIAGRAMS / f"{name}.m.svg").read_text(encoding="utf-8").strip().replace("<svg ", '<svg class="svg-m" ', 1)
    return wide + phone


# ---------------------------------------------------------------- page chrome
def head(title, desc, canonical, extra="", og_type="website", noindex=False):
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{txt(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}<link rel="canonical" href="{esc(canonical)}">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#FAFAF7">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#101011">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(OG_ALT)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{OG_IMAGE}">
<meta name="twitter:image:alt" content="{esc(OG_ALT)}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml" sizes="any">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/instrument-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>{THEME_INIT}</script>
{extra}<link rel="stylesheet" href="/assets/css/site.css">
<script src="/assets/js/site.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def nav():
    return f"""<header class="nav">
<div class="wrap nav-in">
<a class="brand" href="/">{SITE}</a>
<nav class="nav-links" aria-label="Primary">
<a href="/#work">Work</a><a href="/#experience">Experience</a><a href="/#contact">Contact</a><a href="{RESUME}" target="_blank" rel="noopener">Resume &#8599;</a>
</nav>
<button type="button" class="theme-btn" aria-label="Switch to dark mode">{MOON}{SUN}</button>
</div>
</header>
"""


def footer(foot):
    return f"""<footer class="foot" id="contact">
<div class="wrap">
<p class="eyebrow">Contact</p>
<a class="foot-mail" href="mailto:{EMAIL}">{EMAIL}</a>
<div class="foot-links">{link("LinkedIn ↗", LINKEDIN, "")}{link("GitHub ↗", GITHUB, "")}{link("Resume ↗", RESUME, "")}</div>
<div class="foot-base">
<p><a href="{esc(foot["outside_href"])}">{txt(foot["outside"])}</a></p>
<p>&copy; 2026 {SITE} &middot; Bangalore</p>
</div>
</div>
</footer>
</body>
</html>
"""


# ---------------------------------------------------------------- home
def parse_home(text):
    data, sec, item = {}, None, None
    for line in text.splitlines():
        if line.startswith("# "):
            sec = line[2:].strip()
            data[sec] = {"items": []}
            item = None
        elif line.startswith("## "):
            item = {"name": line[3:].strip(), "bullets": []}
            data[sec]["items"].append(item)
        elif line.startswith("- ") and item is not None:
            item["bullets"].append(line[2:].strip())
        elif re.match(r"^[a-z_]+: ", line):
            k, v = line.split(": ", 1)
            (item if item is not None else data[sec])[k] = v.strip()
    return data


def build_home(d):
    hero, work, builds = d["hero"], d["work"], d["builds"]
    xp, how, foot = d["experience"], d["principles"], d["footer"]

    rows = []
    for it in work["items"]:
        badge = f'<span class="badge">{txt(it["badge"])}</span>' if it.get("badge") else ""
        extra = "".join(link(l, h) for l, h in parse_links(it["links"])) if it.get("links") else ""
        rows.append(f"""<li class="work-row grid reveal">
<div class="work-text">
<p class="eyebrow">{co_txt(it["eyebrow"])}{badge}</p>
<h3 class="work-title"><a href="{esc(it["href"])}">{txt(it["title"])}</a></h3>
<p class="work-sum">{txt(it["summary"])}</p>
<p class="work-metric">{txt(it["metric"])}</p>
<div class="work-links"><a class="lnk" href="{esc(it["href"])}">Read case study &rarr;</a>{extra}</div>
</div>
<figure class="work-visual visual">{svg(it["visual"])}<figcaption>{txt(it["notice"])}</figcaption></figure>
</li>""")

    cards = []
    for it in builds["items"]:
        links = "".join(link(l, h) for l, h in parse_links(it["links"]))
        cards.append(f"""<li class="build reveal">
<h3>{txt(it["name"])}</h3>
<p class="lead">{txt(it["lead"])}</p>
<p class="rest">{txt(it["text"])}</p>
<div class="links">{links}</div>
</li>""")

    xp_rows = []
    for it in xp["items"]:
        more = f'<p class="xp-more"><a class="lnk" href="{esc(it["href"])}">Case study &rarr;</a></p>' if it.get("href") else ""
        xp_rows.append(f"""<li class="xp-row reveal">
<p class="xp-when">{txt(it["name"])}</p>
<div>
<p class="xp-who">{co_txt(it["company"])} <span>&middot; {txt(it["role"])}</span></p>
<p class="xp-res">{txt(it["result"])}</p>
{more}
</div>
</li>""")

    hows = []
    for it in how["items"]:
        l, h = it["link"].split("|", 1)
        hows.append(f"""<li class="reveal">
<h3>{txt(it["name"])}</h3>
<p>{txt(it["text"])}</p>
<a class="lnk" href="{esc(h)}">{txt(l)}</a>
</li>""")

    title = "Kushaj Agarwal | Product Manager, Agentic AI & Data Platforms"
    desc = ("Product manager in Bangalore. I build AI products enterprise leaders trust enough to act on: "
            "0→1 in agentic AI and data integration. First PM at Axiamatic, previously Hevo Data.")
    person = {
        "@context": "https://schema.org", "@type": "Person", "name": SITE, "jobTitle": "Product Manager",
        "url": BASE + "/", "sameAs": [LINKEDIN, GITHUB],
        "address": {"@type": "PostalAddress", "addressLocality": "Bangalore", "addressCountry": "IN"},
    }
    extra = (f"<script>{LEGACY_REDIRECT}</script>\n"
             f'<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>\n')
    page = head(title, desc, BASE + "/", extra) + nav() + f"""<main id="main">
<section class="wrap hero grid" aria-labelledby="h1">
<img class="hero-photo" src="/assets/img/portrait.webp" width="480" height="480" alt="{esc(hero["portrait_alt"])}" fetchpriority="high">
<p class="eyebrow">{txt(hero["eyebrow"])}</p>
<h1 id="h1">{txt(hero["headline"])}</h1>
<p class="hero-sub">{txt(hero["subline"])}</p>
<div class="hero-cta"><a class="btn" href="#work">{txt(hero["cta"])}</a>{link(hero["resume_label"], RESUME)}</div>
</section>

<section class="wrap section" id="work" aria-labelledby="work-h">
<div class="section-head"><h2 id="work-h">{txt(work["heading"])}</h2></div>
<ol class="work-list">
{chr(10).join(rows)}
</ol>
</section>

<section class="wrap section" id="builds" aria-labelledby="builds-h">
<div class="section-head"><h2 id="builds-h">{txt(builds["heading"])}</h2></div>
<ul class="builds">
{chr(10).join(cards)}
</ul>
</section>

<section class="wrap section" id="experience" aria-labelledby="xp-h">
<div class="section-head"><h2 id="xp-h">{txt(xp["heading"])}</h2></div>
<ol class="xp">
{chr(10).join(xp_rows)}
</ol>
</section>

<section class="wrap section" id="how" aria-labelledby="how-h">
<div class="section-head"><h2 id="how-h">{txt(how["heading"])}</h2></div>
<ul class="how">
{chr(10).join(hows)}
</ul>
</section>
</main>
""" + footer(foot)
    (ROOT / "index.html").write_text(page, encoding="utf-8")


# ---------------------------------------------------------------- case studies
def split_front(raw):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    fm = {}
    for line in m.group(1).splitlines():
        k, v = line.split(": ", 1)
        v = v.strip()
        if len(v) > 1 and v[0] == '"' and v[-1] == '"':
            v = v[1:-1]
        fm[k.strip()] = v
    return fm, m.group(2)


def read_case(slug):
    fm, body = split_front((DRAFTS / f"{slug}.md").read_text(encoding="utf-8"))
    fm["slug"] = slug
    fm["body"] = body
    return fm


def build_case(fm, cases, foot):
    # TODO(Kushaj) items stay visible on the page: {{todo:text}} becomes a labelled marker
    body = re.sub(r"\{\{todo:(.+?)\}\}", lambda m: f'<mark class="todo">TODO(Kushaj): {txt(m.group(1))}</mark>', fm["body"])
    tldr = ""
    m = re.search(r"::: tldr\n(.*?)\n:::\n", body, re.S)
    if m:
        rows = re.findall(r"^- \*\*(.+?)\*\* (.+)$", m.group(1), re.M)
        dl = "".join(f"<div><dt>{txt(k)}</dt><dd>{inline_md(v)}</dd></div>" for k, v in rows)
        tldr = f'<aside class="tldr" id="tldr" aria-label="Summary"><h2>TL;DR</h2><dl>{dl}</dl></aside>'
        body = body.replace(m.group(0), "")

    blocks = {}

    def fig(mo):
        key = f"@@B{len(blocks)}@@"
        name, cap = mo.group(1), mo.group(2)
        cls = "figure v" if name.startswith("v-") else "figure wide" if name.startswith("cd-") else "figure"
        blocks[key] = f'<figure class="{cls}">{svg(name)}<figcaption>{txt(cap)}</figcaption></figure>'
        return f"\n{key}\n"

    def img(mo):
        key = f"@@B{len(blocks)}@@"
        name, w, h, alt, cap = mo.groups()
        blocks[key] = (f'<figure class="shot"><img src="/assets/img/{name}.webp" width="{w}" height="{h}" '
                       f'alt="{esc(alt)}" loading="lazy" decoding="async"><figcaption>{txt(cap)}</figcaption></figure>')
        return f"\n{key}\n"

    body = re.sub(r"^\{\{figure:([\w-]+)\|(.+?)\}\}$", fig, body, flags=re.M)
    body = re.sub(r"^\{\{image:([\w-]+)\|(\d+)\|(\d+)\|(.+?)\|(.+?)\}\}$", img, body, flags=re.M)
    out = markdown.markdown(body, extensions=["extra", "sane_lists", "smarty"])
    for key, val in blocks.items():
        out = out.replace(f"<p>{key}</p>", val)
    out = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', out)
    assert "@@B" not in out, f"unreplaced block in {fm['slug']}"

    toc_items = ['<li><a href="#tldr">TL;DR</a></li>']
    for hid, htext in re.findall(r'<h2 id="([\w-]+)">(.*?)</h2>', out):
        toc_items.append(f'<li><a href="#{hid}">{htext}</a></li>')

    status = ""
    if fm.get("status") or fm.get("links"):
        parts = []
        if fm.get("status"):
            parts.append(f"<span>{txt(fm['status'])}</span>")
        if fm.get("links"):
            parts += [link(l, h, "") for l, h in parse_links(fm["links"])]
        status = f'<p class="status">{"".join(parts)}</p>'

    idx = CASES.index(fm["slug"])
    nxt = next(c for c in cases if c["slug"] == (fm.get("next") or CASES[(idx + 1) % len(CASES)]))
    prv = next(c for c in cases if c["slug"] == CASES[(idx - 1) % len(CASES)])
    if fm.get("pn"):
        end_nav = (f'<nav class="pn" aria-label="More case studies">\n'
                   f'<div class="pn-prev"><p>Previous case study</p><a href="/work/{prv["slug"]}/">&larr; {txt(prv["title"])}</a></div>\n'
                   f'<div class="pn-next"><p>Next case study</p><a href="/work/{nxt["slug"]}/">{txt(nxt["title"])} &rarr;</a></div>\n</nav>')
    else:
        end_nav = (f'<nav class="next" aria-label="Next case study">\n<p>Next case study</p>\n'
                   f'<a href="/work/{nxt["slug"]}/">{txt(nxt["title"])} &rarr;</a>\n</nav>')
    url = f"{BASE}/work/{fm['slug']}/"
    article = {
        "@context": "https://schema.org", "@type": "Article", "headline": fm["title"], "description": fm["description"],
        "author": {"@type": "Person", "name": SITE, "url": BASE + "/"}, "mainEntityOfPage": url,
    }
    extra = f'<script type="application/ld+json">{json.dumps(article, ensure_ascii=False)}</script>\n'
    page = head(fm["meta_title"], fm["description"], url, extra, og_type="article") + nav() + f"""<main id="main" class="wrap">
<div class="case-top"><a class="back" href="/#work">&larr; All work</a></div>
<header class="case-head">
<p class="eyebrow">{co_txt(fm["eyebrow"])}</p>
<h1>{txt(fm["title"])}</h1>
{status}
<p class="lede">{txt(fm["lede"])}</p>
</header>
<div class="case-grid">
<nav class="toc" aria-label="On this page"><p>On this page</p><ol>{"".join(toc_items)}</ol></nav>
<article class="prose">
{tldr}
{out}
{end_nav}
</article>
</div>
</main>
""" + footer(foot)
    out_dir = ROOT / "work" / fm["slug"]
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(page, encoding="utf-8")


def build_404(foot):
    page = head("Page not found | " + SITE, "This page doesn't exist.", BASE + "/404.html", noindex=True) + nav() + """<main id="main" class="wrap">
<header class="case-head">
<p class="eyebrow">404</p>
<h1>This page doesn't exist.</h1>
<p class="lede"><a href="/">Back to the home page</a> or <a href="/#work">straight to the work</a>.</p>
</header>
</main>
""" + footer(foot)
    (ROOT / "404.html").write_text(page, encoding="utf-8")


def build_meta():
    urls = [BASE + "/"] + [f"{BASE}/work/{s}/" for s in CASES]
    items = "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + items + "</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nDisallow: /content-drafts/\nDisallow: /tools/\n\nSitemap: {BASE}/sitemap.xml\n",
        encoding="utf-8")


def main():
    cases = [read_case(s) for s in CASES]
    home = parse_home((DRAFTS / "home.md").read_text(encoding="utf-8"))
    build_home(home)
    for c in cases:
        build_case(c, cases, home["footer"])
    build_404(home["footer"])
    build_meta()
    print("built: index.html,", ", ".join(f"work/{c['slug']}/" for c in cases), "404.html sitemap.xml robots.txt")


if __name__ == "__main__":
    main()
