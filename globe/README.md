Globe Shorts: real-data 3D planet videos ("What if we drained the oceans", "Can every country fit on the Moon").
- `src/eng3.py` numba ray marcher for a displaced sphere (about 1 s per 1080x1920 frame on 4 cores); `earth.py` draining Earth; `moon.py` flag Moon; `ui.py` text, captions, HUD, encoding.
- Work folder needs: brand/fonts (branch claude/project-thread-g3ail7-views), voice/ (Kokoro), `npm pack world-countries flag-icons world-atlas` unpacked in npm/, gs/ (release globe-src: lroc4.tif, moon8k.jpg), src/ photos (Commons).
- Order: dl.py (global sea floor from AWS terrarium tiles) -> geo.py (close-up patches, land texture) -> voice.py (s.txt) -> cells.py (exact-area regions) -> `drain.py still x.jpg [times]` -> `drain.py 0/2`, `1/2` -> mix.py NAME -> ffmpeg concat + mix.
