# bash rule/full.sh EP -> rule/out/rule{EP}.mp4 (resumes: existing frames are kept)
cd "$(dirname "$0")/.."; for k in 0 1 2 3; do V=1 node rule/render.js $1 seg $k 4 & done; wait
D=$(ls -d rule/out/*f$1|grep -v vf|head -1)
ffmpeg -v error -y -framerate 30 -i $D/%05d.jpg -i rule/out/mix$1.wav -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart rule/out/rule$1.mp4; echo DONE $1 $(date -u)
