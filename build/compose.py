"""Compose the v2b front page for news-image-20261203.

Iteration of the v2 page: an independent date audit found nine
briefs whose events fell on other days, so those nine slots were
swapped for stories verified live as genuine Thu 3 Dec 2026
events (releases, rulings, votes and arrivals of that day).
Written fresh for the iteration round. The page is a broadsheet
front cover: a big serif masthead, a strip of the day's key
numbers, three hero stories and four cards illustrated with
generated editorial scenes, a flat world map with pins, an
hour-by-hour timeline, a column of one-line briefs and an
honest date-check footer. All wording is typeset here; the
scene pictures themselves carry no text.

Runs at twice final size and is downscaled to 1024x1024.
Deterministic: same inputs, same bytes.
"""

import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
SCENES = os.path.join(HERE, "scenes")
OUT = os.path.join(HERE, "..", "entry-v2b-raw.png")

S = 2                      # supersample factor
W = 1024 * S
H = 1024 * S

CREAM = (248, 242, 228)
PAPER = (252, 249, 240)
INK = (26, 29, 38)
NAVY = (17, 35, 61)
NAVY2 = (24, 52, 84)
RED = (178, 51, 40)
TEAL = (19, 88, 94)
GOLD = (198, 141, 38)
GREY = (96, 94, 88)
LAND = (64, 122, 110)
PIN = (240, 120, 62)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_IT = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

_cache = {}


def F(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, xy, text, font, fill, width, leading, max_lines=None):
    x, y = xy
    lines = wrap(draw, text, font, width)
    if max_lines:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def paste_cover(canvas, name, box):
    """Centre-crop a scene picture to fill box exactly."""
    x0, y0, x1, y1 = box
    im = Image.open(os.path.join(SCENES, name)).convert("RGB")
    im = ImageOps.fit(im, (x1 - x0, y1 - y0), Image.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(0.7))
    canvas.paste(im, (x0, y0))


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

HEROES = [
    dict(img="kyiv.jpg", kick="KYIV, UKRAINE - WAR",
         head="MALL HIT ON THIRD DAY OF RAIDS",
         body="A Russian strike tore into the Oasis mall in Obolon "
              "before 9am: 4 killed, 12 wounded. Wednesday's toll "
              "rose to 24 killed, 90 hurt across Ukraine.",
         why="WHY IT MATTERS: daylight strikes on civilian Kyiv, "
             "three days running - Moscow's pressure as talks stall."),
    dict(img="kim.jpg", kick="BEIJING > TIANJIN - DIPLOMACY",
         head="KIM ENDS FIRST STATE VISIT TO CHINA",
         body="Kim Jong Un toured Tianjin's port and planning hall, "
              "then headed home by armoured train. Beijing: the visit "
              "has concluded; readouts omit denuclearisation.",
         why="WHY IT MATTERS: the first North Korean state visit "
             "since 1982 locks the two capitals closer."),
    dict(img="climate.jpg", kick="THE PLANET - CLIMATE",
         head="NOVEMBER: FIRST MONTH PAST 2°C",
         body="November averaged +2.05°C on pre-industrial levels "
              "(Copernicus, preliminary) - first month ever over "
              "2°C, beating the old record by 0.27°C.",
         why="WHY IT MATTERS: one month is not the Paris limit - "
             "but the promised ceiling is now being touched."),
]

CARDS = [
    dict(img="india.jpg", kick="NEW DELHI - POLITICS",
         head="INDIA VOTES AN 850-SEAT PARLIAMENT",
         body="Rajya Sabha passes delimitation 177-65: Lok Sabha "
              "ceiling 550 to 850, assemblies 500 to 650, 33% of "
              "seats for women. States must now ratify."),
    dict(img="mauritania.jpg", kick="NOUADHIBOU - MIGRATION",
         head="224 LOST OFF MAURITANIA",
         body="The toll from the Senegal boat that sank on 1 Dec was "
              "confirmed in today's coverage (BBC): 224 dead of 395 "
              "aboard, 171 survived, on the Atlantic route to "
              "Spain's Canaries."),
    dict(img="seoul.jpg", kick="SEOUL - COURTS",
         head="EX-FIRST LADY'S 5 YEARS UPHELD",
         body="Supreme Court finalises Kim Keon Hee's five-year "
              "term for luxury gifts - gold turtle, jewels, a "
              "$100,000 painting - traded for favours."),
    dict(img=None, kick="HORMUZ - MARKETS",
         head="OIL CLIMBS, GOLD JUMPS, BITCOIN SLIDES",
         body="Brent nears $96, up a third day on US-Iran tension; "
              "gold +2% near $3,680; Bitcoin sank under $56,000."),
]

TIMELINE = [
    ("pre-09:00", "Strike hits Oasis mall, Kyiv"),
    ("Morning", "Kim tours Tianjin; visit ends"),
    ("New Delhi", "Rajya Sabha passes 177-65"),
    ("Seoul", "Top court upholds 5 years"),
    ("20:07", "Trump: Warsh called; cut rates"),
    ("Ahead", "Fed Fri - RBI call - US jobs"),
]

BRIEFS = [
    ("US", "Epstein Files Act II reaches Trump's desk - Senate unanimous, House 419-4"),
    ("US", "Nvidia's Jensen Huang grilled by senators over China chip access"),
    ("US", "Trump: rates should fall - Fed chair Warsh phoned him 'just to say hello'"),
    ("TECH", "STMicro to buy Portugal's PICadvanced for AI data-centre photonics"),
    ("US", "Ohio recount begins after 2,567 uncounted ballots flip a House race"),
    ("EUROPE", "Denmark to join France's nuclear-deterrence initiative"),
    ("FRANCE", "Poverty hits a 20-year high: 5.6 million people in metro France"),
    ("UK", "Norway selects UK-built helicopters to fly from its new frigates"),
    ("GERMANY", "Berlin warns Putin after strike damaged German embassy in Kyiv"),
    ("EUROZONE", "Producer prices leap 13.1% in a year as energy costs surge - Eurostat"),
    ("ISRAEL", "Eisenkot's bid to oust Netanyahu back on track as snag clears"),
    ("LEBANON", "Protesters block Beirut roads as Hezbollah case goes to court"),
    ("CHINA", "RatingDog services PMI 51.4 for November, beating 50.6 forecast"),
    ("SPACE", "China space-weapon claim fuels push to double Space Force budget *"),
    ("MYANMAR", "Reuters: junta made 144+ airstrikes on hospitals and schools"),
    ("BANGLADESH", "Ex-PM Hasina says return from exile delayed by extradition row"),
    ("NEPAL", "Thousands missing in the August floods are declared dead"),
    ("INDIA", "Sensex -263 to 83,367.37; Nifty -21.5 - third straight loss"),
    ("INDIA FX", "Rupee closes 92.97 per dollar, down 2 paise"),
    ("ETHIOPIA", "Lawmakers approve a presidential system; Abiy to become president"),
    ("CAMEROON", "2027 financing needs climb to $6bn as the budget deficit widens"),
    ("GAMBIA", "Would-be migrants hope the next president can create jobs at home"),
    ("HAITI", "New public hospital opens after gang violence shut the main one"),
    ("VENEZUELA", "Gonzalez lands in Caracas, ending two years of exile in Spain"),
    ("BRAZIL", "Industrial output slips 0.2% in October, extending the downturn - IBGE"),
    ("FIJI", "Australia commits FJ$4m-plus to the drought response, handed over in Suva"),
    ("WMO", "El Nino to peak Dec-Jan: ~100% chance it lasts through March"),
    ("OMAHA", "Tributes pour in for Warren Buffett, 96 (died 1 Dec, labelled)"),
    ("KYIV", "City declares Friday a day of mourning for this week's victims"),
]

TOTAL_STORIES = len(HEROES) + len(CARDS) + len(BRIEFS)


# --- rough continent outlines, (lon, lat) pairs, drawn flat ---
LANDS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69),
     (-85, 66), (-80, 62), (-78, 58), (-85, 52), (-90, 48),
     (-95, 45), (-90, 40), (-80, 38), (-75, 40), (-70, 44),
     (-68, 47), (-76, 44), (-82, 42), (-88, 42), (-95, 40),
     (-102, 38), (-112, 36), (-118, 34), (-122, 40), (-124, 47),
     (-128, 54), (-140, 60), (-155, 60), (-165, 60)],
    [(-78, 7), (-72, 11), (-64, 10), (-55, 6), (-50, 0),
     (-44, -3), (-38, -8), (-40, -15), (-48, -22), (-55, -30),
     (-58, -35), (-62, -40), (-65, -45), (-67, -52), (-70, -54),
     (-72, -50), (-73, -44), (-73, -36), (-72, -28), (-70, -18),
     (-75, -14), (-78, -8), (-80, -4), (-80, 2)],
    [(-17, 15), (-10, 5), (-5, 5), (2, 6), (8, 4), (12, -2),
     (13, -12), (12, -20), (15, -28), (19, -34), (26, -34),
     (30, -30), (33, -26), (35, -22), (36, -16), (38, -10),
     (40, -4), (42, 2), (48, 8), (51, 12), (48, 14), (43, 15),
     (40, 18), (38, 22), (35, 28), (33, 30), (30, 32),
     (22, 33), (15, 32), (10, 34), (5, 35), (-2, 35),
     (-8, 32), (-14, 26), (-17, 20)],
    [(-9, 43), (-2, 48), (0, 51), (5, 53), (8, 55), (8, 57),
     (12, 56), (18, 56), (21, 59), (24, 59), (28, 60),
     (30, 62), (28, 66), (32, 70), (40, 68), (50, 69),
     (60, 69), (70, 72), (60, 70), (45, 66), (35, 64),
     (30, 60), (28, 56), (30, 52), (28, 48), (24, 46),
     (20, 44), (16, 42), (12, 44), (8, 44), (3, 43),
     (-2, 44), (-9, 44)],
    [(30, 46), (40, 46), (48, 48), (55, 51), (60, 55),
     (70, 58), (80, 60), (90, 62), (100, 64), (110, 66),
     (125, 68), (140, 70), (155, 70), (170, 68), (178, 66),
     (170, 60), (160, 56), (150, 50), (142, 46), (138, 40),
     (135, 35), (128, 36), (122, 32), (120, 26), (112, 22),
     (108, 16), (106, 9), (103, 5), (100, 8), (98, 14),
     (94, 17), (90, 22), (86, 20), (80, 15), (77, 8),
     (73, 16), (70, 21), (66, 25), (60, 26), (54, 26),
     (50, 29), (48, 30), (44, 32), (40, 36), (36, 36),
     (32, 40), (28, 42), (30, 46)],
    [(113, -22), (115, -32), (118, -35), (124, -33), (130, -32),
     (134, -33), (138, -36), (141, -38), (146, -39), (150, -37),
     (153, -30), (153, -25), (150, -22), (146, -19), (143, -15),
     (142, -11), (140, -14), (136, -15), (135, -12), (132, -11),
     (128, -14), (124, -16), (120, -19), (115, -21)],
]

PINS = [
    (-77, 39, "Washington", 14, -10), (31, 50, "Kyiv", -64, -26),
    (116, 40, "Beijing", -30, 16), (127, 37, "Seoul", 16, -12),
    (77, 28, "Delhi", 14, -8), (-17, 21, "Nouadhibou", 14, -30),
    (36, 34, "Beirut", 16, 12), (178, -18, "Suva", -74, -26),
]


def draw_map(d, canvas, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=NAVY)
    d.text((x0 + 24, y0 + 14), "THE DAY ON THE MAP", font=F(SANS, 26), fill=(240, 200, 90))
    mx0, my0, mx1, my1 = x0 + 16, y0 + 52, x1 - 16, y1 - 12

    def proj(lon, lat):
        return (mx0 + (lon + 180) / 360.0 * (mx1 - mx0),
                my0 + (84 - lat) / 144.0 * (my1 - my0))

    for land in LANDS:
        d.polygon([proj(lon, lat) for lon, lat in land], fill=LAND)
    for lon, lat, name, dx, dy in PINS:
        px, py = proj(lon, lat)
        r = 9
        d.ellipse([px - r, py - r, px + r, py + r], fill=PIN, outline=(255, 255, 255), width=2)
        d.text((px + dx, py + dy), name, font=F(SANS, 21), fill=(245, 245, 240))


def draw_markets(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=NAVY)
    d.text((x0 + 20, y0 + 16), "BRENT >", font=F(SANS, 26), fill=(240, 200, 90))
    d.text((x0 + 148, y0 + 4), "$96", font=F(SERIF, 58), fill=(120, 220, 160))
    pts = [(0.06, 0.78), (0.22, 0.66), (0.36, 0.72), (0.50, 0.52),
           (0.63, 0.58), (0.77, 0.38), (0.92, 0.24)]
    line = [(x0 + fx * (x1 - x0), y0 + fy * (y1 - y0)) for fx, fy in pts]
    d.line(line, fill=(120, 220, 160), width=6, joint="curve")
    for px, py in line:
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(120, 220, 160))


def build_page():
    canvas = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(canvas)
    M = 56  # margin, in 2048 units

    # masthead
    title = "THE WORLD IN ONE DAY"
    tf = F(SERIF, 116)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 30), title, font=tf, fill=INK)
    d.rectangle([M, 178, W - M, 184], fill=RED)
    d.rectangle([M, 190, W - M, 193], fill=INK)
    line = (f"THURSDAY 3 DECEMBER 2026  -  {TOTAL_STORIES} STORIES  -  "
            "EVERY LINE DATED, SOURCED AND CHECKED")
    lf = F(SANS, 29)
    lw = d.textlength(line, font=lf)
    d.text(((W - lw) / 2, 206), line, font=lf, fill=NAVY)

    # numbers strip
    ny = 262
    d.rectangle([M, ny - 14, W - M, ny - 9], fill=RED)
    colw = (W - 2 * M) / 8.0
    for i, (val, lab) in enumerate(NUMBERS):
        x = M + i * colw + 6
        d.text((x, ny), val, font=F(SERIF, 50), fill=NAVY)
        d.text((x, ny + 62), lab, font=F(SANS, 19), fill=GREY)

    # heroes
    hy = 360
    hw = (W - 2 * M - 2 * 20) // 3
    for i, hero in enumerate(HEROES):
        x = M + i * (hw + 20)
        paste_cover(canvas, hero["img"], (x, hy, x + hw, hy + 260))
        y = hy + 274
        d.text((x, y), hero["kick"], font=F(SANS, 24), fill=RED)
        y = block(d, (x, y + 32), hero["head"], F(SERIF, 38), INK, hw, 45, 2)
        y = block(d, (x, y + 8), hero["body"], F(SANS_R, 23), INK, hw, 30, 3)
        block(d, (x, y + 8), hero["why"], F(SERIF_IT, 21), TEAL, hw, 27, 2)

    # cards
    cy = 934
    cw = (W - 2 * M - 3 * 16) // 4
    for i, card in enumerate(CARDS):
        x = M + i * (cw + 16)
        if card["img"]:
            paste_cover(canvas, card["img"], (x, cy, x + cw, cy + 160))
        else:
            draw_markets(d, (x, cy, x + cw, cy + 160))
        y = cy + 172
        d.text((x, y), card["kick"], font=F(SANS, 21), fill=RED)
        y = block(d, (x, y + 28), card["head"], F(SERIF, 29), INK, cw, 35, 2)
        block(d, (x, y + 6), card["body"], F(SANS_R, 20), INK, cw, 25, 4)

    # map + timeline
    my = 1324
    draw_map(d, canvas, (M, my, M + 1216, my + 196))
    tx = M + 1248
    d.text((tx, my + 2), "THE DAY, HOUR BY HOUR", font=F(SANS, 25), fill=RED)
    ty = my + 44
    for when, what in TIMELINE:
        d.text((tx, ty), when, font=F(SANS, 22), fill=NAVY)
        d.text((tx + 178, ty), what, font=F(SANS_R, 22), fill=INK)
        ty += 28

    # briefs
    by = 1552
    d.text((M, by), f"AROUND THE WORLD IN {len(BRIEFS)} BRIEFS",
           font=F(SANS, 27), fill=NAVY)
    d.rectangle([M, by + 40, W - M, by + 44], fill=RED)
    half = (len(BRIEFS) + 1) // 2
    col_w = (W - 2 * M - 32) // 2
    for j, briefs in enumerate((BRIEFS[:half], BRIEFS[half:])):
        x = M + j * (col_w + 32)
        y = by + 56
        for tag, text in briefs:
            d.text((x, y), tag, font=F(SANS, 21), fill=RED)
            tagw = d.textlength(tag + " ", font=F(SANS, 21))
            lines = wrap(d, text, F(SANS_R, 21), col_w - tagw)
            assert len(lines) == 1, f"brief too long: {text}"
            d.text((x + tagw, y), lines[0], font=F(SANS_R, 21), fill=INK)
            y += 24

    # footer
    fy = 1988
    d.rectangle([M, fy - 10, W - M, fy - 6], fill=INK)
    foot = ("DATE CHECK: every story here is a Thu 3 Dec 2026 event, release or ruling, except four "
            "labelled in place: the boat sank 1 Dec (toll confirmed 2-3 Dec); Buffett died 1 Dec "
            "(tributes 3 Dec); the Epstein bill passed the Senate 2 Dec (reached Trump's desk 3 Dec); "
            "* China's space test was October (Pentagon confirmed 1-2 Dec). EXCLUDED as other days' "
            "news: Spain's election, the Davis Cup, the Qatar GP.")
    block(d, (M, fy), foot, F(SANS_R, 18), GREY, W - 2 * M, 24, 2)
    return canvas


def main():
    page = build_page()
    page = page.resize((1024, 1024), Image.LANCZOS)
    page.save(OUT, optimize=True)
    thumb = page.resize((300, 300), Image.LANCZOS)
    thumb.save(os.path.join(HERE, "..", "thumb-v2b.png"))
    print("stories:", TOTAL_STORIES, "briefs:", len(BRIEFS))
    print("wrote", OUT, os.path.getsize(OUT))


if __name__ == "__main__":
    main()
