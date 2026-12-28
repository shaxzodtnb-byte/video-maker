"""Shot types and the frame loop. film.py holds the shot list."""
import json,os,sys,subprocess,time
import eng as E,gfxs as X
from eng import *
J=json.load(open('timing.json'));S=J['s'];TOT=J['total'];A=lambda i,f=0.:S[i]['a']+f*(S[i]['b']-S[i]['a'])
SHOTS=[]
def sh(i,f,fn,*ov,cut=.12):SHOTS.append([max(0,A(i,f)-cut),fn,ov])
# overlays: called with (im,t,s,d)
L=lambda b,sub=None,o=.15,col=GOLD:lambda im,t,s,d:low(im,b,sub,s-o,d-o,col)
B=lambda b,sub=None,o=.1,y=470,col=GOLD,size=None,font=XB:lambda im,t,s,d:big(im,b,sub,s-o,d-o,y,col,size,W/2,font)
TG=lambda b,o=.1:lambda im,t,s,d:tag(im,b,s-o,d-o)
CT=lambda n,o=.2,x=960,y=880,size=96:lambda im,t,s,d:X.cartouche(im,n,x,y,(s-o)/.4*1.0 if s>o else 0,size=size)
def darken(k=.55):
    def f(im,t,s,d):im[:]=cv2.multiply(im,(k,k,k,0))
    f.pre=1;return f
def P(k,x=(.5,.5),y=(.5,.5),z=(1.02,1.14),fx='dust',par=1.,ray=0,sway=(1,.25),n=70):
    def f(t,s,d):
        im=photo(k,clamp(s/d),x,y,z,par,sway)
        if ray:im=rays(im,t,ray)
        return flakes(im,t,fx,n) if fx else im
    f.pic=k;return f
C=dict(giza=(31.13,29.98),memphis=(31.25,29.85),saqqara=(31.21,29.87),thebes=(32.64,25.70),aswan=(32.9,24.09),philae=(32.88,24.02),alex=(29.91,31.2),amarna=(30.9,27.65),jarf=(32.66,28.88),tura=(31.29,29.93),rosetta=(30.42,31.40),moalla=(32.5,25.47),kings=(32.60,25.74),knossos=(25.16,35.30),pella=(22.52,40.76))
def nile(im,c,t,k=1.,w=7,col=(64,170,240)):
    if k<=0:return
    Ly=np.zeros_like(im);w=max(3,int(w*min(2.2,900/c.d)))
    for r in E.RV:
        if len(r)<2:continue
        q=r if r[-1,1]>r[0,1] else r[::-1];p,z=c.pr(np.c_[q,np.zeros(len(q))]);ok=(z>50)&(np.abs(p[:,0]-960)<3000)&(np.abs(p[:,1]-540)<3000);p=p[ok]
        if len(p)<2:continue
        cv2.polylines(im,[np.int32(p*16)],False,(24,92,150),w+3,cv2.LINE_AA,4);cv2.polylines(im,[np.int32(p*16)],False,col,w,cv2.LINE_AA,4)
        g=np.r_[0,np.cumsum(np.hypot(*np.diff(q[ok],axis=0).T))]
        for m in np.arange((t*190)%130,g[-1],130):
            i=np.searchsorted(g,[m,min(g[-1],m+38)]);
            if i[1]>i[0]:cv2.polylines(Ly,[np.int32(p[i[0]:i[1]+1]*16)],False,(150,215,255),max(2,w-2),cv2.LINE_AA,4)
    glowadd(im,Ly,10,k*.8)
def M(a,b,slabs=None,pins=(),routes=(),river=0,extra=None,yaw=True):
    """a,b: camera (lon, lat, distance km, pitch, yaw)"""
    def f(t,s,d):
        u=clamp(s/d);u=u*.7+ease(u)*.3;q=[lerp(x,y,u) for x,y in zip(a,b)];xy=ll(q[0],q[1]);c=Cam(xy[0],xy[1],q[2],q[3],q[4]);im,ha,sk=ground(c,t)
        D=slabs(s,d) if slabs else {}
        if river:nile(im,c,t,river if not callable(river) else river(s,d))
        if D:
            shadow(im,c,D)
            for k in D:slab(im,c,k,D[k])
        for pts,o,dur,col in routes:
            v=ease((s-o)/dur)
            if v<=0:continue
            q=np.array([ll(*p) for p in pts]);g=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];n=90;x=np.linspace(0,g[-1]*v,n);r=np.stack([np.interp(x,g,q[:,i]) for i in(0,1)],1)
            for _ in range(3):r[1:-1]=(r[:-2]+r[1:-1]*2+r[2:])/4
            p,_z=c.pr(np.c_[r,np.full(n,6)]);Ly=np.zeros_like(im);cv2.polylines(im,[np.int32(p*16)],False,(30,20,12),13,cv2.LINE_AA,4)
            for i in range(0,n-3,6):cv2.polylines(im,[np.int32(p[i:i+4]*16)],False,col,8,cv2.LINE_AA,4);cv2.polylines(Ly,[np.int32(p[i:i+4]*16)],False,col,5,cv2.LINE_AA,4)
            cv2.circle(Ly,(int(p[-1,0]),int(p[-1,1])),13,(255,250,225),-1,cv2.LINE_AA);glowadd(im,Ly,14,.7)
        over(im,sk,cv2.multiply(ha,.35))
        if extra:extra(im,c,t,s,d)
        for w in pins:
            lo,la,name,o=w[:4];col=w[4] if len(w)>4 else GOLD;v=(s-o)/.35
            if v<=0:continue
            h=lerp(0,w[5] if len(w)>5 else 95,back(v));base,_=c.pr([[*ll(lo,la),2]]);x,y=base[0];rr=(t*1.2)%1
            for q in(rr,(rr+.5)%1):cv2.ellipse(im,(int(x),int(y)),(int(10+46*q),int((10+46*q)*.55)),0,0,360,tuple(int(e) for e in col),2,cv2.LINE_AA) if q<.8 else 0
            line_(im,(x,y),(x,y-h),WHITE,5);cv2.circle(im,(int(x),int(y-h)),13,(20,20,30),-1,cv2.LINE_AA);cv2.circle(im,(int(x),int(y-h)),10,col,-1,cv2.LINE_AA);put(im,txt(name,58 if len(name)<16 else 46,WHITE,6),x,y-h-48,.5+.5*back(v),min(1,v*2))
        return im
    return f
line_=X.line
def two(im,l,r,k):
    x=int(W*k);im2=l.copy();im2[:,x:]=r[:,x:];cv2.line(im2,(x,0),(x,H),(255,240,210),6);return im2
def pin(k,name=None,o=.5,col=GOLD,h=95):return (*C[k],name or k.upper(),o,col,h)
def frame(t):
    i=max(j for j,q in enumerate(SHOTS) if t>=q[0]-1e-6 or j==0);t0,fn,ov=SHOTS[i];t1=SHOTS[i+1][0] if i+1<len(SHOTS) else TOT;d=t1-t0;s=t-t0;im=fn(t,s,d)
    if im.shape[0]!=H:raise SystemExit('size')
    im=cv2.multiply(im,VIG,scale=1/255)
    for o in sorted(ov,key=lambda o:not hasattr(o,'pre')):o(im,t,s,d)
    if i and s<.2 and fn.__name__!='nocut':   # short dissolve with a small light kick
        p0,pf,po=SHOTS[i-1];pd=t0-p0;pr_=cv2.multiply(pf(t,pd-.001,pd),VIG,scale=1/255);u=ease(s/.2);im=cv2.addWeighted(im,u,pr_,1-u,10*(1-u))
    if t<.5:im=cv2.multiply(im,(ease(t/.5),)*3+(0,))
    if t>TOT-.8:k=ease((TOT-t)/.8);im=cv2.multiply(im,(k,k,k,0))
    return im
def main():
    E.load_geo();SHOTS.sort(key=lambda q:q[0])
    if os.environ.get('TEST'):
        o=os.environ.get('OUT','tmp/t');ts=os.environ['TEST'];z=time.time()
        if ts=='all':
            n,m=map(int,os.environ.get('PART','0/1').split('/'));J_=[(j,q[0]+((SHOTS[j+1][0] if j+1<len(SHOTS) else TOT)-q[0])*float(os.environ.get('AT','.62'))) for j,q in enumerate(SHOTS)][n::m]
            for j,x in J_:cv2.imwrite(f'tmp/f/{j:03d}.jpg',cv2.resize(frame(x),(640,360),interpolation=cv2.INTER_AREA)[...,::-1],[1,88])
        else:
            for x in ts.split(','):cv2.imwrite(f'{o}_{x}.jpg',frame(float(x))[...,::-1],[1,90])
        print(len(SHOTS),'shots',round(time.time()-z,1));return
    i,n=map(int,os.environ.get('SEG','0/1').split('/'));N=round(TOT*FPS);a,b=N*i//n,N*(i+1)//n;out=f'out/s{i:03d}.mp4'
    if os.path.exists(out):return
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-threads','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',out+'.part.mp4'],stdin=subprocess.PIPE)
    for k in range(a,b):p.stdin.write(frame(k/FPS).tobytes())
    p.stdin.close();p.wait();os.rename(out+'.part.mp4',out)
