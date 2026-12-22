import json,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from pyproj import Transformer
from shapely.geometry import shape,box
from shapely.ops import unary_union
Image.MAX_IMAGE_PIXELS=None
import glob
R=np.asarray(Image.open(glob.glob('r/**/*.tif',recursive=True)[0]).convert('RGB'))
W,H=1500,740;S=2;w,h=W*S,H*S;res=11e6/w
T=Transformer.from_crs(4326,'+proj=laea +lat_0=58 +lon_0=82 +R=6371000',always_xy=True)
xx,yy=np.meshgrid((np.arange(w)-w/2)*res,-(np.arange(h)-h*.58)*res)
lo,la=T.transform(xx,yy,direction='INVERSE')
rh,rw=R.shape[:2]
base=R[np.clip(((90-la)/180*rh).astype(int),0,rh-1),((lo+180)/360*rw).astype(int)%rw].astype(np.uint8)
C={f['properties']['ADM0_A3']:shape(f['geometry']).buffer(0) for f in json.load(open('c.json'))['features']}
SU='RUS UKR BLR MDA EST LVA LTU GEO ARM AZE KAZ UZB TKM KGZ TJK'.split()
cr=box(32.3,44.2,36.65,46.15);k=C['RUS'].intersection(cr);C['UKR']=C['UKR'].union(k);C['RUS']=C['RUS'].difference(cr)
col=dict(zip(SU,['#d8362f','#ffd23c','#3fae5a','#8b5cf6','#2f8df0','#b0305c','#f5a623','#f4f4f4','#ff7a2f','#19b5b0','#34c0f0','#2fbf71','#9b6bff','#ff5c8a','#c0e040']))
def pts(r):
  r=np.array(r.segmentize(.5).coords);x,y=T.transform(r[:,0],r[:,1]);return [(a/res+w/2,h*.58-b/res) for a,b in zip(x,y)]
def mask(g):
  m=Image.new('L',(w,h));d=ImageDraw.Draw(m)
  for p in getattr(g,'geoms',[g]):
    if p.geom_type!='Polygon':continue
    d.polygon(pts(p.exterior),fill=255)
    for i in p.interiors:d.polygon(pts(i),fill=0)
  return m
sea=Image.fromarray(base).point(lambda v:int(v*.62))
def out(n,parts):
  im=sea.copy();U=Image.new('L',(w,h))
  for m,_ in parts:U.paste(255,mask=m)
  for i in range(26,0,-2):im.paste((40,10,10),(0,i),U)   # slab side
  lum=Image.fromarray(base).convert('L').point(lambda v:min(255,int(v*1.08)))
  for m,c in parts:
    f=Image.composite(Image.new('RGB',(w,h),c),Image.fromarray(base),Image.new('L',(w,h),190))
    from PIL import ImageChops
    f=ImageChops.multiply(f,Image.merge('RGB',[lum]*3)).point(lambda v:min(255,int(v*1.2)))
    im.paste(f,mask=m)
    e=ImageChops.subtract(m,m.filter(ImageFilter.MinFilter(7)));im.paste((255,255,255),mask=e)
  im.resize((W,H),Image.LANCZOS).save(n,quality=92)
# close the 180 meridian / tiny coastal gaps in the union
allu=unary_union([C[k].buffer(.02) for k in SU])
out('ussr-1.jpg',[(mask(allu),'#d8201c')])
out('ussr-2.jpg',[(mask(C[k]),col[k]) for k in SU])
