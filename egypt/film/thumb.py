"""python3 thumb.py <portrait pic> [zoom] [dx] [y0] -> out/thumb.jpg"""
import cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
W,H=1280,720;L=lambda n:np.load(f'pics/{n}.npz')['im'];F=lambda s:ImageFont.truetype('fonts/Montserrat-ExtraBold.ttf',s)
a=sys.argv[1:];src=a[0];z,cx,y0=[float(v) for v in a[1:4]]
b=cv2.resize(L('giza'),(1390,860),interpolation=cv2.INTER_AREA)[40:40+H,150:1390+40];b=np.pad(b,((0,0),(0,max(0,W-b.shape[1])),(0,0)),'edge')[:,:W].astype(np.float32);b=np.clip(b*np.array([1.15,.88,.58]),0,255)
p=L(src);k=H*z/p.shape[0];p=cv2.resize(p,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);x=int(cx*p.shape[1])-1000;y=int(y0*p.shape[0]);xs=np.clip(np.arange(W)+x,0,p.shape[1]-1);p=p[y:y+H][:,xs].astype(np.float32)
u=np.clip((np.arange(W)-590)/200,0,1);u=(u*u*(3-2*u))[None,:,None];o=b*(1-u)+np.clip(p*1.15+4,0,255)*u
im=Image.fromarray(np.clip(o,0,255).astype(np.uint8));d=ImageDraw.Draw(im)
def T(x,y,s,z,col,st):d.text((x+5,y+7),s,font=F(z),fill=(0,0,0),stroke_width=st,stroke_fill=(0,0,0));d.text((x,y),s,font=F(z),fill=col,stroke_width=st,stroke_fill=(12,10,8))
T(40,36,'3,000',212,(255,214,60),14);T(46,258,'YEARS',150,(255,255,255),12)
d.rounded_rectangle((40,520,690,660),18,fill=(196,30,24));d.text((365,590),'THEN SILENCE',font=F(74),fill=(255,255,255),anchor='mm')
im.save('out/thumb.jpg',quality=94)
