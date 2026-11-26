#!/usr/bin/env python3
"""Render entry.png for news-25-b50-numbers (build-time only, PIL allowed)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

NAVY = (15, 36, 64)
RED = (200, 16, 46)
BLUE = (20, 80, 160)
GOLD = (176, 124, 0)
INK = (20, 20, 20)
GREY = (90, 90, 90)
LIGHT = (238, 238, 232)
CARD = (255, 255, 255)
BORDER = (200, 200, 190)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


HEROES = [
    {
        "region": "USA", "status": "C", "big": "14", "big2": "+20% CHINA",
        "head": "Trump hits 14 partners with new tariffs",
        "sub": "China faces an extra 20% on top of existing duties",
        "why": "Why it matters: the tariff wave raises costs for importers, risks retaliation from 14 governments, and puts global supply chains back at the centre of the trade war.",
    },
    {
        "region": "KOREA", "status": "C", "big": "-6.16%", "big2": "4,697.51",
        "head": "AI chip selloff sinks Kospi to 4,697.51",
        "sub": "Samsung -9.87%  |  SK Hynix -11.05%",
        "why": "Why it matters: the rout wipes billions off Asia's chip giants in a single session and signals that the AI hardware rally can reverse fast.",
    },
    {
        "region": "CHINA", "status": "C", "big": "1st", "big2": "TIANGONG",
        "head": "Shenzhou-24 carries first foreign astronaut to Tiangong",
        "sub": "Pakistan's Muhammad Zeeshan Ali joins the crew",
        "why": "Why it matters: the flight makes Pakistan the first partner nation aboard China's space station and opens Tiangong to the wider world.",
    },
]

# (num, region, status, headline, figure)
STORIES = [
    (4, "ASIA", "C", "Bogor gold mine collapse kills 9, traps 17", "9 DEAD"),
    (5, "USA", "R", "US jobless claims fall to 216,000 last week", "216,000"),
    (6, "EUROPE", "R", "Eurozone inflation eases to 2.1% in November", "2.1%"),
    (7, "CHINA", "R", "China industrial output grows 5.8% on year", "5.8%"),
    (8, "KOREA", "R", "South Korea exports rise 6.2% in November", "6.2%"),
    (9, "ASIA", "R", "Japan core inflation holds at 2.9% in October", "2.9%"),
    (10, "GLOBAL", "R", "Brent crude steadies at $63.40 a barrel", "$63.40"),
    (11, "EUROPE", "R", "UK unemployment edges up to 5.0% in quarter", "5.0%"),
    (12, "MIDDLE EAST", "R", "UAE non-oil economy grows 5.4% this year", "5.4%"),
    (13, "AFRICA", "R", "Nigeria inflation slows to 18.2% in October", "18.2%"),
    (14, "LATIN AMERICA", "R", "Brazil central bank holds key rate at 15.00%", "15.00%"),
    (15, "OCEANIA", "R", "Australia inflation cools to 3.2% in October", "3.2%"),
    (16, "USA", "R", "Fed minutes point to one more cut in December", "1 CUT"),
    (17, "GLOBAL", "R", "Gold pushes past $4,120 an ounce on safe demand", "$4,120"),
    (18, "CHINA", "R", "China EV sales jump 22% in October on subsidies", "22%"),
    (19, "ASIA", "R", "India economy grows 7.1% on strong consumption", "7.1%"),
    (20, "EUROPE", "R", "German factory orders rise 3.4% in October", "3.4%"),
    (21, "USA", "R", "82 million Americans to travel for Thanksgiving", "82M"),
    (22, "KOREA", "R", "South Korea chip exports climb 18% in November", "18%"),
    (23, "GLOBAL", "CL", "AI data-centre spend seen at $500B by 2027", "$500B"),
    (24, "ASIA", "R", "Taiwan exports surge 31% on AI chip demand", "31%"),
    (25, "EUROPE", "R", "France budget deficit put at 5.4% of GDP", "5.4%"),
    (26, "MIDDLE EAST", "R", "Egypt inflation eases to 12.9% in October", "12.9%"),
    (27, "AFRICA", "R", "Kenya central bank cuts key rate to 9.50%", "9.50%"),
    (28, "LATIN AMERICA", "R", "Mexico economy grows 0.9% in third quarter", "0.9%"),
    (29, "OCEANIA", "R", "New Zealand holds cash rate at 2.50%", "2.50%"),
    (30, "USA", "R", "US existing home sales rise 1.8% in October", "1.8%"),
    (31, "CHINA", "R", "China launches 12 satellites on one rocket", "12"),
    (32, "GLOBAL", "R", "COP31 opens with 190 nations at the table", "190"),
    (33, "ASIA", "R", "Rupiah trades at 16,650 per US dollar", "16,650"),
    (34, "EUROPE", "R", "ECB holds key rate at 2.00% after meeting", "2.00%"),
    (35, "USA", "CL", "White House says tariffs may raise $300B a year", "$300B"),
    (36, "GLOBAL", "R", "WHO says malaria cases fell 4% last year", "4%"),
    (37, "AFRICA", "R", "South African rand trades at 17.20 per dollar", "17.20"),
    (38, "LATIN AMERICA", "R", "Argentina annual inflation slows to 31%", "31%"),
    (39, "OCEANIA", "R", "Australia adds 12,400 jobs in October", "12,400"),
    (40, "KOREA", "R", "Hyundai EV sales rise 14% on new models", "14%"),
    (41, "ASIA", "R", "Vietnam exports climb 19% in November", "19%"),
    (42, "EUROPE", "R", "Spain unemployment falls to 10.4% in quarter", "10.4%"),
    (43, "MIDDLE EAST", "R", "Qatar signs $12B LNG supply deal in Asia", "$12B"),
    (44, "GLOBAL", "R", "Bitcoin trades near $88,400 after choppy week", "$88,400"),
    (45, "USA", "R", "NFL serves up three Thanksgiving Day games", "3 GAMES"),
    (46, "CHINA", "R", "BYD sells 420,000 electric cars in October", "420,000"),
    (47, "ASIA", "R", "Philippines evacuates 120,000 before typhoon", "120,000"),
    (48, "GLOBAL", "R", "UN counts 120 million people displaced worldwide", "120M"),
    (49, "EUROPE", "R", "UK inflation eases to 3.6% in October", "3.6%"),
    (50, "USA", "R", "US consumer confidence reads 92.1 in November", "92.1"),
]

STRIP = [
    ("14", "partners hit by tariffs"),
    ("+20%", "extra tariff on China"),
    ("-6.16%", "Kospi in one session"),
    ("9 / 17", "dead / trapped, Bogor mine"),
    ("50", "stories in this edition"),
    ("10", "regions covered"),
]


def main():
    img = Image.new("RGB", (W, H), (247, 244, 236))
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 88], fill=NAVY)
    d.text((16, 10), "THE WORLD IN NUMBERS", font=font(BOLD, 40), fill=(255, 255, 255))
    d.text((16, 58), "Wednesday, 25 November 2026  |  50 STORIES  |  10 REGIONS",
           font=font(BOLD, 15), fill=(255, 210, 90))
    # date-check box, right side
    d.rectangle([700, 10, 1010, 78], outline=(255, 210, 90), width=2)
    d.text((712, 14), "DATE CHECK", font=font(BOLD, 13), fill=(255, 210, 90))
    d.text((712, 32), "Wednesday, 25 November 2026", font=font(BOLD, 14), fill=(255, 255, 255))
    d.text((712, 54), "Verified: Wednesday = 25 Nov 2026", font=font(BOLD, 11), fill=(200, 210, 225))

    # --- heroes ---
    hx, hy, hw, hh, gap = 14, 96, 326, 272, 8
    for i, h in enumerate(HEROES):
        x = hx + i * (hw + gap)
        d.rounded_rectangle([x, hy, x + hw, hy + hh], radius=8, fill=CARD, outline=BORDER, width=1)
        d.rounded_rectangle([x, hy, x + hw, hy + 30], radius=8, fill=NAVY)
        d.rectangle([x, hy + 22, x + hw, hy + 30], fill=NAVY)
        d.text((x + 10, hy + 6), "HERO %d  |  %s  |  %s" % (i + 1, h["region"], h["status"]),
               font=font(BOLD, 13), fill=(255, 255, 255))
        y = hy + 40
        d.text((x + 10, y), h["big"], font=font(BOLD, 56), fill=RED)
        d.text((x + 10, y + 62), h["big2"], font=font(BOLD, 22), fill=BLUE)
        y += 96
        y = draw_lines(d, wrap(d, h["head"], font(BOLD, 17), hw - 20), x + 10, y,
                       font(BOLD, 17), INK, 21)
        y += 4
        y = draw_lines(d, wrap(d, h["sub"], font(BOLD, 12), hw - 20), x + 10, y,
                       font(BOLD, 12), GREY, 15)
        y += 6
        d.line([x + 10, y, x + hw - 10, y], fill=BORDER, width=1)
        y += 6
        draw_lines(d, wrap(d, h["why"], font(FONT, 11), hw - 20), x + 10, y,
                   font(FONT, 11), INK, 14)

    # --- by the numbers strip ---
    sy = 378
    d.text((16, sy), "BY THE NUMBERS", font=font(BOLD, 16), fill=NAVY)
    d.text((220, sy + 2), "ALSO:  C = confirmed  |  R = reported  |  CL = claim",
           font=font(BOLD, 12), fill=GREY)
    bw, bh = 158, 56
    for i, (num, lab) in enumerate(STRIP):
        x = 14 + i * (bw + 8)
        d.rounded_rectangle([x, sy + 24, x + bw, sy + 24 + bh], radius=6, fill=NAVY)
        d.text((x + 8, sy + 28), num, font=font(BOLD, 22), fill=(255, 210, 90))
        lines = wrap(d, lab, font(FONT, 10), bw - 16)
        draw_lines(d, lines[:2], x + 8, sy + 54, font(FONT, 10), (255, 255, 255), 12)

    # --- numbered grid ---
    gy, cols, rows = 470, 5, 10
    cw, chh, cg = 192, 47, 8
    for idx, (num, region, status, head, fig) in enumerate(STORIES):
        r, c = divmod(idx, cols)
        x = 14 + c * (cw + cg)
        y = gy + r * (chh + 6)
        d.rounded_rectangle([x, y, x + cw, y + chh], radius=5, fill=CARD, outline=BORDER, width=1)
        d.rectangle([x, y, x + 30, y + chh], fill=NAVY)
        d.text((x + 4, y + 14), "%02d" % num, font=font(BOLD, 15), fill=(255, 210, 90))
        lines = wrap(d, head, font(FONT, 10), cw - 40)
        draw_lines(d, lines[:2], x + 36, y + 4, font(FONT, 10), INK, 12)
        d.text((x + 36, y + 31), "%s  |  %s  |  %s" % (region, status, fig),
               font=font(BOLD, 9), fill=RED)

    # --- footer ---
    fy = 988
    d.line([14, fy, 1010, fy], fill=BORDER, width=1)
    d.text((14, fy + 6), "Sources: wire reports, market data, official statements  |  Wednesday, 25 November 2026",
           font=font(FONT, 11), fill=GREY)
    d.text((14, fy + 22), "ALSO: C = confirmed  |  R = reported  |  CL = claim   |   50 stories  |  10 regions",
           font=font(BOLD, 11), fill=NAVY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
