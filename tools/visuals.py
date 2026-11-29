#!/usr/bin/env python3
"""Generates the four selected-work visuals as inline SVG: tools/diagrams/v-<name>.svg (wide) and v-<name>.m.svg (phones).

    python3 tools/visuals.py

Two drawings per visual, because text in an SVG scales with the drawing:
  wide   440 units across, rendered about 1.3-1.45x on desktop and tablet (12-16 unit text, so 15px or more on screen)
  phone  350 units across, rendered about 1:1 on a 390px screen (14.5-16.5 unit text, nothing under 14px)
Nothing here is a product screenshot or real data: each one is a labelled schematic of something
described in the case study. Colours and font sizes are CSS classes in assets/css/site.css.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent / "diagrams"


def t(x, y, s, cls, anchor="start"):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    return f'<text class="{cls}" x="{x}" y="{y}"{a}>{escape(s)}</text>'


def rect(x, y, w, h, cls, rx=6):
    return f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>'


def wrap_words(text, width):
    lines, cur = [], ""
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines


class Svg:
    def __init__(self, name, mobile, W):
        self.name, self.mobile, self.W = name, mobile, W
        self.nm = f"{name}-m" if mobile else name
        self.parts = []

    def add(self, *items):
        self.parts.extend(items)

    def arrow(self, x1, y1, x2, y2, cls="v-line"):
        self.parts.append(f'<line class="{cls}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#ah-{self.nm})"/>')

    def render(self, h, title, desc):
        return (
            f'<svg viewBox="0 0 {self.W} {h}" role="img" aria-labelledby="t-{self.nm} d-{self.nm}" focusable="false">\n'
            f'<title id="t-{self.nm}">{escape(title)}</title>\n<desc id="d-{self.nm}">{escape(desc)}</desc>\n'
            f'<defs><marker id="ah-{self.nm}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M0,0 L10,5 L0,10 z" class="v-head"/></marker></defs>\n' + "\n".join(self.parts) + "\n</svg>\n")


def save(name, mobile, svg):
    (OUT / (f"{name}.m.svg" if mobile else f"{name}.svg")).write_text(svg, encoding="utf-8")


LAYERS = [  # top to bottom: each layer reads from the one beneath it
    ("Ask AX", "Chat and voice, on top of the dashboard"),
    ("Dashboard", "What needs a leader, and the next step"),
    ("Knowledge graph", "One graph of the program, built from the tools"),
    ("Source integrations", "ServiceNow, Jira, Slack, Teams, transcripts"),
]


def layers(mobile):
    W = 350 if mobile else 440
    s = Svg("v-layers", mobile, W)
    top_w, bot_w = (310, 260) if mobile else (360, 240)
    ty, sub0, step, pad = (27, 51, 21, 14) if mobile else (24, 44, 18, 12)
    GAP = 22
    y = 0
    s.add(rect((W - top_w) // 2, y, top_w, 34, "v-ext", 17), t(W // 2, y + 23, "Leader sees what needs them, and acts", "v-s", "middle"))
    prev_bottom = y + 34
    y = prev_bottom + GAP
    for title, sub in LAYERS:
        s.arrow(W // 2, y - 2, W // 2, prev_bottom + 3)       # each layer feeds the one above it
        lines = wrap_words(sub, 34) if mobile else [sub]
        h = sub0 + step * (len(lines) - 1) + pad
        cls = "v-card-ink" if title == "Knowledge graph" else "v-card"
        s.add(rect(0, y, W, h, cls, 8), t(16, y + ty, title, "v-t"))
        for i, ln in enumerate(lines):
            s.add(t(16, y + sub0 + step * i - 4, ln, "v-s"))
        prev_bottom = y + h
        y = prev_bottom + GAP
    s.arrow(W // 2, y - 2, W // 2, prev_bottom + 3)
    s.add(rect((W - bot_w) // 2, y, bot_w, 34, "v-ext", 17), t(W // 2, y + 23, "Customer's enterprise tools", "v-s", "middle"))
    y += 34
    return s.render(y + 4, "The AIM stack",
                    "Four layers, each reading from the one beneath it. Source integrations pull in data from ServiceNow, Jira, Slack, Teams and meeting transcripts. A knowledge graph is built from it. The dashboard reads the graph and shows a leader what needs them. Ask AX sits on top of the dashboard, in chat and voice.")


def ask_ax(mobile):
    desc = ("Before: a recommendation with no visible source, and executives don't act. After: the same recommendation with a citation to the underlying data, "
            "and leaders act. My assumption was that recommendations were too granular. Users showed they couldn't see where each one came from.")
    title = "The same recommendation, before and after citations"
    if mobile:
        s = Svg("v-ask-ax", True, 350)
        s.add(t(0, 16, "BEFORE", "v-m"), rect(0, 26, 350, 112, "v-card", 8), t(16, 54, "Recommendation", "v-t"),
              rect(16, 70, 318, 48, "v-ext", 8), t(175, 100, "No visible source", "v-s", "middle"))
        s.arrow(175, 142, 175, 166)
        s.add(rect(0, 168, 350, 44, "v-row", 22), t(175, 196, "Executives don't act", "v-s", "middle"))
        s.add(t(0, 246, "AFTER", "v-ma"), rect(0, 256, 350, 112, "v-card-acc", 8), t(16, 284, "Recommendation", "v-t"),
              rect(16, 300, 318, 48, "v-chip", 24), t(175, 330, "Cited: underlying data ↗", "v-chip-t", "middle"))
        s.arrow(175, 372, 175, 396)
        s.add(rect(0, 398, 350, 44, "v-btn", 22), t(175, 426, "Leaders act", "v-on", "middle"))
        s.add('<line class="v-grid" x1="0" y1="470" x2="350" y2="470"/>')
        s.add(t(0, 500, "MY ASSUMPTION", "v-m"), t(0, 524, "The recommendations were too granular.", "v-s v-strike"),
              t(0, 562, "WHAT USERS SHOWED", "v-ma"), t(0, 586, "They couldn't see where each one", "v-t"), t(0, 608, "came from.", "v-t"))
        return s.render(622, title, desc)
    s = Svg("v-ask-ax", False, 440)
    s.add(t(0, 14, "BEFORE", "v-m"), t(235, 14, "AFTER", "v-ma"))
    s.add(rect(0, 26, 205, 122, "v-card", 8), t(16, 54, "Recommendation", "v-t"),
          rect(14, 70, 177, 44, "v-ext", 8), t(102, 97, "No visible source", "v-s", "middle"))
    s.add(rect(235, 26, 205, 122, "v-card-acc", 8), t(251, 54, "Recommendation", "v-t"),
          rect(247, 70, 181, 44, "v-chip", 22), t(337, 97, "Cited: underlying data ↗", "v-chip-t", "middle"))
    s.arrow(102, 152, 102, 180)
    s.arrow(337, 152, 337, 180)
    s.add(rect(0, 184, 205, 40, "v-row", 20), t(102, 209, "Executives don't act", "v-s", "middle"))
    s.add(rect(235, 184, 205, 40, "v-btn", 20), t(337, 209, "Leaders act", "v-on", "middle"))
    s.add('<line class="v-grid" x1="0" y1="250" x2="440" y2="250"/>')
    s.add(t(0, 276, "MY ASSUMPTION", "v-m"), t(0, 298, "The recommendations were too granular.", "v-s v-strike"),
          t(0, 330, "WHAT USERS SHOWED", "v-ma"), t(0, 352, "They couldn't see where each one came from.", "v-t"))
    return s.render(366, title, desc)


def connector(mobile):
    title = "Many sources, one generic REST connector"
    desc = ("At Hevo, one generic REST connector took in 35+ new sources in under 3 months and fed 200+ live customer pipelines. The user supplies a URL, auth, "
            "pagination and a records path. At Nexla, a config layer on top cut new source launches from about 3 weeks to under 2 days.")
    if mobile:
        W, pw, step, hx, hw, hy0, hy1, bx, bw = 350, 56, 26, 100, 164, 20, 200, 302, 48
        s = Svg("v-connector", True, W)
        ys = [8 + i * step for i in range(8)]
        for y in ys:
            s.add(rect(0, y, pw, 20, "v-pill", 10))
        for i, y in enumerate(ys):
            ty = hy0 + 10 + i * (hy1 - hy0 - 20) / 7
            s.add(f'<line class="v-fan" x1="{pw}" y1="{y + 10}" x2="{hx}" y2="{round(ty, 1)}"/>')
            s.add(f'<line class="v-fan" x1="{hx + hw}" y1="{round(ty, 1)}" x2="{bx}" y2="{y + 10}"/>')
            s.add(rect(bx, y, bw, 20, "v-bar-acc", 10))
        cx = hx + hw // 2
        s.add(rect(hx, hy0, hw, hy1 - hy0, "v-card-acc", 10), t(cx, 76, "ONE GENERIC", "v-ma", "middle"), t(cx, 104, "REST", "v-t", "middle"),
              t(cx, 126, "connector", "v-t", "middle"), t(cx, 160, "URL · Auth", "v-s", "middle"), t(cx, 184, "Pagination · Path", "v-s", "middle"))
        s.add(t(0, 244, "35+ new sources", "v-t"), t(0, 267, "in under 3 months", "v-s"),
              t(350, 244, "200+ live", "v-t", "end"), t(350, 267, "customer pipelines", "v-s", "end"))
        s.add(rect(0, 294, 350, 104, "v-card", 8), t(16, 320, "AT NEXLA", "v-m"),
              t(16, 348, "A config layer on top:", "v-s"), t(16, 372, "~3 weeks to under 2 days", "v-s"))
        return s.render(410, title, desc)
    W, pw, hx, hw, hy0, hy1, bx, bw = 440, 92, 184, 148, 20, 172, 392, 48
    s = Svg("v-connector", False, W)
    ys = [8 + i * 24 for i in range(8)]
    for y in ys:
        s.add(rect(0, y, pw, 18, "v-pill", 9))
    for i, y in enumerate(ys):
        ty = hy0 + 8 + i * (hy1 - hy0 - 16) / 7
        s.add(f'<line class="v-fan" x1="{pw}" y1="{y + 9}" x2="{hx}" y2="{round(ty, 1)}"/>')
        s.add(f'<line class="v-fan" x1="{hx + hw}" y1="{round(ty, 1)}" x2="{bx}" y2="{y + 9}"/>')
        s.add(rect(bx, y, bw, 18, "v-bar-acc", 9))
    cx = hx + hw // 2
    s.add(rect(hx, hy0, hw, hy1 - hy0, "v-card-acc", 10), t(cx, 62, "ONE GENERIC", "v-ma", "middle"), t(cx, 88, "REST", "v-t", "middle"),
          t(cx, 108, "connector", "v-t", "middle"), t(cx, 140, "URL · Auth", "v-s", "middle"), t(cx, 160, "Pagination · Path", "v-s", "middle"))
    s.add(t(0, 216, "35+ new sources", "v-t"), t(0, 236, "in under 3 months", "v-s"),
          t(440, 216, "200+ live", "v-t", "end"), t(440, 236, "customer pipelines", "v-s", "end"))
    s.add(rect(0, 262, 440, 66, "v-card", 8), t(16, 286, "AT NEXLA", "v-m"), t(16, 312, "A config layer on top: ~3 weeks to under 2 days", "v-s"))
    return s.render(340, title, desc)


LANES = [
    ("ROUTINE CASE", ["Done, draft,", "or needs you"], None, False),
    ("FRAUD OR SECURITY STOP", ["Waiting"], "Handed to the named person", True),
    ("A TEACH THAT SKIPS A STOP", ["Refused"], "Playbook left as it was", True),
]


def handoff(mobile):
    title = "What the model proposes versus what code lets through"
    desc = ("The model proposes an outcome for each case. The policy layer is code. A routine case passes through and ends as done, draft or needs you. "
            "A fraud or security stop is forced to waiting and handed to the person the stop names. A teach that skips a hard stop is refused and the playbook is left as it was.")
    if mobile:
        s = Svg("v-handoff", True, 350)
        s.add(rect(0, 0, 350, 92, "v-card-acc", 8), t(16, 28, "MODEL", "v-ma"), t(16, 56, "Proposes an outcome", "v-t"), t(16, 78, "for each case", "v-s"))
        s.arrow(175, 95, 175, 115)
        s.add(rect(0, 118, 350, 44, "v-card-ink", 8), t(175, 146, "POLICY LAYER · CODE", "v-m", "middle"))
        boxes = [(178, 68), (258, 88), (358, 88)]
        spine_x, bx = 12, 36
        s.add(f'<line class="v-line" x1="{spine_x}" y1="164" x2="{spine_x}" y2="402"/>')
        for (y, h), (tag, ttl, sub, rer) in zip(boxes, LANES):
            cy = y + h // 2
            s.arrow(spine_x, cy, bx - 2, cy, "v-line-d" if rer else "v-line")
            s.add(rect(bx, y, 350 - bx, h, "v-card-ink" if rer else "v-card", 8), t(bx + 14, y + 27, tag, "v-m"))
            s.add(t(bx + 14, y + 52, " ".join(ttl), "v-t"))
            if sub:
                s.add(t(bx + 14, y + 76, sub, "v-s"))
        s.add('<line class="v-line" x1="0" y1="482" x2="28" y2="482"/>', t(38, 487, "Passes through", "v-m"),
              '<line class="v-line-d" x1="0" y1="510" x2="28" y2="510"/>', t(38, 515, "Rerouted by code", "v-m"))
        return s.render(528, title, desc)
    s = Svg("v-handoff", False, 440)
    s.add(rect(0, 24, 100, 244, "v-card-acc", 8), t(14, 50, "MODEL", "v-ma"), t(14, 82, "Proposes", "v-t"), t(14, 102, "an outcome", "v-s"),
          t(14, 120, "for each", "v-s"), t(14, 138, "case", "v-s"))
    s.add(rect(166, 24, 30, 244, "v-card-ink", 6))
    s.add('<text class="v-m" transform="rotate(-90 181 146)" x="181" y="150" text-anchor="middle">POLICY LAYER · CODE</text>')
    for i, (tag, ttl, sub, rer) in enumerate(LANES):
        y = 24 + i * 84
        cy = y + 38
        s.arrow(102, cy, 164, cy)
        s.arrow(198, cy, 218, cy, "v-line-d" if rer else "v-line")
        s.add(rect(220, y, 220, 76, "v-card-ink" if rer else "v-card", 8), t(234, y + 24, tag, "v-m"))
        for j, ln in enumerate(ttl):
            s.add(t(234, y + 46 + 20 * j, ln, "v-t"))
        if sub:
            s.add(t(234, y + 66, sub, "v-s"))
    s.add('<line class="v-line" x1="0" y1="294" x2="28" y2="294"/>', t(36, 299, "Passes through", "v-m"),
          '<line class="v-line-d" x1="190" y1="294" x2="218" y2="294"/>', t(226, 299, "Rerouted by code", "v-m"))
    return s.render(312, title, desc)


def main():
    OUT.mkdir(exist_ok=True)
    for name, fn in [("v-layers", layers), ("v-ask-ax", ask_ax), ("v-connector", connector), ("v-handoff", handoff)]:
        for mobile in (False, True):
            save(name, mobile, fn(mobile))


if __name__ == "__main__":
    main()
