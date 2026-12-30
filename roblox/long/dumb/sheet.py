"""python3 dumb/sheet.py [section regex] -> /tmp/a/sh_N.jpg, 4x5 labelled contact sheets"""
import sys,re,glob,os
from PIL import Image,ImageDraw,ImageFont
rx=sys.argv[1] if len(sys.argv)>1 else '.';o=['open','town','test','night','plan','factory','seven','end']
key=lambda f:(lambda m:(o.index(m[1]),int(m[2]),int(m[3])))(re.match(r'([a-z]+)(\d+)_(\d+)',os.path.basename(f)))
L=sorted([f for f in glob.glob('dumb/out/st/*.jpg') if re.search(rx,os.path.basename(f))],key=key);F=ImageFont.truetype('font.ttf',20)
for f in glob.glob('/tmp/a/sh_*.jpg'):os.remove(f)
for n in range(0,len(L),20):
    S=Image.new('RGB',(4*480,5*270))
    for i,f in enumerate(L[n:n+20]):
        im=Image.open(f).resize((480,270));d=ImageDraw.Draw(im);d.rectangle((0,246,110,270),fill='black');d.text((4,247),os.path.basename(f)[:-4],font=F,fill='yellow');S.paste(im,(i%4*480,i//4*270))
    S.save(f'/tmp/a/sh_{n//20}.jpg',quality=88)
print(len(L))
