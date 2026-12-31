# bash dumb/vrender.sh [n...] -> dumb/out/short{n}.mp4 (needs vedl.py, vsnd.py first)
cd "$(dirname "$0")/.."; for n in ${@:-1 2 3}; do for k in 0 1 2 3; do V=1 node dumb/render.js $n edl $k 4 & done; wait
ffmpeg -v error -y -framerate 30 -i dumb/out/vf$n/%05d.jpg -i dumb/out/vmix$n.wav -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart dumb/out/short$n.mp4; done; echo DONE
