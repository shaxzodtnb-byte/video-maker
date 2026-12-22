"""Chibi 'toy figure' characters and emoji props that stand and move on the map (competitor style: little pawn-shaped
people with big heads, hats and props). Pure cairo vector drawing, so every figure is consistent and crisp.

look: a preset name (LOOKS) or a dict {coat, trim, front, skin, hair, hat, hat_col, beard, belt, cross, badge}.
pose: idle | wave | point | hold | cheer | sad.  mouth: smile | open | sad | o.
"""
import math, os, io, urllib.request
import cairo
import numpy as np
from PIL import Image

def hx(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
def shade(c, f): return tuple(max(0, min(1, v * f)) for v in c)
INK = (0.13, 0.10, 0.09)

LOOKS = {
    'napoleon': dict(coat='#26365A', front='#F2EEE4', trim='#D9A93A', hat='bicorne', hat_col='#1B1B1F', hair='#5A3B22', belt=None, cockade=True),
    'fr_soldier': dict(coat='#2B3F78', front='#F2EEE4', trim='#C8362E', hat='shako', hat_col='#1B1B1F', hair='#6B4426', plume='#C8362E'),
    'ru_soldier': dict(coat='#2F5135', front='#2F5135', trim='#C8362E', hat='shako', hat_col='#1F2420', hair='#7A5230', cross='#EDE6D6'),
    'ru_general': dict(coat='#2F5135', front='#2F5135', trim='#D9A93A', hat='bicorne', hat_col='#1F2420', hair='#BDBDBD', beard=None, cross='#EDE6D6'),
    'cossack': dict(coat='#3B3F6B', front='#3B3F6B', trim='#C8362E', hat='papakha', hat_col='#2A2522', hair='#3A2A1C', beard='#3A2A1C'),
    'merchant': dict(coat='#9E2B25', front='#B5832B', trim='#D9A93A', hat='berretta', hat_col='#7A1F1B', hair='#4A3020', beard='#4A3020'),
    'merchant2': dict(coat='#2E5E73', front='#D9C7A0', trim='#D9A93A', hat='turban', hat_col='#EDE6D6', hair='#2A1E16', beard='#2A1E16'),
    'doge': dict(coat='#C9A13B', front='#F2E7C9', trim='#9E2B25', hat='doge', hat_col='#C9A13B', hair='#D8D8D8', beard='#D8D8D8'),
    'sailor': dict(coat='#F2EEE4', front='#2B3F78', trim='#2B3F78', hat='cap', hat_col='#2B3F78', hair='#6B4426', stripes=True),
    'worker': dict(coat='#2F5D9E', front='#2F5D9E', trim='#F2C230', hat='hardhat', hat_col='#F2C230', hair='#6B4426', belt='#5A3B22'),
    'engineer': dict(coat='#5C6B7A', front='#F2EEE4', trim='#F2C230', hat='hardhat', hat_col='#F2F2F2', hair='#3A2A1C'),
    'farmer': dict(coat='#7A5A3A', front='#C9B38A', trim='#5A3B22', hat='straw', hat_col='#D8B66D', hair='#8A5A30'),
    'swiss': dict(coat='#5E6B4A', front='#5E6B4A', trim='#C8362E', hat='helmet', hat_col='#6E7A5A', hair='#6B4426', badge='swiss'),
    'citizen': dict(coat='#8E5A9E', front='#EDE6D6', trim='#D9A93A', hat='hair', hat_col='#5A3B22', hair='#5A3B22'),
    'citizen2': dict(coat='#3F8F7A', front='#EDE6D6', trim='#D9A93A', hat='bun', hat_col='#B07A3A', hair='#B07A3A'),
    'king': dict(coat='#6B2A7A', front='#F2EEE4', trim='#D9A93A', hat='crown', hat_col='#E8B931', hair='#6B4426', beard='#6B4426'),
    'monk': dict(coat='#6B4A2E', front='#6B4A2E', trim='#3A2A1C', hat='hood', hat_col='#5E4128', hair='#3A2A1C'),
    'captain': dict(coat='#F2F2F2', front='#F2F2F2', trim='#D9A93A', hat='cap', hat_col='#1F2F5C', hair='#8A8A8A', beard='#BDBDBD'),
    'scientist': dict(coat='#F2F2F2', front='#5C8AC9', trim='#5C8AC9', hat='hair', hat_col='#3A2A1C', hair='#3A2A1C'),
    'tourist': dict(coat='#E76F51', front='#F4A261', trim='#2A9D8F', hat='hair', hat_col='#D9A15A', hair='#D9A15A'),
    'girl': dict(coat='#E56B9F', front='#F7D6E0', trim='#F2C230', hat='bun', hat_col='#D9A15A', hair='#D9A15A'),
    'doctor': dict(coat='#1F1F24', front='#1F1F24', trim='#D9D2C0', hat='tophat', hat_col='#1F1F24', hair='#3A2A1C'),
}

def _rr(ctx, x, y, w, h, r):
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); ctx.close_path()

def _fill_ink(ctx, col, lw=4.0, grad=None):
    if grad: ctx.set_source(grad)
    else: ctx.set_source_rgb(*col)
    ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()

def _lgrad(x0, y0, x1, y1, col, a=1.18, b=.78):
    g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgb(0, *shade(col, a)); g.add_color_stop_rgb(1, *shade(col, b)); return g

def _arm(ctx, sx, sy, ang, col, hand, L=58):
    """Arm from shoulder (sx,sy) at angle ang (radians, 0 = right, pi/2 = down)."""
    ex, ey = sx + L * math.cos(ang), sy + L * math.sin(ang)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.set_source_rgb(*INK); ctx.set_line_width(27); ctx.stroke()
    ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.set_source_rgb(*col); ctx.set_line_width(20); ctx.stroke()
    ctx.arc(ex, ey, 11, 0, 2 * math.pi); _fill_ink(ctx, hand, 3.5)
    return ex, ey

def _hat(ctx, L, hy, R):
    """Hat on a head centred at (100, hy) with radius R."""
    h = L.get('hat', 'hair'); c = hx(L.get('hat_col', '#333333')); tr = hx(L.get('trim', '#D9A93A'))
    top = hy - R
    if h == 'bicorne':
        ctx.move_to(100 - 92, top + 30); ctx.curve_to(100 - 70, top - 40, 100 + 70, top - 40, 100 + 92, top + 30)
        ctx.curve_to(100 + 40, top + 6, 100 - 40, top + 6, 100 - 92, top + 30); ctx.close_path()
        _fill_ink(ctx, c, 4, _lgrad(0, top - 40, 0, top + 30, c, 1.6, .9))
        ctx.move_to(100 - 86, top + 27); ctx.curve_to(100 - 40, top + 4, 100 + 40, top + 4, 100 + 86, top + 27)
        ctx.set_source_rgb(*hx('#D9A93A')); ctx.set_line_width(4); ctx.stroke()
        if L.get('cockade'):
            for r_, col in ((15, '#2B3F9E'), (10, '#F2F2F2'), (5, '#C8362E')):
                ctx.arc(100 + 34, top + 2, r_, 0, 2 * math.pi); ctx.set_source_rgb(*hx(col)); ctx.fill()
    elif h in ('shako', 'papakha'):
        tall = 78 if h == 'shako' else 52
        ctx.move_to(100 - 50, top + 26); ctx.line_to(100 - 44, top - tall); ctx.curve_to(100 - 20, top - tall - 10, 100 + 20, top - tall - 10, 100 + 44, top - tall)
        ctx.line_to(100 + 50, top + 26); ctx.close_path(); _fill_ink(ctx, c, 4, _lgrad(60, 0, 140, 0, c, 1.9, .9))
        if h == 'shako':
            _rr(ctx, 100 - 52, top + 14, 104, 14, 6); _fill_ink(ctx, hx('#1B1B1F'), 3)
            ctx.arc(100, top - tall + 24, 11, 0, 2 * math.pi); _fill_ink(ctx, hx('#D9A93A'), 3)
            if L.get('plume'):
                ctx.move_to(100 + 30, top - tall + 6); ctx.curve_to(100 + 40, top - tall - 40, 100 + 52, top - tall - 30, 100 + 46, top - tall + 6)
                ctx.close_path(); _fill_ink(ctx, hx(L['plume']), 3)
    elif h == 'crown':
        ctx.move_to(100 - 48, top + 18); ctx.line_to(100 - 52, top - 34); ctx.line_to(100 - 26, top - 10); ctx.line_to(100, top - 44)
        ctx.line_to(100 + 26, top - 10); ctx.line_to(100 + 52, top - 34); ctx.line_to(100 + 48, top + 18); ctx.close_path()
        _fill_ink(ctx, c, 4, _lgrad(0, top - 44, 0, top + 18, c, 1.3, .8))
        for x_, y_ in ((100 - 52, top - 34), (100, top - 44), (100 + 52, top - 34)):
            ctx.arc(x_, y_, 7, 0, 2 * math.pi); _fill_ink(ctx, hx('#C8362E'), 2.5)
    elif h == 'tophat':
        _rr(ctx, 100 - 42, top - 70, 84, 92, 8); _fill_ink(ctx, c, 4, _lgrad(58, 0, 142, 0, c, 2.2, .9))
        _rr(ctx, 100 - 66, top + 12, 132, 16, 8); _fill_ink(ctx, c, 4)
    elif h == 'hardhat' or h == 'helmet':
        ctx.arc(100, top + 30, 66, math.pi, 2 * math.pi); ctx.close_path(); _fill_ink(ctx, c, 4, _lgrad(40, top - 36, 160, top + 30, c, 1.35, .82))
        _rr(ctx, 100 - (80 if h == 'hardhat' else 70), top + 22, 160 if h == 'hardhat' else 140, 15, 7); _fill_ink(ctx, shade(c, .9), 3.5)
        if h == 'hardhat': ctx.move_to(100, top - 34); ctx.line_to(100, top + 22); ctx.set_source_rgba(*INK, .5); ctx.set_line_width(4); ctx.stroke()
    elif h == 'cap':
        ctx.arc(100, top + 26, 58, math.pi, 2 * math.pi); ctx.close_path(); _fill_ink(ctx, c, 4, _lgrad(40, top - 30, 160, top + 26, c, 1.35, .85))
        ctx.move_to(100 + 10, top + 24); ctx.curve_to(100 + 60, top + 18, 100 + 88, top + 30, 100 + 84, top + 36); ctx.line_to(100 + 10, top + 34); ctx.close_path(); _fill_ink(ctx, shade(c, .8), 3.5)
    elif h == 'straw':
        ctx.save(); ctx.translate(100, top + 26); ctx.scale(1, .28); ctx.arc(0, 0, 96, 0, 2 * math.pi); ctx.restore(); _fill_ink(ctx, c, 4)
        ctx.arc(100, top + 24, 48, math.pi, 2 * math.pi); ctx.close_path(); _fill_ink(ctx, c, 4, _lgrad(52, top - 24, 148, top + 24, c, 1.25, .85))
        _rr(ctx, 100 - 48, top + 10, 96, 10, 4); ctx.set_source_rgb(*hx('#9E2B25')); ctx.fill()
    elif h == 'berretta':
        ctx.move_to(100 - 64, top + 24); ctx.curve_to(100 - 80, top - 40, 100 + 70, top - 56, 100 + 66, top + 24); ctx.close_path()
        _fill_ink(ctx, c, 4, _lgrad(30, top - 50, 170, top + 24, c, 1.4, .8))
    elif h == 'turban':
        ctx.save(); ctx.translate(100, top + 6); ctx.scale(1, .72); ctx.arc(0, 0, 66, 0, 2 * math.pi); ctx.restore()
        _fill_ink(ctx, c, 4, _lgrad(30, top - 40, 170, top + 40, c, 1.15, .8))
        for k in range(3):
            ctx.move_to(100 - 58, top + 2 + 12 * k); ctx.curve_to(100 - 10, top - 26 + 12 * k, 100 + 30, top - 10 + 12 * k, 100 + 60, top - 6 + 12 * k)
            ctx.set_source_rgba(*INK, .35); ctx.set_line_width(3); ctx.stroke()
        ctx.arc(100, top - 6, 9, 0, 2 * math.pi); _fill_ink(ctx, hx('#C8362E'), 3)
    elif h == 'doge':  # Venetian 'corno ducale'
        ctx.move_to(100 - 56, top + 26); ctx.curve_to(100 - 60, top - 30, 100 + 10, top - 40, 100 + 30, top - 70)
        ctx.curve_to(100 + 52, top - 30, 100 + 62, top - 10, 100 + 58, top + 26); ctx.close_path()
        _fill_ink(ctx, c, 4, _lgrad(40, top - 70, 160, top + 26, c, 1.35, .8))
        _rr(ctx, 100 - 60, top + 14, 120, 16, 7); _fill_ink(ctx, hx('#F2E7C9'), 3)
    elif h == 'hood':
        ctx.arc(100, hy, R + 12, math.pi * .95, math.pi * 2.05); ctx.close_path(); _fill_ink(ctx, c, 4, _lgrad(30, top, 170, hy, c, 1.25, .85))
    elif h == 'bun':
        ctx.arc(100, top - 12, 26, 0, 2 * math.pi); _fill_ink(ctx, c, 4)
        ctx.arc(100, hy - 6, R + 2, math.pi * 1.02, math.pi * 1.98); ctx.close_path(); _fill_ink(ctx, c, 4)
    else:  # plain hair
        ctx.arc(100, hy - 4, R + 3, math.pi * 1.0, math.pi * 2.0); ctx.close_path(); _fill_ink(ctx, hx(L.get('hair', '#5A3B22')), 4)

def draw(look, pose='idle', mouth='smile', ph=0.0, h=200, flip=False):
    """One figure as an RGBA PIL image, `h` pixels tall (feet at the bottom centre)."""
    L = dict(LOOKS.get(look, {})) if isinstance(look, str) else dict(LOOKS.get(look.get('base', ''), {}), **look)
    S = 300; OY = 90; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 220, S + OY); ctx = cairo.Context(s); ctx.translate(10, OY)  # room above for tall hats
    coat = hx(L.get('coat', '#2B3F78')); front = hx(L.get('front', '#F2EEE4')); tr = hx(L.get('trim', '#D9A93A'))
    skin = hx(L.get('skin', '#F3C9A2')); hand = skin
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    # ground shadow
    ctx.save(); ctx.translate(100, 288); ctx.scale(1, .22); ctx.arc(0, 0, 70, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(0, 0, 0, .28); ctx.fill()
    by = 182  # shoulder line
    # arms behind/at sides decided by pose
    sw = math.sin(ph * 2 * math.pi)
    angL = {'idle': math.radians(105), 'wave': math.radians(105), 'point': math.radians(108), 'hold': math.radians(60), 'cheer': math.radians(-120 + 8 * sw), 'sad': math.radians(98)}[pose]
    angR = {'idle': math.radians(75), 'wave': math.radians(-60 + 22 * sw), 'point': math.radians(-8), 'hold': math.radians(120), 'cheer': math.radians(-60 - 8 * sw), 'sad': math.radians(82)}[pose]
    # body (pawn): wide base, narrower shoulders
    ctx.move_to(100 - 52, by); ctx.curve_to(100 - 58, by + 40, 100 - 74, by + 80, 100 - 70, 282)
    ctx.curve_to(100 - 40, 292, 100 + 40, 292, 100 + 70, 282); ctx.curve_to(100 + 74, by + 80, 100 + 58, by + 40, 100 + 52, by)
    ctx.curve_to(100 + 30, by - 14, 100 - 30, by - 14, 100 - 52, by); ctx.close_path()
    _fill_ink(ctx, coat, 4.5, _lgrad(28, 0, 172, 0, coat, 1.3, .72))
    if L.get('stripes'):
        ctx.save(); ctx.move_to(100 - 52, by); ctx.curve_to(100 - 58, by + 40, 100 - 74, by + 80, 100 - 70, 282)
        ctx.curve_to(100 - 40, 292, 100 + 40, 292, 100 + 70, 282); ctx.curve_to(100 + 74, by + 80, 100 + 58, by + 40, 100 + 52, by); ctx.close_path(); ctx.clip()
        for k in range(6): ctx.rectangle(0, by + 10 + 18 * k, 200, 8); ctx.set_source_rgb(*front); ctx.fill()
        ctx.restore()
    elif front != coat:  # white front / plastron
        ctx.move_to(100 - 24, by - 6); ctx.line_to(100 + 24, by - 6); ctx.curve_to(100 + 30, by + 40, 100 + 34, 250, 100 + 30, 286)
        ctx.curve_to(100 + 10, 290, 100 - 10, 290, 100 - 30, 286); ctx.curve_to(100 - 34, 250, 100 - 30, by + 40, 100 - 24, by - 6); ctx.close_path()
        _fill_ink(ctx, front, 3, _lgrad(70, 0, 130, 0, front, 1.05, .88))
    if L.get('cross'):  # cross belts
        for a_, b_ in ((-46, 46), (46, -46)):
            ctx.move_to(100 + a_, by + 4); ctx.line_to(100 + b_ * .9, 270); ctx.set_source_rgb(*INK); ctx.set_line_width(15); ctx.stroke()
            ctx.move_to(100 + a_, by + 4); ctx.line_to(100 + b_ * .9, 270); ctx.set_source_rgb(*hx(L['cross'])); ctx.set_line_width(10); ctx.stroke()
    if L.get('belt'):
        _rr(ctx, 100 - 64, 238, 128, 14, 4); _fill_ink(ctx, hx(L['belt']), 3)
    for k in range(3):  # buttons
        ctx.arc(100, by + 26 + 24 * k, 4.5, 0, 2 * math.pi); ctx.set_source_rgb(*tr); ctx.fill()
    # collar / epaulettes
    for sx in (-1, 1):
        ctx.save(); ctx.translate(100 + sx * 50, by + 4); ctx.scale(1, .45); ctx.arc(0, 0, 18, 0, 2 * math.pi); ctx.restore(); _fill_ink(ctx, tr, 3)
    if L.get('badge') == 'swiss':
        _rr(ctx, 100 - 66, by + 26, 28, 28, 4); _fill_ink(ctx, hx('#D52B1E'), 2.5)
        ctx.rectangle(100 - 56, by + 31, 8, 18); ctx.rectangle(100 - 61, by + 36, 18, 8); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    # arms
    hands = {}
    hands['L'] = _arm(ctx, 100 - 46, by + 14, angL, shade(coat, .95), hand)
    hands['R'] = _arm(ctx, 100 + 46, by + 14, angR, shade(coat, 1.05), hand)
    # head
    R = 64; hy = 112
    hg = cairo.RadialGradient(100 - 20, hy - 24, 8, 100, hy, R + 6); hg.add_color_stop_rgb(0, *shade(skin, 1.08)); hg.add_color_stop_rgb(1, *shade(skin, .86))
    ctx.arc(100, hy, R, 0, 2 * math.pi); _fill_ink(ctx, skin, 4.5, hg)
    # hair sides (under hats)
    hc = hx(L.get('hair', '#5A3B22'))
    if L.get('hat') not in ('hair', 'bun', 'hood'):
        for sx in (-1, 1):
            ctx.save(); ctx.translate(100 + sx * 54, hy - 16); ctx.scale(.55, 1); ctx.arc(0, 0, 22, 0, 2 * math.pi); ctx.restore(); _fill_ink(ctx, hc, 3)
    if L.get('beard'):
        ctx.arc(100, hy + 8, R - 4, math.radians(15), math.radians(165)); ctx.curve_to(100 - 46, hy + 118, 100 + 46, hy + 118, 100 + (R - 4) * math.cos(math.radians(15)), hy + 8 + (R - 4) * math.sin(math.radians(15)))
        ctx.close_path(); _fill_ink(ctx, hx(L['beard']), 3.5)
    # face
    ey = hy + 6
    for sx in (-1, 1):
        ctx.save(); ctx.translate(100 + sx * 22, ey); ctx.scale(.8, 1); ctx.arc(0, 0, 9.5, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.arc(100 + sx * 22 + 3, ey - 4, 3.2, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.save(); ctx.translate(100 + sx * 36, ey + 20); ctx.scale(1, .55); ctx.arc(0, 0, 10, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(.95, .45, .45, .35); ctx.fill()
        # brows
        bra = (-.18 if mouth == 'sad' else .12) * sx
        ctx.move_to(100 + sx * 12, ey - 18 - (6 if mouth == 'sad' else 0) * (1 if sx < 0 else 1)); ctx.line_to(100 + sx * 32, ey - 20 + bra * 30)
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    my = hy + 34
    if mouth == 'open':
        ctx.save(); ctx.translate(100, my); ctx.scale(1, .8); ctx.arc(0, 0, 10, 0, 2 * math.pi); ctx.restore(); _fill_ink(ctx, hx('#8E2B2B'), 3)
    elif mouth == 'o':
        ctx.arc(100, my, 7, 0, 2 * math.pi); _fill_ink(ctx, hx('#8E2B2B'), 3)
    elif mouth == 'sad':
        ctx.arc(100, my + 10, 11, math.radians(205), math.radians(335)); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    else:
        ctx.arc(100, my - 8, 12, math.radians(30), math.radians(150)); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    _hat(ctx, L, hy, R)
    # pointing / holding hands sit in front
    s.flush()
    im = premult_fix(Image.frombuffer('RGBA', (220, S + OY), bytes(s.get_data()), 'raw', 'BGRA', 0, 1))
    bb = im.getbbox() or (0, 0, 220, S + OY); im = im.crop((bb[0], bb[1], bb[2], S + OY - 4))
    # pad so the figure's feet are at the bottom centre and size is constant
    k = h / S; im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    hx_, hy_ = hands['R'][0] + 10 - bb[0], hands['R'][1] + OY - bb[1]
    return im, ((hx_ if not flip else im.width / k - hx_) * k, hy_ * k)  # right hand position in the image

def premult_fix(im):
    """cairo gives premultiplied alpha: undo it so PIL composites correctly."""
    a = np.asarray(im).astype(np.float32); al = a[..., 3:4] / 255
    a[..., :3] = np.where(al > 0, a[..., :3] / np.maximum(al, 1e-3), 0)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')

# ---------- emoji props (Twemoji, CC-BY 4.0)
EM = {}
def emoji(code, size, cache_dir='covers/assets'):
    key = (code, size)
    if key not in EM:
        import cairosvg
        os.makedirs(cache_dir, exist_ok=True); p = f'{cache_dir}/{code}.svg'
        if not os.path.exists(p):
            open(p, 'wb').write(urllib.request.urlopen(f'https://raw.githubusercontent.com/jdecked/twemoji/main/assets/svg/{code}.svg', timeout=60).read())
        EM[key] = Image.open(io.BytesIO(cairosvg.svg2png(url=p, output_width=size, output_height=size))).convert('RGBA')
    return EM[key]

def bubble(content, think=False, pad=18):
    """Speech (or thought) bubble around an RGBA image; returns RGBA with the tail at the bottom centre."""
    w, h = content.width + 2 * pad, content.height + 2 * pad; th = 46
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w + 12, h + th + 12); ctx = cairo.Context(s); ctx.translate(6, 6)
    if think:
        ctx.save(); ctx.translate(w / 2, h / 2); ctx.scale(w / 2, h / 2); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        for (x_, y_, r_) in ((w / 2 - 10, h + 12, 11), (w / 2 - 22, h + 34, 7)):
            ctx.arc(x_, y_, r_, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3.5); ctx.stroke()
    else:
        _rr(ctx, 0, 0, w, h, min(28, h / 2)); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.move_to(w / 2 - 16, h - 2); ctx.line_to(w / 2, h + th - 10); ctx.line_to(w / 2 + 14, h - 2); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.rectangle(w / 2 - 14, h - 8, 26, 6); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    s.flush(); im = premult_fix(Image.frombuffer('RGBA', (w + 12, h + th + 12), bytes(s.get_data()), 'raw', 'BGRA', 0, 1))
    im.alpha_composite(content, (6 + pad, 6 + pad)); return im
