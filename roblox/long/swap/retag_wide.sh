# redraw only the shots with name tags inside an existing swap/out/wideN.mp4
cd "$(dirname "$0")/.."; export WIDE=1; rm -f swap/out/RDONE
for e in ${EPS:-1 2 3 4 5 6}; do d=swap/out/wf$e; mkdir -p $d
ffmpeg -v error -y -i swap/out/wide$e.mp4 -vf "scale=in_color_matrix=bt709:in_range=tv,format=rgb24" -q:v 2 -start_number 0 $d/%05d.jpg
node swap/render.js $e drop; for k in 0 1 2 3; do node swap/render.js $e seg $k 4 > swap/out/wr$e$k.log 2>&1 & done; wait
ffmpeg -v error -y -framerate 30 -i $d/%05d.jpg -i swap/out/mix$e.wav -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset faster -crf 19 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ar 48000 -shortest swap/out/new$e.mp4 && { mv swap/out/new$e.mp4 swap/out/wide$e.mp4; echo $e >> swap/out/RDONE; rm -rf $d; }; done
