"""Exact-area partitions of the Moon: every country gets a region with its real land area (power diagram on a sphere, warped for natural edges)."""
import numpy as np,json,math,io,cv2,cairosvg
from numba import njit,prange
from PIL import Image
A=37.93e6
C=json.load(open('npm/world-countries-5.1.0/package/countries.json'));U=sorted([x for x in C if x.get('unMember') and x['cca2']!='VA'],key=lambda x:x['area'])
def warp(p):
    q=p.copy()
    for f,a,s in((3.1,.045,0),(7.3,.022,1),(17.,.009,2),(37.,.0045,3)):
        q[:,0]+=a*np.sin(f*p[:,1]+1.3+s)*np.cos(f*p[:,2]*.9+.4*s);q[:,1]+=a*np.sin(f*p[:,2]+2.1+s)*np.cos(f*p[:,0]*1.1+s);q[:,2]+=a*np.sin(f*p[:,0]+.7+s)*np.cos(f*p[:,1]*.95+2*s)
    return q/np.linalg.norm(q,axis=1)[:,None]
@njit(parallel=True,fastmath=True)
def assign(p,s,w):
    n=len(p);I=np.zeros(n,np.int32);D=np.zeros(n,np.float32)
    for i in prange(n):
        a=1e9;b=1e9;k=0;kb=0
        for j in range(len(s)):
            v=2-2*(p[i,0]*s[j,0]+p[i,1]*s[j,1]+p[i,2]*s[j,2])-w[j]
            if v<a:b=a;kb=k;a=v;k=j
            elif v<b:b=v;kb=j
        d=math.sqrt((s[k,0]-s[kb,0])**2+(s[k,1]-s[kb,1])**2+(s[k,2]-s[kb,2])**2);I[i]=k;D[i]=(b-a)/(2*d+1e-6)   # distance to the border
    return I,D
def fib(n):
    i=np.arange(n)+.5;z=1-2*i/n;a=i*math.pi*(3-math.sqrt(5));r=np.sqrt(1-z*z);return np.stack([r*np.cos(a),r*np.sin(a),z],1)
def solve(f,seeds,lloyd,it=400,n=120000):
    p=warp(fib(n));s=seeds.copy();w=np.zeros(len(s));f=np.array(f)
    for k in range(it):
        I,_=assign(p,s,w);c=np.bincount(I,minlength=len(s))/n;w+=(f-c)*(2. if k<it*.6 else .9);w-=w.mean()
        if lloyd and k<it*.6 and k%4==0:
            m=np.stack([np.bincount(I,p[:,a],len(s)) for a in range(3)],1);ok=c>0;m[ok]/=np.linalg.norm(m[ok],axis=1)[:,None];s[ok]=m[ok]
    print('max area error %',round(100*np.abs(c-f).max(),3),'hole',round(100*c[-1],2));return s,w
def raster(s,w,W=4096,H=2048):
    la=np.pi/2-(np.arange(H)+.5)*np.pi/H;lo=-np.pi+(np.arange(W)+.5)*2*np.pi/W;LA,LO=np.meshgrid(la,lo,indexing='ij');p=np.stack([np.cos(LA)*np.cos(LO),np.cos(LA)*np.sin(LO),np.sin(LA)],-1).reshape(-1,3);I,D=assign(warp(p),s,w);return I.reshape(H,W).astype(np.int16),D.reshape(H,W)
def flag(cc,w,h):
    return np.array(Image.open(io.BytesIO(cairosvg.svg2png(url=f'npm/flag-icons-7.10.0/package/flags/4x3/{cc.lower()}.svg',output_width=w*2,output_height=h*2))).convert('RGB').resize((w,h),Image.LANCZOS))[...,::-1].astype(np.float32)/255
def v(la,lo):la,lo=np.radians(la),np.radians(lo);return np.array([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)])
if __name__=='__main__':
    by={x['cca2']:x for x in U}
    f=[by[k]['area']/A for k in('RU','CA','US')];f.append(1-sum(f));print('three',f)
    s,w=solve(f,np.stack([v(12,-62),v(20,70),v(-28,165),v(28,-178)]),False);I,D=raster(s,w)
    np.savez('cA.npz',I=I,D=D,s=s,f=f,fl=np.stack([flag(k,1200,900) for k in('RU','CA','US','US')]))
    L=[x for x in U[:169] if x['area']>1500];f=[x['area']/A for x in L];f.append(1-sum(f));r=np.random.RandomState(12);S=r.randn(len(f),3);S/=np.linalg.norm(S,axis=1)[:,None];S[len(L)-1]=v(8,0);S[-1]=v(-8,22)
    s,w=solve(f,S,True);I,D=raster(s,w);print(len(L),'hole',f[-1],'CO at',np.degrees(np.arcsin(s[-2][2])),np.degrees(np.arctan2(s[-2][1],s[-2][0])),'hole at',np.degrees(np.arcsin(s[-1][2])),np.degrees(np.arctan2(s[-1][1],s[-1][0])))
    rank=[U.index(x)+1 for x in L]
    np.savez('cB.npz',I=I,D=D,s=s,f=f,rank=rank,fl=np.stack([flag(x['cca2'],240,180) for x in L]+[flag('CO',240,180)]))
    json.dump([x['cca2'] for x in U[169:]],open('left.json','w'));print([x['cca2'] for x in U[169:]])
