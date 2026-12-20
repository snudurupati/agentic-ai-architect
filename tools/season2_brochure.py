#!/usr/bin/env python3
"""External-facing Season 2 brochure. Publishable: no internal research references,
product documentation language, infographic style. Script lives in repo, output published from repo."""
from PIL import Image, ImageDraw, ImageFont

S = 2
W, H = 1800, 1230
INK, MUTED, FAINT = "#0F172A", "#475467", "#94A3B8"
NAVY = "#101828"
BG = "#FDFDFE"

FC = {
    "bold": ["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/Library/Fonts/Arial Bold.ttf"],
    "reg": ["/System/Library/Fonts/Supplemental/Arial.ttf", "/Library/Fonts/Arial.ttf"],
}
def font(kind, size):
    for p in FC[kind]:
        try:
            return ImageFont.truetype(p, size * S)
        except OSError:
            continue
    return ImageFont.load_default()

F = dict(
    kicker=font("bold", 14), title=font("bold", 44), sub=font("bold", 23),
    chip=font("bold", 17), sec=font("bold", 24), secsub=font("reg", 15),
    wkno=font("bold", 26), wdate=font("reg", 13), wtitle=font("bold", 20),
    wdesc=font("reg", 15.5), prop=font("bold", 13.5),
    bt=font("bold", 18), bb=font("reg", 14.5), foot=font("bold", 15),
)

_meas = ImageDraw.Draw(Image.new("RGB", (10, 10)))
def tl(t, f): return _meas.textlength(t, font=f) / S
def wrap(text, f, maxw):
    out, cur = [], ""
    for w_ in text.split():
        t = (cur + " " + w_).strip()
        if tl(t, f) <= maxw: cur = t
        else:
            if cur: out.append(cur)
            cur = w_
    if cur: out.append(cur)
    return out

def tint(hexcol, f):
    r, g, b = int(hexcol[1:3], 16), int(hexcol[3:5], 16), int(hexcol[5:7], 16)
    return tuple(int(c + (255 - c) * f) for c in (r, g, b))

WEEKS = [
    dict(no="W1", title="Measure First",        dates="Dec 15-20",    color="#2563EB", icon="gauge",
         desc="A 25-case benchmark and automated scoring before any tuning.", prop="measured quality"),
    dict(no="W2", title="Grounded Answers",     dates="Dec 21-27",    color="#0D9488", icon="lens",
         desc="Retrieval tested head-to-head on identical questions.", prop="retrieval evidence"),
    dict(no="W3", title="Built to Fail Well",   dates="Dec 28-Jan 3", color="#D97706", icon="pulse",
         desc="Crash recovery, approval gates, tested failure modes.", prop="reliability"),
    dict(no="W4", title="Governed by Design",   dates="Jan 4-10",     color="#7C3AED", icon="lock",
         desc="Least privilege, audit trails, guardrails enforced in CI.", prop="governance"),
    dict(no="W5", title="Priced and Routed",    dates="Jan 11-17",    color="#16A34A", icon="coins",
         desc="Three compute tiers measured, then routed per task.", prop="economics"),
    dict(no="W6", title="Customer Ready",       dates="Jan 18-24",    color="#E11D48", icon="board",
         desc="Review deck, eval report, and a live demo.", prop="packaging"),
]

img = Image.new("RGB", (W * S, H * S), BG)
d = ImageDraw.Draw(img)
def rect(xy, fill=None, outline=None, width=1, radius=0):
    d.rounded_rectangle([c * S for c in xy], radius=radius * S, fill=fill, outline=outline, width=width * S)
def text(xy, s, f, fill, anchor=None):
    d.text((xy[0] * S, xy[1] * S), s, font=f, fill=fill, anchor=anchor)

# ---------- hero ----------
rect((-10, -10, W + 10, 240), fill=NAVY, radius=0)
text((74, 46), "ENTERPRISE-READY AI AGENT  ·  REFERENCE BUILD  ·  DEC 2026 - JAN 2027", F["kicker"], "#7D93BF")
text((74, 76), "Data Contract Validator.", F["title"], "#FFFFFF")
text((74, 148), "A production AI agent engineered to enterprise requirements.", F["sub"], "#A5B4FC")
text((74, 188), "Measured quality, grounded retrieval, recovery under failure, governed access, per-request economics.", F["secsub"], "#8FA3C8")
# constraints chip (right)
cl = 'Built to the constraints of a'
cr = 'US regulated financial-services'
cr2 = 'customer (hypothetical).'
cw = max(tl(cl, F["chip"]), tl(cr, F["chip"]), tl(cr2, F["chip"])) + 44
rect((W - 74 - cw, 56, W - 74, 154), fill="#1B2A4A", outline="#31456E", width=2, radius=12)
text((W - 74 - cw / 2, 78), cl, F["chip"], "#E2E8F0", anchor="mm")
text((W - 74 - cw / 2, 102), cr, F["chip"], "#E2E8F0", anchor="mm")
text((W - 74 - cw / 2, 126), cr2, F["chip"], "#E2E8F0", anchor="mm")
text((W - 74, 166), "NVIDIA DGX SPARK · APPLE SILICON · DATABRICKS SERVERLESS", F["kicker"], "#7D93BF", anchor="rm")

# ---------- section label ----------
text((74, 276), "THE DEPLOYMENT-READINESS PATH", F["sec"], INK)
text((74, 312), "Each phase adds one enterprise property to the same agent. Nothing is rebuilt; every step is measured, versioned, and published with its code and runs.", F["secsub"], MUTED)

# ---------- staircase ----------
BW, GAP = 252, 28
X0 = 74
BH = 330
BASE = 990
RISE = 42

def icon(kind, cx, cy, color):
    lw = 4
    if kind == "gauge":
        d.arc([(cx - 17) * S, (cy - 8) * S, (cx + 17) * S, (cy + 26) * S], 180, 360, fill="#FFFFFF", width=lw * S)
        d.line([(cx) * S, (cy + 9) * S, (cx + 12) * S, (cy - 8) * S], fill="#FFFFFF", width=lw * S)
        d.ellipse([(cx - 3) * S, (cy + 6) * S, (cx + 3) * S, (cy + 12) * S], fill="#FFFFFF")
    elif kind == "lens":
        d.ellipse([(cx - 15) * S, (cy - 15) * S, (cx + 7) * S, (cy + 7) * S], outline="#FFFFFF", width=lw * S)
        d.line([(cx + 5) * S, (cy + 5) * S, (cx + 16) * S, (cy + 16) * S], fill="#FFFFFF", width=(lw + 1) * S)
    elif kind == "pulse":
        pts = [(cx - 18, cy), (cx - 8, cy), (cx - 3, cy - 11), (cx + 4, cy + 11), (cx + 9, cy), (cx + 18, cy)]
        d.line([(p[0] * S, p[1] * S) for p in pts], fill="#FFFFFF", width=lw * S, joint="curve")
    elif kind == "lock":
        d.arc([(cx - 10) * S, (cy - 18) * S, (cx + 10) * S, (cy + 2) * S], 180, 360, fill="#FFFFFF", width=lw * S)
        d.rounded_rectangle([(cx - 15) * S, (cy - 4) * S, (cx + 15) * S, (cy + 16) * S], radius=4 * S, fill="#FFFFFF")
        d.ellipse([(cx - 2.5) * S, (cy + 2) * S, (cx + 2.5) * S, (cy + 7) * S], fill=color)
    elif kind == "coins":
        for dy in (-12, 0, 12):
            d.ellipse([(cx - 15) * S, (cy + dy - 6) * S, (cx + 15) * S, (cy + dy + 6) * S], outline="#FFFFFF", width=lw * S)
    elif kind == "board":
        d.rounded_rectangle([(cx - 17) * S, (cy - 15) * S, (cx + 17) * S, (cy + 8) * S], radius=3 * S, outline="#FFFFFF", width=lw * S)
        d.line([(cx - 8) * S, (cy + 8) * S, (cx - 12) * S, (cy + 16) * S], fill="#FFFFFF", width=lw * S)
        d.line([(cx + 8) * S, (cy + 8) * S, (cx + 12) * S, (cy + 16) * S], fill="#FFFFFF", width=lw * S)
        for bx, bh in ((-9, 6), (-1, 12), (7, 9)):
            d.rectangle([(cx + bx - 2) * S, (cy + 4 - bh) * S, (cx + bx + 2) * S, (cy + 4) * S], fill="#FFFFFF")

centers = []
for i, wk in enumerate(WEEKS):
    x0 = X0 + i * (BW + GAP)
    bottom = BASE - i * RISE
    top = bottom - BH
    centers.append((x0 + BW / 2, top + 70, wk["color"]))
    # shadow + card
    d.ellipse([(x0 + 20) * S, (bottom + 6) * S, (x0 + BW - 20) * S, (bottom + 18) * S], fill="#D9DFE9")
    rect((x0, top, x0 + BW, bottom), fill="#FFFFFF", outline="#E3E7EF", width=2, radius=16)
    # header band
    d.rounded_rectangle([(x0) * S, (top) * S, (x0 + BW) * S, (top + 70) * S], radius=16 * S, fill=wk["color"])
    d.rectangle([(x0) * S, (top + 54) * S, (x0 + BW) * S, (top + 70) * S], fill=wk["color"])
    text((x0 + 18, top + 35), wk["no"], F["wkno"], "#FFFFFF", anchor="lm")
    text((x0 + BW - 18, top + 37), wk["dates"], F["wdate"], tint(wk["color"], 0.72), anchor="rm")
    # icon circle overlapping band
    cy = top + 70
    d.ellipse([(x0 + BW / 2 - 36) * S, (cy - 36) * S, (x0 + BW / 2 + 36) * S, (cy + 36) * S],
              fill=wk["color"], outline="#FFFFFF", width=3 * S)
    icon(wk["icon"], x0 + BW / 2, cy, wk["color"])
    # title, desc
    text((x0 + BW / 2, top + 128), wk["title"], F["wtitle"], INK, anchor="mm")
    dy = top + 152
    for ln in wrap(wk["desc"], F["wdesc"], BW - 44):
        text((x0 + BW / 2, dy), ln, F["wdesc"], MUTED, anchor="mm")
        dy += 22
    # divider + property chip
    d.line([(x0 + 24) * S, (top + 236) * S, (x0 + BW - 24) * S, (top + 236) * S], fill="#EDF0F5", width=2 * S)
    pw = tl(wk["prop"], F["prop"]) + 26
    rect(((x0 + BW / 2 - pw / 2), top + 254, (x0 + BW / 2 + pw / 2), top + 254 + 28), fill=tint(wk["color"], 0.88), radius=14)
    text((x0 + BW / 2, top + 254 + 14), wk["prop"], F["prop"], wk["color"], anchor="mm")
    # chevron between blocks
    if i < len(WEEKS) - 1:
        ax = x0 + BW + GAP / 2
        ay = (top + bottom) / 2 - 30
        d.line([(ax - 7) * S, (ay - 8) * S, (ax + 5) * S, ay * S], fill=FAINT, width=3 * S)
        d.line([(ax + 5) * S, ay * S, (ax - 7) * S, (ay + 8) * S], fill=FAINT, width=3 * S)

# ---------- badges ----------
BADGES = [
    ("check", "Reproducible by design", "Public evaluation runs, with the commands and logs behind every number."),
    ("chip", "Local-first AI stack", "NVIDIA DGX Spark and Apple silicon, with a single cloud baseline for comparison."),
    ("bank", "Enterprise design target", "Built for a US regulated financial-services customer (hypothetical)."),
]
BW2, GAP2 = 520, 40
BX0 = (W - (BW2 * 3 + GAP2 * 2)) / 2
BY = 1030
def badge_icon(kind, cx, cy):
    lw = 3
    if kind == "check":
        d.ellipse([(cx - 16) * S, (cy - 16) * S, (cx + 16) * S, (cy + 16) * S], outline=NAVY, width=lw * S)
        d.line([(cx - 8) * S, cy * S, (cx - 2) * S, (cy + 7) * S], fill=NAVY, width=(lw + 1) * S)
        d.line([(cx - 2) * S, (cy + 7) * S, (cx + 9) * S, (cy - 8) * S], fill=NAVY, width=(lw + 1) * S)
    elif kind == "chip":
        d.rounded_rectangle([(cx - 13) * S, (cy - 13) * S, (cx + 13) * S, (cy + 13) * S], radius=3 * S, outline=NAVY, width=lw * S)
        for s in (-8, -2, 4, 10):
            d.line([(cx - 19) * S, (cy + s) * S, (cx - 13) * S, (cy + s) * S], fill=NAVY, width=2 * S)
            d.line([(cx + 13) * S, (cy + s) * S, (cx + 19) * S, (cy + s) * S], fill=NAVY, width=2 * S)
    elif kind == "bank":
        d.polygon([((cx - 18) * S, (cy - 6) * S), (cx * S, (cy - 17) * S), ((cx + 18) * S, (cy - 6) * S)], fill=NAVY)
        for px in (-13, -4, 5, 14):
            d.rectangle([(cx + px - 2) * S, (cy - 4) * S, (cx + px + 2) * S, (cy + 10) * S], fill=NAVY)
        d.rectangle([(cx - 17) * S, (cy + 12) * S, (cx + 17) * S, (cy + 16) * S], fill=NAVY)

for i, (ic, t, b) in enumerate(BADGES):
    x0 = BX0 + i * (BW2 + GAP2)
    rect((x0, BY, x0 + BW2, BY + 118), fill="#F4F6FA", outline="#E3E7EF", width=2, radius=14)
    d.ellipse([(x0 + 18) * S, (BY + 42) * S, (x0 + 74) * S, (BY + 98) * S], fill="#FFFFFF", outline="#D5DBE7", width=2 * S)
    badge_icon(ic, x0 + 46, BY + 70)
    text((x0 + 90, BY + 26), t, F["bt"], INK)
    yy = BY + 54
    for ln in wrap(b, F["bb"], BW2 - 110):
        text((x0 + 90, yy), ln, F["bb"], MUTED)
        yy += 20

# ---------- footer ----------
rect((-10, H - 60, W + 10, H + 10), fill=NAVY, radius=0)
text((74, H - 30), "Every published number is an archived run with its command, in season2/*/results/.", F["foot"], "#A5B4FC", anchor="lm")
text((W - 74, H - 30), "github.com/snudurupati/agentic-ai-architect", F["foot"], "#8FA3C8", anchor="rm")

img = img.resize((W, H), Image.LANCZOS)
out = "/Users/snudurupati/Projects/agentic-ai-architect/season2/SEASON2-BROCHURE.png"
import os
os.makedirs(os.path.dirname(out), exist_ok=True)
img.save(out, "PNG")
print(out, img.size)
