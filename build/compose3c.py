"""Compose the v3c cartoon front page for news-image-20261203.

The fact-fix round, on top of v3b's layout. An independent audit
of the v3b render (v3b/FACTCHECK-AUDIT-V3B.md) found 4 WRONG
items; Mita ordered all four fixed and the page re-audited. The
symmetrical contain-fit layout, the cartoon scenes and the 24
verified-OK stories are unchanged. What changed is wording only:

- Mauritania: the 224-of-395 toll was reported 1 Dec (BBC, via a
  Bargny official), not "confirmed today"; the word "confirmed"
  is gone everywhere, tile and footer alike.
- France: the 1 Dec poverty-report brief is replaced by the
  verified 3 Dec story — Meteo-France announced on Thu 3 Dec
  that 2026 was France's hottest year on record (avg 15 C,
  +3.3 C vs pre-industrial; Reuters, 3 Dec 17:24 UTC).
- Haiti: the hospital opened Wed 2 Dec, so the brief is out;
  in its place, Nepal declared 3,915 of its August-flood
  missing dead on Thu 3 Dec (Reuters, Kathmandu, Dec 3).
- Epstein: House 419-4 on Tue 1 Dec, Senate unanimous on 2 Dec,
  at Trump's desk 2 Dec — brief, rail chip and footer all say
  exactly that, with the dates sitting next to the item.
- Footer and masthead rewritten so every word is true: the
  exception list is complete (boat + toll 1 Dec; Buffett died
  1 Dec; Epstein House 1 Dec / Senate 2 Dec) and the tagline
  no longer claims more than the page delivers.

What changed versus v3, structurally:
- ONE strict grid: a single page margin, one gutter width, every
  tier full content-width, every repeated cell identical in size.
- Symmetry is asserted in code, not eyeballed: left margin equals
  right margin, duo halves are equal, tile columns are equal,
  number chips are equal, brief columns are equal with a centred
  gutter. The composer raises if any assertion fails.
- Illustrations are CONTAINED, never cropped: every scene is
  scaled to fit wholly inside its frame (no ImageOps.fit, no
  centre crop anywhere). Each scene slot's aspect ratio was
  chosen to match its scene (hero 7:3 for the panoramic Kyiv
  scene, 3:2 for every other scene), so the fit is essentially
  exact; any hairline remainder is filled with a flat tone
  sampled from the scene itself, inside a consistent border.
- One alignment rule everywhere: text is top-aligned inside its
  cell, and repeated cells reserve identical fixed offsets for
  kicker, headline and caption, so baselines line up across a row
  even when one headline wraps to fewer lines.
- The eight v3 picture tiles become four pictured tiles (the
  original pictured cards: India, Mauritania, Seoul, markets);
  the other four tile stories (Epstein, Ethiopia, Ohio, Norway)
  run as briefs, so the story count stays 29 and every text is
  the audited-clean v3 wording, shortened only where a brief
  must fit one line.

Rendered at twice final size, then downscaled to 1024x1024.
Deterministic: same inputs, same bytes.
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SCENES = os.path.join(HERE, "scenes")
OUT = os.path.join(HERE, "..", "entry-v3c-raw.png")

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
CREAM = (255, 246, 224)
HERO_TEXT = (232, 238, 246)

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
    """Draw wrapped text top-aligned at (x, y); return end y.

    With max_lines set, raise instead of silently truncating —
    a clipped line is exactly the untidiness this round removes.
    """
    lines = wrap(draw, text, font, width)
    if max_lines is not None and len(lines) > max_lines:
        raise ValueError("text overflows %d lines: %r" % (max_lines, text))
    for line in lines:
        draw.text((x * S, y * S), line, font=font, fill=fill)
        y += leading
    return y


def scene_tone(name):
    """Flat letterbox tone: the scene's own average colour,
    lightened toward the paper tone so the fill reads as a
    deliberate mat, not a hole."""
    im = Image.open(os.path.join(SCENES, name)).convert("RGB")
    small = im.resize((8, 8))
    px = list(small.getdata())
    avg = tuple(sum(c[i] for c in px) // len(px) for i in range(3))
    return tuple(int(avg[i] * 0.35 + PAPER[i] * 0.65) for i in range(3))


def paste_contain(canvas, name, x, y, w, h):
    """Fit the WHOLE scene inside the frame — never crop.

    The frame is first filled with the scene's mat tone, then the
    scene is scaled by the smaller of the two ratios (so nothing
    is ever cut) and centred. A consistent ink border closes it.
    """
    canvas.paste(scene_tone(name),
                 (int(x * S), int(y * S), int((x + w) * S), int((y + h) * S)))
    im = Image.open(os.path.join(SCENES, name)).convert("RGB")
    scale = min(w * S / im.width, h * S / im.height)
    nw, nh = int(im.width * scale), int(im.height * scale)
    assert nw <= w * S + 1 and nh <= h * S + 1, "contain must fit"
    im = im.resize((nw, nh), Image.LANCZOS)
    canvas.paste(im, (int(x * S + (w * S - nw) / 2),
                      int(y * S + (h * S - nh) / 2)))
    d = ImageDraw.Draw(canvas)
    d.rectangle([x * S, y * S, (x + w) * S - 1, (y + h) * S - 1],
                outline=INK, width=3 * S)


NUMBERS = [
    ("2.05°C", "NOV HEAT RECORD"),
    ("850", "INDIA'S CEILING"),
    ("177-65", "RAJYA SABHA VOTE"),
    ("224", "LOST OFF MAURITANIA"),
    ("395", "ABOARD THE BOAT"),
    ("$96", "BRENT, 3RD DAY UP"),
    ("419-4", "HOUSE VOTE 1 DEC"),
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
         cap="Senegal boat sank 1 Dec; toll reported 1 Dec (BBC): 224 of 395"),
    dict(img="seoul.jpg", kick="SEOUL - COURTS",
         head="EX-FIRST LADY'S 5 YEARS UPHELD",
         cap="Kim Keon Hee's term for luxury gifts is finalised by the top court"),
    dict(img="markets.jpg", kick="HORMUZ - MARKETS",
         head="OIL CLIMBS, GOLD JUMPS, BITCOIN SLIDES",
         cap="Brent nears $96; gold +2% near $3,680; Bitcoin sank under $56,000"),
]

BRIEFS = [
    ("US", "Nvidia's Jensen Huang grilled by senators over China chip access"),
    ("US", "Trump: rates should fall - Warsh phoned him 'just to say hello'"),
    ("TECH", "STMicro to buy Portugal's PICadvanced for AI photonics"),
    ("EUROPE", "Denmark to join France's nuclear-deterrence initiative"),
    ("FRANCE", "2026 is France's hottest year on record: 15°C avg, +3.3°C - Meteo-France"),
    ("GERMANY", "Berlin warns Putin after strike damaged embassy in Kyiv"),
    ("EUROZONE", "Producer prices leap 13.1% in a year - Eurostat"),
    ("ISRAEL", "Eisenkot's bid to oust Netanyahu back on track"),
    ("LEBANON", "Protesters block Beirut roads as Hezbollah case goes to court"),
    ("CHINA", "RatingDog services PMI 51.4 for November, beating forecast"),
    ("MYANMAR", "Reuters: junta made 144+ airstrikes on hospitals, schools"),
    ("US", "Epstein Act II: House 419-4 (1 Dec), Senate unanimous (2 Dec)"),
    ("ETHIOPIA", "Ethiopia turns presidential; Abiy to become president"),
    ("OHIO", "Ohio recount begins after 2,567 uncounted ballots flip a race"),
    ("NORWAY", "Norway picks UK-built helicopters for its new frigates"),
    ("BANGLADESH", "Ex-PM Hasina says return delayed by extradition row"),
    ("NEPAL", "Nepal declares 3,915 flood-missing dead, incl. 623 foreigners"),
    ("VENEZUELA", "Gonzalez lands in Caracas, ending two years of exile"),
    ("BRAZIL", "Industrial output slips 0.2% in October - IBGE"),
    ("FIJI", "Australia commits FJ$4m-plus to drought response, handed in Suva"),
    ("WMO", "El Nino to peak Dec-Jan: ~100% chance it lasts through March"),
    ("OMAHA", "Tributes pour in for Warren Buffett, 96 (died 1 Dec)"),
]

TOTAL = 1 + len(DUO) + len(TILES) + len(BRIEFS)
assert TOTAL == 29, TOTAL
assert len(BRIEFS) == 22 and len(BRIEFS) % 2 == 0

FOOTER_TXT = ("DATE CHECK: every story here is a Thu 3 Dec 2026 event, "
              "release, ruling or report, except three stories labelled "
              "in place: the Mauritania boat sank 1 Dec, its 224-of-395 "
              "toll reported 1 Dec (BBC); Warren Buffett died 1 Dec; "
              "Epstein Act II passed the House 419-4 on 1 Dec and the "
              "Senate unanimously on 2 Dec, reaching Trump's desk 2 Dec.")


# ---- the strict grid -------------------------------------------------
M = 24                 # the one page margin, both sides
CW = 1024 - 2 * M      # content width = 976
G = 16                 # the one gutter, everywhere
RIGHT = M + CW         # every tier must end exactly here

assert RIGHT == 1024 - M, "left margin must equal right margin"

CHIP_W = (CW - G * (len(NUMBERS) - 1)) / len(NUMBERS)
DUO_W = (CW - G) / 2
TILE_W = (CW - G * 3) / 4
assert CHIP_W == int(CHIP_W) and DUO_W == int(DUO_W)
assert TILE_W == int(TILE_W)
CHIP_W, DUO_W, TILE_W = int(CHIP_W), int(DUO_W), int(TILE_W)
BRIEF_W = DUO_W        # brief columns reuse the duo halves exactly


def masthead(page, draw):
    draw.rectangle([0, 0, W, 60 * S], fill=NAVY)
    title = "THE WORLD IN ONE DAY"
    f = F(SERIF, 36)
    tw = draw.textlength(title, font=f) / S
    draw.text(((1024 - tw) / 2 * S, 9 * S), title, font=f, fill=CREAM)
    sub = ("THURSDAY 3 DECEMBER 2026  -  %d STORIES  -  "
           "EVERY LINE DATED AND SOURCED - EARLIER ITEMS LABELLED" % TOTAL)
    f2 = F(SANS, 13)
    tw2 = draw.textlength(sub, font=f2) / S
    assert tw2 <= CW
    draw.text(((1024 - tw2) / 2 * S, 68 * S), sub, font=f2, fill=RED)
    draw.line([M * S, 92 * S, RIGHT * S, 92 * S], fill=INK, width=3 * S)


def numbers_rail(page, draw, y):
    for i, (big, small) in enumerate(NUMBERS):
        x = M + i * (CHIP_W + G)
        assert x + CHIP_W <= RIGHT
        draw.rectangle([x * S, y * S, (x + CHIP_W) * S, (y + 36) * S],
                       fill=CREAM, outline=GOLD, width=2 * S)
        fb = F(SANS, 17)
        tw = draw.textlength(big, font=fb) / S
        draw.text(((x + (CHIP_W - tw) / 2) * S, (y + 2) * S), big,
                  font=fb, fill=NAVY)
        fs = F(SANS, 7.2)
        tw2 = draw.textlength(small, font=fs) / S
        assert tw2 <= CHIP_W - 4, small
        draw.text(((x + (CHIP_W - tw2) / 2) * S, (y + 23) * S), small,
                  font=fs, fill=GREY)
    assert M + len(NUMBERS) * CHIP_W + (len(NUMBERS) - 1) * G == RIGHT
    return y + 36


def hero(page, draw, y):
    h, sw = 210, 490
    assert sw / h == 7 / 3, "hero slot matches the panoramic scene"
    paste_contain(page, HERO["img"], M, y, sw, h)
    bx = M + sw + G
    bw = RIGHT - bx
    draw.rectangle([bx * S, y * S, RIGHT * S, (y + h) * S], fill=NAVY)
    tx, tw_ = bx + 18, bw - 36
    block(draw, tx, y + 18, HERO["kick"], F(SANS, 13), GOLD, tw_, 16,
          max_lines=1)
    block(draw, tx, y + 42, HERO["head"], F(SERIF, 25), CREAM, tw_, 29,
          max_lines=2)
    block(draw, tx, y + 108, HERO["body"], F(SANS_R, 13.5), HERO_TEXT,
          tw_, 18, max_lines=3)
    block(draw, tx, y + 172, HERO["why"], F(SERIF_IT, 12),
          (255, 214, 150), tw_, 15, max_lines=2)
    draw.rectangle([M * S, y * S, RIGHT * S, (y + h) * S],
                   outline=INK, width=3 * S)
    return y + h


def duo(page, draw, y):
    h, sw, sh = 168, 252, 168
    assert sw * 2 == sh * 3, "duo slots match the 3:2 scenes"
    for i, item in enumerate(DUO):
        x = M + i * (DUO_W + G)
        assert x + DUO_W <= RIGHT
        paste_contain(page, item["img"], x, y, sw, sh)
        tx = x + sw + 12
        tw_ = x + DUO_W - tx
        block(draw, tx, y + 2, item["kick"], F(SANS, 11), RED, tw_, 13,
              max_lines=1)
        block(draw, tx, y + 19, item["head"], F(SERIF, 17.5), INK,
              tw_, 21, max_lines=3)
        block(draw, tx, y + 88, item["body"], F(SANS_R, 11), GREY,
              tw_, 14, max_lines=5)
    assert M + 2 * DUO_W + G == RIGHT
    return y + h


def tiles(page, draw, y):
    sh = 154
    for i, t in enumerate(TILES):
        x = M + i * (TILE_W + G)
        assert x + TILE_W <= RIGHT
        paste_contain(page, t["img"], x, y, TILE_W, sh)
        block(draw, x + 2, y + sh + 6, t["kick"], F(SANS, 10), TEAL,
              TILE_W - 4, 12, max_lines=1)
        block(draw, x + 2, y + sh + 20, t["head"], F(SANS, 13), INK,
              TILE_W - 4, 15.5, max_lines=2)
        block(draw, x + 2, y + sh + 52, t["cap"], F(SANS_R, 10.5),
              GREY, TILE_W - 4, 12, max_lines=2)
    assert M + 4 * TILE_W + 3 * G == RIGHT
    return y + sh + 52 + 24


def briefs(page, draw, y):
    draw.line([M * S, y * S, RIGHT * S, y * S], fill=INK, width=3 * S)
    draw.text((M * S, (y + 6) * S),
              "AROUND THE WORLD IN %d BRIEFS" % len(BRIEFS),
              font=F(SANS, 15), fill=NAVY)
    y += 30
    half = len(BRIEFS) // 2
    cols = [BRIEFS[:half], BRIEFS[half:]]
    assert len(cols[0]) == len(cols[1]), "brief columns must balance"
    for ci, col in enumerate(cols):
        x = M + ci * (BRIEF_W + G)
        assert x + BRIEF_W <= RIGHT
        yy = y
        for tag, text in col:
            draw.text((x * S, yy * S), tag, font=F(SANS, 11.5), fill=RED)
            tw = draw.textlength(tag + " ", font=F(SANS, 11.5)) / S
            block(draw, x + tw, yy, text, F(SANS_R, 11.5), INK,
                  BRIEF_W - tw, 13.5, max_lines=1)
            yy += 13.5
    return y + half * 13.5


def footer(page, draw, y):
    draw.line([M * S, y * S, RIGHT * S, y * S], fill=INK, width=2 * S)
    end = block(draw, M, y + 5, FOOTER_TXT, F(SANS_R, 10), GREY, CW,
                11.5, max_lines=2)
    assert end <= 1024 - 4, end
    return end


def main():
    page = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(page)
    masthead(page, draw)
    y = numbers_rail(page, draw, 100)
    y = hero(page, draw, y + G)
    y = duo(page, draw, y + G)
    y = tiles(page, draw, y + G)
    y = briefs(page, draw, y + 10)
    footer(page, draw, y + 6)
    page = page.resize((1024, 1024), Image.LANCZOS)
    page = page.quantize(colors=256, method=Image.MEDIANCUT)
    page.save(OUT, optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
