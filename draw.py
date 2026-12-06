#!/usr/bin/env python3
"""THE WORLD — Saturday, 5 December 2026 (v2).

Dense one-page world news sheet: 31 dated stories across 6 continents,
each cross-checked against at least two independent reports before use.
Rendered deterministically with PIL; content is baked in (sandbox is offline).
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (252, 250, 246)
INK = (17, 17, 17)
CHARCOAL = (51, 51, 51)
SLATE = (89, 89, 89)
ORANGE = (250, 144, 0)
LIVE_RED = (195, 24, 51)
HAIRLINE = (216, 216, 216)
SOFT = (240, 240, 240)
NAVY = (31, 58, 95)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

MX = 28
CW = W - 2 * MX

def wrap(text, font, width):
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
    return lines

# ---------- masthead ----------
y = 12
d.rectangle([MX, y, MX + 12, y + 50], fill=ORANGE)
d.text((MX + 22, y), "THE WORLD", font=F(SERIF_B, 48), fill=INK)
right_x = W - MX
d.text((right_x, y + 2), "SATURDAY 5 DECEMBER 2026", font=F(SANS_B, 22), fill=INK, anchor="ra")
d.text((right_x, y + 30), "31 STORIES · 6 CONTINENTS · MARKETS", font=F(SANS_B, 14), fill=LIVE_RED, anchor="ra")
y += 60
d.line([MX, y, W - MX, y], fill=INK, width=3)
y += 5
d.line([MX, y, W - MX, y], fill=ORANGE, width=2)
y += 8

# ---------- breaking band ----------
d.rectangle([MX, y, W - MX, y + 26], fill=LIVE_RED)
d.text((MX + 10, y + 4), "HORMUZ CRISIS:  F-16 DOWN · TANKERS HIT · MINE DRONES DESTROYED · OIL $91.63",
       font=F(SANS_B, 16), fill=(255, 255, 255))
y += 34

# ---------- lead story (full width) ----------
d.text((MX, y), "US F-16 DOWN IN THE GULF; PILOT RESCUED BY UNMANNED BOAT", font=F(SANS_B, 25), fill=INK)
y += 32
lead_body = (
    "STRAIT OF HORMUZ, 4–5 Dec — A US F-16 crashed into the sea off Oman after its pilot ejected; a Saronic "
    "Corsair uncrewed vessel picked him up, the first rescue of its kind. Trump said the pilot is “in great "
    "shape.” The US is investigating possible friendly fire; Iran claims another US F-16 shot it down, while "
    "state media withdrew an earlier claim that Iranian air defences did."
)
for i, line in enumerate(wrap(lead_body, F(SANS, 14), CW)):
    d.text((MX, y + i * 18), line, font=F(SANS, 14), fill=CHARCOAL)
y += 3 * 18 + 4
d.rectangle([MX, y, W - MX, y + 24], fill=SOFT)
d.text((MX + 10, y + 4), "THE DAY IN NUMBERS:", font=F(SANS_B, 13), fill=INK)
stats = "26 dead, Fujian fire  ·  62 dead, Papua  ·  8 hostages killed, Pakistan  ·  −6,000 US jobs"
sx = MX + 16 + d.textlength("THE DAY IN NUMBERS:", font=F(SANS_B, 13))
d.text((sx, y + 4), stats, font=F(SANS_B, 13), fill=LIVE_RED)
y += 32
d.line([MX, y, W - MX, y], fill=HAIRLINE, width=1)
y += 6

# ---------- continent sections ----------
SECTIONS = [
    ("ASIA", [
        ("FUJIAN, CHINA · 4–5 Dec", "Tunnel fire kills 26",
         "Truck tyre fire ignited plastic cargo in Jikeng tunnel; 22 died at scene, 4 in hospital."),
        ("BALOCHISTAN · 5 Dec", "8 hostages killed at Reko Diq mine",
         "BLF seized ~30 Barrick staff, killed 8 (1 Australian, 2 S. Africans, 5 Pakistanis)."),
        ("PAPUA, INDONESIA · 4 Dec", "Unrest toll rises to 62 dead",
         "Police: 62 dead, 69 injured, 11,111 evacuated after false student-death rumours."),
        ("RIYADH · 5 Dec", "Houthi missile and drone intercepted",
         "Coalition destroyed a ballistic missile and drone aimed at the capital overnight."),
        ("FUJAIRAH, UAE · 5 Dec", "Indian tanker hit, 33 crew safe",
         "MT Desh Viraat caught fire after a projectile hit at 04:56 GMT. Iran claims 5 tankers mined."),
        ("HORMUZ · 3–4 Dec", "US destroys mine-laying sea drone",
         "CENTCOM: US aircraft destroyed an IRGC mine-layer on 3 Dec, 2nd in a week."),
        ("GAZA · 5 Dec", "Floods swamp 12 displacement camps",
         "Rain flooded 12 camps, 4,000+ affected; ~1.4 million Gazans live in tents."),
        ("GAZA · 5 Dec", "Meningitis cases quadruple to 570",
         "WHO: 570 cases since mid-October, 4× last year, with 3 deaths."),
        ("JERUSALEM · 5 Dec", "Eisenkot rejects Netanyahu unity offer",
         "Opposition leader calls the deal a “plot”; his government mandate expires Sunday."),
        ("SPACE · 5 Dec", "China samples asteroid Kamo'oalewa",
         "Tianwen-2 sampled at 03:59 UTC, hovering 30 m up; capsule due back Nov 2027."),
    ]),
    ("EUROPE", [
        ("KYIV · 4–5 Dec", "Russian strikes kill 2, wound 17",
         "Missiles hit the capital a 5th straight day; Ukraine downed 25 cruise missiles, 92 drones."),
        ("SAROV, RUSSIA · 4 Dec", "Blast at nuclear centre kills 5",
         "Gunpowder ignited in a munitions workshop; officials say no radiation leaked."),
        ("FRANKFURT · 5 Dec", "Lagarde to chair World Economic Forum",
         "WEF board unanimously picked the ECB chief as chair from late Mar 2027."),
        ("BRUSSELS · 5 Dec", "Belgium budget talks resume Monday",
         "PM De Wever recalled his 5-party coalition; budget-deal deadline is 31 Dec."),
        ("GENEVA · 3 Dec", "Strongest El Niño on record: WMO",
         "Strongest since 1950; Pacific 3.7°C above normal, likely to last to March."),
    ]),
    ("AFRICA", [
        ("BANJUL, GAMBIA · 5 Dec", "Gambia votes for president",
         "1,146,474 voters, 1,773 stations, marble ballots; Barrow seeks a 3rd term."),
        ("DR CONGO · 5 Dec", "Ebola: 12,515 cases, 6,166 dead",
         "Africa CDC: 49.3% fatality; DR Congo alone has active spread."),
        ("ADDIS ABABA · 3 Dec", "Ethiopia votes to become a presidency",
         "Parliament approved a presidency; Abiy takes office 9 Apr 2027, 6-year term."),
    ]),
    ("NORTH AMERICA", [
        ("WASHINGTON · 5 Dec", "US sheds 6,000 jobs in November",
         "Payrolls fell 6,000 vs forecasts of +86,000; unemployment still eased to 4.0%."),
        ("WASHINGTON · 5 Dec", "Waltz named White House press secretary",
         "Mike Waltz takes the podium on 1 January, the administration confirmed."),
        ("WASHINGTON · 5 Dec", "Bolton sentenced to 6 months",
         "Ex-security adviser John Bolton got 6 months and a $2.25M fine."),
        ("UNITED STATES · 5 Dec", "Measles cases triple to 6,943",
         "CDC: 6,943 cases, 12 deaths — 3× 2025 — after losing elimination status 17 Nov."),
        ("SANTA CLARA · 4 Dec", "Nvidia misses filing, shares fall ~8%",
         "Nvidia missed its 10-Q deadline, admitting a “material weakness” in internal controls."),
        ("SAN FRANCISCO · 3 Dec", "Cognition raises $3B at $78B",
         "Devin maker raised $3B+ at $78B (from $48B in Sept); run-rate passed $1.4B."),
    ]),
    ("SOUTH AMERICA", [
        ("MONTEVIDEO · 4–5 Dec", "Mercosur: Lula warns of “red line”",
         "Lula: bloc's red line crossed, Brazil may deal alone; Milei took the presidency."),
        ("VENEZUELA · 5 Dec", "Machado convoy pelted with stones",
         "Opposition leader's convoy hit by stones in Portuguesa (Reuters); no injuries reported."),
    ]),
    ("OCEANIA", [
        ("PERTH · 5 Dec", "Clayton to debut in Test vs NZ",
         "Jack Clayton earns Baggy Green No. 474 for the 9 Dec Perth Test."),
        ("AUCKLAND · 5 Dec", "Australia wins 4th straight U15 title",
         "Australia beat hosts New Zealand 85–65 in the FIBA U15 Women's Oceania Cup final."),
    ]),
    ("GLOBAL", [
        ("PARIS · 4 Dec", "OECD lifts world growth to 3.2%",
         "2026 growth raised to 3.2% (from 2.9%) on AI investment; G20 inflation seen at 3.9%."),
        ("WORLD MARKETS · 4–5 Dec", "Stocks slide; bitcoin below $42,000",
         "Wall Street fell Friday; bitcoin slipped under $42,000 Saturday."),
    ]),
]

COLS = [
    [SECTIONS[0]],
    [SECTIONS[1], SECTIONS[2], SECTIONS[5]],
    [SECTIONS[3], SECTIONS[4], SECTIONS[6]],
]
col_gap = 18
col_w = (CW - 2 * col_gap) // 3
sec_top = y
sec_bottom_limit = H - 96

BODY = F(SANS, 12)
TITLE = F(SANS_B, 14)
PLACE = F(SANS_B, 11)

def draw_section(x, y0, name, items):
    d.rectangle([x, y0, x + 10, y0 + 18], fill=ORANGE)
    d.text((x + 16, y0), name, font=F(SANS_B, 15), fill=INK)
    d.text((x + col_w, y0 + 3), f"{len(items)} STORIES", font=F(SANS_B, 10), fill=SLATE, anchor="ra")
    yy = y0 + 21
    for place, title, body in items:
        d.text((x, yy), place, font=PLACE, fill=LIVE_RED)
        yy += 12
        for line in wrap(title, TITLE, col_w):
            d.text((x, yy), line, font=TITLE, fill=INK)
            yy += 15
        blines = wrap(body, BODY, col_w)
        assert len(blines) <= 2, f"body too long: {title} -> {len(blines)} lines"
        for line in blines:
            d.text((x, yy), line, font=BODY, fill=CHARCOAL)
            yy += 14
        yy += 3
        d.line([x, yy - 2, x + col_w, yy - 2], fill=HAIRLINE, width=1)
    return yy

col_ends = []
for ci, secs in enumerate(COLS):
    x = MX + ci * (col_w + col_gap)
    yy = sec_top
    for name, items in secs:
        yy = draw_section(x, yy, name, items) + 3
    col_ends.append(yy)
    if ci < 2:
        d.line([x + col_w + col_gap // 2, sec_top, x + col_w + col_gap // 2, sec_bottom_limit],
               fill=HAIRLINE, width=1)

assert max(col_ends) <= sec_bottom_limit + 4, f"sections overflow: {col_ends} > {sec_bottom_limit}"

# fill the short first column with verified dates ahead
bx = MX
by = col_ends[0] + 4
d.rectangle([bx, by, bx + col_w, sec_bottom_limit], fill=SOFT)
d.rectangle([bx, by, bx + col_w, by + 20], fill=INK)
d.text((bx + 8, by + 3), "WHAT TO WATCH NEXT", font=F(SANS_B, 12), fill=(255, 255, 255))
watch = [
    "Sun: Gambia results; Eisenkot mandate ends",
    "Mon 14:00: Belgium budget talks",
    "7 Dec: Nigeria Ebola end expected",
    "9 Dec: Perth Test, Clayton debut",
]
wy = by + 24
for wline in watch:
    d.text((bx + 8, wy), "▸ " + wline, font=F(SANS, 11), fill=CHARCOAL)
    wy += 13

# ---------- market strip ----------
my = H - 88
d.rectangle([MX, my, W - MX, my + 56], fill=NAVY)
d.text((MX + 12, my + 7), "MARKETS — FRIDAY CLOSE, 4 DEC", font=F(SANS_B, 14), fill=(255, 255, 255))
markets = [
    ("DOW", "50,760.79", "−0.77%", False),
    ("S&P 500", "7,297.07", "−1.47%", False),
    ("NASDAQ", "24,186.78", "−2.37%", False),
    ("BRENT", "$91.63", "−1.4%", False),
    ("GOLD", "$3,820.10", "+1.30%", True),
    ("BITCOIN", "$41,679", "below $42k Sat", False),
    ("VIX", "21.67", "+17.4%", True),
]
mx = MX + 12
for name, val, chg, up in markets:
    d.text((mx, my + 26), name, font=F(SANS_B, 11), fill=(180, 200, 225))
    d.text((mx, my + 39), val, font=F(SANS_B, 14), fill=(255, 255, 255))
    vw = d.textlength(val, font=F(SANS_B, 14))
    d.text((mx + vw + 4, my + 41), chg, font=F(SANS_B, 11),
           fill=(120, 230, 150) if up else (255, 150, 150))
    mx += vw + d.textlength(chg, font=F(SANS_B, 11)) + 18
assert mx - 18 <= W - MX, f"market strip overflow: {mx}"

d.text((MX, H - 26), "Every story cross-checked against at least two independent reports. Figures as reported on 5 December 2026.",
       font=F(SANS, 12), fill=SLATE)
d.text((W - MX, H - 26), "THE WORLD · 5 DEC 2026", font=F(SANS_B, 12), fill=SLATE, anchor="ra")

img.save("entry.png", format="PNG", optimize=False)
print("saved entry.png; column ends:", col_ends, "limit:", sec_bottom_limit)
