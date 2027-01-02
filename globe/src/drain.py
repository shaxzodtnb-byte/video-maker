from ui import *
from earth import earth,project
T=json.load(open('timing.json'))['drain'];S=T['s'];TOT=T['total'];CP=caps(S)
VOL=[(0,100),(50,98.65),(100,97.34),(120,96.82),(200,94.8),(300,92.2),(1000,75.1),(2000,51.8),(2500,40.7),(3000,30.1),(3800,15.4),(5000,2.43),(6000,.11),(7000,.03),(10000,0),(11000,0)]
left=lambda d:float(np.interp(d,*zip(*VOL)))
def hud(im,sea,t,t0=0,pct=False):
    d=int(round(-sea));d=d if d<300 else int(round(d/10)*10);s=f'−{d:,} m' if d else '0 m'
    put(im,txt('SEA LEVEL',38,CY,4,SB),W/2,212,1,ss(t,t0,t0+.15));put(im,txt(s,112,WHITE,9),W/2,300,1,ss(t,t0,t0+.15))
    if pct:
        p=left(-sea);x0,x1=230,850;rrect(im,x0-8,392,x1+8,436,22,(8,14,30),.8);rrect(im,x0,400,x0+max(28,(x1-x0)*p/100),428,14,(70,180,255),1);put(im,txt(f'{p:.0f}% OF THE WATER LEFT' if p>=1 else f'{max(p,.1):.1f}% OF THE WATER LEFT',40,WHITE,5),W/2,478,1)
def sh_hook(t,d):
    k=ss(t,.35,d);sea=-6200*k**1.5;im,C,G=earth('globe',(18+4*k,-48+16*k,2.5-.25*k,dict(sy=.12)),sea,t,exag=30,lod=0,depthcol=700,key=500.)
    big(im,'WHAT IF WE DRAINED',t,-1,250,86);big(im,'THE OCEANS?',t,-1,358,128,GOLD);return im
def sh_sea(t,d):
    k=ss(t,.5,2.3);im,C,G=earth('sea',(53.6-.3*t/d,2.2+.6*t/d,.36-.05*ss(t,0,d),dict(tilt=36+5*t/d,head=-4+6*t/d,sy=.02)),-52*k,t,exag=45,depthcol=38,foam=3,key=14.)
    hud(im,-52*k,t);x,y,_=project(C,52.6,-1.4);pin(im,x,y,'BRITAIN',t,.3,dy=-215)
    x,y,_=project(C,54.2,4.4);big(im,'DRY LAND',t,2.2,y+30,54,GOLD,x=x+40);return im
def sh_ber(t,d):
    k=ss(t,.2,1.1);im,C,G=earth('ber',(64.6,-170,.48-.05*t/d,dict(tilt=40,head=-5+5*t/d,sy=.05)),-52*k,t,exag=25,depthcol=38,foam=3,key=14.)
    hud(im,-52*k,t)
    P=[project(C,la,lo)[:2] for la,lo in((66.6,-177.5),(66.3,-174),(65.3,-171),(64.6,-167.5),(64.9,-164),(65.3,-160.5))];u=np.linspace(0,1,41);n=np.arange(6)/5;X=np.interp(u,n,[p[0] for p in P]);Y=np.interp(u,n,[p[1] for p in P]);X=np.convolve(np.pad(X,3,'edge'),np.ones(7)/7,'valid');Y=np.convolve(np.pad(Y,3,'edge'),np.ones(7)/7,'valid')
    q=ss(t,1.,1.95)*40
    for i in range(0,41,2):
        if i<=q:cv2.circle(im,(int(X[i]),int(Y[i])),11,(.1,.05,.03),-1,cv2.LINE_AA);cv2.circle(im,(int(X[i]),int(Y[i])),8,(.31,.78,1),-1,cv2.LINE_AA)
    big(im,'ASIA',t,.15,P[0][1]-70,76,x=max(150,P[0][0]-40));big(im,'AMERICA',t,.3,P[-1][1]-70,76,x=min(820,P[-1][0]+30));return im
def sh_ice(t,d):
    k=ss(t,-.2,1.);im,C,G=earth('globe',(-2+3*t/d,119+3*t/d,1.2-.06*t/d,dict(tilt=14,sy=.06)),-120*k,t,exag=30,depthcol=90,foam=0,key=40.)
    hud(im,-120*k,t);big(im,'20,000 YEARS AGO',t,.3,425,70,GOLD)
    x,y,_=project(C,-24,134);big(im,'AUSTRALIA',t,.3,y,58,x=x);x,y,_=project(C,4,109);big(im,'DRY LAND',t,.7,y,50,GOLD,x=max(175,x));return im
def sh_ridge(t,d):
    if t<2.55:
        k=ss(t,-.3,2.1);s=-1200-1550*k;im,C,G=earth('ridge',(33-2*t,-37+t,.62-.03*t,dict(tilt=44,head=18+2*t)),s,t,exag=24,depthcol=500,key=300.)
        hud(im,s,t,pct=True);x,y,_=project(C,36,-34.5);return im
    t-=2.55;s=-2750-60*t;im,C,G=earth('ridge',(40+1.6*t,-29.5-.4*t,.3,dict(tilt=63,head=-8+5*t,sy=-.05)),s,t,exag=20,depthcol=500,key=300.)
    big(im,'MID-ATLANTIC RIDGE',t,.05,285,84);big(im,'PART OF A 65,000 km CHAIN',t,.3,385,56,GOLD);return im
WR=cv2.imread('src/Titanic_wreck_bow.jpg').astype(np.float32)/255
def sh_ti(t,d):
    if t<1.75:
        k=ss(t,-.2,1.3);s=-2800-1050*k;im,C,G=earth('ti',(42.3-.2*t,-50.2,.36-.05*t,dict(tilt=46,head=-28+5*t,sy=.02)),s,t,exag=16,depthcol=300,key=200.)
        hud(im,s,t,pct=False);x,y,_=project(C,41.73,-49.95,-3800*16/6371000);pin(im,x,y,'TITANIC',t,.5,dy=-150,z=62);return im
    t-=1.75;k=t/2.4;z=(1.98+.34*k);h,w=WR.shape[:2];cx=lerp(.60,.66,k)*w;cy=lerp(.52,.47,k)*h;M=cv2.getRotationMatrix2D((cx,cy),lerp(-2.5,1,k),z);M[0,2]+=W/2-cx;M[1,2]+=H/2-cy
    im=cv2.warpAffine(WR,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101).clip(0,1);im=cv2.bilateralFilter(im,7,.06,5)
    g=ss(t,.1,1.3);warm=np.array([.86,1.02,1.12],np.float32);b=np.clip((np.clip(im-.03*g,0,1))**(1-.16*g)*(1-g+g*warm)*1.06,0,1);im=b
    r=np.random.RandomState(1)
    for i in range(70):
        x=(r.rand()*W+t*r.uniform(-60,60)+30*math.sin(t*2+i))%W;y=(r.rand()*H+t*r.uniform(40,160))%H;a=r.uniform(.15,.5);q=int(r.uniform(2,5));cv2.circle(im,(int(x),int(y)),q,[float(c) for c in im[int(y),int(x)]*(1-a)+a*np.array([.75,.9,1])],-1,cv2.LINE_AA)
    im[:520]*=np.linspace(.35,1,520,dtype=np.float32)[:,None,None];big(im,'THE REAL TITANIC',t,.05,255,86);big(im,'3,800 m DOWN',t,.25,355,76,GOLD);return im
def sh_85(t,d):
    im,C,G=earth('globe',(8,-30+34*t/d,2.35-.2*t/d,dict(sy=.16)),-3800,t,exag=30,depthcol=500,key=300.);k=ss(t,.0,1.1)
    hud(im,-3800,t,pct=True);return im
def sh_tr(t,d):
    k=ss(t,0,1.7);s=-3800-2250*k;im,C,G=earth('globe',(12+4*t/d,138+12*t/d,1.55-.18*t/d,dict(sy=.16,tilt=8)),s,t,exag=30,depthcol=700,key=300.)
    hud(im,s,t,pct=True);return im
def sh_mar(t,d):
    k=ss(t,0,2.4);s=-6000-4450*k;im,C,G=earth('mar',(11.9-.3*k,142.4,.36-.17*ss(t,0,d),dict(tilt=40+14*k,head=-25+22*t/d,sy=.02)),s,t,exag=9,depthcol=900,key=300.)
    hud(im,s-(0 if k<1 else 0),t);x,y,_=project(C,11.36,142.3,-10500*9/6371000);pin(im,x,y,'CHALLENGER DEEP',t,1.2,dy=-230,z=58,sub='−10,935 m');return im
def prof():
    E=np.load('p_mar.npy');i=int((20-11.36)/.01);j=int((142.3-134)/.01);p=E[i-48:i+48,j-3:j+4].mean(1)[::-1];return cv2.GaussianBlur(p[None],(0,0),1)[0]
PR=prof();EV=np.load('p_ev.npy')
def fbm(w,h,s,sy,seed):
    r=np.random.RandomState(seed);o=0
    for k in range(5):
        q=cv2.resize(r.randn(max(3,int(h/sy*2**k)),max(3,int(w/s*2**k))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);o=o+(1-2*np.abs(np.tanh(q)))*.55**k
    return o/2.2
FLT=fbm(W,H,300,110,4)
def mountain():
    """Everest as a lit relief: real skyline profile, ridged noise for the faces"""
    mw,mh=620,int(8849/10935*730);hh=np.interp(np.linspace(0,len(EV)-1,mw),np.arange(len(EV)),EV)/8849*mh;u=np.linspace(-1,1,mw);hh=np.maximum(hh,(1-np.abs(u)**.9)*mh*.62);hh+=np.interp(np.arange(mw),np.arange(0,mw+20,10),np.random.RandomState(8).randn(len(np.arange(0,mw+20,10)))*7)*(1-np.exp(-((u)/.05)**2));hh[mw//2-3:mw//2+3]=mh
    y=np.arange(mh+2)[:,None];top=mh-hh[None];dp=y-top;n=fbm(mw,mh+2,150,210,11)+.5*fbm(mw,mh+2,50,60,12);X=np.arange(mw)[None]-mw/2;ridge=np.cumsum(np.random.RandomState(3).randn(mh+2));ridge=cv2.GaussianBlur((ridge-np.linspace(ridge[0],ridge[-1],mh+2)).astype(np.float32)[None],(0,0),8)[0]*2.2
    z=-np.abs(X-ridge[:,None])*.9+n*46;gx=np.gradient(cv2.GaussianBlur(z.astype(np.float32),(0,0),1.4),axis=1);gy=np.gradient(cv2.GaussianBlur(z.astype(np.float32),(0,0),1.4),axis=0)
    l=np.clip((.75*gx+.35*gy+.9)/np.sqrt(1+gx**2+gy**2),0.08,1.5)*.72;sn=np.clip((mh*.50-y+70*n)/40,0,1)*np.clip(1.5-np.abs(gx)*.22,.35,1);rock=np.array([.40,.44,.52]);c=rock*(1-sn[...,None])+np.array([1.,.97,.95])*sn[...,None];ft=np.clip((mh-22+16*fbm(mw,mh+2,60,400,15)[0][None]-y)/5,0,1);return (c*l[...,None]*(1-.5*np.clip((y-mh+70)/70,0,1))[...,None]).astype(np.float32),(np.clip(dp+.5,0,1)*ft).astype(np.float32)[...,None]
MT=mountain()
def sh_ev(t,d):
    Y0,Y1=560,1290;yy=np.arange(H,dtype=np.float32)[:,None];xx=np.arange(W,dtype=np.float32)[None]
    q=np.clip((yy-Y0)/(Y1-Y0),0,1)[...,None];im=np.broadcast_to((1-q)*np.array([.85,.50,.14],np.float32)+q*np.array([.26,.10,.03],np.float32),(H,W,3)).copy();up=yy[:,0]<Y0;im[up]=np.array([.16,.07,.04])+np.array([.5,.3,.12])*(np.clip((yy[up]-100)/460,0,1)[...,None])**2
    for i in range(5):
        c=150+i*210+40*math.sin(t*.7+i);a=np.exp(-((xx-c-(yy-Y0)*.16)/(36+.05*(yy-Y0).clip(0)))**2)*np.clip(1-(yy-Y0)/620,0,1)*(yy>Y0)*.10;im+=a[...,None]*np.array([1,.95,.7],np.float32)
    sf=Y0+4*np.sin(xx[0]*.02+t*3)+3*np.sin(xx[0]*.047-t*2)
    fx=np.interp(xx[0],[0,W],[0,len(PR)-1]);f=np.interp(fx,np.arange(len(PR)),PR);fy=Y1-(f-f.min())/10935*(Y1-Y0);fy=np.minimum(fy,Y1-26)
    dp=yy-fy[None];m=np.clip(dp+.5,0,1)[...,None];gy=np.gradient(FLT,axis=0)*40+np.gradient(FLT,axis=1)*22;lit=np.clip(.62+.5*gy,.25,1.25)*(1-.72*np.clip(dp/620,0,1))+np.exp(-np.clip(dp,0,1e4)/16)*.35
    col=lit[...,None]*np.array([.27,.42,.66],np.float32)*(1+.15*FLT[...,None]);im=im*(1-m)+col.astype(np.float32)*m
    k=(t-.3)/.7;drop=-1300*(1-min(1,max(0,k))**2) if k<1 else -24*math.exp(-(k-1)*5)*abs(math.sin((k-1)*9));c,a=MT;h,w=a.shape[:2];x0=W//2-w//2;y0=int(Y1+8-h+drop);a0=max(0,-y0)
    if y0+h>0:
        r=im[y0+a0:y0+h,x0:x0+w];qq=q[y0+a0:y0+h]*(yy[y0+a0:y0+h]>Y0)[...,None];cc=c[a0:]*(1-.42*qq*np.array([.1,.6,1.]))+qq*np.array([.10,.05,.01]);r[:]=r*(1-a[a0:])+cc.astype(np.float32)*a[a0:]
    if 1<=k<1.9:
        r=np.random.RandomState(6)
        for i in range(40):
            v=r.uniform(-1,1);z=(k-1)/.9;px=W/2+v*(300+260*z**.5);py=Y1+r.uniform(-20,20)-120*z**.5*r.rand();R=int(20+70*z*r.rand());l=im[max(0,int(py)-R):int(py)+R,max(0,int(px)-R):int(px)+R]
            if l.size:
                Y,X=np.mgrid[0:l.shape[0],0:l.shape[1]];g=np.exp(-((X-R)**2+(Y-R)**2)/(R*R*.25))[...,None]*.16*(1-z);l[:]=l*(1-g)+g*np.array([.45,.6,.8])
    g=np.exp(-((yy-sf[None])/3.2)**2)[...,None]*(1-m);im=im*(1-g*.9)+g*.9
    big(im,'SEA LEVEL',t,.0,Y0-42,42,CY,x=200);big(im,'MOUNT EVEREST',t,1.05,275,92);big(im,'8,849 m TALL',t,1.25,372,66,GOLD)
    if t>2.0:
        k=ss(t,2.0,2.4);tp=Y1-8849/10935*(Y1-Y0);a=(Y0+tp)/2;h=(tp-Y0)/2*k-8;x=W//2
        for c,wd in(((.08,.05,.03),15),((.31,.78,1),8)):
            cv2.line(im,(x,int(a-h)),(x,int(a+h)),c,wd,cv2.LINE_AA)
            for s in(-1,1):cv2.line(im,(x-26,int(a+s*h)),(x+26,int(a+s*h)),c,wd,cv2.LINE_AA)
        big(im,'2 km OF WATER',t,2.1,a,54,GOLD,x=x+262)
    return im
def sh_end(t,d):
    k=ss(t,.1,d-.1);s=-10000*(1-k)**1.7;im,C,G=earth('globe',(18,-66+18*t/d,2.3+.2*t/d,dict(sy=.12)),s,t,exag=30,depthcol=700,key=400.);hud(im,s,t,pct=True);return im
st=lambda i:S[i]['a']-.1
SH=[(0,sh_hook),(st(1),sh_sea),(st(2),sh_ber),(st(3),sh_ice),(st(4),sh_ridge),(st(5),sh_ti),(st(6),sh_85),(st(7),sh_tr),(st(8),sh_mar),(st(9),sh_ev),(st(10),sh_end),(TOT,None)]
def frame(t):
    i=[j for j in range(len(SH)-1) if SH[j][0]<=t][-1];a,f=SH[i];b=SH[i+1][0];im=f(t-a,b-a);im=np.ascontiguousarray(im,np.float32)
    if t-a<.1 and i:im=im+.22*(1-(t-a)/.1)
    im=finish(im,t);caption(im,CP,t);return im
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[3:]] or [x for a,b in zip(SH,SH[1:]) for x in (a[0]+.3*(b[0]-a[0]),a[0]+.9*(b[0]-a[0]))];print([round(x,1) for x in ts]);stills(frame,ts,sys.argv[2])
    else:p,n=map(int,sys.argv[1].split('/'));encode(frame,TOT,f'out/drain_{p}.mp4',p,n)
