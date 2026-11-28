#!/usr/bin/env python3
"""Draw 'The World in One Day' — Saturday 28 November 2026 front page.

A code-drawn newspaper front page (1024x1024) summing up the day's world
news. Every story was checked against reporting dated to 28 Nov 2026; items
from other days are listed only in the Date Check box, never as the day's news.
Deterministic: same input, same PNG bytes.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 32, 48)
RED = (178, 39, 30)
NAVY = (22, 50, 79)
GOLD = (184, 138, 44)
GREY = (90, 92, 96)
LIGHT = (233, 227, 210)
WHITE = (255, 255, 255)
DARKRED = (140, 28, 22)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, width, draw):
    """Greedy word wrap to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(d, x, y, lines, fnt, fill, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def tag(d, x, y, label, fill):
    """Small verification tag, e.g. CONFIRMED. Returns width used."""
    f = font(SANS_B, 11)
    w = int(d.textlength(label, font=f)) + 10
    d.rectangle([x, y, x + w, y + 16], fill=fill)
    d.text((x + 5, y + 2), label, font=f, fill=WHITE)
    return w


def kicker_bar(d, x, y, w, num, text):
    """Red numbered kicker strip above a story."""
    d.rectangle([x, y, x + w, y + 22], fill=RED)
    f = font(SANS_B, 13)
    d.text((x + 6, y + 3), f"{num:02d}", font=f, fill=WHITE)
    d.text((x + 34, y + 3), text.upper(), font=f, fill=WHITE)


def hero_illustration(d, x, y, w, h, kind):
    """Flat vector-style scene for a hero card."""
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    if kind == "kunar":
        # night sky, school building, explosion burst
        d.rectangle([x, y, x + w, y + h], fill=(24, 34, 58))
        for sx, sy in [(x + 30, y + 18), (x + 90, y + 10), (x + 200, y + 22), (x + 260, y + 12)]:
            d.ellipse([sx, sy, sx + 3, sy + 3], fill=WHITE)
        # school: walls, roof, windows, flag
        d.polygon([(x + 60, y + 42), (x + 150, y + 42), (x + 210, y + 72), (x + 60, y + 72)], fill=(214, 196, 160))
        d.rectangle([x + 70, y + 72, x + 200, y + h - 6], fill=(233, 222, 196))
        for wx in (86, 118, 150, 178):
            d.rectangle([wx, y + 80, wx + 16, y + 92], fill=(60, 70, 60))
        d.rectangle([x + 128, y + 82, x + 146, y + h - 6], fill=(90, 60, 40))
        d.rectangle([x + 232, y + 28, x + 234, y + 60], fill=INK)
        d.polygon([(x + 234, y + 28), (x + 252, y + 34), (x + 234, y + 40)], fill=RED)
        # explosion burst
        cx, cy = x + 268, y + 48
        for ang in range(0, 360, 30):
            import math
            r1, r2 = 12, 30
            a = math.radians(ang)
            d.line([cx + r1 * math.cos(a), cy + r1 * math.sin(a),
                    cx + r2 * math.cos(a), cy + r2 * math.sin(a)],
                   fill=(255, 170, 40), width=5)
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(255, 200, 60))
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 240, 180))
    elif kind == "drones":
        # night skyline, drones with red crosses, dashed flight path
        d.rectangle([x, y, x + w, y + h], fill=(16, 24, 44))
        for sx, sy in [(x + 20, y + 14), (x + 70, y + 26), (x + 150, y + 10), (x + 240, y + 20), (x + 300, y + 12)]:
            d.ellipse([sx, sy, sx + 3, sy + 3], fill=WHITE)
        base = y + h - 6
        for bx, bw, bh in [(0, 46, 52), (48, 34, 78), (84, 52, 44), (138, 30, 66),
                           (170, 48, 38), (220, 36, 72), (258, 44, 50), (304, 26, 60)]:
            d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(8, 12, 24))
            for wy in range(base - bh + 8, base - 8, 12):
                d.rectangle([x + bx + 6, wy, x + bx + 12, wy + 5], fill=(255, 210, 90))
        # drones: small quadcopters
        for dx, dy in [(x + 60, y + 26), (x + 150, y + 40), (x + 250, y + 22), (x + 205, y + 58)]:
            d.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=(220, 225, 235))
            d.line([dx - 10, dy - 6, dx + 10, dy - 6], fill=(220, 225, 235), width=2)
            d.line([dx - 10, dy + 6, dx + 10, dy + 6], fill=(220, 225, 235), width=2)
        # red X marks on two drones
        for dx, dy in [(x + 150, y + 40), (x + 205, y + 58)]:
            d.line([dx - 8, dy - 8, dx + 8, dy + 8], fill=RED, width=3)
            d.line([dx - 8, dy + 8, dx + 8, dy - 8], fill=RED, width=3)
        # dashed flight path
        for i in range(0, 14):
            px = x + 18 + i * 22
            py = y + 78 - i * 3
            d.line([px, py, px + 12, py - 2], fill=(255, 210, 90), width=2)
    elif kind == "victoria":
        # parliament house, ballot box, seat arc
        d.rectangle([x, y, x + w, y + h], fill=(233, 222, 196))
        d.rectangle([x, y + h - 34, x + w, y + h], fill=(120, 140, 110))
        # columns
        for cx in range(x + 24, x + 190, 34):
            d.rectangle([cx, y + 42, cx + 12, y + h - 34], fill=WHITE)
        d.rectangle([x + 14, y + 34, x + 200, y + 44], fill=WHITE)
        d.polygon([(x + 14, y + 34), (x + 107, y + 8), (x + 200, y + 34)], fill=(214, 196, 160))
        d.ellipse([x + 100, y + 14, x + 114, y + 28], fill=GOLD)
        # ballot box with tick
        d.rectangle([x + 228, y + 58, x + 300, y + 92], fill=NAVY)
        d.rectangle([x + 244, y + 50, x + 284, y + 60], fill=WHITE)
        d.line([x + 242, y + 78, x + 256, y + 88, x + 286, y + 66], fill=(120, 220, 130), width=4)
        # seat share bars: coalition 54, Labor 46
        d.rectangle([x + 228, y + 6, x + 228 + 40, y + 14], fill=RED)
        d.rectangle([x + 228 + 40, y + 6, x + 300, y + 14], fill=(90, 110, 140))
        d.rectangle([x + 228, y + 18, x + 228 + 33, y + 26], fill=RED)
        d.rectangle([x + 228 + 33, y + 18, x + 300, y + 26], fill=(90, 110, 140))
        d.text((x + 230, y + 28), "SEATS", font=font(SANS_B, 9), fill=INK)


def mini_icon(d, x, y, w, h, kind):
    """Small flat icon band for a secondary story card."""
    d.rectangle([x, y, x + w, y + h], fill=LIGHT)
    cx, cy = x + w // 2, y + h // 2
    if kind == "ballot":  # Taiwan vote
        d.rectangle([cx - 26, cy - 8, cx + 26, cy + 16], fill=NAVY)
        d.rectangle([cx - 16, cy - 18, cx + 16, cy - 8], fill=WHITE)
        d.line([cx - 12, cy + 2, cx - 2, cy + 10, cx + 16, cy - 8], fill=(120, 220, 130), width=4)
        d.rectangle([cx + 34, cy - 16, cx + 44, cy + 16], fill=RED)
        d.rectangle([cx - 44, cy - 16, cx - 34, cy + 16], fill=(90, 140, 90))
    elif kind == "missile":  # Saudi intercept
        d.rectangle([x, y, x + w, y + h], fill=(24, 34, 58))
        d.line([x + 14, y + h - 10, cx + 10, cy - 6], fill=(255, 210, 90), width=3)
        d.polygon([(cx + 10, cy - 14), (cx + 26, cy), (cx + 10, cy + 14)], fill=WHITE)
        for ang in range(0, 360, 45):
            import math
            a = math.radians(ang)
            d.line([cx + 34 + 6 * math.cos(a), cy + 6 * math.sin(a),
                    cx + 34 + 14 * math.cos(a), cy + 14 * math.sin(a)],
                   fill=(255, 170, 40), width=3)
    elif kind == "house":  # Myanmar wedding strike
        d.rectangle([x, y, x + w, y + h], fill=(40, 30, 44))
        d.polygon([(cx - 30, cy - 2), (cx, cy - 22), (cx + 30, cy - 2)], fill=(214, 196, 160))
        d.rectangle([cx - 26, cy - 2, cx + 26, cy + 18], fill=(233, 222, 196))
        d.rectangle([cx - 4, cy + 4, cx + 4, cy + 18], fill=(90, 60, 40))
        for ang in range(0, 360, 40):
            import math
            a = math.radians(ang)
            d.line([cx + 38 + 5 * math.cos(a), cy - 16 + 5 * math.sin(a),
                    cx + 38 + 12 * math.cos(a), cy - 16 + 12 * math.sin(a)],
                   fill=(255, 170, 40), width=3)
    elif kind == "gavel":  # Falklands tribunal
        d.rectangle([cx - 30, cy - 12, cx + 10, cy - 2], fill=(120, 80, 40))
        d.line([cx + 2, cy - 7, cx + 26, cy + 14], fill=(120, 80, 40), width=5)
        d.rectangle([cx - 34, cy + 12, cx + 34, cy + 18], fill=(90, 60, 40))
    elif kind == "spain":  # Spain votes Sunday
        d.rectangle([cx - 30, cy - 16, cx + 30, cy - 4], fill=RED)
        d.rectangle([cx - 30, cy - 4, cx + 30, cy + 8], fill=(255, 220, 80))
        d.rectangle([cx - 30, cy + 8, cx + 30, cy + 18], fill=RED)
        d.rectangle([cx + 38, cy - 14, cx + 52, cy + 16], fill=NAVY)
        d.text((cx + 41, cy - 10), "29", font=font(SANS_B, 14), fill=WHITE)
    elif kind == "rotate":  # Netanyahu rotation offer
        import math
        d.arc([cx - 26, cy - 18, cx + 26, cy + 18], 200, 340, fill=NAVY, width=5)
        d.arc([cx - 26, cy - 18, cx + 26, cy + 18], 20, 160, fill=RED, width=5)
        d.polygon([(cx + 22, cy - 22), (cx + 30, cy - 10), (cx + 14, cy - 12)], fill=NAVY)
        d.polygon([(cx - 22, cy + 22), (cx - 30, cy + 10), (cx - 14, cy + 12)], fill=RED)
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=GOLD)
    elif kind == "quake":  # LA quake
        d.rectangle([x, y, x + w, y + h], fill=(24, 34, 58))
        pts = []
        import math
        for i in range(41):
            px = x + 8 + i * (w - 16) // 40
            py = cy + int(14 * math.sin(i * 0.9) * (1 if i % 7 else 2.2))
            pts.append((px, py))
        d.line(pts, fill=(255, 90, 70), width=3)
        d.text((x + 8, y + 4), "M5.0", font=font(SANS_B, 13), fill=WHITE)
    elif kind == "budget":  # Germany budget
        bars = [14, 22, 30, 38]
        for i, bh in enumerate(bars):
            bx = cx - 36 + i * 20
            d.rectangle([bx, cy + 18 - bh, bx + 12, cy + 18], fill=NAVY if i < 3 else RED)
        d.line([cx - 40, cy + 18, cx + 44, cy + 18], fill=INK, width=2)
        d.text((x + 6, y + 3), "€556bn", font=font(SANS_B, 13), fill=INK)


def draw_map(d, x, y, w, h, pins):
    """Simplified world map with numbered pins. pins: {num: (fx, fy)} in 0..1."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 232))
    # rough continent blobs (fractions of the map box)
    def poly(pts, fill):
        d.polygon([(x + fx * w, y + fy * h) for fx, fy in pts], fill=fill)
    land = (196, 186, 158)
    poly([(0.03, 0.28), (0.07, 0.12), (0.16, 0.08), (0.24, 0.14), (0.26, 0.26),
          (0.20, 0.34), (0.14, 0.44), (0.10, 0.38), (0.05, 0.36)], land)  # N America
    poly([(0.20, 0.52), (0.25, 0.48), (0.29, 0.56), (0.27, 0.72), (0.23, 0.82),
          (0.20, 0.70), (0.19, 0.58)], land)  # S America
    poly([(0.44, 0.18), (0.48, 0.10), (0.53, 0.12), (0.54, 0.22), (0.50, 0.28),
          (0.45, 0.26)], land)  # Europe
    poly([(0.46, 0.32), (0.52, 0.30), (0.56, 0.38), (0.54, 0.52), (0.50, 0.62),
          (0.47, 0.50), (0.45, 0.40)], land)  # Africa
    poly([(0.56, 0.10), (0.66, 0.06), (0.80, 0.08), (0.90, 0.16), (0.88, 0.28),
          (0.80, 0.34), (0.72, 0.30), (0.66, 0.36), (0.60, 0.30), (0.56, 0.20)], land)  # Asia
    poly([(0.80, 0.62), (0.86, 0.58), (0.90, 0.64), (0.87, 0.72), (0.81, 0.70)], land)  # Australia
    for num, (fx, fy) in pins.items():
        px, py = x + fx * w, y + fy * h
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=WHITE, width=2)
        f = font(SANS_B, 11)
        tw = d.textlength(str(num), font=f)
        d.text((px - tw / 2, py - 6), str(num), font=f, fill=WHITE)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 8], fill=INK)

    # ---------- Masthead ----------
    d.text((24, 16), "THE WORLD IN ONE DAY", font=font(SANS_B, 15), fill=RED)
    d.text((W - 24 - d.textlength("No. 332 · SATURDAY EDITION", font=font(SANS_B, 13)), 19),
           "No. 332 · SATURDAY EDITION", font=font(SANS_B, 13), fill=GREY)
    title = "Saturday 28 November 2026"
    tf = font(SERIF, 58)
    d.text(((W - d.textlength(title, font=tf)) / 2, 36), title, font=tf, fill=INK)
    sub = "23 STORIES  ·  6 CONTINENTS  ·  EVERY ITEM DATED TO THE DAY"
    sf = font(SANS_B, 14)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 104), sub, font=sf, fill=GREY)
    d.line([24, 126, W - 24, 126], fill=INK, width=2)

    # ---------- Stat strip ----------
    stats = [
        ("10", "killed at a Kunar school"),
        ("1,246", "drones Moscow says downed"),
        ("18–3", "court vote, Falklands oil halt"),
        ("12 yrs", "Labor rule ends in Victoria"),
    ]
    col_w = (W - 48) / 4
    y = 136
    for i, (num, label) in enumerate(stats):
        x = 24 + i * col_w
        nf = font(SERIF, 34)
        d.text((x + 6, y), num, font=nf, fill=RED)
        lf = font(SANS, 13)
        d.text((x + 6, y + 40), label, font=lf, fill=INK)
        if i:
            d.line([x, y + 4, x, y + 54], fill=(190, 182, 160), width=1)
    d.line([24, 200, W - 24, 200], fill=INK, width=2)

    # ---------- Heroes ----------
    heroes = [
        ("kunar", "01", "KUNAR, AFGHANISTAN", "Blast at Afghan school kills 10, wounds 110",
         "Explosion at a mining explosives depot beside a school in Asadabad; most of the dead were pupils.",
         "AP · Reuters", "REPORTED"),
        ("drones", "02", "KYIV · MOSCOW", "Moscow says 1,246 Ukrainian drones downed overnight",
         "Over 400 headed for Moscow, Russia says; Ukraine reports nine killed, seven of them in Nizhyn.",
         "Reuters", "CLAIM"),
        ("victoria", "03", "VICTORIA, AUSTRALIA", "Coalition sweeps Victoria, ending 12 years of Labor",
         "Jess Wilson, 36, to become premier as the Liberal–National Coalition wins a majority.",
         "ABC Australia", "CONFIRMED"),
    ]
    hx, hy, hw, hh = 24, 212, 314, 224
    for i, (kind, num, place, head, body, src, verdict) in enumerate(heroes):
        x = hx + i * (hw + 14)
        hero_illustration(d, x, hy, hw, 96, kind)
        kicker_bar(d, x, hy + 96, hw, int(num), place)
        hf = font(SERIF, 23)
        lines = wrap(head, hf, hw - 8, d)
        yy = draw_text_block(d, x + 2, hy + 122, lines[:2], hf, INK, leading=24)
        bf = font(SANS, 13)
        blines = wrap(body, bf, hw - 8, d)
        yy = draw_text_block(d, x + 2, yy + 3, blines[:2], bf, INK, leading=15)
        d.text((x + 2, hy + hh - 16), src, font=font(SANS, 11), fill=GREY)
        tag(d, x + hw - 78, hy + hh - 18, verdict, RED if verdict == "CLAIM" else NAVY)
    d.line([24, 448, W - 24, 448], fill=INK, width=1)

    # ---------- Secondary cards: 4 x 2 ----------
    cards = [
        ("ballot", "04", "Taiwan votes: KMT holds Taipei, DPP wins 10 of 22",
         "Ruling party doubles haul; nuclear vote held", "Focus Taiwan", "REPORTED"),
        ("missile", "05", "Saudi air defences intercept missile aimed at Riyadh",
         "Houthi missile destroyed; third in 72 hours", "Saudi coalition", "OFFICIAL"),
        ("house", "06", "Airstrike on Myanmar wedding venue kills about 20",
         "Children among the dead, witnesses say", "Witnesses", "REPORTED"),
        ("gavel", "07", "UN sea court rejects Argentina's Falklands oil halt bid",
         "18–3 ruling; Sea Lion drilling proceeds", "Reuters", "CONFIRMED"),
        ("spain", "08", "Spain votes Sunday in snap election as right leads polls",
         "PP leads Sánchez; Vox third in polls", "AP", "REPORTED"),
        ("rotate", "09", "Netanyahu offers rotating premiership to Eisenkot",
         "Rival may serve first; 24 hours to prove it", "Israeli media", "REPORTED"),
        ("quake", "10", "M5.0 quake strikes off Los Angeles; no major damage",
         "Felt across LA; no major damage reported", "USGS", "OFFICIAL"),
        ("budget", "11", "Germany passes record €556bn budget for 2027",
         "Bundestag 317–260; €210.4bn new borrowing", "Reuters", "CONFIRMED"),
    ]
    cw, chh = 236, 117
    cy0 = 458
    for i, (kind, num, head, body, src, verdict) in enumerate(cards):
        r, c = divmod(i, 4)
        x = 24 + c * (cw + 12)
        y = cy0 + r * (chh + 10)
        d.rectangle([x, y, x + cw, y + chh], outline=(190, 182, 160), width=1)
        mini_icon(d, x, y, cw, 30, kind)
        d.text((x + 5, y + 34), num, font=font(SANS_B, 12), fill=RED)
        hf = font(SANS_B, 13)
        lines = wrap(head, hf, cw - 10, d)
        yy = draw_text_block(d, x + 5, y + 50, lines[:2], hf, INK, leading=14)
        bf = font(SANS, 10)
        blines = wrap(body, bf, cw - 10, d)
        draw_text_block(d, x + 5, yy + 2, blines[:1], bf, INK, leading=12)
        d.text((x + 5, y + chh - 14), src, font=font(SANS, 10), fill=GREY)
        tag(d, x + cw - 72, y + chh - 16, verdict, RED if verdict == "CLAIM" else NAVY)
    d.line([24, 702, W - 24, 702], fill=INK, width=1)

    # ---------- Map + date check ----------
    my = 712
    d.text((24, my), "WHERE IT HAPPENED", font=font(SANS_B, 13), fill=INK)
    draw_map(d, 24, my + 20, 540, 128, {
        1: (0.68, 0.30), 2: (0.58, 0.10), 3: (0.88, 0.70), 4: (0.86, 0.32),
        5: (0.62, 0.33), 6: (0.78, 0.36), 7: (0.45, 0.11), 8: (0.42, 0.24),
        9: (0.57, 0.27), 10: (0.06, 0.32), 11: (0.53, 0.17),
    })
    dx = 584
    d.rectangle([dx, my, W - 24, my + 148], outline=RED, width=2)
    d.text((dx + 10, my + 8), "DATE CHECK · LEFT OUT, WRONG DAY", font=font(SANS_B, 13), fill=RED)
    wrong = [
        ("Gaza MSF clinic strike, 2 staff killed", "FRI 27 NOV"),
        ("US disables ship Pacific Archer", "FRI 27 NOV"),
        ("Indonesia M7.7 quake", "FRI 27 NOV"),
        ("Spain's snap election itself", "SUN 29 NOV"),
    ]
    yy = my + 32
    for text, when in wrong:
        d.text((dx + 10, yy), "·  " + text, font=font(SANS, 13), fill=INK)
        wf = font(SANS_B, 12)
        d.text((W - 24 - d.textlength(when, font=wf) - 10, yy), when, font=wf, fill=RED)
        yy += 24
    d.text((dx + 10, yy + 2), "These happened on other days — not in this paper.",
           font=font(SANS, 11), fill=GREY)

    # ---------- Also on Saturday ----------
    ay = 868
    d.line([24, ay, W - 24, ay], fill=INK, width=1)
    d.text((24, ay + 8), "ALSO ON SATURDAY", font=font(SANS_B, 13), fill=RED)
    also = [
        ("KE", "Cult leader Mackenzie guilty over 123 Shakahola deaths"),
        ("PE", "Air Force helicopter crash in VRAEM kills eight"),
        ("DZ", "Algerians vote in local and provincial polls"),
        ("GR", "1,200+ migrants reach Crete; two found dead"),
        ("AL", "Tirana protests: police fire tear gas at Rama rally"),
        ("KR", "GS breaks ground on $22.4bn AI data centre in Donghae"),
        ("GB", "Brentford stun Manchester United 4–0 at home"),
        ("GB", "Wales thrash Japan 40–10 to close Nations Championship"),
        ("ES", "Spain beat Britain to reach the Davis Cup final"),
        ("QA", "Russell takes Qatar Grand Prix pole for Mercedes"),
        ("JP", "Ilia Malinin wins the NHK Trophy in Tokyo"),
        ("US", "Macy's parade marches after a storm delay in New York"),
    ]
    yy = ay + 30
    for i, (code, text) in enumerate(also):
        r, c = divmod(i, 3)
        col = 24 + c * 330
        y2 = yy + r * 17
        d.text((col, y2), code, font=font(SANS_B, 11), fill=RED)
        d.text((col + 28, y2), text, font=font(SANS, 10), fill=INK)
    d.line([24, 968, W - 24, 968], fill=INK, width=1)

    # ---------- Footer ----------
    fy = 976
    d.rectangle([24, fy, 118, fy + 14], fill=NAVY)
    d.text((29, fy + 1), "CONFIRMED", font=font(SANS_B, 10), fill=WHITE)
    d.rectangle([124, fy, 196, fy + 14], outline=NAVY, width=1)
    d.text((129, fy + 1), "OFFICIAL", font=font(SANS_B, 10), fill=NAVY)
    d.rectangle([202, fy, 274, fy + 14], outline=GREY, width=1)
    d.text((207, fy + 1), "REPORTED", font=font(SANS_B, 10), fill=GREY)
    d.rectangle([280, fy, 330, fy + 14], fill=RED)
    d.text((285, fy + 1), "CLAIM", font=font(SANS_B, 10), fill=WHITE)
    d.text((344, fy + 1), "two or more outlets · stated by the source · one outlet · unverified claim",
           font=font(SANS, 10), fill=GREY)
    d.text((24, 1004), "Sources: AP, Reuters, BBC, AFP, ABC Australia, Focus Taiwan, USGS, Saudi coalition. Pictures are drawings, not photos.",
           font=font(SANS, 10), fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
