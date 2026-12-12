# Generates icon-180.png, icon-192.png and icon-512.png: white ₹ on iOS blue.
# Needs Pillow:  python3 -m venv .venv && .venv/bin/pip install pillow && .venv/bin/python make_icons.py
from PIL import Image, ImageDraw, ImageFont
import glob

CANDIDATES = (
    glob.glob('/System/Library/Fonts/SFNS.ttf') +
    glob.glob('/System/Library/Fonts/Supplemental/Arial Unicode.ttf') +
    glob.glob('/System/Library/Fonts/Supplemental/Arial Bold.ttf') +
    glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf', recursive=True) +
    glob.glob('C:/Windows/Fonts/arialbd.ttf')
)

def has_rupee(f):
    # A font without the glyph draws its "missing" box, which looks the same as an unknown character.
    miss = f.getmask('\uffff').getbbox()
    return f.getmask('\u20b9').getbbox() not in (None, miss) and f.getbbox('\u20b9') != f.getbbox('\uffff')

def font(size):
    for p in CANDIDATES:
        f = ImageFont.truetype(p, size)
        if hasattr(f, 'set_variation_by_name'):
            try: f.set_variation_by_name('Bold')
            except Exception: pass
        if has_rupee(f):
            return f, p
    raise SystemExit('No installed font has the ₹ glyph; add one to CANDIDATES.')

for s in (180, 192, 512):
    im = Image.new('RGB', (s, s), (0, 122, 255))   # iOS system blue, full bleed
    d = ImageDraw.Draw(im)
    f, path = font(int(s * 0.78))
    d.text((s / 2, s / 2), '\u20b9', font=f, fill='white', anchor='mm')
    im.save(f'icon-{s}.png')
print('icons written with', path)
