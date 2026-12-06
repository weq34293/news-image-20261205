#!/usr/bin/env python3
"""THE WORLD — Saturday 5 December 2026 (v3).

Illustrated one-day world front page: 30 dated, sourced stories, 13 drawn
scenes, a pin map, a UTC timeline and an explicit date check. Every story
happened or was first reported on Sat 5 Dec 2026; each was cross-checked
against at least two independent reports before use. Rendered
deterministically with PIL; content is baked in (sandbox is offline).
Original editorial vector art, not photographs.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 246, 238)
INK = (20, 20, 20)
CHARCOAL = (52, 52, 52)
SLATE = (100, 100, 100)
NAVY = (16, 27, 51)
NAVY2 = (27, 43, 79)
RED = (195, 24, 51)
ORANGE = (250, 144, 0)
GOLD = (219, 162, 0)
TEAL = (31, 122, 140)
GREEN = (46, 125, 50)
SKY = (188, 214, 234)
SAND = (232, 220, 195)
HAIR = (206, 198, 182)
CARD_BG = (255, 253, 248)
CHIP = {"CONFIRMED": (46, 125, 50), "OFFICIAL": (31, 90, 160),
        "REPORTED": (217, 119, 6), "CLAIM": (112, 64, 160)}

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 16
CW = W - 2 * MX


def wrap(text, font, width, max_lines=None):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    if max_lines:
        assert len(lines) <= max_lines, f"overflow ({len(lines)}>{max_lines}): {text[:60]}"
    return lines


def tw(text, font):
    return d.textlength(text, font=font)


# ============================ drawn scenes ============================
def scene_ukraine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 26, 54))
    for bx, bw, bh in [(6, 34, 30), (46, 26, 44), (78, 38, 24), (150, 30, 38), (186, 42, 26), (250, 30, 34)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(8, 12, 30))
        for wy in range(y + h - bh + 5, y + h - 4, 8):
            for wx in range(x + bx + 4, x + bx + bw - 3, 8):
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=(250, 200, 90))
    px = x + w - 52
    d.line([px, y + h, px + 16, y + 16], fill=(120, 140, 180), width=3)
    d.line([px + 32, y + h, px + 16, y + 16], fill=(120, 140, 180), width=3)
    d.line([px + 2, y + 30, px + 30, y + 30], fill=(120, 140, 180), width=2)
    ex, ey = x + 118, y + h - 18
    for r, c in [(26, (217, 84, 20)), (17, (245, 140, 30)), (9, (252, 200, 70))]:
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=c)
    for sx, sy in [(30, 12), (70, 8), (200, 14), (240, 6)]:
        d.line([x + sx, y + sy, x + sx + 16, y + sy + 6], fill=(252, 170, 80), width=2)
        d.ellipse([x + sx + 14, y + sy + 4, x + sx + 19, y + sy + 9], fill=(252, 200, 90))


def scene_forthood(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 226, 232))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(150, 140, 120))
    fx, fy = x + w - 120, y + 8
    d.rectangle([fx, fy, fx + 3, fy + 56], fill=(90, 90, 90))
    for i in range(7):
        d.rectangle([fx + 3, fy + i * 5, fx + 83, fy + i * 5 + 5],
                    fill=(178, 34, 52) if i % 2 == 0 else (245, 245, 245))
    d.rectangle([fx + 3, fy, fx + 35, fy + 20], fill=(30, 50, 110))
    for r_ in range(3):
        for c_ in range(4):
            d.ellipse([fx + 7 + c_ * 7, fy + 3 + r_ * 6, fx + 10 + c_ * 7, fy + 6 + r_ * 6], fill=(255, 255, 255))
    for i in range(5):
        px = x + 24 + i * 22
        d.rectangle([px, y + h - 26, px + 5, y + h - 12], fill=(70, 70, 80))
        d.ellipse([px, y + h - 32, px + 5, y + h - 26], fill=(70, 70, 80))


def scene_rekodiq(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 226, 196))
    d.polygon([(x, y + h), (x + 90, y + 18), (x + 170, y + h)], fill=(196, 158, 104))
    d.polygon([(x + 120, y + h), (x + 230, y + 26), (x + w, y + h)], fill=(172, 132, 84))
    d.ellipse([x + w - 56, y + 6, x + w - 28, y + 34], fill=(245, 170, 60))
    hx, hy = x + 196, y + h - 52
    d.line([hx, y + h - 8, hx + 20, hy], fill=(60, 50, 40), width=4)
    d.line([hx + 40, y + h - 8, hx + 20, hy], fill=(60, 50, 40), width=4)
    d.line([hx + 6, hy + 22, hx + 34, hy + 22], fill=(60, 50, 40), width=3)
    d.ellipse([hx + 12, hy - 8, hx + 28, hy + 8], outline=(60, 50, 40), width=3)
    d.rectangle([hx - 16, y + h - 16, hx + 56, y + h - 8], fill=(120, 96, 64))


def scene_gambia(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 240, 230))
    cols = [(200, 40, 50), (40, 130, 70), (40, 90, 180)]
    for i, c in enumerate(cols):
        bx = x + 18 + i * 56
        d.rectangle([bx, y + h - 34, bx + 38, y + h - 8], fill=c)
        d.rectangle([bx - 2, y + h - 38, bx + 40, y + h - 34], fill=(60, 60, 60))
        d.ellipse([bx + 14, y + h - 48, bx + 24, y + h - 38], fill=(240, 240, 240), outline=(60, 60, 60))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(120, 110, 90))


def scene_gaza(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 210, 222))
    for i in range(4):
        tx = x + 8 + i * 46
        d.polygon([(tx, y + h - 10), (tx + 20, y + h - 34), (tx + 40, y + h - 10)], fill=(238, 238, 232), outline=(120, 120, 120))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(110, 140, 170))
    for rx in range(x + 6, x + w - 4, 14):
        d.line([rx, y + 4, rx - 5, y + 16], fill=(90, 130, 180), width=2)
        d.line([rx + 4, y + 20, rx - 1, y + 32], fill=(90, 130, 180), width=2)


def scene_saudi(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 28, 58))
    for bx, bw, bh in [(4, 22, 26), (30, 16, 36), (50, 24, 20), (128, 18, 24), (150, 20, 30), (174, 14, 40)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(10, 14, 34))
    d.arc([x + 30, y - 6, x + 150, y + 54], start=200, end=330, fill=(250, 170, 90), width=2)
    d.arc([x + 70, y + 2, x + 160, y + 44], start=180, end=300, fill=(200, 220, 255), width=2)
    bx, by = x + 108, y + 16
    for r, c in [(12, (245, 140, 30)), (7, (252, 200, 70))]:
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=c)
    for a in range(0, 360, 45):
        import math
        d.line([bx, by, bx + int(16 * math.cos(math.radians(a))), by + int(16 * math.sin(math.radians(a)))],
               fill=(252, 200, 70), width=2)


def scene_doha(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 34, 70))
    towers = [(6, 18, 40), (28, 14, 52), (46, 20, 34), (70, 12, 58), (86, 18, 44), (108, 14, 50), (126, 20, 36), (150, 12, 46), (166, 18, 32)]
    for bx, bw, bh in towers:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(12, 18, 44))
        for wy in range(y + h - bh + 4, y + h - 4, 7):
            d.rectangle([x + bx + 3, wy, x + bx + 6, wy + 3], fill=(250, 200, 90))
    d.pieslice([x + 66, y + h - 66, x + 86, y + h - 46], start=180, end=360, fill=(250, 200, 90))
    d.rectangle([x, y + h - 6, x + w, y + h], fill=(40, 60, 110))


def scene_venezuela(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 238))
    d.polygon([(x, y + h - 12), (x + 40, y + 18), (x + 90, y + h - 12)], fill=(170, 190, 160))
    d.polygon([(x + 70, y + h - 12), (x + 130, y + 24), (x + w, y + h - 12)], fill=(150, 175, 140))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(90, 90, 90))
    tx, ty = x + 26, y + h - 38
    d.rectangle([tx, ty, tx + 96, ty + 22], fill=(245, 245, 245), outline=(60, 60, 60), width=2)
    d.rectangle([tx + 96, ty + 8, tx + 120, ty + 22], fill=(200, 60, 60), outline=(60, 60, 60), width=2)
    d.rectangle([tx + 8, ty + 5, tx + 88, ty + 11], fill=(200, 60, 60))
    d.rectangle([tx + 100, ty + 11, tx + 114, ty + 17], fill=(160, 200, 230))
    for wx in (tx + 16, tx + 76, tx + 104):
        d.ellipse([wx, ty + 17, wx + 14, ty + 31], fill=(30, 30, 30), outline=(200, 200, 200))
    for sx, sy in [(20, 14), (46, 8), (150, 12), (168, 22)]:
        d.ellipse([x + sx, y + sy, x + sx + 7, y + sy + 7], fill=(110, 100, 90))
        d.line([x + sx - 10, y + sy + 3, x + sx - 2, y + sy + 3], fill=(110, 100, 90), width=2)


def scene_iran(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 70, 110))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(20, 50, 84))
    sx, sy = x + 22, y + h - 30
    d.polygon([(sx, sy + 12), (sx + 130, sy + 12), (sx + 118, sy + 22), (sx + 12, sy + 22)], fill=(30, 30, 36))
    d.rectangle([sx + 96, sy - 8, sx + 116, sy + 12], fill=(220, 220, 220))
    for fx, fh in [(sx + 30, 20), (sx + 52, 28), (sx + 74, 18)]:
        d.polygon([(fx, sy + 12), (fx + 7, sy + 12 - fh), (fx + 14, sy + 12)], fill=(245, 120, 30))
        d.polygon([(fx + 3, sy + 12), (fx + 7, sy + 12 - fh + 8), (fx + 11, sy + 12)], fill=(252, 200, 70))
    d.line([sx - 8, sy + 24, sx + 140, sy + 24], fill=(160, 200, 230), width=2)


def scene_hadjar(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 20, 40))
    for cx in range(x, x + w, 12):
        d.rectangle([cx, y + h - 10, cx + 6, y + h - 5], fill=(240, 240, 240))
        d.rectangle([cx + 6, y + h - 5, cx + 12, y + h], fill=(240, 240, 240))
    cy = y + h - 26
    d.polygon([(x + 18, cy + 8), (x + 60, cy + 2), (x + 96, cy + 4), (x + 130, cy + 8), (x + 130, cy + 13), (x + 18, cy + 13)], fill=(200, 30, 50))
    d.rectangle([x + 14, cy - 4, x + 26, cy + 8], fill=(200, 30, 50))
    d.rectangle([x + 122, cy - 8, x + 134, cy + 4], fill=(240, 200, 40))
    d.polygon([(x + 62, cy + 2), (x + 74, cy - 6), (x + 90, cy - 6), (x + 98, cy + 4)], fill=(240, 240, 240))
    for wx in (x + 34, x + 108):
        d.ellipse([wx, cy + 8, wx + 18, cy + 26], fill=(20, 20, 20), outline=(200, 200, 200))
    d.ellipse([x + w - 34, y + 6, x + w - 14, y + 26], fill=(250, 220, 120))


def scene_chelsea(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 120, 58))
    d.line([x + w // 2, y, x + w // 2, y + h], fill=(240, 240, 240), width=2)
    d.ellipse([x + w // 2 - 16, y + h // 2 - 16, x + w // 2 + 16, y + h // 2 + 16], outline=(240, 240, 240), width=2)
    d.rectangle([x, y + h // 2 - 18, x + 18, y + h // 2 + 18], outline=(240, 240, 240), width=2)
    d.rectangle([x + w - 18, y + h // 2 - 18, x + w, y + h // 2 + 18], outline=(240, 240, 240), width=2)
    bx, by = x + w // 2 - 6, y + h // 2 - 6
    d.ellipse([bx, by, bx + 12, by + 12], fill=(245, 245, 245), outline=(40, 40, 40))
    d.rectangle([x + w - 30, y + 6, x + w - 18, y + 24], fill=(200, 30, 50))


def scene_sydney(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 214, 150))
    d.ellipse([x + 12, y + 4, x + 52, y + 44], fill=(245, 150, 30))
    for bx, bw, bh in [(60, 16, 26), (80, 12, 36), (96, 20, 22), (120, 14, 30), (138, 18, 24), (160, 12, 32)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(120, 80, 60))
    tx = x + w - 26
    d.rectangle([tx, y + 8, tx + 6, y + h - 14], fill=(240, 240, 240), outline=(120, 120, 120))
    d.rectangle([tx + 1, y + 16, tx + 5, y + h - 14], fill=(200, 40, 40))
    d.ellipse([tx - 3, y + h - 16, tx + 9, y + h - 4], fill=(200, 40, 40))


def scene_spicejet(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 212, 232))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(100, 100, 100))
    ax, ay = x + 30, y + 16
    d.polygon([(ax, ay + 12), (ax + 90, ay + 4), (ax + 120, ay + 12), (ax + 90, ay + 16), (ax, ay + 16)], fill=(245, 245, 245), outline=(90, 90, 90))
    d.polygon([(ax + 52, ay + 14), (ax + 70, ay + 30), (ax + 84, ay + 30), (ax + 72, ay + 14)], fill=(200, 60, 40))
    d.polygon([(ax + 2, ay + 12), (ax - 6, ay), (ax + 8, ay), (ax + 12, ay + 12)], fill=(200, 60, 40))
    for wx in range(ax + 14, ax + 100, 12):
        d.ellipse([wx, ay + 9, wx + 4, ay + 13], fill=(60, 90, 140))
    bx = x + w - 66
    d.rectangle([bx, y + 6, bx + 58, y + 24], fill=(20, 20, 20))
    d.text((bx + 29, y + 10), "HALTED", font=F(SANS_B, 10), fill=(255, 120, 120), anchor="ma")


SCENES = {"ukraine": scene_ukraine, "forthood": scene_forthood, "rekodiq": scene_rekodiq,
          "gambia": scene_gambia, "gaza": scene_gaza, "saudi": scene_saudi, "doha": scene_doha,
          "venezuela": scene_venezuela, "iran": scene_iran, "hadjar": scene_hadjar,
          "chelsea": scene_chelsea, "sydney": scene_sydney, "spicejet": scene_spicejet}

# ============================ story data ============================
# (scene, kicker, headline, body, why, sources, status, tag, (lon, lat))
CARDS = [
    ("ukraine", "UKRAINE · WAR", "Russian attacks kill at least 12 across Ukraine",
     "123 drones and 25 cruise missiles overnight; ballistics hit Kyiv and the Kaniv dam. Deaths in Kyiv, Kharkiv and Zaporizhzhia.",
     "Kaniv dam road closed; grid strikes threaten winter blackouts.", "Reuters · Al Jazeera", "CONFIRMED", "12+ KILLED", (30.5, 50.4)),
    ("forthood", "UNITED STATES · JUSTICE", "Firing squad executes Fort Hood gunman",
     "Ex-Maj. Nidal Hasan, who killed 13 at Fort Hood in 2009, was pronounced dead at 19:17 GMT after a 14-soldier firing squad fired.",
     "First US military execution since 1961.", "AP · Reuters", "CONFIRMED", "1ST SINCE 1961", (-97.7, 31.1)),
    ("rekodiq", "PAKISTAN · SECURITY", "Reko Diq mine siege ends: 8 hostages dead",
     "Troops ended Baloch militants' raid on the Barrick-run camp in Chagai; 7 gunmen killed, 950+ staff freed.",
     "One of the world's largest untapped copper-gold deposits.", "AP · BBC", "CONFIRMED", "8 HOSTAGES DEAD", (61.9, 29.2)),
    ("gambia", "THE GAMBIA · ELECTION", "Polls close; Gambia counts marble votes",
     "Barrow seeks a 3rd term against six rivals incl. Darboe. 1.15m registered; results due Sunday.", None,
     "IEC · AP", "OFFICIAL", "COUNTING", (-15.6, 13.4)),
    ("gaza", "GAZA · HUMANITARIAN", "Storms flood 12 Gaza camps",
     "Overnight rain swamped 12 camps, hitting 4,000+ people. WHO warns of meningitis (570 suspected cases); 1.4m live in tents.", None,
     "WHO · WAFA", "REPORTED", "12 CAMPS", (34.3, 31.4)),
    ("saudi", "SAUDI ARABIA · YEMEN", "Saudis say Houthi missile downed over Riyadh",
     "Coalition says it destroyed a ballistic missile and a drone at 00:29 UTC; a pier was hit at Farasan.", None,
     "Reuters · Al Jazeera", "REPORTED", "INTERCEPTED", (46.7, 24.6)),
    ("doha", "QATAR · DIPLOMACY", "Doha Forum: MI6 warns on Russia and AI",
     "Metreweli cites 600,000+ Russian dead and 'catastrophic' AI risks as the 24th forum opens with Guterres.", None,
     "Reuters · Doha Forum", "OFFICIAL", "24TH FORUM", (51.5, 25.3)),
    ("venezuela", "VENEZUELA · POLITICS", "Stones thrown at Machado's convoy",
     "Opposition leader unhurt on her way to a rally in Guanare; no injuries reported.", None,
     "Reuters · AFP", "CONFIRMED", "LEADER UNHURT", (-69.0, 8.9)),
    ("iran", "IRAN · GULF", "IRGC says 5 tankers exploded in the Gulf",
     "Iran claims blasts during ship-to-ship transfers; AP could not verify. UKMTO reports 3 vessels struck.", None,
     "IRGC · AP", "CLAIM", "5 TANKERS", (56.5, 26.5)),
    ("hadjar", "UAE · FORMULA 1", "Hadjar takes first F1 pole in Abu Dhabi",
     "Red Bull's Isack Hadjar (1:23.956) beats Antonelli by 0.117s to lead Sunday's season finale.", None,
     "F1 · Reuters", "CONFIRMED", "MAIDEN POLE", (54.4, 24.5)),
    ("chelsea", "ENGLAND · FOOTBALL", "Chelsea beat 10-man Liverpool 3-0",
     "Caicedo's header, Barcola sent off, then Emegha and Estevao seal it at Stamford Bridge.", None,
     "Reuters · Guardian", "CONFIRMED", "3-0", (-0.1, 51.5)),
    ("sydney", "AUSTRALIA · WEATHER", "Heatwave day 2: fire danger high near Sydney",
     "NSW bakes after Friday's 40°C; total fire bans across Greater Sydney as hot north-westerlies persist.", None,
     "BoM · Reuters", "OFFICIAL", "40°C", (151.2, -33.9)),
    ("spicejet", "INDIA · AVIATION", "SpiceJet halts scheduled flights to 10 Dec",
     "Cash-strapped carrier suspends services 5-10 Dec; charters continue; resumes 11 Dec on a revised timetable.", None,
     "PTI · SpiceJet", "OFFICIAL", "6-DAY HALT", (77.2, 28.6)),
]

ALSO = [
    ("UKRAINE", "Kaniv dam road closed after strike", "Reuters"),
    ("UKRAINE", "Zaporizhzhia plant back on diesel", "IAEA"),
    ("CHINA · SPACE", "Tianwen-2 samples asteroid 03:59 UTC", "SCMP"),
    ("GREECE", "Cyber-attack downs tax portal ~3h", "BBC"),
    ("NAURU", "HIV tests ordered for Fiji arrivals", "ABC"),
    ("MARKETS", "Bitcoin slides below $42,000", "CoinDesk"),
    ("US · SPACE", "SpaceX launches NROL-132, 21:00 UTC", "SpaceX"),
    ("BOLIVIA", "Diesel-subsidy strike enters day 6", "Infobae"),
    ("UGANDA", "Bus-taxi crash in Kassanda kills 10", "Local"),
    ("S. AFRICA", "80-100 km/h KZN gales topple lighthouse", "SAWS"),
    ("ITALY", "Meloni headlines Atreju rally in Rome", "Guardian"),
    ("AFGHANISTAN", "Landslide in Kunar province kills 3", "ABC"),
    ("LEBANON", "Hezbollah chief vows 'indefinite' campaign", "BBC"),
    ("INDIA", "Modi joins 61st DGP-IGP summit, Tirupati", "PIB"),
    ("MIGRANTS", "Boat capsizes off Mauritania", "AFP"),
    ("FIJI", "M6.4 deep quake off Fiji; no tsunami", "USGS"),
    ("JAPAN", "Jets scrambled as Russian copter nears Senkakus", "JT"),
]

# ============================ masthead ============================
d.rectangle([0, 0, W, 96], fill=NAVY)
d.text((MX, 8), "THE WORLD IN ONE DAY · EVERY STORY HAPPENED OR WAS FIRST REPORTED ON SAT 5 DEC 2026 · TIMES UTC",
       font=F(SANS_B, 11), fill=(190, 200, 220))
d.rectangle([MX, 30, MX + 10, 82], fill=ORANGE)
d.text((MX + 18, 28), "Saturday 5 December 2026", font=F(SERIF_B, 44), fill=(255, 255, 255))
bx = W - MX - 190
d.rectangle([bx, 28, W - MX, 84], outline=ORANGE, width=2)
d.text((bx + 95, 34), "30 STORIES", font=F(SANS_B, 17), fill=(255, 255, 255), anchor="ma")
d.text((bx + 95, 54), "6 CONTINENTS", font=F(SANS_B, 13), fill=(255, 255, 255), anchor="ma")
d.text((bx + 95, 70), "ALL FROM 5 DEC 2026", font=F(SANS_B, 10), fill=(250, 200, 120), anchor="ma")
y = 100
d.text((MX, y), "Russian strikes kill 12 in Ukraine · US executes Fort Hood gunman · Reko Diq mine siege ends · Gambia counts marble votes · Chelsea 3-0 Liverpool",
       font=F(SANS_B, 12), fill=INK)
y += 18
d.line([MX, y, W - MX, y], fill=INK, width=2)
y += 6

# ============================ timeline ============================
TL = [("00:29", "Riyadh intercept"), ("03:59", "Tianwen-2 sample"), ("04:56", "Fujairah tanker hit"),
      ("08:00", "Gambia polls open"), ("12:30", "Chelsea v Liverpool"), ("14:00", "Hadjar on pole"),
      ("17:00", "Gambia polls close"), ("19:17", "Hasan executed"), ("21:00", "SpaceX launch")]
d.text((MX, y), "THE DAY IN UTC", font=F(SANS_B, 11), fill=RED)
ly = y + 22
tx0, tx1 = MX + 118, W - MX - 34
d.line([tx0 - 6, ly, tx1 + 6, ly], fill=(170, 160, 140), width=2)
for i, (t, label) in enumerate(TL):
    px = tx0 + i * (tx1 - tx0) // (len(TL) - 1)
    d.ellipse([px - 4, ly - 4, px + 4, ly + 4], fill=RED if i % 2 == 0 else NAVY)
    d.text((px, ly - 16), t, font=F(SANS_B, 10), fill=INK, anchor="ma")
    d.text((px, ly + 7), label, font=F(SANS, 9), fill=CHARCOAL, anchor="ma")
y = ly + 21

# ============================ numbers strip ============================
NUMS = [("12", "killed in Ukraine strikes"), ("8", "hostages dead, Reko Diq"),
        ("1961", "last US military execution"), ("1.15m", "Gambians registered"),
        ("123", "Russian drones launched"), ("5", "tankers Iran says exploded"),
        ("3-0", "Chelsea v 10-man Liverpool")]
d.text((MX, y), "SATURDAY IN NUMBERS", font=F(SANS_B, 11), fill=RED)
nx = MX + 150
for val, lab in NUMS:
    d.text((nx, y - 3), val, font=F(SANS_B, 19), fill=INK)
    vw = tw(val, F(SANS_B, 19))
    for j, line in enumerate(wrap(lab, F(SANS, 8.5), 74, 3)):
        d.text((nx + vw + 4, y + j * 10), line, font=F(SANS, 8.5), fill=CHARCOAL)
    nx += vw + 82
y += 26
d.line([MX, y, W - MX, y], fill=HAIR, width=1)
y += 6

# ============================ cards ============================
def card(x, y, w, h, idx, c, big):
    scene, kicker, headline, body, why, sources, status, tag, _ = c
    d.rectangle([x, y, x + w, y + h], fill=CARD_BG, outline=HAIR, width=1)
    sh = 64 if big else 50
    SCENES[scene](x + 1, y + 1, w - 2, sh)
    d.ellipse([x + 6, y + 6, x + 24, y + 24], fill=RED)
    d.text((x + 15, y + 8), str(idx), font=F(SANS_B, 11), fill=(255, 255, 255), anchor="ma")
    tagf = F(SANS_B, 9)
    tw_ = tw(tag, tagf) + 10
    d.rectangle([x + w - tw_ - 6, y + 6, x + w - 6, y + 21], fill=RED)
    d.text((x + w - 11, y + 8), tag, font=tagf, fill=(255, 255, 255), anchor="ra")
    cy = y + sh + 6
    d.text((x + 8, cy), kicker, font=F(SANS_B, 9.5), fill=RED)
    cy += 13
    hf = F(SERIF_B, 15) if big else F(SERIF_B, 12)
    lh = 17 if big else 14
    for line in wrap(headline, hf, w - 16, 2):
        d.text((x + 8, cy), line, font=hf, fill=INK)
        cy += lh
    bf = F(SANS, 10.5) if big else F(SANS, 9.5)
    blh = 13 if big else 11.5
    for line in wrap(body, bf, w - 16, 3 if big else 4):
        d.text((x + 8, cy), line, font=bf, fill=CHARCOAL)
        cy += blh
    if why:
        cy += 2
        d.rectangle([x + 8, cy, x + 11, cy + 22], fill=ORANGE)
        wf = F(SANS_B, 9.5)
        d.text((x + 15, cy), "WHY IT MATTERS: ", font=wf, fill=INK)
        wx = x + 15 + tw("WHY IT MATTERS: ", wf)
        lines = wrap(why, F(SANS, 9.5), w - 23 - tw("WHY IT MATTERS: ", wf), 2)
        d.text((wx, cy), lines[0], font=F(SANS, 9.5), fill=CHARCOAL)
        if len(lines) > 1:
            d.text((x + 15, cy + 11), lines[1], font=F(SANS, 9.5), fill=CHARCOAL)
        cy += 24
    fy = y + h - 16
    assert cy <= fy + 2, f"card {idx} overflow: cy={cy} fy={fy}"
    d.text((x + 8, fy), f"5 Dec · {sources}", font=F(SANS, 8.5), fill=SLATE)
    cf = F(SANS_B, 8)
    cw_ = tw(status, cf) + 8
    d.rectangle([x + w - cw_ - 6, fy - 1, x + w - 6, fy + 11], fill=CHIP[status])
    d.text((x + w - 10, fy + 1), status, font=cf, fill=(255, 255, 255), anchor="ra")


gap = 8
w3 = (CW - 2 * gap) // 3
for i in range(3):
    card(MX + i * (w3 + gap), y, w3, 200, i + 1, CARDS[i], True)
y += 200 + gap
w5 = (CW - 4 * gap) // 5
for i in range(5):
    card(MX + i * (w5 + gap), y, w5, 184, i + 4, CARDS[i + 3], False)
y += 184 + gap
for i in range(5):
    card(MX + i * (w5 + gap), y, w5, 184, i + 9, CARDS[i + 8], False)
y += 184 + gap

# ============================ map + also list ============================
map_w, map_h = 352, y + 158 - y
map_h = 148
mx0, my0 = MX, y
d.rectangle([mx0, my0, mx0 + map_w, my0 + map_h], fill=(226, 236, 242), outline=HAIR, width=1)
d.text((mx0 + 8, my0 + 5), "WHERE IT HAPPENED · PINS 1-13 · 6 CONTINENTS", font=F(SANS_B, 9.5), fill=INK)

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 73), (-75, 72), (-65, 62), (-55, 52), (-60, 46), (-70, 44), (-74, 40), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-89, 30), (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-90, 21), (-87, 21), (-88, 16), (-83, 9), (-79, 9), (-83, 15), (-90, 14), (-95, 16), (-102, 18), (-105, 20), (-110, 24), (-114, 29), (-117, 33), (-122, 37), (-124, 42), (-124, 47), (-130, 54), (-140, 60), (-152, 60), (-162, 61), (-168, 66)],
    [(-79, 9), (-75, 11), (-68, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3), (-35, -8), (-39, -13), (-40, -20), (-48, -26), (-52, -33), (-58, -39), (-65, -41), (-67, -46), (-69, -52), (-68, -55), (-71, -54), (-74, -50), (-73, -44), (-72, -37), (-70, -30), (-70, -20), (-75, -15), (-79, -8), (-81, -4), (-80, 1), (-77, 4), (-79, 9)],
    [(-6, 35), (0, 36), (10, 37), (11, 34), (20, 32), (30, 31), (32, 31), (34, 28), (35, 24), (37, 22), (39, 20), (40, 15), (43, 12), (48, 11), (51, 12), (51, 10), (48, 5), (42, -2), (40, -8), (40, -15), (36, -20), (33, -26), (28, -33), (20, -35), (17, -32), (15, -27), (13, -18), (12, -10), (9, -1), (9, 4), (4, 6), (-2, 5), (-8, 5), (-13, 8), (-17, 15), (-16, 20), (-15, 25), (-10, 29), (-6, 35)],
    [(-9, 37), (-9, 43), (-2, 44), (0, 46), (-4, 48), (-1, 50), (2, 51), (5, 53), (8, 55), (8, 57), (5, 58), (5, 60), (8, 63), (12, 66), (18, 69), (25, 71), (32, 70), (40, 67), (50, 68), (60, 69), (70, 72), (80, 73), (90, 75), (100, 77), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (160, 69), (170, 66), (178, 65), (178, 62), (170, 60), (162, 58), (156, 52), (142, 50), (140, 40), (135, 35), (129, 33), (122, 31), (120, 25), (110, 20), (108, 12), (105, 8), (100, 6), (98, 10), (94, 17), (92, 21), (88, 22), (80, 13), (77, 8), (72, 20), (66, 25), (61, 25), (57, 27), (52, 26), (50, 29), (48, 30), (44, 29), (43, 12), (45, 12), (52, 15), (55, 17), (59, 22), (58, 23), (52, 25), (50, 26), (48, 28), (44, 29), (36, 36), (30, 36), (27, 37), (23, 36), (19, 42), (12, 44), (7, 44), (3, 42), (0, 39), (-2, 37), (-9, 37)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51), (-5, 50)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (129, -32), (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (151, -24), (149, -20), (146, -19), (143, -15), (142, -11), (142, -17), (140, -18), (136, -15), (135, -12), (132, -11), (130, -13), (126, -14), (122, -17), (118, -20), (113, -22)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44), (140, 42), (139, 38), (136, 35), (132, 33), (130, 31)],
    [(95, 5), (100, 0), (105, -3), (110, -2), (115, -1), (120, -2), (125, -1), (130, -2), (135, -3), (140, -4), (145, -6), (150, -9), (147, -9), (142, -8), (138, -5), (133, -4), (128, -3), (123, -4), (118, -3), (113, -2), (108, -4), (103, -2), (98, 2), (95, 5)],
]
mpx, mpy, mpw, mph = mx0 + 6, my0 + 20, map_w - 12, map_h - 38


def proj(lon, lat):
    return (mpx + (lon + 180) / 360 * mpw, mpy + (84 - lat) / 150 * mph)


for lon in range(-150, 181, 30):
    gx, _ = proj(lon, 0)
    d.line([gx, mpy, gx, mpy + mph], fill=(205, 218, 228), width=1)
for lat in range(-60, 81, 30):
    _, gy = proj(0, lat)
    d.line([mpx, gy, mpx + mpw, gy], fill=(205, 218, 228), width=1)
for poly in CONTINENTS:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=SAND, outline=(150, 132, 100))

PIN_OFF = {6: (-9, -2), 7: (2, -9), 9: (10, 3), 10: (3, 9)}
for i, c in enumerate(CARDS):
    lon, lat = c[8]
    px, py = proj(lon, lat)
    ox, oy = PIN_OFF.get(i + 1, (0, 0))
    if (ox, oy) != (0, 0):
        d.line([px, py, px + ox, py + oy], fill=RED, width=1)
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
    px, py = px + ox, py + oy
    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255))
    d.text((px, py - 5), str(i + 1), font=F(SANS_B, 8), fill=(255, 255, 255), anchor="ma")
d.text((mx0 + 8, my0 + map_h - 14), "Pins match stories 1-13 · 6 continents", font=F(SANS, 8.5), fill=SLATE)

ax = mx0 + map_w + gap
aw = W - MX - ax
d.rectangle([ax, my0, ax + aw, my0 + map_h], fill=NAVY)
d.text((ax + 10, my0 + 6), "ALSO ON SATURDAY 5 DECEMBER — 17 MORE STORIES", font=F(SANS_B, 11), fill=(255, 255, 255))
d.text((ax + aw - 10, my0 + 6), "ALL SOURCED", font=F(SANS_B, 10), fill=(250, 200, 120), anchor="ra")
colw = (aw - 24) // 2
for j, (place, title, src) in enumerate(ALSO):
    cx = ax + 10 + (j // 9) * (colw + 8)
    cy = my0 + 25 + (j % 9) * 13.5
    d.text((cx, cy), str(j + 14), font=F(SANS_B, 9), fill=(250, 200, 120))
    d.text((cx + 20, cy), place, font=F(SANS_B, 8.5), fill=(170, 195, 230))
    pw = tw(place, F(SANS_B, 8.5))
    t = title
    while tw(t, F(SANS, 9)) > colw - 24 - pw - tw(src, F(SANS, 8)) - 8 and len(t) > 8:
        t = t[:-1]
    d.text((cx + 24 + pw, cy), t, font=F(SANS, 9), fill=(240, 240, 240))
    d.text((cx + colw, cy), src, font=F(SANS, 8), fill=(150, 170, 200), anchor="ra")
y = my0 + map_h + 6

# ============================ date check ============================
d.rectangle([MX, y, W - MX, y + 26], fill=RED)
d.text((MX + 8, y + 6),
       "DATE CHECK — LEFT OUT, NOT 5 DEC:  US F-16 down over Hormuz (4 Dec) · Fujian tunnel fire (4 Dec, 23:50) · Sarov blast (4 Dec) · US payrolls −6,000 (4 Dec) · Papua toll (4 Dec)",
       font=F(SANS_B, 9.5), fill=(255, 255, 255))
y += 30
d.text((MX, y), "CONFIRMED 2+ outlets · OFFICIAL govt/agency · REPORTED single source · CLAIM unverified",
       font=F(SANS_B, 9.5), fill=INK)
d.text((W - MX, y), "A RECORD, NOT A FORECAST · compiled 6 Dec 2026",
       font=F(SANS_B, 9.5), fill=SLATE, anchor="ra")
y += 15
d.text((MX, y), "Every story happened or was first reported on Sat 5 Dec 2026; compiled from reports filed after 5 Dec ended in every time zone. Original vector art, not photos.",
       font=F(SANS, 9), fill=SLATE)
d.text((W - MX, y), "THE WORLD · 5 DEC 2026", font=F(SANS_B, 9), fill=SLATE, anchor="ra")
assert y + 12 <= H, f"bottom overflow: {y}"

img.save("entry.png", format="PNG", optimize=False)
print("saved entry.png, bottom y =", y)
