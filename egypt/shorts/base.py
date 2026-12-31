"""Vertical Shorts cut from the Egypt long: shared shot types."""
import json,sys,os,math,subprocess,re,numpy as np,cv2
import eng as E,gfxs as X
from eng import *
Tm=json.load(open('code/timing.json'));NAME=sys.argv[1];J=Tm[NAME];S=J['s'];TOT=J['total']
A=lambda i,f=0.:S[i]['a']+f*(S[i]['b']-S[i]['a'])
SHOTS=[]
def sh(i,f,fn,*ov):SHOTS.append([max(0,A(i,f)-(.08 if i or f else 9)),fn,ov])
# ---- pictures
def grid(w,h):
    y,x=np.mgrid[0:h//4+1,0:w//4+1].astype(np.float32);return x*4-w/2,y*4-h/2
GC={}
def pic(k,u,x,y,z,par=1.,size=(W,H),amp0=30):
    """like eng.photo for any frame size. x,y: focus as picture fractions; z: 1 = just covers"""
    a,d=E.ph(k);h,w=a.shape[:2];fw,fh=size
    if size not in GC:GC[size]=grid(*size)
    gx,gy=GC[size];e=u*.75+ease(u)*.25;Z=lerp(*z,e)*max(fw/w,fh/h);px=lerp(*x,e)*w;py=lerp(*y,e)*h;hw,hh=fw/2/Z,fh/2/Z;px=min(w-hw,max(hw,px));py=min(h-hh,max(hh,py))
    sx=px+gx/Z;sy=py+gy/Z;q=d.shape[1]/w;D=cv2.remap(d,sx*q-.5,sy*q-.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    o=(e-.5)*2;m=par*(D-.45);am=amp0/Z;sx=sx-m*o*am-m*(gx/Z)*.07*(o+1)/2;sy=sy-m*o*am*.25-m*(gy/Z)*.07*(o+1)/2
    up=lambda s:cv2.warpAffine(s,np.float32([[4,0,0],[0,4,0]]),(fw,fh),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return cv2.remap(a,up(sx),up(sy),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def P(k,x=(.5,.5),y=(.5,.5),z=(1.0,1.12),fx='dust',par=1.,dark=1.):
    def f(t,s,d):
        im=pic(k,clamp(s/d),x,y,z,par);im=cv2.multiply(im,(dark,)*3+(0,)) if dark!=1 else im
        return flakes(im,t,fx,60) if fx else im
    f.pics=(k,);return f
BG={}
def card(k,size,x=(.5,.5),y=(.5,.5),z=(1.0,1.12),cy=850,par=.7,rot=1.4,bg=None):
    """whole picture in a tilted print over its own blurred, dark copy"""
    fw,fh=size
    def f(t,s,d):
        u=clamp(s/d)
        if k not in BG:
            a,_=E.ph(k);h,w=a.shape[:2];q=max(W/w,H/h);b=cv2.resize(a,None,fx=q/8,fy=q/8,interpolation=cv2.INTER_AREA);yy,xx=[(n-m)//2 for n,m in zip(b.shape[:2],(H//8,W//8))];yy,xx=max(0,yy),max(0,xx);b=cv2.GaussianBlur(b[yy:yy+H//8,xx:xx+W//8],(0,0),7);BG[k]=cv2.multiply(cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC),(.42,.42,.42,0))
        im=BG[k].copy();p=pic(k,u,x,y,z,par,(fw,fh),22);b=12;p=cv2.copyMakeBorder(p,b,b,b,b,cv2.BORDER_CONSTANT,value=(244,236,216));q=.86+.14*back(s/.35)+.02*u;r=rot*(1-1.5*u);M=cv2.getRotationMatrix2D((p.shape[1]/2,p.shape[0]/2),r,q);M[0,2]+=W/2-p.shape[1]/2;M[1,2]+=cy-p.shape[0]/2
        m=cv2.warpAffine(np.full(p.shape[:2],255,np.uint8),M,(W,H),flags=cv2.INTER_LINEAR);sd=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),8),(W,H));sd=cv2.warpAffine(sd,np.float32([[1,0,12],[0,1,24]]),(W,H));over(im,(4,4,8),cv2.multiply(sd,.75));over(im,cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_LINEAR),m)
        return flakes(im,t,'dust',50)
    f.pics=(k,);return f
# ---- text: labels live at y 170-420, captions at y 1395; pictures keep faces between them
GT=np.zeros((H,W),np.uint8);GT[:]=(np.clip(1-np.linspace(0,1,H)/.27,0,1)**.8*225).astype(np.uint8)[:,None]
GB=np.zeros((H,W),np.uint8);_q=np.linspace(0,1,H);GB[:]=(np.clip(1-np.abs(_q-.727)/.115,0,1)**.8*150).astype(np.uint8)[:,None]
def fit(s,size,mx,font=XB,st=5):
    w=FN(font,size).getlength(s)+2*st;return min(size,int(size*mx/w))
def L(b,sub=None,o=.1,col=GOLD,size=96):
    sz=fit(b,size,900)
    def f(im,t,s,d):
        s-=o;u=ease(s/.25)*ease((d-o-s)/.15)
        if u<=0:return
        over(im,(5,7,14),cv2.multiply(GT,u));put(im,txt(b,sz,col,6),W/2,265,.7+.3*back(s/.3),u)
        if sub:put(im,txt(sub,fit(sub,50,900,SB,3),WHITE,4,SB),W/2,265+sz*.55+48,1,u*ease((s-.12)/.25))
    f.kind='pop';return f
def B(b,sub=None,o=.1,y=720,col=GOLD,size=210):
    sz=fit(b,size,940)
    def f(im,t,s,d):
        s-=o;u=ease(s/.12)*ease((d-o-s)/.15)
        if u<=0:return
        put(im,txt(b,sz,col,9),W/2,y,.55+.45*back(s/.32)+.012*max(s,0),u)
        if sub:put(im,txt(sub,fit(sub,64,900),WHITE,6),W/2,y+sz*.6+62,1,u*ease((s-.2)/.25))
    f.kind='thud';return f
KEY=set('CLEOPATRA PYRAMID YOU 2560 69 DIARY PAPYRI MERER KHUFU GIZA HATSHEPSUT ERASE ERASED NAME KING PUNT TUTANKHAMUN FORGOT FORGOTTEN 1922 GOLDEN MASK STRIKE GRAIN HUNGRY PAPYRUS HIEROGLYPHS SILENCE ETERNITY 394 1799 ROSETTA THREE THOUSAND EVERYBODY END SAVED MISSED CHISEL'.split())
CAP=[]
def caps():
    for s in S:
        T=s['text'];W_=T.split();out=[];cur=[]
        for w in W_:
            if cur and (len(' '.join(cur+[w]))>19 or cur[-1][-1] in ',.?:'):out.append(cur);cur=[]
            cur.append(w)
        out.append(cur)
        if len(out)>1 and len(' '.join(out[-1]))<6 and out[-2][-1][-1] not in ',.?:' and len(' '.join(out[-2]+out[-1]))<25:z=out.pop();out[-1]+=z
        syl=lambda c:sum(max(1,len(re.findall('[aeiouy]+',w.lower()))) if not re.search(r'\d',w) else (5 if len(w.strip('.,'))==4 else 3) for w in c)+(1.6 if c[-1][-1] in ',' else 0)
        n=[syl(c) for c in out];t=s['a']
        for c,q in zip(out,n):dt=(s['b']-s['a'])*q/sum(n);CAP.append((t,t+dt,' '.join(c)));t+=dt
caps()
FW={}
def caption(im,t):
    for j,(a,b,s) in enumerate(CAP):
        nx=CAP[j+1][0] if j+1<len(CAP) else TOT
        if a<=t<min(nx,b+.35):
            ws=s.upper().split()
            if j not in FW:FW[j]=fit(' '.join(ws),84,940,XB,7)
            z=FW[j];f=FN(XB,z);sp=f.getlength(' ')*1.15;ln=[f.getlength(w) for w in ws];x=W/2-(sum(ln)+sp*(len(ws)-1))/2;k=.82+.18*back((t-a)/.14);over(im,(4,6,12),GB)
            for w,l in zip(ws,ln):put(im,txt(w,z,GOLD if re.sub(r'[^A-Z0-9]','',w) in KEY else WHITE,7),W/2+(x+l/2-W/2)*k,1395,k,1);x+=l+sp
            return
def line_(im,p,q,col,w):X.line(im,p,q,col,w)
# ---- maps
C=dict(giza=(31.13,29.98),jarf=(32.66,28.88),tura=(31.29,29.93),rosetta=(30.42,31.40),philae=(32.88,24.02),kings=(32.60,25.74),thebes=(32.64,25.70))
def nile(im,c,t,k=1.,w=9,col=(64,170,240)):
    Ly=np.zeros_like(im);w=max(4,int(w*min(2.2,900/c.d)))
    for r in E.RV:
        if len(r)<2:continue
        q=r if r[-1,1]>r[0,1] else r[::-1];p,z=c.pr(np.c_[q,np.zeros(len(q))]);ok=(z>50)&(np.abs(p[:,0]-540)<3000)&(np.abs(p[:,1]-960)<3500);p=p[ok]
        if len(p)<2:continue
        cv2.polylines(im,[np.int32(p*16)],False,(24,92,150),w+4,cv2.LINE_AA,4);cv2.polylines(im,[np.int32(p*16)],False,col,w,cv2.LINE_AA,4)
        g=np.r_[0,np.cumsum(np.hypot(*np.diff(q[ok],axis=0).T))]
        for m in np.arange((t*190)%130,g[-1],130):
            i=np.searchsorted(g,[m,min(g[-1],m+38)])
            if i[1]>i[0]:cv2.polylines(Ly,[np.int32(p[i[0]:i[1]+1]*16)],False,(150,215,255),max(2,w-2),cv2.LINE_AA,4)
    glowadd(im,Ly,10,k*.8)
grow=lambda s,o=.2,dur=.7,h=30:h*back((s-o)/dur) if s>o else 0
def one(s,d):return {'ALL':SL((255,196,70),grow(s),sheen=-300+s*900)}
def M(a,b,slabs=None,pins=(),routes=()):
    def f(t,s,d):
        u=clamp(s/d);u=u*.7+ease(u)*.3;q=[lerp(x,y,u) for x,y in zip(a,b)];xy=ll(q[0],q[1]);c=Cam(xy[0],xy[1],q[2],q[3],q[4]);im,ha,sk=ground(c,t);nile(im,c,t)
        D=slabs(s,d) if slabs else {}
        if D:
            shadow(im,c,D)
            for k in D:slab(im,c,k,D[k])
        for pts,o,dur,col in routes:
            v=ease((s-o)/dur)
            if v<=0:continue
            q=np.array([ll(*p) for p in pts]);g=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];n=90;x=np.linspace(0,g[-1]*v,n);r=np.stack([np.interp(x,g,q[:,i]) for i in(0,1)],1)
            for _ in range(3):r[1:-1]=(r[:-2]+r[1:-1]*2+r[2:])/4
            p,_z=c.pr(np.c_[r,np.full(n,3)]);Ly=np.zeros_like(im);cv2.polylines(im,[np.int32(p*16)],False,(30,20,12),17,cv2.LINE_AA,4);cv2.polylines(im,[np.int32(p*16)],False,col,10,cv2.LINE_AA,4);cv2.circle(Ly,(int(p[-1,0]),int(p[-1,1])),16,(255,250,225),-1,cv2.LINE_AA);glowadd(im,Ly,14,.7);cv2.circle(im,(int(p[-1,0]),int(p[-1,1])),13,WHITE,-1,cv2.LINE_AA)
        over(im,sk,cv2.multiply(ha,.35))
        for lo,la,name,o,col,h in pins:
            v=(s-o)/.35
            if v<=0:continue
            h=h*back(v);base,_=c.pr([[*ll(lo,la),2]]);x,y=base[0];rr=(t*1.2)%1
            for q in(rr,(rr+.5)%1):cv2.ellipse(im,(int(x),int(y)),(int(12+56*q),int((12+56*q)*.55)),0,0,360,tuple(int(e) for e in col),3,cv2.LINE_AA) if q<.8 else 0
            line_(im,(x,y),(x,y-h),WHITE,7);cv2.circle(im,(int(x),int(y-h)),18,(20,20,30),-1,cv2.LINE_AA);cv2.circle(im,(int(x),int(y-h)),14,col,-1,cv2.LINE_AA)
            z=fit(name,70,820);wd=FN(XB,z).getlength(name)/2+24;put(im,txt(name,z,WHITE,7),clamp(x,wd+30,W-wd-30),y-h-62*np.sign(h if h else 1),.5+.5*back(v),min(1,v*2))
        return im
    return f
pin=lambda k,n,o=.3,col=GOLD,h=110:(*C[k],n,o,col,h)
# ---- graphics
def cal(t,s,d):
    im=X.bgstone(s,11,(180,146,98),.8);k=back(s/.45);w,h=720*k,760*k;x,y=W/2,790;rect(im,x-w/2+14,y-h/2+20,x+w/2+14,y+h/2+20,(30,20,10),.45);rect(im,x-w/2,y-h/2,x+w/2,y+h/2,(246,240,226));rect(im,x-w/2,y-h/2,x+w/2,y-h/2+190*k,(176,42,34))
    put(im,txt('AUGUST',118,WHITE,0,XB,(176,42,34)),x,y-h/2+96*k,k);put(im,txt('24',400,(24,24,34),0,XB,(246,240,226)),x,y+66*k,k)
    if s>.7:put(im,txt('AD 394',120,(176,42,34),0,XB,(246,240,226)),x,y+300,.6+.4*back((s-.7)/.3),1)
    return im
def fr(fn,o=0.):return lambda t,s,d:fn(t,s+o,d)
def frame(t):
    i=max(j for j,q in enumerate(SHOTS) if t>=q[0]-1e-6 or j==0);t0,fn,ov=SHOTS[i];t1=SHOTS[i+1][0] if i+1<len(SHOTS) else TOT;d=t1-t0;s=t-t0
    im=cv2.multiply(fn(t,s,d),VIG,scale=1/255)
    for o in ov:o(im,t,s,d)
    if i and s<.13:
        p0,pf,po=SHOTS[i-1];pd=t0-p0;pr_=cv2.multiply(pf(t,pd-.001,pd),VIG,scale=1/255);u=ease(s/.13);im=cv2.addWeighted(im,u,pr_,1-u,14*(1-u))
    caption(im,t);return im
def sound():
    import soundfile as sf,score
    from scipy.signal import resample_poly,butter,sosfilt
    sr=48000;N=int(TOT*sr);v,_=sf.read(f'tmp/{NAME}.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=sosfilt(butter(2,75,'high',fs=sr,output='sos'),v);v=v+.22*sosfilt(butter(2,[2600,6500],'band',fs=sr,output='sos'),v);v/=np.sqrt((v[np.abs(v)>.02]**2).mean());v*=.13;v=np.tanh(v*1.6)/1.6
    m=score.music(MUS,TOT+.1);m=np.pad(m,((0,max(0,N-len(m))),(0,0)))[:N];e=sosfilt(butter(1,3,fs=sr,output='sos'),np.abs(v));m=m*(1/(1+np.clip(e/.03,0,1)*.9))[:,None]*.42
    ev=[(.02,'boom',.35)]+list(SFX)
    for t,fn,ov in SHOTS[1:]:
        ev.append((max(0,t-.16),'whoosh',.2))
        for o in ov:ev.append((t+.14,o.kind,.4 if o.kind=='thud' else .1))
    x=score.effects(ev,TOT)[:N];x=np.pad(x,(0,N-len(x)));o=v[:,None]+m+x[:,None]*.5;o/=max(1,np.abs(o).max()/.95);sf.write(f'tmp/{NAME}_pre.wav',o.astype(np.float32),sr)
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',f'tmp/{NAME}_pre.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','-ac','2',f'tmp/{NAME}_mix.wav'])
def main(g):
    global MUS,SFX
    MUS,SFX=g['MUS'],g.get('SFX',[]);SHOTS.sort(key=lambda q:q[0]);md=sys.argv[2]
    if md=='mix':return sound()
    E.load_geo()
    if md=='still':
        k=float(sys.argv[3]) if len(sys.argv)>3 else .6;T=[(q[0]+((SHOTS[j+1][0] if j+1<len(SHOTS) else TOT)-q[0])*k) for j,q in enumerate(SHOTS)];ims=[cv2.resize(frame(t),(360,640),interpolation=cv2.INTER_AREA) for t in T];ln=[(SHOTS[j+1][0] if j+1<len(SHOTS) else TOT)-q[0] for j,q in enumerate(SHOTS)]
        for j,im in enumerate(ims):cv2.putText(im,f'{j} {T[j]:.1f} d{ln[j]:.1f}',(4,632),0,.55,(90,255,90),2)
        c=7;ims+=[np.zeros((640,360,3),np.uint8)]*(-len(ims)%c);cv2.imwrite(f'tmp/st_{NAME}.jpg',np.vstack([np.hstack(ims[i:i+c]) for i in range(0,len(ims),c)])[...,::-1],[1,86]);print(NAME,len(T),'max',round(max(ln),1));return
    n=round(TOT*FPS);i,m=map(int,md.split('/'));a,b=n*i//m,n*(i+1)//m
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-threads','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',f'out/{NAME}_{i}.mp4'],stdin=subprocess.PIPE)
    for k in range(a,b):p.stdin.write(frame(k/FPS).tobytes())
    p.stdin.close();assert p.wait()==0
