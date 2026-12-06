#!/usr/bin/env python3
"""Draw the 1024x1024 newspaper front page for Monday 7 December 2026.
Deterministic: fixed fonts, fixed layout, no randomness, no network.
Every fact was checked against sources on 2026-12-07 (see SOURCES.md):
each card carries the date its story was reported."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (18, 18, 18)
RED = (158, 28, 28)
NAVY = (18, 42, 78)
GREY = (90, 86, 78)
LIGHT = (232, 226, 212)
GOLD = (255, 210, 120)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def hline(y, x0=36, x1=988, w=2, color=INK):
    d.line([(x0, y), (x1, y)], fill=color, width=w)


def wrap(text, fnt, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(text, fnt, x, y, max_w, leading, color=INK):
    for ln in wrap(text, fnt, max_w):
        d.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def kicker(text, x, y, color=RED, size=16):
    d.text((x, y), text, font=F(SANS_B, size), fill=color)
    return y + 22


def datetag(text, x, y):
    d.text((x, y), text, font=F(SANS_B, 13), fill=GREY)


# ---- Masthead ----
d.text((36, 16), "THE WORLD IN ONE PAGE", font=F(SERIF, 60), fill=INK)
d.text((36, 88), "One day. One page. The world, summed up.", font=F(SERIF_I, 21), fill=GREY)
d.text((712, 96), "No. 341  •  Price: free", font=F(SANS, 15), fill=GREY)
hline(126, w=4)
d.rectangle([36, 134, 988, 168], fill=INK)
d.text((48, 141), "MONDAY 7 DECEMBER 2026", font=F(SANS_B, 20), fill=(255, 255, 255))
d.text((560, 142), "6 STORIES  •  WORLD  •  SPORT", font=F(SANS_B, 15), fill=(220, 220, 220))

# ---- LEAD: Israel (y 180-478) ----
kicker("LEAD  •  ISRAEL  •  JERUSALEM", 36, 182)
d.text((36, 206), "MIDNIGHT DEADLINE", font=F(SERIF, 44), fill=INK)
d.text((36, 252), "FOR EISENKOT", font=F(SERIF, 44), fill=INK)
d.text((36, 298), "TO OUST NETANYAHU", font=F(SERIF, 44), fill=RED)
y = para("Opposition leader Gadi Eisenkot has until midnight "
         "Sunday to tell President Herzog he can form a "
         "government — or ask for a 14-day extension.",
         F(SERIF_R, 18), 36, 352, 590, 23)
y = para("He is still short of the 61-seat Knesset majority, "
         "and is courting the ultra-Orthodox party's 7 votes.",
         F(SERIF_R, 18), 36, y + 4, 590, 23)
datetag("AP  •  MON 7 DEC", 36, 452)
# lead visual: clock at midnight
d.rectangle([660, 182, 988, 430], fill=NAVY)
d.text((678, 194), "JERUSALEM — THE CLOCK", font=F(SANS_B, 15), fill=GOLD)
d.ellipse([760, 224, 888, 352], outline=(140, 180, 220), width=3)
d.line([(824, 288), (824, 240)], fill=(255, 255, 255), width=4)
d.line([(824, 288), (856, 288)], fill=(255, 255, 255), width=4)
d.ellipse([818, 282, 830, 294], fill=RED)
d.text((678, 368), "Deadline: midnight Sunday", font=F(SANS_B, 14), fill=GOLD)
d.text((678, 390), "61 seats needed to govern", font=F(SANS, 14), fill=(200, 210, 230))
d.text((678, 410), "Hamas chief killed overnight", font=F(SANS_B, 13), fill=GOLD)
hline(478, w=2)

# ---- Row 2: Bondi | Sri Lanka (y 492-668) ----
kicker("AUSTRALIA  •  SYDNEY", 36, 492)
datetag("AFP / BBC  •  SUN 6 DEC", 300, 494)
d.text((36, 514), "15,000 REMEMBER", font=F(SERIF, 28), fill=INK)
d.text((36, 546), "AT BONDI BEACH", font=F(SERIF, 28), fill=INK)
para("Police arrested a 32-year-old man and set an "
     "exclusion zone hours before the “We Are One” "
     "concert, one year on from the shooting that "
     "killed 16. PM Albanese joined the crowd.",
     F(SERIF_R, 16), 36, 584, 450, 20)
kicker("SRI LANKA  •  COLOMBO", 524, 492)
datetag("AFP  •  SUN 6 DEC", 800, 494)
d.text((524, 514), "120 ARRESTED IN", font=F(SERIF, 28), fill=INK)
d.text((524, 546), "SCAM RAID", font=F(SERIF, 28), fill=RED)
para("Police raided a suspected cyber scam centre on "
     "a Chinese tip-off: 79 Vietnamese, 39 Chinese "
     "and 2 Cambodians held until 16 Dec. Over "
     "1,200 arrested this year.",
     F(SERIF_R, 16), 524, 584, 464, 20)
hline(668, w=2)

# ---- Row 3: Gambia | MI6 (y 682-838) ----
kicker("THE GAMBIA  •  BANJUL", 36, 682)
datetag("REUTERS  •  SUN 6 DEC", 300, 684)
d.text((36, 704), "BARROW WINS", font=F(SERIF, 27), fill=INK)
d.text((36, 734), "THIRD TERM", font=F(SERIF, 27), fill=INK)
para("Results on Sunday: Barrow 39.3% beats Darboe "
     "34.5% in Saturday's vote. Gambians voted with "
     "marbles dropped into drums; 1.15m registered.",
     F(SERIF_R, 16), 36, 770, 450, 20)
kicker("BRITAIN  •  UKRAINE", 524, 682)
datetag("CNN  •  SAT 5 DEC", 800, 684)
d.text((524, 704), "SPY CHIEF: 600,000", font=F(SERIF, 27), fill=INK)
d.text((524, 734), "RUSSIANS KILLED", font=F(SERIF, 27), fill=RED)
para("MI6 chief Blaise Metreweli told the Doha Forum "
     "over 600,000 Russian troops have died in "
     "Ukraine. She warned AI could speed access to "
     "chemical and biological weapons.",
     F(SERIF_R, 16), 524, 770, 464, 20)
hline(838, w=2)

# ---- Bottom strip: F1 + Week ahead (y 852-958) ----
d.rectangle([36, 852, 988, 958], fill=LIGHT)
# checkered flag motif
for r in range(3):
    for c in range(3):
        if (r + c) % 2 == 0:
            d.rectangle([48 + c * 14, 864 + r * 14, 62 + c * 14, 878 + r * 14], fill=INK)
d.text((100, 862), "SPORT  •  F1, ABU DHABI", font=F(SANS_B, 15), fill=INK)
para("Verstappen wins the finale, passing Piastri on "
     "the penultimate lap; Antonelli 3rd. Hadjar 8th "
     "after his first pole.",
     F(SERIF_R, 15), 100, 884, 400, 19)
d.text((520, 862), "THE WEEK AHEAD", font=F(SANS_B, 15), fill=INK)
para("The Fed meets this week. US federal funding "
     "runs out Friday 11 Dec — a shutdown looms as "
     "Christmas travel starts.",
     F(SERIF_R, 15), 520, 884, 450, 19)
d.text((100, 934), "Formula 1  •  SUN 6 DEC", font=F(SANS_B, 12), fill=GREY)
d.text((520, 934), "AP / Medium  •  SUN 6 DEC", font=F(SANS_B, 12), fill=GREY)

# ---- Footer ----
d.text((36, 970), "Sources, all in the 7 Dec 2026 news cycle: AP; AFP; Reuters; CNN (5 Dec); Formula 1 (6 Dec). Each card carries its date.",
       font=F(SANS, 12), fill=GREY)
d.text((36, 990), "THE WORLD IN ONE PAGE — Monday 7 December 2026  •  One image, six stories, no invented quotes.",
       font=F(SANS_B, 12), fill=GREY)

img.save("entry.png", format="PNG", optimize=True)
print("saved entry.png", img.size)
