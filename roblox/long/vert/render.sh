# all frames of the 3 Shorts, 4 processes
cd "$(dirname "$0")/.."; for k in 0 1 2 3; do (for n in ${NS:-1 2 3}; do V=1 node render.js edl $n $k 4; done) > vert/out/r$k.log 2>&1 & done; wait; echo done > vert/out/DONE
