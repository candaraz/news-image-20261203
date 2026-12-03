#!/usr/bin/env python3
"""Render THE WORLD TODAY front page for Thursday 3 December 2026."""
from PIL import Image, ImageDraw, ImageFont
import textwrap, os

W, H = 1024, 1024
BG = (253, 251, 243)
INK = (18, 18, 18)
GREY = (70, 70, 70)
ACCENT = (150, 22, 22)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_text(x, y, text, font, fill=INK, maxw=None, lh=None):
    lines = wrap(text, font, maxw) if maxw else [text]
    if lh is None:
        lh = font.size + 3
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

# --- Masthead ---
d.rectangle([0, 0, W, 6], fill=ACCENT)
f_mast = F(SERIF_B, 66)
title = "THE WORLD TODAY"
tw = d.textlength(title, font=f_mast)
d.text(((W - tw) / 2, 12), title, font=f_mast, fill=INK)
d.line([24, 88, W - 24, 88], fill=INK, width=3)
d.line([24, 93, W - 24, 93], fill=INK, width=1)
f_tag = F(SANS, 11)
tag = "ALL THE DAY'S NEWS  •  ONE PAGE  •  NO. 3,412"
tw = d.textlength(tag, font=f_tag)
d.text(((W - tw) / 2, 98), tag, font=f_tag, fill=GREY)

# --- Date bar (unmissable) ---
d.rectangle([0, 118, W, 162], fill=INK)
f_date = F(SANS_B, 30)
date = "THURSDAY  3  DECEMBER  2026"
tw = d.textlength(date, font=f_date)
d.text(((W - tw) / 2, 125), date, font=f_date, fill=(255, 255, 255))

# --- Lead story ---
y = 172
f_kicker = F(SANS_B, 13)
d.text((24, y), "LEAD STORY  •  BEIJING", font=f_kicker, fill=ACCENT)
y += 20
f_lead = F(SERIF_B, 33)
y = draw_text(24, y, "Kim Jong Un in Beijing: Xi rolls out red carpet as old allies pledge closer ties",
              f_lead, maxw=W - 48, lh=38)
y += 4
f_body = F(SANS, 13)
y = draw_text(24, y, "North Korea's leader makes his first state visit to China in years, meeting President Xi in Beijing. "
                     "Both sides vow deeper cooperation — a warm embrace shadowed by friction over Russia and Donald Trump.",
              f_body, fill=(35, 35, 35), maxw=W - 48, lh=17)
y += 8
d.line([24, y, W - 24, y], fill=INK, width=2)
y += 10
top_y = y

# --- Columns ---
SECTIONS = [
    ("WORLD", [
        ("Rubio warns Ukraine war could spill over",
         "US top diplomat says the conflict risks widening with dangers he calls unimaginable."),
        ("German embassy in Kyiv damaged, 25 killed",
         "Russian strikes across Ukraine leave 25 dead and hit Germany's embassy in the capital."),
        ("NATO allies split over US Ukraine plan",
         "Washington's new initiative divides the alliance as fighting grinds on."),
        ("Rain floods 20,000 Gaza shelters",
         "Heavy rain swamps around 20,000 temporary shelters across Gaza."),
        ("Israel razes six West Bank outposts",
         "Army demolishes settler outposts in a rare move against settler violence."),
        ("Hundreds feared dead off Mauritania",
         "A migrant boat disaster leaves hundreds missing and feared drowned."),
        ("Gunmen kill over 40 in Nigeria villages",
         "Village attacks kill more than 40 people, with hundreds still missing."),
        ("UAE quits Sudan peace group",
         "Emirates pull out as efforts to end Sudan's war falter again."),
        ("Senegal urges TikTok to curb boat videos",
         "Dakar asks the app to remove migrant-boat posts as deaths at sea surge."),
        ("Hezbollah backers protest in Beirut again",
         "Supporters rally in the capital for a second straight evening."),
    ]),
    ("POLITICS", [
        ("India reserves a third of seats for women",
         "Lok Sabha passes both bills 363 votes: seats rise 790 to 850, one in three for women."),
        ("Britain summons China's ambassador",
         "London protests an alleged stun-baton threat against demonstrators."),
        ("Belarus officer jailed in Swiss court",
         "Former special-forces officer sentenced over an enforced disappearance."),
        ("Top US court weighs rifle bans",
         "Supreme Court hears challenge to state bans on assault-style rifles."),
        ("Epstein estate $35m deal approved",
         "Judge backs $35 million settlement; files bill passes Senate, heads to Trump."),
        ("Schumer survives leadership challenge",
         "Democratic leader holds his post after a challenge from within his party."),
        ("Trump clears US military aid for Syria",
         "Syria is approved to receive American military assistance."),
        ("Paraguay ex-first lady charged",
         "Money-laundering charges follow the collapse of the Ueno bank."),
    ]),
    ("MARKETS", [
        ("Oil climbs above $95 a barrel",
         "Brent jumps as shipping tensions flare around the Strait of Hormuz."),
        ("Sensex sinks 852 points in second fall",
         "Sensex closes at 83,630 and Nifty at 25,670, down for a second day."),
        ("Bitcoin drops below $60,000",
         "The world's biggest cryptocurrency slides under the $60,000 mark."),
        ("Yen breaks 160 to the dollar",
         "Finance minister warns Tokyo is ready to take bold action."),
        ("Tata puts Rs 11,500 crore into Air India",
         "Infusion follows the airline's Rs 22,238 crore annual loss."),
    ]),
    ("TECH & SCIENCE", [
        ("Nvidia chief grilled on Capitol Hill",
         "Jensen Huang and Nvidia's top lawyer face senators over AI chips reaching China."),
        ("China tests space-based weapon, US says",
         "The Pentagon confirms Beijing has tested a new weapon in space."),
        ("Dutch PM: US ASML plan 'extremely unwise'",
         "Netherlands resists a US push to tighten chip-tool exports to China."),
        ("SpaceX eyes a booster's 15th flight",
         "Falcon launch set for Dec 4 as revenue leaps 161% to $14.58 billion."),
        ("Ancient mountains bigger than Everest",
         "Scientists find traces of a range larger than any on Earth today."),
        ("Meta explores renting Google AI chips",
         "Talks come as Gemini adds live audio and translation tools."),
        ("Canada probes AI-linked cyberattacks",
         "Suspected AI-enabled hacks breach government networks in Ottawa."),
    ]),
    ("SPORT", [
        ("Gukesh draws, Sindarov keeps chess lead",
         "Game 7 drawn in Geneva; Sindarov stays two points ahead for the world title."),
        ("Rain-hit India–New Zealand Test drawn",
         "Second Test ends level, series shared 0–0; KL Rahul is player of the series."),
        ("Flash-flood emergency in Los Angeles",
         "Winter storm brings emergency flood warnings across Southern California."),
        ("Chile frees French athletes in art case",
         "Judge releases athletes held after posing at an off-limits geoglyph."),
    ]),
    ("CULTURE", [
        ("Warren Buffett dies aged 96",
         "Tributes from Obama, Clinton and finance chiefs honour the Berkshire chairman."),
        ("Actor Michael Caine dies aged 93",
         "Britain mourns one of its most loved screen stars."),
        ("'Slopaganda' is Word of the Year",
         "Oxford names the term for AI-made propaganda flooding the internet."),
        ("Nobel peace chief will not serve again",
         "Norway's Labour says the committee chair gets no new term, days before the ceremony."),
        ("Bali forum targets 6% growth",
         "Indonesia's New Asia Forum opens, setting a 6% goal for 2027."),
        ("COP31 opens split over fossil fuels",
         "Climate talks begin with deep divisions over the future of oil and gas."),
        ("Pacific drought deepens in El Niño",
         "Island communities are pushed to their limits as the drought bites."),
    ]),
]

COL_W = (W - 48 - 24) // 3
f_sec = F(SANS_B, 14)
f_head = F(SANS_B, 12)
f_sum = F(SANS, 10)

# assign sections to columns: col0 WORLD+MARKETS, col1 POLITICS+SPORT, col2 TECH+CULTURE
columns = [[SECTIONS[0], SECTIONS[2]], [SECTIONS[1], SECTIONS[4]], [SECTIONS[3], SECTIONS[5]]]

for ci, col in enumerate(columns):
    x = 24 + ci * (COL_W + 12)
    cy = top_y
    if ci > 0:
        d.line([x - 6, top_y, x - 6, H - 28], fill=(190, 185, 170), width=1)
    for name, items in col:
        d.rectangle([x, cy, x + COL_W, cy + 20], fill=INK)
        d.text((x + 6, cy + 3), name, font=f_sec, fill=(255, 255, 255))
        cy += 25
        for head, summ in items:
            cy = draw_text(x, cy, head, f_head, maxw=COL_W, lh=14)
            cy = draw_text(x, cy, summ, f_sum, fill=GREY, maxw=COL_W, lh=12)
            cy += 5
        cy += 4

d.line([24, H - 22, W - 24, H - 22], fill=INK, width=2)
f_foot = F(SANS_B, 10)
foot = "THE WORLD TODAY  •  THURSDAY 3 DECEMBER 2026  •  42 STORIES FROM EVERY CONTINENT"
tw = d.textlength(foot, font=f_foot)
d.text(((W - tw) / 2, H - 18), foot, font=f_foot, fill=INK)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("saved", out, img.size)
