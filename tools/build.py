#!/usr/bin/env python3
"""Builds the static site from content-drafts/*.md.

    python3 tools/build.py

The generated HTML is committed, so GitHub Pages serves the repo as-is: no build step runs on deploy.
Needs the `markdown` package locally only (pip install markdown).

Inputs
  content-drafts/home.md       sections (# name) with items (## name) and `key: value` lines
  content-drafts/<slug>.md     case studies: front matter, then Markdown, plus {{figure:...}} / {{image:...}} / ::: tldr
  tools/diagrams/*.svg         from tools/diagrams.py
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
RESUME = "https://tinyurl.com/KushajAgarwal1"
SITE = "Kushaj Agarwal"
OG_IMAGE = f"{BASE}/assets/img/og.png"
OG_ALT = "Kushaj Agarwal. I build B2B products where AI and data have to be trustworthy."
CASES = ["ai-insights-platform", "ask-ax", "rest-api-connector", "handoff"]
TODAY = date.today().isoformat()

# Old v1 hash links keep working: this runs in <head> of "/" before first paint.
LEGACY_REDIRECT = (
    "(function(){var m={'axiamatic-aim':'/work/ai-insights-platform/','ai-onboarding':'/work/ai-insights-platform/#onboarding',"
    "'rest-connectors':'/work/rest-api-connector/','projects':'/#work'};var h=location.hash.slice(1);"
    "if(h&&Object.prototype.hasOwnProperty.call(m,h))location.replace(m[h]);})();"
)
THEME_INIT = "try{var t=localStorage.getItem('theme');if(t==='dark'||t==='light')document.documentElement.setAttribute('data-theme',t)}catch(e){}"


# ---------------------------------------------------------------- helpers
def esc(s):
    return html.escape(s, quote=True)


def txt(s):
    """Escape text and use a typographic apostrophe."""
    return html.escape(s, quote=False).replace("'", "’")


def is_ext(href):
    return href.startswith("http")


def link(label, href, cls=""):
    ext = ' target="_blank" rel="noopener"' if is_ext(href) else ""
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{esc(href)}"{ext}>{txt(label)}</a>'


def parse_links(s):
    out = []
    for part in s.split(" ; "):
        label, href = part.split("|", 1)
        out.append((label.strip(), href.strip()))
    return out


def inline_md(s):
    h = markdown.markdown(s, extensions=["smarty"])
    return re.sub(r"^<p>|</p>$", "", h.strip())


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
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#FAF8F4">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#101214">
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
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/newsreader-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>{THEME_INIT}</script>
{extra}<link rel="stylesheet" href="/assets/css/site.css">
<script src="/assets/js/site.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(home=False):
    p = "" if home else "/"
    return f"""<header class="wrap site-head">
<a class="brand" href="/">{SITE}</a>
<nav class="nav" aria-label="Primary">
<a href="{p}#work">Work</a><a href="{p}#trail">Trail</a><a href="{p}#contact">Contact</a>
<button type="button" class="theme-btn" aria-label="Switch to dark mode">Dark</button>
</nav>
</header>
"""


def footer(outside, outside_href):
    return f"""<footer class="wrap site-foot">
<p><a href="{esc(outside_href)}">{txt(outside)}</a></p>
<p>&copy; 2026 {SITE} &middot; Bangalore</p>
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


def tags_html(csv):
    return '<ul class="tags">' + "".join(f"<li>{txt(t.strip())}</li>" for t in csv.split(",")) + "</ul>"


def build_home(fm_footer):
    d = parse_home((DRAFTS / "home.md").read_text(encoding="utf-8"))
    hero, work, builds, trail = d["hero"], d["work"], d["builds"], d["trail"]
    princ, cur, contact = d["principles"], d["currently"], d["contact"]

    work_items = []
    for it in work["items"]:
        badge = f'<span class="badge">{txt(it["badge"])}</span>' if it.get("badge") else ""
        extra = link(it["extra_label"], it["extra_href"], "work-extra") if it.get("extra_label") else ""
        work_items.append(f"""<li class="work-item">
<span class="work-num" aria-hidden="true">{esc(it["name"])}</span>
<div>
<p class="work-cat">{txt(it["category"])}{badge}</p>
<h3 class="work-title"><a href="{esc(it["href"])}">{txt(it["title"])}</a></h3>
<p class="work-teaser">{txt(it["teaser"])}</p>
<p class="metric">{txt(it["metric"])}</p>
{tags_html(it["tags"])}
<span class="work-cta" aria-hidden="true">Read the case study &rarr;</span>{extra}
</div>
</li>""")

    cards = []
    for it in builds["items"]:
        links = "".join(link(l, h) for l, h in parse_links(it["links"]))
        cards.append(f"""<li class="card">
<h3>{txt(it["name"])}</h3>
<p>{txt(it["text"])}</p>
{tags_html(it["tags"])}
<div class="links">{links}</div>
</li>""")

    roles = []
    for it in trail["items"]:
        details = ""
        if it["bullets"]:
            lis = "".join(f"<li>{txt(b)}</li>" for b in it["bullets"])
            more = ""
            if it.get("link"):
                l, h = it["link"].split("|", 1)
                more = f'<a class="role-link" href="{esc(h)}">{txt(l)}</a>'
            details = f"<details><summary>More</summary><ul>{lis}</ul>{more}</details>"
        roles.append(f"""<li class="role">
<p class="role-when">{txt(it["dates"])}</p>
<div>
<h3>{txt(it["name"])}</h3>
<p class="role-title">{txt(it["role"])}</p>
<p class="role-sum">{txt(it["summary"])}</p>
{details}
</div>
</li>""")

    ps = []
    for it in princ["items"]:
        l, h = it["link"].split("|", 1)
        ps.append(f"""<li class="principle">
<h3>{txt(it["name"])}</h3>
<p>{txt(it["text"])}</p>
<a href="{esc(h)}">{txt(l)}</a>
</li>""")

    cur_links = "".join(link(l, h) for l, h in parse_links(cur["links"]))
    title = "Kushaj Agarwal | Product Manager, Agentic AI & Data Platforms"
    desc = ("Product manager in Bangalore. 0→1 in agentic AI and data integration. "
            "I build B2B products where AI and data have to be trustworthy.")
    person = {
        "@context": "https://schema.org", "@type": "Person", "name": SITE, "jobTitle": "Product Manager",
        "url": BASE + "/", "sameAs": [LINKEDIN, GITHUB],
        "address": {"@type": "PostalAddress", "addressLocality": "Bangalore", "addressCountry": "IN"},
    }
    extra = (f"<script>{LEGACY_REDIRECT}</script>\n"
             f'<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>\n')
    page = head(title, desc, BASE + "/", extra) + header(home=True) + f"""<main id="main">
<div class="wrap">
<section class="hero" aria-labelledby="h1">
<img class="portrait" src="/assets/img/portrait.webp" width="360" height="360" alt="{esc(hero["portrait_alt"])}">
<div>
<p class="eyebrow">{txt(hero["eyebrow"])}</p>
<h1 id="h1">{txt(hero["headline"])}</h1>
<p class="sub">{txt(hero["subline"])}</p>
<div class="cta-row">
<a class="btn btn-primary" href="#work">See the work</a>
<a class="btn btn-ghost" href="{RESUME}" target="_blank" rel="noopener">Resume &#8599;</a>
<a class="btn btn-ghost" href="mailto:{EMAIL}">{EMAIL}</a>
</div>
<div class="link-row">{link("LinkedIn ↗", LINKEDIN)}{link("GitHub ↗", GITHUB)}</div>
</div>
</section>

<section class="section" id="work" aria-labelledby="work-h">
<div class="section-head"><h2 id="work-h">{txt(work["heading"])}</h2><p>{txt(work["intro"])}</p></div>
<ol class="work-list">
{chr(10).join(work_items)}
</ol>
</section>

<section class="section" id="builds" aria-labelledby="builds-h">
<div class="section-head"><h2 id="builds-h">{txt(builds["heading"])}</h2><p>{txt(builds["intro"])}</p></div>
<ul class="card-grid">
{chr(10).join(cards)}
</ul>
</section>

<section class="section" id="trail" aria-labelledby="trail-h">
<div class="section-head"><h2 id="trail-h">{txt(trail["heading"])}</h2><p>{txt(trail["intro"])}</p></div>
<ol class="trail">
{chr(10).join(roles)}
</ol>
</section>

<section class="section" id="how" aria-labelledby="how-h">
<div class="section-head"><h2 id="how-h">{txt(princ["heading"])}</h2><p>{txt(princ["intro"])}</p></div>
<ul class="principles" style="list-style:none;margin:0;padding:0">
{chr(10).join(ps)}
</ul>
</section>

<section class="section" id="currently" aria-labelledby="cur-h">
<div class="section-head"><h2 id="cur-h">{txt(cur["heading"])}</h2></div>
<div class="note"><p>{txt(cur["text"])}</p><div class="links">{cur_links}</div></div>
</section>

<section class="section" id="contact" aria-labelledby="contact-h">
<div class="section-head"><h2 id="contact-h">{txt(contact["heading"])}</h2></div>
<p style="margin:0"><a class="contact-mail" href="mailto:{EMAIL}">{EMAIL}</a></p>
<div class="link-row">{link("Resume ↗", RESUME)}{link("LinkedIn ↗", LINKEDIN)}{link("GitHub ↗", GITHUB)}</div>
</section>
</div>
</main>
""" + footer(fm_footer["outside"], fm_footer["outside_href"])
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    return d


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


def svg(name):
    return (DIAGRAMS / f"{name}.svg").read_text(encoding="utf-8").strip()


def read_case(slug):
    fm, body = split_front((DRAFTS / f"{slug}.md").read_text(encoding="utf-8"))
    fm["slug"] = slug
    fm["body"] = body
    return fm


def build_case(fm, cases, footer_data):
    body = fm["body"]
    tldr = ""
    m = re.search(r"::: tldr\n(.*?)\n:::\n", body, re.S)
    if m:
        rows = re.findall(r"^- \*\*(.+?)\*\* (.+)$", m.group(1), re.M)
        dl = "".join(f"<div><dt>{txt(k)}</dt><dd>{inline_md(v)}</dd></div>" for k, v in rows)
        tldr = f'<aside class="tldr" aria-label="Summary"><h2>TL;DR</h2><dl>{dl}</dl></aside>'
        body = body.replace(m.group(0), "")

    blocks = {}

    def fig(mo):
        key = f"@@B{len(blocks)}@@"
        name, cap = mo.group(1), mo.group(2)
        blocks[key] = (f'<figure class="figure"><div class="figure-box">{svg(name)}</div>'
                       f"<figcaption>{txt(cap)}</figcaption></figure>")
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
    assert "@@B" not in out, f"unreplaced block in {fm['slug']}"

    status = ""
    if fm.get("status") or fm.get("links"):
        parts = []
        if fm.get("status"):
            parts.append(f"<span>{txt(fm['status'])}</span>")
        if fm.get("links"):
            parts += [link(l, h) for l, h in parse_links(fm["links"])]
        status = f'<p class="status">{"".join(parts)}</p>'

    nxt = next(c for c in cases if c["slug"] == fm["next"])
    url = f"{BASE}/work/{fm['slug']}/"
    article = {
        "@context": "https://schema.org", "@type": "Article", "headline": fm["title"], "description": fm["description"],
        "author": {"@type": "Person", "name": SITE, "url": BASE + "/"}, "mainEntityOfPage": url,
    }
    extra = f'<script type="application/ld+json">{json.dumps(article, ensure_ascii=False)}</script>\n'
    page = head(fm["meta_title"], fm["description"], url, extra, og_type="article") + header() + f"""<main id="main" class="wrap case">
<a class="back" href="/#work">&larr; All work</a>
<header class="case-head col">
<p class="eyebrow">{txt(fm["eyebrow"])}</p>
<h1>{txt(fm["title"])}</h1>
{status}
<p class="lede">{txt(fm["lede"])}</p>
</header>
<article class="col prose">
{tldr}
{out}
</article>
<nav class="next col" aria-label="Next case study">
<p>Next case study</p>
<a href="/work/{nxt["slug"]}/">{txt(nxt["title"])} &rarr;</a>
</nav>
</main>
""" + footer(footer_data["outside"], footer_data["outside_href"])
    out_dir = ROOT / "work" / fm["slug"]
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(page, encoding="utf-8")


def build_404(footer_data):
    page = head("Page not found | " + SITE, "This page doesn't exist.", BASE + "/404.html", noindex=True) + header() + f"""<main id="main" class="wrap case">
<div class="case-head col">
<p class="eyebrow">404</p>
<h1>This page doesn't exist.</h1>
<p class="lede"><a href="/">Back to the home page</a> or <a href="/#work">straight to the work</a>.</p>
</div>
</main>
""" + footer(footer_data["outside"], footer_data["outside_href"])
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
    foot = home["footer"]
    build_home(foot)
    for c in cases:
        build_case(c, cases, foot)
    build_404(foot)
    build_meta()
    print("built: index.html,", ", ".join(f"work/{c['slug']}/" for c in cases), "404.html sitemap.xml robots.txt")


if __name__ == "__main__":
    main()
