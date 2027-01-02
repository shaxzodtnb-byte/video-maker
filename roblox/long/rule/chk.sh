# bash rule/chk.sh EP -> start and end of every shot, /tmp/c{EP}/sh_N.jpg
cd "$(dirname "$0")/.."; ids=$(python3 -c "import json;print(','.join(l['id'] for l in json.load(open('rule/tm$1.json'))['lines']))"); rm -rf rule/out/v; mkdir -p rule/out/v /tmp/c$1
for k in 0 1 2 3; do FR=${FR:-.08,.94} V=1 node rule/render.js $1 vst $k 4 ${2:-$ids} & done; wait
python3 - $1 <<'P'
import sys,re,glob,os
from PIL import Image,ImageDraw
L=sorted(glob.glob('rule/out/v/*.jpg'),key=lambda f:[int(x) for x in re.findall(r'\d+',os.path.basename(f))])
for f in glob.glob(f'/tmp/c{sys.argv[1]}/*'):os.remove(f)
for n in range(0,len(L),18):
    S=Image.new('RGB',(9*216,2*384))
    for i,f in enumerate(L[n:n+18]):
        im=Image.open(f).resize((216,384));d=ImageDraw.Draw(im);d.rectangle((0,0,70,12),fill='black');d.text((2,0),os.path.basename(f)[:-4],fill='yellow');S.paste(im,(i%9*216,i//9*384))
    S.save(f'/tmp/c{sys.argv[1]}/sh_{n//18:02d}.jpg',quality=88)
print(len(L))
P
