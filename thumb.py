"""1280x720 thumbnail: a real frame or photo, graded, with big Poppins Bold words."""
import json,sys,os,subprocess,urllib.request
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
J=json.load(open(sys.argv[1]));name=J['name'];os.makedirs('out',exist_ok=True)
FD=os.environ.get('VOICE_DIR','voice');W,H=1280,720
FONT=f'{FD}/Poppins-Bold.ttf'
if J.get('font_url'):
    FONT=f'{FD}/custom-font.ttf'
    if not os.path.exists(FONT):open(FONT,'wb').write(urllib.request.urlopen(urllib.request.Request(J['font_url'],headers={'User-Agent':'video-maker/1.0 (https://github.com/shaxzodtnb-byte/video-maker)'}),timeout=120).read())
def F(z):return ImageFont.truetype(FONT,z)
src=J['src'];p='bg'+os.path.splitext(src.split('?')[0])[1]
open(p,'wb').write(urllib.request.urlopen(urllib.request.Request(src,headers={'User-Agent':'video-maker/1.0 (https://github.com/shaxzodtnb-byte/video-maker)'}),timeout=120).read()) if src.startswith('http') else None
if p.endswith(('.mp4','.webm','.mov')):subprocess.run(['ffmpeg','-v','error','-y','-ss',str(J.get('t',0)),'-i',p,'-frames:v','1','bg.png'],check=True);p='bg.png'
im=Image.open(p).convert('RGB');s=max(W/im.width,H/im.height)*J.get('zoom',1.0);im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
x=int((im.width-W)*J.get('x',.5));y=int((im.height-H)*J.get('y',.5));im=im.crop((x,y,x+W,y+H))
a=np.asarray(im).astype(np.float32)/255
if J.get('mono'):g=a.mean(2,keepdims=True);a=g*np.array(J.get('tint',[.75,.9,1.15]))
a=np.clip((a-.5)*J.get('contrast',1.15)+.5+J.get('bright',0),0,1)
yy,xx=np.mgrid[0:H,0:W];v=1-.55*np.clip(((xx-W*J.get('vx',.5))/(W*.7))**2+((yy-H/2)/(H*.8))**2,0,1);a*=v[...,None]
im=Image.fromarray((a*255).astype(np.uint8))
d=ImageDraw.Draw(im)
for t in J['texts']:
    f=F(t['size']);x,y=t['x'],t['y'];col=tuple(t.get('col',[255,255,255]))
    if t.get('box'):
        b=d.textbbox((x,y),t['text'],font=f);d.rounded_rectangle((b[0]-18,b[1]-12,b[2]+18,b[3]+14),14,fill=tuple(t['box']))
        d.text((x,y),t['text'],font=f,fill=col)
    else:d.text((x,y),t['text'],font=f,fill=col,stroke_width=t.get('stroke',8),stroke_fill=(10,12,20))
im.save(f'out/{name}.jpg',quality=92);print('READY',name)
