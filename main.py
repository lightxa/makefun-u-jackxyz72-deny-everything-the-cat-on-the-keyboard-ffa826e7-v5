#!/usr/bin/env python3
"""It Was Not Me - a cat caught on the keyboard, denying everything.

Programmatically draws one 1024x1024 PNG to MAKEFUN_OUTPUT_DIR/entry.png
(default /output) using only Pillow.
"""
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2  # supersampling factor
W = H = 1024
CW = W * S


def sc(v):
    return int(round(v * S))


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


def font(size, bold=True):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for path in names:
        if os.path.exists(path):
            return ImageFont.truetype(path, sc(size))
    return ImageFont.load_default()


def mono(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, sc(size))
    return font(size)


# palette
INK = (38, 26, 34)
ORANGE = (243, 146, 55)
ORANGE_D = (203, 105, 32)
ORANGE_L = (255, 184, 96)
CREAM = (255, 238, 205)
PINK = (244, 139, 154)
PINK_D = (214, 96, 118)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def capsule(d, p0, p1, width, fill, outline=None, ow=5):
    if outline:
        d.line(pts([p0, p1]), fill=outline, width=sc(width + ow * 2))
        for p in (p0, p1):
            r = width / 2 + ow
            d.ellipse(box(p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=outline)
    d.line(pts([p0, p1]), fill=fill, width=sc(width))
    for p in (p0, p1):
        r = width / 2
        d.ellipse(box(p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=fill)


def paw_pad(cx, cy, w, angle=0):
    """A raised paw showing its pink pad, toes splayed in denial."""
    layer = Image.new("RGBA", (CW, CW), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    h = w * 1.08
    ld.ellipse(box(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2),
               fill=ORANGE + (255,), outline=INK + (255,), width=sc(6))
    for dx, dy, r in [(-0.34, -0.34, 0.15), (-0.12, -0.46, 0.16),
                      (0.12, -0.46, 0.16), (0.34, -0.34, 0.15)]:
        tx, ty = cx + dx * w, cy + dy * h
        ld.ellipse(box(tx - r * w, ty - r * w * 1.25, tx + r * w, ty + r * w * 1.25),
                   fill=PINK + (255,), outline=INK + (255,), width=sc(4))
    ld.ellipse(box(cx - w * 0.27, cy - h * 0.05, cx + w * 0.27, cy + h * 0.36),
               fill=PINK + (255,), outline=INK + (255,), width=sc(4))
    if angle:
        layer = layer.rotate(angle, resample=Image.BICUBIC, center=(sc(cx), sc(cy)))
    return layer


def draw_monitor(img):
    glow = Image.new("RGBA", (CW, CW), (0, 0, 0, 0))
    ImageDraw.Draw(glow).rounded_rectangle(
        box(500, 40, 1010, 470), radius=sc(36), fill=(120, 220, 235, 90))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(sc(38))))
    d = ImageDraw.Draw(img)
    # stand
    d.polygon(pts([(735, 430), (800, 430), (830, 505), (705, 505)]), fill=(30, 34, 48), outline=INK)
    d.rounded_rectangle(box(650, 495, 885, 525), radius=sc(12), fill=(30, 34, 48), outline=INK, width=sc(4))
    # bezel + screen
    d.rounded_rectangle(box(528, 58, 992, 448), radius=sc(26), fill=(26, 30, 44), outline=INK, width=sc(6))
    d.rounded_rectangle(box(552, 82, 968, 408), radius=sc(14), fill=(196, 240, 244))
    # title bar
    d.rounded_rectangle(box(552, 82, 968, 126), radius=sc(14), fill=(84, 160, 190))
    d.rectangle(box(552, 108, 968, 126), fill=(84, 160, 190))
    for i, c in enumerate([(240, 100, 100), (250, 200, 90), (110, 220, 140)]):
        x = 580 + i * 34
        d.ellipse(box(x - 10, 94, x + 10, 114), fill=c, outline=INK, width=sc(3))
    d.text((sc(790), sc(104)), "untitled.txt", font=font(21), fill=(240, 250, 252), anchor="mm")
    # gibberish the cat typed
    lines = [
        "asdfjkl; asdf;",
        "qwertyuiop 111",
        "zzzzzz mmmmmmm",
        "lkjhgfd poiuyt",
        ";;;;;;; 999999",
        "asdasd fghfgh",
        "xcvbnm,./ xcvb",
    ]
    f = mono(29)
    for i, line in enumerate(lines):
        y = 152 + i * 37
        col = (28, 70, 92) if i % 2 == 0 else (52, 110, 140)
        d.text((sc(664), sc(y)), line, font=f, fill=col, anchor="lm")
    d.rectangle(box(920, 152 + 6 * 37 - 15, 938, 152 + 6 * 37 + 15), fill=(28, 70, 92))
    # screen sheen
    sheen = Image.new("RGBA", (CW, CW), (0, 0, 0, 0))
    ImageDraw.Draw(sheen).polygon(
        pts([(600, 82), (760, 82), (620, 408), (552, 408), (552, 200)]),
        fill=(255, 255, 255, 42))
    img.alpha_composite(sheen)


def draw_keyboard(d, pressed):
    d.polygon(pts([(70, 822), (954, 822), (1006, 1008), (18, 1008)]),
              fill=(43, 46, 66), outline=INK, width=sc(7))
    d.polygon(pts([(70, 822), (954, 822), (966, 862), (58, 862)]), fill=(62, 66, 92))
    rows = [
        "1234567890-=",
        "QWERTYUIOP[]",
        "ASDFGHJKL;'",
        "ZXCVBNM,./",
    ]
    f = font(24)
    for r, row in enumerate(rows):
        y0 = 834 + r * 36
        y1 = y0 + 28
        left = 92 - r * 10 + (14 if r == 3 else 0)
        right = 932 + r * 12
        kw = (right - left) / len(row)
        for i, ch in enumerate(row):
            x0 = left + i * kw + 3
            x1 = left + (i + 1) * kw - 3
            is_pressed = (r, i) in pressed
            dy = 5 if is_pressed else 0
            face = (255, 214, 120) if is_pressed else (226, 231, 244)
            side = (214, 160, 70) if is_pressed else (150, 158, 186)
            d.rounded_rectangle(box(x0, y0 + 6, x1, y1 + 6), radius=sc(7), fill=side, outline=INK, width=sc(3))
            d.rounded_rectangle(box(x0, y0 + dy, x1, y1 + dy), radius=sc(7), fill=face, outline=INK, width=sc(3))
            d.text((sc((x0 + x1) / 2), sc((y0 + y1) / 2 + dy)), ch, font=f,
                   fill=(70, 60, 40) if is_pressed else (52, 58, 84), anchor="mm")
    # space bar
    d.rounded_rectangle(box(330, 982, 700, 1006), radius=sc(9), fill=(150, 158, 186), outline=INK, width=sc(3))
    d.rounded_rectangle(box(330, 976, 700, 1000), radius=sc(9), fill=(226, 231, 244), outline=INK, width=sc(3))


def draw_cat(img):
    d = ImageDraw.Draw(img)
    # body
    d.ellipse(box(105, 470, 705, 1010), fill=ORANGE, outline=INK, width=sc(7))
    shade = Image.new("RGBA", (CW, CW), (0, 0, 0, 0))
    ImageDraw.Draw(shade).ellipse(box(470, 500, 720, 1010), fill=(190, 95, 25, 80))
    mask = Image.new("L", (CW, CW), 0)
    ImageDraw.Draw(mask).ellipse(box(105, 470, 705, 1010), fill=255)
    shade.putalpha(Image.composite(shade.split()[3], Image.new("L", (CW, CW), 0), mask))
    img.alpha_composite(shade)
    d = ImageDraw.Draw(img)
    d.ellipse(box(105, 470, 705, 1010), outline=INK, width=sc(7))
    # belly
    d.ellipse(box(250, 640, 560, 1005), fill=CREAM)
    for (x, y, a) in [(150, 640, -30), (140, 730, -20), (640, 620, 30), (655, 715, 20)]:
        d.line(pts([(x, y), (x + a * 1.6, y + 26)]), fill=ORANGE_D, width=sc(17))

    # ears (behind head top)
    for tip, b0, b1, inner in [
        ((168, 118), (150, 300), (330, 205), [(196, 178), (196, 272), (288, 214)]),
        ((600, 108), (452, 198), (628, 292), [(496, 206), (584, 172), (590, 262)]),
    ]:
        d.polygon(pts([tip, b0, b1]), fill=ORANGE, outline=INK, width=sc(7))
        d.polygon(pts(inner), fill=PINK, outline=INK, width=sc(4))

    # head, big and close
    d.ellipse(box(128, 128, 660, 640), fill=ORANGE, outline=INK, width=sc(8))
    for (x, y) in [(140, 470), (648, 470)]:
        d.polygon(pts([(x, y - 60), (x + (-46 if x < 400 else 46), y + 6), (x, y + 66)]),
                  fill=ORANGE, outline=INK, width=sc(6))
    for dx in (-86, -30, 30, 86):
        d.line(pts([(394 + dx, 152), (394 + dx * 0.82, 228)]), fill=ORANGE_D, width=sc(20))
    for (x, y, dx) in [(158, 400, 62), (168, 462, 56), (630, 400, -62), (620, 462, -56)]:
        d.line(pts([(x, y), (x + dx, y + 12)]), fill=ORANGE_D, width=sc(16))
    # muzzle
    d.ellipse(box(268, 428, 520, 612), fill=CREAM, outline=INK, width=sc(5))

    # raised innocent eyebrows
    d.arc(box(196, 262, 356, 356), start=195, end=335, fill=INK, width=sc(13))
    d.arc(box(436, 262, 596, 356), start=205, end=345, fill=INK, width=sc(13))

    # wide eyes, pupils slid sideways: caught, looking away
    for cx in (276, 516):
        d.ellipse(box(cx - 74, 318, cx + 74, 462), fill=(255, 252, 244), outline=INK, width=sc(7))
        px, py = cx + 34, 378
        d.ellipse(box(px - 40, py - 52, px + 40, py + 52), fill=(62, 140, 92), outline=INK, width=sc(5))
        d.ellipse(box(px - 17, py - 40, px + 17, py + 40), fill=(24, 20, 26))
        d.ellipse(box(px - 26, py - 44, px - 2, py - 20), fill=(255, 255, 255))
        d.ellipse(box(px + 8, py + 14, px + 24, py + 30), fill=(255, 255, 255))

    # nose + small denying 'o' mouth
    d.polygon(pts([(362, 478), (426, 478), (394, 514)]), fill=PINK_D, outline=INK, width=sc(5))
    d.line(pts([(394, 514), (394, 532)]), fill=INK, width=sc(6))
    d.ellipse(box(368, 532, 424, 584), fill=(120, 52, 62), outline=INK, width=sc(6))
    d.ellipse(box(382, 556, 410, 580), fill=PINK)
    # blush
    for cx in (212, 580):
        bl = Image.new("RGBA", (CW, CW), (0, 0, 0, 0))
        ImageDraw.Draw(bl).ellipse(box(cx - 52, 470, cx + 52, 522), fill=(244, 130, 130, 110))
        img.alpha_composite(bl.filter(ImageFilter.GaussianBlur(sc(10))))
    d = ImageDraw.Draw(img)
    # whiskers
    for (x0, y0, x1, y1) in [
        (300, 500, 96, 462), (302, 528, 100, 532), (306, 554, 128, 598),
        (488, 500, 692, 462), (486, 528, 688, 532), (482, 554, 660, 598),
    ]:
        d.line(pts([(x0, y0), (x1, y1)]), fill=(255, 248, 232), width=sc(7))
        d.line(pts([(x0, y0), (x1, y1)]), fill=INK, width=sc(2))

    # raised denying paw in front of the cheek: palm out, "not me!"
    capsule(d, (230, 700), (140, 520), 98, ORANGE, outline=INK, ow=6)
    for (x, y) in [(182, 612), (158, 558)]:
        d.line(pts([(x - 36, y + 10), (x + 36, y - 16)]), fill=ORANGE_D, width=sc(15))
    img.alpha_composite(paw_pad(128, 438, 168, angle=12))
    d = ImageDraw.Draw(img)
    for r in (112, 146):
        d.arc(box(128 - r, 438 - r, 128 + r, 438 + r), start=145, end=230, fill=(255, 240, 190), width=sc(9))

    # guilty arm reaching down to the keyboard
    capsule(d, (560, 700), (742, 862), 104, ORANGE, outline=INK, ow=6)
    for (x, y) in [(628, 758), (676, 806)]:
        d.line(pts([(x - 16, y - 36), (x + 22, y + 30)]), fill=ORANGE_D, width=sc(15))


def planted_paw(img):
    """Paw flat on the keys, toes spread, pressing them down."""
    d = ImageDraw.Draw(img)
    cx, cy = 768, 892
    for dx in (-72, -26, 22, 68):
        d.ellipse(box(cx + dx - 31, cy - 88, cx + dx + 31, cy + 2),
                  fill=ORANGE_L, outline=INK, width=sc(6))
        d.line(pts([(cx + dx, cy - 78), (cx + dx, cy - 44)]), fill=ORANGE_D, width=sc(6))
    d.ellipse(box(cx - 104, cy - 40, cx + 104, cy + 74), fill=ORANGE, outline=INK, width=sc(7))
    d.ellipse(box(cx - 104, cy - 40, cx + 104, cy + 22), fill=ORANGE_L)
    d.arc(box(cx - 104, cy - 40, cx + 104, cy + 74), start=180, end=360, fill=INK, width=sc(7))
    for dx in (-50, -2, 46):
        d.line(pts([(cx + dx, cy - 36), (cx + dx, cy + 4)]), fill=INK, width=sc(5))
    # impact ticks: keys being mashed
    for (x0, y0, x1, y1) in [(622, 820, 596, 788), (768, 800, 768, 762), (912, 820, 940, 788)]:
        d.line(pts([(x0, y0), (x1, y1)]), fill=(255, 224, 130), width=sc(10))


def main():
    img = Image.new("RGBA", (CW, CW), (24, 34, 54, 255))
    d = ImageDraw.Draw(img)
    top, bottom = (30, 48, 78), (16, 26, 44)
    for y in range(H):
        d.rectangle([0, sc(y), CW, sc(y + 1)], fill=lerp(top, bottom, y / H))
    rng = random.Random(7)
    for _ in range(70):
        x, y, r = rng.uniform(0, 1024), rng.uniform(0, 640), rng.uniform(1.5, 4)
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=(150, 190, 220))
    # desk
    d.rectangle(box(0, 780, 1024, 1024), fill=(92, 62, 52))
    d.rectangle(box(0, 780, 1024, 806), fill=(122, 84, 66))
    d.line(pts([(0, 780), (1024, 780)]), fill=INK, width=sc(6))
    sh = Image.new("RGBA", (CW, CW), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse(box(60, 900, 980, 1020), fill=(0, 0, 0, 110))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(sc(22))))

    draw_monitor(img)
    draw_cat(img)
    # keyboard in front of the body, then the guilty paw on top of it
    d = ImageDraw.Draw(img)
    draw_keyboard(d, pressed={(2, 0), (2, 1), (2, 2), (2, 6), (2, 7), (2, 8), (1, 9), (3, 5)})
    planted_paw(img)

    # vignette
    vig = Image.new("L", (CW, CW), 0)
    ImageDraw.Draw(vig).ellipse(box(-260, -260, 1284, 1284), fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(sc(120)))
    dark = Image.new("RGBA", (CW, CW), (6, 8, 18, 255))
    img = Image.composite(img, dark, vig)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    final = img.convert("RGB").resize((W, H), Image.LANCZOS)
    final.save(os.path.join(out_dir, "entry.png"), "PNG", optimize=True)


if __name__ == "__main__":
    main()
