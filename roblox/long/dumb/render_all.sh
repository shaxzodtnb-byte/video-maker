# bash dumb/render_all.sh -> dumb/out/dumb.mp4 (4 processes; finished frames are kept and skipped)
cd "$(dirname "$0")/.."; for try in 1 2; do for k in 0 1 2 3; do node dumb/render.js 1 seg $k 4 > dumb/out/r$k.log 2>&1 & done; wait; done
ffmpeg -v error -y -framerate 30 -i dumb/out/f1/%05d.jpg -i dumb/out/mix.wav -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset faster -crf 20 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart dumb/out/dumb.mp4 && echo ok > dumb/out/DONE
