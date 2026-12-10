# Original synthesized score + SFX + captions for "The Last Coffee"
import sys, subprocess, numpy as np, wave, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, dst = sys.argv[1], sys.argv[2]
SR = 48000; DUR = 50.0; N = int(SR * DUR)
rng = np.random.default_rng(3)
mix = np.zeros((N, 2))
def add(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR); j = min(N, i + len(sig)); s = sig[:j - i] * gain
    mix[i:j, 0] += s * (1 - max(0, pan)); mix[i:j, 1] += s * (1 + min(0, pan))
def hz(n): return 440 * 2 ** ((n - 69) / 12)
def piano(n, dur=2.5, vel=0.25):
    t = np.arange(int(SR * dur)) / SR; f = hz(n)
    s = sum(a * np.sin(2 * np.pi * f * k * t * (1 + 0.0004 * k)) * np.exp(-t * (1.2 + k * 0.9)) for k, a in [(1, 1), (2, .45), (3, .22), (4, .12), (5, .06)])
    att = np.minimum(1, t / 0.006); return s * att * vel
def pad(n, dur, vel=0.05):
    t = np.arange(int(SR * dur)) / SR; f = hz(n)
    s = sum(np.sin(2 * np.pi * f * d * t) for d in (0.997, 1.0, 1.003)) / 3
    env = np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.2); return s * env * vel
def noise(dur): return rng.standard_normal(int(SR * dur))
def lp(x, a):  # one-pole lowpass
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x): acc += a * (v - acc); y[i] = acc
    return y
# chords (Cmaj7 - Am7 - Fmaj7 - G6), 84 bpm
BEAT = 60 / 84
CH = [[48, 55, 64, 71], [45, 52, 60, 67], [41, 48, 57, 64], [43, 50, 59, 64]]
MEL = [76, 74, 72, 71, 72, 74, 76, 79, 77, 76, 74, 72, 71, 72, 74, 72]
def section(t0, t1, vel=1.0, mel=True, arp=True):
    t = t0; bar = 0
    while t < t1 - 0.2:
        c = CH[bar % 4]
        add(piano(c[0] - 12, 3.5, 0.22 * vel), t, pan=-0.2)
        for n in c[1:]: add(pad(n, 4 * BEAT + 0.6, 0.03 * vel), t)
        if arp:
            for k in range(8):
                tt = t + k * BEAT / 2
                if tt < t1: add(piano(c[k % 4] + 12, 1.4, 0.07 * vel), tt, pan=0.3 if k % 2 else -0.3)
        if mel:
            for k in range(4):
                tt = t + k * BEAT
                if tt < t1: add(piano(MEL[(bar * 4 + k) % 16], 2.0, 0.13 * vel), tt, pan=0.1)
        t += 4 * BEAT; bar += 1
section(0.0, 11.0, 0.8, mel=False)
section(11.0, 25.0, 0.7, mel=False, arp=True)
# tension: clock tick + low pulse 11-26.6
t = 11.0
while t < 26.4:
    tk = noise(0.012) * np.exp(-np.arange(int(SR * 0.012)) / SR * 400); add(tk, t, 0.05 + 0.08 * (t - 11) / 15, 0.4); t += 0.5
for k in range(30):
    add(pad(36, 0.6, 0.12) * np.exp(-np.arange(int(SR * 0.6)) / SR * 6), 11 + k * 0.5)
# riser into catch
rt = np.arange(int(SR * 3.6)) / SR; add(np.sin(2 * np.pi * (200 + 500 * rt ** 2 / 3.6) * rt) * (rt / 3.6) * 0.06, 23.0)
# silence 26.67-29.2 then warm return
section(29.4, 50.0, 1.0, mel=True)
add(pad(60, 4.5, 0.05), 45.5); add(pad(67, 4.5, 0.04), 45.5); add(pad(76, 4.5, 0.03), 45.5)
# ---- SFX ----
def click():
    d = 0.03; x = noise(d) * np.exp(-np.arange(int(SR * d)) / SR * 220)
    return lp(x, 0.35)
for a, b in [(0.2, 25.0), (29.2, 32.0), (39.6, 40.2)]:
    t = a
    while t < b:
        add(click(), t, rng.uniform(0.10, 0.18), rng.uniform(-.3, .3)); t += rng.choice([0.125, 0.17, 0.21, 0.09])
# whoosh tail flick 20.4, cup flight
wt = np.arange(int(SR * 1.2)) / SR; wh = lp(noise(1.2), 0.08) * np.sin(np.pi * wt / 1.2) ** 2
add(wh, 20.3, 0.9)
add(lp(noise(2.0), 0.04) * np.sin(np.pi * np.arange(int(SR * 2)) / SR / 2) ** 2, 23.5, 0.5)
# catch 26.67: porcelain tok + low thud
tt = np.arange(int(SR * 0.5)) / SR
add((np.sin(2 * np.pi * 2300 * tt) * 0.5 + np.sin(2 * np.pi * 3700 * tt) * 0.3) * np.exp(-tt * 18), 26.67, 0.25)
add(np.sin(2 * np.pi * 90 * tt) * np.exp(-tt * 14), 26.67, 0.35)
# dog whimper 34.6
dt = np.arange(int(SR * 0.7)) / SR; fr = 900 - 350 * dt / 0.7
add(np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.sin(np.pi * dt / 0.7) * (1 + 0.3 * np.sin(2 * np.pi * 9 * dt)), 34.6, 0.08)
# dog happy pants 43.5
for k in range(6): add(lp(noise(0.12), 0.2) * np.sin(np.pi * np.arange(int(SR * .12)) / SR / .12), 43.6 + k * 0.28, 0.12)
# send ding 40.2
for n, d in [(84, 0), (91, 0.12)]: add(piano(n, 1.5, 0.2), 40.2 + d)
# gentle room tone
add(lp(noise(DUR), 0.02) * 0.02, 0)
mix = np.tanh(mix * 1.3) * 0.8
with wave.open('score.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype('<i2').tobytes())
# ---- captions ----
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def card(lines, size, path, y):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(FB, size)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    yy = y
    for ln in lines:
        wdt = d.textlength(ln, font=f); x = (1080 - wdt) / 2
        ds.text((x, yy + 4), ln, font=f, fill=(0, 0, 0, 200)); d.text((x, yy), ln, font=f, fill=(255, 248, 235, 255))
        yy += int(size * 1.25)
    sh = sh.filter(ImageFilter.GaussianBlur(6)); Image.alpha_composite(sh, im).save(path)
card(['DEADLINE IN', '60 SECONDS'], 92, 'c1.png', 260)
card(['Sometimes the biggest danger', 'comes from the smallest friend.'], 50, 'c2.png', 300)
card(['STARIK'], 44, 'c3.png', 1700)
fc = ("[0:v][1:v]overlay=enable='between(t,0.3,4.6)':format=auto,"
      "fade=t=in:st=0:d=0.4[v1];[v1][2:v]overlay=enable='between(t,46.2,50)'[v2];"
      "[v2][3:v]overlay=enable='between(t,47.2,50)',fade=t=out:st=49.2:d=0.8[v]")
subprocess.run(['ffmpeg', '-y', '-i', src, '-loop', '1', '-i', 'c1.png', '-loop', '1', '-i', 'c2.png', '-loop', '1', '-i', 'c3.png',
                '-i', 'score.wav', '-filter_complex', fc + ";[4:a]loudnorm=I=-15:TP=-1.5:LRA=9,afade=t=out:st=48.8:d=1.2[a]",
                '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'slow', '-crf', '15', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '192k', '-t', '50', '-movflags', '+faststart', dst], check=True)
