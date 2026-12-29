# full render: 4 local processes, then join with the sound
cd "$(dirname "$0")";for k in 0 1 2 3;do node render.js seg $k 4 out/seg$k.mp4 >out/seg$k.log 2>&1 & done;wait
for k in 0 1 2 3;do echo "file seg$k.mp4";done>out/l.txt
ffmpeg -v error -y -f concat -safe 0 -i out/l.txt -i out/mix.wav -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart out/short.mp4;echo done>out/DONE
