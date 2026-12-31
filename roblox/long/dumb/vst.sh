# bash dumb/vst.sh [ids,comma] -> vertical stills + sheets
cd "$(dirname "$0")/.."; I=${1:-$(cat dumb/out/vids)}; rm -f dumb/out/v/*; for k in 0 1 2 3; do V=1 node dumb/render.js 1 vst $k 4 $I & done; wait; python3 dumb/vsheet.py ${I//,/ }
