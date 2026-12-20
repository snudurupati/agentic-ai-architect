#!/usr/bin/env python3
"""Render a hi-fidelity Season 2 mind map PNG. Coaching artifact, not a plan deliverable."""
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor
W = 1560
MARGIN = 56
RAIL_L = 92   # reserved left rail width
RAIL_R = 92   # reserved right rail width
CARD_X0 = MARGIN + RAIL_L
CARD_X1 = W - MARGIN - RAIL_R
GAP = 46

BG = "#F5F7FB"
INK = "#101828"
MUTED = "#475467"
CARD_BG = "#FFFFFF"
CARD_EDGE = "#E3E7EF"
NAVY = "#16213E"

FONT_CANDIDATES = {
    "bold": ["/System/Library/Fonts/Supplemental/Arial Bold.ttf",
             "/System/Library/Fonts/Supplemental/Helvetica Bold.ttf",
             "/Library/Fonts/Arial Bold.ttf"],
    "reg": ["/System/Library/Fonts/Supplemental/Arial.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
            "/Library/Fonts/Arial.ttf"],
    "mono": ["/System/Library/Fonts/Menlo.ttc",
             "/System/Library/Fonts/Monaco.ttf"],
}

def font(kind, size):
    for p in FONT_CANDIDATES[kind]:
        try:
            return ImageFont.truetype(p, size * S)
        except OSError:
            continue
    return ImageFont.load_default()

F = {
    "title": font("bold", 42),
    "quote": font("reg", 21),
    "goalt": font("bold", 24),
    "goalb": font("reg", 17),
    "wk": font("bold", 27),
    "dates": font("reg", 16),
    "chip": font("bold", 15),
    "bullet": font("reg", 16),
    "badge": font("bold", 23),
    "repo": font("mono", 14),
    "rail": font("bold", 15),
    "barh": font("bold", 22),
    "barb": font("reg", 16),
}

_meas = ImageDraw.Draw(Image.new("RGB", (10, 10)))
def tl(text, f): return _meas.textlength(text, font=f) / S

def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tl(t, f) <= maxw:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w_
    if cur: lines.append(cur)
    return lines

WEEKS = [
    dict(no="W1", title="Measure First", dates="Dec 15-20", color="#2563EB",
         prop="adds: measured quality",
         bullets=[
             "Golden set: 25 contract-validation cases (pass, fail, PII, adversarial) + success-criteria table: your metric + threshold per task class",
             "Harness: deterministic scoring for verdicts; local Gemma 4 12B QAT judge (non-Qwen) for free text, calibrated on 20 hand-labeled cases",
             "CI regression gate fails PRs below thresholds; nightly evals run locally (launchd), results committed",
             "OTel/Phoenix traces from day one, in every later video; baseline: Qwen FP4 on Spark vs ONE cloud model",
         ],
         repo="season2/01-infra-evals/"),
    dict(no="W2", title="Retrieval, Measured", dates="Dec 21-27", color="#0D9488",
         prop="adds: evidence-backed answers",
         bullets=[
             "3-config ablation on frozen hashed corpus: naive vector vs hybrid (BM25+vector) vs hybrid+rerank",
             "Databricks AI Search Delta Sync vs local hybrid on the SAME 25 queries",
             "Customer-readable EVAL_REPORT.md: recall@5/10, nDCG@10, p95, failure post-mortems",
         ],
         repo="season2/02-retrieval-evals/"),
    dict(no="W3", title="Reliability + State", dates="Dec 28 - Jan 3", color="#D97706",
         prop="adds: survives failure",
         bullets=[
             "Checkpointer + crash-resume (kill mid-run, resume to same state); human-in-the-loop approval node",
             "Failure injection: tool timeout, malformed JSON, empty retrieval, refusal -> graceful degradation",
             "Trajectory checks (right tool, right args) wired into the CI replay gate",
             "INCIDENT_001.md mined from W1 traces: timeline, root cause, fix, regression test",
         ],
         repo="season2/03-reliability-mcp/"),
    dict(no="W4", title="Governance", dates="Jan 4-10", color="#7C3AED",
         prop="adds: auditable + least privilege",
         bullets=[
             "Unity Catalog grants + who-reads-what audit; local gateway with structured audit log + rate limit",
             "Governed MCP surface: per-tool scopes; read-only client calling a write tool is denied + logged",
             "Guardrails as CI gates (injection/PII filters, output validators); 1-page threat model; Lakebase holds state",
         ],
         repo="season2/04-governance/"),
    dict(no="W5", title="Economics + Router", dates="Jan 11-17", color="#16A34A",
         prop="adds: priced + routed",
         bullets=[
             "Bench all tiers: Spark (concurrency 1/4/8), Mac small models, cloud baseline: tok/s, TTFT, cost/1k",
             "Supervisor + sub-agents with typed (Pydantic) handoffs = the tier router; trajectory checks assert tier choice",
             "TCO sheet for the hypothetical customer (pilot / department / enterprise, labeled assumptions)",
         ],
         repo="season2/05-economics/"),
    dict(no="W6", title="Pre-Sales Capstone", dates="Jan 18-24", color="#E11D48",
         prop="adds: sellable",
         bullets=[
             "Discovery doc + architecture-review deck (10-12 slides, every number cites its repo path)",
             "Customer-readable agent eval report; thin TS UI demo; Q&A dry run with objections",
             "Landing README, headline metrics table, tag v1.0",
         ],
         repo="season2/06-presales/"),
]

CARD_W = CARD_X1 - CARD_X0
BULLET_W = CARD_W - 96

def tint(hexcol, f):
    r, g, b = int(hexcol[1:3], 16), int(hexcol[3:5], 16), int(hexcol[5:7], 16)
    return tuple(int(c + (255 - c) * f) for c in (r, g, b))

def card_height(wk):
    h = 28  # top pad
    h += 34  # title line
    h += 12  # gap
    h += 30  # chip
    h += 12
    for b in wk["bullets"]:
        h += len(wrap(b, F["bullet"], BULLET_W)) * 23 + 5
    h += 12
    h += 20  # repo line
    h += 22  # bottom pad
    return h

heights = [card_height(w) for w in WEEKS]
HEAD_H = 330
BAR_H = 150
total_h = HEAD_H + sum(heights) + GAP * (len(WEEKS) - 1) + BAR_H + 40

img = Image.new("RGB", (W * S, total_h * S), BG)
d = ImageDraw.Draw(img)

def rect(xy, fill=None, outline=None, width=1, radius=0):
    d.rounded_rectangle([c * S for c in xy], radius=radius * S, fill=fill, outline=outline, width=width * S)

def text(xy, s, f, fill, anchor=None):
    d.text((xy[0] * S, xy[1] * S), s, font=f, fill=fill, anchor=anchor)

# ---------- header ----------
text((MARGIN, 34), "SEASON 2  |  SIX WEEKS, ONE AGENT", F["title"], INK)
text((MARGIN, 96), 'Spine:  "The agent that worked on my laptop: six weeks making it survive an enterprise."   Agent = Season 1 Data Contract Validator.',
     F["quote"], MUTED)
rect((MARGIN, 138, W - MARGIN, 138 + 168), fill="#EEF2FF", outline="#C7D2FE", width=2, radius=14)
text((MARGIN + 26, 158), "OVERRIDING GOAL  (the one above all six weekly goals)", F["goalt"], "#3730A3")
goal = ("Prove you are a \"data architect who ships and measures agents\": turn one Season 1 agent into a public portfolio that answers the "
        "top JD gaps from the 92-JD research (evals 68%, agents 72%, customer-facing 92%, production proof 95%). Each week: 1 video + 1 LinkedIn post "
        "+ 1 interview story. Hiring argument: not \"I built an agent\" but \"I can prove how it behaves, fails, is governed, and what it costs.\"")
gy = 194
for line in wrap(goal, F["goalb"], W - 2 * MARGIN - 52):
    text((MARGIN + 26, gy), line, F["goalb"], INK)
    gy += 23

# ---------- rails ----------
cards_top = HEAD_H
cards_bottom = HEAD_H + sum(heights) + GAP * (len(WEEKS) - 1)

def vbus(x, y0, y1, color, label, dash=10, gap=8):
    y = y0
    while y < y1:
        d.line([(x * S, y * S), (x * S, min(y + dash, y1) * S)], fill=color, width=3 * S)
        y += dash + gap
    # rotated label
    lab = Image.new("RGBA", (int(tl(label, F["rail"]) * S) + 12 * S, 26 * S), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lab)
    ld.text((6 * S, 13 * S), label, font=F["rail"], fill=color, anchor="lm")
    lab = lab.rotate(90, expand=True)
    img.paste(lab, (int((x - 13) * S - lab.width // 2), int((cards_top + 6) * S)), lab)

vbus(MARGIN + 40, cards_top + 10, cards_bottom - 10, "#2563EB",
     "FROM W1, REUSED BY ALL:  harness | thresholds | traces | archived results")
vbus(W - MARGIN - 40, cards_top + 10, cards_bottom - 10, "#64748B",
     "EVERY WEEK:  1 video + 1 LinkedIn post + 1 interview story")

# ---------- week cards ----------
y = HEAD_H
for i, (wk, h) in enumerate(zip(WEEKS, heights)):
    x0, x1, y0, y1 = CARD_X0, CARD_X1, y, y + h
    rect((x0, y0, x1, y1), fill=CARD_BG, outline=CARD_EDGE, width=2, radius=16)
    rect((x0, y0, x0 + 10, y1), fill=wk["color"], radius=5)
    # badge
    bx, by = x0 + 40, y0 + 26
    d.ellipse([(bx - 22) * S, (by - 22) * S, (bx + 22) * S, (by + 22) * S], fill=wk["color"])
    text((bx, by), wk["no"], F["badge"], "#FFFFFF", anchor="mm")
    text((bx + 38, y0 + 24), wk["title"], F["wk"], INK)
    tw = tl(wk["title"], F["wk"])
    text((bx + 38 + tw + 18, y0 + 30), wk["dates"], F["dates"], MUTED)
    # property chip
    chx = bx + 38
    cw = tl(wk["prop"], F["chip"]) + 28
    rect((chx, y0 + 66, chx + cw, y0 + 66 + 30), fill=tint(wk["color"], 0.87), radius=15)
    text((chx + 14, y0 + 66 + 15), wk["prop"], F["chip"], wk["color"], anchor="lm")
    # bullets
    byy = y0 + 112
    for b in wk["bullets"]:
        d.ellipse([(x0 + 36) * S, (byy + 6) * S, (x0 + 44) * S, (byy + 14) * S], fill=wk["color"])
        for ln in wrap(b, F["bullet"], BULLET_W):
            text((x0 + 56, byy), ln, F["bullet"], "#344054")
            byy += 23
        byy += 5
    text((x1 - 26, y1 - 34), wk["repo"], F["repo"], "#98A2B3", anchor="rm")
    # arrow to next
    if i < len(WEEKS) - 1:
        ax = (x0 + x1) // 2
        ay0, ay1 = y1 + 6, y1 + GAP - 6
        d.line([(ax * S, ay0 * S), (ax * S, (ay1 - 10) * S)], fill="#94A3B8", width=3 * S)
        d.polygon([((ax - 8) * S, (ay1 - 12) * S), ((ax + 8) * S, (ay1 - 12) * S), (ax * S, ay1 * S)], fill="#94A3B8")
    y += h + GAP

# ---------- bottom bar ----------
rect((MARGIN, total_h - BAR_H - 16, W - MARGIN, total_h - 16), fill=NAVY, radius=16)
text((MARGIN + 26, total_h - BAR_H + 4), "THE ONE RULE THAT MAKES THIS A PORTFOLIO, NOT A DEMO", F["barh"], "#FFFFFF")
rule = ("No number in a video, post, README, or story without an archived run + command behind it in season2/*/results/. "
        "Judge is a model too: show its calibration. Label hypotheticals. End every video with limitations.")
ry = total_h - BAR_H + 44
for line in wrap(rule, F["barb"], W - 2 * MARGIN - 52):
    text((MARGIN + 26, ry), line, F["barb"], "#C7D2FE")
    ry += 23

img = img.resize((W, total_h), Image.LANCZOS)
out = "/Users/snudurupati/Vaults/Buddhi/Projects/Applied AI/SEASON2-MINDMAP-INTERNAL.png"
img.save(out, "PNG")
print(out, img.size)
