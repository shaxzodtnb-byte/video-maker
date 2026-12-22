"""Natural Earth I shaded relief (public domain) -> geo/relief_eu.jpg (full detail, Europe and around) + geo/relief_world.jpg.
Usage: python3 geo_relief.py NE1_HR_LC_SR_W.tif geo"""
import sys, json
from PIL import Image, ImageEnhance
Image.MAX_IMAGE_PIXELS = None
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB'); ppd = im.width / 360
import numpy as np
def grade(x):
    """Richer, deeper colours (user: the light version looked washed out): darker land, deep calm sea keeping the sea-floor shading."""
    x = ImageEnhance.Color(x).enhance(1.1)
    a = np.asarray(x).astype(np.float32) / 255
    sea = (a[..., 2] > a[..., 0] + .06) & (a[..., 2] > a[..., 1] - .02)
    lum = a.mean(2)
    land = a ** 1.5
    land = (.72 * land + .28 * land.mean(2, keepdims=True)) * np.array([.90, .92, .80], np.float32)  # calmer, deeper olive instead of bright farmland yellow
    ref = np.median(lum[sea]) if sea.any() else .7
    deep = np.array([.13, .36, .62], np.float32)[None, None, :] * np.clip(.8 + 1.2 * (lum - ref), .55, 1.25)[..., None]
    a = np.where(sea[..., None], deep, land)
    return ImageEnhance.Contrast(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))).enhance(1.08)
def parch(x, px):
    """Vintage parchment style (competitor look): cream land keeping the terrain shading, teal sea with sea-floor tone, paper grain."""
    from PIL import ImageFilter
    a = np.asarray(x).astype(np.float32) / 255
    sea = (a[..., 2] > a[..., 0] + .06) & (a[..., 2] > a[..., 1] - .02)
    lum = a.mean(2); lo = np.asarray(Image.fromarray((lum * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(px * 6))).astype(np.float32) / 255
    hp = lum - lo
    m = np.asarray(Image.fromarray((sea * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(px * 2.2))).astype(np.float32) / 255
    rng = np.random.RandomState(3); h, w = lum.shape
    def nz(s): return np.asarray(Image.fromarray((rng.rand(max(2, h // s), max(2, w // s)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255 - .5
    grain = 1 + .05 * nz(max(1, px // 3)) + .07 * nz(px * 8) + .05 * nz(px * 40)
    shade = np.clip(1 + 2.0 * hp + .25 * (lum - .55), .62, 1.15)
    landc = np.array([.87, .80, .63], np.float32)[None, None, :] * shade[..., None] * (1 - .16 * m)[..., None]
    ref = np.median(lum[sea]) if sea.any() else .7
    seac = np.array([.37, .60, .64], np.float32)[None, None, :] * np.clip(.92 + 1.0 * (lum - ref), .7, 1.12)[..., None] * (1 + .12 * (1 - m))[..., None]
    out_ = np.where(sea[..., None], seac, landc) * grain[..., None]
    return Image.fromarray((np.clip(out_, 0, 1) * 255).astype(np.uint8))
L, T, R, B = -32, 72, 66, 24
grade(im.crop((int((L + 180) * ppd), int((90 - T) * ppd), int((R + 180) * ppd), int((90 - B) * ppd)))).save(f'{out}/relief_eu.jpg', quality=93)
grade(im.resize((im.width // 4, im.height // 4), Image.LANCZOS)).save(f'{out}/relief_world.jpg', quality=93)
eu = im.crop((int((L + 180) * ppd), int((90 - T) * ppd), int((R + 180) * ppd), int((90 - B) * ppd)))
parch(eu, int(ppd / 10)).save(f'{out}/relief_eu_p.jpg', quality=92)
parch(im.resize((im.width // 4, im.height // 4), Image.LANCZOS), max(1, int(ppd / 40))).save(f'{out}/relief_world_p.jpg', quality=92)
json.dump({'eu': [L, T, R, B, ppd], 'world': [-180, 90, 180, -90, ppd / 4]}, open(f'{out}/relief.json', 'w'))
print('relief ok', ppd)
