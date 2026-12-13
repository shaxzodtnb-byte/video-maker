"""Shorts and their long video ("Related video" in YouTube Studio).

A Short is never blocked. If its spec has "full" (the long video's YouTube link or id),
note() writes out/<name>_related.txt with the Studio steps to link it after upload.
If "full" is missing, the Short is still made and the note says so, so the daily report can flag it.
The YouTube API cannot set the Related video; it is set in Studio.
"""
import os, re

_ID = re.compile(r'(?:v=|youtu\.be/|shorts/|^)([A-Za-z0-9_-]{11})(?:[&?#/]|$)')


def video_id(full):
    m = _ID.search((full or '').strip())
    return m.group(1) if m else None


def note(name, spec):
    os.makedirs('out', exist_ok=True)
    vid = video_id(spec.get('full'))
    title = spec.get('title', '') or name
    if vid:
        url = f'https://www.youtube.com/watch?v={vid}'
        txt = (f'Short: {title}\nUzun video: {url}\n\n'
               'Yuklangach: studio.youtube.com > Content > Shorts > shu Short > '
               '"Related video" > uzun video > Save.\n'
               f'Tavsifga ham yozing: Full video: {url}\n')
    else:
        print(f'WARNING {name}: no long video ("full"); the Short is made anyway', flush=True)
        txt = (f'Short: {title}\nUzun video: YO\'Q\n\n'
               'Short baribir chiqadi. Mos uzun video chiqsa, Studio\'da "Related video" qilib qo\'ying.\n')
    open(f'out/{name}_related.txt', 'w').write(txt)
    return vid
