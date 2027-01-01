"""python3 rule/sheet.py regex -> /tmp/a/sh_N.jpg : labelled 9:16 contact sheets (12 per sheet)"""
import sys,re,glob,os
from PIL import Image,ImageDraw,ImageFont
rx=sys.argv[1];key=lambda f:[int(x) for x in re.findall(r'\d+',os.path.basename(f))]
L=sorted([f for f in glob.glob('rule/out/st/*.jpg') if re.search(rx,os.path.basename(f))],key=key);F=ImageFont.truetype('font.ttf',22)
for f in glob.glob('/tmp/a/sh_*.jpg'):os.remove(f)
for n in range(0,len(L),12):
    S=Image.new('RGB',(6*324,2*576))
    for i,f in enumerate(L[n:n+12]):
        im=Image.open(f).resize((324,576));d=ImageDraw.Draw(im);d.rectangle((0,0,80,26),fill='black');d.text((4,0),os.path.basename(f)[:-4],font=F,fill='yellow');S.paste(im,(i%6*324,i//6*576))
    S.save(f'/tmp/a/sh_{n//12}.jpg',quality=88)
print(len(L))
