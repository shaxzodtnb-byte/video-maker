#!/bin/bash
# segs/seg*.mp4 + out/mix.wav (+ flow/clip1.mp4, flow/clip2.mp4 if present) -> out/final.mp4 and out/final-720.mp4
set -e; cd "$(dirname "$0")"; S=${1:-out/segs}; ls $S/seg*.mp4 | sort | sed "s#.*#file '$PWD/&'#" > out/list.txt
# re-rendered ranges: out/pN + patches.txt lines "dir first_frame"
ffmpeg -v error -y -f concat -safe 0 -i out/list.txt -c copy out/body.mp4
IN="-i out/body.mp4 -i out/mix.wav"; F="[0:v]null[a]"; L=a
# clip placement: start time in the film, start inside the clip, length, speed
B=0:v;n=2
while read d a; do [ -d out/$d ] || continue; e=$((a+$(ls out/$d | wc -l)-1)); IN="$IN -framerate 30 -i out/$d/%05d.jpg"; PF="$PF[$n:v]setpts=PTS-STARTPTS+$a/30/TB,scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p[p$n];[$B][p$n]overlay=eof_action=pass:enable='between(n,$a,$e)'[b$n];"; B=b$n; n=$((n+1)); done < patches.txt
F="$PF[$B]null[a]"
if [ -f flow/clip1.mp4 ]; then IN="$IN -i flow/clip1.mp4 -i flow/clip2.mp4"
A0=30.025; AD=4.411; B0=381.597; BD=3.071
C="scale=1920:1080:flags=lanczos,unsharp=5:5:.5,format=yuv420p"
F="$PF[$n:v]setpts=(PTS-STARTPTS)*$AD/7.9+$A0/TB,$C,fps=30[c1];[$((n+1)):v]trim=.6:5.6,setpts=(PTS-STARTPTS)*$BD/4.95+$B0/TB,$C,fps=30[c2];[$B][c1]overlay=eof_action=pass:enable='between(t,$A0-.001,$A0+$AD-.03)'[x];[x][c2]overlay=eof_action=pass:enable='between(t,$B0-.001,$B0+$BD-.03)'[a]"; fi
ffmpeg -v error -y $IN -filter_complex "$F;[a]split[p][q];[q]scale=1280:720:flags=lanczos[r];[1:a]volume=-1.3dB,asplit[s][u]" -map "[p]" -map "[s]" -c:v libx264 -preset faster -crf 19 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart -shortest out/final.mp4 -map "[r]" -map "[u]" -c:v libx264 -preset faster -crf 25 -c:a aac -b:a 128k -movflags +faststart -shortest out/final-720.mp4
