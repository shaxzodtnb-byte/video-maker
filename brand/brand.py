"""Everything for Science brand system: one set of colours, fonts and layouts for every asset.

Usage from code:   import brand; brand.thumbnail('history', 'THE *LOST* CITY', 'bg.jpg', 'out.jpg')
Usage from a file: python brand/brand.py job.json   (see brand/README.md for the job format)
Words wrapped in *stars* are drawn in the category accent colour.
"""
import json, os, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'brand.json')))
C = {k: tuple(int(v[i:i + 2], 16) for i in (1, 3, 5)) for k, v in B['colors'].items()}


def font(role, size):
    return ImageFont.truetype(os.path.join(HERE, 'fonts', B['fonts'][role]), size)


def cat(c):
    k = B['categories'][c]
    return k['label'], C[k['accent']], C[k['second']]


# ---------- building blocks ----------

def cover(path, W, H, x=.5, y=.5):
    """Fill W x H with an image, cropped around (x, y)."""
    im = Image.open(path).convert('RGB')
    s = max(W / im.width, H / im.height)
    im = im.resize((math.ceil(im.width * s), math.ceil(im.height * s)), Image.LANCZOS)
    l, t = int((im.width - W) * x), int((im.height - H) * y)
    return im.crop((l, t, l + W, t + H))


def grade(im, amount=.18):
    """Pull every image toward the brand navy so all assets share one look."""
    navy = Image.new('RGB', im.size, C['navy'])
    return Image.blend(im, navy, amount)


def shade(im, side='left', reach=.65, strength=.92):
    """Navy gradient from one side (left/top/bottom) so text always sits on dark ground."""
    W, H = im.size
    m = Image.new('L', (W, H))
    d = ImageDraw.Draw(m)
    n = int((W if side == 'left' else H) * reach)
    for i in range(n):
        a = int(255 * strength * (1 - i / n) ** 1.6)
        if side == 'left': d.line([(i, 0), (i, H)], fill=a)
        elif side == 'top': d.line([(0, i), (W, i)], fill=a)
        else: d.line([(0, H - 1 - i), (W, H - 1 - i)], fill=a)
    im.paste(Image.new('RGB', (W, H), C['navy']), (0, 0), m)
    return im


def words(text):
    """'THE *LOST* CITY' -> [('THE', False), ('LOST', True), ('CITY', False)]"""
    out, on = [], False
    for w in text.split():
        start = w.startswith('*'); end = w.endswith('*') and len(w.strip('*')) > 0
        hi = on or start
        out.append((w.strip('*'), hi))
        on = (on or start) and not end
    return out


def wrap(ws, f, maxw, d):
    lines, cur = [], []
    for w in ws:
        test = ' '.join(x for x, _ in cur + [w])
        if cur and d.textlength(test, font=f) > maxw:
            lines.append(cur); cur = [w]
        else:
            cur.append(w)
    if cur: lines.append(cur)
    return lines


def headline(d, text, x, y, maxw, size, accent, role='headline', min_size=40, max_lines=3,
             lead=1.02, align='left', stroke=0, fill=None):
    """Draw a headline that fits maxw in at most max_lines, shrinking if needed. Returns the bottom y."""
    fill = fill or C['white']
    while True:
        f = font(role, size)
        lines = wrap(words(text), f, maxw, d)
        if len(lines) <= max_lines or size <= min_size: break
        size -= 4
    sp = d.textlength(' ', font=f)
    for ln in lines:
        lw = sum(d.textlength(w, font=f) for w, _ in ln) + sp * (len(ln) - 1)
        cx = x if align == 'left' else x - lw / 2
        for w, hi in ln:
            d.text((cx, y), w, font=f, fill=accent if hi else fill, stroke_width=stroke, stroke_fill=C['navy'])
            cx += d.textlength(w, font=f) + sp
        last = y + f.getbbox('HXgy')[3]
        y += int(size * lead)
    return last


def label(d, text, x, y, accent, size=30, track=4, bar=True, color=None):
    """Category label: short accent bar + spaced uppercase Inter Bold."""
    f = font('label_bold', size)
    if bar:
        d.rectangle((x, y + size * .18, x + 6, y + size * 1.02), fill=accent)
        x += 22
    for ch in text:
        d.text((x, y), ch, font=f, fill=color or C['white'])
        x += d.textlength(ch, font=f) + track
    return x


def symbol(size, color=None, ring=None, mono=False):
    """Simplified brand mark for small sizes: a globe ring crossed by an orbit with one bright point.
    The full 3D logo stays the avatar; this is for watermarks and tiny placements."""
    S = size * 4
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    g = (255, 255, 255, 255) if mono else (C['gold'] + (255,))
    b = (255, 255, 255, 255) if mono else (C['blue'] + (255,))
    w = S // 14
    d.ellipse((S * .18, S * .18, S * .82, S * .82), outline=g, width=w)                  # globe
    d.ellipse((S * .37, S * .18, S * .63, S * .82), outline=g, width=w // 2)            # meridian
    d.line((S * .18, S * .5, S * .82, S * .5), fill=g, width=w // 2)                     # equator
    o = Image.new('RGBA', (S, S), (0, 0, 0, 0)); od = ImageDraw.Draw(o)
    od.ellipse((S * .02, S * .36, S * .98, S * .64), outline=b, width=w // 2)            # orbit
    o = o.rotate(-24, resample=Image.BICUBIC)
    im = Image.alpha_composite(im, o)
    d = ImageDraw.Draw(im)
    px, py = S * .86, S * .26
    d.ellipse((px - w, py - w, px + w, py + w), fill=b)                                   # the point of discovery
    return im.resize((size, size), Image.LANCZOS)


def wordmark(d, x, y, size, color=None, accent=None):
    """EVERYTHING FOR SCIENCE in one line, FOR in the accent."""
    f = font('label_bold', size)
    for i, w in enumerate(['EVERYTHING', 'FOR', 'SCIENCE']):
        d.text((x, y), w, font=f, fill=(accent or C['gold']) if i == 1 else (color or C['white']))
        x += d.textlength(w + ' ', font=f) + size * .25
    return x


# ---------- templates ----------

def thumbnail(category, text, image, out, x=.5, y=.5, side='left'):
    """1280x720. One subject on the right, 2-5 words on the left, one word in the accent.
    No logo, no category words: the thumbnail sells one idea. Brand signature = accent bar under the words."""
    W, H = B['sizes']['thumbnail']; m = B['safe']['thumbnail']['margin']
    _, acc, sec = cat(category)
    im = shade(grade(cover(image, W, H, x, y), .12), 'left', .78, .97)
    d = ImageDraw.Draw(im)
    tmp = Image.new('RGB', (10, 10)); td = ImageDraw.Draw(tmp)
    f = font('headline', 118); n = len(wrap(words(text), f, 640, td))
    top = (H - n * 120) // 2 - 10
    bottom = headline(d, text.upper(), m, top, 640, 118, acc, min_size=84, max_lines=3, lead=1.0, stroke=0)
    d.rectangle((m, bottom + 22, m + 120, bottom + 34), fill=acc)
    im.save(out, quality=93)
    return out


def short_cover(category, text, image, out, x=.5, y=.5, subtitle=None):
    """1080x1920 first frame / overlay design for Shorts. Label top-left, wordmark top-right, headline under them,
    subtitles centred at y=1260 (clear of the like/comment column and the title at the bottom)."""
    W, H = B['sizes']['short']; s = B['safe']['short']
    lab, acc, sec = cat(category)
    im = grade(cover(image, W, H, x, y), .12)
    im = shade(im, 'top', .42, .95); im = shade(im, 'bottom', .38, .9)
    d = ImageDraw.Draw(im)
    label(d, lab, s['left'], s['top'] + 20, acc, size=30, track=5)
    mk = symbol(54); im.paste(mk, (W - s['left'] - 54, s['top'] + 8), mk)
    headline(d, text.upper(), s['left'], s['top'] + 110, W - s['left'] - s['left'], 104, acc, min_size=70, max_lines=3, lead=1.02)
    if subtitle:
        subtitle_frame(d, subtitle, W, s['subtitle_center_y'], acc)
    im.save(out, quality=93)
    return out


def subtitle_frame(d, text, W, cy, acc, size=76):
    """Burned-in subtitle look for Shorts: 1-3 words, Montserrat ExtraBold, white with navy outline,
    the spoken word in the accent. ass_style() gives the same look to ffmpeg."""
    headline(d, text, W // 2, cy - size // 2, W - 300, size, acc, max_lines=2, align='center', stroke=7)


def ass_style(category, short=True):
    """ASS [V4+ Styles] line for ffmpeg subtitles in the brand look."""
    _, acc, _ = cat(category)
    bgr = lambda c: '&H00%02X%02X%02X' % (c[2], c[1], c[0])
    if short:
        return (f"Style: Brand,Montserrat ExtraBold,76,{bgr(C['white'])},{bgr(acc)},{bgr(C['navy'])},&H64000000,"
                "-1,0,0,0,100,100,0,0,1,6,0,5,150,150,0,1  ; PlayResX 1080, PlayResY 1920, \\pos(540,1260)")
    return (f"Style: Brand,Inter Medium,46,{bgr(C['white'])},{bgr(acc)},{bgr(C['navy'])},&H96000000,"
            "0,0,0,0,100,100,0,0,3,0,0,2,200,200,70,1  ; PlayResX 1920, PlayResY 1080, box behind text")


def chapter_card(category, number, title, out, years=None, image=None):
    """1920x1080 chapter title for long videos: CHAPTER 2 in the accent, title in white, years in gray."""
    W, H = B['sizes']['long']; m = B['safe']['long']['margin']
    lab, acc, sec = cat(category)
    if image:
        im = cover(image, W, H).filter(ImageFilter.GaussianBlur(6)); im = grade(im, .55)
        im = shade(im, 'left', .8, .95)
    else:
        im = Image.new('RGB', (W, H), C['navy'])
    d = ImageDraw.Draw(im)
    label(d, f'CHAPTER {number}', m + 40, 380, acc, size=34, track=8)
    b = headline(d, title.upper(), m + 40, 440, 1200, 120, acc, max_lines=2, lead=1.0)
    if years: d.text((m + 40, b + 30), years, font=font('body', 44), fill=C['gray'])
    im.save(out, quality=93)
    return out


def lower_third(category, name, role, out):
    """Transparent 1920x1080 PNG to lay over footage: who or what is on screen."""
    W, H = B['sizes']['long']; m = B['safe']['long']['margin']
    _, acc, _ = cat(category)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fn, fr = font('heading', 54), font('body', 34)
    w = max(d.textlength(name, font=fn), d.textlength(role, font=fr)) + 80
    x, y = m, H - m - 150
    d.rectangle((x, y, x + w, y + 150), fill=C['navy'] + (225,))
    d.rectangle((x, y, x + 8, y + 150), fill=acc + (255,))
    d.text((x + 40, y + 22), name, font=fn, fill=C['white'])
    d.text((x + 40, y + 92), role, font=fr, fill=C['gray'])
    im.save(out)
    return out


def title_card(category, title, out, image=None):
    """1920x1080 title shown after the cold open (never before the hook), on screen for about 2 seconds."""
    W, H = B['sizes']['long']
    lab, acc, _ = cat(category)
    im = grade(cover(image, W, H), .5) if image else Image.new('RGB', (W, H), C['navy'])
    im = shade(im, 'bottom', .9, .9); d = ImageDraw.Draw(im)
    tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    lw = label(tmp, lab, 0, 0, acc, size=32, track=8, bar=False)
    label(d, lab, (W - lw) // 2, 400, acc, size=32, track=8, bar=False, color=acc)
    headline(d, title.upper(), W // 2, 460, 1500, 132, acc, max_lines=2, align='center')
    im.save(out, quality=93)
    return out


def end_card(category, out, next_title='WATCH NEXT'):
    """1920x1080 last 20 seconds. Two empty 16:9 slots and a circle where YouTube's end-screen elements go."""
    W, H = B['sizes']['long']
    _, acc, _ = cat(category)
    im = Image.new('RGB', (W, H), C['navy']); d = ImageDraw.Draw(im)
    for i in range(H):
        d.line([(0, i), (W, i)], fill=tuple(int(C['navy'][k] + (C['midnight'][k] - C['navy'][k]) * i / H) for k in range(3)))
    f = font('headline', 72); tw = d.textlength(next_title, font=f)
    d.text(((W - tw) / 2, 150), next_title, font=f, fill=C['white'])
    for bx in (180, 1000):          # YouTube end screen: video element 740x416 each
        d.rounded_rectangle((bx, 330, bx + 740, 746), 18, outline=acc, width=4)
    d.ellipse((W / 2 - 90, 800, W / 2 + 90, 980), outline=C['gray'], width=3)   # subscribe element
    mk = symbol(110); im.paste(mk, (int(W / 2 - 55), 835), mk)
    wordmark(d, 180, 990, 30, accent=acc)
    im.save(out, quality=93)
    return out


def playlist_cover(category, series, out, image=None, count=None):
    """1280x720 playlist / series cover: category word, series name, optional episode count."""
    W, H = B['sizes']['playlist']; m = 64
    lab, acc, sec = cat(category)
    im = grade(cover(image, W, H), .35) if image else Image.new('RGB', (W, H), C['midnight'])
    im = shade(im, 'left', .85, .95); d = ImageDraw.Draw(im)
    label(d, lab, m, 200, acc, size=30, track=6)
    b = headline(d, series.upper(), m, 260, 760, 96, acc, max_lines=3, lead=1.0)
    if count: d.text((m, b + 24), count, font=font('label', 32), fill=C['gray'])
    wordmark(d, m, H - 80, 24, accent=acc)
    im.save(out, quality=93)
    return out


def watermark(out, size=300, mono=True):
    """Transparent PNG watermark for videos (YouTube 'branding watermark' wants 150x150 or more)."""
    symbol(size, mono=mono).save(out)
    return out


def banner(out):
    """2560x1440 channel art. Everything that matters sits in the 1546x423 area all devices show."""
    W, H = B['sizes']['banner']; x0, y0, x1, y1 = B['safe']['banner']['all_devices']
    im = Image.new('RGB', (W, H), C['navy']); d = ImageDraw.Draw(im)
    for i in range(W):
        t = i / W; d.line([(i, 0), (i, H)], fill=tuple(int(C['navy'][k] * (1 - t) + C['midnight'][k] * t) for k in range(3)))
    for k, (cx, col) in enumerate([(x0 + 40, C['gold']), (x1 - 40, C['blue'])]):
        for r in range(0, 900, 60):
            d.ellipse((cx - r, H / 2 - r, cx + r, H / 2 + r), outline=tuple(int(col[j] * .18 + C['navy'][j] * .82) for j in range(3)), width=2)
    f = font('headline', 104)
    tw = d.textlength('EVERYTHING FOR SCIENCE', font=f)
    gx = int((W - (tw + 230)) // 2); tx = gx + 230
    mk = symbol(190); im.paste(mk, (gx, (y0 + y1) // 2 - 95), mk)
    d.text((tx, y0 + 95), 'EVERYTHING', font=f, fill=C['white'])
    xw = tx + d.textlength('EVERYTHING ', font=f)
    d.text((xw, y0 + 95), 'FOR', font=f, fill=C['gold_bright'])
    d.text((xw + d.textlength('FOR ', font=f), y0 + 95), 'SCIENCE', font=f, fill=C['white'])
    d.text((tx + 4, y0 + 235), B['tagline'], font=font('body', 44), fill=C['gray'])
    im.save(out, quality=93)
    return out


if __name__ == '__main__':
    # job file: {"jobs":[{"make":"thumbnail","category":"history","text":"THE *LOST* CITY","image":"bg.jpg","out":"out/a.jpg"}, ...]}
    J = json.load(open(sys.argv[1]))
    for j in J['jobs']:
        fn = globals()[j.pop('make')]
        print('READY', fn(**j))
