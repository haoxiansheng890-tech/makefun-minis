"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

Innocent orange cat beside a torn sofa, paw covered in stuffing.
Python standard library only -- no PIL, no assets. A tiny pixel
buffer, four shape primitives, and a hand-rolled PNG encoder.
"""
import binascii
import math
import struct
import zlib

W, H = 1024, 768
buf = bytearray(W * H * 3)


def set_px(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    """Filled axis-aligned rectangle (inclusive-exclusive)."""
    x0, x1 = max(0, x0), min(W, x1)
    row = bytes(color) * max(0, x1 - x0)
    for y in range(max(0, y0), min(H, y1)):
        i = (y * W + x0) * 3
        buf[i:i + len(row)] = row


def ellipse(cx, cy, rx, ry, color):
    """Filled ellipse centred at (cx, cy)."""
    for y in range(max(0, cy - ry), min(H, cy + ry + 1)):
        t = (y - cy) / ry if ry else 0
        if abs(t) > 1:
            continue
        dx = int(rx * math.sqrt(1 - t * t))
        rect(cx - dx, y, cx + dx + 1, y + 1, color)


def circle(cx, cy, r, color):
    ellipse(cx, cy, r, r, color)


def polygon(points, color):
    """Filled polygon via scanline edge intersections."""
    ys = [p[1] for p in points]
    for y in range(max(0, min(ys)), min(H, max(ys) + 1)):
        xs = []
        for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1]):
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        xs.sort()
        for a, b in zip(xs[::2], xs[1::2]):
            rect(int(round(a)), y, int(round(b)) + 1, y + 1, color)


def line(x0, y0, x1, y1, color, width=3):
    """Thick line: stamp filled circles along the segment."""
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    r = max(1, width // 2)
    for i in range(steps + 1):
        t = i / steps
        circle(int(round(x0 + (x1 - x0) * t)),
               int(round(y0 + (y1 - y0) * t)), r, color)


def rounded_rect(x0, y0, x1, y1, radius, color):
    rect(x0 + radius, y0, x1 - radius, y1, color)
    rect(x0, y0 + radius, x1, y1 - radius, color)
    for cx, cy in [(x0 + radius, y0 + radius), (x1 - radius, y0 + radius),
                   (x0 + radius, y1 - radius), (x1 - radius, y1 - radius)]:
        circle(cx, cy, radius, color)


def save_png(path):
    """Encode the RGB buffer as PNG: IHDR + zlib IDAT + IEND."""
    raw = b"".join(b"\x00" + bytes(buf[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", binascii.crc32(tag + data) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


# --- scene -----------------------------------------------------------
rect(0, 0, W, H, (245, 238, 225))          # wall
rect(0, 560, W, H, (210, 180, 150))        # floor
line(0, 560, W, 560, (180, 150, 120), 4)   # skirting line

# sofa: back, body, arms, cushions (teal)
rounded_rect(120, 240, 700, 380, 40, (74, 160, 175))
rounded_rect(120, 300, 700, 560, 40, (64, 145, 160))
rounded_rect(90, 340, 190, 580, 35, (54, 130, 145))
rounded_rect(630, 340, 730, 580, 35, (54, 130, 145))
rounded_rect(210, 420, 400, 545, 25, (84, 170, 185))
rounded_rect(415, 420, 605, 545, 25, (84, 170, 185))
rect(150, 575, 175, 605, (90, 65, 50))     # legs
rect(645, 575, 670, 605, (90, 65, 50))

# the crime scene: torn patch with stuffing bursting out
polygon([(470, 450), (560, 430), (590, 510), (500, 535), (455, 500)],
        (40, 90, 100))
for cx, cy, r in [(500, 470, 26), (540, 490, 22), (480, 505, 18),
                  (525, 455, 16), (560, 520, 15)]:
    circle(cx, cy, r, (250, 248, 240))
for i in range(3):                          # claw marks on the back
    x = 250 + i * 28
    line(x, 300, x - 18, 380, (35, 80, 92), 6)

# the suspect: orange cat sitting innocently right of the sofa
ORANGE, CREAM, DARK = (240, 160, 80), (252, 230, 200), (60, 45, 40)
STRIPE = (215, 125, 55)
for i in range(41):                         # tail curled around (arc stamps)
    a = math.radians(200 - i * 4.5)
    circle(int(860 + 100 * math.cos(a)), int(570 + 70 * math.sin(a)),
           17, ORANGE)
ellipse(855, 510, 85, 110, ORANGE)          # body
ellipse(857, 542, 48, 73, CREAM)            # belly
for i in range(3):                          # body stripes
    y = 440 + i * 45
    line(785, y, 825, y + 12, STRIPE, 9)
polygon([(775, 330), (800, 240), (845, 310)], ORANGE)   # ears
polygon([(885, 310), (930, 240), (950, 335)], ORANGE)
polygon([(792, 315), (805, 270), (830, 308)], (245, 180, 180))
polygon([(900, 308), (925, 270), (935, 318)], (245, 180, 180))
ellipse(862, 387, 103, 93, ORANGE)          # head
for i in range(3):                          # forehead stripes
    x = 835 + i * 28
    line(x, 305, x, 340, STRIPE, 8)
for ex in (815, 895):                       # wide eyes, looking away
    ellipse(ex, 395, 26, 30, (255, 255, 255))
    ellipse(ex + 13, 397, 11, 15, DARK)
    circle(ex + 16, 391, 5, (255, 255, 255))
polygon([(855, 430), (875, 430), (865, 445)], (230, 120, 130))  # nose
line(865, 445, 850, 458, DARK, 4)           # small "who, me?" mouth
line(865, 445, 880, 458, DARK, 4)
for dy in (-12, 0, 12):                     # whiskers
    line(800, 435 + dy, 730, 425 + dy * 2, DARK, 3)
    line(930, 435 + dy, 1000, 425 + dy * 2, DARK, 3)
ellipse(832, 612, 33, 23, ORANGE)           # clean front paw
line(790, 500, 700, 430, ORANGE, 48)        # raised arm toward sofa
ellipse(695, 425, 40, 40, ORANGE)           # ... paw covered in stuffing
for cx, cy, r in [(680, 410, 20), (710, 430, 16), (665, 440, 14),
                  (700, 395, 12)]:
    circle(cx, cy, r, (250, 248, 240))
for cx, cy, r in [(620, 600, 14), (680, 625, 11), (740, 605, 13)]:
    circle(cx, cy, r, (250, 248, 240))      # stray stuffing trail
for i in range(61):                         # halo of innocence (unbelieved)
    a = math.radians(i * 6)
    circle(int(862 + 63 * math.cos(a)), int(222 + 18 * math.sin(a)),
           5, (245, 200, 60))

# caption in simple 5x7 block letters (no font file needed)
FONT = {
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "'": ["..#..", "..#..", ".#...", ".....", ".....", ".....", "....."],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    " ": ["....."] * 7,
}
caption, scale = "IT WASN'T ME", 6
tw = len(caption) * 6 * scale - scale
for n, ch in enumerate(caption):
    for row, bits in enumerate(FONT[ch]):
        for col, bit in enumerate(bits):
            if bit == "#":
                rect((W - tw) // 2 + (n * 6 + col) * scale,
                     70 + row * scale,
                     (W - tw) // 2 + (n * 6 + col + 1) * scale,
                     70 + (row + 1) * scale, DARK)

save_png("cat.png")
print("saved cat.png")
