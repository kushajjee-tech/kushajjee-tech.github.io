#!/usr/bin/env python3
"""Generates the inline SVG diagrams in tools/diagrams/. Run: python3 tools/diagrams.py

Every diagram is a vertical flow, 420 units wide, so it stays legible at 375px.
Colours are CSS classes defined in assets/css/site.css, so one file works in light and dark.
Only describe what the case-study copy states: these are schematics, not screenshots.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent / "diagrams"
W, BX, BW, GAP = 420, 30, 360, 26


def box_h(sub):
    return 44 if not sub else 43 + 16 * len(sub)


def flow(name, title, desc, items, legend=None):
    """items: dicts with label, sub (list[str]), kind in box|model|core|ext, num (optional), note (optional right-aligned mono)."""
    y = 14
    parts, tops = [], []
    for i, it in enumerate(items):
        sub = it.get("sub", [])
        h = box_h(sub)
        tops.append((y, h))
        cls = {"box": "dg-box", "model": "dg-model", "core": "dg-core", "ext": "dg-ext"}[it.get("kind", "box")]
        parts.append(f'<rect class="{cls}" x="{BX}" y="{y}" width="{BW}" height="{h}" rx="6"/>')
        tx = BX + 16
        if it.get("num"):
            parts.append(f'<text class="dg-n" x="{tx}" y="{y + 25}">{escape(str(it["num"]))}</text>')
            tx += 22
        parts.append(f'<text class="dg-t" x="{tx}" y="{y + 25}">{escape(it["label"])}</text>')
        for j, line in enumerate(sub):
            parts.append(f'<text class="dg-s" x="{BX + 16}" y="{y + 45 + 16 * j}">{escape(line)}</text>')
        y += h
        if i < len(items) - 1:
            sep = it.get("gap", GAP)
            if not it.get("no_arrow"):
                parts.append(f'<line class="dg-line" x1="{W // 2}" y1="{y + 2}" x2="{W // 2}" y2="{y + sep - 3}" marker-end="url(#ah-{name})"/>')
            if it.get("arrow_note"):
                parts.append(f'<text class="dg-k" x="{W // 2 + 10}" y="{y + sep - 8}">{escape(it["arrow_note"])}</text>')
            y += sep
    if legend:
        y += 22
        lx = BX
        for cls, text in legend:
            parts.append(f'<rect class="{cls}" x="{lx}" y="{y - 10}" width="14" height="14" rx="3"/>')
            parts.append(f'<text class="dg-k" x="{lx + 20}" y="{y + 1}">{escape(text)}</text>')
            lx += 20 + 7 * len(text) + 26
        y += 14
    h_total = y + 14
    svg = (
        f'<svg viewBox="0 0 {W} {h_total}" role="img" aria-labelledby="t-{name} d-{name}" focusable="false">\n'
        f'<title id="t-{name}">{escape(title)}</title>\n<desc id="d-{name}">{escape(desc)}</desc>\n'
        f'<defs><marker id="ah-{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="dg-head"/></marker></defs>\n'
        + "\n".join(parts) + "\n</svg>\n"
    )
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")


def main():
    OUT.mkdir(exist_ok=True)

    flow("platform-layers",
         "The AIM platform layers",
         "Five layers from the customer's tools to the leader: Source Integrations, Metrics Library, Automated Pulsing, AI insights with recommended actions, and Ask AX.",
         [
             dict(label="Customer's enterprise tools", sub=["Where the program's data lives"], kind="ext"),
             dict(label="Source Integrations", num="1", sub=["Connect to the tools and pull data in"]),
             dict(label="Metrics Library", num="2", sub=["Standardise the data into metrics"]),
             dict(label="Automated Pulsing", num="3", sub=["Sits between the metrics and the insights"]),
             dict(label="AI insights", num="4", kind="core", sub=["Flag what needs intervention", "Recommend next actions", "Let leaders take them in the platform"]),
             dict(label="Ask AX", num="5", sub=["Chat and voice assistant for diagnosing issues"]),
             dict(label="Program leader", sub=["Sees what needs intervention, acts on it"], kind="ext"),
         ])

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

    flow("rest-connector-flow",
         "The generic REST API connector",
         "A user supplies the URL, auth, pagination and records path. The engine authenticates, pages through results, finds the records, builds a schema, and feeds a live pipeline.",
         [
             dict(label="What the user supplies", sub=["URL · auth · pagination · records path"], kind="ext"),
             dict(label="Auth", num="1", sub=["Authenticate with the API"], kind="model"),
             dict(label="Pagination", num="2", sub=["Page through the results"], kind="model"),
             dict(label="Records path", num="3", sub=["Find the records in each response"], kind="model"),
             dict(label="Schema", num="4", sub=["Structure the records"], kind="model"),
             dict(label="Live pipeline", kind="core", sub=["200+ live customer pipelines"]),
         ],
         legend=[("dg-model", "Handled by the engine"), ("dg-ext", "User input")])

    flow("connection-funnel",
         "Where connection rate sits",
         "Setting up a source leads to a pre-flight config test, then a pipeline, then usage. If a source can't connect, there is no pipeline and no usage. Connection rate rose from 25% to 65%+ in two quarters.",
         [
             dict(label="Set up a source", sub=["The user configures a connection"], kind="ext", arrow_note="Connection rate measured here"),
             dict(label="Pre-flight config test", kind="core", sub=["Shows real rows during setup,", "before a pipeline is created"]),
             dict(label="Pipeline created", sub=["Recovers from checkpoints if it fails"]),
             dict(label="Usage", sub=["No connection, no pipeline, no usage"]),
             dict(label="Connection rate: 25% → 65%+", sub=["In two quarters. A metric the CTO reviewed."], kind="ext"),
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
