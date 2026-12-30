# bash dumb/lseg.sh k... -> dumb/out/seg/lK.mp4 (chunk k of 18, local)
cd "$(dirname "$0")/.."; mkdir -p dumb/out/seg; enc(){ ffmpeg -v error -y -framerate 30 -i dumb/out/rng/%05d.jpg -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 dumb/out/seg/l$1.mp4; }
[ "$1" = enc ] && { enc $2; exit; }
for c in "$@"; do rm -rf dumb/out/rng; for j in 0 1 2 3; do node dumb/render.js 1 rng $c 18 $j 4 & done; wait; enc $c; done
