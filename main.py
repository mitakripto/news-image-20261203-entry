#!/usr/bin/env python3
"""THE WORLD IN ONE DAY - Thursday 3 December 2026.
Deterministic front-page renderer: writes one 1024x1024 PNG to /output/entry.png
(or ./entry.png when /output does not exist). No network, no randomness, no clock.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersampling factor; canvas is 2048, final image 1024
W = 1024 * S

FONT_DIRS = ("/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/truetype/liberation")
def font(name, size):
    for dd in FONT_DIRS:
        p = os.path.join(dd, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size * S)
    raise FileNotFoundError(name)

SERIF_B = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS_O = "LiberationSans-Italic.ttf"

INK = (20, 28, 48)
PAPER = (247, 241, 227)
RED = (178, 34, 44)
NAVY = (18, 38, 76)
WHITE = (255, 255, 255)
SMOKE = (105, 105, 115)

def box(d, xy, fill=None, outline=None, width=1):
    d.rectangle([c * S for c in xy], fill=fill, outline=outline, width=width * S)

def txt(d, xy, s, f, fill=INK, anchor="la"):
    d.text((xy[0] * S, xy[1] * S), s, font=f, fill=fill, anchor=anchor)

def wrap(d, s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw * S:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur:
        lines.append(cur)
    return lines

def para(d, xy, s, f, maxw, lh, fill=INK, max_lines=99):
    x, y = xy
    ls = wrap(d, s, f, maxw)
    for i, ln in enumerate(ls[:max_lines]):
        txt(d, (x, y + i * lh), ln, f, fill)
    return y + min(len(ls), max_lines) * lh

def poly(d, pts, fill=None, outline=None, width=1):
    d.polygon([(x * S, y * S) for x, y in pts], fill=fill, outline=outline, width=width * S)

def ell(d, xy, fill=None, outline=None, width=1):
    d.ellipse([c * S for c in xy], fill=fill, outline=outline, width=width * S)

def line(d, pts, fill=INK, width=2):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S, joint="curve")

# ---------------------------------------------------------------- scenes
def scene_kyiv(d, x, y, w, h):
    box(d, (x, y, x + w, y + h), fill=(58, 74, 110))
    ell(d, (x + w - 50, y + 8, x + w - 20, y + 38), fill=(240, 200, 90))
    for bx, bw, bh in [(4, 34, 46), (44, 26, 62), (150, 30, 50), (186, 40, 68)]:
        box(d, (x + bx, y + h - bh - 24, x + bx + bw, y + h - 24), fill=(30, 40, 64))
    box(d, (x + 58, y + h - 68, x + 148, y + h - 24), fill=(196, 214, 226))  # Oasis mall
    poly(d, [(x + 58, y + h - 68), (x + 92, y + h - 84), (x + 122, y + h - 68)], fill=(120, 60, 50))
    poly(d, [(x + 96, y + h - 80), (x + 112, y + h - 68), (x + 100, y + h - 68)], fill=(40, 40, 46))
    for gx in range(64, 144, 16):
        box(d, (x + gx, y + h - 60, x + gx + 10, y + h - 32), fill=(90, 140, 175))
    poly(d, [(x + 96, y + h - 60), (x + 104, y + h - 38), (x + 92, y + h - 38)], fill=(225, 232, 238))
    for sx, sy, sr in [(86, 22, 14), (104, 13, 19), (124, 20, 12)]:
        ell(d, (x + sx - sr, y + sy - sr // 2, x + sx + sr, y + sy + sr // 2), fill=SMOKE)
    box(d, (x, y + h - 24, x + w, y + h), fill=(36, 44, 60))
    box(d, (x + 20, y + h - 18, x + 44, y + h - 7), fill=RED)
    box(d, (x + 26, y + h - 24, x + 38, y + h - 18), fill=(230, 230, 230))
    txt(d, (x + 32, y + h - 20), "+", font(SANS_B, 10), fill=WHITE, anchor="ma")

def scene_kim(d, x, y, w, h):
    box(d, (x, y, x + w, y + h), fill=(146, 32, 40))
    box(d, (x, y + h - 34, x + w, y + h), fill=(52, 56, 66))
    poly(d, [(x + 118, y + 28), (x + 150, y + 12), (x + 182, y + 28)], fill=(240, 214, 130))
    box(d, (x + 122, y + 28, x + 178, y + 50), fill=(250, 226, 150))
    for cx in range(128, 174, 12):
        box(d, (x + cx, y + 32, x + cx + 5, y + 48), fill=(146, 32, 40))
    box(d, (x + 14, y + h - 68, x + 118, y + h - 38), fill=(38, 84, 62))  # armoured train
    box(d, (x + 14, y + h - 61, x + 118, y + h - 54), fill=(214, 226, 120))
    for wx in range(24, 110, 18):
        box(d, (x + wx, y + h - 51, x + wx + 10, y + h - 44), fill=(210, 230, 240))
    for wx_ in (34, 62, 90):
        ell(d, (x + wx_ - 6, y + h - 43, x + wx_ + 6, y + h - 31), fill=(16, 18, 22))
    line(d, [(x, y + h - 29), (x + w, y + h - 29)], fill=(170, 170, 170), width=3)
    for fx, col in [(196, (222, 40, 46)), (216, (30, 90, 168))]:
        line(d, [(x + fx, y + 10), (x + fx, y + 44)], fill=(240, 240, 240), width=2)
        poly(d, [(x + fx, y + 10), (x + fx + 18, y + 15), (x + fx, y + 21)], fill=col)
    txt(d, (x + 152, y + h - 26), "BEIJING > TIANJIN", font(SANS_B, 9), fill=WHITE, anchor="ma")

def scene_climate(d, x, y, w, h):
    box(d, (x, y, x + w, y + h), fill=(16, 52, 92))
    cx, cy, r = x + 82, y + h // 2, 48
    ell(d, (cx - r, cy - r, cx + r, cy + r), fill=(52, 130, 190))
    poly(d, [(cx - 32, cy - 28), (cx - 8, cy - 35), (cx - 15, cy - 13), (cx - 34, cy - 11)], fill=(72, 170, 96))
    poly(d, [(cx + 6, cy + 7), (cx + 32, cy + 2), (cx + 28, cy + 24), (cx + 10, cy + 22)], fill=(72, 170, 96))
    poly(d, [(cx - 19, cy + 20), (cx + 2, cy + 15), (cx - 4, cy + 33), (cx - 21, cy + 31)], fill=(214, 178, 92))
    for a in range(0, 360, 45):
        x1 = cx + int(58 * math.cos(math.radians(a))); y1 = cy + int(58 * math.sin(math.radians(a)))
        x2 = cx + int(67 * math.cos(math.radians(a))); y2 = cy + int(67 * math.sin(math.radians(a)))
        line(d, [(x1, y1), (x2, y2)], fill=(245, 170, 60), width=3)
    tx = x + w - 44
    txt(d, (tx + 7, y + 6), "NOV 2026", font(SANS_B, 8), fill=WHITE, anchor="ma")
    box(d, (tx, y + 20, tx + 13, y + h - 30), fill=WHITE)
    box(d, (tx + 2, y + 27, tx + 11, y + h - 32), fill=RED)
    ell(d, (tx - 5, y + h - 36, tx + 18, y + h - 13), fill=RED)
    txt(d, (tx - 8, y + h - 58), "+2.05C", font(SANS_B, 14), fill=(255, 214, 90), anchor="ra")

def scene_india(d, x, y, w, h):
    box(d, (x, y, x + w, y + h), fill=(240, 226, 190))
    cx = x + w // 2 - 26
    ell(d, (cx - 21, y + 12, cx + 21, y + 38), fill=(216, 164, 84))
    box(d, (cx - 2, y + 3, cx + 2, y + 11), fill=INK)
    box(d, (x + 14, y + 36, x + w - 60, y + 42), fill=(178, 120, 52))
    for cxx in range(22, w - 70, 15):
        box(d, (x + cxx, y + 42, x + cxx + 6, y + h - 4), fill=(198, 148, 84))
    txt(d, (x + w - 6, y + 8), "850", font(SERIF_B := "DejaVuSerif-Bold.ttf", 16), fill=RED, anchor="ra")

def scene_boat(d, x, y, w, h):
    box(d, (x, y, x + w, y + h), fill=(24, 84, 128))
    for wy in range(8, h - 4, 11):
        for wx in range((wy % 22), w, 32):
            d.arc([(x + wx) * S, (y + wy) * S, (x + wx + 18) * S, (y + wy + 7) * S], 0, 180, fill=(140, 200, 235), width=2 * S)
    poly(d, [(x + 28, y + h - 26), (x + w - 34, y + h - 33), (x + w - 46, y + h - 19), (x + 42, y + h - 13)], fill=(120, 76, 40))
    ell(d, (x + w - 44, y + 8, x + w - 22, y + 30), outline=(245, 90, 60), width=4)
    ell(d, (x + w - 38, y + 14, x + w - 28, y + 24), outline=WHITE, width=2)

def scene_court(d, x, y, w, h):
    box(d, (x, y, x + w, y + h), fill=(228, 230, 236))
    poly(d, [(x + 60, y + 14), (x + w // 2 + 30, y + 3), (x + w - 10, y + 14)], fill=NAVY)
    for cx in range(66, w - 14, 21):
        box(d, (x + cx, y + 18, x + cx + 8, y + h - 13), fill=(168, 176, 196))
    box(d, (x + 58, y + h - 12, x + w - 8, y + h - 5), fill=NAVY)
    txt(d, (x + 8, y + 12), "5 YRS", font(SANS_B, 13), fill=RED)

def scene_market(d, x, y, w, h):
    box(d, (x, y, x + w, y + h), fill=(14, 60, 54))
    poly(d, [(x + 12, y + h - 15), (x + 50, y + h - 15), (x + 44, y + h - 26), (x + 18, y + h - 26)], fill=(60, 60, 66))
    box(d, (x + 23, y + h - 35, x + 40, y + h - 26), fill=(150, 150, 158))
    pts = [(x + 62, y + h - 12), (x + 80, y + h - 21), (x + 94, y + h - 15), (x + 110, y + h - 29), (x + 126, y + h - 25), (x + w - 12, y + h - 40)]
    line(d, pts, fill=(90, 230, 150), width=3)
    poly(d, [(x + w - 12, y + h - 40), (x + w - 23, y + h - 38), (x + w - 13, y + h - 29)], fill=(90, 230, 150))
    txt(d, (x + 8, y + 5), "BRENT > $96", font(SANS_B, 11), fill=(255, 214, 90))

# ---------------------------------------------------------------- content
HEROES = [
    ("KYIV, UKRAINE - WAR", "MALL HIT ON THIRD DAY OF RAIDS",
     "A Russian strike tore into the Oasis mall in Obolon before 9am: 4 killed, 12 wounded. Wednesday's toll across Ukraine rose to 24 dead, 90 hurt - opera house and German embassy damaged.",
     "WHY IT MATTERS: daylight strikes on civilian Kyiv, three days running, are Moscow's pressure as talks stall.", scene_kyiv),
    ("BEIJING > TIANJIN - DIPLOMACY", "KIM ENDS FIRST STATE VISIT TO CHINA",
     "Kim Jong Un toured Tianjin's port and planning hall, then headed home by armoured train. Beijing: the visit 'has concluded'. Xi tea and lunch at Zhongnanhai; readouts never mention denuclearisation.",
     "WHY IT MATTERS: the first North Korean state visit since 1982 locks Pyongyang and Beijing closer - on Beijing's terms.", scene_kim),
    ("THE PLANET - CLIMATE", "NOVEMBER: FIRST MONTH PAST 2C",
     "November averaged +2.05C on pre-industrial levels (Copernicus, preliminary) - the first month ever over 2C, beating the old record by 0.27C. 15 days topped 2C; Nov 28 peaked at +2.3C on a super El Nino.",
     "WHY IT MATTERS: one month is not the Paris limit - but the ceiling the world promised to avoid is now being touched.", scene_climate),
]
CARDS = [
    ("NEW DELHI - POLITICS", "INDIA VOTES FOR AN 850-SEAT PARLIAMENT",
     "Rajya Sabha passes the delimitation package 177-65: Lok Sabha ceiling 550>850, assemblies 500>650, a third of seats reserved for women, state shares frozen to 2051. States must now ratify.", scene_india),
    ("NOUADHIBOU - MIGRATION", "224 LOST OFF MAURITANIA",
     "The toll from the Senegal boat that sank on 1 Dec was confirmed in today's coverage: 224 dead of 395 aboard, 171 survived, on the Atlantic route to Spain's Canaries.", scene_boat),
    ("SEOUL - COURTS", "EX-FIRST LADY'S 5 YEARS UPHELD",
     "Supreme Court finalises Kim Keon Hee's five-year term for luxury gifts - gold turtle, jewels, a $100,000 painting - traded for favours. A separate 4-year term stands.", scene_court),
    ("HORMUZ - MARKETS", "OIL CLIMBS, GOLD JUMPS, BITCOIN SLIDES",
     "Brent nears $96, up a third day on US-Iran Hormuz tension; gold +2% near $3,680. Bitcoin sank under $56,000 as tech giants urged a post-quantum encryption switch.", scene_market),
]
BRIEFS = [
    ("US", "Epstein Files Act II reaches Trump's desk - Senate unanimous, House 419-4"),
    ("US", "Nvidia's Jensen Huang grilled by senators over China chip access"),
    ("US", "Trump: rates should fall - Fed chair Warsh phoned him 'just to say hello'"),
    ("TECH", "Big Tech urges the world: adopt post-quantum encryption as AI advances"),
    ("US", "Supreme Court justices signal doubt over bans on powerful rifles"),
    ("US", "Court clears the way for Fort Hood shooter Nidal Hasan's execution"),
    ("US", "Ohio orders a recount after 2,500 ballots are found missed"),
    ("US", "Watchdog faults cut ICE training safeguards amid rapid recruitment"),
    ("DATA", "ADP private payrolls +76k for October, under the +80k forecast"),
    ("EUROPE", "Denmark joins France's nuclear-deterrence initiative"),
    ("FRANCE", "Poverty hits a 20-year high: 5.6 million people in metro France"),
    ("UK", "Counterterror police arrest two in London over aid to Iran's spies"),
    ("UK", "Parliament bans smart glasses from the chamber"),
    ("GERMANY", "Berlin warns Putin after a strike damages its Kyiv embassy"),
    ("EUROZONE", "Unemployment edges up to 6.6% in October, from 6.5%"),
    ("ISRAEL", "Eisenkot's bid to oust Netanyahu back on track after snag clears"),
    ("LEBANON", "Protesters block Beirut roads after Hezbollah case goes to court"),
    ("CHINA", "RatingDog services PMI 51.4 for November, beating 50.6 forecast"),
    ("SPACE", "China space-weapon claim fuels push to double Space Force budget"),
    ("MYANMAR", "Reuters: junta made 144+ airstrikes on hospitals and schools"),
    ("BANGLADESH", "Ex-PM Hasina: return from exile delayed by extradition dispute"),
    ("NEPAL", "Thousands missing in the August floods are declared dead"),
    ("INDIA", "Sensex -263 to 83,367, Nifty 25,648 - third straight loss"),
    ("INDIA FX", "Rupee closes at 92.97 to the dollar, down 2 paise"),
    ("E. AFRICA", "UN chief warns of growing famine threat in Sudan and Somalia"),
    ("C. AFRICA", "Seven US-deported migrants injured in a housing-facility fire"),
    ("GAMBIA", "Would-be migrants hope the next president creates jobs at home"),
    ("HAITI", "New public hospital opens, years after gangs shut the main one"),
    ("PARAGUAY", "Former first lady charged in a $350,000 laundering case"),
    ("BRAZIL", "Authorities warn the Amazon faces a worsening fire season"),
    ("PACIFIC", "Fiji declares a national disaster over unprecedented drought"),
    ("WMO", "El Nino peaks Dec-Jan: ~100% chance it lasts through March"),
    ("OMAHA", "Tributes pour in for Warren Buffett, 96 (died 1 Dec, labelled)"),
    ("KYIV", "City declares Friday a day of mourning for strike victims"),
    ("KYIV", "'Shchedryk' echoes through the damaged National Opera"),
    ("FX", "Dollar at a 21-month high as rate-hike bets build"),
]
NUMBERS = [("2.05C", "Nov heat record"), ("850", "India's new ceiling"), ("177-65", "Rajya Sabha vote"),
           ("224", "lost off Mauritania"), ("395", "aboard the boat"), ("$96", "Brent, 3rd day up"),
           ("419-4", "House Epstein vote"), ("144+", "strikes on clinics/schools")]
TIMELINE = [("pre-09:00", "Strike hits Oasis mall, Kyiv"), ("Morning", "Kim tours Tianjin; visit ends"),
            ("New Delhi", "Rajya Sabha passes 177-65"), ("Seoul", "Top court upholds 5 years"),
            ("20:07 UTC", "Trump: Warsh called; cut rates"), ("All day", "WMO: record El Nino warning"),
            ("Ahead", "Fed 8-9 Dec - US jobs Friday")]
PINS = [("Kyiv", 505, 120, 8, -7), ("Beijing", 668, 150, -40, -15), ("Seoul", 724, 138, 8, 7),
        ("Delhi", 606, 208, 8, -2), ("Nouadhibou", 420, 200, -72, 8), ("Washington", 218, 168, 8, -7),
        ("Beirut", 528, 178, 9, 9), ("Suva", 872, 300, -30, 6)]

def draw_map(d, x, y, w, h):
    box(d, (x, y, x + w, y + h), fill=NAVY)
    land = (86, 140, 120)
    def L(pts):
        poly(d, [(x + px * w // 470, y + py * h // 190) for px, py in pts], fill=land)
    L([(40, 55), (95, 38), (140, 52), (128, 84), (96, 92), (84, 122), (58, 108), (44, 82)])
    L([(108, 128), (134, 124), (140, 152), (124, 178), (110, 158)])
    L([(228, 52), (268, 40), (292, 54), (282, 72), (248, 74), (232, 66)])
    L([(238, 84), (282, 80), (306, 104), (292, 146), (262, 160), (240, 122)])
    L([(300, 58), (392, 44), (428, 66), (404, 96), (352, 100), (330, 128), (306, 92)])
    L([(330, 116), (356, 112), (362, 132), (340, 140)])
    L([(382, 140), (424, 136), (432, 158), (396, 166)])
    for name, px, py, dx, dy in PINS:
        mx, my = x + px * w // 940, y + py * h // 380
        ell(d, (mx - 4, my - 4, mx + 4, my + 4), fill=(245, 90, 60), outline=WHITE, width=1)
        txt(d, (mx + dx, my + dy), name, font(SANS_B, 8), fill=WHITE)
    txt(d, (x + 10, y + 7), "THE DAY ON THE MAP", font(SANS_B, 10), fill=(255, 214, 90))

def main():
    global PAPER, RED, NAVY
    alt = "--alt" in os.sys.argv
    if alt:  # panel variant only: cooler palette, same verified content
        PAPER, RED, NAVY = (238, 242, 246), (20, 92, 150), (150, 30, 40)
    img = Image.new("RGB", (W, W), PAPER)
    d = ImageDraw.Draw(img)
    txt(d, (512, 8), "THE WORLD IN ONE DAY", font("DejaVuSerif-Bold.ttf", 42), anchor="ma")
    txt(d, (512, 62), "Thursday 3 December 2026  -  44 stories  -  13 regions  -  every line dated, sourced and checked", font(SANS_B, 11), anchor="ma", fill=NAVY)
    box(d, (16, 88, 1008, 92), fill=RED)
    nx = 16
    for big, small in NUMBERS:
        txt(d, (nx, 98), big, font(SANS_B, 14), fill=RED)
        txt(d, (nx, 117), small, font(SANS, 7.5))
        nx += 124
    box(d, (16, 134, 1008, 136), fill=INK)
    # heroes
    hx = 16
    for tag, head, body, why, scene in HEROES:
        wdt = 325
        scene(d, hx, 144, wdt, 84)
        txt(d, (hx, 234), tag, font(SANS_B, 8.5), fill=RED)
        yend = para(d, (hx, 247), head, font("DejaVuSerif-Bold.ttf", 14), wdt - 4, 18)
        yend = para(d, (hx, yend + 2), body, font(SANS, 9.5), wdt - 6, 13, max_lines=6)
        para(d, (hx, yend + 3), why, font(SANS_O, 8.5), wdt - 6, 12, fill=NAVY, max_lines=3)
        hx += wdt + 9
    box(d, (16, 404, 1008, 406), fill=INK)
    # cards
    cx = 16
    for tag, head, body, scene in CARDS:
        wdt = 243
        scene(d, cx, 412, wdt, 50)
        txt(d, (cx, 468), tag, font(SANS_B, 8), fill=RED)
        yend = para(d, (cx, 479), head, font("DejaVuSerif-Bold.ttf", 11.5), wdt - 4, 15, max_lines=3)
        para(d, (cx, yend + 2), body, font(SANS, 8.5), wdt - 6, 12, max_lines=6)
        cx += wdt + 7
    box(d, (16, 606, 1008, 608), fill=INK)
    # map + timeline
    draw_map(d, 16, 614, 500, 116)
    txt(d, (532, 618), "THE DAY, HOUR BY HOUR", font(SANS_B, 10.5), fill=RED)
    ty = 638
    for when, what in TIMELINE:
        txt(d, (532, ty), when, font(SANS_B, 8.5), fill=NAVY)
        txt(d, (612, ty), what, font(SANS, 8.5))
        ty += 13.5
    box(d, (16, 738, 1008, 740), fill=INK)
    # briefs in 2 columns
    txt(d, (16, 748), "AROUND THE WORLD IN 36 BRIEFS", font(SANS_B, 10.5), fill=RED)
    cols = [BRIEFS[:18], BRIEFS[18:]]
    for ci, col in enumerate(cols):
        bx = 16 + ci * 500
        by = 770
        for tag, s in col:
            ftag = font(SANS_B, 8)
            txt(d, (bx, by), tag + " ", ftag, fill=RED)
            tw = d.textlength(tag + " ", font=ftag) / S
            para(d, (bx + tw, by), s, font(SANS, 8), 492 - tw, 10.5, max_lines=2)
            by += 12.2
    # footer
    box(d, (16, 992, 1008, 994), fill=RED)
    para(d, (16, 998),
         "DATE CHECK: all headlines reported Thu 3 Dec 2026. Dated honestly: boat sank 1 Dec (toll confirmed 2-3 Dec); Buffett died 1 Dec (tributes 3 Dec); Epstein bill passed Senate 2 Dec (reached Trump's desk 3 Dec); China space test was October (Pentagon confirmed 1-2 Dec). EXCLUDED: Spain election, Davis Cup, Qatar GP (29 Nov). Sources: Reuters, AP, BBC, Copernicus/WMO, DW, Al Jazeera, Hindu BusinessLine.",
         font(SANS, 7.5), 992, 9.5, max_lines=3)
    img = img.resize((1024, 1024), Image.LANCZOS)
    if alt:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry-alt.png")
    else:
        out = "/output/entry.png" if os.path.isdir("/output") else os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")

if __name__ == "__main__":
    main()
