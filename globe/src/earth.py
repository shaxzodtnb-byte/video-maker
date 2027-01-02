import numpy as np,cv2,math,time
from numba import njit,prange
from eng3 import *
R=6371000.
LAND=cv2.imread('land.png').astype(np.float32)/255
P=dict(sea=(-14,63,.01),ber=(170,73,.0125),ti=(-66,54,.0125),mar=(134,20,.01),ridge=(-50,50,.016));CACHE={}
def hm(name,lod=0):
    if name not in CACHE:
        if name=='globe':E=np.load('earth.npy');CACHE[name]=(mips(E),(-180.,90.,360/8192),True)
        else:
            E=np.load(f'p_{name}.npy');a,b,r=P[name];E=cv2.GaussianBlur(E,(0,0),.8);CACHE[name]=(mips(E),(a,b,r),False)
    M,w,wr=CACHE[name];lod=min(lod,len(M)-1);return M[lod],np.array([math.radians(w[0]),math.radians(w[1]),math.radians(w[2]*2**lod)]),wr
@njit(parallel=True,fastmath=True)
def shade(G,land,sea,halo,depthcol,foam,t,key):
    H,W=G.shape[:2];O=np.zeros((H,W,3),np.float32);h0,w0=land.shape[:2]
    for j in prange(H):
        for i in range(W):
            g=G[j,i]
            if g[0]==0:
                d=max(0.,g[6]-1.)
                if 1:
                    a=halo*(math.exp(-d*38)*.75+math.exp(-d*9)*.18);O[j,i,0]=a*1.;O[j,i,1]=a*.62;O[j,i,2]=a*.25
                continue
            la,lo,h=g[1],g[2],g[3];sp=g[0]-1;dif=max(0.,g[4])*(.35+.65*g[5]);fr=max(0.,min(1.,g[6]))
            x=(lo/math.pi+1)*w0/2-.5;y=(.5-la/math.pi)*h0-.5
            y=min(max(y,0.),h0-1.01);x0=int(math.floor(x));y0=int(y);fx=x-x0;fy=y-y0;x1=(x0+1)%w0;x0%=w0
            if h>sea:
                # dry ground: real land colour above 0 m, sand to rust to dark rock below
                k=min(1.,max(0.,(h+18)/22.)) if h<4 else 1.
                z=min(1.,max(0.,-h/9000.))
                if z<.03:q=z/.03;b0,b1,b2=.42+.06*q,.66+.02*q,.80+.02*q
                elif z<.3:q=(z-.03)/.27;b0,b1,b2=.48-.16*q,.68-.18*q,.82-.07*q
                elif z<.6:q=(z-.3)/.3;b0,b1,b2=.32-.06*q,.50-.16*q,.75-.17*q
                else:q=(z-.6)/.4;b0,b1,b2=.26+.02*q,.34-.14*q,.58-.24*q
                wet=math.exp(-max(0.,h-sea)/key);b0*=1-.45*wet;b1*=1-.5*wet;b2*=1-.55*wet
                for c in range(3):
                    L=(land[y0,x0,c]*(1-fx)+land[y0,x1,c]*fx)*(1-fy)+(land[y0+1,x0,c]*(1-fx)+land[y0+1,x1,c]*fx)*fy
                    L=min(1.,L*L*1.12);B=(b0,b1,b2)[c];A=(L*k+B*(1-k))
                    O[j,i,c]=A*(.24+(1.,1.03,1.08)[c]*1.05*dif)
                if h-sea<foam and h<2:
                    a=.75*(1-(h-sea)/foam);O[j,i,0]+=(1-O[j,i,0])*a;O[j,i,1]+=(.97-O[j,i,1])*a;O[j,i,2]+=(.85-O[j,i,2])*a
            else:
                d=sea-h;k=math.exp(-d/depthcol);k2=math.exp(-d/(depthcol*6))
                w=.02*math.sin(la*2600+t*2.2)*math.sin(lo*2100-t*1.7)
                s=sp**50*.35+max(0.,1-fr)**4*.22
                b0=.34+.30*k2+.30*k;b1=.10+.24*k2+.46*k;b2=.03+.05*k2+.22*k
                l=.38+.72*dif+w
                O[j,i,0]=b0*l+s;O[j,i,1]=b1*l+s;O[j,i,2]=b2*l+s*.9
            a=halo*max(0.,1-fr)**3*.65
            O[j,i,0]+=(1.-O[j,i,0])*a;O[j,i,1]+=(.72-O[j,i,1])*a;O[j,i,2]+=(.42-O[j,i,2])*a
    return O
_s=None
def stars(C,W,H):
    global _s
    if _s is None:
        r=np.random.RandomState(3);v=r.randn(5000,3);v/=np.linalg.norm(v,axis=1)[:,None];_s=(v,r.rand(5000)**6)
    v,b=_s;z=v@C[3:6];k=z>.2;x=(W/2+C[13]+(v@C[6:9])/z/C[12]);y=(H/2+C[14]-(v@C[9:12])/z/C[12]);k&=(x>2)&(x<W-3)&(y>2)&(y<H-3);im=np.zeros((H,W),np.float32)
    for X,Y,B in zip(x[k],y[k],b[k]):im[int(Y):int(Y)+2,int(X):int(X)+2]+=.25+.9*B
    return cv2.GaussianBlur(im,(0,0),.9)[...,None]*1.5
def sunvec(lat,lon,az,el):
    la,lo,a,e=map(math.radians,(lat,lon,az,el));n=np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)]);E=np.array([-math.sin(lo),math.cos(lo),0.]);N=np.cross(n,E)
    return math.sin(e)*n+math.cos(e)*(math.cos(a)*N+math.sin(a)*E)
def earth(name,c,sea,t=0,exag=14,lod=0,sun=(-50,38),W=1080,H=1920,depthcol=90,foam=0,steps=40,halo=1.,key=250.):
    C=cam(*c[:3],**c[3],W=W,H=H);M,win,wr=hm(name,lod);GM,gw,_=hm('globe',0)
    G=march(C,M,win,wr,GM,gw,exag/R,float(sea),7200.,-10900.,sunvec(c[0],c[1],*sun),W,H,steps)
    O=shade(G,LAND,float(sea),halo,float(depthcol),float(max(foam,1e-6)),float(t),key)
    O+=stars(C,W,H)*(G[...,:1]==0);return np.clip(O,0,1)**.86,C,G
if __name__=='__main__':
    T=[('globe',(20,-40,2.9,{}),0,dict(exag=25,lod=1,depthcol=600)),('globe',(20,-40,2.9,{}),-3800,dict(exag=25,lod=1,depthcol=600)),('sea',(53,2,.34,dict(tilt=40)),-50,dict(exag=45,depthcol=40)),('ber',(65,-169,.5,dict(tilt=42,head=0)),-50,dict(exag=25,depthcol=40)),
     ('ridge',(32,-36,.55,dict(tilt=48,head=20)),-2700,dict(exag=22,depthcol=500)),('ti',(42,-50,.4,dict(tilt=52,head=-30)),-3800,dict(exag=18,depthcol=300)),('mar',(12.5,143,.35,dict(tilt=50,head=-20)),-7500,dict(exag=9,depthcol=900))]
    o=[]
    for n,c,s,k in T:
        a=time.time();im,_,_=earth(n,c,s,W=540,H=960,**k);print(n,round(time.time()-a,2));o.append(cv2.resize(im,(380,676),interpolation=cv2.INTER_AREA))
    a=time.time();earth(*T[2][:3],**T[2][3]);print('full',time.time()-a)
    cv2.imwrite('o.jpg',np.hstack(o)*255)
