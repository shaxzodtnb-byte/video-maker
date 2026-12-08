#!/usr/bin/env bash
# Render hyper/<name> with HyperFrames: voice and music first, then the picture.
set -euo pipefail
n=$1; p=hyper/$n
if [ -f "$p/voice.json" ]; then python -u hyper_voice.py "$p"; fi
hyperframes lint "$p" || echo "lint: see the findings above"
hyperframes render "$p" --output "$PWD/out/$n.mp4" --fps 30 --quality "${QUALITY:-high}"
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of compact "out/$n.mp4"
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "out/$n.mp4")
ffmpeg -v error -y -i "out/$n.mp4" -vf "fps=12/$d,scale=640:-2,tile=3x4" -frames:v 1 "out/${n}_check.jpg"
ffmpeg -v error -y -i "out/$n.mp4" -vf scale=1280:-2 -c:v libx264 -crf 27 -c:a aac -b:a 128k -movflags +faststart "out/${n}_preview.mp4"
# what a listener hears: the speech written down again by a separate model
python - "out/$n.mp4" > "out/${n}_heard.txt" <<'PY' || echo "no transcript"
import sys
from faster_whisper import WhisperModel
for s in WhisperModel('small.en',compute_type='int8').transcribe(sys.argv[1])[0]:print(f'{s.start:6.2f} {s.end:6.2f} {s.text}')
PY
