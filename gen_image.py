#!/usr/bin/env python3
"""Build-time helper: draw the front page for 29 November 2026.

This script is NOT the entrypoint (main.py is); it is the local step
that draws the committed image with Pillow, using only text and simple
vector shapes -- no downloaded or generated artwork. Output is a
1024x1024 JPEG (allowed under the name entry.png) inside the 1 MiB cap.

Requires Pillow locally. The submitted program uses stdlib only.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MAX_BYTES = 1_048_576
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")

INK = (17, 17, 17)
RED = (178, 24, 24)
NAVY = (24, 52, 92)
GREY = (90, 90, 90)
LIGHT = (238, 238, 236)
PAPER = (255, 255, 255)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, fill, max_width, spacing=4):
    """Draw wrapped text; returns the y just below the last line."""
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def panel(draw, x, y, w, h, kicker, kcolor, headline, body):
    """One grid panel: coloured kicker bar, bold headline, body text."""
    draw.rectangle([x, y, x + w, y + h], outline=(200, 200, 200), width=1)
    draw.rectangle([x, y, x + w, y + 26], fill=kcolor)
    draw.text((x + 10, y + 5), kicker, font=font(SANS_B, 15), fill=PAPER)
    hy = draw_wrapped(draw, x + 10, y + 36, headline, font(SANS_B, 22),
                      INK, w - 20, spacing=2)
    draw_wrapped(draw, x + 10, hy + 4, body, font(SANS, 16), (40, 40, 40),
                 w - 20, spacing=3)


def draw_ballot_scene(draw, x, y, w, h):
    """Flat illustration: Spanish flag, ballot box, three voters."""
    # Spanish flag: red-yellow-red horizontal stripes.
    fw, fh = w, 54
    draw.rectangle([x, y, x + fw, y + 14], fill=(198, 12, 48))
    draw.rectangle([x, y + 14, x + fw, y + 40], fill=(255, 198, 0))
    draw.rectangle([x, y + 40, x + fw, y + fh], fill=(198, 12, 48))
    # Ballot box.
    bx, by, bw, bh = x + 30, y + fh + 42, 150, 110
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(214, 214, 208),
                   outline=INK, width=2)
    draw.rectangle([bx + 35, by + 12, bx + bw - 35, by + 18], fill=INK)
    # Ballot paper going into the slot, with a red tick.
    draw.rectangle([bx + 55, by - 34, bx + 95, by + 16], fill=PAPER,
                   outline=INK, width=2)
    draw.line([bx + 62, by - 14, bx + 70, by - 4, bx + 88, by - 26],
              fill=RED, width=4)
    # Three voters: simple head-and-shoulders figures.
    for i, col in enumerate([(36, 90, 160), (178, 24, 24), (40, 120, 70)]):
        cx = x + 215 + i * 46
        cy = by + 78
        draw.ellipse([cx - 13, cy - 52, cx + 13, cy - 26], fill=col)
        draw.pieslice([cx - 20, cy - 28, cx + 20, cy + 34], 180, 360,
                      fill=col)


def build(output_path):
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    mx = 28  # page margin

    # Masthead.
    title = "THE WORLD TODAY"
    tf = font(SERIF_B, 66)
    tw = draw.textlength(title, font=tf)
    draw.text(((W - tw) / 2, 18), title, font=tf, fill=INK)
    draw.rectangle([mx, 102, W - mx, 105], fill=INK)
    draw.rectangle([mx, 108, W - mx, 112], fill=RED)

    # Date line.
    date = "SUNDAY 29 NOVEMBER 2026"
    df = font(SANS_B, 24)
    dw = draw.textlength(date, font=df)
    draw.text(((W - dw) / 2, 122), date, font=df, fill=INK)
    sub = "THE DAY'S WORLD NEWS, IN ONE PAGE"
    sf = font(SANS, 15)
    sw = draw.textlength(sub, font=sf)
    draw.text(((W - sw) / 2, 154), sub, font=sf, fill=GREY)
    draw.rectangle([mx, 180, W - mx, 181], fill=(200, 200, 200))

    # Lead story: Spain votes.
    ly = 196
    draw.text((mx, ly), "SPAIN  •  ELECTION DAY", font=font(SANS_B, 18),
              fill=RED)
    headline = "SPAIN VOTES"
    hf = font(SERIF_B, 80)
    draw.text((mx, ly + 28), headline, font=hf, fill=INK)
    y = draw_wrapped(draw, mx, ly + 122,
                     "Snap election: conservatives lead as 38.7 million "
                     "Spaniards vote for a new government.",
                     font(SERIF, 25), INK, 620, spacing=2)
    y = draw_wrapped(draw, mx, y + 6,
                     "Polls open 9am-8pm. The People's Party leads, but "
                     "may need far-right Vox to govern - a first since Franco.",
                     font(SANS, 17), (40, 40, 40), 620, spacing=4)
    draw_ballot_scene(draw, 668, ly + 6, 328, 240)
    draw.rectangle([mx, 448, W - mx, 449], fill=(200, 200, 200))

    # Grid of eight panels, 4 x 2.
    panels = [
        ("GULF", RED, "HORMUZ STAYS SHUT",
         "Iran says the strait stays closed until its conditions are met; "
         "ship traffic down 40%."),
        ("UKRAINE", NAVY, "10 KILLED IN DRONE RAIDS",
         "Seven dead in Nizhyn; Kyiv's power grid hit in overnight attacks."),
        ("MYANMAR", (120, 60, 20), "STRIKES KILL 60 IN 3 DAYS",
         "21 dead at a wedding in Moe Bye; markets also hit, witnesses say."),
        ("UNITED NATIONS", (0, 110, 110), "UN RAPPORTEUR BARRED",
         "Costa Rica holds Francesca Albanese two nights at the airport; "
         "she flies to Mexico."),
        ("FALKLANDS", (90, 60, 140), "OIL PROJECT GOES AHEAD",
         "Tribunal rejects Argentina's bid to halt the Sea Lion oil field."),
        ("CALIFORNIA", (150, 90, 0), "QUAKE SHAKES LOS ANGELES",
         "Magnitude 5.0 off Manhattan Beach; no major damage reported."),
        ("ECONOMY", (30, 100, 40), "BLACK FRIDAY RECORD",
         "US online spending hits $13.1bn, up 11% on last year."),
        ("ISRAEL", (160, 40, 40), "NETANYAHU OFFERS UNITY DEAL",
         "Ex-military chief Eisenkot could serve first as PM in a rotation."),
    ]
    pw, ph, gap = 232, 232, 12
    gx, gy = mx, 464
    for i, (kicker, kcolor, headline, body) in enumerate(panels):
        x = gx + (i % 4) * (pw + gap)
        yy = gy + (i // 4) * (ph + gap)
        panel(draw, x, yy, pw, ph, kicker, kcolor, headline, body)

    # Footer strip.
    fy = 952
    draw.rectangle([mx, fy, W - mx, fy + 44], fill=NAVY)
    footer = ("ALSO: Trump token falls 50% overnight  |  "
              "UK pensions dept confirms cyber attack  |  "
              "Yemen hijack ends, crew safe")
    ff = font(SANS_B, 15)
    fw = draw.textlength(footer, font=ff)
    draw.text(((W - fw) / 2, fy + 12), footer, font=ff, fill=PAPER)

    img.save(output_path, format="JPEG", quality=88, optimize=True)
    size = os.path.getsize(output_path)
    print(f"wrote {output_path} ({size} bytes, {W}x{H})")
    if size > MAX_BYTES:
        print(f"over the 1 MiB cap: {size} bytes", file=sys.stderr)
        return 1
    return 0


def main():
    if len(sys.argv) < 2:
        print("usage: gen_image.py <output>", file=sys.stderr)
        return 2
    return build(sys.argv[1])


if __name__ == "__main__":
    raise SystemExit(main())
