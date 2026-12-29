# frames + sound -> vert/out/short{1,2,3}.mp4
cd "$(dirname "$0")/out"; for n in 1 2 3; do ffmpeg -v error -y -framerate 30 -i f$n/%05d.jpg -i mix$n.wav -vf scale=out_color_matrix=bt709:out_range=tv -threads 2 -c:v libx264 -preset faster -crf 19 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart short$n.mp4 & done; wait
