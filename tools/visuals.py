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
    """Before/after: the same recommendation, with and without a visible source."""
    n, b = "v-ask-ax", []
    b += [t(0, 14, "BEFORE", "v-m"), t(240, 14, "AFTER", "v-ma")]
    b += [rect(0, 26, 200, 122, "v-card", 8), t(16, 54, "Recommendation", "v-t"),
          rect(16, 70, 168, 44, "v-ext", 8), t(100, 97, "No visible source", "v-s", "middle")]
    b += [rect(240, 26, 200, 122, "v-card-acc", 8), t(256, 54, "Recommendation", "v-t"),
          rect(252, 70, 176, 44, "v-chip", 22), t(340, 97, "Cited: underlying data ↗", "v-chip-t", "middle")]
    b += [arrow(100, 152, 100, 180, n), arrow(340, 152, 340, 180, n)]
    b += [rect(0, 184, 200, 40, "v-row", 20), t(100, 209, "Executives don't act", "v-s", "middle")]
    b += [rect(240, 184, 200, 40, "v-btn", 20), t(340, 209, "Leaders act", "v-on", "middle")]
    b += [f'<line class="v-grid" x1="0" y1="250" x2="440" y2="250"/>']
    b += [t(0, 274, "MY ASSUMPTION", "v-m"), t(0, 294, "The recommendations were too granular.", "v-s v-strike")]
    b += [t(0, 324, "WHAT USERS SHOWED", "v-ma"), t(0, 344, "They couldn't see where each one came from.", "v-t")]
    return wrap(n, 356, "The same recommendation, before and after citations",
                "Before: a recommendation with no visible source, and executives don't act. After: the same recommendation with a citation to the underlying data, and leaders act. My assumption was that recommendations were too granular. Users showed they couldn't see where each one came from.", b)


def connector():
    """Fan-in / fan-out: many sources, one generic connector, many pipelines."""
    n, b = "v-connector", []
    ys = [8 + i * 24 for i in range(8)]
    for y in ys:
        b.append(rect(0, y, 92, 18, "v-pill", 9))
    hub_y0, hub_y1 = 20, 172
    for i, y in enumerate(ys):
        ty = hub_y0 + 8 + i * (hub_y1 - hub_y0 - 16) / 7
        b.append(f'<line class="v-fan" x1="92" y1="{y + 9}" x2="192" y2="{round(ty, 1)}"/>')
    b += [t(0, 214, "35+ new sources", "v-t"), t(0, 232, "in under 3 months", "v-s")]
    b += [rect(192, hub_y0, 120, hub_y1 - hub_y0, "v-card-acc", 10), t(252, 70, "ONE GENERIC", "v-ma", "middle"),
          t(252, 94, "REST", "v-t", "middle"), t(252, 114, "connector", "v-t", "middle"),
          t(252, 146, "URL · Auth", "v-s", "middle"), t(252, 162, "Pagination · Path", "v-s", "middle")]
    bars = [8 + i * 24 for i in range(8)]
    for i, y in enumerate(bars):
        ty = hub_y0 + 8 + i * (hub_y1 - hub_y0 - 16) / 7
        b.append(f'<line class="v-fan" x1="312" y1="{round(ty, 1)}" x2="392" y2="{y + 9}"/>')
        b.append(rect(392, y, 48, 18, "v-bar-acc", 9))
    b += [t(440, 214, "200+ live", "v-t", "end"), t(440, 232, "customer pipelines", "v-s", "end")]
    b += [rect(0, 258, 440, 62, "v-card", 8), t(16, 282, "AT NEXLA", "v-m"),
          t(16, 306, "A config layer on top: ~3 weeks to under 2 days", "v-s")]
    return wrap(n, 330, "Many sources, one generic REST connector",
                "At Hevo, one generic REST connector took in 35+ new sources in under 3 months and fed 200+ live customer pipelines. The user supplies a URL, auth, pagination and a records path. At Nexla, a config layer on top cut new source launches from about 3 weeks to under 2 days.", b)


def handoff():
    """Three lanes through a policy gate: what the model proposes versus what code lets through."""
    n, b = "v-handoff", []
    lanes = [(24, "ROUTINE CASE", "Done, draft, or needs you", None, False),
             (100, "FRAUD OR SECURITY STOP", "Waiting", "Handed to the named person", True),
             (176, "A TEACH THAT SKIPS A STOP", "Refused", "Playbook left as it was", True)]
    b += [rect(0, 24, 92, 218, "v-card-acc", 8), t(12, 50, "MODEL", "v-ma"), t(12, 80, "Proposes", "v-t"),
          t(12, 100, "an outcome", "v-s"), t(12, 118, "for each", "v-s"), t(12, 136, "case", "v-s")]
    b += [rect(160, 24, 30, 218, "v-card-ink", 6)]
    b.append(f'<text class="v-m" transform="rotate(-90 175 133)" x="175" y="137" text-anchor="middle">POLICY LAYER · CODE</text>')
    for y, tag, title, sub, rerouted in lanes:
        cy = y + 33
        b.append(f'<line class="v-line" x1="94" y1="{cy}" x2="158" y2="{cy}" marker-end="url(#ah-{n})"/>')
        cls = "v-line-d" if rerouted else "v-line"
        b.append(f'<line class="{cls}" x1="192" y1="{cy}" x2="214" y2="{cy}" marker-end="url(#ah-{n})"/>')
        b.append(rect(216, y, 224, 66, "v-card" if not rerouted else "v-card-ink", 8))
        b += [t(230, y + 22, tag, "v-m"), t(230, y + 44, title, "v-t")]
        if sub:
            b.append(t(230, y + 60, sub, "v-s"))
    b += [f'<line class="v-line" x1="0" y1="274" x2="28" y2="274"/>', t(36, 278, "Passes through", "v-m"),
          f'<line class="v-line-d" x1="180" y1="274" x2="208" y2="274"/>', t(216, 278, "Rerouted by code", "v-m")]
    return wrap(n, 292, "What the model proposes versus what code lets through",
                "The model proposes an outcome for each case. The policy layer is code. A routine case passes through and ends as done, draft or needs you. A fraud or security stop is forced to waiting and handed to the person the stop names. A teach that skips a hard stop is refused and the playbook is left as it was.", b)


def main():
    OUT.mkdir(exist_ok=True)
    for name, fn in [("v-layers", layers), ("v-ask-ax", ask_ax), ("v-connector", connector), ("v-handoff", handoff)]:
        (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")


if __name__ == "__main__":
    main()
