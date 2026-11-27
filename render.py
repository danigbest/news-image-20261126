"""Render the 26 November 2026 world-news poster: one 1024x1024 image.

Drawn from scratch with Pillow. No photos, no templates: the masthead,
the lead panel with a stylised Gulf scene, three featured cards and the
33-item world grid are all drawn by this script.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
OUT = os.path.join(HERE, "output", "entry.png")

W = 1024
H = 1024

NAVY = (14, 27, 51)
NAVY_SOFT = (24, 44, 78)
GOLD = (201, 162, 39)
GOLD_SOFT = (232, 205, 110)
PAPER = (247, 243, 234)
CARD = (255, 255, 255)
INK = (26, 26, 26)
MUTED = (92, 92, 92)
RED = (179, 38, 30)
GREEN = (30, 122, 52)
SEA = (16, 42, 74)
SEA_LIGHT = (38, 84, 128)
SKY = (214, 226, 238)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


F_TITLE = font("PlayfairDisplay.ttf", 58)
F_SUB = font("Inter.ttf", 17)
F_LEAD_TITLE = font("PlayfairDisplay.ttf", 30)
F_LEAD_BODY = font("Inter.ttf", 15)
F_CARD_TITLE = font("DejaVuSans-Bold.ttf", 13)
F_CARD_BODY = font("Inter.ttf", 12)
F_GRID = font("Inter.ttf", 11)
F_FOOT = font("Inter.ttf", 11)
F_TAG = font("DejaVuSans-Bold.ttf", 11)


def wrap(draw, text, fnt, max_w):
    """Split text into lines that fit max_w pixels."""
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def shrink_to_fit(draw, text, fnt, max_w, min_size=9):
    """Return (font, text) shrunk until the text fits max_w."""
    size = fnt.size
    name = fnt.path
    while size > min_size and draw.textlength(text, font=fnt) > max_w:
        size -= 1
        fnt = ImageFont.truetype(name, size)
    return fnt


def dot(draw, cx, cy, colour):
    r = 4
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)


LEAD = [
    ("Kuwait drone strike kills 2 Italians; Iran denies role", "REPORTED"),
    ("Two tankers hit sea mines off Hormuz, IRGC says", "REPORTED"),
    ("Houthis hit Saudi Aramco refinery; UK sanctions Houthis", "CONFIRMED"),
    ("Brent crude surges past $91 on Gulf supply fears", "REPORTED"),
    ("Tehran orders Hormuz shut tighter; new mine claims unconfirmed", "REPORTED"),
]

CARDS = [
    (
        "UKRAINE",
        "Russia pounds Kharkiv and Kyiv; Zelenskyy warns of a bigger strike coming",
        "Ballistic missiles and 113 drones hit homes and a school in Kharkiv, "
        "killing at least 3; Kyiv was hit too, 7 hurt. Zelenskyy warns Russia is "
        "preparing a new mass strike. Kyiv says it damaged 5 jets at Savasleyka "
        "air base. NATO sent AWACS radar planes over Poland.",
    ),
    (
        "THANKSGIVING STORM",
        "Historic storm blacks out the US East Coast, postpones Macy's parade",
        "A giant storm cut power to nearly 1 million homes and businesses on "
        "Thanksgiving eve, worst in Pennsylvania, New Jersey, Maryland and "
        "Virginia. Macy's 100th parade in New York was pushed to Saturday, its "
        "first ever weather delay. 2,300+ flights delayed, 451 cancelled.",
    ),
    (
        "WALL STREET",
        "Dow erases a 1,100-point plunge; markets shut for Thanksgiving",
        "US markets closed for Thanksgiving with the Dow at 50,182.95, up 0.33% "
        "after erasing a 1,100-point intraday plunge. The S&P 500 fell 0.25% to "
        "7,182.78, the Nasdaq 0.62% to 23,585.80. Hot PCE inflation and new US "
        "tariffs on 14 partners drove the swing; Q3 GDP was revised up to 4.3%.",
    ),
]

GRID = [
    ("ECB picks de Cos as next president", "CONFIRMED"),
    ("Spain heads to snap election Sunday", "CONFIRMED"),
    ("EU budget summit ends early, no deal", "CONFIRMED"),
    ("EU split over \u20ac45bn Ukraine loan", "CONFIRMED"),
    ("NATO sends AWACS radar over Poland", "CONFIRMED"),
    ("Guinea-Bissau junta delays vote to 2028", "CONFIRMED"),
    ("Kurdish protests as Iraq seizes oil, borders", "CONFIRMED"),
    ("Qatar, Egypt talk Gaza ceasefire in Cairo", "CONFIRMED"),
    ("Katz threatens to displace 1m Gazans", "CONFIRMED"),
    ("Gaza toll rises to 10 for the day", "CONFIRMED"),
    ("Cairo tanker fire kills at least 31", "CONFIRMED"),
    ("Cairo tanker driver detained after crash", "CONFIRMED"),
    ("Bangkok oil depot blast injures seven", "CONFIRMED"),
    ("Tanker sinks off Ibiza, one crew dead", "CONFIRMED"),
    ("Indonesia mine flood kills 13, 13 missing", "CONFIRMED"),
    ("Myanmar rejects parts of ICJ ruling", "CONFIRMED"),
    ("Kenya court blocks US-backed Ebola facility", "CONFIRMED"),
    ("DRC Ebola outbreak passes 12,000 cases", "REPORTED"),
    ("Depardieu ordered to stand trial for rape", "CONFIRMED"),
    ("Iraq jails eight French IS members for life", "CONFIRMED"),
    ("ISIL suicide attack kills two in Hasakah", "CONFIRMED"),
    ("UK-EU treaty texts carry 10-year exit clause", "CONFIRMED"),
    ("Brazil, China denounce US tariffs", "CONFIRMED"),
    ("US slaps new tariffs on Brazil, 10% on aircraft", "CONFIRMED"),
    ("Kim orders wider tactical nuke deployment", "CONFIRMED"),
    ("Puerto Rico court cancels Luma power contract", "CONFIRMED"),
    ("Milei wins Argentina central-bank law vote", "CONFIRMED"),
    ("AFP hit by cyberattack, platform offline", "CONFIRMED"),
    ("CIA public systems hacked, no secrets taken", "REPORTED"),
    ("Mumbai marks 18th anniversary of 26/11", "CONFIRMED"),
    ("Kushner praises Putin restraint, urges Israel pivot", "CONFIRMED"),
    ("Judges urge dropping Netanyahu graft charges", "REPORTED"),
    ("FedEx jet overruns Miami runway, ground stop", "CONFIRMED"),
]

DOT_COLOUR = {"CONFIRMED": GREEN, "REPORTED": GOLD, "RUMORED": RED}


def draw_scene(draw, x0, y0, x1, y1):
    """A stylised Gulf strait: sky, sea, two tankers, mine bursts."""
    draw.rectangle([x0, y0, x1, y1], fill=SEA)
    draw.rectangle([x0, y0, x1, y0 + 52], fill=SKY)
    # sun
    draw.ellipse([x1 - 78, y0 + 10, x1 - 38, y0 + 50], fill=GOLD_SOFT)
    # distant shore
    draw.polygon([(x0, y0 + 52), (x0 + 90, y0 + 30), (x0 + 210, y0 + 52)],
                 fill=(120, 130, 140))
    # sea horizon line
    draw.line([x0, y0 + 52, x1, y0 + 52], fill=GOLD, width=2)
    # tanker one (left, listing)
    hx, hy = x0 + 18, y0 + 118
    draw.polygon([(hx, hy), (hx + 130, hy), (hx + 118, hy + 26),
                  (hx + 12, hy + 26)], fill=(30, 30, 34))
    draw.rectangle([hx + 28, hy - 22, hx + 52, hy], fill=(30, 30, 34))
    draw.rectangle([hx + 66, hy - 14, hx + 96, hy], fill=(60, 60, 66))
    # tanker two (right)
    hx2, hy2 = x0 + 168, y0 + 150
    draw.polygon([(hx2, hy2), (hx2 + 120, hy2), (hx2 + 108, hy2 + 24),
                  (hx2 + 12, hy2 + 24)], fill=(44, 44, 50))
    draw.rectangle([hx2 + 30, hy2 - 18, hx2 + 52, hy2], fill=(44, 44, 50))
    # fire bursts
    for cx, cy, r in [(hx + 118, hy - 34, 22), (hx2 + 60, hy2 - 30, 17)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(232, 120, 40))
        draw.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2],
                     fill=(250, 200, 80))
    # mines on the water
    for mx, my in [(x0 + 70, y0 + 196), (x0 + 210, y0 + 210), (x0 + 280, y0 + 188)]:
        draw.ellipse([mx - 5, my - 5, mx + 5, my + 5], fill=(20, 20, 24))
        for dx, dy in [(-8, 0), (8, 0), (0, -8), (0, 8)]:
            draw.line([mx, my, mx + dx, my + dy], fill=(20, 20, 24), width=2)
    # waves
    for wy in (y0 + 176, y0 + 200, y0 + 224):
        for wx in range(x0 + 12, x1 - 30, 46):
            draw.arc([wx, wy, wx + 30, wy + 12], 180, 360, fill=SEA_LIGHT, width=2)
    draw.rectangle([x0, y0, x1, y1], outline=NAVY, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # ---- masthead ----
    draw.rectangle([0, 0, W, 118], fill=NAVY)
    title = "THE WORLD IN ONE DAY"
    tw = draw.textlength(title, font=F_TITLE)
    draw.text(((W - tw) / 2, 14), title, font=F_TITLE, fill=(255, 255, 255))
    sub = "26 NOVEMBER 2026  \u2022  40 STORIES  \u2022  ONE IMAGE"
    sw = draw.textlength(sub, font=F_SUB)
    draw.text(((W - sw) / 2, 82), sub, font=F_SUB, fill=GOLD_SOFT)
    draw.line([28, 112, W - 28, 112], fill=GOLD, width=2)

    # ---- lead panel ----
    lx, ly, lw = 28, 134, 600
    draw.rectangle([lx, ly, lx + lw, ly + 292], fill=CARD, outline=(210, 205, 190), width=1)
    draw.rectangle([lx, ly, lx + 8, ly + 292], fill=RED)
    draw.text((lx + 26, ly + 12), "GULF ON FIRE: THE WAR SPREADS",
              font=F_LEAD_TITLE, fill=NAVY)
    draw.line([lx + 26, ly + 52, lx + lw - 20, ly + 52], fill=GOLD, width=2)
    y = ly + 64
    for text, level in LEAD:
        dot(draw, lx + 34, y + 8, DOT_COLOUR[level])
        lines = wrap(draw, text, F_LEAD_BODY, lw - 70)
        for ln in lines:
            draw.text((lx + 48, y), ln, font=F_LEAD_BODY, fill=INK)
            y += 19
        y += 12
    # numbers strip at the bottom of the lead panel
    draw.line([lx + 26, ly + 240, lx + lw - 20, ly + 240], fill=GOLD, width=2)
    nums = "$91+ BRENT  \u2022  2 TANKERS HIT  \u2022  ~1M HOMES DARK  \u2022  DOW 50,182.95"
    draw.text((lx + 26, ly + 252), nums, font=F_TAG, fill=NAVY)
    # scene on the right of the lead
    draw_scene(draw, lx + lw + 16, ly, W - 28, ly + 292)

    # ---- featured cards ----
    cy0, ch, gap = 442, 178, 16
    cw = (W - 56 - 2 * gap) // 3
    for i, (tag, head, body) in enumerate(CARDS):
        x0 = 28 + i * (cw + gap)
        draw.rectangle([x0, cy0, x0 + cw, cy0 + ch], fill=CARD,
                       outline=(210, 205, 190), width=1)
        draw.rectangle([x0, cy0, x0 + cw, cy0 + 26], fill=NAVY_SOFT)
        draw.text((x0 + 12, cy0 + 6), tag, font=F_TAG, fill=GOLD_SOFT)
        head_lines = wrap(draw, head, F_CARD_TITLE, cw - 24)
        hy = cy0 + 36
        for ln in head_lines:
            draw.text((x0 + 12, hy), ln, font=F_CARD_TITLE, fill=NAVY)
            hy += 16
        by = hy + 4
        for ln in wrap(draw, body, F_CARD_BODY, cw - 24):
            draw.text((x0 + 12, by), ln, font=F_CARD_BODY, fill=INK)
            by += 15

    # ---- world grid ----
    gy = 636
    draw.text((28, gy), "THE REST OF THE WORLD", font=F_TAG, fill=NAVY)
    draw.line([28, gy + 20, W - 28, gy + 20], fill=GOLD, width=2)
    col_w = (W - 56) // 3
    row_h = 30
    for idx, (text, level) in enumerate(GRID):
        col = idx % 3
        row = idx // 3
        x0 = 28 + col * col_w
        yy = gy + 30 + row * row_h
        dot(draw, x0 + 5, yy + 6, DOT_COLOUR[level])
        fnt = shrink_to_fit(draw, text, F_GRID, col_w - 22)
        draw.text((x0 + 16, yy), text, font=fnt, fill=INK)

    # ---- footer ----
    fy = 982
    draw.line([28, fy, W - 28, fy], fill=(210, 205, 190), width=1)
    lx2 = 28
    for label, colour in [("CONFIRMED", GREEN), ("REPORTED", GOLD), ("RUMORED", RED)]:
        dot(draw, lx2 + 5, fy + 16, colour)
        draw.text((lx2 + 14, fy + 9), label, font=F_FOOT, fill=MUTED)
        lx2 += 14 + int(draw.textlength(label, font=F_FOOT)) + 26
    foot_r = "Sources: Reuters, Al Jazeera, BBC, DW, NPR  \u2022  26 Nov 2026"
    fw = draw.textlength(foot_r, font=F_FOOT)
    draw.text((W - 28 - fw, fy + 9), foot_r, font=F_FOOT, fill=MUTED)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG")
    print("saved", OUT, img.size)


if __name__ == "__main__":
    main()
