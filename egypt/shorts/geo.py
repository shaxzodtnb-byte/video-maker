"""Relief ground + the ancient Nile valley as cut-outs, LAEA km plane. Natural Earth (public domain). No modern borders. -> geo/tex.pkl"""
import json,pickle,numpy as np,cv2
from PIL import Image,ImageDraw
from pyproj import Transformer
from shapely.geometry import shape,box,LineString,Polygon,Point
from shapely.ops import unary_union,transform
Image.MAX_IMAGE_PIXELS=None
im=Image.open('geo/NE1_HR_LC_SR_W.tif');rw,rh=im.size;px=rw/360
LO0,LO1,LA0,LA1=-25,85,-5,62
R=np.asarray(im.crop((int((LO0+180)*px),int((90-LA1)*px),int((LO1+180)*px),int((90-LA0)*px))).convert('RGB')).copy()
def P(g,ss=1):return [((a-LO0)*px,(LA1-b)*px) for a,b in g.coords]
# the modern reservoir behind the Aswan dam is painted out
L=[shape(f['geometry']) for f in json.load(open('geo/ne_10m_lakes.geojson'))['features'] if f['geometry']]
m=Image.new('L',(R.shape[1],R.shape[0]));d=ImageDraw.Draw(m);n=0
for g in L:
    if g.intersects(box(29,20.5,34,24.2)):
        for p in getattr(g,'geoms',[g]):d.polygon(P(p.exterior),fill=255);n+=1
m=cv2.dilate(np.asarray(m),np.ones((7,7)));y,x=np.where(m);b=np.s_[y.min()-30:y.max()+30,x.min()-30:x.max()+30];R[b]=cv2.inpaint(R[b].copy(),m[b],9,cv2.INPAINT_TELEA);print('lakes',n)
T=Transformer.from_crs(4326,'+proj=laea +lat_0=27 +lon_0=31 +R=6371000 +units=km',always_xy=True)
fw=lambda g:transform(lambda x,y,z=None:T.transform(x,y),g)
def relief(x0,y1,w,h,res):
    out=np.zeros((h,w,3),np.uint8)
    for a in range(0,h,512):
        b=min(h,a+512);X,Y=np.meshgrid(x0+(np.arange(w)+.5)*res,y1-(np.arange(a,b)+.5)*res);lo,la=T.transform(X,Y,direction='INVERSE')
        out[a:b]=cv2.remap(R,((lo-LO0)*px-.5).astype(np.float32),((LA1-la)*px-.5).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return out
clip=box(-24,-4,84,61)
land=[]
for f in json.load(open('geo/ne_10m_land.geojson'))['features']:
    g=shape(f['geometry']).buffer(0).intersection(clip)
    for p in getattr(g,'geoms',[g]):
        if p.geom_type=='Polygon' and p.area>.002:land.append(fw(p.segmentize(.4)))
def mask(ps,x0,y1,w,h,res,ss=2):
    m=Image.new('L',(w*ss,h*ss));d=ImageDraw.Draw(m);q=lambda r:[((a-x0)/res*ss,(y1-b)/res*ss) for a,b in r.coords]
    for p in ps:
        for e in getattr(p,'geoms',[p]):
            d.polygon(q(e.exterior),fill=255)
            for i in e.interiors:d.polygon(q(i),fill=0)
    return np.asarray(m.resize((w,h),Image.BOX))
# river
riv=[]
for f in json.load(open('geo/ne_10m_rivers_lake_centerlines.geojson'))['features']:
    if f['geometry'] and (f['properties'].get('name') or '') in('Nile','Damietta Branch','Rosetta Branch','Nile, Damietta Branch','Nile, Rosetta Branch','El Bahr el Azraq','Blue Nile','White Nile','El Bahr el Abyad','Albert Nile','Victoria Nile') or (f['geometry'] and shape(f['geometry']).intersects(box(29.8,29.5,32.5,31.6))):
        g=shape(f['geometry']);print(f['properties'].get('name'),[round(v,1) for v in g.bounds]);riv+=[] if 'anal' in (f['properties'].get('name') or '') else list(getattr(g,'geoms',[g]))
RV=[np.array(fw(r).coords)[:,:2] for r in riv]
egy=box(28,24.0,34,31.8)
val=unary_union([fw(r.intersection(box(29,24.0,34,30.05))).buffer(13) for r in riv if r.intersects(box(29,24.0,34,30.05))])
delta=fw(Polygon([(31.2,29.95),(30.85,30.25),(30.45,30.6),(30.1,30.95),(29.9,31.2),(30.4,31.5),(31.1,31.65),(31.9,31.6),(32.4,31.3),(32.3,30.95),(31.9,30.55),(31.5,30.2)]).segmentize(.05)).intersection(unary_union([p for p in land if p.area>1e5]).buffer(2))
fay=fw(Point(30.75,29.35).buffer(.28));up=unary_union([val,fay]).buffer(3).buffer(-3).difference(delta)
def grade(im,land,x0,y1,res):
    f=im.astype(np.float32)/255;l=f.mean(2,keepdims=True);g=np.clip((l+(f-l)*1.55-.5)*1.3+.40,0,1)*np.array([1.03,.98,.88])
    sea=np.clip((l-.35)*1.6,0,1)*np.array([.10,.36,.52])+np.array([.012,.10,.21]);m=land[...,None].astype(np.float32)/255
    h,w=land.shape;gm=mask([up,delta],x0,y1,w,h,res,1);gm=cv2.GaussianBlur(gm,(0,0),5/res)[...,None]/255*.8
    g=g*(1-gm)+(np.array([.16,.36,.13])*(.55+l*.75))*gm
    return np.clip((g*.84*m+sea*(1-m))*255,0,255).astype(np.uint8)
G=[]
for x0,y0,x1,y1,res in((-4300,-2700,4300,3300,2.0),(-1150,-900,1250,950,.62)):
    w=int((x1-x0)/res);h=int((y1-y0)/res);G.append(dict(x0=x0,y1=y1,res=res,im=grade(relief(x0,y1,w,h,res),mask(land,x0,y1,w,h,res,1),x0,y1,res)));print(G[-1]['im'].shape)
PC={}
for k,g in dict(UP=up,LOW=delta,ALL=unary_union([up,delta.buffer(.6)]),CRETE=unary_union([p for p in land if p.contains(Point(T.transform(24.9,35.2)))])).items():
    a0,b0,a1,b1=g.bounds;a0-=10;b1+=10;res=.5;w=int((a1-a0+10)/res);h=int((b1-b0+10)/res);m=mask([g],a0,b1,w,h,res);l=relief(a0,b1,w,h,res).astype(np.float32).mean(2);l=l/l[m>128].mean();hp=l/cv2.GaussianBlur(l,(0,0),60)
    c=g.representative_point();PC[k]=dict(x0=a0,y1=b1,res=res,m=m,l=np.clip((.7*hp+.3*l)*128,0,255).astype(np.uint8),c=np.array([g.centroid.x,g.centroid.y]));print(k,m.shape,PC[k]['c'].round())
pickle.dump((G,PC,RV),open('geo/tex.pkl','wb'),4)
cv2.imwrite('tmp/g1.jpg',cv2.resize(G[1]['im'][...,::-1],None,fx=.35,fy=.35,interpolation=cv2.INTER_AREA))
