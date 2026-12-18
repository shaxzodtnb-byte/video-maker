import json,math,numpy as np,cairo
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920;FD='/home/user/video-maker/brand/fonts/'
def load(p):
    o={}
    for f in json.load(open(p))['features']:
        g=f['geometry'];ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        o[f['properties']['ADM0_A3']]=[np.array(q[0],float) for q in ps]
    cr=[r for r in o['RUS'] if 32.3<=r[:,0].mean()<=36.8 and 44.2<=r[:,1].mean()<=46.3]
    o['RUS']=[r for r in o['RUS'] if not any(r is c for c in cr)];o['UKR']+=cr;return o
G=load('/tmp/geo/ne10.geojson')
lon0,lat0,km=21.3,54.0,820;k=W/(km/111.32);cl=math.cos(math.radians(lat0));CX,CY=W/2,1010
P=lambda a:np.c_[CX+(a[:,0]-lon0)*cl*k,CY-(a[:,1]-lat0)*k]
KAL=lambda r:19.3<=r[:,0].mean()<=23 and 54.2<=r[:,1].mean()<=55.4
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(s)
g=cairo.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,.09,.38,.78);g.add_color_stop_rgb(1,.04,.2,.5);c.set_source(g);c.paint()
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
COL={'POL':'#FFE7A3','LTU':'#FFE7A3','LVA':'#FFE7A3','DEU':'#FFE7A3','SWE':'#FFE7A3','DNK':'#FFE7A3','EST':'#FFE7A3','CZE':'#FFE7A3','SVK':'#FFE7A3','FIN':'#FFE7A3','BLR':'#B9B2A6','RUS':'#B9B2A6','UKR':'#E3DCCB','NOR':'#E3DCCB'}
def path(Q):
    c.move_to(*Q[0])
    for x,y in Q[1:]:c.line_to(x,y)
    c.close_path()
kal=[]
for iso,rs in G.items():
    for r in rs:
        if r[:,0].max()<5 or r[:,0].min()>40 or r[:,1].max()<45 or r[:,1].min()>63:continue
        if iso=='RUS' and KAL(r):kal.append(P(r));continue
        path(P(r));c.set_source_rgb(*hx(COL.get(iso,'#E3DCCB')));c.fill_preserve();c.set_source_rgba(.35,.3,.25,.55);c.set_line_width(2.5);c.stroke()
im=Image.frombuffer('RGBA',(W,H),bytes(s.get_data()),'raw','BGRA',0,1).copy()
# glow under Kaliningrad
gl=Image.new('RGBA',(W,H));gd=ImageDraw.Draw(gl)
for Q in kal:gd.polygon([tuple(p) for p in Q],fill=(255,60,40,255))
gl=gl.filter(ImageFilter.GaussianBlur(28));im.alpha_composite(gl);im.alpha_composite(gl)
s2=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(s2)
for Q in kal:path(Q)
c.set_source_rgb(*hx('#E5322B'));c.fill_preserve();c.set_source_rgb(1,1,1);c.set_line_width(7);c.stroke()
im.alpha_composite(Image.frombuffer('RGBA',(W,H),bytes(s2.get_data()),'raw','BGRA',0,1).copy())
kx,ky=P(np.array([[21.0,54.75]]))[0]
def flag(f,lon,lat,w):
    x,y=P(np.array([[lon,lat]]))[0];fl=Image.open('/tmp/cv/'+f).convert('RGBA');h=int(w*fl.height/fl.width);fl=fl.resize((w,h))
    d=ImageDraw.Draw(im);pole=int(w*.9)
    sh=Image.new('RGBA',(W,H));ImageDraw.Draw(sh).rectangle((x+6,y-pole+6,x+w+12,y-pole+h+12),fill=(0,0,0,90));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d.line((x,y,x,y-pole),fill=(60,60,60),width=7);d.ellipse((x-9,y-9,x+9,y+9),fill=(40,40,40))
    bd=Image.new('RGBA',(w+12,h+12),(255,255,255,255));bd.alpha_composite(fl,(6,6));im.alpha_composite(bd,(int(x),int(y-pole)))
flag('eu.png',19.6,52.6,170);flag('eu.png',25.0,54.75,150);flag('ru.png',20.15,54.95,170)
d=ImageDraw.Draw(im)
# headline
F=lambda n,s:ImageFont.truetype(FD+n,s)
def txt(t,xy,s,fill,anc='ma',st=12):
    d.text(xy,t,font=F('Montserrat-ExtraBold.ttf',s),fill=fill,anchor=anc,stroke_width=st,stroke_fill=(8,18,45))
txt('RUSSIA',(W/2,170),190,'#FF3B30')
txt('INSIDE THE EU?!',(W/2,385),118,'white')
# arrow from text to Kaliningrad
ar=Image.new('RGBA',(W,H));ad=ImageDraw.Draw(ar)
pts=[(300+(kx+40-300)*u-140*math.sin(math.pi*u),540+(ky-20-540)*u) for u in np.linspace(0,1,40)]
ad.line(pts,fill=(255,214,10,255),width=26,joint='curve')
ex,ey=pts[-1];px,py=pts[-4];a=math.atan2(ey-py,ex-px)
tip=(ex+60*math.cos(a),ey+60*math.sin(a));ad.polygon([tip,(ex+45*math.cos(a+2.3),ey+45*math.sin(a+2.3)),(ex+45*math.cos(a-2.3),ey+45*math.sin(a-2.3))],fill=(255,214,10,255))
sh=ar.copy();sh.putalpha(ar.getchannel('A').point(lambda v:v*0.5));blk=Image.new('RGBA',(W,H),(0,0,0,0));blk.putalpha(sh.getchannel('A'))
im.alpha_composite(blk.filter(ImageFilter.GaussianBlur(10)),(6,8));im.alpha_composite(ar)
bm=Image.open('/tmp/cv/boom512.png').convert('RGBA').resize((210,210));im.alpha_composite(bm,(830,560))
# small brand mark
d.text((W-60,H-520),'EVERYTHING FOR SCIENCE',font=F('Montserrat-SemiBold.ttf',28),fill=(255,255,255,200),anchor='rs')
im.convert('RGB').save('/tmp/cvs/cover_new.jpg',quality=94)
