# 16:9 cut: EPS="1 2 3 4 5 6" bash swap/render_wide.sh -> swap/out/wideN.mp4
cd "$(dirname "$0")/.."; export WIDE=1
for e in ${EPS:-1 2 3 4 5 6}; do for try in 1 2; do for k in 0 1 2 3; do node swap/render.js $e seg $k 4 > swap/out/wr$e$k.log 2>&1 & done; wait; done
ffmpeg -v error -y -framerate 30 -i swap/out/wf$e/%05d.jpg -i swap/out/mix$e.wav -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset faster -crf 20 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ar 48000 -shortest swap/out/wide$e.mp4 && { echo $e >> swap/out/WDONE; rm -rf swap/out/wf$e; }; done
