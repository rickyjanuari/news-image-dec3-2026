#!/usr/bin/env python3
"""Compose entry.png: a one-page front-page poster summing up the world news of
Thursday 3 December 2026. Illustrations in assets/ (editorial gouache-style images
generated for this entry) + crisp text laid out with PIL. Output: 1024x1024 PNG,
under the 1 MiB gate cap (falls back to JPEG bytes if PNG is too large).

Run: python3 compose.py  (writes entry.png next to this file)
"""
import os

from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 1024, 1024
PAPER = (247, 242, 231)
NAVY = (20, 33, 61)
GOLD = (197, 160, 90)
INK = (24, 24, 24)
BODY = (58, 56, 50)
RULE = (200, 192, 175)
RED = (178, 44, 36)
TEAL = (31, 110, 110)
OCHRE = (150, 110, 20)

BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SEMI = "/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf"
REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w.

    A word longer than the column is split across lines instead of
    overflowing it.
    """
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
            continue
        if cur:
            lines.append(cur)
            cur = ""
        while draw.textlength(word, font=fnt) > max_w:
            n = 1
            while (n < len(word)
                   and draw.textlength(word[: n + 1], font=fnt) <= max_w):
                n += 1
            lines.append(word[:n])
            word = word[n:]
        cur = word
    if cur:
        lines.append(cur)
    return lines


def tracked(text, n=1):
    """Fake letter-spacing for kickers."""
    return (" " * n).join(list(text.replace(" ", "   ")))


def kicker(draw, x, y, text, fnt_path, color, max_w, size=15):
    """Draw a letter-spaced kicker, shrinking the font until it fits."""
    while size >= 10:
        fnt = font(fnt_path, size)
        if draw.textlength(tracked(text, 1), font=fnt) <= max_w:
            draw.text((x, y), tracked(text, 1), font=fnt, fill=color)
            return
        size -= 1
    draw.text((x, y), tracked(text, 1), font=font(fnt_path, 10), fill=color)


def fit(img_path, w, h):
    img = Image.open(img_path).convert("RGB")
    return ImageOps.fit(img, (w, h), Image.LANCZOS)


def main():
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)

    # ---- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 96], fill=NAVY)
    d.text((W // 2, 12), tracked("THE WORLD IN ONE IMAGE", 2),
           font=font(SEMI, 19), fill=GOLD, anchor="ma")
    d.text((W // 2, 63), "THURSDAY, 3 DECEMBER 2026",
           font=font(BOLD, 42), fill=(255, 255, 255), anchor="mm")
    d.rectangle([0, 96, W, 100], fill=GOLD)

    # ---- Lead story: Nvidia chips ---------------------------------------
    lx, lw = 24, 640
    page.paste(fit("assets/chip.png", lw, 388), (lx, 112))
    d.rectangle([lx, 112, lx + lw, 116], fill=TEAL)
    y = 514
    kicker(d, lx, y, "TECH  •  WASHINGTON", SEMI, TEAL, lw, size=17)
    y = 538
    for line in wrap(d, "HUANG: NVIDIA CHIPS 'SMUGGLED INTO CHINA'",
                     font(BOLD, 40), lw):
        d.text((lx, y), line, font=font(BOLD, 40), fill=INK)
        y += 47
    y += 4
    for line in wrap(d, "Nvidia's CEO faces three hours of Senate grilling "
                     "and admits computers carrying the firm's AI chips are "
                     "reaching China despite export curbs.",
                     font(REG, 21), lw):
        d.text((lx, y), line, font=font(REG, 21), fill=BODY)
        y += 27

    # ---- Right column: two stories --------------------------------------
    rx, rw = 688, 312
    # Story 2: Kyiv mall strike
    page.paste(fit("assets/kyiv.png", rw, 150), (rx, 112))
    y = 272
    kicker(d, rx, y, "UKRAINE  •  WAR IN EUROPE", SEMI, RED, rw)
    y = 292
    for line in wrap(d, "KYIV MALL HIT FOR THIRD DAY",
                     font(BOLD, 25), rw):
        d.text((rx, y), line, font=font(BOLD, 25), fill=INK)
        y += 29
    y += 2
    for line in wrap(d, "A Russian missile kills four at the Oasis centre in "
                     "Obolon; Germany pledges more IRIS-T missiles after "
                     "its embassy was damaged.", font(REG, 17), rw):
        d.text((rx, y), line, font=font(REG, 17), fill=BODY)
        y += 21
    # Divider
    d.line([rx, 452, rx + rw, 452], fill=RULE, width=1)
    # Story 3: Kim ends China visit
    page.paste(fit("assets/train.png", rw, 150), (rx, 462))
    y = 622
    kicker(d, rx, y, "ASIA  •  BEIJING – PYONGYANG", SEMI, TEAL, rw)
    y = 642
    for line in wrap(d, "KIM ENDS FIRST STATE VISIT TO CHINA",
                     font(BOLD, 25), rw):
        d.text((rx, y), line, font=font(BOLD, 25), fill=INK)
        y += 29
    y += 2
    for line in wrap(d, "North Korea's leader crosses home at dawn by "
                     "private train after tea with Xi Jinping and a tour "
                     "of Tianjin.", font(REG, 17), rw):
        d.text((rx, y), line, font=font(REG, 17), fill=BODY)
        y += 21

    # ---- Bottom row: three stories --------------------------------------
    d.line([24, 782, 1000, 782], fill=RULE, width=2)
    cols = [
        ("HORMUZ", RED,
         "US BLOCKADE OF IRANIAN PORTS BEGINS",
         "The naval blockade takes effect in the Strait of Hormuz; "
         "Iran says more tankers have hit sea mines."),
        ("GAZA", TEAL,
         "500 TROOPS TO DEPLOY TO GAZA",
         "A US-led international force will send up to 500 troops "
         "within 60 days to support Gaza's demilitarisation."),
        ("WASHINGTON", OCHRE,
         "SENATE PASSES EPSTEIN DISCLOSURE ACT",
         "Senators vote unanimously for the transparency bill after "
         "the House passed it 419–4."),
    ]
    cw, gap = 312, 20
    for i, (kick, color, head, deck) in enumerate(cols):
        x = 24 + i * (cw + gap)
        y = 796
        d.rectangle([x, y, x + 44, y + 5], fill=color)
        y += 14
        kicker(d, x, y, kick, SEMI, color, cw)
        y += 24
        for line in wrap(d, head, font(BOLD, 22), cw):
            d.text((x, y), line, font=font(BOLD, 22), fill=INK)
            y += 26
        y += 4
        for line in wrap(d, deck, font(REG, 15), cw):
            d.text((x, y), line, font=font(REG, 15), fill=BODY)
            y += 20

    # ---- Footer ----------------------------------------------------------
    d.rectangle([0, 956, W, H], fill=NAVY)
    d.text((W // 2, 972), "THURSDAY 3 DECEMBER 2026  •  WORLD NEWS IN ONE IMAGE",
           font=font(SEMI, 17), fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 998), "Illustrated summary of events reported on the day",
           font=font(REG, 14), fill=(190, 195, 205), anchor="ma")

    page.save("entry.png", optimize=True)
    size = os.path.getsize("entry.png")
    print(f"entry.png: {page.size[0]}x{page.size[1]}, {size} bytes")
    if size > 1048576:
        # JPEG bytes in an entry.png name are allowed (gate reads first bytes).
        page.save("entry.png", format="JPEG", quality=88, optimize=True)
        print(f"PNG too large, saved as JPEG: {os.path.getsize('entry.png')} bytes")


if __name__ == "__main__":
    main()
