#!/usr/bin/env python3
"""Generates the "How it works" diagrams on the AI insights, Ask AX and REST connector case pages.

    python3 tools/casediagrams.py

Writes tools/diagrams/cd-<name>.svg (wide, 720 units across) and cd-<name>.m.svg (phones, 350 units across).
The phone drawings use larger text units so that nothing renders below 14px on a 375px screen.
Colours and font sizes are CSS classes (cd-*) in assets/css/site.css; the accent is used once per diagram,
on the part everything else depends on. Only draw what the case-study copy states.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent / "diagrams"
KIND = {"box": "cd-box", "ext": "cd-ext", "acc": "cd-acc"}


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


class D:
    def __init__(self, name, mobile):
        self.name, self.m = name, mobile
        self.W = 350 if mobile else 720
        self.M = 12 if mobile else 16
        self.parts = []
        self.mid = f"ah-{name}{'-m' if mobile else ''}"
        self.ct = 10.3 if mobile else 10.0      # glyph width estimates for wrapping (title bold / sub)
        self.cs = 8.9 if mobile else 8.7
        self.step = 21.5 if mobile else 21
        self.tstep = 23 if mobile else 22

    # ---------------------------------------------------------------- cards
    def _pair_size(self, w, pair):
        if not pair:
            return 0, []
        if self.m:
            cw = w - 28
            chips = [wrap_words(t, int((cw - 24) / self.cs)) for _, t in pair]
            hs = [22 + 21.5 + self.step * (len(c) - 1) + 14 for c in chips]
            return sum(hs) + 8 * (len(pair) - 1), (chips, hs)
        cw = (w - 28 - 12) / 2
        chips = [wrap_words(t, int((cw - 24) / self.cs)) for _, t in pair]
        h = max(22 + 21 + self.step * (len(c) - 1) + 14 for c in chips)
        return h, (chips, [h] * len(pair))

    def size(self, w, title, sub=None, pair=None, tw=None):
        tl = wrap_words(title, max(6, int((tw or (w - 28)) / self.ct)))
        sl = wrap_words(sub, max(6, int((w - 28) / self.cs))) if sub else []
        h = 32 + self.tstep * (len(tl) - 1) + (21 + self.step * (len(sl) - 1) if sl else 0)
        ph, pm = self._pair_size(w, pair)
        h = h + (14 + ph + 12 if pair else 14)
        return h, (tl, sl, pm)

    def card(self, x, y, w, kind, title, sub=None, pair=None, h=None, vcenter=False):
        need, (tl, sl, pm) = self.size(w, title, sub, pair)
        h = max(h or 0, need)
        self.parts.append(f'<rect class="{KIND[kind]}" x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/>')
        tcls = "cd-t cd-t-acc" if kind == "acc" else "cd-t"
        off = (h - need) / 2 if vcenter else 0
        by = y + 32 + off
        for j, line in enumerate(tl):
            self.parts.append(f'<text class="{tcls}" x="{x + 14}" y="{by + self.tstep * j:.1f}">{escape(line)}</text>')
        last = by + self.tstep * (len(tl) - 1)
        for j, line in enumerate(sl):
            self.parts.append(f'<text class="cd-s" x="{x + 14}" y="{last + 21 + self.step * j:.1f}">{escape(line)}</text>')
        if sl:
            last = last + 21 + self.step * (len(sl) - 1)
        if pair:
            chips, hs = pm
            cy = last + 14
            for i, ((label, _), lines) in enumerate(zip(pair, chips)):
                if self.m:
                    cx, cw, ch = x + 14, w - 28, hs[i]
                else:
                    cw = (w - 28 - 12) / 2
                    cx, ch = x + 14 + i * (cw + 12), hs[i]
                self.parts.append(f'<rect class="cd-chip" x="{cx:.1f}" y="{cy:.1f}" width="{cw:.1f}" height="{ch:.1f}" rx="4"/>')
                self.parts.append(f'<text class="cd-bl" x="{cx + 12:.1f}" y="{cy + 22:.1f}">{escape(label)}</text>')
                for j, line in enumerate(lines):
                    self.parts.append(f'<text class="cd-s" x="{cx + 12:.1f}" y="{cy + 22 + 21 + self.step * j:.1f}">{escape(line)}</text>')
                if self.m:
                    cy += ch + 8
        return h

    # ---------------------------------------------------------------- lines
    def path(self, d, cls="dg-line", arrow=True):
        end = f' marker-end="url(#{self.mid})"' if arrow else ""
        self.parts.append(f'<path class="{cls}" d="{d}"{end}/>')

    def down(self, x, y1, y2):
        self.path(f"M{x:.1f} {y1 + 2:.1f} V{y2 - 3:.1f}")

    def right(self, x1, x2, y):
        self.path(f"M{x1 + 2:.1f} {y:.1f} H{x2 - 3:.1f}")

    def label(self, x, y, text, cls="cd-bl", rotate=False, anchor=None):
        a = f' text-anchor="{anchor}"' if anchor else ""
        if rotate:
            self.parts.append(f'<text class="{cls}"{a} transform="translate({x:.1f} {y:.1f}) rotate(-90)">{escape(text)}</text>')
        else:
            self.parts.append(f'<text class="{cls}"{a} x="{x:.1f}" y="{y:.1f}">{escape(text)}</text>')

    # ---------------------------------------------------------------- patterns
    def vstack(self, y, x, w, specs, gap=24, arrows=True):
        """Cards stacked top to bottom, with down arrows. Returns (bottom y, [(top, bottom)])."""
        spans = []
        for i, s in enumerate(specs):
            h = self.card(x, y, w, *s[:3], **(s[3] if len(s) > 3 else {}))
            spans.append((y, y + h))
            y += h
            if i < len(specs) - 1:
                if arrows:
                    self.down(x + w / 2, y, y + gap)
                y += gap
        return y, spans

    def hrow(self, y, x, total_w, specs, gap=30, arrows=True):
        """Equal-width cards in one row (wide only). Returns (bottom y, [(x, w)])."""
        n = len(specs)
        w = (total_w - gap * (n - 1)) / n
        hs = [self.size(w, s[1], s[2] if len(s) > 2 else None, (s[3] if len(s) > 3 else {}).get("pair"))[0] for s in specs]
        h = max(hs)
        pos = []
        for i, s in enumerate(specs):
            cx = x + i * (w + gap)
            self.card(cx, y, w, s[0], s[1], s[2] if len(s) > 2 else None, h=h, **(s[3] if len(s) > 3 else {}))
            pos.append((cx, w))
            if arrows and i > 0:
                self.right(cx - gap, cx, y + h / 2)
        return y + h, pos, h

    def snake(self, y, specs, cols, gap_y=26):
        """A chain of cards: rows of `cols` on wide (elbow between rows), one column on phones."""
        M, W = self.M, self.W
        if self.m:
            bottom, _ = self.vstack(y, M, W - 2 * M, specs)
            return bottom
        rows = [specs[i:i + cols] for i in range(0, len(specs), cols)]
        prev = None
        for ri, rs in enumerate(rows):
            if prev:
                px, pw, pb = prev
                first_cx = M + (W - 2 * M - 30 * (len(rs) - 1)) / len(rs) / 2
                mid = pb + gap_y / 2
                self.path(f"M{px + pw / 2:.1f} {pb + 2:.1f} V{mid:.1f} H{first_cx:.1f} V{pb + gap_y - 3:.1f}")
                y = pb + gap_y
            bottom, pos, _ = self.hrow(y, M, W - 2 * M, rs)
            prev = (pos[-1][0], pos[-1][1], bottom)
            y = bottom
        return y

    def band(self, y, title, build):
        """A surface-coloured band with a label; `build(y_inside)` draws the cards and returns the bottom y."""
        start = len(self.parts)
        lines = wrap_words(title, 29 if self.m else 80)
        top = y + 34 + 21 * (len(lines) - 1)
        bottom = build(top)
        rect = f'<rect class="cd-band" x="0" y="{y}" width="{self.W}" height="{bottom - y + 14}" rx="8"/>'
        lab = [f'<text class="cd-bl" x="{self.M + 4}" y="{y + 23 + 21 * k}">{escape(t)}</text>' for k, t in enumerate(lines)]
        self.parts[start:start] = [rect] + lab
        return bottom + 14

    def svg(self, y, title, desc):
        nm = self.mid
        return (
            f'<svg viewBox="0 0 {self.W} {int(y + 14)}" role="img" aria-labelledby="t-{nm} d-{nm}" focusable="false">\n'
            f'<title id="t-{nm}">{escape(title)}</title>\n<desc id="d-{nm}">{escape(desc)}</desc>\n'
            f'<defs><marker id="{nm}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="dg-head"/></marker></defs>\n'
            + "\n".join(self.parts) + "\n</svg>\n"
        )


def save(name, d, y, title, desc):
    f = f"cd-{name}.m.svg" if d.m else f"cd-{name}.svg"
    (OUT / f).write_text(d.svg(y, title, desc), encoding="utf-8")


# ---------------------------------------------------------------- the stack (graph, dashboard, Ask AX)
def stack(d, y, feed_from=None, subs=True):
    """Knowledge graph at the base, dashboard on it, Ask AX on top. A thin line runs from Ask AX down to the graph.
    feed_from: (x, bottom y) of the step above, drawn as an arrow into the graph's left side."""
    W, M, m = d.W, d.M, d.m
    gl = 22 if m else 44                 # left gutter for the feed arrow
    x = M + (gl if feed_from else 0)
    w = (W - x - M - (84 if m else 210))
    spec = [
        ("box", "Ask AX", "Ask in chat or voice about what the dashboard shows." if subs else None),
        ("box", "Dashboard", "What needs me, and the next steps." if subs else None),
        ("acc", "Knowledge graph", "Entities and the relationships between them." if subs else None),
    ]
    top = y
    pos = []
    for i, (k, t, s) in enumerate(spec):
        h = d.card(x, y, w, k, t, s)
        pos.append((y, y + h))
        y += h + (26 if i < 2 else 0)
    # reads-from arrows point up: graph -> dashboard -> Ask AX
    for i in (1, 0):
        d.path(f"M{x + w / 2:.1f} {pos[i + 1][0] - 2:.1f} V{pos[i][1] + 3:.1f}")
    # thin line from Ask AX straight down to the graph
    lx = x + w + (18 if m else 30)
    ask_mid = (pos[0][0] + pos[0][1]) / 2
    kg_mid = (pos[2][0] + pos[2][1]) / 2
    d.path(f"M{x + w + 2:.1f} {ask_mid:.1f} H{lx:.1f} V{kg_mid:.1f} H{x + w + 4:.1f}", cls="dg-line cd-thin")
    if m:
        d.label(lx + 20, (ask_mid + kg_mid) / 2, "queries run here", cls="cd-cl", rotate=True, anchor="middle")
    else:
        d.label(lx + 12, (ask_mid + kg_mid) / 2 + 6, "queries run here", cls="cd-cl")
    if feed_from:
        fx, fy = feed_from
        lx0 = M + 8
        mid = (fy + top) / 2
        d.path(f"M{fx:.1f} {fy + 2:.1f} V{mid:.1f} H{lx0 + 2:.1f} V{kg_mid:.1f} H{x - 3:.1f}")
    return y


# ---------------------------------------------------------------- diagram 1
def platform():
    title = "From scattered tools to a leader's next action"
    desc = ("Four separate sources feed Source Integrations: ServiceNow, Jira, Slack and Teams with meeting transcripts. "
            "Data then passes through PII scrubbing, a tenant-separated container with one per customer account, normalization, "
            "and AI extraction that infers missing fields such as the owner and date of a meeting-transcript item. "
            "The result is stored in a knowledge graph. The dashboard reads from the graph. Ask AX sits on top of the dashboard, "
            "and its queries run directly on the graph.")
    norm_pair = [("JIRA TICKET", "Owner and date already present."), ("TRANSCRIPT", "Owner and date missing.")]
    ext_pair = [("JIRA TICKET", "Nothing to infer."), ("TRANSCRIPT", "The AI infers owner and date from the text.")]
    for m in (False, True):
        d = D("platform", m)
        W, M = d.W, d.M
        y = 12
        steps_w = W - 2 * M if m else 560
        sx = M if m else (W - steps_w) / 2
        if m:
            # four sources, each with its own arrow into one tall Source Integrations box
            src = [("ServiceNow", None), ("Jira", None), ("Slack", None), ("Teams", "+ meeting transcripts")]
            cw = 118
            hs = [d.size(cw, t, s)[0] for t, s in src]
            ys, cy = [], y
            for h in hs:
                ys.append(cy)
                cy += h + 10
            total = cy - 10 - y
            bx = M + cw + 44
            bw = W - M - bx
            for (t, s), yy, h in zip(src, ys, hs):
                d.card(M, yy, cw, "ext", t, s)
                d.right(M + cw, bx, yy + h / 2)
            d.card(bx, y, bw, "box", "Source integrations", h=total, vcenter=True)
            y += total
        else:
            src = [("ServiceNow", None), ("Jira", None), ("Slack", None), ("Teams", "+ meeting transcripts")]
            bottom, pos, _ = d.hrow(y, M, W - 2 * M, [("ext", t, s) for t, s in src], gap=16, arrows=False)
            gap = 30
            for px, pw in pos:
                d.down(px + pw / 2, bottom, bottom + gap)
            y = bottom + gap
            h = d.card(M, y, W - 2 * M, "box", "Source integrations", "A separate integration for each source pulls its data in.")
            y += h
        y += 26
        specs = [
            ("box", "PII scrubbing", "Personal information is removed before anything else happens, so the AI never sees it."),
            ("box", "Tenant-separated container", "One per customer account. One customer's data never mixes with another's."),
            ("box", "Normalization", "Every record takes one common shape: identity, what, when, owner and more. Not every source can fill every field.", dict(pair=norm_pair)),
            ("box", "AI extraction", "Fills the gaps by inferring the missing fields from the text.", dict(pair=ext_pair)),
        ]
        # arrow from the integrations box into the first step
        d.down(W / 2 if not m else (bx + bw / 2), y - 26, y)
        bottom, spans = d.vstack(y, sx, steps_w, specs)
        y = bottom + 26
        feed_x = W / 2 if not m else (M + steps_w / 2)
        y = stack(d, y, feed_from=(feed_x, bottom))
        save("platform", d, y, title, desc)


# ---------------------------------------------------------------- diagram 2
def askax():
    title = "How Ask AX answers a question"
    desc = ("A customer types a question, or speaks it and speech to text converts it. The semantic layer maps the customer's words "
            "to exact definitions. An LLM and query generator turns the question into a query. The query runs directly on the "
            "knowledge graph, and the results come back as a response, as chat or voice. Earlier turns feed back in as context. "
            "An evaluation suite tests the whole flow. Below, the stack shows Ask AX as the top layer on the dashboard, with its queries running on the knowledge graph.")
    for m in (False, True):
        d = D("askax", m)
        W, M = d.W, d.M
        if not m:
            top = 64
            # inputs
            hq = d.card(16, top, 128, "box", "Text question")
            hv = d.card(16, top + hq + 24, 128, "ext", "Voice", "Spoken.")
            stt_y = top + hq + 24 + hv + 24
            hs = d.card(16, stt_y, 128, "box", "Speech to text")
            d.down(80, top + hq + 24 + hv, stt_y)
            # semantic layer
            sem_y = top
            hsem = d.card(176, sem_y, 150, "box", "Semantic layer", "Maps the customer's words to exact definitions, so a term always means the same thing.")
            d.path(f"M146 {top + hq / 2:.1f} H160 V{sem_y + 38:.1f} H173")
            d.path(f"M146 {stt_y + hs / 2:.1f} H160 V{sem_y + hsem - 36:.1f} H173")
            # llm
            hl = d.card(358, top, 170, "box", "LLM and query generator", "Turns the question into a query on the knowledge graph, using the definitions.", h=hsem)
            d.right(326, 358, top + hsem / 2)
            # response
            hr = d.card(560, top, 144, "box", "Response", "Chat reply or spoken voice, as the customer wants.", h=hsem)
            # knowledge graph under llm and response
            kg_y = top + hsem + 64
            hk = d.card(358, kg_y, 346, "acc", "Knowledge graph", "Entities and the relationships between them.")
            d.down(443, top + hsem, kg_y)
            d.label(453, top + hsem + 36, "query", cls="cd-cl")
            d.path(f"M632 {kg_y - 2:.1f} V{top + hsem + 3:.1f}")
            d.label(642, top + hsem + 36, "results", cls="cd-cl")
            # context loop
            d.path(f"M632 {top - 2} V44 H80 V{top - 3}")
            d.label(96, 36, "CONTEXT CARRY-FORWARD · earlier turns feed back in", cls="cd-bl")
            flow_bottom = kg_y + hk
            ev_bottom = flow_bottom + 44
            d.parts.insert(0, f'<rect class="cd-eval" x="1" y="1" width="{W - 2}" height="{ev_bottom - 1}" rx="10"/>')
            d.label(16, ev_bottom - 16, "EVALUATION SUITE · tests the whole flow", cls="cd-bl")
            y = ev_bottom + 40
            d.label(M + 4, y, "WHERE ASK AX LIVES", cls="cd-bl")
            y = stack(d, y + 14, subs=False)
        else:
            cw = W - 2 * M - 40
            top = 70
            hw = (cw - 10) / 2
            hq = d.card(M + 12, top, hw, "ext", "Voice", "Spoken.")
            hq2 = d.card(M + 12 + hw + 10, top, hw, "box", "Text question", h=hq)
            stt_y = top + hq + 24
            hs = d.card(M + 12, stt_y, hw, "box", "Speech to text")
            d.down(M + 12 + hw / 2, top + hq, stt_y)
            sem_y = stt_y + hs + 24
            qx = M + 12 + hw + 10 + hw / 2
            d.down(qx, top + hq, sem_y)
            d.down(M + 12 + hw / 2, stt_y + hs, sem_y)
            y = sem_y
            specs = [
                ("box", "Semantic layer", "Maps the customer's words to exact definitions, so a term always means the same thing."),
                ("box", "LLM and query generator", "Turns the question into a query on the knowledge graph, using the definitions."),
            ]
            bottom, spans = d.vstack(y, M + 12, cw, specs)
            d.label(M + 12 + cw / 2 + 10, bottom + 21, "query", cls="cd-cl")
            kg_y = bottom + 26 + 0
            d.down(M + 12 + cw / 2, bottom, kg_y)
            hk = d.card(M + 12, kg_y, cw, "acc", "Knowledge graph", "Entities and the relationships between them.")
            r_y = kg_y + hk + 26
            d.down(M + 12 + cw / 2, kg_y + hk, r_y)
            d.label(M + 12 + cw / 2 + 10, kg_y + hk + 21, "results", cls="cd-cl")
            hr = d.card(M + 12, r_y, cw, "box", "Response", "Chat reply or spoken voice, as the customer wants.")
            # context loop up the right side
            lx = M + 12 + cw + 14
            d.path(f"M{M + 14 + cw:.1f} {r_y + hr / 2:.1f} H{lx:.1f} V{top - 14} H{M + 12 + hw + 10 + hw / 2:.1f} V{top - 3}")
            d.label(lx + 20, (r_y + hr / 2 + top) / 2, "context carry-forward", cls="cd-cl", rotate=True, anchor="middle")
            ev_bottom = r_y + hr + 18
            d.parts.insert(0, f'<rect class="cd-eval" x="1" y="1" width="{W - 2}" height="{ev_bottom - 1}" rx="10"/>')
            d.label(M + 4, 24, "EVALUATION SUITE", cls="cd-bl")
            d.label(M + 4, 45, "tests the whole flow", cls="cd-bl")
            y = ev_bottom + 40
            d.label(M + 4, y, "WHERE ASK AX LIVES", cls="cd-bl")
            y = stack(d, y + 14, subs=False)
        save("askax", d, y, title, desc)


# ---------------------------------------------------------------- diagram 3
def connector():
    title = "One connector, any REST API"
    desc = ("A config file with endpoints and parameters is the only thing that changes per source. It drives auth, pagination and a records path, "
            "then schema, the pipeline and the destination. Underneath, three checks make connections succeed: a pre-flight test before the pipeline is created, "
            "spike alerts during the run, and recovery from a checkpoint after a failure.")
    for m in (False, True):
        d = D("connector", m)
        W, M = d.W, d.M
        y = 12
        if m:
            specs = [
                ("acc", "Config file", "Endpoints and parameters. The only thing that changes per source."),
                ("box", "Auth", "Whichever the source uses."),
                ("box", "Pagination", "How to page through the results."),
                ("box", "Records path", "Where in the response the records sit."),
                ("box", "Schema", "Inferred from the records. Changes are flagged."),
                ("box", "Pipeline", "Records flow incrementally, with checkpoints."),
                ("box", "Destination", "Where the data lands."),
            ]
            bottom, _ = d.vstack(y, M, W - 2 * M, specs)
            y = bottom + 26
        else:
            h = d.card(M, y, W - 2 * M, "acc", "Config file", "Endpoints and parameters. The only thing that changes per source.")
            y += h
            d.down(W / 2, y, y + 26)
            y += 26
            rows = [
                [("box", "Auth", "Whichever the source uses."), ("box", "Pagination", "How to page through the results."), ("box", "Records path", "Where in the response the records sit.")],
                [("box", "Schema", "Inferred from the records. Changes are flagged."), ("box", "Pipeline", "Records flow incrementally, with checkpoints."), ("box", "Destination", "Where the data lands.")],
            ]
            prev = None
            for ri, rs in enumerate(rows):
                if prev:
                    pb, plast = prev
                    first_cx = M + (W - 2 * M - 60) / 3 / 2
                    mid = pb + 13
                    d.path(f"M{plast:.1f} {pb + 2:.1f} V{mid:.1f} H{first_cx:.1f} V{pb + 23:.1f}")
                    y = pb + 26
                bottom, pos, _ = d.hrow(y, M, W - 2 * M, rs)
                prev = (bottom, pos[-1][0] + pos[-1][1] / 2)
                y = bottom
            y += 26
        if m:
            def build(yy):
                b, _ = d.vstack(yy, M + 4, W - 2 * M - 8, [
                    ("box", "Pre-flight test", "Before: checks the config works before the pipeline is created.", dict()),
                    ("box", "Spike alerts", "During: warn when data volume suddenly jumps."),
                    ("box", "Recovery from checkpoint", "After a failure: resume from where it stopped, not from zero."),
                ], arrows=False, gap=10)
                return b
        else:
            def build(yy):
                b, _, _ = d.hrow(yy, M + 4, W - 2 * M - 8, [
                    ("box", "Pre-flight test", "Before: checks the config works before the pipeline is created."),
                    ("box", "Spike alerts", "During: warn when data volume suddenly jumps."),
                    ("box", "Recovery from checkpoint", "After a failure: resume from where it stopped, not from zero."),
                ], gap=16, arrows=False)
                return b
        y = d.band(y, "MAKING CONNECTIONS SUCCEED", build)
        save("connector", d, y, title, desc)


# ---------------------------------------------------------------- diagram 4
def nexla():
    title = "The Nexla config layer, before and after"
    desc = ("Before: a new source meant building a custom connector, which took about three weeks. After: a new source means writing a config "
            "that holds chained calls and child calls, and the result is a ready connector in under two days. Inside the config: call one lists items; "
            "for each item, call two gets the details; the results are bundled into the connector.")
    for m in (False, True):
        d = D("nexla", m)
        W, M = d.W, d.M
        y = 12

        def chain(specs):
            def build(yy):
                if m:
                    b, _ = d.vstack(yy, M + 4, W - 2 * M - 8, specs)
                    return b
                b, _, _ = d.hrow(yy, M + 4, W - 2 * M - 8, specs, gap=34)
                return b
            return build

        y = d.band(y, "BEFORE", chain([("ext", "New source"), ("box", "Build a custom connector", "About 3 weeks.")]))
        y += 14
        y = d.band(y, "AFTER", chain([("ext", "New source"), ("acc", "Write a config", "Chained calls and child calls."), ("box", "Ready connector", "Under 2 days.")]))
        y += 14
        y = d.band(y, "INSIDE THE CONFIG", chain([
            ("box", "Call 1", "List the items."),
            ("box", "Call 2, for each item", "Get its details."),
            ("box", "Bundle", "The calls become one connector."),
        ]))
        save("nexla", d, y, title, desc)


def main():
    OUT.mkdir(exist_ok=True)
    platform()
    askax()
    connector()
    nexla()


if __name__ == "__main__":
    main()
