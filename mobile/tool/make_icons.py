"""Regenerates the launcher icons and Play Store graphics. Run from the repo root: python3 mobile/tool/make_icons.py"""
from PIL import Image, ImageDraw, ImageFont

BRAND = (0x1D, 0x6F, 0xD8, 255)


def icon(size, round_bg=True):
    S = size * 4  # draw large, then downscale for smooth edges
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if round_bg:
        d.rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=BRAND)
    else:
        d.rectangle([0, 0, S, S], fill=BRAND)
    cx, r, cy = S / 2, S * 0.19, S * 0.60  # water drop: circle + triangle
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill='white')
    d.polygon([(cx, cy - r * 2.25), (cx - r * 0.93, cy - r * 0.37), (cx + r * 0.93, cy - r * 0.37)], fill='white')
    d.ellipse([cx - r * 0.55, cy - r * 0.1, cx - r * 0.2, cy + r * 0.45], fill=(0x9F, 0xC5, 0xF5, 255))
    return im.resize((size, size), Image.LANCZOS)


res = 'mobile/android/app/src/main/res'
for name, sz in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)]:
    icon(sz).save(f'{res}/mipmap-{name}/ic_launcher.png')

# Play Store: 512x512 square, no transparency (Play applies its own rounded mask).
icon(512, round_bg=False).convert('RGB').save('mobile/assets/branding/play_icon_512.png')

# Play Store feature graphic: 1024x500.
fg = Image.new('RGB', (1024, 500), BRAND[:3])
fg.paste(icon(300, round_bg=False).convert('RGB'), (80, 100))
d = ImageDraw.Draw(fg)
bold = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 64)
reg = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 34)
d.text((420, 170), 'Ghauri Town', fill='white', font=bold)
d.text((420, 260), 'Water tanker booking & khata', fill='white', font=reg)
fg.save('mobile/assets/branding/feature_graphic_1024x500.png')
print('icons written')
