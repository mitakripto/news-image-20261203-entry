"""Compose the v3 cartoon front page for news-image-20261203.

Written fresh for the v3 round at Mita's request: she loved the
cartoon illustrations but not the v2b newspaper layout, so this
page takes its structure from the board's top 3 (29-31 stories,
scene-led, lighter page) instead of the dense broadsheet grid.
Slim masthead, one wide cartoon hero with a bold side block, a
two-up tier, two rows of pictured tiles, a compact numbers rail,
large-type one-line briefs and an honest date-check footer.
Every story comes from the audited-clean v2b set; all wording is
typeset here and the cartoon scenes carry no text of their own.

Rendered at twice final size, then downscaled to 1024x1024.
Deterministic: same inputs, same bytes.
"""

import os
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
SCENES = os.path.join(HERE, "scenes")
OUT = os.path.join(HERE, "..", "entry-v3-raw.png")

S = 2
W = 1024 * S
H = 1024 * S

PAPER = (250, 244, 229)
CARD = (255, 251, 242)
INK = (24, 26, 34)
NAVY = (18, 38, 66)
RED = (186, 46, 34)
TEAL = (16, 92, 102)
GOLD = (196, 132, 30)
GREY = (94, 92, 86)
SKY = (214, 234, 240)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_IT = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

_cache = {}


def F(path, size):
    key = (path, size * S)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size * S)
    return _cache[key]


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width * S:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, text, font, fill, width, leading, max_lines=None):
    lines = wrap(draw, text, font, width)
    if max_lines:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x * S, y * S), line, font=font, fill=fill)
        y += leading
    return y


def paste_cover(canvas, name, x, y, w, h):
    im = Image.open(os.path.join(SCENES, name)).convert("RGB")
    im = ImageOps.fit(im, (int(w * S), int(h * S)), Image.LANCZOS)
    canvas.paste(im, (int(x * S), int(y * S)))


def frame(draw, x, y, w, h, width=3, fill=INK):
    draw.rectangle([x * S, y * S, (x + w) * S, (y + h) * S],
                   outline=fill, width=width * S)


NUMBERS = [
    ("2.05°C", "NOV HEAT RECORD"),
    ("850", "INDIA'S CEILING"),
    ("177-65", "RAJYA SABHA VOTE"),
    ("224", "LOST OFF MAURITANIA"),
    ("395", "ABOARD THE BOAT"),
    ("$96", "BRENT, 3RD DAY UP"),
    ("419-4", "HOUSE EPSTEIN VOTE"),
    ("144+", "STRIKES ON CLINICS"),
]

HERO = dict(
    img="kyiv.jpg", kick="KYIV, UKRAINE - WAR",
    head="MALL HIT ON THIRD DAY OF RAIDS",
    body="A Russian strike tore into the Oasis mall in Obolon "
         "before 9am: 4 killed, 12 wounded. Wednesday's toll "
         "rose to 24 killed, 90 hurt.",
    why="WHY IT MATTERS: daylight strikes on civilian Kyiv, "
        "three days running.")

DUO = [
    dict(img="kim.jpg", kick="BEIJING > TIANJIN - DIPLOMACY",
         head="KIM ENDS FIRST STATE VISIT TO CHINA",
         body="Kim Jong Un toured Tianjin's port, then headed home "
              "by armoured train. Beijing: the visit has concluded; "
              "readouts omit denuclearisation."),
    dict(img="climate.jpg", kick="THE PLANET - CLIMATE",
         head="NOVEMBER: FIRST MONTH PAST 2°C",
         body="November averaged +2.05°C on pre-industrial levels "
              "(Copernicus, preliminary) - first month ever over "
              "2°C, beating the old record by 0.27°C."),
]

TILES = [
    dict(img="india.jpg", kick="NEW DELHI - POLITICS",
         head="INDIA VOTES AN 850-SEAT PARLIAMENT",
         cap="Rajya Sabha passes delimitation 177-65; 33% of seats for women"),
    dict(img="mauritania.jpg", kick="NOUADHIBOU - MIGRATION",
         head="224 LOST OFF MAURITANIA",
         cap="Senegal boat sank 1 Dec; toll confirmed today (BBC): 224 of 395"),
    dict(img="seoul.jpg", kick="SEOUL - COURTS",
         head="EX-FIRST LADY'S 5 YEARS UPHELD",
         cap="Kim Keon Hee's term for luxury gifts is finalised by the top court"),
    dict(img="markets.jpg", kick="HORMUZ - MARKETS",
         head="OIL CLIMBS, GOLD JUMPS, BITCOIN SLIDES",
         cap="Brent nears $96; gold +2% near $3,680; Bitcoin sank under $56,000"),
    dict(img="capitol.jpg", kick="WASHINGTON - US",
         head="EPSTEIN ACT II REACHES TRUMP'S DESK",
         cap="Senate unanimous, House 419-4 (Senate vote 2 Dec, labelled)"),
    dict(img="ethiopia.jpg", kick="ADDIS ABABA - ETHIOPIA",
         head="ETHIOPIA TURNS PRESIDENTIAL",
         cap="Lawmakers approve a presidential system; Abiy to become president"),
    dict(img="ohio.jpg", kick="OHIO - US",
         head="OHIO RECOUNT BEGINS",
         cap="2,567 uncounted ballots found; a House race flips, recount opens"),
    dict(img="norway.jpg", kick="UK - DEFENCE",
         head="NORWAY PICKS UK HELICOPTERS",
         cap="UK-built helicopters chosen to fly from Norway's new frigates"),
]

BRIEFS = [
    ("US", "Nvidia's Jensen Huang grilled by senators over China chip access"),
    ("US", "Trump: rates should fall - Warsh phoned him 'just to say hello'"),
    ("TECH", "STMicro to buy Portugal's PICadvanced for AI photonics"),
    ("EUROPE", "Denmark to join France's nuclear-deterrence initiative"),
    ("FRANCE", "Poverty hits a 20-year high: 5.6 million in metro France"),
    ("GERMANY", "Berlin warns Putin after strike damaged embassy in Kyiv"),
    ("EUROZONE", "Producer prices leap 13.1% in a year - Eurostat"),
    ("ISRAEL", "Eisenkot's bid to oust Netanyahu back on track"),
    ("LEBANON", "Protesters block Beirut roads as Hezbollah case goes to court"),
    ("CHINA", "RatingDog services PMI 51.4 for November, beating forecast"),
    ("MYANMAR", "Reuters: junta made 144+ airstrikes on hospitals, schools"),
    ("BANGLADESH", "Ex-PM Hasina says return delayed by extradition row"),
    ("HAITI", "New public hospital opens after gang violence shut the main one"),
    ("VENEZUELA", "Gonzalez lands in Caracas, ending two years of exile"),
    ("BRAZIL", "Industrial output slips 0.2% in October - IBGE"),
    ("FIJI", "Australia commits FJ$4m-plus to drought response, handed in Suva"),
    ("WMO", "El Nino to peak Dec-Jan: ~100% chance it lasts through March"),
    ("OMAHA", "Tributes pour in for Warren Buffett, 96 (died 1 Dec, labelled)"),
]

TOTAL = 1 + len(DUO) + len(TILES) + len(BRIEFS)


M = 22            # page margin
CW = 1024 - 2 * M  # content width


def masthead(page, draw):
    draw.rectangle([0, 0, W, 64 * S], fill=NAVY)
    title = "THE WORLD IN ONE DAY"
    f = F(SERIF, 37)
    tw = draw.textlength(title, font=f) / S
    draw.text(((1024 - tw) / 2 * S, 8 * S), title, font=f,
              fill=(255, 246, 224))
    sub = ("THURSDAY 3 DECEMBER 2026  -  %d STORIES  -  "
           "EVERY LINE DATED, SOURCED AND CHECKED" % TOTAL)
    f2 = F(SANS, 13.5)
    tw2 = draw.textlength(sub, font=f2) / S
    draw.text(((1024 - tw2) / 2 * S, 68 * S), sub, font=f2, fill=RED)
    draw.line([M * S, 90 * S, (M + CW) * S, 90 * S], fill=INK, width=3 * S)


def numbers_rail(page, draw, y):
    n = len(NUMBERS)
    gap = 8
    w = (CW - gap * (n - 1)) / n
    for i, (big, small) in enumerate(NUMBERS):
        x = M + i * (w + gap)
        draw.rectangle([x * S, y * S, (x + w) * S, (y + 34) * S],
                       fill=(255, 246, 224), outline=GOLD, width=2 * S)
        fb = F(SANS, 17)
        tw = draw.textlength(big, font=fb) / S
        draw.text(((x + (w - tw) / 2) * S, (y + 1) * S), big,
                  font=fb, fill=NAVY)
        fs = F(SANS, 7.2)
        tw2 = draw.textlength(small, font=fs) / S
        draw.text(((x + (w - tw2) / 2) * S, (y + 21) * S), small,
                  font=fs, fill=GREY)
    return y + 42


def hero(page, draw, y):
    h = 230
    draw.rectangle([M * S, y * S, (M + CW) * S, (y + h) * S], fill=CARD)
    paste_cover(page, HERO["img"], M, y, 596, h)
    frame(draw, M, y, 596, h)
    bx = M + 612
    bw = CW - 612 - 14
    draw.rectangle([bx * S - 8 * S, y * S, (M + CW) * S, (y + h) * S],
                   fill=NAVY)
    yy = block(draw, bx, y + 12, HERO["kick"], F(SANS, 13), GOLD, bw, 16)
    yy = block(draw, bx, yy + 4, HERO["head"], F(SERIF, 24),
               (255, 246, 224), bw, 28)
    yy = block(draw, bx, yy + 6, HERO["body"], F(SANS_R, 13.5),
               (232, 238, 246), bw, 17.5)
    block(draw, bx, yy + 6, HERO["why"], F(SERIF_IT, 12),
          (255, 214, 150), bw, 15.5)
    frame(draw, M, y, CW, h)
    return y + h + 8


def duo(page, draw, y):
    h = 166
    gap = 12
    w = (CW - gap) / 2
    for i, item in enumerate(DUO):
        x = M + i * (w + gap)
        paste_cover(page, item["img"], x, y, w, 92)
        frame(draw, x, y, w, 92)
        yy = block(draw, x + 2, y + 97, item["kick"], F(SANS, 11),
                   RED, w - 4, 13)
        yy = block(draw, x + 2, yy + 1, item["head"], F(SERIF, 18.5),
                   INK, w - 4, 21, max_lines=1)
        block(draw, x + 2, yy + 2, item["body"], F(SANS_R, 11.5),
              GREY, w - 4, 14.5, max_lines=2)
    return y + h + 6


def tiles(page, draw, y):
    rows = [TILES[:4], TILES[4:]]
    gap = 10
    w = (CW - gap * 3) / 4
    for row in rows:
        for i, t in enumerate(row):
            x = M + i * (w + gap)
            paste_cover(page, t["img"], x, y, w, 64)
            frame(draw, x, y, w, 64)
            yy = block(draw, x + 2, y + 68, t["kick"], F(SANS, 10),
                       TEAL, w - 4, 12)
            yy = block(draw, x + 2, yy, t["head"], F(SANS, 13),
                       INK, w - 4, 15.5, max_lines=2)
            block(draw, x + 2, yy, t["cap"], F(SANS_R, 10.5),
                  GREY, w - 4, 12.5, max_lines=2)
        y += 138
    return y


def briefs(page, draw, y):
    draw.line([M * S, y * S, (M + CW) * S, y * S], fill=INK, width=3 * S)
    draw.text((M * S, (y + 5) * S),
              "AROUND THE WORLD IN %d BRIEFS" % len(BRIEFS),
              font=F(SANS, 15), fill=NAVY)
    y += 26
    half = (len(BRIEFS) + 1) // 2
    cols = [BRIEFS[:half], BRIEFS[half:]]
    colw = (CW - 24) / 2
    for ci, col in enumerate(cols):
        x = M + ci * (colw + 24)
        yy = y
        for tag, text in col:
            draw.text((x * S, yy * S), tag, font=F(SANS, 12), fill=RED)
            tw = draw.textlength(tag + " ", font=F(SANS, 12)) / S
            block(draw, x + tw, yy, text, F(SANS_R, 12), INK,
                  colw - tw, 14.5, max_lines=1)
            yy += 15
    return y + half * 15 + 4


def footer(page, draw, y):
    draw.line([M * S, y * S, (M + CW) * S, y * S], fill=INK, width=2 * S)
    txt = ("DATE CHECK: every story here is a Thu 3 Dec 2026 event, "
           "release or ruling, except three labelled in place: the "
           "Mauritania boat sank 1 Dec (toll confirmed 3 Dec); Warren "
           "Buffett died 1 Dec (tributes 3 Dec); the Epstein bill "
           "passed the Senate 2 Dec (it reached Trump's desk 3 Dec).")
    block(draw, M, y + 4, txt, F(SANS_R, 10.5), GREY, CW, 12.5)


def main():
    page = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(page)
    masthead(page, draw)
    y = numbers_rail(page, draw, 98)
    y = hero(page, draw, y)
    y = duo(page, draw, y)
    y = tiles(page, draw, y)
    y = briefs(page, draw, y)
    footer(page, draw, y)
    page = page.resize((1024, 1024), Image.LANCZOS)
    # Flat cartoon colours quantize cleanly; a 256-colour palette
    # keeps the PNG far under the 1 MiB gate with no visible loss.
    page = page.quantize(colors=256, method=Image.MEDIANCUT)
    page.save(OUT, optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
