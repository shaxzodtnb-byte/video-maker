from ui import *
from eng3 import *
from earth import stars,earth,sunvec
from cells import flag,U
import cairosvg
T=json.load(open('timing.json'))['moon'];S=T['s'];TOT=T['total'];CP=caps(S);RM=1737400.
def load():
    f='moon_base.npz'
    if not os.path.exists(f):
        a=cv2.imread('gs/lroc4.tif',cv2.IMREAD_UNCHANGED).astype(np.float32);a/=65535. if a.max()>300 else 255.;a=a[...,:3]
        b=cv2.resize(cv2.imread('gs/moon8k.jpg').astype(np.float32)/255,(4096,2048),interpolation=cv2.INTER_AREA)
        g=a.mean(2);hp=g-cv2.GaussianBlur(g,(0,0),14);h=np.clip(cv2.GaussianBlur(hp,(0,0),1.0)*26000,-4000,4000);print('moon',a.shape,a.min(),a.max(),a.mean(),b.mean());np.savez(f,c=a,h=h.astype(np.float32))
    z=np.load(f);return z['c'],z['h']
COL,HT=load();HT=HT*2.2;COLM=mips(COL)
def part(n):
    z=np.load(n);I,D,s,fl=z['I'].astype(np.int32),z['D'],z['s'],z['fl'];k=len(s);hh,ww=I.shape
    la=np.pi/2-(np.arange(hh)[::4]+.5)*np.pi/hh;lo=-np.pi+(np.arange(ww)[::4]+.5)*2*np.pi/ww;LA,LO=np.meshgrid(la,lo,indexing='ij');p=np.stack([np.cos(LA)*np.cos(LO),np.cos(LA)*np.sin(LO),np.sin(LA)],-1);i=I[::4,::4]
    # extent of every cell around its centre, in azimuthal-equidistant coordinates, so that the flag covers it
    e=np.stack([-s[:,1],s[:,0],0*s[:,0]],1);e/=np.linalg.norm(e,axis=1)[:,None];n_=np.cross(s,e);d=np.clip((p*s[i]).sum(-1),-1,1);a=np.arccos(d);q=a/np.maximum(np.sin(a),1e-3);x=(p*e[i]).sum(-1)*q;y=(p*n_[i]).sum(-1)*q;B=np.zeros((k,4),np.float32)
    for j in range(k):
        m=i==j
        if m.sum()<3:B[j]=(0,0,.03,.0225);continue
        x0,x1=np.percentile(x[m],[1,99]);y0,y1=np.percentile(y[m],[1,99]);hw=max((x1-x0)/2,(y1-y0)/2*4/3)*1.03;B[j]=((x0+x1)/2,(y0+y1)/2,hw,hw*.75)
    return dict(I=I,D=D,s=s,e=e,n=n_,B=B,fl=fl,f=z['f'],rank=z['rank'] if 'rank' in z else None)
PA=part('cA.npz');PB=part('cB.npz');EMPTY=np.zeros(len(PB['s']),np.float32)
@njit(parallel=True,fastmath=True)
def heights(I,D,ht,lift,grow,hmx,bev):
    """raster of surface height: moon relief under, a bevelled slab where a country has landed. grow = reach of the spreading front (radians), measured by GD"""
    h,w=I.shape;o=np.zeros((h,w),np.float32);m=np.zeros((h,w),np.float32)
    for j in prange(h):
        for i in range(w):
            k=I[j,i];L=lift[k]
            if L>0:
                e=min(D[j,i],grow[j,i]);b=min(1.,max(0.,(e-.0045)/bev));b=b*(2-b) if b<1 else 1.
                if e>.0045:o[j,i]=ht[j,i]*.25+hmx*L*b;m[j,i]=1.;continue
            o[j,i]=ht[j,i]
    return o,m
@njit(parallel=True,fastmath=True)
def shade(G,col,I,D,M,s,e,n,B,fl,amb):
    H,W=G.shape[:2];O=np.zeros((H,W,3),np.float32);h0,w0=col.shape[:2];fh,fw=fl.shape[1:3];h1,w1=I.shape
    for j in prange(H):
        for i in range(W):
            g=G[j,i]
            if g[0]==0:
                d=max(0.,g[6]-1.);a=.10*math.exp(-d*16);O[j,i,0]=a;O[j,i,1]=a*.85;O[j,i,2]=a*.7;continue
            la,lo=g[1],g[2];dif=max(0.,g[4])*(.3+.7*g[5]);fr=max(0.,min(1.,g[6]));sp=g[0]-1
            x=(lo/math.pi+1)*w0/2-.5;y=min(max((.5-la/math.pi)*h0-.5,0.),h0-1.01);x0=int(math.floor(x));y0=int(y);fx=x-x0;fy=y-y0;x1=(x0+1)%w0;x0%=w0
            xi=int((lo/math.pi+1)*w1/2)%w1;yi=min(h1-1,int((.5-la/math.pi)*h1));k=I[yi,xi]
            if M[yi,xi]>0:
                p0,p1,p2=math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la);d=min(1.,max(-1.,p0*s[k,0]+p1*s[k,1]+p2*s[k,2]));a=math.acos(d);q=a/max(math.sin(a),1e-3)
                u=((p0*e[k,0]+p1*e[k,1]+p2*e[k,2])*q-B[k,0])/B[k,2]*.5+.5;v=.5-((p0*n[k,0]+p1*n[k,1]+p2*n[k,2])*q-B[k,1])/B[k,3]*.5
                u=min(1.,max(0.,u))*(fw-1.01);v=min(1.,max(0.,v))*(fh-1.01);a0=int(u);b0=int(v);u-=a0;v-=b0
                l=.30+.86*dif+sp**40*.25
                for c in range(3):
                    z=(fl[k,b0,a0,c]*(1-u)+fl[k,b0,a0+1,c]*u)*(1-v)+(fl[k,b0+1,a0,c]*(1-u)+fl[k,b0+1,a0+1,c]*u)*v;O[j,i,c]=(.03+.95*z)*l
            else:
                for c in range(3):
                    z=(col[y0,x0,c]*(1-fx)+col[y0,x1,c]*fx)*(1-fy)+(col[y0+1,x0,c]*(1-fx)+col[y0+1,x1,c]*fx)*fy;O[j,i,c]=min(1.,(z*1.2)**1.6)*(amb+1.05*dif)
            r=(1-fr)**4*.10
            for c in range(3):O[j,i,c]+=r
    return O
WIN=np.array([-math.pi,math.pi/2,2*math.pi/4096])
NOG=np.full((2048,4096),9.,np.float32)
def moon(c,P=PB,lift=EMPTY,grow=None,sun=(-52,34),thick=42000.,ex=1.,bev=.016,W=W,H=H,steps=40,amb=.10):
    C=cam(*c[:3],**c[3],W=W,H=H);h,M=heights(P['I'],P['D'],HT,lift.astype(np.float32),NOG if grow is None else grow,thick,bev)
    G=march(C,h,WIN,True,h,WIN,ex/RM,-6000.,thick*1.35 if lift.max()>0 else 6000.,-6000.,sunvec(c[0],c[1],*sun),W,H,steps)
    O=shade(G,COL,P['I'],P['D'],M,P['s'],P['e'],P['n'],P['B'],P['fl'],amb);O+=stars(C,W,H)*(G[...,:1]==0);return np.clip(O,0,1.2)**.86,C
def gdist(seed,wob=.10):
    la=np.pi/2-(np.arange(2048)+.5)*np.pi/2048;lo=-np.pi+(np.arange(4096)+.5)*2*np.pi/4096;LA,LO=np.meshgrid(la,lo,indexing='ij');p=np.stack([np.cos(LA)*np.cos(LO),np.cos(LA)*np.sin(LO),np.sin(LA)],-1);a=np.arccos(np.clip(p@seed,-1,1))
    n=np.sin(5*p[...,0]+2)*np.sin(6*p[...,1]+1)+.6*np.sin(11*p[...,1]+3)*np.sin(12*p[...,2])+.35*np.sin(23*p[...,0])*np.sin(21*p[...,2]+1);return (a+wob*n*np.minimum(1,a*2)).astype(np.float32)
GA=[gdist(s) for s in PA['s'][:3]]
LL=lambda s:(math.degrees(math.asin(s[2])),math.degrees(math.atan2(s[1],s[0])))
def bar(im,t,pct,y=410,lab=None):
    x0,x1=230,850;rrect(im,x0-8,y-8,x1+8,y+36,22,(8,14,30),.8)
    if pct>.3:rrect(im,x0,y,x0+max(28,(x1-x0)*min(1,pct/100)),y+28,14,(255,196,70),1)
    put(im,txt(lab or f'{pct:.0f}% OF THE MOON COVERED',40,WHITE,5),W/2,y+78)
ALL=np.ones(len(PB['s']),np.float32);ALL[-1]=0
def lifts(n,t=None,t0=None):
    """B-partition state when countries up to rank n have landed (n is a float; the newest ones are still popping up)"""
    r=PB['rank'];o=np.zeros(len(PB['s']),np.float32);k=(n-r)/max(3.,n*.03)
    for i in range(len(r)):o[i]=max(0,back(min(1,k[i]))) if k[i]>0 else 0
    return o
cum=np.cumsum([x['area'] for x in U])/37.93e6*100
def sh_hook(t,d):
    k=ss(t,0,d);im,C=moon((6,-60+70*k,2.55-.3*k,dict(sy=.14)),PB,ALL)
    big(im,'CAN EVERY COUNTRY',t,-1,250,88);big(im,'FIT ON THE MOON?',t,-1,352,104,GOLD);return im
ER=cv2.imread('src/NASA-Apollo8-Dec24-Earthrise.jpg').astype(np.float32)/255
def sh_size(t,d):
    if t<1.5:
        im,C=moon((4,-30+120*t,2.5-.1*t,dict(sy=.14)),PB,EMPTY,sun=(-50,46));big(im,'THE WHOLE MOON',t,.0,250,92);big(im,'37.9 MILLION km²',t,.15,350,78,GOLD);return im
    t-=1.5;im,C,G=earth('globe',(40,84+4*t,1.95-.1*t,dict(sy=.14)),0,t,exag=25,depthcol=500)
    from eng3 import project as pj
    big(im,'ASIA',t,.0,250,104);big(im,'44.6 MILLION km²',t,.12,350,78,GOLD)
    r=math.acos(1-2*37.93/510.07)*ss(t,.15,.6);P=[]
    la0,lo0=math.radians(45),math.radians(88)
    for a in np.linspace(0,2*np.pi,121):
        la=math.asin(math.sin(la0)*math.cos(r)+math.cos(la0)*math.sin(r)*math.cos(a));lo=lo0+math.atan2(math.sin(a)*math.sin(r)*math.cos(la0),math.cos(r)-math.sin(la0)*math.sin(la));x,y,v=pj(C,math.degrees(la),math.degrees(lo),.012);P.append((x,y))
    Q=np.array(P,np.float32).round().astype(np.int32)[None]
    l=im.copy();cv2.fillPoly(l,Q,(.85,.85,.88),cv2.LINE_AA);im=im*.62+l*.38;im=np.ascontiguousarray(im);cv2.polylines(im,Q,True,(.05,.04,.03),14,cv2.LINE_AA);cv2.polylines(im,Q,True,(1,1,1),7,cv2.LINE_AA)
    x,y,_=pj(C,45,88);big(im,'THE MOON',t,.45,y,74,x=x);big(im,'37.9 MILLION km²',t,.6,y+72,44,GOLD,x=x);return im
# ---- falling country shapes
def topo():
    j=json.load(open('npm/world-atlas-2.0.2/package/countries-50m.json'));sc,tr=j['transform']['scale'],j['transform']['translate'];A=[np.cumsum(np.array(a),0)*sc+tr for a in j['arcs']]
    def ring(r):
        o=[]
        for k in r:a=A[k] if k>=0 else A[~k][::-1];o.append(a if not o else a[1:])
        return np.vstack(o)
    return {g['properties']['name']:[ring(p[0]) for p in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']])] for g in j['objects']['countries']['geometries'] if g.get('arcs')}
def sprite(name,cc,c,w=520):
    R=[q for q in TP[name] if not(cc=='US' and q[:,0].mean()<-126)];la0,lo0=map(math.radians,c);P=[]
    for r in R:
        lo=np.radians(r[:,0]);la=np.radians(r[:,1]);dl=(lo-lo0+np.pi)%(2*np.pi)-np.pi;cz=np.sin(la0)*np.sin(la)+np.cos(la0)*np.cos(la)*np.cos(dl);k=np.sqrt(2/(1+cz));P.append(np.stack([k*np.cos(la)*np.sin(dl),-k*(np.cos(la0)*np.sin(la)-np.sin(la0)*np.cos(la)*np.cos(dl))],1))
    Ar=[abs(np.sum(p[:,0]*np.roll(p[:,1],1)-p[:,1]*np.roll(p[:,0],1))) for p in P];P=[p for p,a in zip(P,Ar) if a>max(Ar)*.0006];m=max(Ar);M=[p for p,a in zip(P,[a for a in Ar if a>m*.0006]) if a>m*.02]
    a=np.vstack(M);lo,hi=a.min(0),a.max(0);s=w/max(hi-lo);ow,oh=(hi-lo)*s;pad=40;cw,ch=int(ow+2*pad),int(oh+2*pad)
    mk=np.zeros((ch*2,cw*2),np.uint8);cv2.fillPoly(mk,[(((p-lo)*s+pad)*2).round().astype(np.int32) for p in P],255,cv2.LINE_AA);mk=cv2.resize(mk,(cw,ch),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    fw=int(max(ow,oh*4/3))+6;fh=int(fw*.75);f=flag(cc,fw+2,fh+2);y=(fh-int(oh))//2;x=(fw-int(ow))//2;F=np.zeros((ch,cw,3),np.float32);F[pad:pad+int(oh),pad:pad+int(ow)]=f[y:y+int(oh),x:x+int(ow)]
    F=cv2.dilate(F,np.ones((5,5)));b=cv2.GaussianBlur(mk,(0,0),5);gy=np.gradient(b,axis=0)*22+np.gradient(b,axis=1)*14;F=np.clip(F*(1+gy[...,None]),0,1.1)
    th=14;al=mk.copy();side=np.zeros_like(F)
    for i in range(th,0,-1):
        q=np.roll(mk,i,0);al=np.maximum(al,q)
    o=F*mk[...,None]+(F.mean((0,1))*.35)[None,None]*(al-mk)[...,None].clip(0);return np.dstack([o,al]).astype(np.float32)
TP=topo();SP=[(sprite(*a),x,t0) for a,x,t0 in((('Brazil','BR',(-14,-53),470),300,.0),(('Australia','AU',(-26,134),470),780,.4),(('Kazakhstan','KZ',(48,67),520),300,.8),(('United States of America','US',(39,-97),560),780,1.2),(('Argentina','AR',(-38,-65),420),300,1.6),(('Mexico','MX',(24,-102),460),780,2.))]
def sh_pour(t,d):
    n=150*ss(t,.75,d+.6)**2.2
    im,C=moon((8,-30+14*t,2.5,dict(sy=.34)),PB,EMPTY)
    yy=1100
    for sp,x,t0 in SP:
        k=(t-t0)/.78
        if k<=0 or k>=1:continue
        pop=min(1.05,max(0,back(k/.22)));y=620+(yy-90-620)*max(0,(k-.15)/.85)**1.7;m=ss(k,.5,1.);h,w=sp.shape[:2];xx=x+(W/2-x)*m*.75;sc=.62*pop*(1-.4*m);s=sp
        if m>.01: # melting: columns run down by different lengths, the shape sags and narrows
            X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(int(h*1.9),dtype=np.float32));r=np.random.RandomState(int(x));dr=np.interp(np.arange(w),np.linspace(0,w,14),r.uniform(.1,1,14));str_=1+m*(.15+.75*dr);s=cv2.remap(sp,X+m*9*np.sin(Y/26+t*9),Y/str_[None].astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
        put(im,s,xx,y+(s.shape[0]-h)*sc/2,sc,1-ss(k,.86,1.))
    big(im,'MELT THEM DOWN',t,.1,250,92);big(im,'POUR THEM ON',t,1.2,352,84,GOLD);return im
LAB=['RUSSIA','CANADA','UNITED STATES'];PC=[45.1,71.4,96.1]
def sh_big(i):
    def f(t,d):
        s=[LL(x) for x in PA['s'][:3]];la,lo=s[i];lf=np.zeros(4,np.float32);lf[:i]=1;lf[i]=1;g=NOG.copy();m=PA['I']==i;k=ss(t,0,min(1.5,d-.35));mx=float(GA[i][m].max());g[m]=(mx+.05)*k**.8-GA[i][m]
        im,C=moon((la*.55,lo-14+22*t/d,2.5,dict(sy=.16)),PA,lf,g,thick=52000,bev=.022);p0=PC[i-1] if i else 0
        big(im,LAB[i],t,.05,265,112);bar(im,t,p0+(PC[i]-p0)*k);return im
    return f
def sh_three(t,d):
    la,lo=LL(PA['s'][3]);im,C=moon((la*.5,lo-75+95*t/d,2.35-.1*t,dict(sy=.16)),PA,np.array([1,1,1,0],np.float32),thick=52000,bev=.022)
    big(im,'3 COUNTRIES',t,.0,265,120,GOLD);big(im,'AND THE MOON IS FULL',t,.35,378,66);return im
def sh_wipe(t,d):
    la,lo=LL(PA['s'][3]);k=ss(t,.05,.75);g=(1-k)*np.pi*1.15-gdist_top;im,C=moon((la*.5*(1-k)+4*k,lo+20+40*t,2.3+.1*t,dict(sy=.16)),PA,np.array([1,1,1,0],np.float32)*(1 if k<1 else 0),g,thick=52000,bev=.022)
    big(im,'START AGAIN',t,.35,265,104);big(im,'SMALLEST FIRST',t,1.1,375,84,GOLD);return im
gdist_top=gdist(np.array([-.25,.1,-.96])/np.linalg.norm([-.25,.1,-.96]))
CRD={c:np.dstack([flag(c,168,126),np.ones((126,168),np.float32)]) for c in('MC','NR','TV')}
def fcard(im,f,x,y,sc,a=1.):
    w,h=f.shape[1]*sc,f.shape[0]*sc
    if sc<.05:return
    rrect(im,x-w/2-7,y-h/2-7,x+w/2+7,y+h/2+7,14,(255,255,255),a);put(im,f,x,y,sc,a)
def sh_tiny(t,d):
    im,C=moon((-6+.6*t,20.3+.4*t,.60-.03*t,dict(tilt=46,head=10,sy=.02)),PB,EMPTY,sun=(-60,26),amb=.06,ex=.5)
    w=[q for g in CP for q in g[0] if q[0] in('Monaco.','Nauru.','Tuvalu.')];t0s=[q[1]-TSH for q in w]
    for (c,n,ar,la,lo),t0 in zip((('MC','MONACO','2 km²',1.5,14.3),('NR','NAURU','21 km²',-2.5,20.6),('TV','TUVALU','26 km²',1.5,27)),t0s):
        if t<t0:continue
        x,y,_=project(C,la,lo);k=back((t-t0)/.3);l=230*min(1,k);cv2.line(im,(int(x),int(y)),(int(x),int(y-l+60)),(1,1,1),5,cv2.LINE_AA);fcard(im,CRD[c],x,y-l,k);cv2.circle(im,(int(x),int(y)),5,(.31,.78,1),-1,cv2.LINE_AA);put(im,txt(n,44,WHITE,5),x,y-l-112,1,ss(t,t0,t0+.15));put(im,txt(ar,38,GOLD,5),x,y+44,1,ss(t,t0,t0+.15))
    return im
def cnt(im,t,n,pct):
    put(im,txt('COUNTRIES',38,CY,4,SB),W/2,212);put(im,txt(f'{int(n)}',124,WHITE,9),W/2,304);bar(im,t,pct)
def pc(n):return float(np.interp(n,np.arange(0,170),np.r_[0,cum[:169]]))
def sh_100(t,d):
    n=3+97*ss(t,.1,1.6);im,C=moon((6,-40+26*t,2.45-.08*t,dict(sy=.17)),PB,lifts(n+1.5 if n>99 else n));cnt(im,t,n,pc(n));return im
def sh_more(t,d):
    n=100+68*min(1,max(0,t/(d-.1)));im,C=moon((2,30+62*t,2.3,dict(sy=.17)),PB,lifts(n));cnt(im,t,min(168,n),pc(n));return im
CO=LL(PB['s'][-2]);HO=LL(PB['s'][-1])
def sh_co(t,d):
    lf=ALL.copy();t1=1.55;k=(t-t1)/.55;lf[-2]=0 if k<=0 else back(min(1,k))
    z=ss(t,0,1.2);z2=ss(t,2.7,3.6);im,C=moon((CO[0]-2,CO[1]+8-3*t+6*z2,2.1-.6*z+.25*z2,dict(sy=.25)),PB,lf);x,y,_=project(C,*CO,.03)
    n=169 if k>.1 else 168
    if t<t1 and t>.7:
        kk=ss(t,.7,t1);fcard(im,COF,lerp(W/2,x,kk),lerp(800,y,kk**2),1.15-.2*kk)
    if t1+.1<t<2.85:big(im,'COLOMBIA',t,t1+.1,y-150,76,x=x,t1=2.85)
    cnt(im,t,n,pc(n));return im
COF=flag('CO',240,180);COF=np.dstack([COF,np.ones(COF.shape[:2],np.float32)])
LEFT=[np.dstack([flag(c,132,99),np.ones((99,132),np.float32)]) for c in json.load(open('left.json'))[::-1]]
def sh_left(t,d):
    im,C=moon((8,CO[1]+10+26*t,3.75,dict(sy=-.012)),PB,ALL);cx=W/2;cy=H/2-.012*W
    for i,f in enumerate(LEFT):
        a=2*math.pi*i/24-.22*t;k=back((t-.1-.022*i)/.3);rr=462+10*math.sin(t*3+i*.8)*0+(1-min(1,max(0,k)))*120
        if t>.1+.022*i:fcard(im,f,cx+rr*math.cos(a),cy+rr*math.sin(a),.70*max(0,min(1.08,k)))
    big(im,'24 COUNTRIES',t,.0,250,110,GOLD);big(im,'NO ROOM LEFT',t,.4,358,80);return im
def sh_moons(t,d):
    im=np.zeros((H,W,3),np.float32);C=cam(0,20*0,2.5);im+=stars(C,W,H);w,h=540,500
    for i in range(4):
        k=ss(t,.15+i*.22,.45+i*.22)
        if k<=0:continue
        lf=ALL.copy();lf[-1]=1;g=None;P=PBF
        if i==3:
            la,lo=0,i*80+24*t;g=np.where(np.cos(LOG-math.radians(-60+80*3+24*0))>-.03,9.,-1.).astype(np.float32);g=HALF
        o,_=moon((5,[10,120,230,-90][i]+(20*t if i<3 else 10*t-15),2.72+1.2*(1-k),dict()),P,lf,g,W=w,H=h,steps=32);x0=(i%2)*w;y0=455+(i//2)*475;r=im[y0:y0+h,x0:x0+w];r[:]=np.maximum(r,o*k)
    big(im,'YOU WOULD NEED',t,.0,250,84);big(im,'3.5 MOONS',t,.9,360,124,GOLD);return im
PBF=dict(PB);PBF['fl']=PB['fl'].copy();_lo=-np.pi+(np.arange(4096)+.5)*2*np.pi/4096;LOG=np.tile(_lo[None],(2048,1));HALF=(np.pi/2+.03-np.abs((LOG-math.radians(-170)+np.pi)%(2*np.pi)-np.pi)).astype(np.float32)
st=lambda i:S[i]['a']-.1;TSH=st(8)
SH=[(0,sh_hook),(st(1),sh_size),(st(2),sh_pour),(st(3),sh_big(0)),(st(4),sh_big(1)),(st(5),sh_big(2)),(st(6),sh_three),(st(7),sh_wipe),(st(8),sh_tiny),(st(9),sh_100),(st(10),sh_more),(st(11),sh_co),(st(12),sh_left),(st(13),sh_moons),(TOT,None)]
def frame(t):
    i=[j for j in range(len(SH)-1) if SH[j][0]<=t][-1];a,f=SH[i];b=SH[i+1][0];im=f(t-a,b-a);im=np.ascontiguousarray(im,np.float32)
    if t-a<.1 and i:im=im+.18*(1-(t-a)/.1)
    im=finish(im,t);caption(im,CP,t,1550 if f in(sh_moons,sh_left) else 1480);return im
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[3:]] or [x for a,b in zip(SH,SH[1:]) for x in (a[0]+.35*(b[0]-a[0]),a[0]+.9*(b[0]-a[0]))];print([round(x,1) for x in ts]);stills(frame,ts,sys.argv[2])
    else:p,n=map(int,sys.argv[1].split('/'));encode(frame,TOT,f'out/moon_{p}.mp4',p,n)
