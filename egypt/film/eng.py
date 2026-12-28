"""Drawing engine for the 1920x1080 long video: true perspective relief map, photos with depth parallax, text, particles."""
import json,os,math,pickle,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from pyproj import Transformer
cv2.setNumThreads(1);cv2.ocl.setUseOpenCL(False)
W,H,FPS=1920,1080,30;f_=1700.;CX,CY=960.,560.
T=Transformer.from_crs(4326,'+proj=laea +lat_0=27 +lon_0=31 +R=6371000 +units=km',always_xy=True)
ll=lambda lo,la:np.array(T.transform(lo,la))
ease=lambda x:(lambda u:u*u*(3-2*u))(min(1,max(0,x)));lerp=lambda a,b,u:a+(b-a)*u;clamp=lambda x,a=0,b=1:min(b,max(a,x))
def back(x):
    x=min(1,max(0,x));c=1.4;return 1+(c+1)*(x-1)**3+c*(x-1)**2
GOLD=(255,206,84);WHITE=(255,255,255);NAVY=(11,18,36);RED=(214,58,44);BLUE=(79,190,255);SAND=(236,205,150)
rs=np.random.RandomState(5)
def mips(im):
    o=[im]
    while min(o[-1].shape[:2])>200 and len(o)<4:o.append(cv2.resize(o[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return o
G=PC=RV=None
def load_geo():
    global G,PC,RV
    G,PC,RV=pickle.load(open('geo/tex.pkl','rb'))
    for i,g in enumerate(G):
        g['im']=cv2.LUT(g['im'],np.clip(255*(np.arange(256)/255.)**1.22*.97,0,255).astype(np.uint8));g['mip']=mips(g['im']);h,w=g['im'].shape[:2];e=min(h,w)//8;a=np.zeros((h//8,w//8),np.uint8);a[e//8:-e//8,e//8:-e//8]=255;a=cv2.GaussianBlur(a,(0,0),e/8/3)
        g['a']=a if i else np.full_like(a,255);del g['im']
    for p in PC.values():
        M=mips(p['m']);L=mips(p['l']);p['mip']=[np.dstack([l,m,cv2.GaussianBlur(cv2.subtract(m,cv2.erode(m,np.ones((5,5),np.uint8))),(0,0),.7)]) for l,m in zip(L,M)];s=M[-1]
        p['sh']=(cv2.copyMakeBorder(s,40,40,40,40,cv2.BORDER_CONSTANT),40,2**(len(M)-1))
class Cam:
    def __init__(s,x,y,d,pitch,yaw):
        p,q=math.radians(pitch),math.radians(yaw)
        s.F=np.array([math.sin(q)*math.cos(p),math.cos(q)*math.cos(p),-math.sin(p)]);s.R=np.array([math.cos(q),-math.sin(q),0.]);s.U=np.cross(s.R,s.F)
        s.pos=np.array([x,y,0.])-s.F*d;s.d=d;s.cx=CX;s.cy=CY;s.kpp=d/f_
    def pr(s,P):
        v=np.atleast_2d(P)-s.pos;z=v@s.F;z=np.where(z<1,1,z);return np.stack([s.cx+f_*(v@s.R)/z,s.cy-f_*(v@s.U)/z],1),z
    def H(s,z,x0,y1,res,dx=0,dy=0):
        K=np.array([[f_,0,s.cx],[0,f_,s.cy],[0,0,1.]]);A=np.stack([s.R,-s.U,s.F]);t=np.array([0,0,z])-s.pos
        return K@np.stack([A[:,0],A[:,1],A@t],1)@np.array([[res,0,x0+dx+res/2],[0,-res,y1+dy-res/2],[0,0,1.]])
def lvl(c,res,n):return int(min(n-1,max(0,round(math.log2(max(1e-6,c.kpp/res))-.1))))
YY,XX=np.mgrid[0:H//8,0:W//8].astype(np.float32);XX=XX*8+4;YY=YY*8+4
def noise(n,cut=.56,k=3.2,s=1):
    a=np.zeros((n,n),np.float32)
    for o,q in enumerate((4,8,16,32,64,128)):a+=cv2.resize(rs.rand(q*s,q*s).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC)*.55**o
    a=(a-a.min())/np.ptp(a);return (np.clip((a-cut)*k,0,1)*255).astype(np.uint8)
_e=np.clip((1-np.abs(np.linspace(-1,1,1024)))/.25,0,1);CLOUD=(cv2.GaussianBlur(noise(1024),(0,0),1.5)*_e[:,None]*_e[None]).astype(np.uint8)
def over(im,col,a):
    x,y,w,h=cv2.boundingRect(a)
    if not w:return
    s=np.s_[y:y+h,x:x+w];al=cv2.merge([a[s]]*3);src=col[s] if isinstance(col,np.ndarray) else np.full((h,w,3),col,np.uint8)
    im[s]=cv2.add(cv2.multiply(src,al,scale=1/255),cv2.multiply(im[s],255-al,scale=1/255))
def ground(c,t):
    dx=(XX-c.cx)/f_;dy=-(YY-c.cy)/f_;D=c.F[None,None]+dx[...,None]*c.R+dy[...,None]*c.U;dz=D[...,2];hit=dz<-1e-3
    s=np.where(hit,-c.pos[2]/np.where(hit,dz,-1),1e9);el=np.degrees(np.arctan2(dz,np.hypot(D[...,0],D[...,1])))
    hz=np.clip((s/c.d-1.7)/2.4,0,1);hz[~hit]=1;hz=hz*hz*(3-2*hz);glow=np.exp(-np.clip(el+2,0,90)/7)[...,None];sky=np.array([40,84,140])*(1-glow)+np.array([238,206,160])*glow
    im=np.zeros((H,W,3),np.uint8)
    for i,g in enumerate(G):
        if i and c.kpp>2.4:break
        l=lvl(c,g['res'],len(g['mip']));Hm=c.H(0,g['x0'],g['y1'],g['res']*2**l);b=cv2.warpPerspective(g['mip'][l],Hm,(W,H),flags=cv2.INTER_LINEAR)
        if i==0:im=b
        else:over(im,b,cv2.warpPerspective(g['a'],c.H(0,g['x0'],g['y1'],g['res']*8),(W,H),flags=cv2.INTER_LINEAR))
    up=lambda q:cv2.resize(q.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)
    ha=(up(hz)*255).astype(np.uint8);sk=up(sky).astype(np.uint8);over(im,sk,ha);return im,ha,sk
def shadow(im,c,S):
    A=np.zeros((H//4,W//4),np.uint8);q=np.diag([.25,.25,1.])
    for k,s in S.items():
        z=s['z']+s['h']
        if z<1:continue
        m,pad,f=PC[k]['sh'];r=PC[k]['res']*f;A=cv2.max(A,cv2.warpPerspective(m,q@c.H(0,PC[k]['x0']-pad*r,PC[k]['y1']+pad*r,r,s['dx']+z*.8,s['dy']-z*.8),(W//4,H//4)))
    over(im,(20,14,10),cv2.multiply(cv2.resize(cv2.GaussianBlur(A,(0,0),4),(W,H)),.6))
LUT=np.clip(128*(np.arange(256)/128.)**2.0,0,255).astype(np.uint8)
def slab(im,c,k,s):
    p=PC[k];l=lvl(c,p['res'],len(p['mip']));r=p['res']*2**l;tx=p['mip'][l];mk=tx[...,1];o=s.get('a',1.)
    ctr=np.array([[p['c'][0]+s['dx'],p['c'][1]+s['dy'],s['z']]]);e=np.array([[0,0,s['h']]])
    if s['h']>.5 and o>.98:
        a,_=c.pr(ctr);b,_=c.pr(ctr+e);n=int(min(34,max(3,np.hypot(*(b-a)[0])/2.2)))
        for i in range(n):
            u=i/n;q=.28+.34*u;over(im,tuple(int(v*q) for v in s['col']),cv2.warpPerspective(mk,c.H(s['z']+s['h']*u,p['x0'],p['y1'],r,s['dx'],s['dy']),(W,H),flags=cv2.INTER_LINEAR))
    w=cv2.warpPerspective(tx,c.H(s['z']+s['h'],p['x0'],p['y1'],r,s['dx'],s['dy']),(W,H),flags=cv2.INTER_LINEAR);x,y,ww,hh=cv2.boundingRect(w[...,1])
    if not ww:return
    sl=np.s_[y:y+hh,x:x+ww];L=LUT[w[sl][...,0]];lit=cv2.merge([cv2.multiply(L,v/128.) for v in s['col']])
    if s.get('sheen') is not None:g=np.exp(-(((XX+YY*.55)-s['sheen'])/150)**2)*70;lit=cv2.add(lit,cv2.merge([cv2.resize(g,(W,H))[sl].astype(np.uint8)]*3))
    sub=im[sl];al=cv2.merge([cv2.multiply(w[sl][...,1],o)]*3);sub[:]=cv2.add(cv2.multiply(lit,al,scale=1/255),cv2.multiply(sub,255-al,scale=1/255))
    g=cv2.merge([cv2.multiply(w[sl][...,2],.9*o)]*3);sub[:]=cv2.add(g,cv2.multiply(sub,255-g,scale=1/255))
def glowadd(im,lay,s=14,k=1.):
    b=cv2.resize(cv2.GaussianBlur(cv2.resize(lay,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),s/4),(W,H));im[:]=cv2.add(im,cv2.add(cv2.multiply(b,1.6*k),cv2.multiply(lay,k)))
def SL(col,h=30,z=0,dx=0,dy=0,**o):return dict(col=col,z=z,h=h,dx=dx,dy=dy,**o)
# ---------- text
FN=lambda n,s:ImageFont.truetype('fonts/'+n,s);TC={};XB,SB,HI,CZ='Montserrat-ExtraBold.ttf','Montserrat-SemiBold.ttf','NotoSansEgyptianHieroglyphs-Regular.ttf','Cinzel%5Bwght%5D.ttf'
def txt(s,size,fill=WHITE,st=6,font=XB,sfill=(10,12,22)):
    k=(s,size,fill,st,font,sfill)
    if k not in TC:
        f=FN(font,size)
        if font==CZ:f.set_variation_by_axes([800])
        x0,y0,x1,y1=f.getbbox(s,stroke_width=st);pad=int(size*.35)+14;im=Image.new('L',(int(x1-x0)+2*pad,int(y1-y0)+2*pad));ImageDraw.Draw(im).text((pad-x0,pad-y0+size*.04),s,font=f,fill=255,stroke_width=st)
        sh=cv2.GaussianBlur(np.asarray(im),(0,0),max(3,size*.07));o=np.zeros((*sh.shape,4),np.uint8);o[...,:3]=sfill;o[...,3]=cv2.multiply(sh,.8);o=Image.fromarray(o)
        tl=Image.new('RGBA',o.size,sfill+(0,));d=ImageDraw.Draw(tl);d.text((pad-x0,pad-y0),s,font=f,fill=fill,stroke_width=st,stroke_fill=sfill);o.alpha_composite(tl);TC[k]=np.asarray(o)
        if len(TC)>400:TC.pop(next(iter(TC)))
    return TC[k]
def put(im,t,x,y,sc=1.,a=1.,anchor='mm'):
    if a<=.01 or sc<=.03:return
    if abs(sc-1)>.004:t=cv2.resize(t,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR)
    h,w=t.shape[:2];x=int(round(x-(w/2 if anchor[0]=='m' else 0 if anchor[0]=='l' else w)));y=int(round(y-h/2));x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    q=t[y0-y:y1-y,x0-x:x1-x];al=cv2.merge([cv2.multiply(q[...,3],a)]*3);r=im[y0:y1,x0:x1];r[:]=cv2.add(cv2.multiply(q[...,:3].copy(),al,scale=1/255),cv2.multiply(r,255-al,scale=1/255))
def rect(im,x0,y0,x1,y1,col,a=1.):
    x0,y0,x1,y1=[int(v) for v in(max(0,x0),max(0,y0),min(W,x1),min(H,y1))]
    if x1>x0 and y1>y0:r=im[y0:y1,x0:x1];r[:]=cv2.addWeighted(np.full_like(r,col),a,r,1-a,0)
GR=np.zeros((H,W),np.uint8);GR[:]=(np.clip((np.linspace(0,1,H)-.55)/.45,0,1)**1.3*215).astype(np.uint8)[:,None]
def low(im,big,sub,s,end,col=GOLD):
    """lower-left caption: gold bar, big line, small line"""
    u=ease(s/.35)*ease((end-s)/.2)
    if u<=0:return
    over(im,(6,8,16),cv2.multiply(GR,u*.8));y=912 if sub else 950;o=int((1-ease(s/.45))*-60)
    rect(im,104,y-46,112,y-46+int((146 if sub else 92)*ease(s/.4)),col,u);sz=84 if len(big)<22 else 68 if len(big)<32 else 56
    t=txt(big,sz,WHITE,4);p=int(sz*.35)+14;put(im,t,134-p+o,y,1,u,'lm')
    if sub:t=txt(sub,38,col,3,SB);put(im,t,136-27+o,y+72,1,u*ease((s-.15)/.3),'lm')
def big(im,s_,sub,s,end,y=470,col=GOLD,size=None,x=W/2,font=XB):
    """centre title that pops in"""
    u=s/.32
    if u<=0:return
    k=ease((end-s)/.18);put(im,txt(s_,size or (210 if len(s_)<8 else 160 if len(s_)<14 else 118),col,8,font),x,y,.6+.4*back(u)+.012*s,min(1,u*2)*k)
    if sub:put(im,txt(sub,58,WHITE,5),x,y+138,1,ease((s-.2)/.25)*k)
def tag(im,s_,s,end):
    """date chip, upper left"""
    u=ease(s/.3)*ease((end-s)/.2)
    if u<=0:return
    t=txt(s_,46,(24,18,8),0,XB,(255,206,84));f=FN(XB,46);w=int(f.getlength(s_));x=96-int((1-u)*80);rect(im,x,78,x+w+52,150,GOLD,u);q=Image.new('RGBA',(w+60,90),(0,0,0,0));ImageDraw.Draw(q).text((26,45),s_,font=f,fill=(24,18,8),anchor='lm');put(im,np.asarray(q),x,114,1,u,'lm')
# ---------- photos with depth
PH={};PADQ=4
def ph(k):
    if k not in PH:
        if len(PH)>5:PH.pop(next(iter(PH)))
        if not os.path.exists(f'pics/{k}.npz') and os.environ.get('TEST'):PH[k]=(np.full((1300,2300,3),60,np.uint8),np.zeros((325,575),np.float32));return PH[k]
        z=np.load(f'pics/{k}.npz');PH[k]=(z['im'],z['d'])
    return PH[k]
qy,qx=np.mgrid[0:H//PADQ,0:W//PADQ].astype(np.float32);qx=qx*PADQ+PADQ/2-W/2;qy=qy*PADQ+PADQ/2-H/2
def photo(k,u,x=(.5,.5),y=(.5,.5),z=(1.,1.1),par=1.,sway=(1,.25)):
    """camera centre x,y as fractions; z: 1 = the picture just covers the frame; par: depth strength"""
    a,d=ph(k);h,w=a.shape[:2];e=u*.75+ease(u)*.25;Z=lerp(*z,e)*max(W/w,H/h);X=lerp(*x,e)*w;Y=lerp(*y,e)*h;hw,hh=W/2/Z,H/2/Z;X=min(w-hw,max(hw,X));Y=min(h-hh,max(hh,Y))
    sx=X+qx/Z;sy=Y+qy/Z;q=d.shape[1]/w;D=cv2.remap(d,sx*q-.5,sy*q-.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    o=(e-.5)*2;m=par*(D-.45);amp=34/Z;sx=sx-m*o*amp*sway[0]-m*(qx/Z)*.07*(o+1)/2;sy=sy-m*o*amp*sway[1]-m*(qy/Z)*.07*(o+1)/2
    return cv2.remap(a,cv2.resize(sx,(W,H),interpolation=cv2.INTER_LINEAR),cv2.resize(sy,(W,H),interpolation=cv2.INTER_LINEAR),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
FL=[(rs.uniform(0,W),rs.uniform(0,H),rs.uniform(.25,1),rs.uniform(0,6.3)) for _ in range(150)]
def flakes(im,t,kind='dust',n=80):
    L=np.zeros((H//2,W//2,3),np.uint8)
    for x,y,z,p in FL[:n]:
        if kind=='ember':X=(x+34*math.sin(t*1.3+p))%W;Y=(y-170*t*z)%H;v=.5+.5*math.sin(t*5+p);col=(int(255*v),int(150*v),int(50*v));r=z*1.7
        elif kind=='star':X,Y=x,(y*.55);v=.35+.35*math.sin(t*2.2+p);col=(int(220*v),int(228*v),int(255*v));r=z*1.1
        else:X=(x+26*t*z+16*math.sin(t*.8+p))%W;Y=(y-20*t*z+10*math.sin(t*.7+p))%H;v=.22+.2*math.sin(t*1.3+p);col=(int(255*v),int(228*v),int(180*v));r=z*2.0
        cv2.circle(L,(int(X*8/2),int(Y*8/2)),int(r*8),col,-1,cv2.LINE_AA,3)
    return cv2.add(im,cv2.resize(cv2.GaussianBlur(L,(0,0),.9),(W,H)))
v=1-.42*np.clip((np.hypot((XX-W/2)/W*1.05,(YY-H/2)/H*1.05)-.38)/.42,0,1);VIG=cv2.merge([cv2.resize((v*255).astype(np.uint8),(W,H))]*3)
def rays(im,t,k=.35):
    """soft light shafts sliding across"""
    a=np.zeros((H//8,W//8),np.float32);q=XX*.8+YY*.62
    for i,(o,w) in enumerate(((200,90),(620,60),(980,130),(1500,70))):a+=np.exp(-((q-o-26*t*(1+.3*i))/w)**2)
    a*=np.clip(1.1-YY/H,0,1);return cv2.add(im,cv2.resize((np.clip(a,0,1)[...,None]*np.array([255,214,150])*k*.2).astype(np.uint8),(W,H)))
