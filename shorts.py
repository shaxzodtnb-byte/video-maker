"""Cut vertical Shorts from finished story videos.

shorts/<name>.json:
{"shorts": [{"id": "gem-1", "src": "geminids", "beats": [["hook1", "night3"]], "top": "NOT A COMET",
             "full": "https://www.youtube.com/watch?v=<long video id>"}]}

"full" is required: every Short gets the long video as its Related video (see related.py).

"beats" is a list of [first_beat, last_beat] ranges from story/<src>.json; they are joined in order.
Needs out/../src/<src>.mp4 and <src>_timing.json (downloaded by the workflow, or by this script with gh).
Result: out/<id>.mp4 (1080x1920) and out/<id>.jpg (a still to check).
"""
import json, os, re, subprocess, sys
import related

SRC = os.environ.get('SRC_DIR', 'src')
OUT = 'out'
FONT_DIR = os.environ.get('FONT_DIR', 'voice')
W, H = 1080, 1920
FG_H = 608            # 1080 wide, 16:9
FG_Y = 560            # top of the picture
PAD_A, PAD_B = 0.25, 0.45


def sh(*a):
    subprocess.run(a, check=True)


def fetch(src):
    os.makedirs(SRC, exist_ok=True)
    for f in (f'{src}.mp4', f'{src}_timing.json'):
        if not os.path.exists(f'{SRC}/{f}'):
            sh('gh', 'release', 'download', src, '-p', f, '-D', SRC, '--clobber')


def sentences(text):
    return [s for s in re.split(r'(?<=[.?!])\s+', text.strip()) if s]


def chunks(text, n=3):
    w = text.split()
    out, cur = [], []
    for x in w:
        cur.append(x)
        if len(cur) >= n or re.search(r'[.?!,]$', x):
            out.append(' '.join(cur)); cur = []
    if cur:
        out.append(' '.join(cur))
    return out


def captions(beat, span):
    """[(t0, t1, text)] in source time for one beat."""
    ss = sentences(beat.get('say', ''))
    spans = span.get('s') or [[span['at'], span['end']]]
    if len(spans) != len(ss):
        ss, spans = [' '.join(ss)], [[spans[0][0], spans[-1][1]]]
    res = []
    for (a, b), s in zip(spans, ss):
        parts = chunks(s)
        tot = sum(len(p) + 2 for p in parts)
        t = a
        for p in parts:
            d = (b - a) * (len(p) + 2) / tot
            res.append((t, t + d, p))
            t += d
    return res


def ts(t):
    t = max(0, t)
    return f'{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}'


def esc(s):
    return s.replace('{', '(').replace('}', ')').replace('\n', ' ')


def ass(path, top, caps, dur):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Top,Poppins,96,&H0000E5FF,&H000000FF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,8,60,60,250,1
Style: Cap,Poppins,84,&H00FFFFFF,&H000000FF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,8,70,70,{FG_Y + FG_H + 110},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = [f'Dialogue: 0,{ts(0)},{ts(dur)},Top,,0,0,0,,{esc(top.upper())}'] if top else []
    for a, b, t in caps:
        lines.append(f'Dialogue: 1,{ts(a)},{ts(b)},Cap,,0,0,0,,{{\\fad(40,40)}}{esc(t)}')
    open(path, 'w').write(head + '\n'.join(lines) + '\n')


def make(sh_, story, timing):
    ids = [b['id'] for b in story['beats']]
    segs, caps, cur = [], [], 0.0
    for first, last in sh_['beats']:
        i, j = ids.index(first), ids.index(last)
        a = max(0, timing[first]['at'] - PAD_A)
        b = timing[last]['end'] + PAD_B
        for beat in story['beats'][i:j + 1]:
            sp = timing.get(beat['id'])
            if not sp:
                continue
            for t0, t1, txt in captions(beat, sp):
                caps.append((t0 - a + cur, t1 - a + cur, txt))
        segs.append((a, b))
        cur += b - a
    dur = cur
    sub = f'tmp/{sh_["id"]}.ass'
    ass(sub, sh_.get('top', ''), caps, dur)
    src = f'{SRC}/{sh_["src"]}.mp4'
    cmd = ['ffmpeg', '-y', '-v', 'error']
    for a, b in segs:
        cmd += ['-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', src]
    f, k = [], len(segs)
    for n, (a, b) in enumerate(segs):
        d = b - a
        f.append(f'[{n}:v]setpts=PTS-STARTPTS,fps=30,format=yuv420p[v{n}]')
        f.append(f'[{n}:a]asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,'
                 f'afade=t=in:d=0.08,afade=t=out:st={max(0, d - 0.2):.3f}:d=0.2[a{n}]')
    f.append(''.join(f'[v{n}][a{n}]' for n in range(k)) + f'concat=n={k}:v=1:a=1[cv][ca]')
    f.append('[cv]split[bg][fg]')
    f.append(f'[bg]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=45,eq=brightness=-0.18[bgb]')
    f.append(f'[fg]scale={W}:{FG_H}[fgs]')
    f.append(f'[bgb][fgs]overlay=0:{FG_Y},ass={sub}:fontsdir={FONT_DIR}[ov]')
    cmd += ['-filter_complex', ';'.join(f), '-map', '[ov]', '-map', '[ca]',
            '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
            '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{OUT}/{sh_["id"]}.mp4']
    sh(*cmd)
    sh('ffmpeg', '-y', '-v', 'error', '-ss', f'{min(3, dur / 2):.2f}', '-i', f'{OUT}/{sh_["id"]}.mp4',
       '-frames:v', '1', '-vf', 'scale=540:-2', f'{OUT}/{sh_["id"]}.jpg')
    print(f'{sh_["id"]}: {dur:.1f}s, {len(segs)} part(s)', flush=True)
    return dur


def main(job):
    os.makedirs(OUT, exist_ok=True); os.makedirs('tmp', exist_ok=True)
    spec = json.load(open(job))
    only = set(sys.argv[2:])
    todo = [s for s in spec['shorts'] if not only or s['id'] in only]
    full = {s['id']: related.need(s, s['id']) for s in todo}   # stop before any rendering
    report = {}
    for s in todo:
        related.note(s['id'], full[s['id']], s.get('title', ''))
        fetch(s['src'])
        story = json.load(open(f'story/{s["src"]}.json'))
        timing = json.load(open(f'{SRC}/{s["src"]}_timing.json'))
        d = make(s, story, timing)
        if d > 178:
            raise SystemExit(f'{s["id"]} is {d:.0f}s, over the Shorts limit')
        report[s['id']] = round(d, 1)
    json.dump(report, open(f'{OUT}/durations.json', 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1])
