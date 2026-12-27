# the series badge again, with room at the right side and the words in the middle
from PIL import Image, ImageDraw, ImageFont
Z = 4; W, H = 960, 210; im = Image.new("RGBA", (W * Z, H * Z), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = lambda *a: [v * Z for v in a]
d.rounded_rectangle(r(10, 22, W - 10, 182), 80 * Z, fill=(220, 40, 42, 255)); d.rounded_rectangle(r(19, 31, W - 19, 173), 71 * Z, fill=(20, 23, 35, 255))
d.ellipse(r(78, 122, 158, 210 + 0), fill=(41, 95, 145, 255)); d.rectangle(r(78, 166, 158, 170), fill=(41, 95, 145, 255)); d.ellipse(r(81, 74, 155, 156), fill=(255, 217, 179, 255))
d.pieslice(r(78, 58, 158, 138), 180, 360, fill=(224, 40, 42, 255)); d.rounded_rectangle(r(132, 92, 178, 107), 7 * Z, fill=(192, 28, 30, 255)); d.ellipse(r(111, 53, 125, 67), fill=(192, 28, 30, 255))
for x in (104, 131): d.ellipse(r(x - 5, 105, x + 5, 118), fill=(22, 24, 34, 255))
d.arc(r(104, 120, 132, 142), 25, 155, fill=(22, 24, 34, 255), width=4 * Z)
f = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", 76 * Z); x = 194 * Z; cy = 103 * Z
b = f.getbbox("RED CAP EXPLAINS"); y = cy - (b[1] + b[3]) // 2; a = f.getlength("RED CAP"); d.text((x, y), "RED CAP", font=f, fill=(240, 56, 52, 255)); d.text((x + a + 14 * Z, y), "EXPLAINS", font=f, fill=(255, 255, 255, 255)); print("right edge", (x + a + 14 * Z + f.getlength("EXPLAINS")) / Z, "of", W)
im.resize((W, H), Image.LANCZOS).save("/home/claude/cruise/brand/badge_explains2.png")
