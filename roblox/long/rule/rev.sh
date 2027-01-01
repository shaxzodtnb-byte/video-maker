# bash rule/rev.sh EP [step] -> /tmp/rev{EP}_N.jpg, 40 frames a sheet
cd "$(dirname "$0")/../rule/out/f$1"; rm -rf /tmp/rv$1 /tmp/rev$1_*; mkdir /tmp/rv$1; n=0; for f in $(ls *.jpg | awk "NR%${2:-15}==8"); do ln -s $PWD/$f /tmp/rv$1/$(printf %04d $n).jpg; n=$((n+1)); done
ffmpeg -v error -y -i /tmp/rv$1/%04d.jpg -vf "scale=196:-1,tile=10x4" /tmp/rev$1_%d.jpg; ls /tmp/rev$1_*
