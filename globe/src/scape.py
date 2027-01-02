"""Real terrain seen from the ground: shift-lens column scanner over elevation tiles, exact water mirror, planets at true angular size in the sky."""
import numpy as np,cv2,math,time
from numba import njit,prange
from geo2 import V
from ui import ss,lerp
RE=6371000.
def nz(n,seed,oct=5,base=8):
    r=np.random.RandomState(seed);o=0
    for k in range(oct):
        q=r.randn(base*2**k,base*2**k).astype(np.float32);q=np.pad(q,2,'wrap');s=n//(base*2**k);q=cv2.resize(q,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)[2*s:-2*s,2*s:-2*s];o=o+q*.5**k
    return (o/o.std()).astype(np.float32)
N1=nz(1024,1);N2=nz(1024,2,6,16);RN=(1-np.abs(nz(1024,5,6,8))).astype(np.float32);RN-=RN.mean()
class Land:
    def __init__(s,n,bump=1.,wl=None):
        lo0,lo1,la0,la1,_,r=V[n];E=np.load(f'p_v_{n}.npy');s.la1,s.lo0,s.r=la1,lo0,r;s.mx=r*111320*math.cos(math.radians((la0+la1)/2));s.my=r*110900;s.wl=wl if wl is not None else -1e4
        E=cv2.GaussianBlur(E,(0,0),.7);h,w=E.shape;gy,gx=np.gradient(E);sl=np.clip(np.hypot(gx/s.mx,gy/s.my),0,1.6);y,x=np.mgrid[0:h,0:w]
        d=RN[(y*3)%1024,(x*3)%1024]*.6+RN[(y*11+300)%1024,(x*11+70)%1024]*.3;dry=E>s.wl+2;s.E=(E+d*sl*bump*min(s.mx,s.my)*.55*dry).astype(np.float32);s.sl=sl
    def xy(s,la,lo):return (lo-s.lo0)/s.r*s.mx,(s.la1-la)/s.r*s.my
@njit(fastmath=True,inline='always')
def B(a,x,y):
    h,w=a.shape
    if x<0 or y<0 or x>=w-1 or y>=h-1:return -500.
    i=int(x);j=int(y);fx=x-i;fy=y-j;return (a[j,i]*(1-fx)+a[j,i+1]*fx)*(1-fy)+(a[j+1,i]*(1-fx)+a[j+1,i+1]*fx)*fy
@njit(parallel=True,fastmath=True)
def scan(E,mx,my,cx,cy,cz,az,k,hy,W,H,tn,tf,wl,flip):
    """column y-buffer. returns T[H,W] horizontal depth, 0 = sky. flip: mirrored camera under the water plane, picture y turned over"""
    T=np.zeros((H,W),np.float32);sa,ca=math.sin(az),math.cos(az)
    for i in prange(W):
        u=(i+.5-W/2)*k;dx=sa+u*ca;dy=-(ca-u*sa);yt=float(H);t=tn;pz=-1e9;pt=t;py=1e9
        while t<tf and yt>0:
            z=B(E,(cx+t*dx)/mx,(cy+t*dy)/my)
            if flip and z<=wl:z=-1e5
            if z<wl:z=wl if not flip else -1e5
            z-=t*t*(1+u*u)/(2*6371000*1.16)
            y=hy-(z-cz)/t/k
            if y<yt:
                j0=max(0,int(math.ceil(y-.5)));j1=min(H,int(math.ceil(yt-.5)))
                for j in range(j0,j1):
                    f=(py-(j+.5))/(py-y) if py<1e8 and py>y else 1.
                    T[j,i]=pt+(t-pt)*min(1.,max(0.,f))
                yt=y
            pt=t;py=y;t*=1.0022 if t>800 else 1.006
    return T
@njit(parallel=True,fastmath=True)
def shade(T,E,mx,my,cx,cy,az,k,wl,L,N1,N2,pal,snow,strata,haze,hd,amb,lc):
    """pal: 0 flat ground, 1 rock, 2 snow (BGR). returns colour + water mask"""
    H,W=T.shape;O=np.zeros((H,W,4),np.float32);sa,ca=math.sin(az),math.cos(az);m=max(mx,my)
    for j in prange(H):
        for i in range(W):
            t=T[j,i]
            if t==0:continue
            u=(i+.5-W/2)*k;x=(cx+t*(sa+u*ca))/mx;y=(cy-t*(ca-u*sa))/my;z=B(E,x,y)
            if z<=wl+.3:O[j,i,3]=1;continue
            s=max(1.,t*k/m*1.2);gx=(B(E,x+s,y)-B(E,x-s,y))/(2*s*mx);gy=(B(E,x,y+s)-B(E,x,y-s))/(2*s*my)
            # fine bump noise, fades with distance
            X=x*mx;Y=y*my;q=min(1.,2.5/(t*k+.2));nu=int(X*.9)&1023;nv=int((Y+z*1.3)*.9)&1023
            b=N2[nv,nu]*q;b2=N2[int((Y+z)*.13)&1023,int(X*.13)&1023]
            sl=math.sqrt(gx*gx+gy*gy);gx+=(b*.16+b2*.10)*(.3+sl);gy+=(N1[nv,nu]*q*.16-b2*.08)*(.3+sl)
            n=1/math.sqrt(1+gx*gx+gy*gy);d=(-gx*L[0]-gy*L[1]+L[2])*n
            sh=1.
            if d>0:
                for a in range(1,26):
                    w=m*1.5*1.27**a;g=z+w*L[2]-B(E,x+w*L[0]/mx,y+w*L[1]/my);sh=min(sh,max(0.,1+g/(.05*w+2)))
                    if sh<=0:break
            d=max(0.,d)*sh;big=N1[int(Y*.011)&1023,int(X*.011)&1023]
            r=min(1.,max(0.,(sl-.45+.12*big)/.35));sn=0.
            if snow<9000:sn=min(1.,max(0.,(z-snow+160*big)/260))*min(1.,max(0.,(1.75-sl+.25*b2)/.5))
            sb=0.
            if strata>0:sb=.5*math.sin(z/strata*6.283+.8*big)+.32*math.sin(z/strata*15.1+1.3)+.2*math.sin(z/strata*37+b2)
            f=math.exp(-t/hd)
            sky=.55+.45*n
            for c in range(3):
                a=pal[0,c]*(1-r)+pal[1,c]*r*(1+.28*sb*(1.,.8,.55)[c]);a*=1+.13*big+.10*b;a=a*(1-sn)+pal[2,c]*sn
                v=a*(amb[c]*sky+lc[c]*d);O[j,i,c]=v*f+haze[c]*(1-f)
    return O
def globe(tex,lon,tilt,lsun,rad,W,H,x,y,roll=0.,limb=.5,gamma=1.):
    """orthographic textured ball with terminator, antialiased. returns premultiplied BGR + alpha(disc) + lit, on its own box"""
    n=int(rad*2+6);s=2 if n<500 else 1;m=n*s;yy,xx=np.mgrid[0:m,0:m].astype(np.float32);fx,fy=x-math.floor(x),y-math.floor(y);X=((xx+.5)/s-n/2-fx)/rad;Y=-((yy+.5)/s-n/2-fy)/rad
    c,si=math.cos(roll),math.sin(roll);Xr=X*c+Y*si;Yr=-X*si+Y*c;r2=X*X+Y*Y;Z=np.sqrt(np.clip(1-r2,0,1));ct,st=math.cos(tilt),math.sin(tilt);P=Yr*ct+Z*st;Q=-Yr*st+Z*ct
    la=np.arcsin(np.clip(P,-1,1));lo=np.arctan2(Xr,Q)+lon;h,w=tex.shape[:2];t=cv2.remap(tex,((lo/(2*math.pi))%1*w).astype(np.float32),((.5-la/math.pi)*h).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    l=np.clip(X*lsun[0]+Y*lsun[1]+Z*lsun[2],0,1)**.75*(1-limb*(1-Z));a=np.clip((1-np.sqrt(r2))*rad*s+.5,0,1);o=np.dstack([t*(l*a)[...,None],a])
    return cv2.resize(o,(n,n),interpolation=cv2.INTER_AREA) if s>1 else o
def paste(sky,o,x,y,day,ex=1.):
    """planet light adds to the air light; the dark side keeps the sky colour but hides the stars"""
    n=o.shape[0];x0,y0=math.floor(x)-n//2,math.floor(y)-n//2;H,W=sky.shape[:2];a0,b0,a1,b1=max(0,-x0),max(0,-y0),min(n,W-x0),min(n,H-y0)
    if a1<=a0 or b1<=b0:return
    q=o[b0:b1,a0:a1];r=sky[y0+b0:y0+b1,x0+a0:x0+a1];a=q[...,3:];r[:]=r*(1-a)+a*day[y0+b0:y0+b1,x0+a0:x0+a1]+q[...,:3]*ex
def ring(sky,x,y,R,inc,roll,front,day,ex=1.,sun=(-.5,.3,.8)):
    """Saturn's rings by real radii (planet = 60,268 km): C 74.7-92, B 92-117.6, Cassini, A 122.2-136.8 with the Encke gap"""
    H,W=sky.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);X=xx-x;Y=-(yy-y);c,s=math.cos(roll),math.sin(roll);u=X*c+Y*s;v=(-X*s+Y*c)/math.sin(inc);r=np.sqrt(u*u+v*v)/R*60.268
    rr,op,br=RING;a=np.interp(r,rr,op,0,0).astype(np.float32);b=np.interp(r,rr,br).astype(np.float32);d=u*u+(v*math.sin(inc))**2<(R*.97)**2;m=(v<0) if front else ((v>=0)&~((u*u+(-X*s+Y*c)**2/.82)<R*R))
    sx,sy,sz=sun[0]*c+sun[1]*s,-sun[0]*s+sun[1]*c,sun[2];n=math.sqrt(sx*sx+sy*sy+sz*sz);sx,sy,sz=sx/n,sy/n,sz/n;py,pz=v*math.sin(inc),-v*math.cos(inc);ds=u*sx+py*sy+pz*sz;q=np.sqrt(np.clip(u*u+py*py+pz*pz-ds*ds,0,None));sh=1-.9*np.clip((R-q)/2+.5,0,1)*(ds<0);a=(a*m)[...,None];col=b[...,None]*np.array([.62,.78,.90],np.float32)*sh[...,None]*ex;sky[:]=sky*(1-a)+a*(day*.9+col)
def _ring():
    r=np.linspace(74,137.5,1500);g=np.random.RandomState(4);q=np.convolve(np.repeat(g.randn(500),3),np.ones(4)/4,'same');o=np.zeros(1500);b=np.zeros(1500)
    for a,c,op,br,n in((74.7,92,.22,.42,.05),(92,117.6,.95,.93,.05),(117.6,122.2,.10,.35,.03),(122.2,136.8,.72,.72,.03)):m=(r>=a)&(r<c);o[m]=op;b[m]=br;o[m]*=1+n*q[m];b[m]*=1+n*1.8*q[m]
    m=(r>=92)&(r<99);b[m]*=.80;m=(r>133.3)&(r<133.9);o[m]*=.1;o=np.convolve(o,np.ones(5)/5,'same');o[:3]=o[-3:]=0;o,b=[cv2.GaussianBlur(q[None],(0,0),7)[0] for q in (o,b)];o[:3]=o[-3:]=0;return r,np.clip(o,0,1),np.clip(b,0,1.1)
RING=_ring()
def tex(f,g=1.):
    t=cv2.imread(f).astype(np.float32)/255;return t**2.0*g
_st={}
def starf(W,H,seed=3,n=900,dx=0,dy=0):
    r=np.random.RandomState(seed);im=np.zeros((H,W,3),np.float32)
    for i in range(n):
        x=(r.rand()*(W+40)+dx)%(W+40)-20;y=(r.rand()*(H+40)+dy)%(H+40)-20;b=r.rand()**7;q=int(x),int(y);fx,fy=x-q[0],y-q[1]
        if 1<q[0]<W-3 and 1<q[1]<H-3:
            c=np.array([1,.95,.85+.15*r.rand()])*(.12+1.1*b);im[q[1],q[0]]+=c*(1-fx)*(1-fy);im[q[1],q[0]+1]+=c*fx*(1-fy);im[q[1]+1,q[0]]+=c*(1-fx)*fy;im[q[1]+1,q[0]+1]+=c*fx*fy
        else:r.rand()
    return cv2.GaussianBlur(im,(0,0),.75)*2.2
_w=[(r.uniform(.02,.16),r.uniform(.25,1.9),r.uniform(0,6.28)) for r in [np.random.RandomState(9)] for _ in range(9)]
def scene(L,la,lo,alt,azd,fov,hy,sky,t,pal,sun,amb,lc,haze,hd,snow=1e4,strata=0.,tf=70000.,W=1080,H=1920,dxm=0.,water=(.10,.06,.03),rip=1.):
    """sky: linear BGR picture [H,W,3] drawn for this camera; also needed above for the mirror"""
    k=math.tan(math.radians(fov)/2)/(W/2);az=math.radians(azd);cx,cy=L.xy(la,lo);cx+=dxm*math.cos(az);cy+=dxm*math.sin(az)
    a,e=math.radians(sun[0]),math.radians(sun[1]);S=np.array([math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)]);A=[np.array(q,np.float32) for q in(pal,haze,amb,lc)]
    arg=lambda T:shade(T,L.E,L.mx,L.my,cx,cy,az,k,L.wl,S,N1,N2,A[0],float(snow),float(strata),A[1],float(hd),A[2],A[3])
    T=scan(L.E,L.mx,L.my,cx,cy,float(alt),az,k,float(hy),W,H,25.,float(tf),float(L.wl),False);O=arg(T);im=np.where((T==0)[...,None],sky,O[...,:3]);wm=O[...,3]
    if wm.any():
        T2=scan(L.E,L.mx,L.my,cx,cy,float(2*L.wl-alt),az,k,float(hy),W,H,25.,float(tf),float(L.wl),True);O2=arg(T2);R=np.where((T2==0)[...,None],sky,O2[...,:3])
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32);d=np.clip((alt-L.wl)/(np.maximum(yy+.5-hy,.4)*k),1,tf);X=(xx-W/2)*k*d;n=0;m=0
        for i,(f,w,p) in enumerate(_w):
            q=np.exp(-(d*k*f*6)**2*40);s=np.sin(d*f*(1+.1*i)+X*f*(.7*math.sin(i*2.4))+t*w*2+p)*q;n=n+s;m=m+np.cos(X*f*1.3+d*f*.5-t*w*1.7+p*2)*q
        dy=(n*.0045*rip)/k*.35;dy=np.abs(dy)*1.+2.5*rip;dxp=m*.0016*rip/k*.35*min(1,(fov/45)**1.3);dy=dy*min(1,(fov/45)**.6)
        ry=2*hy-yy-dy;r=cv2.remap(R.astype(np.float32),xx+dxp,ry,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);r=.5*r+.5*cv2.blur(r,(5,1+2*int(9*rip*(1+1.2*(fov<15)))))
        g=np.clip((yy-hy)*k,0,1);F=(.03+.97*(1-np.clip(g+.02,0,1))**5)[...,None];c=r*F*.93+np.array(water,np.float32)*(1-F);f=np.exp(-d/hd)[...,None];c=c*f+A[1]*(1-f);im=im*(1-wm[...,None])+c*wm[...,None]
    return im.astype(np.float32),T
def tone(x,e=1.):x=np.clip(x*e,0,None);x=x*(1+x/9)/(1+x*.55);return np.clip(x,0,1)**(1/2.1)
