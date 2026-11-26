#!/usr/bin/env python3
"""Draw the 26 November 2026 front page of THE WORLD TODAY.

Pure Pillow drawing: no photos, no downloaded images. Every story on the
page is a verified 26 November 2026 news event (see README.md for sources).

Run:  python3 render.py            (writes entry.png next to this file)
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 252, 247)
INK = (17, 17, 17)
RED = (163, 22, 33)
GRAY = (90, 90, 90)
RULE = (17, 17, 17)
LIGHT = (238, 236, 228)
ORANGE = (214, 96, 20)
BLUE = (31, 73, 125)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"
SERIF_I = FONT_DIR + "DejaVuSerif.ttf"  # no italic face installed; use regular


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines fitting max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped text; return the y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hline(draw, x0, x1, y, width=1, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# --- small pictograms, one per story ---------------------------------------

def icon_flame(d, x, y, s):
    d.polygon([(x + .50 * s, y + .02 * s), (x + .78 * s, y + .38 * s),
               (x + .66 * s, y + .62 * s), (x + .86 * s, y + .78 * s),
               (x + .50 * s, y + .98 * s), (x + .14 * s, y + .78 * s),
               (x + .34 * s, y + .62 * s), (x + .22 * s, y + .38 * s)],
              fill=(214, 96, 20))
    d.polygon([(x + .50 * s, y + .42 * s), (x + .66 * s, y + .62 * s),
               (x + .62 * s, y + .82 * s), (x + .50 * s, y + .92 * s),
               (x + .38 * s, y + .82 * s), (x + .34 * s, y + .62 * s)],
              fill=(242, 196, 90))


def icon_chart(d, x, y, s):
    d.line([(x + .08 * s, y + .88 * s), (x + .94 * s, y + .88 * s)],
           fill=INK, width=max(2, s // 32))
    bars = [(0.12, 0.30), (0.32, 0.52), (0.52, 0.68), (0.72, 0.42)]
    for bx, bh in bars:
        d.rectangle([x + bx * s, y + (0.88 - bh) * s,
                     x + (bx + 0.14) * s, y + 0.88 * s], fill=RED)
    d.line([(x + .10 * s, y + .30 * s), (x + .34 * s, y + .52 * s),
            (x + .54 * s, y + .34 * s), (x + .90 * s, y + .62 * s)],
           fill=INK, width=max(2, s // 32))


def icon_jet(d, x, y, s):
    d.polygon([(x + .50 * s, y + .04 * s), (x + .58 * s, y + .30 * s),
               (x + .92 * s, y + .62 * s), (x + .60 * s, y + .62 * s),
               (x + .56 * s, y + .96 * s), (x + .50 * s, y + .82 * s),
               (x + .44 * s, y + .96 * s), (x + .40 * s, y + .62 * s),
               (x + .08 * s, y + .62 * s), (x + .42 * s, y + .30 * s)],
              fill=(31, 73, 125))


def icon_note(d, x, y, s):
    d.ellipse([x + .18 * s, y + .66 * s, x + .46 * s, y + .88 * s], fill=INK)
    d.rectangle([x + .42 * s, y + .10 * s, x + .48 * s, y + .72 * s], fill=INK)
    d.polygon([(x + .48 * s, y + .10 * s), (x + .78 * s, y + .26 * s),
               (x + .78 * s, y + .44 * s), (x + .48 * s, y + .30 * s)],
              fill=INK)


def icon_scales(d, x, y, s):
    d.line([(x + .50 * s, y + .08 * s), (x + .50 * s, y + .88 * s)],
           fill=INK, width=max(2, s // 28))
    d.line([(x + .12 * s, y + .22 * s), (x + .88 * s, y + .22 * s)],
           fill=INK, width=max(2, s // 28))
    d.line([(x + .30 * s, y + .86 * s), (x + .70 * s, y + .86 * s)],
           fill=INK, width=max(2, s // 28))
    for cx in (0.16, 0.84):
        d.line([(x + cx * s, y + .22 * s), (x + (cx - .10) * s, y + .52 * s)],
               fill=INK, width=max(2, s // 36))
        d.line([(x + cx * s, y + .22 * s), (x + (cx + .10) * s, y + .52 * s)],
               fill=INK, width=max(2, s // 36))
        d.pieslice([x + (cx - .13) * s, y + .44 * s, x + (cx + .13) * s,
                    y + .70 * s], 0, 180, fill=RED)


def icon_atom(d, x, y, s):
    d.ellipse([x + .06 * s, y + .28 * s, x + .94 * s, y + .72 * s],
              outline=BLUE, width=max(2, s // 28))
    d.ellipse([x + .28 * s, y + .06 * s, x + .72 * s, y + .94 * s],
              outline=BLUE, width=max(2, s // 28))
    d.ellipse([x + .44 * s, y + .44 * s, x + .56 * s, y + .56 * s],
              fill=RED)


ICONS = {
    "flame": icon_flame,
    "chart": icon_chart,
    "jet": icon_jet,
    "note": icon_note,
    "scales": icon_scales,
    "atom": icon_atom,
}


def icon_box(d, x, y, s, kind, tint):
    d.rectangle([x, y, x + s, y + s], fill=tint, outline=RULE, width=2)
    pad = int(s * 0.14)
    ICONS[kind](d, x + pad, y + pad, s - 2 * pad)


# --- the six stories ---------------------------------------------------------

LEAD = {
    "kicker": "DISASTER  —  CAIRO, EGYPT",
    "headline": "Fuel tanker fire kills 31 on Cairo ring road",
    "summary": ("A tanker carrying petroleum products overturned on the Ring Road "
                "in Giza and burst into flames, engulfing more than two dozen "
                "vehicles. At least 31 people were killed and 21 injured, "
                "Egypt's Health Ministry said."),
    "source": "Source: CNN",
    "icon": "flame",
}

GRID = [
    {
        "kicker": "MARKETS",
        "headline": "Nasdaq plunges 4% as AI rout rattles Wall Street",
        "summary": ("The tech-heavy Nasdaq fell as much as 4.6% in early trading as "
                    "AI stocks sold off and fresh US tariff proposals hit sentiment, "
                    "before recovering to close down 0.6%. Nvidia fell 3.9%."),
        "source": "Source: Reuters",
        "icon": "chart",
    },
    {
        "kicker": "WAR IN UKRAINE",
        "headline": "Ukraine says it hit Russian air base, five jets damaged",
        "summary": ("Ukrainian forces struck the Savasleyka air base east of Moscow, "
                    "knocking three MiG-31 jets and two Su-34 fighter-bombers out of "
                    "action, Kyiv's General Staff said."),
        "source": "Source: Reuters",
        "icon": "jet",
    },
    {
        "kicker": "OBITUARY",
        "headline": "Duran Duran guitarist Andy Taylor dies at 65",
        "summary": ("The original guitarist behind \u201cRio\u201d and \u201cHungry Like the "
                    "Wolf\u201d died peacefully at home on Monday after a long battle "
                    "with prostate cancer, his family and bandmates said."),
        "source": "Source: Reuters",
        "icon": "note",
    },
    {
        "kicker": "UNITED STATES",
        "headline": "Second judge blocks Trump's birthright order",
        "summary": ("A federal judge in Washington blocked President Trump's newest "
                    "executive order limiting birthright citizenship, the second "
                    "court to halt the August order."),
        "source": "Source: Reuters",
        "icon": "scales",
    },
]

STRIP = {
    "kicker": "NORTH KOREA",
    "headline": "Kim orders wider tactical nuclear deployment",
    "summary": ("Kim Jong Un told nuclear officials to deploy tactical nuclear weapons "
                "across more domains, state media KCNA reported, calling the North's "
                "nuclear status \u201cabsolutely inviolable\u201d."),
    "source": "Source: Reuters",
    "icon": "atom",
}


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36                      # side margin
    right = W - mx

    # masthead
    y = 30
    mast = font(SERIF_B, 62)
    d.text((W / 2, y), "THE WORLD TODAY", font=mast, fill=INK, anchor="ma")
    y += 78
    hline(d, mx, right, y, 3)
    y += 10
    date_f = font(SANS_B, 19)
    d.text((W / 2, y), "T H U R S D A Y ,  2 6  N O V E M B E R  2 0 2 6",
           font=date_f, fill=INK, anchor="ma")
    y += 32
    hline(d, mx, right, y, 1)

    # lead story
    y += 18
    lead_top = y
    icon_box(d, right - 150, y + 6, 150, LEAD["icon"], (250, 232, 214))
    tx = mx
    tw = right - 150 - 20 - mx
    d.text((tx, y), LEAD["kicker"], font=font(SANS_B, 18), fill=RED)
    y += 28
    y = draw_text_block(d, tx, y, LEAD["headline"], font(SERIF_B, 37),
                        tw, 44)
    y += 6
    y = draw_text_block(d, tx, y, LEAD["summary"], font(SANS, 19), tw, 25)
    y += 6
    d.text((tx, y), LEAD["source"], font=font(SERIF_I, 16), fill=GRAY)
    y = max(y + 24, lead_top + 168)
    hline(d, mx, right, y, 2)

    # two-by-two grid of stories
    y += 16
    col_w = (right - mx - 24) // 2
    row_h = 206
    for i, story in enumerate(GRID):
        col = i % 2
        row = i // 2
        cx = mx + col * (col_w + 24)
        cy = y + row * row_h
        icon_box(d, cx, cy + 2, 62, story["icon"], LIGHT)
        tx2 = cx + 74
        tw2 = cx + col_w - tx2
        d.text((tx2, cy), story["kicker"], font=font(SANS_B, 14), fill=RED)
        yy = draw_text_block(d, tx2, cy + 22, story["headline"],
                             font(SERIF_B, 23), tw2, 28)
        yy = draw_text_block(d, tx2, yy + 4, story["summary"],
                             font(SANS, 16), tw2, 21)
        d.text((tx2, yy + 4), story["source"], font=font(SERIF_I, 14),
               fill=GRAY)
        if col == 0:
            d.line([(cx + col_w + 12, cy), (cx + col_w + 12, cy + row_h - 24)],
                   fill=(200, 198, 190), width=1)
    y += 2 * row_h
    hline(d, mx, right, y - 6, 2)

    # bottom strip: sixth story
    y += 8
    icon_box(d, mx, y + 2, 72, STRIP["icon"], LIGHT)
    tx3 = mx + 88
    tw3 = right - tx3
    d.text((tx3, y), STRIP["kicker"], font=font(SANS_B, 15), fill=RED)
    yy = draw_text_block(d, tx3, y + 24, STRIP["headline"],
                         font(SERIF_B, 25), tw3, 30)
    yy = draw_text_block(d, tx3, yy + 4, STRIP["summary"], font(SANS, 17),
                         tw3, 22)
    d.text((tx3, yy + 4), STRIP["source"], font=font(SERIF_I, 14), fill=GRAY)

    # footer
    hline(d, mx, right, H - 44, 1)
    d.text((W / 2, H - 36), "All stories verified from Reuters and CNN  •  Thursday, 26 November 2026",
           font=font(SANS, 14), fill=GRAY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
