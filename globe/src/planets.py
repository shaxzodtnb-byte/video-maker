from ui import *
from scape import *
import earth as EA
T=json.load(open('timing.json'))['planets'];S=T['s'];TOT=T['total'];CP=caps(S);JF='px/jupiter.jpg' if os.path.getsize('px/jupiter.jpg')>10**5 else 'px/jupitermap.jpg'
def rs(t,w):return cv2.resize(t,(w,w//2),interpolation=cv2.INTER_AREA) if t.shape[1]>w else t
TX=dict(moon=rs(tex('px/moon.jpg',1.25),4096),mars=tex('px/mars_1k_color.jpg',1.5),venus=tex('px/venusmap.jpg',1.5),neptune=tex('px/neptune.jpg',1.6),saturn=rs(tex('px/saturn.jpg',.72),2048),jupiter=rs(tex(JF,.80),4096),sun=tex('px/sunmap.jpg',1.6))
g=TX['neptune'].mean(2,keepdims=True);TX['neptune']=(TX['neptune']*.75+g*np.array([1.25,1.0,.6],np.float32)*.35).astype(np.float32)
DI=dict(moon=3474.8,mars=6779,venus=12104,neptune=49244,saturn=116464,jupiter=139822);DM=384400.
LS=dict(fuji=(dict(wl=.5),(34.985,138.53,60)),mv=(dict(),(37.09,-109.99,1720)),lof=(dict(wl=.5),(67.90,13.38,25)),tor=(dict(wl=76.2),(-51.0585,-72.80,100)),gc=(dict(),(36.060,-112.105,2260)),mat=(dict(),(45.985,7.785,3190)))
PAL=dict(fuji=dict(pal=[(.05,.10,.07),(.10,.11,.13),(.9,.88,.85)],snow=2400),mv=dict(pal=[(.10,.20,.38),(.09,.19,.45),(0,0,0)],strata=70),lof=dict(pal=[(.05,.12,.09),(.13,.14,.15),(.9,.88,.85)],snow=420),tor=dict(pal=[(.06,.15,.13),(.17,.18,.21),(.9,.88,.85)],snow=1250),gc=dict(pal=[(.10,.19,.28),(.12,.23,.46),(0,0,0)],strata=190),mat=dict(pal=[(.10,.14,.15),(.18,.19,.20),(.95,.92,.88)],snow=2700))
_L={}
def land(n):
    if n not in _L:_L[n]=Land(n,**LS[n][0]);_L[n].E=np.minimum(_L[n].E,4600 if n!='tor' else 2900)
    return _L[n]
SKY=dict(dusk=((.26,.40,.95),(.22,.14,.22),(.055,.022,.012)),blue=((.62,.50,.42),(.30,.14,.07),(.06,.022,.01)),rose=((.52,.44,.80),(.33,.17,.19),(.07,.028,.02)),night=((.10,.060,.035),(.035,.017,.009),(.010,.005,.003)),gold=((.20,.45,1.0),(.22,.22,.38),(.07,.035,.025)))
def sky(kind,hy,ex=1.,star=.8,seed=3,dx=0,dy=0):
    c=[np.array(q,np.float32) for q in SKY[kind]];y=np.clip((hy-np.arange(H,dtype=np.float32))/hy,0,1)[:,None];a=np.exp(-y*5.5);b=np.exp(-y*1.7)
    g=(c[2]+(c[1]-c[2])*b+(c[0]-c[1])*a)[:,None]*ex;g=np.broadcast_to(g,(H,W,3)).astype(np.float32);return g.copy(),g+starf(W,H,seed,900,dx,dy)*star*(y[:,None]**.7)
TX['mars']=TX['mars']*np.array([.55,.85,1.2],np.float32)
_v=cv2.GaussianBlur(TX['venus'].mean(2),(0,0),14,sigmaY=5);_v=(_v-_v.mean())/_v.std();_y,_x=np.mgrid[0:512,0:1024].astype(np.float32);_v=cv2.remap(_v,(_x+np.abs(_y-256)*.9)%1023,_y,1);TX['venus']=(np.clip(.62+.075*_v,0,1)[...,None]*np.array([.62,.88,1.02],np.float32)).astype(np.float32)
def ang(km):return 2*math.asin(km/2/DM)
def rpx(name,fov):return math.tan(ang(DI[name])/2)/(math.tan(math.radians(fov)/2)/(W/2))
SP=dict(moon=.0,mars=.12,venus=.05,neptune=.35,saturn=.4,jupiter=.35)
def planet(s,day,name,x,y,fov,t,sc=1.,sun=(-.72,.22,.66),ex=1.,lon=0.,roll=.12,inc=.30):
    R=rpx(name,fov)*sc
    if R<1:return R
    yy,xx=np.mgrid[0:H:8,0:W:8].astype(np.float32);d=np.sqrt((xx-x)**2+(yy-y)**2);c=dict(mars=(.35,.55,1),neptune=(1,.65,.35),moon=(.9,.95,1),venus=(.75,.92,1),saturn=(.6,.8,1),jupiter=(.6,.8,1))[name];gl=np.exp(-np.clip(d-R,0,None)/(R*.35+26))*.13+np.exp(-np.clip(d-R,0,None)/(R*.9+120))*.05
    s+=cv2.resize(gl,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*np.array(c,np.float32)*ex*min(1,R/20)
    n=np.linalg.norm(sun);u=[q/n for q in sun]
    if name=='saturn':ring(s,x,y,R,inc,roll,False,day,ex*.8,sun)
    paste(s,globe(TX[name],lon+SP[name]*t,inc if name=='saturn' else .06,u,R,W,H,x,y,roll,.45 if name not in('moon','mars') else .15),x,y,day,ex)
    if name=='saturn':ring(s,x,y,R,inc,roll,True,day,ex*.8,sun)
    return R
def view(n,az,fov,hy,sk,t,dxm=0.,sun=(-75,13),amb=(.20,.13,.10),lc=(.8,1.2,1.9),haze=None,hd=130000,rip=1.,dalt=0,**k):
    L=land(n);la,lo,al=LS[n][1];return scene(L,la,lo,al+dalt,az,fov,hy,sk.astype(np.float32),t,sun=(az+sun[0],sun[1]),amb=amb,lc=lc,haze=haze if haze is not None else tuple(sk[max(0,int(hy)-6),:].mean(0)*.75),hd=hd,dxm=dxm,rip=rip,**PAL[n])[0]
def head(im,a,b,t,t0=.1,y=230):big(im,a,t,t0,y,128);big(im,b,t,t0+.22,y+118,66,GOLD)
def ours(im,x,y,R,t,t0,sc=1,dy=78):
    """our Moon at the same scale"""
    k=ss(t,t0,t0+.25)
    if k<=0:return
    cv2.circle(im,(int(x),int(y)),int(max(R+13,26)*(.6+.4*k)),(.45*k,.85*k,1.*k),3,cv2.LINE_AA);put(im,txt('OUR MOON',36,GOLD,5),x,y+max(R+13,26)+34,1,k)
pop=lambda t,t0,d=.45:max(.02,back((t-t0)/d)) if t>t0 else 0
def sh_hook(t,d):
    hy=1120;fov=45;day,s=sky('blue',hy,.75,.9);q=[(0,'moon'),(.4,'neptune'),(.9,'jupiter'),(1.6,'saturn')];i=[j for j in range(4) if q[j][0]<=t][-1];n=q[i][1];a=t-q[i][0];k=1 if i==0 else lerp(.35,1,min(1.15,back(a/.3)))
    planet(s,day,n,540,660,fov,t,k*(1 if n!='moon' else 1),lon=dict(moon=0,neptune=1,jupiter=3.4,saturn=0)[n],ex=1.25,roll=-.28,**(dict(sun=(-.5,.3,.8)) if n=='saturn' else {}));im=tone(view('tor',306,fov,hy,s,t,dxm=-60+50*t),1.35)
    big(im,'WHAT IF THE MOON',t,-1,215,88);big(im,'WAS REPLACED?',t,-1,318,106,GOLD)
    if not i:ours(im,540,660,6,t,-1)
    return im
def sh_moon(t,d):
    hy=1170;fov=9;day,s=sky('dusk',hy,.6,.9,5);x,y=690,590-10*t;R=planet(s,day,'moon',x,y,fov,t,ex=1.3);im=tone(view('fuji',27.3,fov,hy,s,t,dxm=-900+300*t),1.35)
    head(im,'OUR MOON','HALF A DEGREE WIDE',t)
    # thumb at arm's length is about 2 degrees wide: it slides over the Moon
    k=ss(t,1.3,1.85);r=math.tan(math.radians(1.0))/(math.tan(math.radians(fov)/2)/(W/2));o=900*(1-k);thumb(im,x+.78*o,y+.62*o,r,k,51);return im
def thumb(im,x,y,r,k,rot):
    if k<=.01:return
    h=1100;w=int(r*2.6);Y,X=np.mgrid[0:h,0:w].astype(np.float32);u=(X-w/2)/r;v=Y/r
    hw=np.where(v<1.15,np.sqrt(np.clip(1-((1.15-v)/1.15)**2,0,1))**.9,1-.07*np.exp(-((v-2.3)/.5)**2)+.10*np.clip((v-2.6)/1.5,0,1));q=u/np.maximum(hw,.02);a=np.clip((1-np.abs(q))*r*hw+.5,0,1)*(v>=.03)*(hw>.06);z=np.sqrt(np.clip(1-q*q,0,1))
    l=.30+.55*z+.28*np.clip(-q,0,1);c=np.array([.36,.50,.80],np.float32)*l[...,None]
    nv=(v-.95)/.82;nu=u/.66;f=(np.abs(nu)**2.6+np.abs(nv)**2.8);m=np.clip((1-f)*14,0,1)[...,None];nl=(.62+.42*np.exp(-((nu+.35)/.28)**2)-.12*nu**2)[...,None];c=c*(1-m)+m*np.array([.66,.72,.93],np.float32)*nl;lu=np.clip((v-1.42)*6-2*nu**2*-1,0,1)*0
    e=np.exp(-((f-1.12)/.16)**2)[...,None]*.28;c*=1-e
    for vv,ww in((2.15,.045),(2.28,.035),(2.42,.045)):c*=1-.20*np.exp(-((v-vv-.05*u*u)/ww)**2)[...,None]*(np.abs(q)<.86)[...,None]
    c=c*.92;o=np.dstack([c*a[...,None],a]).astype(np.float32);M=cv2.getRotationMatrix2D((w/2,r*1.1),rot,1);M[0,2]+=x-w/2;M[1,2]+=y-r*1.1;o=cv2.warpAffine(o,M,(W,H),flags=cv2.INTER_LINEAR);im[:]=im*(1-o[...,3:])+o[...,:3]
def sh_mars(t,d):
    hy=1200;fov=9;day,s=sky('gold',hy,.5,.9,6);k=lerp(.51,1,pop(t,.25));planet(s,day,'mars',500,690-14*t,fov,t,k,lon=1.2,ex=1.7,sun=(-.6,.2,.77));R=planet(s,day,'moon',840,640-14*t,fov,t,ex=1.2)
    im=tone(view('mv',208,fov,hy,s,t,dxm=-90+70*t,sun=(-62,10)),1.35);head(im,'MARS','2× WIDER',t);ours(im,840,640-14*t,R,t,.5);return im
def sh_venus(t,d):
    hy=1150;fov=12;day,s=sky('rose',hy,.8,.8,7);k=lerp(.29,1,pop(t,.25));fl_=ss(t,2.0,2.7);planet(s,day,'venus',470,650-12*t,fov,t,k,lon=2.,ex=1.15+1.3*fl_,sun=(-.5,.25,.83));R=planet(s,day,'moon',845,600-12*t,fov,t,ex=1.)
    if fl_>0:
        yy,xx=np.mgrid[0:H:8,0:W:8].astype(np.float32);d_=np.hypot(xx-470,yy-650+12*t);s+=cv2.resize(np.exp(-d_/190)*.5+np.exp(-d_/500)*.25,(W,H))[...,None]*np.array([.8,.93,1],np.float32)*fl_
    g=1+.8*fl_;im=tone(view('lof',285,fov,hy,s,t,dxm=-160+75*t,amb=(.20*g,.14*g,.11*g),lc=(.8*g,1.1*g,1.5*g)),1.35)
    if t<1.95:head(im,'VENUS','3.5× WIDER',t)
    else:big(im,'VENUS',t,-1,230,128);big(im,'70× BRIGHTER',t,1.95,348,76,GOLD)
    ours(im,845,600-12*t,R,t,.5);return im
def sh_nep(t,d):
    hy=1150;fov=20;day,s=sky('blue',hy,.6,1.,8);k=lerp(.07,1,pop(t,.15,.5));planet(s,day,'neptune',470,700-10*t,fov,t,k,lon=.6,ex=1.2);R=planet(s,day,'moon',905,560-10*t,fov,t,ex=1.2)
    im=tone(view('tor',306,fov,hy,s,t,dxm=-170+90*t),1.4);head(im,'NEPTUNE','14× WIDER',t);ours(im,905,560-10*t,R,t,.5);return im
def sh_sat(t,d):
    hy=1130;fov=50;day,s=sky('rose',hy,.55,1.,9);k=lerp(.05,1,pop(t,.15,.55));planet(s,day,'saturn',540,690-8*t,fov,t,k,ex=1.25,roll=-.30+.02*t,inc=.33,sun=(-.5,.3,.8));R=planet(s,day,'moon',880,960-8*t,fov,t,ex=1.3)
    im=tone(view('gc',15,fov,hy,s,t,dxm=-90+50*t,sun=(-70,16),lc=(.9,1.15,1.5),dalt=40),1.35);head(im,'SATURN','RINGS: 75 MOONS WIDE',t);ours(im,880,960-8*t,R,t,.6);return im
def sh_jup(t,d):
    hy=1180;fov=32;day,s=sky('dusk',hy,.65,1.,10);k=lerp(.05,1,pop(t,.3,.55));planet(s,day,'jupiter',520,800-14*t,fov,t,k,lon=3.3,ex=1.2);R=planet(s,day,'moon',975,480-14*t,fov,t,ex=1.3)
    im=tone(view('mat',262,fov,hy,s,t,dxm=-70+50*t,sun=(-80,12),lc=(1.,1.2,1.7)),1.35);head(im,'JUPITER','40× WIDER',t);ours(im,960,480-14*t,R,t,.6);return im
def sh_bright(t,d):
    hy=1150;fov=45;k=ss(t,.75,1.15);day,s=sky('night',hy,1+5*k,1.3*(1-.85*k),11)
    if t<.8:planet(s,day,'moon',540,690,fov,t,ex=1.6,sun=(0,0,1))
    else:planet(s,day,'jupiter',540,690,fov,t,lerp(.05,1,back((t-.75)/.4)),lon=3.6,ex=1.5,sun=(0,0,1))
    b=.012+.30*k;im=tone(view('gc',15,fov,hy,s,t,dalt=40,dxm=-60+40*t,sun=(-50,34),amb=(b*.8,b*.62,b*.5),lc=(b*2.2,b*2.6,b*3.0)),1.35)
    if t<.8:big(im,'FULL MOON',t,0,250,110)
    else:big(im,'FULL JUPITER',t,.8,230,112);big(im,'7,000× BRIGHTER',t,.95,345,78,GOLD)
    return im
def space(seed,t,sp=8):return starf(W,H,seed,1500,sp*t,0)*.9
def sh_orbit(t,d):
    if t<2.15:
        s=space(12,t,5).astype(np.float32);R=88;a=R*384400/69911;cx,cy=540,760;el=.42;ph=-.9+3.6*t;im=s
        def arc(u0,u1,c,w,al):
            p=np.array([(cx+a*math.cos(u),cy+a*el*math.sin(u)) for u in np.linspace(u0,u1,90)])
            for i in range(89):
                f=al if isinstance(al,float) else (i/89)**1.5;q0,q1=p[i],p[i+1];cv2.line(im,(int(q0[0]*16),int(q0[1]*16)),(int(q1[0]*16),int(q1[1]*16)),[v*f for v in c],w,cv2.LINE_AA,4)
        arc(math.pi,2*math.pi,(.5,.36,.2),3,.9);X,Y=cx+a*math.cos(ph),cy+a*el*math.sin(ph);back_=math.sin(ph)<0
        day=np.zeros_like(im)
        def ear():
            q=globe(ET,t*2,.3,(-.8,.1,.59),11,W,H,X,Y);paste(im,q,X,Y,day,1.6)
        if back_:arc(ph-2.2,ph,(1,.8,.35),5,'f');ear()
        paste(im,globe(TX['jupiter'],3.3+t*.8,.15,(-.38,.1,.92),R,W,H,cx,cy,.05),cx,cy,day,1.3)
        arc(0,math.pi,(.5,.36,.2),3,.9)
        if not back_:arc(ph-2.2,ph,(1,.8,.35),5,'f');ear()
        im=tone(im,1.3);big(im,'EARTH',t,.15,Y+(-46 if back_ else 48),44,CY,x=min(max(X,110),970));big(im,'JUPITER',t,.15,cy+R+46,46,WHITE,x=cx);big(im,'WE WOULD ORBIT JUPITER',t,.1,240,84);big(im,'TRUE SCALE',t,.3,345,52,GOLD);return im
    t-=2.15;s=space(13,t,10).astype(np.float32);day=np.zeros_like(s);paste(s,globe(TX['jupiter'],3.+.25*t,.1,(-.42,.15,.9),385,W,H,640,735,.1),640-14*t,735,day,1.1);C=EA.cam(25,-20+14*t,2.6,sx=-.12+.03*t,sy=.33,fov=52);return _earthover(tone(s,1.3),t)
def _earthover(bg,t):
    im,C,G=EA.earth('globe',(22,-30+22*t,4.9,dict(sx=-.17+.03*t,sy=.09)),0,t,exag=14,lod=1,sun=(-70,32),halo=1.);hit=(G[...,:1]>0).astype(np.float32);hit=cv2.GaussianBlur(hit,(0,0),.8)[...,None];hl=np.clip(im*(1-hit),0,1);hl=hl*(cv2.GaussianBlur((G[...,0]==0).astype(np.float32),(0,0),1)[...,None]);d=np.clip(G[...,6]-1,0,9)*(G[...,0]==0);gl=(np.exp(-d*38)*.7+np.exp(-d*12)*.16)[...,None]*np.array([1,.62,.25],np.float32)*(1-hit)
    o=bg*(1-hit)+im*hit+gl;big(o,'1 LAP = 1.5 DAYS',t,.05,250,104,GOLD);return o
ET=EA.LAND**2*1.1;_e=EA.hm('globe',3)[0];_sea=cv2.resize((_e<0).astype(np.float32),(2048,1024),interpolation=cv2.INTER_AREA)[...,None];ET=cv2.resize(ET,(2048,1024),interpolation=cv2.INTER_AREA);ET=(ET*(1-_sea)+_sea*np.array([.36,.13,.04],np.float32)).astype(np.float32)
def sunball(t,R,x,y):
    n=globe(TX['sun'],.3*t,.1,(0,0,1),R,W,H,x,y,0,.35);n[...,:3]*=np.array([.20,.65,1.25],np.float32)*1.1;return n
def sh_sun(t,d):
    if t<1.75:
        s=space(14,t,4).astype(np.float32);px=395/696000;cx,cy=440,830;mx,my=cx+384400*px,cy;k=back((t-.55)/.6) if t>.55 else 0;im=s;day=np.zeros_like(im)
        if k>.01:
            R=395*k;yy,xx=np.mgrid[0:H:8,0:W:8].astype(np.float32);d_=np.hypot(xx-mx,yy-my);im+=cv2.resize(np.exp(-np.clip(d_-R,0,None)/90)*.8,(W,H))[...,None]*np.array([.08,.35,1],np.float32);paste(im,sunball(t,R,mx,my)*.75,mx,my,day,1.)
        im=tone(im,1.25);r=int(384400*px)
        for w,c in((9,(.06,.04,.03)),(4,(1,.87,.43))):cv2.circle(im,(cx,cy),r,c,w,cv2.LINE_AA)
        cv2.circle(im,(cx,cy),13,(.06,.04,.03),-1,cv2.LINE_AA);cv2.circle(im,(cx,cy),9,(1,.75,.3),-1,cv2.LINE_AA)
        if k<=.01:cv2.circle(im,(int(mx),cy),6,(.9,.9,.9),-1,cv2.LINE_AA)
        big(im,'EARTH',t,-1,cy-58,52,WHITE,x=cx);big(im,"MOON'S ORBIT",t,-1,cy+r+50,46,CY,x=cx+10)
        big(im,'THE SUN',t,.55,230,128,GOLD);big(im,'TRUE SCALE',t,.7,345,52);return im
    t-=1.75;hy=1150;k=ss(t,0,1.3);day,s=sky('dusk',hy,1+2*k,.3,5);R=lerp(150,1900,k**1.6);b=sunball(t+2,min(R,1900),540,lerp(700,500,k)) if 0 else None
    if b is not None:paste(s,b,540,lerp(700,500,k),day,1.4)
    else:
        h,w=TX['sun'].shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u=(xx-540)/R;v=(yy-lerp(700,500,k))/R;z=np.sqrt(np.clip(1-u*u-v*v,0,1));m=np.clip((1-np.hypot(u,v))*R,0,1)[...,None];q=cv2.remap(TX['sun'],((np.arctan2(u,z)+.3*t+.6)/(2*math.pi)%1*w).astype(np.float32),((.5-np.arcsin(np.clip(-v,-1,1))/math.pi)*h).astype(np.float32),cv2.INTER_LINEAR);s=s*(1-m)+m*q**1.7*np.array([.05,.20,.95],np.float32)*1.1
    g=1+3*k;im=view('tor',306,45,hy,s,t,sun=(-50,20),amb=(.10*g,.16*g,.26*g),lc=(.3*g,.8*g,1.7*g));w=ss(t,.9,1.5);im=im*(1+.5*w)+w*np.array([.02,.09,.5],np.float32)*.8;return tone(im,1.1)
st=lambda i:S[i]['a']-.1
SH=[(0,sh_hook),(st(1),sh_moon),(st(2),sh_mars),(st(3),sh_venus),(st(4),sh_nep),(st(5),sh_sat),(st(6),sh_jup),(st(7),sh_bright),(st(8),sh_orbit),(st(9),sh_sun),(TOT,None)]
def frame(t):
    i=[j for j in range(len(SH)-1) if SH[j][0]<=t][-1];a,f=SH[i];b=SH[i+1][0];im=np.ascontiguousarray(f(t-a,b-a),np.float32)
    if t-a<.1 and i:im=im+.18*(1-(t-a)/.1)
    im=finish(im,t);caption(im,CP,t);return im
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[3:]] or [x for a,b in zip(SH,SH[1:]) for x in (a[0]+.3*(b[0]-a[0]),a[0]+.9*(b[0]-a[0]))];print([round(x,1) for x in ts]);stills(frame,ts,sys.argv[2])
    else:p,n=map(int,sys.argv[1].split('/'));encode(frame,TOT,f'out/planets_{p}.mp4',p,n)
