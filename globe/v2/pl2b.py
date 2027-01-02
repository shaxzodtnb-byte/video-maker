import pl2
from pl2 import *
b1='/tmp/w/bg/t/img%d.webp'
def wmk(s,y0,bluef=False):
    yy=np.arange(s.nh)[:,None];m=np.clip((yy-y0*s.k)/6,0,1)*np.ones((1,s.nw))
    if bluef:
        q=cv2.GaussianBlur(s.fg,(0,0),3);m=m*np.clip((q[...,0]-q[...,2]-.035)/.05,0,1);m=cv2.GaussianBlur(m.astype('f4'),(0,0),1.5)
    s.wm=m.astype('f4')
@functools.lru_cache(None)
def scene(n):
    if n=='crowd':return Scene(b1%0,wheel=(596,586,102))
    if n=='nyc':s=Scene(b1%1,water=(858,0,0));wmk(s,858);return s
    if n=='car':return Scene(b1%2,baked=(373,216,26))
    if n=='street':return Scene(b1%3,baked=(377,213,30))
    if n=='roof':return Scene(b1%4)
    if n=='valley':return Scene(b1%5,holes=6000,flat=713)
    if n=='lake':s=Scene(b1%6,halot=.008,water=(765,0,0));wmk(s,765,True);return s
    if n=='avenue':return Scene(b1%7)
@functools.lru_cache(None)
def P(n,N):
    if n=='moon':return moon(N)
    if n=='mars':d=K.sphere(TX('mars_1k_color'),N,lon=5.2,sun=(-.6,.25,.7),limb=.25,gain=1.1);return d
    if n=='venus':
        t=TX('venusmap');t=cv2.GaussianBlur(t,(0,0),2.5);t=t.mean(2,keepdims=True)*np.array([.72,.92,1.06],'f4')*.55+.38*np.array([.74,.93,1.02],'f4');return K.sphere(t,N,lon=1,sun=(-.7,.25,.55),limb=.35,gain=1.25)
    if n=='neptune':return K.sphere(TX('neptune'),N,lon=1,tilt=.45,sun=(-.65,.3,.65),limb=.4,gain=1.1)
    if n=='jup':d=K.jupiter(N);d[...,:3]*=1.05;return d
    if n=='sat':return sat(int(N*2.2),N/34.7)

def earthtex():
    e=np.load('/tmp/w/earth.npy',mmap_mode='r');return e
MILK=None
def space(seed=3):
    global MILK
    if MILK is None:
        r=np.random.RandomState(seed);a=np.zeros((H,W),'f4');n=1500;a[r.randint(0,H,n),r.randint(0,W,n)]=r.rand(n)**5*4+.25;a=cv2.GaussianBlur(a,(0,0),.9)*2
        c=cv2.resize(r.rand(24,14,3).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC);MILK=a[...,None]+np.clip(c-.55,0,1)*np.array([.10,.05,.06],'f4')
    return MILK
def orbit(t,d):
    """true scale: Earth 5.5 Jupiter radii from Jupiter's centre"""
    im=space().copy();P0=np.zeros((H,W,4),'f4');u=ss(t,0,d)
    R=85*(1+.12*u);a=R*5.377;b=a*.36;cx,cy=540,820;th=-2.5+t*2*math.pi/2.35
    ang=np.linspace(0,2*math.pi,200);pt=np.stack([cx+a*np.cos(ang),cy+b*np.sin(ang)],1)
    def seg(front):
        L=np.zeros((H,W),'f4')
        for i in range(199):
            m=math.sin((ang[i]+ang[i+1])/2)
            if (m>0)==front:
                ag=((th-ang[i])%(2*math.pi))/(2*math.pi);cv2.line(L,tuple((pt[i]*8).astype(int).tolist()),tuple((pt[i+1]*8).astype(int).tolist()),float(.22+.78*max(0,1-ag*1.25)),5,cv2.LINE_AA,3)
        return L[...,None]*np.array([.45,.85,1],'f4')
    im=im+seg(False);ex,ey=cx+a*math.cos(th),cy+b*math.sin(th)
    E=P('earthS',26);J=P('jup',int(R*2)) if 0 else cv2.resize(P('jup',260),(int(R*2),)*2,interpolation=cv2.INTER_AREA)
    def pe():
        put4(P0,E,ex,ey)
    if math.sin(th)<0:pe();put4(P0,J,cx,cy)
    else:put4(P0,J,cx,cy);pe()
    im=im*(1-P0[...,3:])+P0[...,:3];im=im+seg(True)*(1-(0 if math.sin(th)<0 else P('dummy',0) if 0 else 0))
    g=cv2.GaussianBlur(cv2.resize(P0[...,:3],(W//8,H//8)),(0,0),9);im=im+cv2.resize(g,(W,H))*.5
    put(im,txt('EARTH',44,(170,215,255),5),min(max(ex,120),960),ey-52)
    return tone(im)
def earthclose(t,d):
    """Earth in front, Jupiter filling the sky behind it"""
    im=space().copy();P0=np.zeros((H,W,4),'f4');put4(P0,P('jup',1240),470+26*t,700);N=430
    k=int(t*30);E=K.sphere(P('earthT',0),N,lon=2.9+t*.35,tilt=.35,sun=(-.75,.25,.55),limb=.3,gain=1.3)
    x,y=735-38*t,1085;r=(np.arange(N+120)+.5)-(N+120)/2;rr=np.hypot(*np.meshgrid(r,r))/(N/2);X=np.meshgrid(r,r)[0]/(N/2);h=np.exp(-np.maximum(0,rr-1)/.045)*(rr>.97)*np.clip(.55-X*.6,0,1);put4(P0,np.dstack([h*1.,h*.6,h*.25,h*0]).astype('f4'),x,y);put4(P0,E,x,y)
    return tone(im*(1-P0[...,3:])+P0[...,:3])
def suntex(seed=1):
    r=np.random.RandomState(seed);o=np.zeros((900,900),'f4')
    for n,w in((300,.34),(150,.26),(60,.2),(20,.2)):o+=w*cv2.resize(r.rand(n,n).astype('f4'),(900,900),interpolation=cv2.INTER_CUBIC)
    o=(o-o.min())/(o.max()-o.min());return o
def earthimg():
    d='/tmp/npx/solar-system/package/demo/img/earth/';a=cv2.resize(K.rd(d+'earthmap1k.jpg'),(2048,1024),interpolation=cv2.INTER_CUBIC);c=cv2.resize(K.rd(d+'earthcloudmap.jpg'),(2048,1024),interpolation=cv2.INTER_CUBIC)[...,:1]
    c=np.clip(c*1.1-.12,0,1)**1.7;return (np.clip(a,0,1)**1.1*(1-c)+c*.97).astype('f4')
SU=suntex(1);SU2=suntex(2)
def suncol(v):return np.dstack([np.clip(v*1.5-.95,0,1)*.9,np.clip(v*1.35-.28,0,1.),np.clip(v*2.2,0,1.15)]).astype('f4')
def sunsky(t,d):
    """the Sun's surface rolling over the crowd"""
    s=scene('crowd');u=ss(t,0,.8);R=1900;cy=-R+lerp(150,1230,u);yy,xx=np.mgrid[0:H,0:W].astype('f4');rr=np.hypot(xx-W/2,yy-cy);a=np.clip((R-rr)/3,0,1)
    dy=6*t;m=cv2.remap(SU,((xx*.75+12*np.sin(yy/90+t)+30*t)%900).astype('f4'),((yy*.75+60*t)%900).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)*.6+.4*cv2.remap(SU2,((xx*.5-40*t)%900).astype('f4'),((yy*.5+20*t)%900).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    c=suncol(.42+.62*m)*a[...,None];co=np.exp(-np.maximum(0,rr-R)/150)*(1-a);c+=co[...,None]*np.array([.12,.45,1.],'f4')*.9
    im=s.render(t,d,[],u*1.9,(.25,.6,1),rim=0,zoom=(1.03,1.09));Q=s.lastM
    return tone(im*(1-Q*a[...,None]*.9)+c*Q)
def suncut(t,d):
    """true scale: Sun centred where the Moon is, Earth inside"""
    im=space().copy();cx,cy=540,760;R=430;yy,xx=np.mgrid[0:H,0:W].astype('f4');rr=np.hypot(xx-cx,yy-cy);a=np.clip((R-rr)/2,0,1);z=np.sqrt(np.clip(1-(rr/R)**2,0,1))
    m=cv2.remap(SU,(((xx-cx)/(.35+z)*1.1+20*t)%900).astype('f4'),(((yy-cy)/(.35+z)*1.1)%900).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    c=suncol((.40+.55*m)*(.62+.42*z));im=im*(1-a[...,None])+c*a[...,None]*.92;im+=np.exp(-np.maximum(0,rr-R)/70)[...,None]*(1-a[...,None])*np.array([.1,.42,1.],'f4')*.8
    ro=R*384400/696000;L=np.zeros((H,W),'f4')
    for i in range(0,72,2):cv2.ellipse(L,(cx,cy),(int(ro),int(ro)),0,i*5+t*12,i*5+5+t*12,1.,5,cv2.LINE_AA)
    im=im*(1-L[...,None]*.8)+L[...,None]*.8
    th=.5+t*.5;ex,ey=cx+ro*math.cos(th),cy+ro*math.sin(th);k=back(min(1,t/.35));E=P('earthS',64);P0=np.zeros((H,W,4),'f4');h=np.clip(1.12-np.hypot(xx-ex,yy-ey)/46/max(k,.1),0,1)*.75;im=im*(1-h[...,None]);put4(P0,cv2.resize(E,None,fx=max(k,.1),fy=max(k,.1)),ex,ey);im=im*(1-P0[...,3:])+P0[...,:3]
    put(im,txt('EARTH',56,WHITE,6),ex,ey+78,1,ss(t,.15,.3));return tone(im)
_P=P
@functools.lru_cache(None)
def P(n,N):
    if n=='earthT':return EARTH()
    if n=='earthS':return K.sphere(EARTH(),N*4,lon=3.4,tilt=.3,sun=(-.6,.3,.75),limb=.2,gain=1.5) if 0 else cv2.resize(K.sphere(EARTH(),N*4,lon=3.4,tilt=.3,sun=(-.6,.3,.75),limb=.2,gain=1.5),(N,N),interpolation=cv2.INTER_AREA)
    return _P(n,N)
@functools.lru_cache(None)
def EARTH():return earthimg()

VT=None
def spin(n,N,t):
    """planets that really turn while we look at them"""
    global VT
    if n=='mars':return K.sphere(TX_('mars_1k_color'),N,lon=5.2+t*.13,sun=(-.6,.25,.7),limb=.25,gain=1.1)
    if n=='neptune':return K.sphere(TX_('neptune'),N,lon=1+t*.16,tilt=.45,sun=(-.65,.3,.65),limb=.4,gain=1.1)
    if VT is None:
        v=TX('venusmap');v=cv2.GaussianBlur(v,(0,0),2.5);VT=v.mean(2,keepdims=True)*np.array([.72,.92,1.06],'f4')*.55+.38*np.array([.74,.93,1.02],'f4')
    return K.sphere(VT,N,lon=1+t*.13,sun=(-.7,.25,.55),limb=.35,gain=1.25)
@functools.lru_cache(None)
def TX_(n):return TX(n)
CR=(.72,.86,1);ZM=K
J=lambda n,x,y,r=0:None
def two(t,name,sub):lab(None,t,name,sub)
SC=dict(
 hookA=lambda t,d:scene('crowd').render(t,d,[(P('jup',1180),600,590-16*t)],.6,CR,zoom=(1.0,1.07)),
 hookB=lambda t,d:scene('roof').render(t,d,[(P('sat',640),560,560-10*t)],.5,CR,zoom=(1.04,1.1)),
 moon=lambda t,d:scene('street').render(t,d,[(P('moon',190),540,660-10*t)],.2,(1,.95,.9),rim=0,zoom=(1.0,1.05)),
 mars=lambda t,d:scene('car').render(t,d,[(spin('mars',371,t),610,640-10*t),(P('moon',190),215,800-10*t)],.25,(.5,.72,1),zoom=(1.0,1.05)),
 venus=lambda t,d:scene('lake').render(t,d,[(spin('venus',661,t),470,720-9*t),(P('moon',190),935,905-9*t)],.3+.45*ss(t,1.9,2.6),(.8,.95,1),rim=.05,zoom=(1.0,1.05),exp=1+.55*ss(t,1.9,2.6)),
 neptune=lambda t,d:scene('nyc').render(t,d,[(spin('neptune',742,t),580,760-12*t),(P('moon',52),130,600-12*t)],.45,(1,.72,.45),zoom=(1.0,1.06)),
 saturn=lambda t,d:scene('valley').render(t,d,[(P('sat',833),540,850-9*t),(P('moon',24),130,520-9*t)],.5,CR,zoom=(1.0,1.06)),
 jup=lambda t,d:scene('avenue').render(t,d,[(P('jup',1400),640,1110-22*t)],.6,CR,zoom=(1.0,1.05)),
 bright=lambda t,d:bright(t,d),
 close=earthclose,orbit=orbit,sunA=sunsky,sunB=suncut,
 o1=lambda t,d:scene('street').render(t,d,[(P('mars',371),540,660)],.35,(.5,.72,1),rim=.05,zoom=(1.05,1.08)),
 o2=lambda t,d:scene('street').render(t,d,[(P('neptune',700),540,660)],.5,(1,.72,.45),rim=.05,zoom=(1.08,1.11)),
 o3=lambda t,d:scene('street').render(t,d,[(P('sat',600),540,640)],.5,CR,rim=.05,zoom=(1.11,1.14)),
 o4=lambda t,d:scene('street').render(t,d,[(P('jup',1180),600,720)],.6,CR,rim=.05,zoom=(1.14,1.2)),
)
def bright(t,d):
    u=ss(t,.15,1.5);s=scene('roof');im=s.render(t,d,[(P('jup',1180),600,560-10*t)],.6+.9*u,CR,rim=.1,zoom=(1.0,1.05),exp=1+.3*u,sky2=(.34,.26,.2),skyl=u*1.0);return im
a=A
SH=[('hookA',0,1.35),('hookB',1.35,a[1]),('moon',a[1],a[2]),('mars',a[2],a[3]),('venus',a[3],a[4]),('neptune',a[4],a[5]),('saturn',a[5],a[6]),('jup',a[6],a[7]),('bright',a[7],a[8]),('close',a[8],a[8]+1.95),('orbit',a[8]+1.95,a[9]),('sunA',a[9],a[9]+1.2),('sunB',a[9]+1.2,a[10]),('o1',a[10],a[10]+.35),('o2',a[10]+.35,a[10]+.7),('o3',a[10]+.7,a[10]+1.05),('o4',a[10]+1.05,TOT+1)]
LB=dict(moon=('THE MOON','real size'),mars=('MARS','2× wider'),venus=('VENUS','3.5× wider'),neptune=('NEPTUNE','14× wider'),saturn=('SATURN','rings: 75 Moons wide'),jup=('JUPITER','40× wider'),orbit=('1 LAP','every 1.5 days'),sunA=('THE SUN',None))
def frame(t):
    for n,x,y in SH:
        if x<=t<y:break
    u=t-x;pl2.PSC=lerp(.8,1,back(u/.35)) if x>0 and n not in('close','orbit','sunA','sunB','bright') else 1.;im=SC[n](u,y-x)
    if n in('mars','venus'):
        mx,my,k=dict(mars=(215,800-10*u,1.05),venus=(935,905-9*u,1.05))[n];put(im,txt('OUR MOON',36,(225,232,245),5),min(mx,930),my+128,1,ss(u,.3,.5))
    if n in('neptune','saturn'):
        mx,my=dict(neptune=(130,600-12*u),saturn=(130,520-9*u))[n];put(im,txt('OUR MOON',36,(225,232,245),5),mx+8,my+(56 if n=='neptune' else 44),1,ss(u,.3,.5))
    fl=max(0,1-u/.13) if x>0 else 0
    im=im+fl**2*.35
    im=finish(im,t)
    if n in LB:
        q=LB[n]
        if n=='venus' and u>1.95:lab(im,9,q[0],None,y=170);big(im,'70× brighter',u,1.95,170+130*.98,64,GOLD)
        else:lab(im,u,*q,y=170)
    caption(im,CP,t,{'moon':1640,'o1':1640,'o2':1640,'o3':1640,'o4':1640,'hookB':1530,'bright':1530}.get(n,1420));return im
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(v) for v in sys.argv[3:]] or [x+min(.75,(min(y,TOT)-x)*.6) for n,x,y in SH];o=[cv2.resize(np.clip(frame(t),0,1),(480,853),interpolation=cv2.INTER_AREA) for t in ts]
        while len(o)%6:o.append(o[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(o[i:i+6]) for i in range(0,len(o),6)])*255,[1,88])
    else:
        p,q=map(int,sys.argv[1].split('/'));encode(frame,TOT,f'out/planets2_{p}.mp4',p,q)
