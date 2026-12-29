"""Map-animated vertical Short (1080x1920): narrated beats, a moving map camera, highlighted countries, word captions.

mapshort/<name>.json:
{"category": "world", "title": "WHY UZBEKISTAN IS DOUBLE-LANDLOCKED", "voice": "am_michael", "speed": 1.0, "mood": "curious",
 "beats": [{"id": "b1", "say": "Sentence one. Sentence two.",
            "cam": [lon, lat, width_km],           # where the camera flies at the start of the beat
            "hi": {"UZB": "gold", "LIE": "gold"},  # countries coloured from this beat on (replaces the last set unless "keep": true)
            "seq": ["KAZ", "KGZ"], "seq_from": 1,  # one country lit (and named) per sentence, from sentence seq_from
            "seq_color": "blue",
            "label": [["Uzbekistan", lon, lat]],   # names on the map
            "ring": [[lon, lat]],                  # pulsing circles
            "line": [[lon, lat], ...],             # a route that draws itself
            "lake": "Caspian Sea",                 # a lake to light up
            "card": "1918",                        # a big year/number card
            "parts": [["RUS", [19.5, 54.2, 23, 55.4], "gold"]]}]}  # colour only the pieces of a country inside a box

Needs GEO_DIR with ne_50m/ne_10m admin-0 countries and ne_10m lakes (geojson). Result: out/<name>.mp4, out/<name>_check.jpg, out/<name>_timing.json.
"""
import json, os, re, sys, math, subprocess
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.io import wavfile

J = json.load(open(sys.argv[1])); NAME = os.path.splitext(os.path.basename(sys.argv[1]))[0]
GEO = os.environ.get('GEO_DIR', 'geo'); BR = 'brand'; OUT = 'out'; os.makedirs(OUT, exist_ok=True); os.makedirs('tmp', exist_ok=True)
B = json.load(open(f'{BR}/brand.json')); C = B['colors']; WIDE = bool(J.get('wide'))
W, H = (1920, 1080) if WIDE else (1080, 1920); FPS = J.get('fps', 30)
SEG = os.environ.get('SEG')    # "i/n": render only that slice of frames (video only), timing from out/<name>_timing.json
PREP = os.environ.get('PREP')  # voice, timing and sound only
TEST = os.environ.get('TEST')  # "t1,t2,..": only render those stills, with made-up timing
hexrgb = lambda h: tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
VIN = J.get('map_style') == 'vintage'
SAT = J.get('map_style') == 'sat'  # satellite relief, saturated country fills, bold white labels, tilted camera, no figures (reference video the user liked, Dec 20)  # parchment land + teal sea (competitor look), flat strong fills, serif labels
DAY = J.get('map_style', 'day') in ('day', 'vintage', 'sat') and os.path.exists(f"{os.environ.get('GEO_DIR', 'geo')}/relief.json")
PAL = {'gold': C['gold_bright'], 'gold2': C['gold'], 'blue': C['blue'], 'red': C['red'], 'violet': C['violet'], 'gray': '#3A4C72', 'white': '#FFFFFF'}
F = lambda role, s: ImageFont.truetype(f"{BR}/fonts/{B['fonts'][role]}", s)

# ---------- geography
def load(path):
    out = {}
    for f in json.load(open(path))['features']:
        p = f['properties']; iso = p.get('ADM0_A3') or p.get('ISO_A3')
        g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        rings = [np.array(r, dtype=np.float64) for poly in polys for r in poly[:1]]  # outer rings only
        bb = np.array([min(r[:, 0].min() for r in rings), min(r[:, 1].min() for r in rings), max(r[:, 0].max() for r in rings), max(r[:, 1].max() for r in rings)])
        out[iso] = dict(rings=rings, bb=bb, name=p.get('NAME'), lx=p.get('LABEL_X'), ly=p.get('LABEL_Y'))
    # Crimea is drawn as part of Ukraine (internationally recognised borders)
    if 'RUS' in out and 'UKR' in out:
        cr = [r for r in out['RUS']['rings'] if 32.3 <= r[:, 0].mean() <= 36.8 and 44.2 <= r[:, 1].mean() <= 46.3]
        if cr:
            out['RUS']['rings'] = [r for r in out['RUS']['rings'] if not any(r is c for c in cr)]; out['UKR']['rings'] += cr
    return out
G50 = load(f'{GEO}/ne_50m_admin_0_countries.geojson'); G10 = load(f'{GEO}/ne_10m_admin_0_countries.geojson')
LAKES = {}
for f in json.load(open(f'{GEO}/ne_10m_lakes.geojson'))['features']:
    if (9 if f['properties'].get('scalerank') is None else f['properties']['scalerank']) <= 2:
        g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        LAKES.setdefault(f['properties'].get('name') or '?', []).extend(np.array(p[0]) for p in polys)

# ---------- narration
beats = J['beats']
def sents(t): return [s.strip() for s in re.findall(r'[^.?!]+[.?!]', t)]
if SEG:
    T = json.load(open(f'{OUT}/{NAME}_timing.json')); total = T.pop('_total')
elif TEST:
    t = .7; T = {}
    for b in beats:
        ss = [];st = t
        for s in sents(b['say']): d = len(s) * .062; ss.append((round(t, 2), round(t + d, 2))); t += d + .3
        t += .3; T[b['id']] = dict(at=st, end=t, s=ss)
    total = t + .8
else:
    import voice_track
    V, T, total = voice_track.track(beats, J.get('voice', 'am_michael'), J.get('speed', 1.0), lead=.35, inner=.22)
    total = math.ceil((total + .6) * FPS) / FPS
    wavfile.write('tmp/voice.wav', voice_track.SR, V.astype(np.float32))
if not SEG: json.dump(dict(T, _total=total), open(f'{OUT}/{NAME}_timing.json', 'w'), indent=1)

# words with times (each sentence's words spread by their letters)
WORDS = []
PHR = sorted(([k.lower().split(), v] for k, v in J.get('show', {}).items() if ' ' in k), key=lambda kv: -len(kv[0]))
for b in beats:
    for s, (a, e) in zip(sents(b['say']), T[b['id']]['s']):
        ws = s.split(); L = sum(len(w) + 2 for w in ws); x = a
        tw = []
        for w in ws: d = (e - a) * (len(w) + 2) / L; tw.append([x, x + d, w]); x += d
        # spoken phrases shown as digits in captions: "show": {"twenty sixteen": "2016"}
        i = 0
        while i < len(tw):
            for k_, v_ in PHR:
                n_ = len(k_)
                if [re.sub(r'[^\w-]', '', w[2]).lower() for w in tw[i:i + n_]] == k_:
                    tail = re.sub(r'^.*?([,.?!]*)$', r'\1', tw[i + n_ - 1][2]); tw[i:i + n_] = [[tw[i][0], tw[i + n_ - 1][1], v_ + tail]]; break
            i += 1
        WORDS += [tuple(w) for w in tw]
# captions: chunks of up to 3 words, cut at sentence ends
CH = []; cur = []
if os.environ.get('NOCAP'): WORDS = []
for w in WORDS:
    cur.append(w)
    if len(cur) == 3 or w[2][-1] in '.?!,':
        CH.append(cur); cur = []
if cur: CH.append(cur)

# ---------- timeline of map state
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
cams = []; state = []; hi = {}
for b in beats:
    tb = T[b['id']]
    if 'cam' in b: cams.append((tb['at'] - .25, b['cam']))
    if 'hi' in b:
        hi = dict(hi, **b['hi']) if b.get('keep') else dict(b['hi'])
    state.append((tb['at'], b, dict(hi)))
def cam_at(t):
    c0 = cams[0][1]; t0 = -9
    for k, (tc, c) in enumerate(cams):
        if t < tc: break
        prev = cams[k - 1][1] if k else c; t0 = tc; c0 = c
        dur = 1.1 if abs(math.log(c[2] / prev[2])) < 1.2 and abs(c[0] - prev[0]) < 30 else 1.6
        u = ease((t - tc) / dur)
        # zoom out in the middle of long flights
        lon = prev[0] + (c[0] - prev[0]) * u; lat = prev[1] + (c[1] - prev[1]) * u
        z = math.exp(math.log(prev[2]) + (math.log(c[2]) - math.log(prev[2])) * u)
        far = math.hypot(c[0] - prev[0], c[1] - prev[1])
        if far > 25: z *= 1 + (far / 40) * math.sin(math.pi * u)
        c0 = (lon, lat, z * (1 - .03 * max(0, t - tc - dur) / 6))  # slow push-in
        if DAY: c0 = (c0[0], c0[1], max(c0[2], J.get('min_km') or ((1100 if WIDE else 620) if VIN else (800 if WIDE else 480))))  # the relief picture gets soft closer than this
    if DAY: c0 = (c0[0], c0[1], max(c0[2], J.get('min_km') or ((1100 if WIDE else 620) if VIN else (800 if WIDE else 480))))
    return c0
def beat_at(t):
    cur = state[0]
    for s in state:
        if t >= s[0] - .25: cur = s
    return cur

# ---------- drawing
CX, CY = W / 2, (H / 2 if WIDE else (1150 if SAT else 860))
def proj(cam):
    lon0, lat0, km = cam; k = W / (km / 111.32); cl = math.cos(math.radians(lat0))
    return (lambda a: np.c_[CX + (a[:, 0] - lon0) * cl * k, CY - (a[:, 1] - lat0) * k]), k, cl
def view_bb(cam, k, cl):
    lon0, lat0, _ = cam; dx = W / 2 / (k * cl) * 1.3; dy = H / 2 / k * 1.3
    return lon0 - dx, lat0 - dy, lon0 + dx, lat0 + dy
def path(ctx, P):
    ctx.move_to(*P[0])
    for x, y in P[1:]: ctx.line_to(x, y)
    ctx.close_path()

FONT_L = F('label_bold', (64 if SAT else 46) if not WIDE else 40); FONT_T = F('headline', 62 if not WIDE else 58); FONT_C = F('headline', 84 if not WIDE else 66); FONT_CARD = F('headline', 230 if not WIDE else 190)
def text_img(txt, font, fill, stroke=6, sfill=(5, 10, 25, 255)):
    d = ImageDraw.Draw(Image.new('RGBA', (1, 1))); x0, y0, x1, y1 = d.textbbox((0, 0), txt, font=font, stroke_width=stroke)
    im = Image.new('RGBA', (x1 - x0 + 4, y1 - y0 + 4)); ImageDraw.Draw(im).text((2 - x0, 2 - y0), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=sfill); return im
FONT_V = ImageFont.truetype(f'{BR}/fonts/IMFell-Italic.ttf', 64 if not WIDE else 54); FONT_VC = ImageFont.truetype(f'{BR}/fonts/IMFell-Regular.ttf', 240 if not WIDE else 190)
CACHE = {}
def timg(*a):
    if a not in CACHE: CACHE[a] = text_img(*a)
    return CACHE[a]

# top title plate (static)
cat = B['categories'][J.get('category', 'world')]; ACC = C[cat['accent']]
TOP = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(TOP)
words = J['title'].split(); lines = []; cur = ''
for w in words:
    t = (cur + ' ' + w).strip()
    if d.textlength(t, font=FONT_T) > W - 2 * 90 and cur: lines.append(cur); cur = w
    else: cur = t
lines.append(cur); y = 200 if not WIDE else 90; TOPBOT = y + 40 + 76 * len(lines) + 8
d.rounded_rectangle((60, y - 30, W - 60, y + 40 + 76 * len(lines) + 8), 28, fill=(11, 23, 51, 225), outline=ACC, width=3)
d.text((W / 2, y + 2), cat['label'], font=F('label_bold', 30), fill=ACC, anchor='mt')
for i, l in enumerate(lines): d.text((W / 2, y + 44 + 76 * i), l, font=FONT_T, fill='white', anchor='mt')
WM = Image.new('RGBA', (W, H)); ImageDraw.Draw(WM).text((W - 70, H - (300 if not WIDE else 40)), 'EVERYTHING FOR SCIENCE', font=F('heading', 26), fill=(255, 255, 255, 110), anchor='rs')

# ---------- day map: Natural Earth shaded relief under the vector borders
if DAY:
    Image.MAX_IMAGE_PIXELS = None
    RB = json.load(open(f'{GEO}/relief.json')); RIM = {k: Image.open(f'{GEO}/relief_{k}{"_p" if VIN else ""}.jpg') for k in RB}
    for v in RIM.values(): v.load()
    DPAL = {'gold': '#E0A82E', 'gold2': '#E9C46A', 'blue': '#2E4C9E', 'red': '#C0392B', 'violet': '#7E57C2', 'gray': '#8A8174', 'white': '#FFFFFF', 'orange': '#E07B2A', 'teal': '#2A9D8F', 'green': '#4E9F3D', 'navy': '#1F2F5C'} if VIN else {'gold': '#FFB300', 'gold2': '#F7C948', 'blue': '#3446C8', 'red': '#F4312A', 'violet': '#7E57C2', 'gray': '#5B6470', 'white': '#FFFFFF'}
def relief(cam, k, cl):
    lon0, lat0, _ = cam; l = lon0 - CX / (k * cl); r = lon0 + (W - CX) / (k * cl); tp = lat0 + CY / k; bt = lat0 - (H - CY) / k
    L, T, R_, B_, ppd = RB['eu']; key = 'eu' if (l >= L and r <= R_ and tp <= T and bt >= B_ and (r - l) * ppd > W * .35) else 'world'
    L, T, R_, B_, ppd = RB[key]
    src = RIM[key]; x0, y0, x1, y1 = (l - L) * ppd, (T - tp) * ppd, (r - L) * ppd, (T - bt) * ppd
    cx0, cy0, cx1, cy1 = max(0, x0), max(0, y0), min(src.width, x1), min(src.height, y1)
    if (cx0, cy0, cx1, cy1) == (x0, y0, x1, y1): im = src.resize((W, H), Image.BICUBIC, box=(x0, y0, x1, y1))
    else:  # view runs past the edge of the picture: fill with sea colour
        sx, sy = W / (x1 - x0), H / (y1 - y0); im = Image.new('RGB', (W, H), (88, 142, 150) if VIN else (86, 128, 172))
        if cx1 > cx0 and cy1 > cy0:
            ow, oh = max(1, round((cx1 - cx0) * sx)), max(1, round((cy1 - cy0) * sy))
            im.paste(src.resize((ow, oh), Image.BICUBIC, box=(cx0, cy0, cx1, cy1)), (round((cx0 - x0) * sx), round((cy0 - y0) * sy)))
    a = np.asarray(im.convert('RGBA'))[..., [2, 1, 0, 3]].copy()
    return cairo.ImageSurface.create_for_data(memoryview(a), cairo.FORMAT_ARGB32, W, H, W * 4), a
LP = [None]; EXT = [0]
def slabs(ctx, bs, SL, km=1500):
    """extruded country slabs (reference look): soft shadow, darker side walls, terrain on the lit top face, white rim. Returns the lift in px."""
    EXH = J.get('ext', 42) * min(1.3, (1700 / km) ** .55) * (.55 if km < 900 else 1); SL = sorted(SL, key=lambda q: np.mean([Q[:, 1].mean() for Q in q[0]])); top = 0
    for qs, col, al, u in SL:
        e = EXH * u * (.35 + .65 * al); top = max(top, e)
        for k, a in ((18, .10), (12, .12), (7, .14), (3, .16)):
            ctx.save(); ctx.translate(k * .8, k * 1.2 - 0)
            for Q in qs: path(ctx, Q)
            ctx.set_source_rgba(0, 0, .05, a); ctx.fill(); ctx.restore()
        n = max(2, int(e / 3)); 
        for i in range(n + 1):
            ctx.save(); ctx.translate(0, -e * i / n)
            for Q in qs: path(ctx, Q)
            sh = .32 + .30 * i / n; ctx.set_source_rgb(*[c * sh for c in col]); ctx.fill(); ctx.restore()
        ctx.save(); ctx.translate(0, -e)
        for Q in qs: path(ctx, Q)
        ctx.clip_preserve(); ctx.save(); ctx.translate(0, e); ctx.set_source_surface(bs, 0, -e); ctx.paint(); ctx.restore()
        ctx.set_source_rgba(*col, .62 * al); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, .95); ctx.set_line_width(3.4); ctx.stroke(); ctx.restore(); ctx.reset_clip()
    return top
def mapimg(t):
    cam = cam_at(t); P, k, cl = proj(cam); vb = view_bb(cam, k, cl)
    tb, b, hcol = beat_at(t)
    G = G10 if cam[2] < 3500 else G50
    if DAY:
        bs, keep_ = relief(cam, k, cl); s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(s); ctx.set_source_surface(bs, 0, 0); ctx.paint()
    else:
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(s)
        ctx.set_source_rgb(*hexrgb(B['map']['water'])); ctx.paint()
        # soft vignette of the sea
        g = cairo.RadialGradient(CX, CY, 200, CX, CY, 1300); g.add_color_stop_rgba(0, .08, .16, .32, .55); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g); ctx.paint()
    # which countries light up now
    lit = dict(hcol)
    bt = T[b['id']]
    if b.get('seq'):
        sf = b.get('seq_from', 0)
        for i, iso in enumerate(b['seq']):
            if i + sf < len(bt['s']) and t >= bt['s'][i + sf][0] - .1: lit[iso] = b.get('seq_color', 'blue')
    since = t - (tb - .25); prev = beat_prev(t)
    land = hexrgb(B['map']['land'])
    TG_ = {}; SL = []
    for iso, c in G.items():
        bb = c['bb']
        if bb[2] < vb[0] or bb[0] > vb[2] or bb[3] < vb[1] or bb[1] > vb[3]: continue
        col = land
        if iso in lit:
            tgt = hexrgb((DPAL if DAY else PAL)[lit[iso]]); TG_[iso] = tgt
            # a colour that is new in this beat fades in over .5 s (a sequence country from its own sentence)
            if b.get('seq') and iso in b['seq'] and iso not in hcol:
                j = b['seq'].index(iso) + b.get('seq_from', 0); u = ease((t - bt['s'][j][0] + .1) / .4)
            else:
                u = 1 if prev.get(iso) == lit[iso] else ease(since / .5)
            col = tuple(land[i] + (tgt[i] - land[i]) * (.92 * u) for i in range(3))
        PT = [(bx, pc) for pi, bx, pc in b.get('parts', []) if pi == iso]
        groups = {}
        for r in c['rings']:
            if r[:, 0].max() < vb[0] or r[:, 0].min() > vb[2]: continue
            Q = P(r)
            if np.ptp(Q[:, 0]) < .6 and np.ptp(Q[:, 1]) < .6: continue
            mx, my = r[:, 0].mean(), r[:, 1].mean(); rc = col
            for bx, pc in PT:
                if bx[0] <= mx <= bx[2] and bx[1] <= my <= bx[3]:
                    tg = hexrgb((DPAL if DAY else PAL)[pc]); TG_[iso] = tg; u2 = ease(since / .5); rc = tuple(col[i] + (tg[i] - col[i]) * .92 * u2 for i in range(3))
            groups.setdefault(rc, []).append(Q)
        for rc, qs in groups.items():
            if SAT and DAY and rc != land:
                a_ = max(abs(rc[i] - land[i]) for i in range(3)) / max(1e-6, max(abs(TG_[iso][i] - land[i]) for i in range(3))) if iso in TG_ else 1
                SL.append((qs, TG_.get(iso, rc), min(1, a_), 1 if prev.get(iso) == lit.get(iso) else ease(since / .6))); continue
            for Q in qs: path(ctx, Q)
            if DAY:
                if rc != land:  # lit: translucent colour over the relief, strong white edge
                    a_ = max(abs(rc[i] - land[i]) for i in range(3)) / max(1e-6, max(abs(TG_[iso][i] - land[i]) for i in range(3))) if iso in TG_ else 1
                    ctx.set_source_rgba(*TG_.get(iso, rc), (.86 if VIN else .74) * min(1, a_)); ctx.fill_preserve()
                    if VIN: ctx.set_source_rgba(.16, .12, .09, .85); ctx.set_line_width(3.0 if cam[2] < 3500 else 2.0)
                    else: ctx.set_source_rgba(1, 1, 1, .95); ctx.set_line_width(3.2 if cam[2] < 3500 else 2.2)
                elif VIN: ctx.set_source_rgba(.30, .22, .15, .38); ctx.set_line_width(1.4 if cam[2] < 3500 else 1.0)
                else: ctx.set_source_rgba(1, 1, 1, .5); ctx.set_line_width(1.5 if cam[2] < 3500 else 1.0)
                ctx.stroke()
            else:
                ctx.set_source_rgb(*rc); ctx.fill_preserve()
                ctx.set_source_rgba(*hexrgb(B['map']['border']), B['map']['border_alpha']); ctx.set_line_width(1.6 if cam[2] < 3500 else 1.1); ctx.stroke()
    if SL: EXT[0] = slabs(ctx, bs, SL, cam[2])
    # lakes (in sea colour; one may glow)
    for nm, rings in LAKES.items():
        glow = b.get('lake') == nm
        if DAY and not glow: continue
        for r in rings:
            if r[:, 0].max() < vb[0] or r[:, 0].min() > vb[2] or r[:, 1].max() < vb[1] or r[:, 1].min() > vb[3]: continue
            path(ctx, P(r))
        wcol = hexrgb(B['map']['water'])
        if glow:
            u = .5 + .5 * math.sin(since * 4); bl = hexrgb(C['blue']); wcol = tuple(wcol[i] + (bl[i] - wcol[i]) * (.35 + .25 * u) for i in range(3))
        if glow and SAT:
            for r in rings:
                if r[:, 0].max() < vb[0] or r[:, 0].min() > vb[2] or r[:, 1].max() < vb[1] or r[:, 1].min() > vb[3]: continue
                path(ctx, P(r))
            u = .5 + .5 * math.sin(since * 4); ctx.set_source_rgba(.10, .72 + .1 * u, 1.0, .96); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, .95); ctx.set_line_width(4); ctx.stroke(); continue
        ctx.set_source_rgb(*wcol); ctx.fill()
    # route that draws itself
    if b.get('line'):
        Q = P(np.array(b['line'], float)); seg = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; L = seg[-1] * ease((since - .6) / 2.2)
        ctx.set_source_rgb(*hexrgb('#FFD60A' if SAT else C['white'])); ctx.set_line_width(12 if SAT else 9); ctx.set_dash([] if SAT else [26, 16]); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(*Q[0]); last = Q[0]
        for i in range(1, len(Q)):
            if seg[i] <= L: ctx.line_to(*Q[i]); last = Q[i]
            else:
                f = (L - seg[i - 1]) / (seg[i] - seg[i - 1]); last = Q[i - 1] + (Q[i] - Q[i - 1]) * max(0, f); ctx.line_to(*last); break
        if DAY: ctx.set_source_rgba(.04, .08, .2, .6); ctx.set_line_width(19 if SAT else 15); ctx.stroke_preserve(); ctx.set_source_rgb(*((1, .84, .04) if SAT else (1, 1, 1))); ctx.set_line_width(12 if SAT else 9)
        ctx.stroke(); ctx.set_dash([])
        if L > 0 and not SAT: ctx.arc(*last, 15, 0, 2 * math.pi); ctx.set_source_rgb(*hexrgb(C['gold_bright'])); ctx.fill()
        if L > 0 and SAT and b.get('line_prop'): LP[0] = (last, b['line_prop'])
    for lon, lat in b.get('ring', []):
        q = P(np.array([[lon, lat]]))[0]
        for ph in (0, .5):
            u = ((since * .8 + ph) % 1); ctx.arc(q[0], q[1], 30 + 110 * u, 0, 2 * math.pi)
            ctx.set_source_rgba(*hexrgb(C['gold_bright']), .9 * (1 - u)); ctx.set_line_width(7); ctx.stroke()
        ctx.arc(q[0], q[1], 14, 0, 2 * math.pi); ctx.set_source_rgb(*hexrgb(C['gold_bright'])); ctx.fill_preserve()
        if DAY: ctx.set_source_rgba(.04, .08, .2, .8); ctx.set_line_width(3); ctx.stroke()
        else: ctx.new_path()
    for wv in b.get('waves', []):  # expanding shock/tsunami rings: at, km_s (km per second of video), n, gap_s, t0, col, max_km
        q = P(np.array([wv['at']]))[0]; kpx = k / 111.32
        for i in range(wv.get('n', 3)):
            u = since - wv.get('t0', 0) - i * wv.get('gap_s', .7)
            if u <= 0: continue
            rk = min(u * wv.get('km_s', 1500), wv.get('max_km', 1e9)); r = rk * kpx
            a = max(0, 1 - rk / wv.get('max_km', 1e9)) if 'max_km' in wv else .9
            if r < 2 or a <= 0: continue
            ctx.arc(q[0], q[1], r, 0, 2 * math.pi); ctx.set_source_rgba(*hexrgb(wv.get('col', '#FFFFFF')), .85 * a); ctx.set_line_width(wv.get('width', 8)); ctx.stroke()
    for ar in b.get('arrows', []): draw_arrow(ctx, P, ar, since)
    im = Image.frombuffer('RGBA', (W, H), bytes(s.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
    # labels: fixed ones and the lit sequence names
    labs = list(b.get('label', []))
    if b.get('seq'):
        for iso in b['seq']:
            if lit.get(iso) and iso in G: labs.append([G[iso]['name'], G[iso]['lx'], G[iso]['ly']])
    for lb in labs:
        nm, lon, lat = lb[:3]; q = P(np.array([[lon, lat]]))[0]
        if VIN: ti = timg(nm, FONT_V, (255, 250, 238) if (len(lb) > 3 and lb[3] == 'w') else (62, 44, 30), 3, (40, 28, 20, 170) if (len(lb) > 3 and lb[3] == 'w') else (240, 230, 204, 170))
        else: ti = timg(nm, FONT_L, 'white', 5)
        im.paste(ti, (int(q[0] - ti.width / 2), int(q[1] - ti.height / 2)), ti)
    im = im.convert('RGBA')
    if SAT and LP[0]:
        (lx, ly), code = LP[0]; LP[0] = None; e = ACT.emoji(code, 150); im.alpha_composite(e, (int(lx - e.width * .15), int(ly - e.height * .85)))
    if SAT:
        im, Hf = tilt(im, J.get('tilt', .26))
        def Pt(a):
            q = P(a); v = np.c_[q, np.ones(len(q))] @ Hf.T; return v[:, :2] / v[:, 2:3]
        draw_actors(im, b, since, Pt, t); return im
    draw_actors(im, b, since, P, t)
    return im

# ---------- illustrated scenes ("art": {"img": "03.png", "from": 0, "to": 1, "fx": "snow|smoke|embers|dust|rays", "move": "in|out|left|right|up|down", "shake": 0})
ART = os.environ.get('ART_DIR', J.get('art_dir', f'art/{NAME}'))
if J.get('art_release') and not os.path.isdir(ART) and not TEST:
    subprocess.run(['gh', 'release', 'download', J['art_release'], '-D', ART, '-p', '*.png'], check=True)
ARTC = {}
def art_src(n):
    if n not in ARTC:
        a = Image.open(f'{ART}/{n}').convert('RGB'); sc = max(W * 1.18 / a.width, H * 1.18 / a.height)
        a = a.resize((int(a.width * sc), int(a.height * sc)), Image.LANCZOS)
        # grade towards the brand: a touch of navy in the shadows, soft vignette
        arr = np.asarray(a).astype(np.float32); nv = np.array([11, 23, 51], np.float32)
        lum = arr.mean(2, keepdims=True) / 255; arr = arr * (.88 + .12 * lum) + nv * (1 - lum) * .12
        yy, xx = np.mgrid[0:a.height, 0:a.width]; r = np.hypot((xx - a.width / 2) / (a.width / 2), (yy - a.height / 2) / (a.height / 2))
        arr *= (1 - .38 * np.clip(r - .55, 0, 1) ** 1.4)[..., None]
        ARTC[n] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    return ARTC[n]
rng = np.random.RandomState(7)
PART = {k: rng.rand(160, 4) for k in ('snow', 'embers', 'dust', 'smoke')}
def particles(im, kind, u, tt):
    if kind in (None, 'none'): return im
    ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov); P_ = PART.get(kind if kind != 'rays' else 'dust')
    if kind == 'rays':
        for i in range(5):
            x = W * (.15 + .18 * i) + 60 * math.sin(tt * .3 + i); a = int(26 + 14 * math.sin(tt * .7 + i * 1.7))
            d.polygon([(x - 30, -10), (x + 30, -10), (x + 260, H), (x + 80, H)], fill=(255, 226, 160, a))
        ov = ov.filter(__import__('PIL.ImageFilter', fromlist=['x']).GaussianBlur(30)); im.alpha_composite(ov); P_ = PART['dust']; kind = 'dust'; ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov)
    for x0, y0, sp, sz in P_:
        if kind == 'snow':
            y = (y0 * H + tt * (90 + 140 * sp)) % H; x = (x0 * W + 40 * math.sin(tt * (.6 + sp) + y0 * 9)) % W; r = 2 + 5 * sz; c = (255, 255, 255, int(150 + 90 * sz))
        elif kind == 'embers':
            y = (y0 * H - tt * (120 + 220 * sp)) % H; x = (x0 * W + 50 * math.sin(tt * (1 + sp) + y0 * 7)) % W; r = 1.5 + 4 * sz; c = (255, int(120 + 100 * sz), 40, int(140 + 110 * math.sin(tt * 5 + x0 * 30) ** 2))
        elif kind == 'smoke':
            y = (y0 * H - tt * (25 + 40 * sp)) % H; x = (x0 * W + tt * 20 * (sp - .5)) % W; r = 60 + 140 * sz; c = (40, 40, 48, 22)
        else:
            y = (y0 * H + tt * (12 + 20 * sp)) % H; x = (x0 * W + 25 * math.sin(tt * .4 + y0 * 5)) % W; r = 1 + 2.5 * sz; c = (255, 236, 190, int(70 + 100 * sz))
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    if kind == 'smoke': ov = ov.filter(__import__('PIL.ImageFilter', fromlist=['x']).GaussianBlur(22))
    im.alpha_composite(ov); return im
VF = {}
def vidframe(a, el):
    """art beat with a real animated clip (image-to-video): {"vid": "01.mp4"}; plays at natural speed from the start of the beat, holds the last frame"""
    d = f"tmp/vid_{NAME}_{os.path.splitext(a['vid'])[0]}"
    if not os.path.isdir(d):
        os.makedirs(d); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f"{ART}/{a['vid']}", '-vf', f'fps=24,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}', '-q:v', '3', f'{d}/%04d.jpg'], check=True)
    n = len(os.listdir(d)); k = min(n, max(1, int(el * 24) + 1)); p = f'{d}/{k:04d}.jpg'
    if p not in VF:
        if len(VF) > 40: VF.clear()
        VF[p] = Image.open(p).convert('RGBA')
    return VF[p].copy()
def artimg(a, u, tt):
    if a.get('vid'): return particles(vidframe(a, a.get('_el', 0)), a.get('fx'), u, tt)
    src = art_src(a['img']); mv = a.get('move', 'in'); u = ease(u * .9 + .05) * .6 + u * .4
    z = {'in': 1 + .14 * u, 'out': 1.14 - .14 * u}.get(mv, 1.08)
    vw = src.width / 1.18 / z * 1.0; vh = vw * H / W
    cx, cy = src.width / 2, src.height / 2; dx = (src.width - vw) / 2; dy = (src.height - vh) / 2
    if mv == 'left': cx += dx * (.8 - 1.6 * u)
    if mv == 'right': cx += dx * (-.8 + 1.6 * u)
    if mv == 'up': cy += dy * (.8 - 1.6 * u)
    if mv == 'down': cy += dy * (-.8 + 1.6 * u)
    sh = a.get('shake', 0)
    if sh: cx += sh * 14 * math.sin(tt * 23) * math.sin(tt * 3.1); cy += sh * 10 * math.sin(tt * 19 + 1)
    box = (cx - vw / 2, cy - vh / 2, cx + vw / 2, cy + vh / 2)
    im = src.resize((W, H), Image.BICUBIC, box=box).convert('RGBA')
    if a.get('fx') == 'embers':  # fire flicker
        f = 1 + .06 * math.sin(tt * 11) * math.sin(tt * 4.3); im = Image.eval(im.convert('RGB'), lambda v: min(255, int(v * f))).convert('RGBA')
    return particles(im, a.get('fx'), u, tt)

def art_at(t):
    """(art, progress, opacity) for the beat playing at t, or None. "art" may be one scene or a list of them."""
    tb, b, _ = beat_at(t); A = b.get('art')
    if not A: return None
    A = A if isinstance(A, list) else [A]
    i = state.index(beat_at(t)); t0 = tb - .25; t1 = (state[i + 1][0] - .25) if i + 1 < len(state) else total
    pa = state[i - 1][1].get('art') if i else None; pa = pa if isinstance(pa, list) else [pa] if pa else []
    for k, a in enumerate(A):
        s0 = t0 + (t1 - t0) * a.get('from', 0); s1 = t0 + (t1 - t0) * a.get('to', 1)
        if not (s0 <= t < s1): continue
        joined = (k and A[k - 1].get('to', 1) >= a.get('from', 0)) or (a.get('from', 0) == 0 and pa and pa[-1].get('to', 1) >= 1)
        op = 1 if joined else min(1, (t - s0) / .3)
        nxt = A[k + 1] if k + 1 < len(A) else None
        if a.get('to', 1) < 1 and not (nxt and nxt.get('from', 0) <= a.get('to', 1)): op = min(op, (s1 - t) / .3)
        return dict(a, _el=t - s0), (t - s0) / max(.1, s1 - s0), max(0, op)
    return None

if VIN:  # fine paper grain at screen resolution hides the softness of the zoomed relief picture
    from PIL import ImageChops
    _r = np.random.RandomState(5); _g = 243 + 12 * _r.rand(H, W) - 10 * np.asarray(Image.fromarray((_r.rand(H // 6, W // 6) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)) / 255
    GRAIN = Image.fromarray(np.clip(_g, 0, 255).astype(np.uint8)).convert('RGBA')
# ---------- little figures and props on the map (competitor style)
import actors as ACT
SPR = {}
def sprite(who, pose, mouth, ph, h, flip):
    key = (json.dumps(who, sort_keys=True), pose, mouth, round(ph * 8) % 8, h, flip)
    if key not in SPR: SPR[key] = ACT.draw(who, pose, mouth, round(ph * 8) / 8, h, flip)
    return SPR[key]
def _textbubble(txt):
    f = ImageFont.truetype(f'{BR}/fonts/{B["fonts"]["label_bold"]}', 40 if not WIDE else 34)
    d = ImageDraw.Draw(Image.new('RGBA', (1, 1))); x0, y0, x1, y1 = d.textbbox((0, 0), txt, font=f)
    im = Image.new('RGBA', (x1 - x0 + 4, y1 - y0 + 4)); ImageDraw.Draw(im).text((2 - x0, 2 - y0), txt, font=f, fill=(30, 24, 20)); return im
BUB = {}
def bubble_img(c, think):
    k = (c, think)
    if k not in BUB:
        ishex = all(ch in '0123456789abcdef-' for ch in c)
        BUB[k] = ACT.bubble(ACT.emoji(c, 92 if not WIDE else 78) if ishex else _textbubble(c), think)
    return BUB[k]
def pop(u):
    if u <= 0: return 0
    if u >= 1: return 1
    return 1.12 * math.sin(u * math.pi / 2) if u < .7 else 1.12 - .12 * (u - .7) / .3
def along(Q, u):
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; Lr = seg[-1] * u
    i = min(len(Q) - 2, max(0, int(np.searchsorted(seg, Lr) - 1)))
    f = (Lr - seg[i]) / max(1e-6, seg[i + 1] - seg[i]); return Q[i] + (Q[i + 1] - Q[i]) * f, Q[i + 1][0] - Q[i][0]
def draw_actors(im, b, since, P, t):
    """beat "actors": [{who|emoji, at:[lon,lat], path:[[lon,lat],..], t0, walk, size, pose, mouth, say, think, n, cols, gap, flip, hold}]"""
    items = []
    for ai, a in enumerate(b.get('actors', [])):
        if SAT and 'who' in a: continue
        pts = [a['at']] + a.get('path', []); Q = P(np.array(pts, float)); t0 = a.get('t0', .15); walk = a.get('walk', 2.6)
        if len(Q) > 1: u = ease((since - t0 - .35) / walk); pos, dx = along(Q, u); moving = 0 < (since - t0 - .35) < walk
        else: pos, dx, moving = Q[0], 0, False
        n = a.get('n', 1); cols = a.get('cols', min(n, 4)); gap = a.get('gap', 70 if not WIDE else 60)
        for i in range(n):
            r, c = divmod(i, cols); ox = (c - (cols - 1) / 2) * gap + (r % 2) * gap * .35; oy = -r * gap * .5
            items.append((pos[1] + oy, ai, i, a, pos[0] + ox, pos[1] + oy, dx, moving, t0 + .06 * i))
    for _, ai, i, a, x, y, dx, moving, t0 in sorted(items, key=lambda z: z[0]):
        sc = pop((since - t0) / .35)
        if sc <= 0: continue
        ph = (t * 1.4 + i * .37) % 1
        hop = 12 * abs(math.sin(math.pi * (t * 3.2 + i * .3))) if moving else 3 * math.sin(2 * math.pi * (t * .9 + i * .21))
        flip = (dx < 0) if moving or dx else bool(a.get('flip'))
        size = int(a.get('size', 150 if not WIDE else 120) * (1.25 if not WIDE else 1.3) * sc)
        if size < 8: continue
        if 'emoji' in a:
            sp = ACT.emoji(a['emoji'], size); hr = None
            if SAT and re.fullmatch(r'1f1[ef][0-9a-f]-1f1[ef][0-9a-f]', a['emoji']): sp = badge(sp, t)
            if flip and a.get('mirror', True): sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
        else:
            talk = a.get('say') and not a.get('think') and (since - t0) > .4 and int(t * 6 + i) % 2 == 0
            mouth = 'open' if talk else a.get('mouth', 'smile')
            sp, hr = sprite(a['who'], a.get('pose', 'idle'), mouth, ph, size, flip)
        px, py = int(x - sp.width / 2), int(y - sp.height - hop)
        im.alpha_composite(sp, (px, py))
        if a.get('hold') and hr:
            e = ACT.emoji(a['hold'], int(size * .42)); im.alpha_composite(e, (int(px + hr[0] - e.width / 2), int(py + hr[1] - e.height * .7)))
        bub = a.get('think') or a.get('say')
        if bub and i == 0 and since - t0 > .45:
            bi = bubble_img(bub, bool(a.get('think'))); k = pop((since - t0 - .45) / .3)
            if k > 0:
                bj = bi.resize((max(1, int(bi.width * k)), max(1, int(bi.height * k))))
                im.alpha_composite(bj, (int(x - bj.width / 2 + (30 if a.get('think') else 0)), int(py - bj.height + 6)))
def draw_arrow(ctx, P, ar, since):
    """Big hand-drawn style arrow: {"from":[lon,lat], "to":[lon,lat], "bend":0.25, "t0":0.3, "col":"white"}"""
    A, Bp = P(np.array([ar['from'], ar['to']], float)); u = ease((since - ar.get('t0', .3)) / ar.get('dur', .7))
    if u <= 0: return
    d = Bp - A; nrm = np.array([-d[1], d[0]]) * ar.get('bend', .25); Cp = (A + Bp) / 2 + nrm
    ts = np.linspace(0, u, 40)[:, None]; pts = (1 - ts) ** 2 * A + 2 * (1 - ts) * ts * Cp + ts ** 2 * Bp
    tg = pts[-1] - pts[-2]; tg = tg / max(1e-6, np.hypot(*tg)); nn = np.array([-tg[1], tg[0]])
    wdt = ar.get('width', 16 if not WIDE else 13); hl = wdt * 2.6; tip = pts[-1]; base = tip - tg * hl
    col = hexrgb(PAL.get(ar.get('col', 'white'), ar.get('col', '#FFFFFF')) if ar.get('col', 'white') in PAL else ar.get('col', '#FFFFFF'))
    for lw, c_ in ((wdt + 9, (.12, .09, .07)), (wdt, col)):
        ctx.move_to(*pts[0])
        for p_ in pts[1:-3]: ctx.line_to(*p_)
        ctx.line_to(*base); ctx.set_source_rgb(*c_); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
        o = (lw - wdt) * .5
        ctx.move_to(*(tip + tg * o)); ctx.line_to(*(base + nn * (hl * .62 + o))); ctx.line_to(*(base - nn * (hl * .62 + o))); ctx.close_path(); ctx.fill()
def b_fx(t): return beat_at(t)[1].get('mapfx')

COVER = J.get('cover') if J.get('cover') and os.path.exists(J.get('cover', '')) else None
COVER_T = J.get('cover_secs', .2)
if COVER: COVER = Image.open(COVER).convert('RGB').resize((W, H), Image.LANCZOS)
BT = None
def bigtitle(t, tu):
    """reference-video look: one giant white word block that flies in at an angle, then fades"""
    global BT
    if BT is None:
        txt = J.get('big', J['title']).split('|'); fs = 190; f = F('headline', fs)
        w = max(int(ImageDraw.Draw(Image.new('RGB', (1, 1))).textlength(x, font=f)) for x in txt)
        while w > W - 120 and fs > 80:
            fs -= 8; f = F('headline', fs); w = max(int(ImageDraw.Draw(Image.new('RGB', (1, 1))).textlength(x, font=f)) for x in txt)
        im0 = Image.new('RGBA', (W, 120 + int(fs * 1.15) * len(txt)), (0, 0, 0, 0)); d = ImageDraw.Draw(im0)
        for i, x in enumerate(txt):
            y = 60 + int(fs * 1.15) * i
            for o in range(18, 0, -2): d.text((W / 2 + o * .7, y + o), x, font=f, fill=(8, 18, 40, 255), anchor='mt')
            d.text((W / 2, y), x, font=f, fill=(255, 255, 255, 255), anchor='mt', stroke_width=2, stroke_fill=(8, 18, 40, 255))
        BT = im0
    u = ease(t / .5); k = 1.5 - .5 * u; a = u if t < tu else max(0, 1 - (t - tu) / .4)
    g = BT.resize((int(BT.width * k), int(BT.height * k))).rotate(-5 + 5 * (1 - u), expand=True, resample=Image.BICUBIC)
    g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); out.alpha_composite(g, (int(W / 2 - g.width / 2), int(330 - g.height / 2) if not WIDE else 90)); return out
def badge(sp, t):
    """round flag badge with a pulsing glow (reference video)"""
    n = min(sp.size); m = Image.new('L', sp.size, 0); ImageDraw.Draw(m).ellipse((n * .08, n * .08, n * .92, n * .92), fill=255)
    out = Image.new('RGBA', sp.size, (0, 0, 0, 0)); fl = sp.resize((int(n * 1.5), int(n * 1.5))); fl = fl.crop(((fl.width - n) // 2, (fl.height - n) // 2, (fl.width + n) // 2, (fl.height + n) // 2))
    out.paste(fl, (0, 0), m); d = ImageDraw.Draw(out); pu = .5 + .5 * math.sin(t * 5)
    d.ellipse((n * .08, n * .08, n * .92, n * .92), outline=(255, 255, 255, 255), width=max(3, int(n * .045)))
    gl = Image.new('RGBA', sp.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse((n * .02, n * .02, n * .98, n * .98), outline=(120, 200, 255, int(120 + 100 * pu)), width=max(4, int(n * .06)))
    return Image.alpha_composite(gl.filter(ImageFilter.GaussianBlur(n * .04)), out)
def frame(t):
    if COVER and t < COVER_T: return COVER
    ar = art_at(t)
    if ar and ar[2] >= 1:
        im = artimg(ar[0], ar[1], t)
    else:
        im = mapimg(t).convert('RGBA')
        if VIN: im = ImageChops.multiply(im, GRAIN)
        if b_fx(t): im = particles(im, b_fx(t), 0, t)
        if ar: im = Image.blend(im, artimg(ar[0], ar[1], t), ar[2])
    tb, b, hcol = beat_at(t); since = t - (tb - .25)
    tu = J.get('title_until', 3.0)  # the title plate shows only at the start, then fades
    if SAT and t < tu + .4:
        im.alpha_composite(bigtitle(t, tu))
    elif t < tu + .4:
        tp = TOP if t < tu else Image.eval(TOP, lambda v: v)
        if t >= tu: tp = TOP.copy(); tp.putalpha(Image.eval(TOP.getchannel('A'), lambda a, k=1 - (t - tu) / .4: int(a * k)))
        im.alpha_composite(tp)
    im.alpha_composite(WM)
    # year card
    if b.get('card') and since > .2 and t > J.get('title_until', 3.0) + .3:
        u = ease((since - .2) / .35); ti = timg(b['card'], FONT_VC, (52, 40, 30), 7, (244, 234, 208, 255)) if VIN else timg(b['card'], FONT_CARD, ACC, 10)
        if ti.width > W - 100: ti = ti.resize((W - 100, int(ti.height * (W - 100) / ti.width)))
        sc = .7 + .3 * u; tj = ti.resize((int(ti.width * sc), int(ti.height * sc))); tj.putalpha(Image.eval(tj.getchannel('A'), lambda a: int(a * u)))
        im.alpha_composite(tj, (int(W / 2 - tj.width / 2), int((240 if not WIDE else 70) + (ti.height - tj.height) / 2)))
    # caption
    for ch in CH:
        if ch[0][0] - .05 <= t < (ch[-1][1] + .25):
            parts = [(J.get('show', {}).get(w.strip(',.?!'), w).upper().strip(',.'), a <= t) for a, e, w in ch]
            # active word = the last one already spoken
            act = max([i for i, (_, on) in enumerate(parts) if on] or [0])
            xs = [timg(w, FONT_C, C['gold_bright'] if i == act else 'white', 7) for i, (w, _) in enumerate(parts)]
            sp = 22; tw = sum(x.width for x in xs) + sp * (len(xs) - 1); x = W / 2 - tw / 2; cy = B['safe']['short']['subtitle_center_y'] if not WIDE else H - 150
            if not WIDE and beat_at(t)[1].get('art'): cy = 1500  # over a photo: low, clear of the subject
            if tw > W - 140:  # two lines
                rows = [xs[:2], xs[2:]] if len(xs) == 3 else [xs[:1], xs[1:]]
            else: rows = [xs]
            for ri, row in enumerate(rows):
                tw = sum(x.width for x in row) + sp * (len(row) - 1); x = W / 2 - tw / 2; yy = cy - 55 * len(rows) + 110 * ri if not WIDE else cy - 45 * len(rows) + 90 * ri
                for xi in row: im.alpha_composite(xi, (int(x), int(yy - xi.height / 2 + 55))); x += xi.width + sp
            break
    return im.convert('RGB')

PREV = {}
def tilt(im, k):
    """perspective tilt: the top of the picture shows farther ground (a wider strip), the bottom is nearer (magnified)"""
    out = np.array([(0, 0), (W, 0), (W, H), (0, H)], float)
    src = np.array([(0, 0), (W, 0), (W * (1 - k), H), (W * k, H)], float)
    A = []; B = []
    for (x, y), (u, v) in zip(out, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B += [u, v]
    c = np.linalg.solve(np.array(A), np.array(B))
    Hf = np.linalg.inv(np.array([[c[0], c[1], c[2]], [c[3], c[4], c[5]], [c[6], c[7], 1]]))
    return im.transform((W, H), Image.PERSPECTIVE, tuple(c), Image.BICUBIC), Hf
def beat_prev(t):
    """Colours of the beat before the current one."""
    cur = beat_at(t); i = state.index(cur)
    return state[i - 1][2] if i else {}

if TEST:
    ims = [frame(float(x)) for x in TEST.split(',')]
    tw_, th_ = (W // 3, H // 3); sh = Image.new('RGB', (tw_ * len(ims), th_))
    for i, m in enumerate(ims): sh.paste(m.resize((tw_, th_)), (tw_ * i, 0))
    sh.save(f'{OUT}/{NAME}_test.jpg', quality=88); ims[0].save(f'{OUT}/{NAME}_still.jpg', quality=92); print('test', total); sys.exit()

# ---------- sound
import score
if SEG:
    i_, n_ = map(int, SEG.split('/')); N = int(round(total * FPS)); a_, b_ = N * i_ // n_, N * (i_ + 1) // n_
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', f'{OUT}/seg{i_:02d}.mp4'], stdin=subprocess.PIPE)
    for i in range(a_, b_):
        im = frame(i / FPS); p.stdin.write(im.tobytes())
        if i in (a_, (a_ + b_) // 2): im.resize((W // 3, H // 3)).save(f'{OUT}/seg{i_:02d}_{i}.jpg', quality=85)
        if (i - a_) % 300 == 0: print('frame', i, a_, b_, flush=True)
    p.stdin.close(); p.wait(); print('READY seg', i_); sys.exit()
ev = []
for k, (tc, c) in enumerate(cams[1:], 1): ev.append([max(0, tc - .1), 'whoosh', .7])
for b in beats:
    bt = T[b['id']]
    for i, iso in enumerate(b.get('seq', [])):
        j = i + b.get('seq_from', 0)
        if j < len(bt['s']): ev.append([bt['s'][j][0], 'pop', .8])
    if b.get('card'): ev.append([bt['at'] + .2, 'thud', .9])
M = score.music([(0, J.get('mood', 'curious'))], total); E = score.effects(ev, total)
wavfile.write('tmp/music.wav', score.sr, M.astype(np.float32)); wavfile.write('tmp/fx.wav', score.sr, E.astype(np.float32))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'tmp/music.wav', '-i', 'tmp/voice.wav', '-i', 'tmp/fx.wav', '-filter_complex',
    '[1:a]aresample=48000,highpass=f=70,equalizer=f=3500:t=q:w=1:g=1.5,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000,aformat=channel_layouts=stereo,asplit[v][k];'
    '[0:a]volume=-4dB,aresample=48000[m];[m][k]sidechaincompress=threshold=0.03:ratio=3:attack=80:release=700[d];[2:a]volume=-6dB,aformat=channel_layouts=stereo[f];'
    '[v][d][f]amix=inputs=3:normalize=0:duration=longest,volume=1.6dB,alimiter=limit=0.84:level=false,aresample=48000[a]', '-map', '[a]', '-t', str(total), 'tmp/mix.wav'], check=True)
if PREP: subprocess.run(['cp', 'tmp/mix.wav', f'{OUT}/{NAME}_mix.wav']); print('READY prep', round(total, 1)); sys.exit()

# ---------- video
N = int(round(total * FPS))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'tmp/mix.wav',
                      '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{OUT}/{NAME}.mp4'], stdin=subprocess.PIPE)
checks = []; want = set(int(N * f) for f in (.04, .2, .35, .5, .65, .8, .95))
for i in range(N):
    im = frame(i / FPS); p.stdin.write(im.tobytes())
    if i in want: checks.append(im.resize((W // 3, H // 3)))
    if i % 150 == 0: print('frame', i, '/', N, flush=True)
p.stdin.close(); p.wait()
sh = Image.new('RGB', (W // 3 * len(checks), H // 3))
for i, m in enumerate(checks): sh.paste(m, (W // 3 * i, 0))
sh.save(f'{OUT}/{NAME}_check.jpg', quality=88); print('READY', NAME, round(total, 1), 's')
