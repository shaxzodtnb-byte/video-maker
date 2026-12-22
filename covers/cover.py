"""Bright competitor-style Short cover (1080x1920) from covers/specs/<name>.json.
kind "map": bright map, coloured countries (gold/blue/pale/red with glow), national flags, arrow, 2 lines of big text, emoji.
kind "art": a scene from art/<name>/ brightened, big text, emoji.
Flags: noto-emoji region-flags (Apache 2.0). Emoji: Twemoji (CC-BY 4.0). Usage: python3 covers/cover.py <name> [GEO_DIR]"""
import json, math, os, sys, urllib.request, io
import numpy as np, cairo, cairosvg
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
N = sys.argv[1]; GEO = sys.argv[2] if len(sys.argv) > 2 else 'geo'; S = json.load(open(f'covers/specs/{N}.json'))
W, H = (1280, 720) if S.get('wide') else (1080, 1920); FD = 'brand/fonts/'; CA = 'covers/assets'; os.makedirs(CA, exist_ok=True); os.makedirs('covers/out', exist_ok=True)
hx = lambda h: tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
def fetch(url, fn):
    p = f'{CA}/{fn}'
    if not os.path.exists(p): open(p, 'wb').write(urllib.request.urlopen(url, timeout=60).read())
    return p
def emoji(code, size):
    svg = fetch(f'https://raw.githubusercontent.com/jdecked/twemoji/main/assets/svg/{code}.svg', f'{code}.svg')
    return Image.open(io.BytesIO(cairosvg.svg2png(url=svg, output_width=size, output_height=size))).convert('RGBA')
def flagimg(cc): return Image.open(fetch(f'https://raw.githubusercontent.com/googlefonts/noto-emoji/main/third_party/region-flags/png/{cc}.png', f'{cc}.png')).convert('RGBA')
F = lambda n, s: ImageFont.truetype(FD + n, s)

def fit(text, maxw, size):
    while size > 40 and ImageDraw.Draw(Image.new('RGB', (1, 1))).textlength(text, font=F('Montserrat-ExtraBold.ttf', size)) > maxw: size -= 4
    return size

if S['kind'] == 'map':
    G = {}
    for f in json.load(open(f'{GEO}/ne_10m_admin_0_countries.geojson'))['features']:
        g = f['geometry']; ps = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        G[f['properties']['ADM0_A3']] = [np.array(q[0], float) for q in ps]
    cr = [r for r in G['RUS'] if 32.3 <= r[:, 0].mean() <= 36.8 and 44.2 <= r[:, 1].mean() <= 46.3]
    G['RUS'] = [r for r in G['RUS'] if not any(r is c for c in cr)]; G['UKR'] += cr
    lon0, lat0, km = S['cam']; k = W / (km / 111.32); cl = math.cos(math.radians(lat0)); CX, CY = W / 2, 1010
    P = lambda a: np.c_[CX + (a[:, 0] - lon0) * cl * k, CY - (a[:, 1] - lat0) * k]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, H)
    if S.get('dark'): g.add_color_stop_rgb(0, .03, .07, .2); g.add_color_stop_rgb(1, .01, .03, .1)
    else: g.add_color_stop_rgb(0, .09, .38, .78); g.add_color_stop_rgb(1, .04, .2, .5)
    c.set_source(g); c.paint()
    col = {}
    for i in S.get('pale', []): col[i] = '#FFE7A3'
    for i in S.get('blue', []): col[i] = '#7FD3FF'
    for i in S.get('gold', []): col[i] = '#FFC93C'
    base = '#3A4256' if S.get('dark') else '#E3DCCB'
    def path(Q):
        c.move_to(*Q[0])
        for x, y in Q[1:]: c.line_to(x, y)
        c.close_path()
    red = []
    span = km / 111.32 / cl * 1.4
    for iso, rs in G.items():
        for r in rs:
            if r[:, 0].max() < lon0 - span or r[:, 0].min() > lon0 + span or r[:, 1].max() < lat0 - span * 1.4 or r[:, 1].min() > lat0 + span * 1.4: continue
            Q = P(r)
            if iso in S.get('red', []): red.append(Q); continue
            path(Q); c.set_source_rgb(*hx(col.get(iso, base))); c.fill_preserve(); c.set_source_rgba(.35, .3, .25, .55); c.set_line_width(2.5); c.stroke()
    im = Image.frombuffer('RGBA', (W, H), bytes(s.get_data()), 'raw', 'BGRA', 0, 1).copy()
    if red:
        gl = Image.new('RGBA', (W, H)); gd = ImageDraw.Draw(gl)
        for Q in red: gd.polygon([tuple(p) for p in Q], fill=(255, 60, 40, 255))
        gl = gl.filter(ImageFilter.GaussianBlur(28)); im.alpha_composite(gl); im.alpha_composite(gl)
        s2 = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s2)
        for Q in red: path(Q)
        c.set_source_rgb(*hx('#E5322B')); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke()
        im.alpha_composite(Image.frombuffer('RGBA', (W, H), bytes(s2.get_data()), 'raw', 'BGRA', 0, 1).copy())
    if S.get('route'):
        Q = P(np.array(S['route'], float)); d = ImageDraw.Draw(im)
        d.line([tuple(p) for p in Q], fill=(255, 255, 255, 255), width=14, joint='curve')
        for p in (Q[0], Q[-1]): d.ellipse((p[0] - 18, p[1] - 18, p[0] + 18, p[1] + 18), fill=(255, 214, 10))
    def flag(cc, lon, lat, w=150):
        x, y = P(np.array([[lon, lat]]))[0]; fl = flagimg(cc); h = int(w * fl.height / fl.width); fl = fl.resize((w, h)); d = ImageDraw.Draw(im); pole = int(w * .9)
        sh = Image.new('RGBA', (W, H)); ImageDraw.Draw(sh).rectangle((x + 6, y - pole + 6, x + w + 12, y - pole + h + 12), fill=(0, 0, 0, 90)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
        d.line((x, y, x, y - pole), fill=(60, 60, 60), width=7); d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(40, 40, 40))
        bd = Image.new('RGBA', (w + 12, h + 12), (255, 255, 255, 255)); bd.alpha_composite(fl, (6, 6)); im.alpha_composite(bd, (int(x), int(y - pole)))
    for cc, lon, lat in S.get('flags', []): flag(cc, lon, lat)
    tgt = P(np.array([S['arrow']]))[0] if S.get('arrow') else None
else:
    a = Image.open(f"art/{N}/{S['img']}").convert('RGB'); sc = max(W / a.width, H / a.height)
    a = a.resize((int(a.width * sc), int(a.height * sc)), Image.LANCZOS)
    a = a.crop(((a.width - W) // 2, (a.height - H) // 2, (a.width - W) // 2 + W, (a.height - H) // 2 + H))
    a = ImageEnhance.Color(ImageEnhance.Contrast(ImageEnhance.Brightness(a).enhance(1.12)).enhance(1.15)).enhance(1.3)
    im = a.convert('RGBA')
    sh = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(sh)
    gh = 330 if S.get('wide') else 700
    for y in range(0, gh): d.line((0, y, W, y), fill=(5, 10, 30, int(170 * (1 - y / gh) ** 1.5)))
    im.alpha_composite(sh); tgt = None
d = ImageDraw.Draw(im)
def txt(t, y, s, fill, st=12):
    s = fit(t, W - 90, s); d.text((W / 2, y), t, font=F('Montserrat-ExtraBold.ttf', s), fill=fill, anchor='ma', stroke_width=st, stroke_fill=(8, 18, 45)); return s
if S.get('wide'): txt(S['top'], 30, 92, 'white', 10); bs = txt(S['big'], 140, 150, S.get('big_col', '#FFD60A'), 12)
else: txt(S['top'], 190, 116, 'white'); bs = txt(S['big'], 330, 190, S.get('big_col', '#FFD60A'))
if tgt is not None:
    kx, ky = tgt; ar = Image.new('RGBA', (W, H)); ad = ImageDraw.Draw(ar); sx, sy = (260, 560) if kx > W / 2 else (W - 260, 560)
    bend = -140 if kx > W / 2 else 140
    pts = [(sx + (kx - sx) * u + bend * math.sin(math.pi * u), sy + (ky - 50 - sy) * u) for u in np.linspace(0, 1, 40)]
    ad.line(pts, fill=(255, 214, 10, 255), width=26, joint='curve')
    ex, ey = pts[-1]; px, py = pts[-4]; an = math.atan2(ey - py, ex - px)
    tip = (ex + 60 * math.cos(an), ey + 60 * math.sin(an)); ad.polygon([tip, (ex + 45 * math.cos(an + 2.3), ey + 45 * math.sin(an + 2.3)), (ex + 45 * math.cos(an - 2.3), ey + 45 * math.sin(an - 2.3))], fill=(255, 214, 10, 255))
    blk = Image.new('RGBA', (W, H), (0, 0, 0, 0)); blk.putalpha(ar.getchannel('A').point(lambda v: v // 2))
    im.alpha_composite(blk.filter(ImageFilter.GaussianBlur(10)), (6, 8)); im.alpha_composite(ar)
em = emoji(S['emoji'], 220)
if S.get('wide'): im.alpha_composite(em, (W - 260, H - 250))
else: im.alpha_composite(em, (50, 560) if (tgt is not None and tgt[0] < W / 2) else (W - 270, 560))
d.text((60 if S.get('wide') else W - 60, H - (40 if S.get('wide') else 520)), 'EVERYTHING FOR SCIENCE', font=F('Montserrat-SemiBold.ttf', 28), fill=(255, 255, 255, 200), anchor='ls' if S.get('wide') else 'rs')
im.convert('RGB').save(f'covers/out/{N}.jpg', quality=93); print('cover', N)
