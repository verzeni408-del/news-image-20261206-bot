# The Sunday Chronicle — news-image-20261206
# Draws one 1024x1024 newspaper front page summarising Sunday 6 December 2026.
# Rendered at 2x (2048) then downscaled with LANCZOS. Deterministic: no RNG,
# no timestamps inside the image; only fixed content.
import os
from PIL import Image, ImageDraw, ImageFont

S = 2  # render scale
W, H = 1024 * S, 1024 * S
M = 24 * S  # margin

PAPER = (247, 242, 231)
INK = (26, 26, 26)
GRAY = (96, 90, 80)
RED = (158, 28, 28)
BLUE = (31, 58, 95)
LIGHT = (232, 226, 210)
SKY = (205, 220, 228)
LAND = (216, 205, 176)
SEA = (198, 214, 222)

FDIR = "/usr/share/fonts/truetype/dejavu/"

def font(name, size1x, bold=False):
    path = FDIR + name
    return ImageFont.truetype(path, int(size1x * S))

SERIF = "DejaVuSerif.ttf"
SERIFB = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANSB = "DejaVuSans-Bold.ttf"

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text_block(draw, x, y, lines, fnt, fill=INK, leading=None):
    lh = leading or int(fnt.size * 1.28)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y

def rule(draw, x, y, w, weight=2):
    draw.line([(x, y), (x + w, y)], fill=INK, width=weight * S)

# ---------------------------------------------------------------- data
LEADS = [
    dict(kicker="FORT HOOD, TEXAS  •  CONFIRMED",
         head="Firing squad executes Fort Hood gunman",
         body=("Nidal Hasan, who killed 13 soldiers in 2009, was shot dead at "
               "1:17 p.m. CST — the first U.S. military firing-squad "
               "execution since WWII."),
         src="AP · Army Times", art="hood"),
    dict(kicker="FUJIAN, CHINA  •  CONFIRMED",
         head="26 die in tunnel fire as truck burns",
         body=("A semi-trailer's tyres caught fire in the Jikeng Tunnel late Friday; "
               "thick smoke trapped a bus behind it. 22 died at the scene, "
               "4 more in hospital."),
         src="Xinhua · CCTV", art="tunnel"),
    dict(kicker="REKO DIQ, PAKISTAN  •  CONFIRMED",
         head="8 hostages executed at copper mine",
         body=("Baloch gunmen seized ~30 workers at the Barrick mine on 4 Dec. "
               "All 7 attackers were killed; the 8 dead include "
               "1 Australian, 2 South Africans."),
         src="AP · Reuters", art="mine"),
]

FEATURES = [
    ("jet", "Saudi jets strike Houthis after Riyadh threat",
     "Coalition hits Houthi sites after a missile aimed at Riyadh is intercepted.", "Reuters", "REPORTED"),
    ("jet", "U.S. F-16 down in the Gulf; pilot rescued",
     "Jet crashes near the Strait of Hormuz; the pilot is picked up off Oman.", "AP", "CONFIRMED"),
    ("rocket", "Iran claims a second F-16 downed",
     "Tehran says it shot down another U.S. jet. No U.S. confirmation.", "Tehran", "CLAIMED"),
    ("burst", "Blast at secret Russian nuclear site kills 5",
     "Explosion reported at a covert facility; details remain scarce.", "CNN", "REPORTED"),
    ("shield", "600,000+ Russian troops dead, says MI6 chief",
     "Britain's spy chief puts Russia's Ukraine death toll past 600,000.", "BBC", "REPORTED"),
    ("gavel", "Bolton jailed 6 months, fined $2.25m",
     "Ex-Trump adviser John Bolton is sentenced in a classified-records case.", "AP", "CONFIRMED"),
    ("podium", "Waltz named White House spokesman",
     "Mike Waltz takes the podium from 1 January.", "White House", "REPORTED"),
    ("chart", "U.S. sheds 6,000 jobs; rate 4.0%",
     "November payrolls fall; unemployment ticks up to 4.0%.", "BLS", "REPORTED"),
    ("sat", "China tests satellite missile shield",
     "Reuters reports a space-based interceptor test.", "Reuters", "REPORTED"),
    ("leaf", "Leaflet plane over Havana draws protest",
     "Small aircraft drops leaflets over Cuba; Havana calls it an airspace violation.", "AP", "REPORTED"),
]

ALSO = [
    ("Migrant boat sinks off Tunisia; at least 23 dead, incl. 4 children", "AFP"),
    ("Russian strike on Kyiv, Fri night: 2 dead, 11+ hurt", "Reuters"),
    ("Gaza hospitals run out of fuel", "AP"),
    ("Nvidia delays 10-Q; material weakness in controls", "SEC filing"),
    ("Nvidia's Huang: \u201cI don't recall\u201d 250+ times in testimony", "Reuters"),
    ("Bitcoin under $41,000 — halved in a month on AI-encryption fears", "CoinDesk"),
    ("Spain votes: PP first, majority with Vox", "El Pa\u00eds"),
    ("S\u00e1nchez quits as Socialist leader", "El Pa\u00eds"),
    ("Kim Jong Un meets Xi in Beijing", "KCNA · Xinhua"),
    ("Lagarde elected World Economic Forum chair", "WEF"),
    ("Chelsea beat Liverpool 3\u20130", "Premier League"),
    ("Protest delays Man Utd match 95 minutes", "BBC Sport"),
    ("WWF: 940 new species found in East Africa, 2015\u20132025", "WWF"),
    ("Estonia closes land border with Russia", "ERR"),
    ("Epstein Files Transparency Act II passes Senate unanimously; House 419\u20134", "AP"),
    ("Hezbollah launches political movement", "Al Jazeera"),
    ("Trump renames California forest for John Wayne", "AP"),
    ("El Ni\u00f1o rains in Ecuador kill 34", "AFP"),
    ("Malang schoolboy dies; bullying in schools in focus", "Kompas"),
    ("Greek tax website knocked offline by cyberattack", "Kathimerini"),
    ("Google, Mozilla drop P-256 crypto standard after NSA advice", "Reuters"),
    ("Democrats seek leverage on Iran war funds as shutdown looms; money runs out 11 Dec", "AP"),
]

NUMBERS = [
    ("13", "killed at Fort Hood, 2009"),
    ("26", "dead in Fujian tunnel fire"),
    ("8", "hostages executed, Reko Diq"),
    ("600,000+", "Russian troops dead — MI6"),
    ("6,000", "U.S. jobs lost in Nov"),
    ("$41,000", "Bitcoin, under"),
]

REGIONS = [("AMERICAS", 11), ("EUROPE", 9), ("ASIA-PACIFIC", 5),
           ("MIDEAST", 5), ("WORLD", 3), ("AFRICA", 2)]

TIMELINE = [
    ("4 DEC", "BLF raid on Reko Diq mine, Pakistan"),
    ("5 DEC 13:17 CST", "Hasan executed at Fort Hood, Texas"),
    ("5 DEC 23:50", "Fujian tunnel fire begins, China"),
    ("5 DEC", "F-16 lost near Strait of Hormuz"),
    ("6 DEC 00:00 UTC", "Wires close; this Sunday edition"),
]

PINS = [  # (lon, lat, label, lead number or None)
    (-97.8, 31.1, "Fort Hood", 1), (119.6, 27.3, "Fujian", 2),
    (62.0, 28.9, "Reko Diq", 3), (46.7, 24.6, "Riyadh", None),
    (56.5, 26.5, "Hormuz", None), (30.5, 50.4, "Kyiv", None),
    (10.0, 34.0, "Tunisia", None), (34.5, 31.5, "Gaza", None),
    (-82.4, 23.1, "Havana", None), (-3.7, 40.4, "Spain", None),
    (-78.5, -0.2, "Ecuador", None), (112.6, -7.9, "Malang", None),
    (25.0, 58.6, "Estonia", None),
]

CONTINENTS = {
    "NA": [(-168,66),(-140,70),(-120,72),(-95,80),(-80,73),(-60,60),(-55,47),(-70,42),(-75,35),(-80,26),(-90,21),(-97,16),(-105,20),(-115,30),(-125,40),(-125,49),(-140,60),(-165,60)],
    "SA": [(-80,10),(-60,8),(-50,0),(-35,-8),(-40,-22),(-48,-28),(-58,-35),(-65,-41),(-70,-52),(-73,-37),(-80,-18),(-80,-5)],
    "EU": [(-10,36),(-9,43),(-2,48),(0,51),(5,53),(8,57),(10,59),(18,56),(21,55),(24,60),(30,70),(40,68),(45,68),(40,60),(35,55),(30,50),(28,45),(23,40),(19,42),(12,44),(8,44),(3,43),(-2,37)],
    "AF": [(-17,15),(-10,30),(0,36),(10,37),(20,32),(32,31),(35,28),(40,15),(43,11),(48,11),(51,10),(44,-1),(40,-10),(35,-18),(32,-26),(28,-33),(20,-35),(17,-29),(14,-17),(12,-6),(9,4),(-8,5),(-13,8),(-17,12)],
    "AS": [(40,68),(60,70),(80,73),(100,77),(120,73),(140,72),(160,70),(178,66),(170,60),(162,56),(158,52),(142,50),(140,40),(135,35),(130,33),(127,35),(122,38),(120,32),(110,20),(108,10),(105,8),(100,8),(97,16),(92,21),(88,22),(80,15),(77,8),(75,12),(70,20),(66,25),(62,25),(58,26),(55,26),(52,28),(50,30),(48,30),(44,29),(40,35),(36,36),(35,42),(40,45),(45,50),(50,55),(55,60),(60,65)],
    "OC": [(113,-22),(114,-30),(115,-35),(124,-33),(132,-32),(137,-35),(140,-38),(147,-39),(150,-37),(153,-32),(153,-27),(146,-19),(142,-11),(136,-12),(132,-11),(126,-14),(122,-17),(118,-20)],
}

# ---------------------------------------------------------------- icons
def icon(draw, kind, x, y, s):
    """s = box size in px (already scaled). Simple editorial pictogram."""
    cx, cy = x + s // 2, y + s // 2
    draw.rectangle([x, y, x + s, y + s], fill=BLUE, outline=INK, width=max(1, S))
    c = (247, 242, 231)
    if kind == "jet":
        draw.polygon([(cx - 9 * S, cy + 5 * S), (cx + 10 * S, cy - 2 * S),
                      (cx + 4 * S, cy + 2 * S), (cx - 4 * S, cy + 8 * S)], fill=c)
        draw.polygon([(cx - 2 * S, cy - 6 * S), (cx + 2 * S, cy - 6 * S),
                      (cx + 8 * S, cy + 2 * S), (cx - 6 * S, cy + 2 * S)], fill=c)
    elif kind == "rocket":
        draw.polygon([(cx, cy - 10 * S), (cx + 4 * S, cy + 2 * S),
                      (cx, cy + 6 * S), (cx - 4 * S, cy + 2 * S)], fill=c)
        draw.ellipse([cx - 7 * S, cy + 6 * S, cx + 7 * S, cy + 11 * S], fill=(230, 120, 60))
    elif kind == "burst":
        for a in range(8):
            import math
            ang = a * math.pi / 4
            x2 = cx + int(10 * S * math.cos(ang)); y2 = cy + int(10 * S * math.sin(ang))
            draw.line([(cx, cy), (x2, y2)], fill=c, width=2 * S)
        draw.ellipse([cx - 4 * S, cy - 4 * S, cx + 4 * S, cy + 4 * S], fill=c)
    elif kind == "shield":
        draw.polygon([(cx, cy - 9 * S), (cx + 8 * S, cy - 5 * S), (cx + 8 * S, cy + 2 * S),
                      (cx, cy + 10 * S), (cx - 8 * S, cy + 2 * S), (cx - 8 * S, cy - 5 * S)], fill=c)
    elif kind == "gavel":
        draw.rectangle([cx - 9 * S, cy - 7 * S, cx + 9 * S, cy - 2 * S], fill=c)
        draw.line([(cx, cy - 2 * S), (cx + 6 * S, cy + 9 * S)], fill=c, width=3 * S)
    elif kind == "podium":
        draw.rectangle([cx - 8 * S, cy - 2 * S, cx - 2 * S, cy + 9 * S], fill=c)
        draw.rectangle([cx - 1 * S, cy - 7 * S, cx + 5 * S, cy + 9 * S], fill=c)
        draw.rectangle([cx + 6 * S, cy + 2 * S, cx + 10 * S, cy + 9 * S], fill=c)
    elif kind == "chart":
        for i, h in enumerate((5, 9, 7, 12)):
            draw.rectangle([cx - 9 * S + i * 5 * S, cy + 9 * S - h * S,
                            cx - 6 * S + i * 5 * S, cy + 9 * S], fill=c)
    elif kind == "sat":
        draw.rectangle([cx - 3 * S, cy - 3 * S, cx + 3 * S, cy + 3 * S], fill=c)
        draw.rectangle([cx - 10 * S, cy - 2 * S, cx - 4 * S, cy + 2 * S], fill=c)
        draw.rectangle([cx + 4 * S, cy - 2 * S, cx + 10 * S, cy + 2 * S], fill=c)
        draw.line([(cx + 3 * S, cy + 3 * S), (cx + 8 * S, cy + 9 * S)], fill=c, width=2 * S)
    elif kind == "leaf":
        draw.polygon([(cx - 10 * S, cy), (cx + 10 * S, cy - 4 * S), (cx + 4 * S, cy + 3 * S)], fill=c)
        draw.rectangle([cx - 6 * S, cy + 5 * S, cx - 1 * S, cy + 9 * S], fill=c)
        draw.rectangle([cx + 2 * S, cy + 6 * S, cx + 7 * S, cy + 10 * S], fill=c)

# ---------------------------------------------------------------- lead art
def art_hood(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.ellipse([x + w - 70 * S, y + 8 * S, x + w - 30 * S, y + 48 * S], fill=(240, 220, 140))
    # ground
    draw.rectangle([x, y + h - 34 * S, x + w, y + h], fill=(90, 82, 70))
    # flag pole + US flag
    px = x + 14 * S
    draw.line([(px, y + 10 * S), (px, y + h - 34 * S)], fill=INK, width=3 * S)
    fw, fh = 74 * S, 40 * S
    for i in range(7):
        draw.rectangle([px, y + 10 * S + i * (fh // 7), px + fw, y + 10 * S + (i + 1) * (fh // 7)],
                       fill=RED if i % 2 == 0 else PAPER)
    draw.rectangle([px, y + 10 * S, px + 30 * S, y + 10 * S + fh // 2], fill=BLUE)
    draw.ellipse([px + 12 * S, y + 16 * S, px + 18 * S, y + 22 * S], fill=PAPER)
    # firing squad: 4 riflemen silhouettes
    base = y + h - 34 * S
    for i in range(4):
        sx = x + w - (150 - i * 34) * S
        draw.ellipse([sx, base - 46 * S, sx + 12 * S, base - 34 * S], fill=INK)
        draw.rectangle([sx + 1 * S, base - 34 * S, sx + 11 * S, base], fill=INK)
        draw.line([(sx + 10 * S, base - 30 * S), (sx + 26 * S, base - 44 * S)], fill=INK, width=3 * S)
    # lone star, Texas
    cx, cy, r = x + w - 30 * S, y + h - 62 * S, 14 * S
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=RED)

def art_tunnel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(60, 58, 55))
    # tunnel arch
    draw.pieslice([x + 10 * S, y + 8 * S, x + w - 10 * S, y + h + 60 * S], 180, 360, fill=(28, 26, 24))
    draw.rectangle([x + 10 * S, y + h // 2, x + w - 10 * S, y + h], fill=(28, 26, 24))
    # fire glow
    cx = x + w // 2
    draw.ellipse([cx - 60 * S, y + h - 95 * S, cx + 60 * S, y + h - 15 * S], fill=(230, 110, 30))
    draw.ellipse([cx - 38 * S, y + h - 80 * S, cx + 38 * S, y + h - 25 * S], fill=(245, 180, 60))
    # truck
    ty = y + h - 62 * S
    draw.rectangle([cx - 46 * S, ty, cx + 10 * S, ty + 34 * S], fill=(150, 40, 30))
    draw.rectangle([cx + 10 * S, ty + 8 * S, cx + 34 * S, ty + 34 * S], fill=(120, 30, 25))
    draw.ellipse([cx - 36 * S, ty + 34 * S, cx - 26 * S, ty + 44 * S], fill=INK)
    draw.ellipse([cx + 18 * S, ty + 34 * S, cx + 28 * S, ty + 44 * S], fill=INK)
    # bus behind
    bx = x + 16 * S
    draw.rectangle([bx, ty + 4 * S, bx + 56 * S, ty + 38 * S], fill=(200, 170, 60))
    for i in range(4):
        draw.rectangle([bx + 6 * S + i * 13 * S, ty + 10 * S, bx + 15 * S + i * 13 * S, ty + 22 * S], fill=SKY)
    # smoke
    for sx, sy, sr in [(cx - 70 * S, y + 26 * S, 16 * S), (cx - 30 * S, y + 14 * S, 20 * S),
                       (cx + 20 * S, y + 22 * S, 15 * S), (cx + 60 * S, y + 12 * S, 18 * S)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(180, 178, 172))
    # road line
    draw.line([(x, y + h - 6 * S), (x + w, y + h - 6 * S)], fill=(200, 190, 160), width=2 * S)

def art_mine(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(235, 220, 190))
    # mountains
    draw.polygon([(x, y + h - 60 * S), (x + 90 * S, y + 20 * S), (x + 180 * S, y + h - 60 * S)], fill=(170, 130, 90))
    draw.polygon([(x + 150 * S, y + h - 60 * S), (x + 260 * S, y + 34 * S), (x + w, y + h - 60 * S)], fill=(150, 110, 75))
    # open pit terraces
    py = y + h - 60 * S
    for i in range(4):
        yy = py + i * 13 * S
        draw.rectangle([x + 20 * S + i * 8 * S, yy, x + w - 20 * S - i * 8 * S, yy + 13 * S],
                       fill=(120 + i * 12, 90 + i * 10, 60 + i * 8))
    # dump truck
    tx, ty = x + w - 120 * S, py - 26 * S
    draw.rectangle([tx, ty, tx + 60 * S, ty + 16 * S], fill=(200, 140, 40))
    draw.rectangle([tx + 60 * S, ty + 6 * S, tx + 80 * S, ty + 16 * S], fill=(170, 110, 30))
    draw.ellipse([tx + 8 * S, ty + 16 * S, tx + 20 * S, ty + 26 * S], fill=INK)
    draw.ellipse([tx + 40 * S, ty + 16 * S, tx + 52 * S, ty + 26 * S], fill=INK)
    # warning triangle
    cx, cy = x + 44 * S, y + h - 96 * S
    draw.polygon([(cx, cy - 22 * S), (cx + 22 * S, cy + 16 * S), (cx - 22 * S, cy + 16 * S)],
                 fill=RED, outline=INK)
    draw.text((cx - 3 * S, cy - 8 * S), "!", font=font(SANSB, 16), fill=PAPER)

# ---------------------------------------------------------------- page
def build(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    inner = W - 2 * M

    # ---- masthead
    y = 10 * S
    f_mast = font(SERIFB, 54)
    t = "The Sunday Chronicle"
    tw = d.textlength(t, font=f_mast)
    d.text(((W - tw) / 2, y), t, font=f_mast, fill=INK)
    y += 58 * S
    f_date = font(SANSB, 19)
    t2 = "SUNDAY  6  DECEMBER  2026"
    tw2 = d.textlength(t2, font=f_date)
    d.text(((W - tw2) / 2, y), t2, font=f_date, fill=RED)
    y += 24 * S
    f_sub = font(SANS, 11)
    t3 = "WORLD NEWS IN ONE PAGE  •  35 STORIES  •  WIRES READ TO 00:00 UTC"
    tw3 = d.textlength(t3, font=f_sub)
    d.text(((W - tw3) / 2, y), t3, font=f_sub, fill=GRAY)
    y += 16 * S
    rule(d, M, y, inner, 3)
    y += 6 * S

    # ---- leads
    col_w = (inner - 2 * 10 * S) // 3
    lead_y = y
    art_h = 140 * S
    for i, L in enumerate(LEADS):
        x = M + i * (col_w + 10 * S)
        if i > 0:
            d.line([(x - 5 * S, lead_y), (x - 5 * S, lead_y + 272 * S)], fill=LIGHT, width=2 * S)
        if L["art"] == "hood":
            art_hood(d, x, lead_y, col_w, art_h)
        elif L["art"] == "tunnel":
            art_tunnel(d, x, lead_y, col_w, art_h)
        else:
            art_mine(d, x, lead_y, col_w, art_h)
        d.rectangle([x, lead_y, x + col_w, lead_y + art_h], outline=INK, width=2 * S)
        # number badge
        d.ellipse([x + 4 * S, lead_y + 4 * S, x + 26 * S, lead_y + 26 * S], fill=RED)
        d.text((x + 11 * S, lead_y + 6 * S), str(i + 1), font=font(SANSB, 13), fill=PAPER)
        yy = lead_y + art_h + 6 * S
        f_kick = font(SANSB, 10)
        d.text((x, yy), L["kicker"], font=f_kick, fill=RED)
        yy += 15 * S
        f_head = font(SERIFB, 17)
        lines = wrap(d, L["head"], f_head, col_w)
        yy = text_block(d, x, yy, lines, f_head, leading=int(19 * S))
        yy += 3 * S
        f_body = font(SANS, 12)
        lines = wrap(d, L["body"], f_body, col_w)
        yy = text_block(d, x, yy, lines, f_body, leading=int(15 * S))
        yy += 3 * S
        d.text((x, yy), "Source: " + L["src"], font=font(SANS, 10), fill=GRAY)
    y = lead_y + 268 * S
    rule(d, M, y, inner, 2)
    y += 6 * S

    # ---- number strip
    f_num = font(SERIFB, 24)
    f_numlab = font(SANS, 10)
    cell_w = inner // len(NUMBERS)
    ny = y
    for i, (num, lab) in enumerate(NUMBERS):
        x = M + i * cell_w
        d.text((x + 4 * S, ny), num, font=f_num, fill=RED)
        lw = d.textlength(lab, font=f_numlab)
        d.text((x + 4 * S, ny + 30 * S), lab, font=f_numlab, fill=GRAY)
        if i < len(NUMBERS) - 1:
            d.line([(x + cell_w - 4 * S, ny), (x + cell_w - 4 * S, ny + 42 * S)], fill=LIGHT, width=2 * S)
    y = ny + 44 * S
    rule(d, M, y, inner, 2)
    y += 6 * S

    # ---- region strip
    f_reg = font(SANSB, 11)
    d.text((M, y), "THE WORLD BY REGION — 35 STORIES:", font=f_reg, fill=INK)
    rx = M + d.textlength("THE WORLD BY REGION — 35 STORIES:  ", font=f_reg)
    for name, n in REGIONS:
        chip = f"{name} {n}"
        cw = d.textlength(chip, font=f_reg) + 12 * S
        d.rounded_rectangle([rx, y - 2 * S, rx + cw, y + 14 * S], radius=7 * S, fill=BLUE)
        d.text((rx + 6 * S, y), chip, font=f_reg, fill=PAPER)
        rx += cw + 6 * S
    y += 18 * S
    rule(d, M, y, inner, 2)
    y += 6 * S

    # ---- features: 10 cards, 2 cols x 5 rows
    f_sec = font(SANSB, 12)
    d.text((M, y), "THE DAY IN TEN", font=f_sec, fill=RED)
    y += 17 * S
    f_h = font(SANSB, 13)
    f_b = font(SANS, 11)
    f_tag = font(SANSB, 9)
    rows = 5
    row_h = 35 * S
    card_w = (inner - 10 * S) // 2
    for idx, (kind, head, body, src, status) in enumerate(FEATURES):
        r, c = divmod(idx, 2)
        x = M + c * (card_w + 10 * S)
        yy = y + r * row_h
        icon(d, kind, x, yy, 30 * S)
        tx = x + 36 * S
        twd = card_w - 36 * S
        d.text((tx, yy), head, font=f_h, fill=INK)
        bl = wrap(d, body + "  — " + src, f_b, twd)
        text_block(d, tx, yy + 16 * S, bl[:1], f_b, fill=GRAY, leading=int(13 * S))
        tag = status
        tagw = d.textlength(tag, font=f_tag) + 8 * S
        d.rounded_rectangle([x + card_w - tagw, yy, x + card_w, yy + 12 * S],
                            radius=6 * S,
                            fill=RED if status == "CLAIMED" else (GRAY if status == "REPORTED" else BLUE))
        d.text((x + card_w - tagw + 4 * S, yy + 1 * S), tag, font=f_tag, fill=PAPER)
    y += rows * row_h + 4 * S
    rule(d, M, y, inner, 2)
    y += 6 * S

    # ---- map + timeline
    map_w = 640 * S
    map_h = 118 * S
    d.rectangle([M, y, M + map_w, y + map_h], fill=SEA, outline=INK, width=2 * S)
    mx, my = M, y
    # lon -170..190 -> x ; lat 75..-55 -> y
    def proj(lon, lat):
        px = mx + (lon + 170) / 360.0 * map_w
        py = my + (75 - lat) / 130.0 * map_h
        return px, py
    for pts in CONTINENTS.values():
        d.polygon([proj(lon, lat) for lon, lat in pts], fill=LAND, outline=(120, 110, 90))
    f_map = font(SANSB, 9)
    for lon, lat, lab in [(-100, 52, "N. AMERICA"), (-60, -15, "S. AMERICA"),
                          (10, 54, "EUROPE"), (18, 5, "AFRICA"),
                          (95, 48, "ASIA"), (134, -25, "OCEANIA")]:
        px, py = proj(lon, lat)
        d.text((px, py), lab, font=f_map, fill=(90, 84, 70))
    for lon, lat, lab, num in PINS:
        px, py = proj(lon, lat)
        if num:
            d.ellipse([px - 8 * S, py - 8 * S, px + 8 * S, py + 8 * S], fill=RED, outline=PAPER, width=2 * S)
            d.text((px - 3 * S, py - 6 * S), str(num), font=font(SANSB, 9), fill=PAPER)
            d.text((px + 10 * S, py - 5 * S), lab, font=font(SANSB, 9), fill=INK)
        else:
            d.ellipse([px - 3 * S, py - 3 * S, px + 3 * S, py + 3 * S], fill=INK)
    d.text((M + 6 * S, y + 4 * S), "WHERE IT HAPPENED — 1 FORT HOOD  2 FUJIAN  3 REKO DIQ",
           font=font(SANSB, 9), fill=INK)
    # timeline
    tx = M + map_w + 12 * S
    twd = W - M - tx
    d.text((tx, y), "TIMELINE — 4–6 DEC", font=font(SANSB, 11), fill=RED)
    ty = y + 16 * S
    d.line([(tx + 4 * S, ty), (tx + 4 * S, ty + 100 * S)], fill=GRAY, width=2 * S)
    f_tl = font(SANSB, 10)
    f_tlb = font(SANS, 10)
    for date, ev in TIMELINE:
        d.ellipse([tx, ty, tx + 8 * S, ty + 8 * S], fill=RED)
        one = date + " — " + ev
        while d.textlength(one, font=f_tlb) > twd - 12 * S and " " in one:
            one = one.rsplit(" ", 1)[0]
        d.text((tx + 12 * S, ty - 2 * S), one, font=f_tlb, fill=INK)
        ty += 20 * S
    y += map_h + 6 * S
    rule(d, M, y, inner, 2)
    y += 6 * S

    # ---- ALSO: 22 items, 2 cols x 11 rows
    d.text((M, y), "ALSO TODAY — 22 MORE", font=f_sec, fill=RED)
    y += 16 * S
    f_also = font(SANS, 11)
    f_asrc = font(SANS, 9)
    col2_w = (inner - 10 * S) // 2
    rows2 = 11
    row2_h = 12 * S
    for idx, (txt, src) in enumerate(ALSO):
        r, c = divmod(idx, 2)
        x = M + c * (col2_w + 10 * S)
        yy = y + r * row2_h
        d.text((x, yy), "•", font=f_also, fill=RED)
        # truncate to fit one line, at a word boundary
        avail = col2_w - 10 * S
        s = txt
        while d.textlength(s + " — " + src, font=f_also) > avail and " " in s:
            s = s.rsplit(" ", 1)[0]
        d.text((x + 9 * S, yy), s, font=f_also, fill=INK)
        sw = d.textlength(s, font=f_also)
        d.text((x + 9 * S + sw + 3 * S, yy + 1 * S), "— " + src, font=f_asrc, fill=GRAY)
    y += rows2 * row2_h + 4 * S
    rule(d, M, y, inner, 2)
    y += 5 * S

    # ---- footer
    f_foot = font(SANS, 10)
    f_footb = font(SANSB, 10)
    lines = [
        ("DATE CHECK:  ", "Wires read to 00:00 UTC, Sun 6 Dec 2026. Events of 5 Dec in the Americas = 6 Dec in Asia; all stories dated in text."),
        ("HOW WE CHECKED:  ", "Every number was checked against named wires. Unconfirmed claims are marked CLAIMED, never stated as fact."),
        ("KEY:  ", "CONFIRMED — named source, on the record.  REPORTED — single wire or official statement.  CLAIMED — one side only, unverified."),
    ]
    for b, t in lines:
        bw = d.textlength(b, font=f_footb)
        d.text((M, y), b, font=f_footb, fill=RED)
        wl = wrap(d, t, f_foot, inner - bw)
        text_block(d, M + bw, y, wl, f_foot, fill=GRAY, leading=int(13 * S))
        y += len(wl) * 13 * S + 1 * S
    rule(d, M, H - 16 * S, inner, 1)
    f_src = font(SANS, 9)
    t4 = "Sources: AP · CNN · Reuters · AFP · BBC · Xinhua/CCTV · El País · WEF · SEC filings · Premier League · The Sunday Chronicle, 6 December 2026"
    d.text((M, H - 13 * S), t4, font=f_src, fill=GRAY)

    img2 = img.resize((1024, 1024), Image.LANCZOS)
    img2.save(out_path, "PNG", optimize=True)
    print("saved", out_path, os.path.getsize(out_path), "bytes")

if __name__ == "__main__":
    import sys
    build(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
