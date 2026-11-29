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
    ("Source integrations", "One integration per tool pulls its data in"),
]
SOURCES = [["ServiceNow"], ["Jira"], ["Slack, Teams", "transcripts"]]


def layers(mobile):
    W = 350 if mobile else 440
    s = Svg("v-layers", mobile, W)
    top_w = 310 if mobile else 360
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
    # three tools, one arrow each into the source integrations layer
    g = 8 if mobile else 12
    cw = (W - 2 * g) / 3
    ch = 56 if mobile else 48
    lh = 21 if mobile else 17
    for i, lines in enumerate(SOURCES):
        x = i * (cw + g)
        cx = round(x + cw / 2, 1)
        s.arrow(cx, y - 2, cx, prev_bottom + 3)
        s.add(rect(round(x, 1), y, round(cw, 1), ch, "v-ext", 8))
        base = y + ch / 2 + 5 - lh * (len(lines) - 1) / 2
        for j, ln in enumerate(lines):
            s.add(t(cx, round(base + lh * j, 1), ln, "v-s", "middle"))
    y += ch
    return s.render(y + 4, "The AIM stack",
                    "Three sets of tools, ServiceNow, Jira, and Slack, Teams and meeting transcripts, each feed source integrations with their own arrow. A knowledge graph is built from that data. The dashboard reads the graph and shows a leader what needs them. Ask AX sits on top of the dashboard, in chat and voice.")


def ask_ax(mobile):
    W = 350 if mobile else 440
    title = "Ask AX at the center: a question in, a cited answer out"
    desc = ("A leader asks Ask AX in chat or by voice. Ask AX runs a query directly on the knowledge graph and gets the results back. "
            "It answers in chat or voice, and the answer carries a citation to the underlying data.")
    s = Svg("v-ask-ax", mobile, W)
    s.add(t(W // 2, 14, "THE LEADER ASKS IN", "v-m", "middle"))
    pw, ph, pg = (96, 34, 12)
    px = (W - 2 * pw - pg) // 2
    for i, name in enumerate(["Chat", "Voice"]):
        x = px + i * (pw + pg)
        s.add(rect(x, 26, pw, ph, "v-pill", 17), t(x + pw // 2, 49, name, "v-s", "middle"))
    s.arrow(W // 2, 64, W // 2, 90)
    cy = 94
    ch = 172 if mobile else 156
    s.add(rect(0, cy, W, ch, "v-card-acc", 10), t(16, cy + 30, "Ask AX", "v-t"),
          t(16, cy + 54, "Chat and voice agent on the dashboard", "v-s"))
    ry = cy + 68
    rh = 88 if mobile else 78
    s.add(rect(14, ry, W - 28, rh, "v-row-acc", 8), t(28, ry + 26, "Answer, as chat or voice", "v-s"))
    cw = 232 if mobile else 204
    s.add(rect(28, ry + 38, cw, 32, "v-chip", 16), t(28 + cw // 2, ry + 59, "Cited: underlying data ↗", "v-chip-t", "middle"))
    gy = cy + ch
    s.arrow(W // 2 - 34, gy + 2, W // 2 - 34, gy + 50)
    s.arrow(W // 2 + 34, gy + 50, W // 2 + 34, gy + 2)
    s.add(t(W // 2 - 46, gy + 30, "query", "v-m", "end"), t(W // 2 + 46, gy + 30, "results", "v-m"))
    ky = gy + 54
    s.add(rect(0, ky, W, 66, "v-card-ink", 8), t(16, ky + 28, "Knowledge graph", "v-t"), t(16, ky + 52, "Queries run here, not on the dashboard", "v-s"))
    return s.render(ky + 70, title, desc)


def connector(mobile):
    W = 350 if mobile else 440
    title = "A REST API engine: one config file per source"
    desc = ("A config file per source feeds one REST API engine that handles auth, pagination, records path and schema. "
            "The engine produces a ready connector and pipeline. Before, a custom connector per source took weeks. After, a config file per source takes hours.")
    s = Svg("v-connector", mobile, W)
    g = 8 if mobile else 12
    cw = (W - 2 * g) / 3
    for i, name in enumerate(["Source A", "Source B", "Source C"]):
        x = i * (cw + g)
        cx = round(x + cw / 2, 1)
        s.add(rect(round(x, 1), 0, round(cw, 1), 54, "v-card", 8), t(cx, 24, name, "v-t", "middle"), t(cx, 45, "config file", "v-s", "middle"))
        s.arrow(cx, 56, cx, 84)
    ey = 88
    sub = ["Auth · Pagination ·", "Records path · Schema"] if mobile else ["Auth · Pagination · Records path · Schema"]
    eh = 52 + 21 * len(sub) if mobile else 52 + 20 * len(sub)
    s.add(rect(0, ey, W, eh, "v-card-acc", 10), t(16, ey + 30, "REST API engine", "v-t"))
    for i, ln in enumerate(sub):
        s.add(t(16, ey + 54 + (21 if mobile else 20) * i, ln, "v-s"))
    s.arrow(W // 2, ey + eh + 2, W // 2, ey + eh + 28)
    ky = ey + eh + 32
    s.add(rect(0, ky, W, 62, "v-card-ink", 8), t(16, ky + 28, "Ready connector and pipeline", "v-t"), t(16, ky + 51, "Records flow incrementally", "v-s"))
    y = ky + 62 + 26
    s.add(f'<line class="v-grid" x1="0" y1="{y}" x2="{W}" y2="{y}"/>')
    y += 16
    for tag, tcls, txt, big, row in [("BEFORE", "v-m", "A custom connector per source", "Weeks", "v-row"), ("AFTER", "v-ma", "A config file per source", "Hours", "v-row-acc")]:
        if mobile:
            s.add(rect(0, y, W, 66, row, 8), t(14, y + 26, tag, tcls), t(W - 14, y + 28, big, "v-big" if big == "Hours" else "v-t", "end"), t(14, y + 52, txt, "v-s"))
            y += 76
        else:
            s.add(rect(0, y, W, 46, row, 8), t(14, y + 28, tag, tcls), t(84, y + 28, txt, "v-s"), t(W - 14, y + 30, big, "v-big" if big == "Hours" else "v-t", "end"))
            y += 56
    return s.render(y, title, desc)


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
