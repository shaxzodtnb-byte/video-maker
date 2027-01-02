import subprocess,concurrent.futures as c,os,cv2,numpy as np
os.makedirs('t',exist_ok=True);Z=5;N=32
def g(a):
    x,y=a;f=f't/{x}_{y}.png'
    if not os.path.exists(f):subprocess.run(['curl','-sS','--retry','4','-o',f,f'https://elevation-tiles-prod.s3.amazonaws.com/terrarium/{Z}/{x}/{y}.png'],check=True)
with c.ThreadPoolExecutor(24) as p:list(p.map(g,[(x,y) for x in range(N) for y in range(N)]))
M=np.zeros((N*256,N*256),np.float32)
for x in range(N):
    for y in range(N):
        i=cv2.imread(f't/{x}_{y}.png').astype(np.float32);M[y*256:y*256+256,x*256:x*256+256]=i[...,2]*256+i[...,1]+i[...,0]/256-32768
W,H=8192,4096
lat=(90-(np.arange(H)+.5)*180/H);la=np.radians(np.clip(lat,-85.05,85.05));my=(1-np.arcsinh(np.tan(la))/np.pi)/2*N*256-.5
mx=(np.arange(W)+.5)*N*256/W-.5
E=cv2.remap(M,np.tile(mx.astype(np.float32),(H,1)),np.tile(my.astype(np.float32)[:,None],(1,W)),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
np.save('earth.npy',E);print(E.min(),E.max())
w=np.cos(np.radians(lat))[:,None]*np.ones((1,W));w/=w.sum();A=510.07e6
oc=E<0;print('sea frac',w[oc].sum())
V=lambda d:(w*np.maximum(0,-d-E)).sum()*A/1000
v0=V(0)
for d in(0,50,100,120,140,200,300,1000,2000,2500,3000,3800,5000,6000,7000,10000):print(d,'vol%',round(V(d)/v0*100,2),'dry land frac of earth',round(w[E>-d].sum(),3),'area still water Mkm2',round(w[E<-d].sum()*510,1))
