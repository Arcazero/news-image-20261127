#!/usr/bin/env python3
"""Draw the 27 November 2026 front page: 'The World Today'.

Six verified stories from Friday 27 November 2026, each with its own
PIL-drawn illustration, set as a newspaper sheet: navy masthead, a hero
band of three drawn scenes, a 2x3 story grid, a weather strip carrying
only storm figures confirmed in reporting, and a source footer.

Every headline and figure was checked against reporting dated
27 November 2026 (BBC, Reuters, The New York Times, Mint, India Today,
Newstalk ZB / iHeart, The Traveler). Nothing is invented: the Macy's
parade was postponed for the first time ever, so the page says
postponed, not marched; the Kuwait strike killed two Italians and Iran
denies responsibility, so the page says exactly that.

Run from the repository root:  python3 draw.py
Writes entry.png, 1024x1024, under 1 MiB.
"""
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(ROOT, "entry.png")

W, H = 1024, 1024
MARGIN = 28
GAP = 12

PAPER = (247, 245, 238)
INK = (20, 20, 22)
GREY = (96, 92, 84)
NAVY = (16, 35, 63)
GOLD = (201, 162, 39)
CARD = (255, 255, 255)
CARD_EDGE = (208, 203, 190)
TEAL = (18, 58, 66)

DJ = "/usr/share/fonts/truetype/dejavu"


def face(name, size):
    return ImageFont.truetype(os.path.join(DJ, name), size)


MASTHEAD = face("DejaVuSerif-Bold.ttf", 56)
DATE_F = face("DejaVuSerif-Bold.ttf", 20)
HERO_CAP = face("DejaVuSans-Bold.ttf", 17)
HERO_CAP2 = face("DejaVuSans.ttf", 14)
HEAD_F = face("DejaVuSans-Bold.ttf", 20)
DECK_F = face("DejaVuSans.ttf", 16)
TAG_F = face("DejaVuSans-Bold.ttf", 14)
WX_F = face("DejaVuSans-Bold.ttf", 16)
WX_D = face("DejaVuSans.ttf", 15)
FOOT_F = face("DejaVuSans.ttf", 13)

STORIES = [
    dict(tag="WEATHER", tint=(52, 84, 120), art="storm",
         head="Thanksgiving storm slams East Coast",
         deck="600,000 without power, flights cancelled and "
              "coastal flooding from Georgia to New England."),
    dict(tag="KUWAIT", tint=(150, 96, 28), art="drone",
         head="Drone strike kills two Italians in Kuwait",
         deck="Kuwait blames an Iranian drone; Tehran denies "
              "responsibility for the attack."),
    dict(tag="GAZA", tint=(120, 60, 52), art="rubble",
         head="Israel kills 10 in Gaza; Hamas weighs reply",
         deck="A strike kills a Hamas official and his family as "
              "Hamas considers its response."),
    dict(tag="USA", tint=(176, 48, 48), art="capitol",
         head="Trump calls GDP figures 'fake', seeks probe",
         deck="Growth was revised up to 4.3%; the president "
              "demands an inquiry into the data."),
    dict(tag="CHESS", tint=(24, 28, 44), art="board",
         head="Gukesh, Sindarov draw marathon Game 3",
         deck="Nothing separates the pair after three games of "
              "the World Championship match."),
    dict(tag="IBIZA", tint=(18, 90, 110), art="tanker",
         head="Tanker capsizes off Ibiza, one dead",
         deck="A diesel tanker carrying up to 7,000 tonnes goes "
              "down near the island."),
]

WEATHER = [
    ("NEW YORK", "100th parade postponed — a first ever"),
    ("EAST COAST", "1–3 in of rain · 600,000+ without power"),
    ("COASTAL FLOODING", "moderate to major, GA to New England"),
]

FOOTER = ("Sources: BBC, Reuters, NYT, Mint, India Today, Newstalk ZB  •  "
          "27 November 2026  •  Illustrations drawn for this entry")


def wrap(d, text, font, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centred(d, text, y, font, colour):
    x = (W - d.textlength(text, font=font)) / 2
    d.text((x, y), text, font=font, fill=colour)


def vgrad(d, box, top, bottom):
    """Vertical gradient across box from top colour to bottom colour."""
    x0, y0, x1, y1 = box
    span = max(1, y1 - y0)
    for yy in range(y0, y1):
        t = (yy - y0) / span
        col = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(x0, yy), (x1, yy)], fill=col)


# ---------------------------------------------------------------- scenes

def scene_storm(d, x0, y0, w, h):
    vgrad(d, (x0, y0, x0 + w, y0 + h), (38, 58, 88), (96, 118, 148))
    for i in range(46):
        rx = x0 + (i * 67) % w
        ry = y0 + (i * 41) % (h - 40)
        d.line([(rx, ry), (rx - 7, ry + 16)], fill=(190, 208, 228), width=2)
    bolt = [(x0 + w - 78, y0 + 14), (x0 + w - 96, y0 + 52),
            (x0 + w - 82, y0 + 52), (x0 + w - 104, y0 + 96)]
    d.line(bolt, fill=(250, 214, 90), width=5, joint="curve")
    base = y0 + h - 46
    heights = [58, 92, 70, 118, 84, 64, 100, 76, 52]
    bw = w // len(heights)
    for i, hh in enumerate(heights):
        bx = x0 + i * bw
        d.rectangle([bx + 2, base - hh, bx + bw - 2, base],
                    fill=(22, 32, 50))
        for wy in range(base - hh + 8, base - 6, 14):
            for wx in range(bx + 7, bx + bw - 7, 12):
                if (wx + wy) % 29 < 12:
                    d.rectangle([wx, wy, wx + 4, wy + 5],
                                fill=(232, 196, 90))
    for k in range(3):
        yy = base + 8 + k * 12
        for xx in range(x0, x0 + w, 26):
            d.arc([xx, yy, xx + 26, yy + 16], 180, 360,
                  fill=(210, 224, 238), width=3)


def scene_kuwait(d, x0, y0, w, h):
    # desert dusk sky
    vgrad(d, (x0, y0, x0 + w, y0 + h), (214, 150, 84), (120, 66, 44))
    # sun low on the horizon, left of the smoke plume
    d.ellipse([x0 + 46, y0 + 46, x0 + 114, y0 + 114],
              fill=(250, 214, 130))
    # refinery silhouette: towers and tanks
    base = y0 + h - 40
    d.rectangle([x0, base - 78, x0 + 46, base], fill=(52, 40, 34))
    d.rectangle([x0 + 58, base - 118, x0 + 84, base], fill=(44, 34, 30))
    d.polygon([(x0 + 58, base - 118), (x0 + 71, base - 142),
               (x0 + 84, base - 118)], fill=(44, 34, 30))
    d.ellipse([x0 + 96, base - 52, x0 + 168, base], fill=(60, 46, 38))
    d.rectangle([x0 + 180, base - 96, x0 + 214, base], fill=(52, 40, 34))
    d.rectangle([x0 + 226, base - 60, x0 + w - 14, base], fill=(48, 38, 32))
    # flare stack flame
    d.polygon([(x0 + 196, base - 96), (x0 + 188, base - 128),
               (x0 + 204, base - 128)], fill=(250, 180, 60))
    d.polygon([(x0 + 196, base - 96), (x0 + 191, base - 116),
               (x0 + 201, base - 116)], fill=(250, 214, 90))
    # smoke plume from the strike
    for k, (sx, sy, sr) in enumerate(((x0 + 120, y0 + 96, 26),
                                      (x0 + 138, y0 + 70, 32),
                                      (x0 + 162, y0 + 44, 38))):
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                  fill=(96, 88, 84) if k % 2 else (120, 112, 106))
    # quadcopter drone in the sky
    dx, dy = x0 + w - 84, y0 + 40
    d.rectangle([dx - 22, dy - 6, dx + 22, dy + 6], fill=(30, 30, 34))
    d.ellipse([dx - 5, dy - 3, dx + 5, dy + 3], fill=(176, 48, 48))
    for ox, oy in ((-30, -14), (30, -14), (-30, 14), (30, 14)):
        d.line([(dx + ox - 12, dy + oy), (dx + ox + 12, dy + oy)],
               fill=(60, 60, 66), width=3)
        d.line([(dx, dy), (dx + ox, dy + oy)], fill=(60, 60, 66), width=2)
    # desert ground
    d.rectangle([x0, base, x0 + w, y0 + h], fill=(150, 108, 66))
    d.arc([x0 + 20, base + 8, x0 + 120, base + 26], 180, 360,
          fill=(120, 84, 50), width=2)
    d.arc([x0 + w - 140, base + 12, x0 + w - 40, base + 30], 180, 360,
          fill=(120, 84, 50), width=2)


def scene_parade(d, x0, y0, w, h):
    vgrad(d, (x0, y0, x0 + w, y0 + h), (214, 222, 232), (168, 184, 202))
    d.rectangle([x0, y0 + 70, x0 + 52, y0 + h], fill=(96, 104, 122))
    d.rectangle([x0 + w - 52, y0 + 46, x0 + w, y0 + h], fill=(88, 96, 116))
    for bx in (x0 + 8, x0 + w - 44):
        for wy in range(y0 + 84, y0 + h - 20, 22):
            d.rectangle([bx, wy, bx + 12, wy + 12], fill=(214, 220, 232))
    d.rectangle([x0, y0 + h - 42, x0 + w, y0 + h], fill=(70, 72, 78))
    d.line([(x0, y0 + h - 21), (x0 + w, y0 + h - 21)],
           fill=(220, 200, 80), width=3)
    # big balloon, sagging low on its ropes
    cx, cy = x0 + w // 2, y0 + 92
    d.ellipse([cx - 92, cy - 58, cx + 92, cy + 52], fill=(176, 48, 48))
    d.ellipse([cx - 92, cy - 58, cx + 92, cy + 52], outline=(120, 28, 28),
              width=3)
    d.ellipse([cx - 58, cy - 40, cx + 58, cy + 30], fill=(198, 74, 74))
    d.polygon([(cx - 92, cy + 20), (cx - 60, cy + 78), (cx - 30, cy + 30)],
              fill=(176, 48, 48))
    for hx in (cx - 120, cx - 40, cx + 40, cx + 120):
        d.line([(cx - 60 + (hx - cx) // 2, cy + 52), (hx, y0 + h - 42)],
               fill=(60, 56, 50), width=2)
        d.ellipse([hx - 6, y0 + h - 66, hx + 6, y0 + h - 54],
                  fill=(40, 40, 44))
        d.rectangle([hx - 5, y0 + h - 54, hx + 5, y0 + h - 42],
                    fill=(40, 40, 44))


# ------------------------------------------------------- small card icons

def icon_storm(d, x0, y0, w, h, tint):
    d.ellipse([x0 + 8, y0 + 8, x0 + 52, y0 + 34], fill=(120, 134, 152))
    d.ellipse([x0 + 30, y0 + 2, x0 + 74, y0 + 34], fill=(96, 112, 132))
    d.ellipse([x0 + 52, y0 + 12, x0 + 92, y0 + 36], fill=(120, 134, 152))
    d.rectangle([x0 + 8, y0 + 26, x0 + 92, y0 + 38], fill=(120, 134, 152))
    for rx in (x0 + 22, x0 + 46, x0 + 70):
        d.line([(rx, y0 + 44), (rx - 4, y0 + 58)], fill=(70, 110, 160),
               width=3)
    d.line([(x0 + 88, y0 + 40), (x0 + 80, y0 + 56), (x0 + 88, y0 + 56),
            (x0 + 78, y0 + 70)], fill=(250, 214, 90), width=4)


def icon_drone(d, x0, y0, w, h, tint):
    cx, cy = x0 + 50, y0 + 38
    d.rectangle([cx - 20, cy - 7, cx + 20, cy + 7], fill=(40, 40, 46))
    d.ellipse([cx - 6, cy - 4, cx + 6, cy + 4], fill=(176, 48, 48))
    for ox, oy in ((-32, -16), (32, -16), (-32, 16), (32, 16)):
        d.line([(cx + ox - 13, cy + oy), (cx + ox + 13, cy + oy)],
               fill=(70, 70, 78), width=3)
        d.line([(cx, cy), (cx + ox, cy + oy)], fill=(70, 70, 78), width=2)
    d.ellipse([cx - 3, cy + 10, cx + 3, cy + 16], fill=(60, 60, 66))


def icon_rubble(d, x0, y0, w, h, tint):
    # broken tower with a crack and drifting smoke
    d.polygon([(x0 + 18, y0 + 70), (x0 + 18, y0 + 26), (x0 + 38, y0 + 12),
               (x0 + 58, y0 + 26), (x0 + 58, y0 + 70)], fill=(150, 146, 138))
    d.polygon([(x0 + 38, y0 + 12), (x0 + 46, y0 + 34), (x0 + 38, y0 + 30),
               (x0 + 44, y0 + 52), (x0 + 36, y0 + 46)], fill=(96, 92, 86))
    d.rectangle([x0 + 62, y0 + 44, x0 + 88, y0 + 70], fill=(120, 116, 108))
    d.polygon([(x0 + 62, y0 + 44), (x0 + 76, y0 + 34), (x0 + 88, y0 + 44)],
              fill=(96, 92, 86))
    for wy in (y0 + 34, y0 + 50):
        d.rectangle([x0 + 26, wy, x0 + 34, wy + 6], fill=(60, 58, 54))
    d.ellipse([x0 + 66, y0 + 8, x0 + 84, y0 + 26], fill=(180, 176, 168))
    d.ellipse([x0 + 78, y0 + 2, x0 + 96, y0 + 20], fill=(200, 196, 188))


def icon_capitol(d, x0, y0, w, h, tint):
    cx = x0 + 50
    # dome
    d.pieslice([cx - 30, y0 + 8, cx + 30, y0 + 56], 180, 360,
               fill=(232, 232, 236))
    d.rectangle([cx - 32, y0 + 30, cx + 32, y0 + 38], fill=(200, 200, 208))
    d.rectangle([cx - 2, y0 + 2, cx + 2, y0 + 12], fill=(232, 232, 236))
    # columns and base
    for ox in (-28, -14, 0, 14, 28):
        d.rectangle([cx + ox - 4, y0 + 40, cx + ox + 4, y0 + 66],
                    fill=(232, 232, 236))
    d.rectangle([cx - 38, y0 + 66, cx + 38, y0 + 74], fill=(200, 200, 208))
    # flag
    d.line([(cx + 40, y0 + 18), (cx + 40, y0 + 40)], fill=(90, 90, 96),
           width=2)
    d.polygon([(cx + 40, y0 + 18), (cx + 58, y0 + 23), (cx + 40, y0 + 28)],
              fill=(176, 48, 48))


def icon_board(d, x0, y0, w, h, tint):
    # chessboard with a knight marker and a pawn
    sq = 15
    ox, oy = x0 + 14, y0 + 8
    for r in range(4):
        for c in range(4):
            col = (232, 232, 236) if (r + c) % 2 == 0 else (40, 40, 46)
            d.rectangle([ox + c * sq, oy + r * sq,
                         ox + (c + 1) * sq, oy + (r + 1) * sq], fill=col)
    d.rectangle([ox, oy, ox + 4 * sq, oy + 4 * sq], outline=(20, 20, 22),
                width=2)
    # white knight on a dark square
    kx, ky = ox + 2 * sq + 7, oy + 1 * sq + 7
    d.ellipse([kx - 6, ky - 6, kx + 6, ky + 6], fill=(250, 214, 90),
              outline=(20, 20, 22), width=2)
    d.text((kx - 4, ky - 8), "N", font=TAG_F, fill=(20, 20, 22))
    # black pawn
    px, py = ox + 1 * sq + 7, oy + 3 * sq + 7
    d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(30, 30, 34),
              outline=(232, 232, 236), width=1)


def icon_tanker(d, x0, y0, w, h, tint):
    # tanker hull listing to one side, waves below
    d.polygon([(x0 + 12, y0 + 34), (x0 + 88, y0 + 22), (x0 + 88, y0 + 48),
               (x0 + 24, y0 + 54)], fill=(140, 40, 36))
    d.rectangle([x0 + 16, y0 + 18, x0 + 84, y0 + 32], fill=(176, 52, 44))
    d.rectangle([x0 + 66, y0 + 8, x0 + 84, y0 + 20], fill=(232, 232, 236))
    d.line([(x0 + 74, y0 + 8), (x0 + 74, y0 + 2)], fill=(60, 60, 66),
           width=2)
    d.polygon([(x0 + 74, y0 + 2), (x0 + 86, y0 + 5), (x0 + 74, y0 + 8)],
              fill=(176, 48, 48))
    for k in range(2):
        yy = y0 + 58 + k * 9
        for xx in range(x0 + 6, x0 + 94, 22):
            d.arc([xx, yy, xx + 22, yy + 12], 180, 360,
                  fill=(210, 224, 238), width=3)


ICONS = {"storm": icon_storm, "drone": icon_drone, "rubble": icon_rubble,
         "capitol": icon_capitol, "board": icon_board, "tanker": icon_tanker}
SCENES = [scene_storm, scene_kuwait, scene_parade]
HERO_CAPS = [
    ("THANKSGIVING STORM", "600,000 without power on the East Coast"),
    ("STRIKE IN KUWAIT", "Two Italians killed; Iran denies it"),
    ("PARADE POSTPONED", "The 100th Macy's march — a first ever"),
]


def draw_masthead(d):
    d.rectangle([0, 0, W, 104], fill=NAVY)
    d.rectangle([0, 100, W, 104], fill=GOLD)
    centred(d, "THE WORLD TODAY", 12, MASTHEAD, (250, 248, 242))
    centred(d, "FRIDAY, 27 NOVEMBER 2026", 74, DATE_F, (214, 200, 150))


def draw_hero(sheet, d):
    top, h = 116, 276
    cw = (W - 2 * MARGIN - 2 * GAP) // 3
    for i, scene in enumerate(SCENES):
        x0 = MARGIN + i * (cw + GAP)
        tile = Image.new("RGB", (cw, h), PAPER)
        td = ImageDraw.Draw(tile)
        scene(td, 0, 0, cw, h)
        sheet.paste(tile, (x0, top))
        d.rectangle([x0, top, x0 + cw, top + h], outline=(30, 30, 34),
                    width=2)
        d.rectangle([x0, top + h - 64, x0 + cw, top + h],
                    fill=(12, 14, 20))
        d.text((x0 + 10, top + h - 58), HERO_CAPS[i][0], font=HERO_CAP,
               fill=(250, 214, 90))
        sub = wrap(d, HERO_CAPS[i][1], HERO_CAP2, cw - 20)[:2]
        cy = top + h - 36
        for line in sub:
            d.text((x0 + 10, cy), line, font=HERO_CAP2,
                   fill=(232, 232, 236))
            cy += 17


def draw_card(d, story, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=CARD, outline=CARD_EDGE,
                width=1)
    strip_h = 78
    tint = story["tint"]
    vgrad(d, (x0 + 1, y0 + 1, x0 + w - 1, y0 + strip_h),
          (min(255, tint[0] + 26), min(255, tint[1] + 26),
           min(255, tint[2] + 26)),
          (max(0, tint[0] - 18), max(0, tint[1] - 18),
           max(0, tint[2] - 18)))
    d.rounded_rectangle([x0 + w - 118, y0 + 6, x0 + w - 6, y0 + strip_h - 6],
                        radius=10, fill=(247, 245, 238))
    ICONS[story["art"]](d, x0 + w - 112, y0 + 2, 100, 74, tint)
    d.line([(x0 + 1, y0 + strip_h), (x0 + w - 1, y0 + strip_h)],
           fill=GOLD, width=2)
    # tag chip overlapping the strip's bottom edge, drawn over the rule
    label = story["tag"]
    chip_w = d.textlength(label, font=TAG_F) + 20
    chip_top = y0 + strip_h - 13
    d.rectangle([x0 + 12, chip_top, x0 + 12 + chip_w, chip_top + 26],
                fill=INK)
    d.text((x0 + 22, chip_top + 5), label, font=TAG_F, fill=(250, 248, 242))
    pad = 14
    tx = x0 + pad
    tw = w - 2 * pad
    cur = y0 + strip_h + 22
    for line in wrap(d, story["head"], HEAD_F, tw)[:2]:
        d.text((tx, cur), line, font=HEAD_F, fill=INK)
        cur += 24
    cur += 6
    for line in wrap(d, story["deck"], DECK_F, tw)[:3]:
        d.text((tx, cur), line, font=DECK_F, fill=GREY)
        cur += 20


def draw_grid(d):
    top = 404
    cw = (W - 2 * MARGIN - 2 * GAP) // 3
    ch, gap_y = 246, 12
    for i, story in enumerate(STORIES):
        row, col = divmod(i, 3)
        x0 = MARGIN + col * (cw + GAP)
        y0 = top + row * (ch + gap_y)
        draw_card(d, story, x0, y0, cw, ch)


def draw_weather(d):
    top, h = 920, 46
    d.rectangle([MARGIN, top, W - MARGIN, top + h], fill=TEAL)
    span = W - 2 * MARGIN
    cell = span // len(WEATHER)
    for i, (city, detail) in enumerate(WEATHER):
        left = MARGIN + i * cell
        d.text((left + 12, top + 5), city, font=WX_F, fill=(250, 214, 90))
        d.text((left + 12, top + 25), detail, font=WX_D,
               fill=(232, 238, 240))
        if i:
            d.line([(left - 2, top + 6), (left - 2, top + h - 6)],
                   fill=(90, 130, 138), width=1)


def draw_footer(d):
    d.text((MARGIN, 978), FOOTER, font=FOOT_F, fill=GREY)


def build():
    sheet = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(sheet)
    draw_masthead(d)
    draw_hero(sheet, d)
    draw_grid(d)
    draw_weather(d)
    draw_footer(d)
    sheet.save(TARGET, "PNG", optimize=True)
    print(f"wrote {TARGET}: {os.path.getsize(TARGET)} bytes")


if __name__ == "__main__":
    build()
