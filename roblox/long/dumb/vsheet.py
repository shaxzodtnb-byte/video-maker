"""python3 dumb/vsheet.py [ids...] -> /tmp/a/v_N.jpg contact sheets of vertical stills, in Short order"""
import sys,glob,os
from PIL import Image,ImageDraw,ImageFont
ids=sys.argv[1:] or open('dumb/out/vids').read().strip().split(',');os.makedirs('/tmp/a',exist_ok=True)
L=[f for i in ids for f in sorted(glob.glob(f'dumb/out/v/{i}_*.jpg') if '_' not in i else glob.glob(f'dumb/out/v/{i}@*.jpg'))]
for f in glob.glob('/tmp/a/v_*.jpg'):os.remove(f)
F=ImageFont.truetype('font.ttf',22)
for n in range(0,len(L),14):
    S=Image.new('RGB',(7*270,2*480))
    for i,f in enumerate(L[n:n+14]):
        im=Image.open(f).resize((270,480));d=ImageDraw.Draw(im);d.text((4,452),os.path.basename(f)[:-4],font=F,fill='yellow',stroke_width=3,stroke_fill='black');S.paste(im,(i%7*270,i//7*480))
    S.save(f'/tmp/a/v_{n//14}.jpg',quality=88)
print(len(L))
