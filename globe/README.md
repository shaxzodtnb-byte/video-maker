Globe Shorts: real-data 3D planet videos ("What if we drained the oceans", "Can every country fit on the Moon").
- `src/eng3.py` numba ray marcher for a displaced sphere (about 1 s per 1080x1920 frame on 4 cores); `earth.py` draining Earth; `moon.py` flag Moon; `ui.py` text, captions, HUD, encoding.
- Work folder needs: brand/fonts (branch claude/project-thread-g3ail7-views), voice/ (Kokoro), `npm pack world-countries flag-icons world-atlas` unpacked in npm/, gs/ (release globe-src: lroc4.tif, moon8k.jpg), src/ photos (Commons).
- The encode in ui.py tags BT.709 but converts with BT.601 (tiny colour shift); add `-vf scale=out_color_matrix=bt709` for the next videos.
- Order: dl.py (global sea floor from AWS terrarium tiles) -> geo.py (close-up patches, land texture) -> voice.py (s.txt) -> cells.py (exact-area regions) -> `drain.py still x.jpg [times]` -> `drain.py 0/2`, `1/2` -> mix.py NAME -> ffmpeg concat + mix.

## Round 2 (Jan 3): ground views and the fall through the Earth
- `geo2.py` downloads elevation patches for six viewpoints, `scape.py` renders them from the ground (column scanner, exact water mirror, planets and Saturn's rings at true angular size), `planets.py` is the Short.
- `prem.py` integrates the fall with the PREM density model (19.09 min to the centre, 9.92 km/s), `fall.py` is the Short: cutaway globe, shaft, SDF astronaut.
- Planet pictures: Saturn and Neptune from Solar System Scope (CC BY 4.0, Commons); Jupiter, Mars, Venus and Sun from the `solar-system` npm package.
