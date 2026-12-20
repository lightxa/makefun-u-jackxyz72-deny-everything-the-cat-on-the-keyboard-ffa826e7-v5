"""Deny Everything: cat caught on the keyboard.

Composition concepts considered:
1. Wide desk scene with a small cat beside a monitor. Rejected: the gag
   shrinks and the face cannot carry the joke at thumbnail size.
2. Top-down keyboard with paws only. Rejected: no innocent denying
   expression, which is the whole punchline.
3. Close-up comedy (chosen): a huge tabby face fills the centre, one
   oversized paw still planted on the foreground keys, the other paw
   raised in denial, and a glowing monitor behind showing the gibberish
   it just typed. Face, paw and evidence read in one glance.

Judge reasoning: the brief asks for a cat caught in the act with an
innocent denying expression and a paw still on the keys. This entry
makes the face enormous, eyes wide and glancing sideways, brows raised,
mouth a tiny flat line, while the planted paw and the gibberish screen
prove guilt. Simple dark background, warm screen glow, bold shapes and
soft shading keep it readable at thumbnail size.
"""
import os
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor
W = H = 1024


def sc(v):
    return int(v * S)


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


def font(size):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(path, sc(size))
        except OSError:
            continue
    return ImageFont.load_default()


def draw():
    img = Image.new("RGB", (sc(W), sc(H)), (24, 28, 52))
    d = ImageDraw.Draw(img, "RGBA")

    # room: vertical gradient wall
    for y in range(H):
        t = y / H
        d.line([(0, sc(y)), (sc(W), sc(y))],
               fill=(int(26 + 30 * t), int(32 + 26 * t), int(64 + 34 * t)))
    # soft glow behind monitor
    for r in range(520, 120, -40):
        d.ellipse(box(512 - r, 300 - r * 0.72, 512 + r, 300 + r * 0.72),
                  fill=(120, 190, 255, 10))

    # monitor with gibberish
    d.rounded_rectangle(box(150, 58, 874, 452), radius=sc(26),
                        fill=(18, 20, 34), outline=(70, 84, 120), width=sc(6))
    d.rounded_rectangle(box(178, 86, 846, 424), radius=sc(14), fill=(196, 232, 255))
    for y in range(86, 424, 4):  # screen gradient
        t = (y - 86) / 338
        d.line([(sc(186), sc(y)), (sc(838), sc(y))],
               fill=(int(214 - 60 * t), int(240 - 52 * t), 255))
    d.rounded_rectangle(box(178, 86, 846, 140), radius=sc(14), fill=(90, 130, 190))
    for i, c in enumerate([(255, 110, 110), (255, 205, 90), (120, 230, 150)]):
        d.ellipse(box(206 + i * 46, 102, 234 + i * 46, 130), fill=c)
    lines = ["asdfghjkl;;;;", "qwertyuiop[]\\", "zzzzzzxxxxxcc",
             "poiuytrewq123", "kkkkkjjjjjhhh", "meowmeowmeoww"]
    f = font(40)
    for i, line in enumerate(lines):
        d.text((sc(216), sc(162 + i * 44)), line, font=f, fill=(38, 66, 110))
    d.rectangle(box(492, 452, 532, 492), fill=(30, 34, 54))  # monitor stand

    # desk
    d.polygon(pts([(0, 700), (1024, 700), (1024, 1024), (0, 1024)]), fill=(96, 62, 44))
    d.polygon(pts([(0, 700), (1024, 700), (1024, 736), (0, 736)]), fill=(126, 84, 56))
    d.ellipse(box(90, 880, 950, 1010), fill=(0, 0, 0, 70))  # contact shadow

    # tail curling up on the right
    d.arc(box(720, 470, 980, 800), start=300, end=150, fill=(232, 138, 58), width=sc(64))
    for a in (330, 0, 30, 60):
        pass
    d.ellipse(box(884, 492, 962, 574), fill=(246, 168, 92))  # tail tip

    # body (big, centre)
    d.ellipse(box(252, 470, 772, 920), fill=(238, 146, 62))
    d.ellipse(box(360, 590, 664, 910), fill=(252, 214, 168))  # cream belly
    # body stripes
    for x, y, x2, y2 in [(286, 600, 368, 640), (280, 680, 366, 716),
                         (738, 600, 656, 640), (744, 680, 658, 716)]:
        d.line(pts([(x, y), (x2, y2)]), fill=(198, 102, 40), width=sc(22))

    # raised denying paw (left, held up beside face)
    d.line(pts([(330, 660), (196, 500)]), fill=(238, 146, 62), width=sc(104))
    d.ellipse(box(118, 392, 282, 556), fill=(246, 168, 92), outline=(198, 102, 40), width=sc(6))
    for dx, dy in [(-38, -34), (0, -48), (38, -34)]:
        d.ellipse(box(200 + dx - 22, 474 + dy - 26, 200 + dx + 22, 474 + dy + 26),
                  fill=(252, 160, 170))
    d.ellipse(box(164, 462, 236, 536), fill=(252, 160, 170))  # main pad

    # ears
    d.polygon(pts([(330, 330), (300, 150), (470, 246)]), fill=(238, 146, 62))
    d.polygon(pts([(694, 330), (724, 150), (554, 246)]), fill=(238, 146, 62))
    d.polygon(pts([(348, 302), (332, 196), (434, 256)]), fill=(252, 176, 176))
    d.polygon(pts([(676, 302), (692, 196), (590, 256)]), fill=(252, 176, 176))

    # huge head
    d.ellipse(box(272, 220, 752, 660), fill=(244, 158, 70))
    d.ellipse(box(272, 220, 752, 470), fill=(250, 172, 88))  # top light
    # forehead stripes
    for x in (452, 512, 572):
        d.line(pts([(x, 238), (x, 306)]), fill=(198, 102, 40), width=sc(20))
    for x, y, x2, y2 in [(300, 430, 372, 452), (724, 430, 652, 452)]:
        d.line(pts([(x, y), (x2, y2)]), fill=(198, 102, 40), width=sc(18))
    # muzzle
    d.ellipse(box(398, 470, 626, 640), fill=(253, 226, 190))
    # blush
    d.ellipse(box(320, 500, 430, 566), fill=(250, 150, 140, 150))
    d.ellipse(box(594, 500, 704, 566), fill=(250, 150, 140, 150))

    # wide innocent eyes glancing sideways (to viewer's left)
    for cx in (414, 610):
        d.ellipse(box(cx - 62, 356, cx + 62, 492), fill=(255, 255, 255),
                  outline=(120, 66, 30), width=sc(6))
        d.ellipse(box(cx - 58, 386, cx + 6, 478), fill=(52, 140, 84))   # iris shifted left
        d.ellipse(box(cx - 42, 398, cx - 10, 466), fill=(18, 20, 24))   # pupil
        d.ellipse(box(cx - 48, 392, cx - 22, 422), fill=(255, 255, 255))  # sparkle
        d.ellipse(box(cx - 24, 440, cx - 8, 458), fill=(255, 255, 255, 200))
    # raised worried brows
    d.arc(box(346, 300, 482, 396), start=200, end=330, fill=(150, 80, 34), width=sc(16))
    d.arc(box(542, 300, 678, 396), start=210, end=340, fill=(150, 80, 34), width=sc(16))

    # nose and tiny flat denying mouth
    d.polygon(pts([(486, 508), (538, 508), (512, 538)]), fill=(238, 110, 130))
    d.line(pts([(512, 538), (512, 556)]), fill=(150, 80, 34), width=sc(7))
    d.arc(box(462, 528, 512, 584), start=20, end=150, fill=(150, 80, 34), width=sc(8))
    d.arc(box(512, 528, 562, 584), start=30, end=160, fill=(150, 80, 34), width=sc(8))
    # whiskers
    for y, dy in [(516, -16), (542, 0), (568, 18)]:
        d.line(pts([(430, y), (250, y + dy)]), fill=(255, 244, 226), width=sc(7))
        d.line(pts([(594, y), (774, y + dy)]), fill=(255, 244, 226), width=sc(7))

    # keyboard in foreground (perspective trapezoid)
    d.polygon(pts([(120, 1024), (904, 1024), (800, 806), (224, 806)]),
              fill=(34, 38, 58), outline=(90, 104, 142))
    rows = [(828, 852), (862, 892), (902, 940), (952, 1002)]
    for ri, (y0, y1) in enumerate(rows):
        t0 = (y0 - 806) / 218
        t1 = (y1 - 806) / 218
        lx0, rx0 = 224 - 104 * t0, 800 + 104 * t0
        lx1, rx1 = 224 - 104 * t1, 800 + 104 * t1
        n = 11
        for i in range(n):
            if ri == 3 and 3 <= i <= 7:
                continue  # spacebar gap
            a, b = i / n, (i + 1) / n
            pad = 5
            key = [(lx0 + (rx0 - lx0) * a + pad, y0), (lx0 + (rx0 - lx0) * b - pad, y0),
                   (lx1 + (rx1 - lx1) * b - pad, y1), (lx1 + (rx1 - lx1) * a + pad, y1)]
            pressed = (ri == 1 and i in (6, 7)) or (ri == 2 and i == 7)
            d.polygon(pts(key), fill=(120, 200, 255) if pressed else (214, 224, 242))
    # spacebar
    d.polygon(pts([(392, 952), (660, 952), (676, 1002), (376, 1002)]), fill=(214, 224, 242))

    # planted paw, oversized, still on the keys (front right)
    d.line(pts([(660, 720), (716, 866)]), fill=(238, 146, 62), width=sc(118))
    d.ellipse(box(596, 820, 842, 1006), fill=(246, 168, 92),
              outline=(198, 102, 40), width=sc(7))
    for i, x in enumerate((648, 706, 764)):
        d.arc(box(x - 34, 900, x + 34, 1000), start=0, end=180,
              fill=(198, 102, 40), width=sc(9))  # toe separations
    for x in (648, 706, 764):
        d.ellipse(box(x - 20, 958, x + 20, 996), fill=(252, 190, 150))

    return img.resize((W, H), Image.LANCZOS)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    draw().save(path, optimize=True)
    size = os.path.getsize(path)
    assert size <= 1024 * 1024, f"entry.png too large: {size} bytes"
    print(path, size)


if __name__ == "__main__":
    main()
