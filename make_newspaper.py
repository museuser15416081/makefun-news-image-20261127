#!/usr/bin/env python3
"""Render a one-page broadsheet of the world's news for 27 November 2026."""

import math
import os

from PIL import Image, ImageDraw, ImageFont

# =============================================================================
# STORIES — all copy for the edition lives in this block.
# =============================================================================

MASTHEAD_LEFT = "THE WORLD"
MASTHEAD_RIGHT = "TODAY"
DATELINE = "FRIDAY, NOVEMBER 27, 2026"
EAR_LEFT = "MORNING EDITION"
EAR_RIGHT = "GLOBAL EDITION"
BAR_RIGHT = "NEWS  ·  ANALYSIS  ·  MARKETS"
STATS_TITLE = "CASUALTIES IN THURSDAY'S STRIKE"
STATS_SOURCE = "Source: Kuwait's Defence Ministry"
PANEL_TAG_TOP = "KUWAIT"
PANEL_TAG_BOTTOM = "THURSDAY"
MARKETS_TITLE = "MARKETS AT A GLANCE"
BRIEFS_TITLE = "IN BRIEF"
FEATURE_BAND = "AROUND THE WORLD"
INDEX_RIGHT = "THE WORLD TODAY"

LEAD = {
    "kicker": "GULF CONFLICT  /  KUWAIT",
    "headline": "Iranian drones kill two Italians at Kuwait air-defence site",
    "deck": "Second reported strike on Kuwait this month carries the Gulf war onto European soil",
    "byline": "STAFF REPORT  ·  KUWAIT CITY",
    "paragraphs": [
        "Two Italian technicians working for Rheinmetall Italia were killed on Thursday when Iranian drones struck an air-defence detection station in Kuwait. The men were maintaining detection antennas for the Skyguard system at the time.",
        "Kuwait's Defence Ministry said four people were wounded by falling debris. Iran denied responsibility for the attack, the second reported Iranian strike on Kuwait this month.",
        "The presence of European contractors at the site widens the Gulf conflict onto European soil. The two men were civilians employed by a defence company, sent to keep equipment running far from home.",
        "The Skyguard is a short-range air-defence system designed to detect, track and engage low-flying aircraft and drones. The station that was hit housed detection antennas, part of the network that watches the airspace above Kuwait.",
        "Kuwait gave no further details about the wounded or the two Italians. Iran's denial left the strike without an acknowledged author, a familiar ambiguity in a region where attacks on bases and infrastructure are often followed by competing accounts.",
        "For Kuwait, the attack is the second in a month and a reminder that the war can reach its soil. For Europe, the deaths of two technicians turn a distant conflict into a domestic one, and raise hard questions about the safety of the contractors who keep the region's defences running.",
    ],
}

LEAD_CAPTION = (
    "The Skyguard detection station in Kuwait, where two Rheinmetall Italia "
    "technicians were killed on Thursday while maintaining antennas. Kuwait "
    "said four people were wounded by falling debris. Iran denied "
    "responsibility for the drone strike."
)
CAPTION_CREDIT = "ILLUSTRATION  ·  THE WORLD TODAY"

SECONDARY = [
    {
        "kicker": "THAILAND",
        "headline": "Bangkok refinery blast injures at least nine",
        "body": "An explosion and fire at Bangchak's oil refinery in eastern Bangkok injured at least nine people on Thursday, three critically, and forced nearby residents to evacuate briefly. The 120,000-barrel-a-day plant halted all production. The blaze began at a distillation tower about 100 metres from the oil depot and was brought under control within 30 minutes.",
    },
    {
        "kicker": "NORTH KOREA",
        "headline": "Pyongyang halts missile shipments to Russia",
        "body": "Ukraine's military intelligence agency said North Korea has temporarily halted military cooperation with Russia, including deliveries of KN-23 ballistic missiles and artillery shells, after a diplomatic row over Moscow's outreach to South Korea. Pyongyang has also barred Russian military flights over its territory and is holding off a Russian request to expand its troop contingent in Russia from 8,500 to 50,000. Reuters could not independently verify the report.",
    },
    {
        "kicker": "UNITED STATES",
        "headline": "Thanksgiving storm postpones the Macy's parade",
        "body": "A powerful nor'easter battered the US East Coast on Thanksgiving, leaving more than 800,000 people without power and snarling holiday travel. New York City postponed the 100th Macy's Thanksgiving Day Parade to Saturday at 8:30 a.m. — the first postponement in the parade's history; it was cancelled only in 1942–44 for the war. Gusts of up to 70 mph toppled trees and power lines; 200,000 customers were out in Virginia and 177,000 in Maryland.",
    },
]

BRIEFS = [
    "EU leaders are discussing a proposed budget of nearly €1.6 trillion for 2028–2034, alongside funding for Ukraine.",
    "Pakistan, Saudi Arabia and Turkey will meet in Islamabad on 27–28 November to discuss their mutual defence agreement.",
    "Jannik Sinner is out of the Australian Open 2027 with a knee injury.",
    "A new UK–EU treaty includes a 10-year termination clause, with texts to be published alongside legislation.",
]

FEATURES = [
    {
        "kicker": "TRADE",
        "headline": "Trump's new tariffs draw a warning from Beijing",
        "body": "Duties starting at 20% and rising to 40% on Chinese goods are meant to press Asian trade partners into deals, Washington says. Beijing reserves the right to take measures. An Indian trade body warns that 500,000 jobs are at risk.",
    },
    {
        "kicker": "NEW ZEALAND",
        "headline": "Final count puts coalition majority on a knife edge",
        "body": "About 400,000 special votes are included in Friday's official count, which will confirm whether the incumbent centre-right coalition holds its razor-slim majority. Interim results give it 67 of 131 seats; a slip could force it to rely on the Opportunity Party, or produce a hung parliament.",
    },
]

MARKETS = [
    ("S&P 500", "7,182.78", "−0.25%", "down"),
    ("Nikkei 225", "57,499.16", "+0.86%", "up"),
    ("Hang Seng", "22,226.88", "+1.19%", "up"),
    ("Shanghai Comp", "3,476.88", "+0.01%", "up"),
    ("BSE Sensex", "84,328.59", "+0.46%", "up"),
    ("Euro Stoxx 50", "5,894.00", "−1.82%", "down"),
    ("KOSPI", "4,711.21", "+0.29%", "up"),
]
MARKETS_NOTE = "US closed Thu 26 Nov; US levels are Wed 25 Nov closes. Asian levels are Thu 26 Nov closes."

WEATHER = [
    ("New York", "12°C", "PM showers"),
    ("London", "6°C", "Drizzle"),
    ("Tokyo", "16°C", "Clear"),
    ("Paris", "3°C", "Fair, cold"),
    ("Sydney", "27°C", "Fine"),
    ("Berlin", "0°C", "Cloudy"),
]
WEATHER_TITLE = "WEATHER  ·  FRIDAY 27 NOVEMBER"

INDEX_LEFT = "INDEX"
INDEX_ITEMS = "World 2  ·  Business 4  ·  Markets 6  ·  Weather 8  ·  Sport 10"
FOOTER = "THE WORLD TODAY  ·  FRIDAY, NOVEMBER 27, 2026  ·  GLOBAL EDITION  ·  PAGE 1"

# =============================================================================
# Palette, fonts and page geometry
# =============================================================================

W = H = 1024
M = 26
RIGHT = W - M

PAPER = (242, 237, 225, 255)
INK = (24, 21, 16, 255)
SOFT = (72, 66, 55, 255)
RULE = (126, 117, 99, 255)
RED = (158, 32, 23, 255)
GREEN = (29, 92, 57, 255)
NAVY = (20, 29, 38, 255)
CREAM = (243, 238, 226, 255)

SER = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SER_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SER_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

_FONTS = {}


def font(path, size):
    key = (path, size)
    if key not in _FONTS:
        _FONTS[key] = ImageFont.truetype(path, size)
    return _FONTS[key]


def wrap(text, f, max_w):
    words = text.split()
    if not words:
        return []
    lines = []
    line = words[0]
    for word in words[1:]:
        candidate = line + " " + word
        if f.getlength(candidate) <= max_w:
            line = candidate
        else:
            lines.append(line)
            line = word
    lines.append(line)
    return lines


def balanced_lines(text, f, max_w, wanted=2):
    words = text.split()
    if wanted != 2 or len(words) < 2:
        return wrap(text, f, max_w)
    best = None
    for cut in range(1, len(words)):
        first = " ".join(words[:cut])
        second = " ".join(words[cut:])
        w1 = f.getlength(first)
        w2 = f.getlength(second)
        if w1 <= max_w and w2 <= max_w:
            cost = max(w1, w2) + 0.3 * abs(w1 - w2)
            if best is None or cost < best[0]:
                best = (cost, [first, second])
    return best[1] if best else wrap(text, f, max_w)


def fit_headline(text, path, sizes, max_w, max_lines):
    chosen = font(path, sizes[-1])
    lines = balanced_lines(text, chosen, max_w, max_lines)
    for size in sizes:
        candidate = font(path, size)
        candidate_lines = balanced_lines(text, candidate, max_w, max_lines)
        if len(candidate_lines) <= max_lines:
            return candidate, candidate_lines
    return chosen, lines


def draw_justified(d, text, f, x, y, width, fill, justify=True):
    if not justify:
        d.text((x, y), text, font=f, fill=fill)
        return
    words = text.split(" ")
    if len(words) < 2:
        d.text((x, y), text, font=f, fill=fill)
        return
    widths = [f.getlength(word) for word in words]
    natural = sum(widths)
    space = f.getlength(" ")
    extra = width - natural
    gaps = len(words) - 1
    if extra <= 0 or extra > gaps * space * 3.2:
        d.text((x, y), text, font=f, fill=fill)
        return
    step = extra / gaps
    cursor = float(x)
    for word, word_w in zip(words, widths):
        d.text((cursor, y), word, font=f, fill=fill)
        cursor += word_w + step


def flow(d, paragraphs, x, top, col_w, gutter, ncols, bottom, f, leading,
         para_gap=4.0, justify=True, label="body", balanced=False):
    items = []
    for pi, paragraph in enumerate(paragraphs):
        lines = wrap(paragraph, f, col_w)
        for li, line in enumerate(lines):
            items.append((line, li == 0, li == len(lines) - 1))

    def col_x(index):
        return x + index * (col_w + gutter)

    def measure(seq):
        height = 0.0
        for k, (_, first, _) in enumerate(seq):
            if k > 0 and first:
                height += para_gap
            height += leading
        return height

    def render(seq, col):
        y = float(top)
        used = float(top)
        for k, (line, first, last) in enumerate(seq):
            if k > 0 and first:
                y += para_gap
            draw_justified(
                d, line, f, col_x(col), y, col_w, INK,
                justify and not last,
            )
            y += leading
            used = max(used, y)
        return used

    if balanced and ncols == 2 and len(items) > 1:
        limit = bottom - top
        best = None
        for split in range(1, len(items)):
            upper = measure(items[:split])
            lower = measure(items[split:])
            if upper <= limit + 0.01 and lower <= limit + 0.01:
                cost = abs(upper - lower)
                if best is None or cost < best[0]:
                    best = (cost, split)
        if best is not None:
            split = best[1]
            used = max(render(items[:split], 0), render(items[split:], 1))
            return used, 2

    col = 0
    y = float(top)
    used = float(top)
    for line, first, last in items:
        at_top = y <= top + 0.01
        space_before = 0.0 if at_top else para_gap
        if y + space_before + leading > bottom + 0.01:
            col += 1
            if col >= ncols:
                raise RuntimeError(
                    "%s overflows: needs another column at y=%.1f" % (label, y)
                )
            y = float(top)
            space_before = 0.0
        y += space_before
        draw_justified(
            d, line, f, col_x(col), y, col_w, INK,
            justify and not last,
        )
        y += leading
        used = max(used, y)
    return used, col + 1


def tracked(d, xy, text, f, fill, tracking=0.0, center=None):
    widths = [f.getlength(ch) for ch in text]
    total = sum(widths) + tracking * max(0, len(text) - 1)
    x = float(xy[0]) if center is None else center - total / 2.0
    y = xy[1]
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=f, fill=fill)
        x += w + tracking
    return total


def tracked_width(text, f, tracking=0.0):
    return sum(f.getlength(ch) for ch in text) + tracking * max(0, len(text) - 1)


def hline(d, x0, y, x1, fill=INK, width=1):
    d.rectangle([x0, y, x1, y + width - 1], fill=fill)


def vline(d, x, y0, y1, fill=INK, width=1):
    d.rectangle([x, y0, x + width - 1, y1], fill=fill)


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


# =============================================================================
# Illustration panel
# =============================================================================

def rotated(cx, cy, x, y, deg):
    r = math.radians(deg)
    dx, dy = x - cx, y - cy
    return (cx + dx * math.cos(r) - dy * math.sin(r),
            cy + dx * math.sin(r) + dy * math.cos(r))


def draw_dish(d, cx, cy, rx, ry, tilt, fill, outline):
    pts = []
    for i in range(19):
        a = math.radians(198 + (342 - 198) * i / 18)
        pts.append(rotated(cx, cy, cx + rx * math.cos(a), cy + ry * math.sin(a), tilt))
    d.polygon(pts, fill=fill, outline=outline)
    focus = rotated(cx, cy, cx + rx * 0.55, cy - ry * 0.75, tilt)
    d.line([(cx, cy), focus], fill=outline, width=2)
    d.ellipse([focus[0] - 2.5, focus[1] - 2.5, focus[0] + 2.5, focus[1] + 2.5], fill=CREAM)


def draw_drone(d, x, y, size, body=(39, 36, 32)):
    s = size
    d.polygon([(x, y), (x + s, y + s * 0.25), (x + s * 0.92, y + s * 0.62),
               (x + s * 0.18, y + s * 0.52)], fill=body)
    d.line([(x + s * 0.18, y + s * 0.4), (x, y + s * 0.1)], fill=body, width=1)
    d.line([(x + s * 0.15, y + s * 0.18), (x + s * 0.8, y + s * 0.08)], fill=body, width=1)
    d.ellipse([x - 2, y + s * 0.06, x + 2, y + s * 0.16], fill=body)
    d.ellipse([x + s * 0.78, y - 1, x + s * 0.86, y + 5], fill=body)


def draw_trail(d, x0, y0, x1, y1, color=(155, 131, 105, 255)):
    steps = 9
    for i in range(steps):
        t0 = i / steps
        t1 = t0 + 0.55 / steps
        ax = x0 + (x1 - x0) * t0
        ay = y0 + (y1 - y0) * t0
        bx = x0 + (x1 - x0) * t1
        by = y0 + (y1 - y0) * t1
        d.line([(ax, ay), (bx, by)], fill=color, width=1)


def draw_explosion(d, cx, cy):
    for radius, color in ((26, (122, 55, 30, 255)), (18, (202, 96, 36, 255)),
                          (11, (238, 158, 62, 255)), (5, (255, 232, 168, 255))):
        pts = []
        for i in range(16):
            ang = math.radians(i * 22.5 - 90)
            r = radius if i % 2 == 0 else radius * 0.44
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        d.polygon(pts, fill=color)
    d.ellipse([cx - 32, cy - 8, cx + 26, cy + 7], fill=(66, 37, 26, 255))


def draw_panel(d, img, x0, y0, x1, y1):
    horizon = y1 - 20
    top_color = (21, 31, 45)
    bottom_color = (126, 62, 39)
    for yy in range(y0, horizon):
        t = (yy - y0) / max(1, horizon - y0)
        c = lerp(top_color, bottom_color, t ** 1.35)
        d.line([(x0, yy), (x1, yy)], fill=c + (255,))

    stars = [(x0 + 18, y0 + 26), (x0 + 49, y0 + 54), (x0 + 88, y0 + 21),
             (x0 + 126, y0 + 45), (x0 + 162, y0 + 24), (x0 + 203, y0 + 63),
             (x0 + 238, y0 + 34), (x0 + 270, y0 + 70), (x0 + 112, y0 + 92),
             (x0 + 33, y0 + 108)]
    for sx, sy in stars:
        d.point((sx, sy), fill=(218, 206, 181, 255))

    d.ellipse([x1 - 72, y0 + 22, x1 - 24, y0 + 70], fill=(207, 196, 170, 255))
    d.ellipse([x1 - 62, y0 + 30, x1 - 34, y0 + 58], fill=(190, 179, 153, 255))

    beams = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beams)
    bd.polygon([(x0 + 118, horizon), (x0 + 12, y0 + 40), (x0 + 62, y0 + 52)],
               fill=(236, 205, 150, 20))
    bd.polygon([(x0 + 132, horizon), (x0 + 188, y0 + 30), (x0 + 238, y0 + 66)],
               fill=(236, 205, 150, 16))
    img.alpha_composite(beams)

    d.rectangle([x0, horizon, x1, y1], fill=(52, 39, 30, 255))
    d.line([(x0, horizon), (x1, horizon)], fill=(174, 108, 70, 255), width=1)
    for i in range(7):
        d.line([(x0 + i * 43, y1), (x0 + 33 + i * 43, horizon + 12)],
               fill=(61, 46, 35, 255), width=1)

    mast_x = x0 + 86
    base_y = horizon + 4
    top_y = horizon - 128
    d.polygon([(mast_x - 18, base_y), (mast_x + 14, base_y),
               (mast_x + 6, top_y), (mast_x - 5, top_y)], fill=(27, 25, 22, 255))
    for i in range(7):
        t = i / 6.0
        yy = base_y - (base_y - top_y) * t
        half = 17 - 10 * t
        d.line([(mast_x - half, yy), (mast_x + half, yy)], fill=(27, 25, 22, 255), width=1)
        if i < 6:
            t2 = (i + 1) / 6.0
            yy2 = base_y - (base_y - top_y) * t2
            half2 = 17 - 10 * t2
            d.line([(mast_x - half, yy), (mast_x + half2, yy2)], fill=(27, 25, 22, 255))
            d.line([(mast_x + half, yy), (mast_x - half2, yy2)], fill=(27, 25, 22, 255))

    draw_dish(d, mast_x + 4, top_y - 8, 34, 23, -24, (31, 29, 25, 255), (208, 183, 143, 255))
    d.ellipse([mast_x + 34, top_y - 30, mast_x + 39, top_y - 25], fill=(198, 45, 31, 255))

    draw_trail(d, x0 + 236, y0 + 32, x0 + 140, y0 + 122)
    draw_trail(d, x0 + 222, y0 + 118, x0 + 152, y0 + 180)
    draw_drone(d, x0 + 228, y0 + 118, 26)
    draw_drone(d, x0 + 138, y0 + 68, 17)
    draw_drone(d, x0 + 196, y0 + 196, 12)

    d.line([(mast_x + 22, top_y - 18), (x0 + 240, y0 + 44)], fill=(198, 62, 45, 255), width=1)
    d.line([(mast_x + 26, top_y - 14), (x0 + 246, y0 + 38)], fill=(198, 62, 45, 255), width=1)

    draw_explosion(d, x0 + 268, horizon - 6)
    d.ellipse([x0 + 250, horizon - 22, x0 + 286, horizon - 2], fill=(88, 42, 31, 255))
    d.ellipse([x0 + 258, horizon - 34, x0 + 292, horizon - 10], fill=(70, 37, 30, 255))

    d.rectangle([x0 + 8, y0 + 8, x0 + 90, y0 + 30], outline=(226, 213, 188, 255), width=1)
    lf = font(SANS_B, 7)
    tracked(d, (x0 + 14, y0 + 12), PANEL_TAG_TOP, lf, (238, 228, 208, 255), 1.1)
    tracked(d, (x0 + 14, y0 + 21), PANEL_TAG_BOTTOM, font(SANS, 5), (222, 207, 182, 255), 0.7)

    d.rectangle([x0, y0, x1, y1], outline=(27, 24, 19, 255), width=1)
    for cx, cy in ((x0 + 6, y1 - 6), (x1 - 6, y1 - 6), (x0 + 6, y0 + 6), (x1 - 6, y0 + 6)):
        d.line([(cx - 4, cy), (cx + 4, cy)], fill=(233, 218, 190, 255))
        d.line([(cx, cy - 4), (cx, cy + 4)], fill=(233, 218, 190, 255))


def draw_stats(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(233, 227, 213, 255), outline=RULE, width=1)
    tracked(d, (x0 + 8, y0 + 6), STATS_TITLE, font(SANS_B, 7), INK, 0.7)
    rows = [("KILLED", 2, RED), ("WOUNDED", 4, SOFT)]
    yy = y0 + 21
    for label, value, color in rows:
        d.text((x0 + 8, yy), label, font=font(SANS_B, 6.5), fill=SOFT)
        track_x = x0 + 76
        d.rectangle([track_x, yy + 3, track_x + 140, yy + 8], fill=(212, 204, 187, 255))
        bar_w = 28 * value
        d.rectangle([track_x, yy + 3, track_x + bar_w, yy + 8], fill=color)
        d.text((track_x + bar_w + 4, yy - 1), str(value), font=font(SANS_B, 8), fill=INK)
        yy += 18
    d.text((x0 + 8, y1 - 11), STATS_SOURCE, font=font(SER_I, 6.5), fill=SOFT)


# =============================================================================
# Page sections
# =============================================================================

def build():
    img = Image.new("RGBA", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.fontmode = "L"

    hline(d, M, 18, RIGHT, INK, 1)
    tracked(d, (M, 22), EAR_LEFT, font(SANS, 7.2), SOFT, 1.3)
    right_w = tracked_width(EAR_RIGHT, font(SANS, 7.2), 1.3)
    tracked(d, (RIGHT - right_w, 22), EAR_RIGHT, font(SANS, 7.2), SOFT, 1.3)

    mf = font(SER_B, 72)
    bbox = d.textbbox((0, 0), MASTHEAD_LEFT + MASTHEAD_RIGHT, font=mf)
    left_w = tracked_width(MASTHEAD_LEFT, mf, 5.0)
    right_w = tracked_width(MASTHEAD_RIGHT, mf, 5.0)
    gap = mf.getlength(" ") + 5
    total = left_w + gap + right_w
    start_x = (W - total) / 2
    ink_top = 34 - bbox[1]
    tracked(d, (start_x, ink_top), MASTHEAD_LEFT, mf, INK, 5.0)
    tracked(d, (start_x + left_w + gap, ink_top), MASTHEAD_RIGHT, mf, RED, 5.0)
    name_bottom = ink_top + bbox[3]

    hline(d, M, 94, RIGHT, INK, 1)
    hline(d, M, 98, RIGHT, INK, 2)

    d.rectangle([M, 104, RIGHT, 130], fill=NAVY)
    dl = font(SANS_B, 12.2)
    tracked(d, (M + 10, 109), DATELINE, dl, CREAM, 1.0)
    bar_w = tracked_width(BAR_RIGHT, font(SANS, 7.4), 0.8)
    tracked(d, (RIGHT - 10 - bar_w, 112), BAR_RIGHT, font(SANS, 7.4), (207, 198, 178, 255), 0.8)

    lead_top = 138
    lead_bottom = 566
    lead_w = 660
    lead_x = M
    panel_x = 702

    d.text((lead_x, lead_top), LEAD["kicker"], font=font(SANS_B, 8.2), fill=RED)
    kicker_w = font(SANS_B, 8.2).getlength(LEAD["kicker"])
    hline(d, lead_x + kicker_w + 8, lead_top + 5, lead_x + lead_w, RULE, 1)

    head_f, head_lines = fit_headline(
        LEAD["headline"], SER_B, range(44, 33, -1), lead_w, 2
    )
    head_lead = head_f.size + 1
    hy = lead_top + 16
    for line in head_lines:
        d.text((lead_x, hy), line, font=head_f, fill=INK)
        hy += head_lead
    head_bottom = hy

    deck_f = font(SER_I, 14.6)
    deck_lines = wrap(LEAD["deck"], deck_f, lead_w - 20)
    dy = head_bottom + 5
    for line in deck_lines:
        d.text((lead_x, dy), line, font=deck_f, fill=SOFT)
        dy += 17
    hline(d, lead_x, dy + 2, lead_x + 170, RED, 1)
    dy += 8
    d.text((lead_x, dy), LEAD["byline"], font=font(SANS_B, 7.2), fill=SOFT)
    col_top = dy + 13

    col_w = (lead_w - 16) / 2
    text_bottom, cols_used = flow(
        d, LEAD["paragraphs"], lead_x, col_top, col_w, 16, 2, lead_bottom,
        font(SER, 14.1), 17.1, para_gap=4.4, label="lead", balanced=True,
    )
    vline(d, lead_x + col_w + 7, col_top, lead_bottom, RULE, 1)

    draw_panel(d, img, panel_x, lead_top, RIGHT, 390)
    draw_stats(d, panel_x, 396, RIGHT, 482)
    hline(d, panel_x, 488, RIGHT, RULE, 1)
    cap_f = font(SER_I, 10.2)
    cap_lines = balanced_lines(LEAD_CAPTION, cap_f, RIGHT - panel_x - 4, 2)
    if len(cap_lines) < 3:
        cap_lines = wrap(LEAD_CAPTION, cap_f, RIGHT - panel_x - 4)
    cy = 493
    for line in cap_lines:
        d.text((panel_x, cy), line, font=cap_f, fill=INK)
        cy += 12.4
    tracked(d, (panel_x, cy + 3), CAPTION_CREDIT, font(SANS, 6.2), SOFT, 0.8)

    hline(d, M, 572, RIGHT, INK, 2)

    sec_top = 578
    sec_bottom = 716
    col_gap = 15
    sec_w = (RIGHT - M - 2 * col_gap) / 3
    sec_positions = [M, M + sec_w + col_gap, M + 2 * (sec_w + col_gap)]
    for i, story in enumerate(SECONDARY):
        sx = sec_positions[i]
        d.text((sx, sec_top), story["kicker"], font=font(SANS_B, 7.6), fill=RED)
        hf, hlines = fit_headline(story["headline"], SER_B, range(17, 13, -1), sec_w, 2)
        hy = sec_top + 13
        for line in hlines:
            d.text((sx, hy), line, font=hf, fill=INK)
            hy += hf.size + 1.6
        hline(d, sx, hy + 1, sx + sec_w, RULE, 1)
        flow(
            d, [story["body"]], sx, hy + 6, sec_w, 0, 1, sec_bottom,
            font(SER, 9.9), 11.35, para_gap=0, justify=False,
            label="secondary-%d" % (i + 1),
        )
        if i < 2:
            vline(d, sx + sec_w + 7, sec_top, sec_bottom, RULE, 1)

    hline(d, M, 722, RIGHT, INK, 1)

    brief_top = 728
    d.text((M, brief_top + 2), BRIEFS_TITLE, font=font(SANS_B, 9.2), fill=RED)
    hline(d, M, brief_top + 15, M + 62, RED, 2)
    bf = font(SER, 9.2)
    brief_x0 = M + 76
    bw = (RIGHT - brief_x0 - 30) / 4
    for i, brief in enumerate(BRIEFS):
        bx = brief_x0 + i * (bw + 10)
        if i > 0:
            vline(d, bx - 5, brief_top, brief_top + 38, RULE, 1)
        d.text((bx, brief_top), "%02d" % (i + 1), font=font(SANS_B, 7), fill=RED)
        lines = wrap(brief, bf, bw - 20)
        yy = brief_top + 10
        for line in lines:
            d.text((bx + 20, yy), line, font=bf, fill=INK)
            yy += 10.6

    hline(d, M, 778, RIGHT, INK, 1)

    feat_top = 784
    d.text((M, feat_top), FEATURE_BAND, font=font(SANS_B, 9.2), fill=INK)
    label_w = font(SANS_B, 9.2).getlength(FEATURE_BAND)
    hline(d, M + label_w + 8, feat_top + 5, RIGHT, RULE, 1)
    feat_cols = [M, 520]
    feat_w = 478
    for i, feature in enumerate(FEATURES):
        fx = feat_cols[i]
        d.text((fx, feat_top + 14), feature["kicker"], font=font(SANS_B, 7), fill=RED)
        ff, flines = fit_headline(feature["headline"], SER_B, range(18, 14, -1), feat_w, 1)
        d.text((fx, feat_top + 23), flines[0], font=ff, fill=INK)
        body_top = feat_top + 23 + ff.size + 4
        flow(
            d, [feature["body"]], fx, body_top, feat_w, 0, 1, 866,
            font(SER, 9.8), 11.4, para_gap=0, justify=False,
            label="feature-%d" % (i + 1),
        )
    if len(FEATURES) > 1:
        vline(d, 512, feat_top + 12, 866, RULE, 1)

    hline(d, M, 868, RIGHT, INK, 2)

    mkt_top = 874
    d.text((M, mkt_top), MARKETS_TITLE, font=font(SANS_B, 10.2), fill=INK)
    d.text((M, mkt_top + 13), MARKETS_NOTE, font=font(SER_I, 6.6), fill=SOFT)

    blocks = [(M, MARKETS[:4]), (342, MARKETS[4:])]
    for bx, rows in blocks:
        hx_name, hx_close, hx_chg = bx, bx + 222, bx + 298
        d.text((hx_name, mkt_top + 24), "INDEX", font=font(SANS_B, 6.6), fill=SOFT)
        cw = font(SANS_B, 6.6).getlength("CLOSE")
        d.text((hx_close - cw, mkt_top + 24), "CLOSE", font=font(SANS_B, 6.6), fill=SOFT)
        cw = font(SANS_B, 6.6).getlength("CHG")
        d.text((hx_chg - cw, mkt_top + 24), "CHG", font=font(SANS_B, 6.6), fill=SOFT)
        hline(d, bx, mkt_top + 34, bx + 306, RULE, 1)
        ry = mkt_top + 37
        for name, close, change, direction in rows:
            d.text((hx_name, ry), name, font=font(SER, 8.5), fill=INK)
            cw = font(SER, 8.5).getlength(close)
            d.text((hx_close - cw, ry), close, font=font(SER, 8.5), fill=INK)
            color = GREEN if direction == "up" else RED
            cw = font(SANS_B, 7.8).getlength(change)
            d.text((hx_chg - cw, ry + 0.5), change, font=font(SANS_B, 7.8), fill=color)
            ry += 9.4

    wb_x0, wb_y0, wb_x1, wb_y1 = 660, mkt_top, RIGHT, 956
    d.rectangle([wb_x0, wb_y0, wb_x1, wb_y1], fill=(234, 228, 214, 255), outline=RULE, width=1)
    d.rectangle([wb_x0, wb_y0, wb_x1, wb_y0 + 14], fill=NAVY)
    tracked(d, (wb_x0 + 7, wb_y0 + 4), WEATHER_TITLE, font(SANS_B, 7.2), CREAM, 0.6)
    cell_w = (wb_x1 - wb_x0 - 16) / 2
    for i, (city, temp, cond) in enumerate(WEATHER):
        cx = wb_x0 + 8 + (i % 2) * cell_w
        cy = wb_y0 + 20 + (i // 2) * 21
        d.text((cx, cy), city, font=font(SANS_B, 8.2), fill=INK)
        tw = font(SANS_B, 11.5).getlength(temp)
        d.text((cx + cell_w - 10 - tw, cy - 3), temp, font=font(SANS_B, 11.5), fill=RED)
        d.text((cx, cy + 10), cond, font=font(SANS, 7.2), fill=SOFT)

    hline(d, M, 962, RIGHT, INK, 1)
    d.text((M, 966), INDEX_LEFT, font=font(SANS_B, 7.8), fill=RED)
    d.text((M + 38, 966), INDEX_ITEMS, font=font(SANS, 7.8), fill=SOFT)
    end_w = font(SANS_B, 7.8).getlength(INDEX_RIGHT)
    d.text((RIGHT - end_w, 966), INDEX_RIGHT, font=font(SANS_B, 7.8), fill=INK)

    hline(d, M, 977, RIGHT, RULE, 1)
    fw = font(SANS, 7.2).getlength(FOOTER)
    d.text(((W - fw) / 2, 981), FOOTER, font=font(SANS, 7.2), fill=SOFT)

    print("lead body ends at %.1f (limit %d, columns %d)" % (text_bottom, lead_bottom, cols_used))
    print("nameplate ink %d..%d" % (34, name_bottom))
    print("page content ends at 990")
    return img.convert("RGB")


if __name__ == "__main__":
    output = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    image = build()
    image.save(output, "PNG", optimize=True)
    size = os.path.getsize(output)
    print("saved %s (%dx%d, %d bytes)" % (output, image.width, image.height, size))
