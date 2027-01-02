"""Displaced-sphere ray marcher (numba). One engine for the draining Earth and the flag Moon. Units: planet radius = 1."""
import numpy as np,numba as nb,math
from numba import njit,prange
def mips(a):
    import cv2
    L=[a]
    while min(L[-1].shape[:2])>64:L.append(cv2.resize(L[-1],(L[-1].shape[1]//2,L[-1].shape[0]//2),interpolation=cv2.INTER_AREA))
    return L
def cam(lat,lon,dist,tilt=0.,head=0.,fov=38.,sx=0.,sy=0.,W=1080,H=1920):
    """Looks at the surface point (lat,lon) from `dist` radii away, tilted `tilt` deg from straight down, from compass side `head`. sx,sy shift the picture (fraction of width)."""
    la,lo,ti,he=map(math.radians,(lat,lon,tilt,head))
    n=np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)]);e=np.array([-math.sin(lo),math.cos(lo),0.]);no=np.cross(n,e)
    f=math.cos(he)*no+math.sin(he)*e  # view goes toward heading
    eye=n+dist*(math.cos(ti)*n-math.sin(ti)*f);d=n-eye;d/=np.linalg.norm(d);r=np.cross(d,math.cos(ti)*f+math.sin(ti)*n);r/=np.linalg.norm(r);u=np.cross(r,d)
    k=math.tan(math.radians(fov)/2)/(W/2)
    return np.concatenate([eye,d,r,u,[k,sx*W,sy*W]])
def project(C,lat,lon,h=0.,W=1080,H=1920):
    la,lo=math.radians(lat),math.radians(lon);p=(1+h)*np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)])
    v=p-C[:3];z=v@C[3:6];vis=(p@(C[:3]-p))>0
    return W/2+C[13]+v@C[6:9]/z/C[12],H/2+C[14]-v@C[9:12]/z/C[12],vis
@njit(fastmath=True,inline='always')
def bil(a,x,y,wrap):
    h,w=a.shape;y=min(max(y,0.),h-1.001);x0=math.floor(x);y0=int(y);fx=x-x0;fy=y-y0;x0=int(x0)
    if wrap:x0%=w;x1=x0+1 if x0+1<w else 0
    else:x0=min(max(x0,0),w-1);x1=min(x0+1,w-1)
    return (a[y0,x0]*(1-fx)+a[y0,x1]*fx)*(1-fy)+(a[y0+1,x0]*(1-fx)+a[y0+1,x1]*fx)*fy
@njit(fastmath=True,inline='always')
def ll(x,y,z):
    r=math.sqrt(x*x+y*y+z*z);return math.asin(z/r),math.atan2(y,x),r
@njit(fastmath=True,inline='always')
def hg0(a,la,lo,win,wrap):
    dl=lo-win[0]
    if dl<0:dl+=2*math.pi
    return bil(a,dl/win[2]-.5,(win[1]-la)/win[2]-.5,wrap)
# win = lon0,lat1,res (radians) of the height raster
@njit(fastmath=True,inline='always')
def hg(a,la,lo,win,wrap,g,gw):
    if wrap:return hg0(a,la,lo,win,True)
    dl=lo-win[0]
    if dl<0:dl+=2*math.pi
    x=dl/win[2];y=(win[1]-la)/win[2];h,w=a.shape;m=min(min(x,w-x),min(y,h-y))/(.04*w)
    if m<=0:return hg0(g,la,lo,gw,True)
    p=bil(a,x-.5,y-.5,False)
    return p if m>=1 else p*m+(1-m)*hg0(g,la,lo,gw,True)
@njit(parallel=True,fastmath=True)
def march(C,hm,win,wrap,gl,gw,ex,sea,hmax,hmin,sun,W,H,steps):
    """returns G[H,W,8]: hit, lat, lon, height(m), nx,ny,nz(dot sun in 4), dist. Surface = max(height, sea)*ex."""
    G=np.zeros((H,W,7),np.float32);ro=1+hmax*ex;ri=1+min(hmin,sea)*ex
    for j in prange(H):
        for i in range(W):
            u=(i+.5-W/2-C[13])*C[12];v=-(j+.5-H/2-C[14])*C[12]
            dx=C[3]+u*C[6]+v*C[9];dy=C[4]+u*C[7]+v*C[10];dz=C[5]+u*C[8]+v*C[11];q=1/math.sqrt(dx*dx+dy*dy+dz*dz);dx*=q;dy*=q;dz*=q
            b=C[0]*dx+C[1]*dy+C[2]*dz;c=C[0]*C[0]+C[1]*C[1]+C[2]*C[2]
            D=b*b-c+ro*ro
            G[j,i,6]=math.sqrt(max(0.,c-b*b)) # closest approach for the halo
            if D<=0:continue
            s=math.sqrt(D);t0=max(0.,-b-s);t1=-b+s
            if t1<=0:continue
            Di=b*b-c+ri*ri
            if Di>0:t1=-b-math.sqrt(Di)+1e-6
            if t1<t0:continue
            dt=(t1-t0)/steps;t=t0;hit=False;pt=t0;ph=1.
            for k in range(steps+1):
                la,lo,r=ll(C[0]+t*dx,C[1]+t*dy,C[2]+t*dz);g=r-1-max(hg(hm,la,lo,win,wrap,gl,gw),sea)*ex
                if g<=0:hit=True;break
                pt=t;ph=g;t+=dt
            if not hit:
                if Di<=0:continue
                t=t1;pt=t1-dt
            a=pt;e=t
            for k in range(6):
                m=(a+e)/2;la,lo,r=ll(C[0]+m*dx,C[1]+m*dy,C[2]+m*dz)
                if r-1-max(hg(hm,la,lo,win,wrap,gl,gw),sea)*ex<=0:e=m
                else:a=m
            la,lo,r=ll(C[0]+e*dx,C[1]+e*dy,C[2]+e*dz);h=hg(hm,la,lo,win,wrap,gl,gw)
            # normal from finite differences, step = max(texel, pixel footprint)
            st=max(win[2],e*C[12]*1.2);cl=max(.05,math.cos(la))
            hN=max(hg(hm,la+st,lo,win,wrap,gl,gw),sea);hS=max(hg(hm,la-st,lo,win,wrap,gl,gw),sea);hE=max(hg(hm,la,lo+st/cl,win,wrap,gl,gw),sea);hW=max(hg(hm,la,lo-st/cl,win,wrap,gl,gw),sea)
            gn=(hN-hS)*ex/(2*st);ge=(hE-hW)*ex/(2*st)
            nx,ny,nz=math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la);ex_,ey_=-math.sin(lo),math.cos(lo);px,py,pz=-math.sin(la)*math.cos(lo),-math.sin(la)*math.sin(lo),math.cos(la)
            ax=nx-ge*ex_-gn*px;ay=ny-ge*ey_-gn*py;az=nz-gn*pz;q=1/math.sqrt(ax*ax+ay*ay+az*az);ax*=q;ay*=q;az*=q
            dif=ax*sun[0]+ay*sun[1]+az*sun[2]
            # short soft shadow
            sh=1.
            if dif>0:
                x,y,z=C[0]+e*dx,C[1]+e*dy,C[2]+e*dz;L=max(6*st,.012)
                for k in range(1,11):
                    w=L*(k/10.)**1.5;la2,lo2,r2=ll(x+w*sun[0],y+w*sun[1],z+w*sun[2]);g=r2-1-max(hg(hm,la2,lo2,win,wrap,gl,gw),sea)*ex
                    sh=min(sh,max(0.,1+g/(.12*w+1e-5)))
            hx,hy,hz=sun[0]-dx,sun[1]-dy,sun[2]-dz;q=1/math.sqrt(hx*hx+hy*hy+hz*hz);sp=max(0.,(ax*hx+ay*hy+az*hz)*q)
            G[j,i,0]=1+sp;G[j,i,1]=la;G[j,i,2]=lo;G[j,i,3]=h;G[j,i,4]=dif;G[j,i,5]=sh;G[j,i,6]=-(ax*dx+ay*dy+az*dz)
    return G
