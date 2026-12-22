"""Textures for ussr3d.py: LAEA plane (km), relief ground and one cut-out per former republic. Natural Earth, public domain."""
import json,os,pickle,numpy as np,cv2
from PIL import Image,ImageDraw
from pyproj import Transformer
from shapely.geometry import shape,box
from shapely.ops import unary_union
Image.MAX_IMAGE_PIXELS=None
R=np.asarray(Image.open('geo/NE1_HR_LC_SR_W.tif').convert('RGB'));rh,rw=R.shape[:2]
T=Transformer.from_crs(4326,'+proj=laea +lat_0=56 +lon_0=60 +R=6371000 +units=km',always_xy=True)
def relief(x0,y0,x1,y1,res):
    w=round((x1-x0)/res);h=round((y1-y0)/res);out=np.zeros((h,w,3),np.uint8)
    for a in range(0,h,512):
        b=min(h,a+512);X,Y=np.meshgrid(x0+(np.arange(w)+.5)*res,y1-(np.arange(a,b)+.5)*res)
        lo,la=T.transform(X,Y,direction='INVERSE');u=((lo+180)/360*rw-.5).astype(np.float32);v=((90-la)/180*rh-.5).astype(np.float32)
        src=R
        out[a:b]=cv2.remap(src,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) if max(src.shape)<32767 else 0
    return out
def grade(im,land):
    f=im.astype(np.float32)/255;l=f.mean(2,keepdims=True);d=l-cv2.GaussianBlur(l,(0,0),14)[...,None] if False else None
    g=l+(f-l)*1.5;g=np.clip((g-.5)*1.25+.40,0,1)
    sea=np.clip((l-.35)*1.6,0,1)*np.array([.10,.34,.50])+np.array([.015,.09,.19])
    m=land[...,None].astype(np.float32)/255;return np.clip((g*.78*m+sea*(1-m))*255,0,255).astype(np.uint8)
F=json.load(open('geo/ne_10m_admin_0_countries.geojson'))['features'];C={}
for f in F:C[f['properties']['ADM0_A3']]=shape(f['geometry']).buffer(0)
SU='RUS UKR BLR MDA EST LVA LTU GEO ARM AZE KAZ UZB TKM KGZ TJK'.split()
if 'KAB' in C:C['KAZ']=C['KAZ'].union(C['KAB'])   # Baikonur lease is Kazakhstan
cr=box(32.3,44.2,36.68,46.2);C['UKR']=C['UKR'].union(C['RUS'].intersection(cr));C['RUS']=C['RUS'].difference(cr)
def prj(r):
    r=np.array(r.segmentize(.3).coords);x,y=T.transform(r[:,0],r[:,1]);return np.stack([x,y],1)
def rings(g):
    o=[]
    for p in getattr(g,'geoms',[g]):
        if p.geom_type=='Polygon':
            e=prj(p.exterior)
            if np.ptp(e,0).max()>18:o.append((e,[prj(i) for i in p.interiors]))
    return o
def mask(rs,x0,y1,w,h,res,ss=2):
    m=Image.new('L',(w*ss,h*ss));d=ImageDraw.Draw(m);q=lambda r:[((a-x0)/res*ss,(y1-b)/res*ss) for a,b in r]
    for e,hs in rs:
        d.polygon(q(e),fill=255)
        for i in hs:d.polygon(q(i),fill=0)
    return np.asarray(m.resize((w,h),Image.BOX))
P={k:rings(C[k].simplify(.01)) for k in SU}
P['SU']=rings(unary_union([C[k].buffer(.012) for k in SU]).simplify(.01))
out={}
for k,rs in P.items():
    A=np.concatenate([e for e,_ in rs]);x0,y0=A.min(0)-15;x1,y1=A.max(0)+15;res=2.0 if k in('RUS','SU') else 1.0 if k in('KAZ','UKR') else .7
    w=int((x1-x0)/res);h=int((y1-y0)/res);m=mask(rs,x0,y1,w,h,res);r=relief(x0,y1-h*res,x0+w*res,y1,res)
    l=r.astype(np.float32).mean(2);l=l/max(1,l[m>128].mean());hp=l/cv2.GaussianBlur(l,(0,0),60/res)
    out[k]=dict(x0=x0,y1=y1,res=res,m=m,l=np.clip((.55*hp+.45*l)*128,0,255).astype(np.uint8),c=None,edge=[e.astype(np.float32) for e,_ in rs if np.ptp(e,0).max()>120])
    big=max(rs,key=lambda t:np.ptp(t[0],0).prod())[0];out[k]['c']=(big.min(0)+big.max(0))/2
    print(k,m.shape,len(rs),out[k]['c'].round())
land=[r for f in F for r in rings(C[f['properties']['ADM0_A3']].simplify(.02)) if np.isfinite(r[0]).all() and np.abs(r[0]).max()<11500]
G=[]
for x0,y0,x1,y1,res in((-9600,-9000,9600,9000,3.4),(-3900,-2300,900,1900,1.0)):
    w=int((x1-x0)/res);h=int((y1-y0)/res);G.append(dict(x0=x0,y1=y1,res=res,im=grade(relief(x0,y1-h*res,x0+w*res,y1,res),mask(land,x0,y1,w,h,res,1))));print(G[-1]['im'].shape)
pickle.dump((G,out),open('geo/tex.pkl','wb'),4)
cv2.imwrite('/tmp/ussr/g.jpg',cv2.resize(G[0]['im'][...,::-1],None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA))
