

from PIL import Image, ImageDraw, ImageFont
for n in WANT:
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf); globals()["cover_" + n.lower()](c); surf.write_to_png(f"/tmp/cover_{REEL}_{n}.png")
ims = [Image.open(f"/tmp/cover_{REEL}_{n}.png").convert("RGB") for n in WANT]
FT = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", 60); sh = Image.new("RGB", (680 * len(ims) + 40, 1300), (22, 22, 26)); d_ = ImageDraw.Draw(sh)
for k, im in enumerate(ims): sh.paste(im.resize((640, 1138), Image.LANCZOS), (40 + 680 * k, 126)); d_.text((40 + 680 * k + 320, 62), WANT[k], font=FT, fill=(255, 255, 255), anchor="mm")
sh.save(f"/tmp/covers_{REEL}.jpg", quality=93); print("ok", WANT)
