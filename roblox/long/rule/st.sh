# bash rule/st.sh ep regex -> stills + sheets
cd "$(dirname "$0")/.."; for k in 0 1 2 3; do V=1 node rule/render.js $1 mids $k 4 "$2" & done; wait; python3 rule/sheet.py "$2"
