Six vertical Shorts from the Egypt long (native 1080x1920, not cropped).
Working folder: raw/pN = releases eg-pickN, sd/ = sd-egypt-long, t2i/ = t2i-egypt-long, geo/ (egypt/film/geo.py; NE1_HR_LC_SR_W.zip is on naturalearth.s3.amazonaws.com), voice/ (Kokoro + depth.onnx), fonts/, pics/, tmp/, out/, code/ = these files + score.py.
voice.py -> prep.py 0..3 -> ros.py -> pad.py -> `shorts.py NAME still .6` (contact sheet) -> `shorts.py NAME 0/2`, `1/2` -> `shorts.py NAME mix` -> join.
Labels sit at y 170-420, captions at y 1395, faces between them. pad.py makes portrait statues fit 9:16 with room above the head.
