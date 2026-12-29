# contact sheet of the picked shots, vertical: vert/still.sh
cd "$(dirname "$0")/.."; rm -rf out/sh; for k in 0 1 2 3; do V=1 FR=.25,.8 node render.js shots "$1" $k 4 & done; wait
