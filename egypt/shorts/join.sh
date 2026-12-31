n=$1; printf "file '%s'\nfile '%s'\n" $PWD/out/${n}_0.mp4 $PWD/out/${n}_1.mp4 > tmp/$n.txt
ffmpeg -v error -y -f concat -safe 0 -i tmp/$n.txt -i tmp/${n}_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -t $(python3 -c "import json;print(round(json.load(open('code/timing.json'))['$n']['total']*30)/30)") -movflags +faststart out/$n.mp4
ffmpeg -v error -y -i out/$n.mp4 -vf "fps=2.5,scale=180:-1,tile=18x7" -frames:v 1 -q:v 3 tmp/chk_$n.jpg
ffprobe -v error -show_entries format=duration,size:stream=nb_frames,width,height -of csv=p=0 out/$n.mp4 | tr '\n' ' '; echo $n
