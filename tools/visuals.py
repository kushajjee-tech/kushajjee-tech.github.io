#!/usr/bin/env python3
"""Generates the four selected-work visuals as inline SVG in tools/diagrams/v-*.svg.

    python3 tools/visuals.py

Each visual uses only facts already on the site. Nothing here is a product screenshot or real data:
the dashboard and feed are abstract blocks, and the chart plots two points (the start and the end of two quarters).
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


def axiamatic():
    n, b = "v-axiamatic", []
    b += [t(0, 14, "BEFORE", "v-m"), t(240, 14, "AFTER", "v-ma")]
    # Before: an abstract dashboard to read
    b += [rect(0, 26, 200, 236, "v-card", 8), t(16, 54, "CISO dashboard", "v-t")]
    for i, h in enumerate([46, 78, 38, 92, 58]):
        b.append(rect(16 + i * 34, 176 - h, 22, h, "v-bar", 3))
    for i, w in enumerate([168, 124, 148]):
        b.append(rect(16, 196 + i * 18, w, 6, "v-line-fill", 3))
    # After: an insight feed that ends in an action
    b += [rect(240, 26, 200, 236, "v-card-acc", 8), t(256, 54, "Insight feed (AIM)", "v-t")]
    b += [rect(256, 68, 168, 100, "v-row-acc", 6), t(270, 88, "NEEDS INTERVENTION", "v-ma"),
          rect(270, 98, 130, 6, "v-line-fill", 3), rect(270, 112, 96, 6, "v-line-fill", 3),
          t(270, 132, "Next step", "v-s"),
          rect(270, 140, 94, 22, "v-btn", 11), t(317, 155, "Take action", "v-btn-t", "middle")]
    b += [rect(256, 180, 168, 36, "v-row", 6), rect(270, 192, 120, 6, "v-line-fill", 3), rect(270, 204, 80, 6, "v-line-fill", 3),
          rect(256, 224, 168, 28, "v-row", 6), rect(270, 235, 110, 6, "v-line-fill", 3)]
    b += [arrow(206, 144, 234, 144, n)]
    b += [t(0, 284, "Data to read.", "v-s"), t(240, 284, "What needs you,", "v-s"), t(240, 302, "and the next step.", "v-s")]
    return wrap(n, 314, "Before and after the pivot",
                "Before: a CISO dashboard, data to read. After: an insight feed in AIM that leads with what needs a leader's intervention, shows the recommended next step, and ends in a take-action button.", b)


def ask_ax():
    n, b = "v-ask-ax", []
    b += [rect(0, 0, 200, 92, "v-card", 8), t(16, 24, "MY ASSUMPTION", "v-m"),
          t(16, 52, "Recommendations are", "v-s v-strike"), t(16, 70, "too granular.", "v-s v-strike")]
    b += [rect(240, 0, 200, 92, "v-card-acc", 8), t(256, 24, "WHAT USERS SHOWED", "v-ma"),
          t(256, 52, "They couldn't see where", "v-t"), t(256, 70, "each one came from.", "v-t")]
    b += [arrow(204, 46, 236, 46, n)]
    b += [arrow(340, 96, 340, 142, n), t(330, 124, "The fix: show the source", "v-m", "end")]
    b += [rect(0, 148, 440, 196, "v-card", 8), t(16, 172, "RECOMMENDATION", "v-m"),
          t(16, 198, "Recommended next step", "v-t"),
          rect(16, 212, 380, 6, "v-line-fill", 3), rect(16, 226, 330, 6, "v-line-fill", 3), rect(16, 240, 260, 6, "v-line-fill", 3)]
    b += [rect(16, 262, 188, 28, "v-chip", 14), t(30, 280, "Cited: underlying data ↗", "v-ma")]
    b += [t(16, 318, "Each recommendation links to the data behind it.", "v-s")]
    return wrap(n, 360, "Assumption versus finding",
                "My assumption was that recommendations were too granular. Talking to users showed they couldn't see where each one came from. The fix was a citation on each recommendation, linking it to the underlying data.", b)


def hevo():
    n, b = "v-hevo", []
    x0, x1, y0, y1 = 52, 410, 28, 220  # plot box; y scale 0-80%
    def y(v):
        return round(y1 - v / 80 * (y1 - y0), 1)
    b.append(t(0, 12, "SOURCE CONNECTION RATE", "v-m"))
    for v in (0, 20, 40, 60, 80):
        b += [f'<line class="v-grid" x1="{x0}" y1="{y(v)}" x2="{x1}" y2="{y(v)}"/>', t(x0 - 8, y(v) + 4, f"{v}%", "v-m", "end")]
    xs, xe = 84, 380
    b.append(f'<line class="v-series" x1="{xs}" y1="{y(25)}" x2="{xe}" y2="{y(65)}"/>')
    b += [f'<circle class="v-pt" cx="{xs}" cy="{y(25)}" r="6"/>', f'<circle class="v-pt-acc" cx="{xe}" cy="{y(65)}" r="7"/>']
    b += [t(xs, y(25) - 14, "25%", "v-t", "middle"), t(xe, y(65) - 16, "65%+", "v-big", "middle")]
    b += [t(xs, y1 + 22, "Start", "v-m", "middle"), t(xe, y1 + 22, "Two quarters later", "v-m", "end")]
    b += [t(x0, y1 + 50, "Only the start and the end are plotted.", "v-s"), t(x0, y1 + 68, "A metric the CTO reviewed.", "v-s")]
    return wrap(n, 306, "Source connection rate, 25% to 65%+",
                "A line from 25% at the start to 65%+ two quarters later. Only the two endpoints are plotted.", b)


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
    for name, fn in [("v-axiamatic", axiamatic), ("v-ask-ax", ask_ax), ("v-hevo", hevo), ("v-handoff", handoff)]:
        (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")


if __name__ == "__main__":
    main()
