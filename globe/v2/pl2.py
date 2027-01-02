"""What If Planets Replaced the Moon, v2: night photos with people, planets at one true scale per shot (small Moon beside them)."""
import numpy as np,cv2,json,sys,math,functools
from PIL import Image
from ui import *
import sky as K
W,H=1080,1920
T=json.load(open('timing.json'))['planets'];S=T['s'];A=[s['a']-.1 for s in S];B=[s['b'] for s in S];TOT=T['total'];CP=caps(S)
rng=np.random.RandomState(4)
TX=lambda n:K.rd(f'/tmp/w/px/{n}.jpg')
moontex=cv2.resize(TX('moon'),(4096,2048),interpolation=cv2.INTER_AREA)
def moon(N):
    d=K.sphere(moontex,N,lon=-.0,sun=(-.45,.25,.85),limb=.1);d[...,:3]=np.clip(d[...,:3]**1.15*1.25,0,1.0);return d
def sat(N,m,tilt=.5,inc=.36):
    """ball diameter for Moon diameter m, rings true size; canvas N"""
    R=34.7*m/2;r=(np.arange(N)+.5)-N/2;X,Y=np.meshgrid(r,-r);c,s=math.cos(tilt),math.sin(tilt);x=(X*c+Y*s)/R;y=(-X*s+Y*c)/R
    d=int(R*2);b=K.sphere(TX('saturn'),d,lon=.5,tilt=0,sun=(-.55,.3,.8),limb=.45,gain=1.1);
    mp=((x+1)*d/2-.5).astype('f4'),((1-y/.91)*d/2-.5).astype('f4');ball=cv2.remap(b,*mp,cv2.INTER_LINEAR,borderValue=0)
    si=math.sin(inc);q=np.hypot(x,y/si)
    prof=np.interp(q,[1.11,1.236,1.238,1.3,1.5,1.524,1.526,1.7,1.9,1.95,1.951,2.025,2.027,2.1,2.205,2.214,2.216,2.267,2.27],[0,.05,.16,.2,.28,.3,.75,.95,1.,.9,.08,.1,.62,.66,.6,.05,.55,.5,0])
    tx=np.interp(q,np.linspace(1.1,2.3,900),cv2.GaussianBlur((rng.rand(900,1)).astype('f4'),(1,0+7),1.6)[:,0]);prof=prof*(.72+.56*tx)
    sh=((x+ .55*np.abs(y/si)*0)**2+(y)**2<1)&(y>0)        # behind the ball
    L=np.array([-.55,.3,.8]);back=(y>0)
    # planet's shadow on the far part of the ring (light from the left and front)
    zz=-y/math.tan(inc);Ls=np.array([-.62,.33,.72]);Ls/=np.linalg.norm(Ls);pl=x*Ls[0]+y*Ls[1]+zz*Ls[2];ds=np.sqrt(np.maximum(0,x*x+y*y+zz*zz-pl*pl));sd=np.clip((1.02-ds)/.06,0,1)*(pl<0)*(q>1)
    col=np.array([.62,.78,.92]);rg=prof[...,None]*col*(1-.94*sd[...,None])*1.02;ra=np.clip(prof*1.15,0,1)
    front=(y<0)
    o=np.dstack([rg*1.,ra]).astype('f4')
    out=np.where(front[...,None],ball*(1-o[...,3:])+o,o*(1-ball[...,3:])+ball)
    # ring shadow line on the ball
    w=np.hypot(x,(y+.13)/si*1.0);rs=np.interp(w,[1.5,1.53,1.94,1.95,2.03,2.2,2.27],[0,.6,.7,.1,.45,.4,0])*(y<0.05)*(ball[...,3]>0)*(1-np.clip(ra*front,0,1))
    out[...,:3]*=(1-.75*rs*ball[...,3])[...,None]
    return out.astype('f4')
# ---------- one photo scene
class Scene:
    def __init__(s,path,mask=None,zoom=1.,ox=0,oy=0,gam=.85,water=None,wheel=None,baked=None,hz=None,thr=.05,den=True,holes=900,flat=0,halo=7,halot=.03):
        im=np.asarray(Image.open(path).convert('RGB'))[...,::-1]
        if den:
            im=cv2.fastNlMeansDenoisingColored(im.copy(),None,3,8,5,15);f=im.astype('f4');l=f.max(2);loc=cv2.GaussianBlur(np.abs(l-cv2.GaussianBlur(l,(0,0),5)),(0,0),5);w_=np.clip((26-loc)/18,0,1)*np.clip((60-cv2.GaussianBlur(l,(0,0),4))/40,0,1)
            g5=cv2.bilateralFilter(f,13,18,6);g5=cv2.bilateralFilter(g5,13,14,6);im=np.clip(f*(1-w_[...,None])+g5*w_[...,None],0,255)
        im=im.astype('f4')/255;m=K.sky_mask(im,thr)
        n,l,stt,_=cv2.connectedComponentsWithStats((m<.5).astype('u1'));
        for i in range(1,n):
            if stt[i,4]<holes and stt[i,1]>2:m[l==i]=1
        if flat:m[:flat]=1
        md=np.median(im,1)[:,None];ds=cv2.GaussianBlur(np.abs(im-md),(0,0),.8).max(2);near=cv2.dilate(m,np.ones((halo*2+1,halo*2+1)));m=np.maximum(m,((near>0)&(ds<halot)).astype('f4'));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3)))
        if baked:
            x,y,r=baked;q=np.zeros_like(m);cv2.circle(q,(x,y),r,1,-1);med=np.median(im,1)[:,None];im=np.where(q[...,None]>0,np.broadcast_to(med,im.shape),im).astype('f4');m=np.maximum(m,q)
            f=cv2.GaussianBlur(q,(0,0),6)[...,None];im=im*(1-f)+cv2.GaussianBlur(im,(0,0),14)*f
        h,w=im.shape[:2];k=H/h*1.1*zoom;nw,nh=int(w*k),int(h*k)
        U=cv2.resize(im,(nw,nh),interpolation=cv2.INTER_LANCZOS4);U=np.clip(U+.55*(U-cv2.GaussianBlur(U,(0,0),2.2)),0,1)
        M=cv2.resize(m,(nw,nh),interpolation=cv2.INTER_CUBIC);M=np.clip((cv2.GaussianBlur(M,(0,0),1.5)-.3)/.45,0,1)
        if wheel:
            x,y,r=[v*k for v in wheel];yy,xx=np.mgrid[0:nh,0:nw];c=np.clip((r-np.hypot(xx-x,yy-y))/4,0,1);l=cv2.GaussianBlur(U.max(2),(0,0),1);M=np.maximum(M,c*np.clip(1-(l-.2)/.35,0,1))
        s.k=k;s.nw,s.nh=nw,nh;s.ox,s.oy=ox,oy;s.M=M.astype('f4')
        sk=M[...,None];U=np.clip(U,0,1)**gam;l_=cv2.GaussianBlur(U.max(2),(0,0),3);k_=np.clip((.16-l_)/.08,0,1)[...,None]*(1-sk);U=U*(1-.8*k_)+U.mean(2,keepdims=True)*.8*k_;s.sky=U.copy();s.fg=(U*(1-sk)).astype('f4')
        # smooth sky (kills webp banding) + stars
        g=np.median(im[:int(h*.45)],1).astype('f4');yy=np.linspace(0,1,nh);col=np.stack([np.interp(yy,np.linspace(0,.45,len(g)),cv2.GaussianBlur(g[:,None],(1,151),0)[:,0,c]) for c in range(3)],1)
        col=np.clip(col,0,1)**gam;w_=cv2.erode(cv2.resize((M>.9).astype('f4'),(nw//4,nh//4)),np.ones((15,15)));w_=cv2.resize(cv2.GaussianBlur(w_,(0,0),9),(nw,nh))[...,None];s.sky=((s.sky*(1-.8*w_)+.8*w_*col[:,None])*sk).astype('f4')
        st=np.zeros((nh,nw),'f4');n=520;ys=(rng.rand(n)**1.25*nh*.7).astype(int);xs=rng.randint(0,nw,n);st[ys,xs]=rng.rand(n)**4*5+.5;s.star=(cv2.GaussianBlur(st,(0,0),1.05)*1.9*M).astype('f4')
        l=s.fg.max(2);s.lights=np.clip((cv2.GaussianBlur(l,(0,0),1.5)-.55)/.3,0,1).astype('f4')
        s.ph=cv2.resize(rng.rand(nh//14,nw//14).astype('f4'),(nw,nh),interpolation=cv2.INTER_NEAREST)*6.28;s.fr=1.5+2.5*cv2.resize(rng.rand(nh//14,nw//14).astype('f4'),(nw,nh),interpolation=cv2.INTER_NEAREST)
        s.water=water;s.rims={};q=np.random.RandomState(8).rand(256,256).astype('f4');q=cv2.GaussianBlur(np.tile(q,(3,3)),(0,0),1.1)[256:512,256:512];s.nz=(q-q.min())/(q.max()-q.min())
    def rim(s,dx,dy):
        key=(round(dx,1),round(dy,1))
        if key not in s.rims:
            d=4;Q=np.float32([[1,0,-dx*d],[0,1,-dy*d]]);a=cv2.warpAffine(s.M,Q,(s.nw,s.nh));b=cv2.GaussianBlur(s.M,(0,0),9);e=cv2.GaussianBlur(a,(0,0),2.2)*(1-s.M);s.rims[key]=np.clip(e*.9+b*(1-s.M)*.2,0,1)
        return s.rims[key]
    def render(s,t,d,planets,light=0,tint=(1,1,1),glow=.25,rim=.22,zoom=(1.,1.05),exp=1.,skyl=0.,sky2=None):
        """d = shot length; planets=[(disc,x,y)] in screen px. light 0..1 lifts the shadows with the planet's colour"""
        u=t/d;z=lerp(zoom[0],zoom[1],u);tint=np.array(tint,'f4')
        cx=s.nw/2+s.ox;cy=s.nh/2+s.oy
        shx=1.6*math.sin(t*1.9)+.9*math.sin(t*3.1+1);shy=1.4*math.sin(t*2.3+2)
        Q=np.float32([[z,0,W/2-cx*z+shx],[0,z,H/2-cy*z+shy]])
        wp=lambda a,fl=cv2.INTER_LINEAR:cv2.warpAffine(a,Q,(W,H),flags=fl,borderMode=cv2.BORDER_REPLICATE)
        M=wp(s.M)[...,None];s.lastM=M;sky=wp(s.sky)/np.maximum(M,.02);P=np.zeros((H,W,4),'f4')
        for p,x,y in planets:put4(P,p,x,y)
        tw=wp(s.star)[...,None]*(1-P[...,3:]);col=P[...,:3]
        sm=cv2.resize(col,(W//8,H//8),interpolation=cv2.INTER_AREA);gl=cv2.resize(cv2.GaussianBlur(sm,(0,0),11)+.7*cv2.GaussianBlur(sm,(0,0),32),(W,H))
        skyc=sky*(1+skyl)+ (np.array(sky2,'f4')*skyl if sky2 is not None else 0)
        out=(skyc*(1-.35*P[...,3:])+tw+col+gl*glow*(1-.85*P[...,3:]))*M
        fg=wp(s.fg);tk=1+.28*np.sin(t*wp(s.fr,cv2.INTER_NEAREST)+wp(s.ph,cv2.INTER_NEAREST))*wp(s.lights);f=fg*tk[...,None]
        if light>0:f=f+light*(np.clip(f,0,1)**.55*.55)*tint*(1-np.clip(f.max(2,keepdims=True),0,1))
        if s.water:
            y0,x0,x1=s.water;Y0=int((y0*s.k-cy)*z+H/2+shy);n=H-Y0
            if n>20:
                yy=np.arange(n)[:,None]+.5;xx=np.arange(W)[None];dep=yy/n
                nz=s.nz;ss_=7/(1+14*dep**.9);u=(xx/ (700+500*dep)+t*.02);v=yy*ss_/7
                def N2(ox,sp):return cv2.remap(nz,((u*(110)+ox)%256).astype('f4'),(np.broadcast_to(v*8+ox*3+t*sp,u.shape)%256).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
                n1=N2(0,-9);n2=N2(77,-5)
                src=Y0-yy*1.0+(n1-.5)*(8+60*dep);wob=(n2-.5)*(10+95*dep)
                soft=cv2.GaussianBlur(col,(0,0),sigmaX=3,sigmaY=10)
                pr=cv2.remap(soft,(xx+wob).astype('f4'),src.astype('f4'),cv2.INTER_LINEAR,borderValue=0)
                rp=np.clip((n1*.6+n2*.4-.36)/.26,.07,1.15);wm=wp(s.wm)[Y0:,:,None]
                f[Y0:]+=pr*rp[...,None]*wm*(.75-.35*dep[...,None])
        if rim and planets:
            p,x,y=planets[0];vx,vy=x-W/2,y-H*.7;n=math.hypot(vx,vy)+1e-6;r=wp(s.rim(vx/n,vy/n));f=f+r[...,None]*tint*rim*max(.15,light)
        return tone((out+f*(1-M))*exp)
def tone(x):
    x=np.clip(x,0,None);return np.where(x<.7,x,.7+.3*(1-np.exp(-(x-.7)/.3))).astype('f4')
PSC=1.
def put4(P,t,x,y):
    if abs(PSC-1)>.002 and t.shape[0]>120:t=cv2.resize(t,None,fx=PSC,fy=PSC,interpolation=cv2.INTER_LINEAR)
    h,w=t.shape[:2];fx,fy=x-w/2,y-h/2;x0,y0=math.floor(fx),math.floor(fy)
    Q=np.float32([[1,0,fx],[0,1,fy]]);a=cv2.warpAffine(t,Q,(W,H),flags=cv2.INTER_LINEAR);P[:]=P*(1-a[...,3:])+a
def water_mask(s,thr=.16):
    """water = below the horizon row, dark smooth area; people excluded with a hand polygon"""
def lab(im,t,name,sub,y=215,z=130):
    big(im,name,t,.1,y,z);
    if sub:big(im,sub,t,.45,y+z*.98,64,GOLD)
