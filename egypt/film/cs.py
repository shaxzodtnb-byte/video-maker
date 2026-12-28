import sys,glob
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('fonts/Inter-Bold.ttf',22);a,b=int(sys.argv[1]),int(sys.argv[2]);C=6;fs=[p for p in sorted(glob.glob('tmp/f/*.jpg')) if a<=int(p[-7:-4])<b];TW,TH=426,240
s=Image.new('RGB',(TW*C,TH*((len(fs)+C-1)//C)));d=ImageDraw.Draw(s)
for i,p in enumerate(fs):s.paste(Image.open(p).resize((TW,TH)),(i%C*TW,i//C*TH));d.rectangle((i%C*TW,i//C*TH,i%C*TW+46,i//C*TH+26),fill='black');d.text((i%C*TW+3,i//C*TH),p[-7:-4],font=f,fill='lime')
s.save(sys.argv[3],quality=85)
