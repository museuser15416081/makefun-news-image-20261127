#!/usr/bin/env python3
import os
from PIL import Image, ImageDraw, ImageFont

# ==============================================================================
# STORIES DATA BLOCK — verified 27 November 2026 news
# ==============================================================================
STORIES = {
    "masthead": {
        "name": "THE WORLD TODAY",
        "dateline": "FRIDAY, NOVEMBER 27, 2026 • VOL. CXXVI No. 42,015 • $2.50",
    },
    "lead": {
        "kicker": "MIDDLE EAST • GULF CONFLICT",
        "headline": "Iranian Drones Kill Two Italians at Kuwait Air-Defence Site",
        "byline": "By Staff Reports and International Correspondents in Kuwait City, Rome, and Washington",
        "body": [
            "Two Italian technicians working for Rheinmetall Italia were killed on Thursday when Iranian drones struck an air-defence detection station in Kuwait, where they were maintaining detection antennas for the Skyguard system.",
            "Italian officials said the two men were employed by the defence contractor and were working at the station at the time of the attack. The site formed part of Kuwait's air-defence network.",
            "Kuwait's Defence Ministry said four people were wounded by falling debris after the strike. It gave no immediate account of their nationalities or condition.",
            "Iran denied responsibility for the attack. The strike is the second reported Iranian attack on Kuwait this month, according to officials in Kuwait and Italy.",
            "The technicians were maintaining detection antennas for the Skyguard system when the drones hit, according to the accounts. The system is used to detect incoming air threats.",
            "The strike widens the Gulf conflict onto European soil, bringing the war's human cost to a European defence contractor operating in the region. There was no immediate indication of how Rome would respond.",
        ],
        "photo_caption": "FIG. 1 — The strike damaged a Skyguard detection station in Kuwait, where two Italian technicians were killed Thursday.",
    },
    "secondary": [
        {
            "kicker": "ASIA • DISASTER",
            "headline": "Bangkok Refinery Blast Injures Nine; Production Halted",
            "body": "An explosion and fire at the Bangchak oil refinery in eastern Bangkok on Thursday injured at least nine people, three critically, and forced nearby residents to evacuate briefly. Bangchak halted all production at the 120,000-barrel-a-day plant; the fire, which started at a distillation tower about 100 metres from the oil depot, was brought under control within 30 minutes.",
        },
        {
            "kicker": "CONFLICT • ARMS TRADE",
            "headline": "North Korea Halts Missile Shipments to Russia",
            "body": "Ukraine's military intelligence agency said North Korea has temporarily halted military cooperation with Russia, including deliveries of KN-23 ballistic missiles and artillery shells, after a diplomatic row over Moscow's outreach to South Korea. Pyongyang also barred Russian military flights over its territory and is holding off a Russian request to expand its troop contingent in Russia from 8,500 to 50,000. Reuters could not independently verify the report.",
        },
        {
            "kicker": "AMERICAS • WEATHER",
            "headline": "Nor'easter Cuts Power to 800,000; Macy's Parade Postponed",
            "body": "A powerful nor'easter battered the US East Coast on Thanksgiving, leaving more than 800,000 people without power and snarling holiday travel. New York City postponed the 100th Macy's Thanksgiving Day Parade to Saturday 8:30 a.m. — the first postponement in the parade's history. Gusts of up to 70 mph toppled trees and power lines; 200,000 customers were out in Virginia and 177,000 in Maryland.",
        },
    ],
    "briefs": [
        "BRIEF 1: EU leaders are discussing a proposed budget of nearly €1.6 trillion for 2028–2034, alongside Ukraine funding.",
        "BRIEF 2: Pakistan, Saudi Arabia and Turkey will hold a meeting on their mutual defence agreement in Islamabad on 27–28 November.",
        "BRIEF 3: Jannik Sinner is out of the Australian Open 2027 with a knee injury.",
        "BRIEF 4: A new UK–EU treaty includes a 10-year termination clause, with texts to be published alongside legislation.",
    ],
    "feature": [
        {
            "kicker": "TRADE & DIPLOMACY",
            "headline": "Trump Tariff Salvo Escalates; China Vows Measures",
            "body": "Washington's new tariff salvo — duties starting at 20% and up to 40% on Chinese goods, aimed at pressuring Asian trade partners into deals — drew a warning from Beijing, which said it reserves the right to take measures. Analysts say the tariffs are designed to prise global trade away from China; Asian governments are weighing retaliation, with an Indian trade body warning 500,000 jobs are at risk.",
        },
        {
            "kicker": "PACIFIC POLITICS",
            "headline": "New Zealand Awaits Final Election Count",
            "body": "New Zealand's final election results are due on Friday, with the official count — including about 400,000 special votes — set to confirm whether the incumbent centre-right coalition can hold its razor-slim majority. Interim results give the coalition 67 of 131 seats; the final count could force it to rely on the Opportunity Party or face a hung parliament.",
        },
    ],
    "markets_weather": {
        "markets_title": "MARKETS AT A GLANCE",
        "indices": [
            {"name": "S&P 500", "val": "7,182.78", "chg": "-0.25%"},
            {"name": "Nikkei 225", "val": "57,499.16", "chg": "+0.86%"},
            {"name": "Hang Seng", "val": "22,226.88", "chg": "+1.19%"},
            {"name": "Shanghai Comp", "val": "3,476.88", "chg": "+0.01%"},
            {"name": "BSE Sensex", "val": "84,328.59", "chg": "+0.46%"},
            {"name": "Euro Stoxx 50", "val": "5,894", "chg": "-1.82%"},
            {"name": "KOSPI", "val": "4,711.21", "chg": "+0.29%"},
        ],
        "weather_title": "WEATHER FORECAST",
        "cities": [
            {"city": "New York", "temp": "12°C", "cond": "PM showers"},
            {"city": "London", "temp": "6°C", "cond": "Drizzle"},
            {"city": "Tokyo", "temp": "16°C", "cond": "Clear"},
            {"city": "Paris", "temp": "3°C", "cond": "Fair, cold"},
            {"city": "Sydney", "temp": "27°C", "cond": "Fine"},
            {"city": "Berlin", "temp": "0°C", "cond": "Cloudy"},
        ]
    },
    "index": "INDEX: World News A2 • Business A5 • Markets A8 • Tech & Science B1 • Arts B6 • Weather B8 • Classifieds C1",
    "footer": "© 2026 The World Today Publishing Co. • All rights reserved • Printed in New York, London, Tokyo, and Sydney",
}

# ==============================================================================
# LAYOUT ENGINE
# ==============================================================================

def get_font(name, size):
    paths = {
        "serif_black": "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf",
        "serif_bold": "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf",
        "serif_regular": "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf",
        "sans_bold": "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "sans_regular": "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    }
    path = paths.get(name, paths["serif_regular"])
    return ImageFont.truetype(path, size)

def wrap_text(text, font, max_width):
    words = text.split()
    if not words:
        return []
    lines = []
    current_line = []
    for word in words:
        test_line = " ".join(current_line + [word])
        try:
            w = font.getlength(test_line)
        except AttributeError:
            bbox = font.getmask(test_line).getbbox()
            w = bbox[2] if bbox else 0
        if w <= max_width or not current_line:
            current_line.append(word)
        else:
            lines.append(" ".join(current_line))
            current_line = [word]
    if current_line:
        lines.append(" ".join(current_line))
    return lines

def draw_photo_panel(draw, x, y, width, height, caption, serif_reg, sans_reg):
    draw.rectangle([x, y, x + width, y + height], outline="#1A1A1A", width=1)

    caption_box_h = 34
    pad = 8
    px, py = x + pad, y + pad
    pw, ph = width - 2 * pad, height - 2 * pad - caption_box_h

    draw.rectangle([px, py, px + pw, py + ph], outline="#CCCCCC", fill="#FAF8F5")

    building_color = "#333333"
    bw = pw // 6
    for i in range(5):
        bx = px + 10 + i * (bw + 4)
        bh = ph // 2 + (i * 11) % (ph // 3)
        by = py + ph - bh
        draw.rectangle([bx, by, bx + bw - 2, py + ph], outline=building_color, fill="#EAE5DC", width=1)
        for wy in range(by + 5, py + ph - 5, 7):
            draw.rectangle([bx + 4, wy, bx + bw - 6, wy + 3], fill="#999999")

    points = [
        (px + 10, py + ph - 15),
        (px + pw // 3, py + ph - 45),
        (px + 2 * pw // 3, py + ph - 30),
        (px + pw - 10, py + ph - 70)
    ]
    for i in range(len(points) - 1):
        draw.line([points[i], points[i+1]], fill="#8B0000", width=2)
    for pt in points:
        draw.ellipse([pt[0]-3, pt[1]-3, pt[0]+3, pt[1]+3], fill="#8B0000")

    cap_y = y + height - caption_box_h - 2
    cap_lines = wrap_text(caption, sans_reg, width - 12)
    for idx, cline in enumerate(cap_lines[:2]):
        draw.text((x + 6, cap_y + idx * 12), cline, fill="#333333", font=sans_reg)

def main():
    width, height = 1024, 1024
    image = Image.new("RGB", (width, height), "#F4F0EA")
    draw = ImageDraw.Draw(image)

    margin = 32
    usable_width = width - 2 * margin
    y = 14

    # Fonts
    f_masthead = get_font("serif_black", 48)
    f_dateline = get_font("sans_bold", 11)
    f_kicker = get_font("sans_bold", 12)
    f_lead_head = get_font("serif_bold", 26)
    f_byline = get_font("serif_regular", 11)
    f_body = get_font("serif_regular", 10.5)
    f_sec_head = get_font("serif_bold", 12.5)
    f_sec_body = get_font("serif_regular", 10)
    f_brief = get_font("sans_regular", 10.5)
    f_index = get_font("sans_bold", 9.5)
    f_footer = get_font("sans_regular", 9)

    accent_color = "#8B0000"

    # 1. Masthead Section
    draw.line([(margin, y), (width - margin, y)], fill="#1A1A1A", width=1)
    y += 5

    name_text = STORIES["masthead"]["name"]
    try:
        nw = f_masthead.getlength(name_text)
    except AttributeError:
        b = f_masthead.getmask(name_text).getbbox()
        nw = b[2] if b else 300
    nx = (width - nw) // 2
    draw.text((nx, y), name_text, fill="#111111", font=f_masthead)
    y += 54

    draw.line([(margin, y), (width - margin, y)], fill="#1A1A1A", width=3)
    y += 3
    draw.line([(margin, y), (width - margin, y)], fill="#1A1A1A", width=1)
    y += 5

    dt_text = STORIES["masthead"]["dateline"]
    draw.rectangle([margin, y, width - margin, y + 18], fill="#1A1A1A")
    try:
        dt_w = f_dateline.getlength(dt_text)
    except AttributeError:
        dt_w = 400
    dt_x = margin + (usable_width - dt_w) // 2
    draw.text((dt_x, y + 2), dt_text, fill="#FFFFFF", font=f_dateline)
    y += 20

    # 2. Lead Story Section
    lead = STORIES["lead"]

    draw.text((margin, y), lead["kicker"], fill=accent_color, font=f_kicker)
    y += 16

    head_lines = wrap_text(lead["headline"], f_lead_head, usable_width)
    for line in head_lines[:2]:
        draw.text((margin, y), line, fill="#111111", font=f_lead_head)
        y += 28
    y += 2

    draw.text((margin, y), lead["byline"], fill="#555555", font=f_byline)
    y += 14

    photo_w = 360
    photo_h = 260
    photo_x = width - margin - photo_w
    photo_y = y

    body_left_w = usable_width - photo_w - 20
    col_w = (body_left_w - 14) // 2

    draw_photo_panel(draw, photo_x, photo_y, photo_w, photo_h, lead["photo_caption"], f_byline, f_dateline)

    all_body_text = " ".join(lead["body"])
    words = all_body_text.split()
    mid = len(words) // 2
    col1_words = " ".join(words[:mid])
    col2_words = " ".join(words[mid:])

    col1_lines = wrap_text(col1_words, f_body, col_w)
    col2_lines = wrap_text(col2_words, f_body, col_w)

    line_height = 15
    max_body_lines = 18

    bx = margin
    by_start = y
    for i, line in enumerate(col1_lines[:max_body_lines]):
        draw.text((bx, by_start + i * line_height), line, fill="#1A1A1A", font=f_body)

    bx2 = margin + col_w + 14
    for i, line in enumerate(col2_lines[:max_body_lines]):
        draw.text((bx2, by_start + i * line_height), line, fill="#1A1A1A", font=f_body)

    y = max(y + photo_h + 12, by_start + max_body_lines * line_height + 12)

    draw.line([(margin, y), (width - margin, y)], fill="#999999", width=1)
    y += 8

    # 3. Secondary Stories (3-column grid)
    sec_stories = STORIES["secondary"]
    num_cols = 3
    gap = 16
    sec_col_w = (usable_width - (num_cols - 1) * gap) // num_cols

    sec_start_y = y
    max_sec_h = 0

    for i, story in enumerate(sec_stories):
        cx = margin + i * (sec_col_w + gap)
        cy = sec_start_y

        draw.text((cx, cy), story["kicker"], fill=accent_color, font=f_kicker)
        cy += 16

        s_head_lines = wrap_text(story["headline"], f_sec_head, sec_col_w)
        for h_line in s_head_lines[:2]:
            draw.text((cx, cy), h_line, fill="#111111", font=f_sec_head)
            cy += 16
        cy += 3

        s_body_lines = wrap_text(story["body"], f_sec_body, sec_col_w)
        for b_line in s_body_lines[:9]:
            draw.text((cx, cy), b_line, fill="#333333", font=f_sec_body)
            cy += 13

        sec_height = cy - sec_start_y
        if sec_height > max_sec_h:
            max_sec_h = sec_height

    for i in range(1, num_cols):
        rx = margin + i * sec_col_w + (i - 1) * gap + gap // 2
        draw.line([(rx, sec_start_y - 2), (rx, sec_start_y + max_sec_h)], fill="#CCCCCC", width=1)

    y = sec_start_y + max_sec_h + 8
    draw.line([(margin, y), (width - margin, y)], fill="#999999", width=1)
    y += 8

    # 4. Briefs Strip
    draw.text((margin, y), "NEWS BRIEFS:", fill="#111111", font=f_kicker)
    y += 16

    briefs = STORIES["briefs"]
    brief_text = "   ♦   ".join(briefs)
    brief_lines = wrap_text(brief_text, f_brief, usable_width)
    for line in brief_lines[:3]:
        draw.text((margin, y), line, fill="#222222", font=f_brief)
        y += 14
    y += 8

    draw.line([(margin, y), (width - margin, y)], fill="#999999", width=1)
    y += 8

    # 5. Feature Band ("AROUND THE WORLD" - 2 side-by-side stories)
    draw.text((margin, y), "AROUND THE WORLD", fill="#111111", font=f_kicker)
    y += 16

    feat_stories = STORIES["feature"]
    feat_cols = 2
    feat_gap = 24
    feat_col_w = (usable_width - (feat_cols - 1) * feat_gap) // feat_cols

    feat_start_y = y
    max_feat_h = 0

    for i, fstory in enumerate(feat_stories):
        fcx = margin + i * (feat_col_w + feat_gap)
        fcy = feat_start_y

        draw.text((fcx, fcy), fstory["kicker"], fill=accent_color, font=f_kicker)
        fcy += 16

        f_head_lines = wrap_text(fstory["headline"], f_sec_head, feat_col_w)
        for fh_line in f_head_lines[:2]:
            draw.text((fcx, fcy), fh_line, fill="#111111", font=f_sec_head)
            fcy += 16
        fcy += 3

        f_body_lines = wrap_text(fstory["body"], f_sec_body, feat_col_w)
        for fb_line in f_body_lines[:9]:
            draw.text((fcx, fcy), fb_line, fill="#333333", font=f_sec_body)
            fcy += 13

        feat_height = fcy - feat_start_y
        if feat_height > max_feat_h:
            max_feat_h = feat_height

    draw.line([(margin + feat_col_w + feat_gap // 2, feat_start_y - 2), (margin + feat_col_w + feat_gap // 2, feat_start_y + max_feat_h)], fill="#CCCCCC", width=1)

    y = feat_start_y + max_feat_h + 8
    draw.line([(margin, y), (width - margin, y)], fill="#999999", width=1)
    y += 8

    # 6. Markets at a Glance & Weather Mini-Data Strip
    mw = STORIES["markets_weather"]

    mkt_w = usable_width * 2 // 3 - 15
    draw.text((margin, y), mw["markets_title"], fill="#111111", font=f_kicker)
    y += 13

    draw.line([(margin, y), (margin + mkt_w, y)], fill="#1A1A1A", width=1)
    y += 3
    draw.text((margin, y), "Index", fill="#555555", font=f_index)
    draw.text((margin + 140, y), "Value", fill="#555555", font=f_index)
    draw.text((margin + 240, y), "Change", fill="#555555", font=f_index)
    y += 15
    draw.line([(margin, y), (margin + mkt_w, y)], fill="#CCCCCC", width=1)
    y += 4

    for idx_item in mw["indices"]:
        draw.text((margin, y), idx_item["name"], fill="#111111", font=f_brief)
        draw.text((margin + 140, y), idx_item["val"], fill="#111111", font=f_brief)
        chg_color = "#006600" if idx_item["chg"].startswith("+") else "#990000"
        draw.text((margin + 240, y), idx_item["chg"], fill=chg_color, font=f_brief)
        y += 13

    wx = margin + mkt_w + 30
    weather_w = usable_width - mkt_w - 30
    wy = y - 112

    draw.text((wx, wy), mw["weather_title"], fill="#111111", font=f_kicker)
    wy += 15
    draw.line([(wx, wy), (wx + weather_w, wy)], fill="#1A1A1A", width=1)
    wy += 4

    for w_item in mw["cities"]:
        w_text = f"{w_item['city']}: {w_item['temp']}, {w_item['cond']}"
        draw.text((wx, wy), w_text, fill="#333333", font=f_brief)
        wy += 14

    y = max(y + 8, wy + 4)
    draw.line([(margin, y), (width - margin, y)], fill="#1A1A1A", width=1)
    y += 8

    # 7. Bottom Index Strip & Sources Footer
    index_text = STORIES["index"]
    try:
        iw = f_index.getlength(index_text)
    except AttributeError:
        iw = 500
    ix = margin + (usable_width - iw) // 2
    draw.text((ix, y), index_text, fill="#111111", font=f_index)
    y += 17

    footer_text = STORIES["footer"]
    try:
        fw = f_footer.getlength(footer_text)
    except AttributeError:
        fw = 400
    fx = margin + (usable_width - fw) // 2
    draw.text((fx, y), footer_text, fill="#555555", font=f_footer)
    y += 17

    print(f"LAYOUT_END_Y: {y}")

    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(script_dir, "entry.png")
    image.save(output_path, "PNG")
    print(f"Saved entry to {output_path}")

if __name__ == "__main__":
    main()
