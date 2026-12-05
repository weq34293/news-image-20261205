#!/usr/bin/env python3
"""Draw the front page for Saturday 5 December 2026.

A single-column broadsheet: masthead + dateline, one lead story with a flat
illustration, four regional stories in two columns, one Washington story and
a markets strip. Layout flows from measured text heights, so nothing
overlaps; body sizes shrink one step if the page would overflow. Everything
is drawn from fixed constants, so the output is byte-identical on every run.
Run: python3 draw.py  ->  entry.png (1024x1024)
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 248, 241)      # warm newsprint
INK = (20, 20, 20)
RED = (166, 27, 27)
NAVY = (31, 58, 95)
SEA = (46, 88, 138)
SKY = (216, 230, 242)
BODY = (50, 50, 50)
FAINT = (180, 180, 180)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, f, leading, fill):
    for line in lines:
        d.text((x, y), line, font=f, fill=fill)
        y += leading
    return y


def hline(d, x0, x1, y, width=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_jet_panel(d, x0, y0, x1, y1):
    """Flat illustration: a jet over the strait, rescue boat below."""
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    d.ellipse([x1 - 88, y0 + 20, x1 - 32, y0 + 76], fill=(232, 196, 120))
    sea_y = y0 + 128
    d.rectangle([x0, sea_y, x1, y1], fill=SEA)
    d.line([(x0, sea_y), (x1, sea_y)], fill=(255, 255, 255), width=2)
    d.rectangle([x0 + 16, y0 + 40, x0 + 110, y0 + 49], fill=(255, 255, 255))
    d.rectangle([x0 + 64, y0 + 60, x0 + 176, y0 + 69], fill=(255, 255, 255))
    # jet silhouette: top-down fighter, nose right, symmetric and readable
    cy = y0 + 62
    # main wings, swept back
    d.polygon([(x0 + 150, cy - 2), (x0 + 205, cy - 4), (x0 + 118, cy - 52)], fill=NAVY)
    d.polygon([(x0 + 150, cy + 6), (x0 + 205, cy + 8), (x0 + 118, cy + 56)], fill=NAVY)
    # tailplanes
    d.polygon([(x0 + 78, cy - 2), (x0 + 104, cy - 3), (x0 + 66, cy - 26)], fill=NAVY)
    d.polygon([(x0 + 78, cy + 6), (x0 + 104, cy + 7), (x0 + 66, cy + 30)], fill=NAVY)
    # fuselage, slim diamond with pointed nose
    d.polygon([(x0 + 60, cy + 2), (x0 + 250, cy - 5), (x0 + 298, cy + 2),
               (x0 + 250, cy + 9), (x0 + 60, cy + 8)], fill=NAVY)
    # cockpit
    d.polygon([(x0 + 232, cy - 4), (x0 + 254, cy - 2), (x0 + 244, cy + 3)],
              fill=(200, 220, 240))
    # rescue boat
    bx, by = x0 + 116, sea_y + 24
    d.polygon([(bx, by), (bx + 76, by), (bx + 64, by + 16), (bx + 10, by + 16)],
              fill=(255, 255, 255))
    d.rectangle([bx + 32, by - 16, bx + 37, by], fill=(255, 255, 255))
    d.polygon([(bx + 37, by - 16), (bx + 37, by - 2), (bx + 54, by - 2)], fill=RED)
    # caption strip
    d.rectangle([x0, y1 - 24, x1, y1], fill=NAVY)
    d.text((x0 + 10, y1 - 20), "A U.S. F-16 over the Strait of Hormuz",
           font=font(SANS, 15), fill=(255, 255, 255))


def build(body_px):
    """Lay out the whole page; return (image, final_y_before_strip)."""
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 48
    X1 = W - M
    kick_f = font(SANS_B, 19)
    lead_head_f = font(SANS_B, 40)
    lead_body_f = font(SANS, 23)
    row_head_f = font(SANS_B, 28)
    row_body_f = font(SANS, body_px)
    row_lead = body_px + 6
    wash_head_f = font(SANS_B, 26)
    wash_body_f = font(SANS, 20)

    # ---- masthead ----
    hline(d, M, X1, 30, width=3)
    d.text((W // 2, 40), "THE WORLD", font=font(SERIF_B, 84), fill=INK, anchor="ma")
    d.text((W // 2, 132), "SATURDAY,  5 DECEMBER 2026", font=font(SANS_B, 26),
           fill=INK, anchor="ma")
    hline(d, M, X1, 172, width=3)
    d.rectangle([M, 178, X1, 182], fill=RED)

    # ---- lead story ----
    y = 198
    lead_w = 560
    d.text((M, y), "MIDDLE EAST  ·  LEAD STORY", font=kick_f, fill=RED)
    head_lines = wrap(d, "U.S. F-16 GOES DOWN NEAR HORMUZ", lead_head_f, lead_w)
    body_lines = wrap(d, "Pilot rescued by a U.S. drone boat off Oman after the "
                         "jet crashed near Iran. Trump says the pilot is "
                         "\u201cin great shape\u201d; the cause is unclear.",
                      lead_body_f, lead_w)
    text_h = 26 + len(head_lines) * 48 + 6 + len(body_lines) * 29
    text_block(d, M, y + 26, head_lines, lead_head_f, 48, INK)
    text_block(d, M, y + 26 + len(head_lines) * 48 + 6, body_lines,
               lead_body_f, 29, BODY)
    draw_jet_panel(d, 640, y, X1, y + text_h)
    y = y + text_h + 14
    hline(d, M, X1, y, width=2)

    # ---- two-column stories ----
    col_w = (X1 - M - 28) // 2
    kx = [M, M + col_w + 28]

    def story(x, yy, tag, head, text):
        d.text((x, yy), tag, font=kick_f, fill=RED)
        hl = wrap(d, head, row_head_f, col_w)
        bl = wrap(d, text, row_body_f, col_w)
        yy = text_block(d, x, yy + 26, hl, row_head_f, 33, INK)
        yy = text_block(d, x, yy + 4, bl, row_body_f, row_lead, BODY)
        return yy

    y += 14
    row1 = y
    e1 = story(kx[0], row1, "CHINA", "TUNNEL FIRE KILLS 26",
               "A truck carrying plastic goods caught fire in a highway "
               "tunnel in Fujian province.")
    e2 = story(kx[1], row1, "PAKISTAN", "GUNMEN SEIZE 20+ HOSTAGES AT MINE",
               "Baloch gunmen storm Barrick\u2019s Reko Diq mine; PM Sharif "
               "vows to free the hostages.")
    y = max(e1, e2) + 12
    hline(d, M, X1, y, width=1, fill=FAINT)
    y += 14
    row2 = y
    e1 = story(kx[0], row2, "UKRAINE", "KYIV MALL HIT; 4 DEAD",
               "Russian missile hits Kyiv\u2019s Oasis mall, wounding 12; "
               "the EU calls it a possible war crime.")
    e2 = story(kx[1], row2, "RUSSIA", "SAROV BLAST KILLS 5",
               "A munitions explosion at the Sarov weapons research "
               "site, authorities say.")
    y = max(e1, e2) + 12
    hline(d, M, X1, y, width=1, fill=FAINT)

    # ---- Washington story, full width ----
    y += 14
    d.text((M, y), "WASHINGTON", font=kick_f, fill=RED)
    hl = wrap(d, "WALTZ NAMED PRESS SECRETARY  ·  BOLTON GETS 6 MONTHS",
              wash_head_f, X1 - M)
    bl = wrap(d, "Trump picks UN envoy Mike Waltz, in office from 1 January; "
                 "ex-adviser John Bolton is jailed for six months over "
                 "classified papers.", wash_body_f, X1 - M)
    y = text_block(d, M, y + 26, hl, wash_head_f, 32, INK)
    y = text_block(d, M, y + 4, bl, wash_body_f, 26, BODY)

    # ---- markets strip ----
    strip_y = H - 84
    d.rectangle([0, strip_y, W, H], fill=NAVY)
    d.text((W // 2, strip_y + 10), "MARKETS  —  SATURDAY CLOSE",
           font=font(SANS_B, 19), fill=(232, 196, 120), anchor="ma")
    mk_text = ("Bitcoin $41,400  \u25bc13.8%   ·   S&P 500  \u22121.47%   ·   "
               "Nasdaq  \u22122.37%   ·   Gold $3,783  +0.33%   ·   "
               "Brent $91.63  \u22121.41%")
    for mk_px in (18, 17, 16):
        mk_f = font(SANS, mk_px)
        if d.textlength(mk_text, font=mk_f) <= X1 - M:
            break
    d.text((W // 2, strip_y + 42), mk_text, font=mk_f,
           fill=(255, 255, 255), anchor="ma")
    return img, y, strip_y


def main():
    for body_px in (20, 19, 18):
        img, end_y, strip_y = build(body_px)
        if end_y <= strip_y - 6:
            break
    img.save("entry.png")


if __name__ == "__main__":
    main()
