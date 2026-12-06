#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 JPEG).

Deterministic: no randomness, no clock, no network. Every picture is a
flat illustration drawn in code; every word is set with DejaVu fonts.
Run: python3 draw.py  -> writes entry.png (and /output/entry.png if set).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

PAPER = (248, 244, 232)
INK = (20, 20, 20)
RED = (176, 30, 36)
NAVY = (22, 35, 58)
GREY = (90, 86, 78)
RULE = (60, 56, 48)

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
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

def draw_text_block(draw, x, y, lines, fnt, fill, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

# ---------------------------------------------------------------- stories
# Every story below was first reported on 5 December 2026 (Reuters, AP,
# BBC/UATV, TRT World, BLS, Horizon/Open Chronicle briefs of that day).
HERO = {
    "kicker": "UKRAINE  •  WAR IN EUROPE",
    "headline": "MISSILES STRIKE KYIV AS ALLIES URGE TALKS",
    "deck": ("Russian missiles hit Kyiv overnight — 2 killed, 17 hurt — and a "
             "dam on the Dnipro, as at least 12 die across Ukraine. Kyiv, "
             "Washington and Europe say they are ready for peace talks and "
             "urge Moscow to set a date."),
}
PANELS = [
    {"tag": "PAKISTAN", "color": (140, 60, 20),
     "headline": "GUNMEN STORM MINE, TAKE HOSTAGES",
     "deck": ("Baloch separatists attack the Reko Diq copper-gold mine; "
              "several killed, about two dozen hostages held, "
              "including foreigners.")},
    {"tag": "STRAIT OF HORMUZ", "color": (20, 90, 110),
     "headline": "F-16 DOWN OFF OMAN; PILOT RESCUED",
     "deck": ("A US fighter crashes near the Strait of Hormuz; the pilot "
              "is picked up by a drone boat as officials investigate "
              "the cause.")},
    {"tag": "UNITED STATES", "color": (120, 30, 30),
     "headline": "FIRST U.S. MILITARY EXECUTION IN 65 YEARS",
     "deck": ("Fort Hood shooter Nidal Hasan is put to death by firing "
              "squad — the first military firing-squad execution "
              "since 1945.")},
]
# (region tag, headline) — one story each, 3 columns of 8
BRIEFS = [
    ("EUROPE", "EU approves €10bn in arms for Ukraine"),
    ("UKRAINE", "Kyiv: 40 Russian oil and arms sites hit in 50 days"),
    ("MIDDLE EAST", "Riyadh vows military response to Houthi attacks"),
    ("MIDDLE EAST", "Tanker attacked near Fujairah; Red Sea shipping rattled"),
    ("BRITAIN", "Defence chief backs NATO downing Russian missiles"),
    ("ISRAEL", "Eisenkot rejects Netanyahu unity offer"),
    ("LEBANON", "Hezbollah supporters block roads over disarmament"),
    ("DOHA", "MI6: Russian casualties top 1.6m; land gain 0.3%"),
    ("WASHINGTON", "Trump renews push for a $1.5trn defence budget"),
    ("WASHINGTON", "Mike Waltz named White House press secretary"),
    ("WASHINGTON", "Bolton jailed six months over classified files"),
    ("SOUTH KOREA", "Court cuts ex-president Yoon's sentence to 23 years"),
    ("GAMBIA", "Gambia votes with marbles as Barrow seeks third term"),
    ("GERMANY", "AfD seeks its first state premier in Saxony-Anhalt"),
    ("BELGIUM", "PM calls new coalition talks to avert budget collapse"),
    ("CUBA", "Plane drops leaflets over Havana calling for elections"),
    ("CHINA", "Truck fire in Fujian tunnel kills 26"),
    ("RUSSIA", "Blast at Sarov nuclear centre kills five"),
    ("INDONESIA", "Police say 62 killed in Papua riots"),
    ("TUNISIA", "At least 23 migrants dead off coast, four of them children"),
    ("SPACE", "China's Tianwen-2 samples asteroid Kamo'olewa"),
    ("HEALTH", "Generic HIV drug lenacapavir reaches Zambia at $40 a year"),
    ("TECH", "Cognition raises $3bn+ at $78bn; Alibaba unveils Qwen4"),
    ("MARKETS", "Stocks slide: S&P -1.5%, Nasdaq -2.4%; Bitcoin under $50,000"),
]
TICKER = [
    "SPORT: Chelsea 3-0 Liverpool; Man Utd 3-1 Coventry after fans block the team bus",
    "SPORT: Wake Forest stun Miami 34-31 for the ACC crown; Utah edge Texas Tech 34-33 for the Big 12",
    "JOBS: US payrolls fall 6,000; jobless rate 4.0%",
    "DAVOS: WEF board offers its chair to Christine Lagarde",
    "ARMS: Nuclear-weapons-ban treaty ends its first review conference",
    "CULTURE: Fortnite launches its 'next era'",
    "NVIDIA: 10-Q filing delayed as investors weigh Huang testimony",
]
FOOTER = ("35 stories  •  Every event happened, or was first reported, on "
          "5 December 2026  •  Sources: Reuters, AP, BLS, UATV, TRT World")

STORY_COUNT = 1 + len(PANELS) + len(BRIEFS) + len(TICKER)

# ---------------------------------------------------------------- drawing
def draw_hero_scene(draw, x, y, w, h):
    """Night Kyiv skyline with missile glow. Flat shapes, no text."""
    draw.rectangle([x, y, x + w, y + h], fill=NAVY)
    # sky glow bands
    for i in range(5):
        draw.rectangle([x, y + i * 8, x + w, y + i * 8 + 8],
                       fill=(22 + i * 4, 35 + i * 5, 58 + i * 6))
    # stars
    stars = [(40, 18), (120, 32), (210, 14), (330, 26), (470, 16),
             (560, 30), (700, 14), (830, 28), (920, 16), (980, 34)]
    for sx, sy in stars:
        draw.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2],
                     fill=(220, 220, 200))
    # explosion glow (right of centre)
    ex, ey = x + int(w * 0.68), y + 58
    for r, col in [(86, (120, 50, 20)), (62, (190, 80, 25)),
                   (40, (240, 140, 40)), (22, (255, 200, 90))]:
        draw.ellipse([ex - r, ey - r, ex + r, ey + r], fill=col)
    # missile streaks
    for mx, my, ln in [(150, 30, 70), (420, 18, 90), (760, 40, 60)]:
        draw.line([x + mx, y + my, x + mx + ln, y + my + 26],
                  fill=(255, 220, 130), width=3)
    # skyline silhouette
    base = y + h
    buildings = [(0, 150, 90), (95, 110, 70), (170, 170, 110), (285, 130, 80),
                 (370, 190, 120), (495, 140, 75), (575, 175, 100),
                 (680, 120, 85), (770, 165, 95), (870, 135, 80),
                 (955, 160, 37)]
    for bx, bh, bw in buildings:
        draw.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(12, 18, 32))
        # lit windows
        for wy in range(base - bh + 12, base - 10, 18):
            for wx in range(x + bx + 8, x + bx + bw - 8, 16):
                if (wx * 7 + wy * 13) % 5 == 0:
                    draw.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 190, 90))
    # ground haze
    draw.rectangle([x, base - 26, x + w, base], fill=(30, 28, 24))

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 18  # margin

    # ---- masthead ----
    d.rectangle([M, 12, W - M, 14], fill=RULE)
    d.rectangle([M, 17, W - M, 18], fill=RULE)
    f_mast = font(SERIF_B, 56)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 22), title, font=f_mast, fill=INK)
    f_date = font(SANS_B, 25)
    date = "SATURDAY 5 DECEMBER 2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 86), date, font=f_date, fill=RED)
    f_small = font(SANS, 13)
    d.text((M + 2, 90), "ONE DAY. EVERY STORY THAT MATTERED.",
           font=f_small, fill=GREY)
    right = "No. 1205  •  WORLD EDITION"
    d.text((W - M - d.textlength(right, font=f_small), 90), right,
           font=f_small, fill=GREY)
    d.rectangle([M, 116, W - M, 118], fill=RULE)

    # ---- hero ----
    hx, hy, hw, hh = M, 124, W - 2 * M, 228
    draw_hero_scene(d, hx, hy, hw, hh)
    # dark band for text at the bottom of the scene
    d.rectangle([hx, hy + hh - 118, hx + hw, hy + hh], fill=(10, 14, 26))
    f_kick = font(SANS_B, 15)
    d.text((hx + 14, hy + hh - 112), HERO["kicker"], font=f_kick,
           fill=(255, 190, 90))
    f_hero = font(SERIF_B, 33)
    hl = wrap(d, HERO["headline"], f_hero, hw - 28)
    y = draw_text_block(d, hx + 14, hy + hh - 90, hl, f_hero, (255, 255, 255),
                        leading=38)
    f_deck = font(SANS, 16)
    dl = wrap(d, HERO["deck"], f_deck, hw - 28)
    draw_text_block(d, hx + 14, y + 2, dl, f_deck, (225, 225, 215), leading=20)

    # ---- three panels ----
    py, ph = 360, 170
    pw = (W - 2 * M - 2 * 12) // 3
    for i, p in enumerate(PANELS):
        px = M + i * (pw + 12)
        d.rectangle([px, py, px + pw, py + ph], outline=(150, 140, 120),
                    width=1, fill=(255, 255, 255))
        d.rectangle([px, py, px + pw, py + 26], fill=p["color"])
        f_tag = font(SANS_B, 14)
        d.text((px + 10, py + 5), p["tag"], font=f_tag, fill=(255, 255, 255))
        f_ph = font(SERIF_B, 20)
        hl = wrap(d, p["headline"], f_ph, pw - 20)
        y = draw_text_block(d, px + 10, py + 34, hl, f_ph, INK, leading=24)
        f_pd = font(SANS, 14)
        dl = wrap(d, p["deck"], f_pd, pw - 20)
        draw_text_block(d, px + 10, y + 4, dl, f_pd, (50, 48, 44), leading=18)

    # ---- the day in brief ----
    by = 540
    f_sec = font(SANS_B, 18)
    d.text((M, by), "THE DAY IN BRIEF", font=f_sec, fill=INK)
    d.rectangle([M + 210, by + 11, W - M, by + 12], fill=RULE)
    gy = by + 28
    col_w = (W - 2 * M - 2 * 14) // 3
    row_h = 45
    f_tag = font(SANS_B, 11)
    f_bh = font(SANS_B, 14)
    tag_colors = {"EUROPE": (30, 70, 140), "UKRAINE": (140, 90, 10),
                  "MIDDLE EAST": (140, 60, 20), "BRITAIN": (30, 70, 140),
                  "ISRAEL": (30, 70, 140), "LEBANON": (140, 60, 20),
                  "DOHA": (140, 60, 20), "WASHINGTON": (120, 30, 30),
                  "SOUTH KOREA": (20, 90, 110), "GAMBIA": (20, 110, 60),
                  "GERMANY": (30, 70, 140), "BELGIUM": (30, 70, 140),
                  "CUBA": (120, 30, 30), "CHINA": (176, 30, 36),
                  "RUSSIA": (140, 90, 10), "INDONESIA": (20, 110, 60),
                  "TUNISIA": (20, 110, 60), "SPACE": (90, 40, 120),
                  "HEALTH": (20, 110, 60), "TECH": (90, 40, 120),
                  "MARKETS": (20, 90, 110)}
    for i, (tag, head) in enumerate(BRIEFS):
        col, row = divmod(i, 8)
        bx = M + col * (col_w + 14)
        byy = gy + row * row_h
        if row:
            d.line([bx, byy - 5, bx + col_w, byy - 5], fill=(210, 204, 190))
        d.text((bx, byy), tag, font=f_tag,
               fill=tag_colors.get(tag, GREY))
        hl = wrap(d, head, f_bh, col_w)
        draw_text_block(d, bx, byy + 13, hl[:2], f_bh, INK, leading=16)

    # ---- ticker: one flowing paragraph, sources + count on its last line ----
    ty = gy + 8 * row_h + 6
    d.rectangle([M, ty, W - M, ty + 2], fill=RULE)
    f_tick = font(SANS, 13)
    para = "   •   ".join(TICKER)
    lines = wrap(d, para, f_tick, W - 2 * M - 4)
    y = ty + 8
    y = draw_text_block(d, M + 2, y, lines, f_tick, (40, 38, 34), leading=15)
    # ---- footer ----
    fy = H - 24
    d.rectangle([M, fy - 6, W - M, fy - 5], fill=RULE)
    f_foot = font(SANS, 12)
    d.text((M, fy), FOOTER, font=f_foot, fill=GREY)
    count = f"{STORY_COUNT} STORIES"
    d.text((W - M - d.textlength(count, font=f_foot), fy), count,
           font=font(SANS_B, 12), fill=RED)

    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    img.save("entry.png", "JPEG", quality=88, optimize=True)
    if out:
        os.makedirs(out, exist_ok=True)
        img.save(os.path.join(out, "entry.png"), "JPEG", quality=88,
                 optimize=True)
    print(f"stories={STORY_COUNT} size={os.path.getsize('entry.png')} bytes")

if __name__ == "__main__":
    main()
