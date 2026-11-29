#!/usr/bin/env python3
"""Generates the stepwise flow diagrams on the case pages: tools/diagrams/<name>.svg (wide) and <name>.m.svg (phones).

    python3 tools/diagrams.py

Each diagram is a vertical flow. The wide version is 420 units across (rendered about 1.3x on desktop).
The phone version is 350 units across with 14.5px+ labels and wrapped text, so it renders about 1:1 on a 390px screen
and nothing is smaller than 14px. Colours and font sizes are CSS classes in assets/css/site.css.
Only describe what the case-study copy states: these are schematics, not screenshots.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent / "diagrams"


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


def flow(name, title, desc, items, legend=None):
    for mobile in (False, True):
        W, BX, BW = (350, 14, 322) if mobile else (420, 30, 360)
        ty, sub0, step, pad, gap = (28, 25, 21, 16, 24) if mobile else (25, 21, 17, 14, 26)
        nm = f"{name}-m" if mobile else name
        y = 14
        parts = []
        for i, it in enumerate(items):
            num = it.get("num")
            if mobile:
                tl = wrap_words(it["label"], 25 if num else 29)
                sub = wrap_words(" ".join(it.get("sub", [])), 34) if it.get("sub") else []
            else:
                tl = [it["label"]]
                sub = it.get("sub", [])
            h = ty + step * (len(tl) - 1) + (sub0 - 4 + step * (len(sub) - 1) + pad if sub else 18)
            cls = {"box": "dg-box", "model": "dg-model", "core": "dg-core", "ext": "dg-ext"}[it.get("kind", "box")]
            parts.append(f'<rect class="{cls}" x="{BX}" y="{y}" width="{BW}" height="{h}" rx="6"/>')
            tx = BX + 16
            if num:
                parts.append(f'<text class="dg-n" x="{tx}" y="{y + ty}">{escape(str(num))}</text>')
                tx += 26 if mobile else 22
            for j, line in enumerate(tl):
                parts.append(f'<text class="dg-t" x="{tx}" y="{y + ty + step * j}">{escape(line)}</text>')
            base = y + ty + step * (len(tl) - 1) + sub0 - 3
            for j, line in enumerate(sub):
                parts.append(f'<text class="dg-s" x="{BX + 16}" y="{base + step * j}">{escape(line)}</text>')
            y += h
            if i < len(items) - 1:
                sep = it.get("gap", gap)
                if not it.get("no_arrow"):
                    parts.append(f'<line class="dg-line" x1="{W // 2}" y1="{y + 2}" x2="{W // 2}" y2="{y + sep - 3}" marker-end="url(#ah-{nm})"/>')
                y += sep
        if legend:
            y += 26
            lx = BX
            for cls, text in legend:
                parts.append(f'<rect class="{cls}" x="{lx}" y="{y - 12}" width="16" height="16" rx="3"/>')
                parts.append(f'<text class="dg-k" x="{lx + 24}" y="{y + 1}">{escape(text)}</text>')
                lx += 24 + int(len(text) * (9 if mobile else 8)) + 24
            y += 16
        svg = (
            f'<svg viewBox="0 0 {W} {y + 14}" role="img" aria-labelledby="t-{nm} d-{nm}" focusable="false">\n'
            f'<title id="t-{nm}">{escape(title)}</title>\n<desc id="d-{nm}">{escape(desc)}</desc>\n'
            f'<defs><marker id="ah-{nm}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="dg-head"/></marker></defs>\n'
            + "\n".join(parts) + "\n</svg>\n"
        )
        (OUT / (f"{name}.m.svg" if mobile else f"{name}.svg")).write_text(svg, encoding="utf-8")


def main():
    OUT.mkdir(exist_ok=True)

    flow("ask-ax-flow",
         "How Ask AX works",
         "An executive asks in chat or voice. Ask AX answers from AIM's insights and the data beneath them. Each recommendation carries a citation linking it to the underlying data. The executive checks the source and acts. Thumbs up or down and next action taken are the quality signals.",
         [
             dict(label="Executive asks", sub=["In chat or by voice"], kind="ext"),
             dict(label="Ask AX", kind="core", sub=["Diagnoses the issue from AIM's insights", "and the data beneath them"]),
             dict(label="Answer and recommended next step", sub=["Each recommendation carries a citation"]),
             dict(label="Citation", sub=["Links the recommendation to the underlying data"]),
             dict(label="Executive checks the source, then acts", kind="ext"),
             dict(label="Quality signals", sub=["Thumbs up or down", "Whether the user took a next action"], kind="box"),
         ])

    flow("nexla-before-after",
         "Launching a long-tail source at Nexla",
         "Before: a new data-source launch took about three weeks. After: a config feeds a config-driven wrapper that bundles REST pipelines, including API chaining and child calls, into a ready connector. Launches took under two days.",
         [
             dict(label="Before", sub=["A new data-source launch: about 3 weeks"], kind="ext", gap=24, no_arrow=True),
             dict(label="After: config", sub=["REST pipelines, including API chaining", "and child calls"]),
             dict(label="Config-driven wrapper", kind="core", sub=["Bundles the pipelines into a ready connector"]),
             dict(label="Ready connector", sub=["For a long-tail source, such as Pendo"]),
             dict(label="New launch: under 2 days", kind="ext"),
         ])

    flow("handoff-flow",
         "How Handoff works",
         "Notes go to a model build that returns a playbook with questions ranked conflicts first. The model plans a dry run on each case. Code applies a hard-stop guard, which forces waiting and a handoff to the named person. Each case ends as done, draft, waiting or needs you. A taught answer becomes a patch to the playbook, and code refuses a patch that skips a hard stop.",
         [
             dict(label="Your notes", sub=["A job in your own messy words"], kind="ext"),
             dict(label="Build", kind="model", sub=["Three parallel model calls, one typed playbook", "Questions ranked conflicts first"]),
             dict(label="Dry run", kind="model", sub=["The model plans each of 8 test cases"]),
             dict(label="Hard-stop guard", kind="core", sub=["Forces “waiting” and a handoff", "to the person the stop names"]),
             dict(label="Result", sub=["Done · Draft for you · Waiting · Needs you"]),
             dict(label="Teach", kind="model", sub=["Your answer becomes a rule in the playbook"]),
             dict(label="Safety check", kind="core", sub=["Refuses a patch that skips a hard stop"]),
         ],
         legend=[("dg-model", "Model"), ("dg-core", "Code"), ("dg-ext", "You")])


if __name__ == "__main__":
    main()
