# bash dumb/stills.sh [ids regex] -> dumb/out/st/<id>_<j>.jpg (mid of every shot), 4 processes
cd "$(dirname "$0")/.."; mkdir -p dumb/out/st; for k in 0 1 2 3; do node dumb/render.js 1 mids $k 4 "${1:-.}" & done; wait
