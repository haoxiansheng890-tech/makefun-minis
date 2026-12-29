"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

Draws an innocent-looking orange cat sitting beside a torn sofa,
one paw suspiciously covered in stuffing. Pure PIL, no assets.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 768
img = Image.new("RGB", (W, H), (245, 238, 225))
d = ImageDraw.Draw(img)

# floor and wall line
d.rectangle([0, 560, W, H], fill=(210, 180, 150))
d.line([0, 560, W, 560], fill=(180, 150, 120), width=4)

# sofa body (teal), back and arms
d.rounded_rectangle([120, 300, 700, 560], radius=40, fill=(64, 145, 160))
d.rounded_rectangle([120, 240, 700, 380], radius=40, fill=(74, 160, 175))
d.rounded_rectangle([90, 340, 190, 580], radius=35, fill=(54, 130, 145))
d.rounded_rectangle([630, 340, 730, 580], radius=35, fill=(54, 130, 145))
# cushions
d.rounded_rectangle([210, 420, 400, 545], radius=25, fill=(84, 170, 185))
d.rounded_rectangle([415, 420, 605, 545], radius=25, fill=(84, 170, 185))

# the crime scene: torn patch with stuffing bursting out
d.polygon([(470, 450), (560, 430), (590, 510), (500, 535), (455, 500)],
          fill=(40, 90, 100))
for cx, cy, r in [(500, 470, 26), (540, 490, 22), (480, 505, 18),
                  (525, 455, 16), (560, 520, 15)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 248, 240))
# claw marks
for i in range(3):
    x = 250 + i * 28
    d.line([x, 300, x - 18, 380], fill=(35, 80, 92), width=6)

# the suspect: orange cat sitting innocently to the right of the sofa
ORANGE, CREAM, DARK = (240, 160, 80), (252, 230, 200), (60, 45, 40)
# tail curled around
d.arc([760, 500, 960, 640], start=200, end=20, fill=ORANGE, width=34)
# body and belly
d.ellipse([770, 400, 940, 620], fill=ORANGE)
d.ellipse([810, 470, 905, 615], fill=CREAM)
# stripes on body
for i in range(3):
    y = 440 + i * 45
    d.line([785, y, 825, y + 12], fill=(215, 125, 55), width=9)
# head, ears, inner ears
d.polygon([(775, 330), (800, 240), (845, 310)], fill=ORANGE)
d.polygon([(885, 310), (930, 240), (950, 335)], fill=ORANGE)
d.polygon([(792, 315), (805, 270), (830, 308)], fill=(245, 180, 180))
d.polygon([(900, 308), (925, 270), (935, 318)], fill=(245, 180, 180))
d.ellipse([760, 295, 965, 480], fill=ORANGE)
# forehead stripes
for i in range(3):
    x = 835 + i * 28
    d.line([x, 305, x, 340], fill=(215, 125, 55), width=8)
# wide innocent eyes looking away from the sofa
for ex in (815, 895):
    d.ellipse([ex - 26, 365, ex + 26, 425], fill=(255, 255, 255))
    d.ellipse([ex + 2, 382, ex + 24, 412], fill=DARK)
    d.ellipse([ex + 8, 386, ex + 17, 397], fill=(255, 255, 255))
# nose, small "who, me?" mouth, whiskers
d.polygon([(855, 430), (875, 430), (865, 445)], fill=(230, 120, 130))
d.arc([838, 438, 865, 462], 0, 180, fill=DARK, width=4)
d.arc([865, 438, 892, 462], 0, 180, fill=DARK, width=4)
for dy in (-12, 0, 12):
    d.line([800, 435 + dy, 730, 425 + dy * 2], fill=DARK, width=3)
    d.line([930, 435 + dy, 1000, 425 + dy * 2], fill=DARK, width=3)
# front paws: left clean, right raised and covered in stuffing
d.ellipse([800, 590, 865, 635], fill=ORANGE)
d.line([(790, 500), (700, 430)], fill=ORANGE, width=48)
d.ellipse([655, 385, 735, 465], fill=ORANGE)
for cx, cy, r in [(680, 410, 20), (710, 430, 16), (665, 440, 14), (700, 395, 12)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 248, 240))
# stray stuffing trail from sofa to cat
for cx, cy, r in [(620, 600, 14), (680, 625, 11), (740, 605, 13)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 248, 240))

# halo of innocence (nobody believes it) and caption
d.ellipse([800, 205, 925, 240], outline=(245, 200, 60), width=10)
try:
    font = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)
except OSError:
    font = ImageFont.load_default()
caption = "It was like that when I got here."
tw = d.textlength(caption, font=font)
d.text(((W - tw) / 2, 90), caption, font=font, fill=(60, 45, 40))

img.save("cat.png")
print("saved cat.png")
