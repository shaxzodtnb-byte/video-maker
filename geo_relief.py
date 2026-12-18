"""Natural Earth I shaded relief (public domain) -> geo/relief_eu.jpg (full detail, Europe and around) + geo/relief_world.jpg.
Usage: python3 geo_relief.py NE1_HR_LC_SR_W.tif geo"""
import sys, json
from PIL import Image, ImageEnhance
Image.MAX_IMAGE_PIXELS = None
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB'); ppd = im.width / 360
def grade(x): return ImageEnhance.Contrast(ImageEnhance.Color(ImageEnhance.Brightness(x).enhance(1.06)).enhance(1.18)).enhance(1.05)
L, T, R, B = -32, 72, 66, 24
grade(im.crop((int((L + 180) * ppd), int((90 - T) * ppd), int((R + 180) * ppd), int((90 - B) * ppd)))).save(f'{out}/relief_eu.jpg', quality=93)
grade(im.resize((im.width // 4, im.height // 4), Image.LANCZOS)).save(f'{out}/relief_world.jpg', quality=93)
json.dump({'eu': [L, T, R, B, ppd], 'world': [-180, 90, 180, -90, ppd / 4]}, open(f'{out}/relief.json', 'w'))
print('relief ok', ppd)
