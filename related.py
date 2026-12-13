"""Every Short must point to a long video ("Related video" in YouTube Studio). No exceptions.

Each Short spec needs "full": the long video's YouTube link or 11-character id.
need(spec, name) stops the build if it is missing; note(...) writes out/<name>_related.txt,
the steps to set the link after upload (the YouTube API cannot set it).
"""
import os, re

_ID = re.compile(r'(?:v=|youtu\.be/|shorts/|^)([A-Za-z0-9_-]{11})(?:[&?#/]|$)')


def video_id(full):
    m = _ID.search((full or '').strip())
    return m.group(1) if m else None


def need(spec, name):
    vid = video_id(spec.get('full'))
    if not vid:
        raise SystemExit(f'{name}: "full" is missing or not a YouTube link. '
                         'Every Short must link a long video (Related video). Add "full" and push again.')
    return vid


def note(name, vid, title=''):
    os.makedirs('out', exist_ok=True)
    url = f'https://www.youtube.com/watch?v={vid}'
    txt = (f'MAJBURIY: Short yuklangach "Related video" qo\'ying.\n'
           f'Short: {title or name}\n'
           f'Uzun video: {url}\n\n'
           '1. studio.youtube.com > Content > Shorts > shu Short\n'
           '2. "Related video" > yuqoridagi uzun videoni tanlang\n'
           '3. Save\n\n'
           'Uzun video public yoki unlisted bo\'lishi kerak. Tavsifga ham "Full video: ' + url + '" yozing.\n')
    open(f'out/{name}_related.txt', 'w').write(txt)
    return url
