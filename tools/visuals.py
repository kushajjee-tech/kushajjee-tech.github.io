#!/usr/bin/env python3
"""Generates the four selected-work visuals as inline SVG in tools/diagrams/v-*.svg.

    python3 tools/visuals.py

Each visual uses only facts already on the site. Nothing here is a product screenshot or real data:
each one is a labelled schematic of something described in the case study.
Colours come from CSS classes (assets/css/site.css) so they follow the light and dark themes.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent / "diagrams"
W = 440


def t(x, y, s, cls, anchor="start"):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    return f'<text class="{cls}" x="{x}" y="{y}"{a}>{escape(s)}</text>'


def rect(x, y, w, h, cls, rx=6):
    return f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>'


def arrow(x1, y1, x2, y2, name):
    return f'<line class="v-line" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#ah-{name})"/>'


def wrap(name, h, title, desc, body):
    return (
        f'<svg viewBox="0 0 {W} {h}" role="img" aria-labelledby="t-{name} d-{name}" focusable="false">\n'
        f'<title id="t-{name}">{escape(title)}</title>\n<desc id="d-{name}">{escape(desc)}</desc>\n'
        f'<defs><marker id="ah-{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" class="v-head"/></marker></defs>\n' + "\n".join(body) + "\n</svg>\n"
    )


def layers():
    n, b = "v-layers", []
    rows = [
        ("1", "Source Integrations", "Pull data in from the customer's tools"),
        ("2", "Metrics Library", "Standardise the data into metrics"),
        ("3", "Automated Pulsing", "Sits between the metrics and the insights"),
        ("4", "AI insights", "Flag what needs intervention, recommend next actions"),
        ("5", "Ask AX", "Chat and voice assistant for diagnosing issues"),
    ]
    y = 0
    b += [rect(110, y, 220, 30, "v-ext", 15), t(220, y + 20, "Customer's enterprise tools", "v-s", "middle")]
    y += 30
    for i, (num, title, sub) in enumerate(rows):
        b.append(arrow(220, y + 2, 220, y + 16, n))
        y += 18
        cls = "v-card-ink" if num == "4" else "v-card"
        b += [rect(0, y, 440, 52, cls, 8), t(16, y + 22, num, "v-ma"), t(38, y + 22, title, "v-t"), t(38, y + 41, sub, "v-s")]
        y += 52
    b.append(arrow(220, y + 2, 220, y + 16, n))
    y += 18
    b += [rect(40, y, 360, 30, "v-ext", 15), t(220, y + 20, "Leader sees what needs them, and acts", "v-s", "middle")]
    y += 30
    return wrap(n, y + 4, "The AIM platform layers",
                "Five layers from the customer's tools to the leader: Source Integrations, Metrics Library, Automated Pulsing, AI insights with recommended actions, and Ask AX.", b)


def ask_ax():
    n, b = "v-ask-ax", []
    b += [rect(0, 0, 200, 92, "v-card", 8), t(16, 24, "MY ASSUMPTION", "v-m"),
          t(16, 52, "Recommendations are", "v-s v-strike"), t(16, 70, "too granular.", "v-s v-strike")]
    b += [rect(240, 0, 200, 92, "v-card-acc", 8), t(256, 24, "WHAT USERS SHOWED", "v-ma"),
          t(256, 52, "They couldn't see where", "v-t"), t(256, 70, "each one came from.", "v-t")]
    b += [arrow(204, 46, 236, 46, n)]
    b += [arrow(340, 96, 340, 142, n), t(330, 124, "The fix: show the source", "v-m", "end")]
    b += [rect(0, 148, 440, 132, "v-card", 8), t(16, 172, "RECOMMENDATION", "v-m"),
          t(16, 198, "Recommended next step", "v-t")]
    b += [rect(16, 212, 188, 28, "v-chip", 14), t(30, 230, "Cited: underlying data ↗", "v-ma")]
    b += [t(16, 264, "Each recommendation links to the data behind it.", "v-s")]
    return wrap(n, 296, "Assumption versus finding",
                "My assumption was that recommendations were too granular. Talking to users showed they couldn't see where each one came from. The fix was a citation on each recommendation, linking it to the underlying data.", b)


def connector():
    n, b = "v-connector", []
    b += [rect(0, 0, 190, 124, "v-card", 8), t(16, 24, "YOU SUPPLY", "v-m")]
    for i, line in enumerate(["URL", "Auth", "Pagination", "Records path"]):
        b.append(t(16, 52 + i * 20, line, "v-t"))
    b += [arrow(196, 62, 226, 62, n)]
    b += [rect(230, 0, 210, 124, "v-card-acc", 8), t(246, 24, "GENERIC REST ENGINE", "v-ma"),
          t(246, 52, "Authenticates, pages through", "v-s"), t(246, 70, "the results, finds the records", "v-s"), t(246, 88, "and structures them", "v-s")]
    b += [arrow(335, 128, 335, 158, n)]
    b += [rect(0, 160, 440, 84, "v-card-ink", 8), t(16, 184, "AT HEVO", "v-m"),
          t(16, 210, "35+ new sources in under 3 months", "v-t"), t(16, 230, "200+ live customer pipelines, no engineering work per source", "v-s")]
    b += [arrow(220, 248, 220, 272, n)]
    b += [rect(0, 274, 440, 84, "v-card", 8), t(16, 298, "AT NEXLA", "v-m"),
          t(16, 324, "A config layer on top of the connector", "v-t"), t(16, 344, "New source launches: about 3 weeks to under 2 days", "v-s")]
    return wrap(n, 362, "One connector for any REST API",
                "The user supplies a URL, auth, pagination and records path. The generic REST engine authenticates, pages through the results, finds the records and structures them. At Hevo this gave 35+ new sources in under 3 months and 200+ live customer pipelines. At Nexla, a config layer on top cut new source launches from about 3 weeks to under 2 days.", b)


def handoff():
    n, b = "v-handoff", []
    b += [rect(0, 0, 300, 92, "v-card-acc", 8), t(16, 24, "MODEL", "v-ma"),
          t(16, 52, "Proposes: builds the playbook,", "v-t"), t(16, 72, "plans each dry-run case", "v-t")]
    b += [arrow(150, 94, 150, 126, n)]
    b += [rect(0, 128, 300, 136, "v-card-ink", 8), t(16, 152, "POLICY LAYER · CODE", "v-m"),
          t(16, 180, "Hard stops", "v-t"),
          t(16, 202, "Fraud or security stop → forced to", "v-s"), t(16, 220, "“waiting”, handed to a named person", "v-s"),
          t(16, 244, "Refuses a teach that skips a stop", "v-s")]
    b += [arrow(150, 266, 150, 298, n)]
    b += [rect(0, 300, 300, 88, "v-card", 8), t(16, 324, "ACTION", "v-m"),
          t(16, 350, "Done · Draft · Waiting · Needs you", "v-t"), t(16, 370, "Dry run: nothing touches real systems", "v-s")]
    for i, line in enumerate(["The model", "can't override", "a hard stop."]):
        b.append(t(322, 190 + i * 18, line, "v-s"))
    b.append(f'<line class="v-line" x1="304" y1="196" x2="318" y2="196"/>')
    return wrap(n, 404, "Handoff: model, policy layer, action",
                "The model proposes. A policy layer in code enforces hard stops for fraud and security: the case is forced to waiting and handed to a named person, and a teach that skips a stop is refused. Then the action: done, draft, waiting or needs you.", b)


def main():
    OUT.mkdir(exist_ok=True)
    for name, fn in [("v-layers", layers), ("v-ask-ax", ask_ax), ("v-connector", connector), ("v-handoff", handoff)]:
        (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")


if __name__ == "__main__":
    main()
