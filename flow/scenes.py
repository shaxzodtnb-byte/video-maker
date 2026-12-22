"""Picture scenes for the USSR Short: archive photos with 2.5D depth, the 1991 ballot, and a cloth flag. Used by ussr3d.py."""
import math,os,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920
ease=lambda x:(lambda u:u*u*(3-2*u))(min(1,max(0,x)));lerp=lambda a,b,u:a+(b-a)*u
rs=np.random.RandomState(9)
def mix(im,col,a):
    al=cv2.merge([a]*3);src=col if isinstance(col,np.ndarray) else np.full_like(im,col);return cv2.add(cv2.multiply(src,al,scale=1/255),cv2.multiply(im,255-al,scale=1/255))
# ---------- drifting particles (snow / dust / embers) with depth
FL=[(rs.uniform(0,W),rs.uniform(0,H),rs.uniform(.25,1),rs.uniform(0,6.3)) for _ in range(170)]
def flakes(im,t,kind='snow',n=170):
    L=np.zeros((H//2,W//2,3),np.uint8)
    for x,y,z,p in FL[:n]:
        if kind=='snow':X=(x+90*t*z+26*math.sin(t*1.7+p))%W;Y=(y+330*t*z)%H;c=int(110+130*z);col=(c,c,c);r=z*2.8
        elif kind=='ember':X=(x+30*math.sin(t*1.3+p))%W;Y=(y-190*t*z)%H;v=.5+.5*math.sin(t*5+p);col=(int(255*v),int(150*v),int(50*v));r=z*2.0
        else:X=(x+22*t*z+14*math.sin(t+p))%W;Y=(y-26*t*z)%H;v=.25+.25*math.sin(t*1.5+p);col=(int(235*v),int(215*v),int(180*v));r=z*2.2
        cv2.circle(L,(int(X*8/2),int(Y*8/2)),int(r*8),col,-1,cv2.LINE_AA,3)
    return cv2.add(im,cv2.resize(cv2.GaussianBlur(L,(0,0),.9),(W,H)))
# ---------- cloth flag
def tex_ussr(w=900,h=450):
    im=Image.new('RGB',(w*2,h*2),(196,14,20));d=ImageDraw.Draw(im);g=(255,205,40);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',330)
    d.text((300,265),'\u262d',font=f,fill=g,anchor='mm',stroke_width=3,stroke_fill=g)
    st=lambda r:[(300+(r if i%2==0 else r*.382)*math.sin(i*math.pi/5),86-(r if i%2==0 else r*.382)*math.cos(i*math.pi/5)) for i in range(10)]
    d.polygon(st(54),fill=g);d.polygon(st(34),fill=(196,14,20));return np.asarray(im.resize((w,h),Image.LANCZOS)).copy()
def tex_rus(w=900,h=450):
    im=np.zeros((h,w,3),np.uint8);im[:h//3]=(244,244,246);im[h//3:2*h//3]=(18,58,170);im[2*h//3:]=(206,24,36);return im
def tex_fabric(im):
    n=cv2.resize(rs.rand(im.shape[0]//2,im.shape[1]//2).astype(np.float32),(im.shape[1],im.shape[0]));return np.clip(im*(.94+.10*n[...,None]),0,255).astype(np.uint8)
FT=dict(ussr=tex_fabric(tex_ussr()),rus=tex_fabric(tex_rus()))
def cloth(im,which,x0,y0,L,Hh,t,k=1.):
    """flag with its hoist at x0, top y0, length L, height Hh; k = wind"""
    T=FT[which];th,tw=T.shape[:2];q=4;yy,xx=np.mgrid[0:H//q,0:W//q].astype(np.float32);xx=xx*q+q/2;yy=yy*q+q/2
    u=np.clip((xx-x0)/(L*.9),-.2,1.2);v=(yy-y0)/Hh
    ph=lambda u,v:7.2*u-5.6*t+1.1*v;ph2=lambda u,v:15.5*u-8.3*t-1.7*v
    for _ in range(4):
        amp=np.clip(u,0,1.2)**.75
        dy=(26*np.sin(ph(u,v))+7*np.sin(ph2(u,v)))*amp*k+34*np.clip(u,0,1.2)**2+Hh*.02*np.sin(2.2*t)*u
        dx=(12*np.sin(ph(u,v)+1.2))*amp*k
        u=(xx-x0-dx)/(L*.93);v=(yy-y0-dy)/Hh
    amp=np.clip(u,0,1)**.6;sl=np.cos(ph(u,v)+.5)*amp*k;s2=np.cos(ph2(u,v))*amp*k
    sh=1+.34*sl+.14*s2;sp=np.clip(sl-.72,0,1)*1.1
    up=lambda a:cv2.resize(a.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)
    U,V=up(u),up(v);c=cv2.remap(T,U*tw,V*th,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    e=np.minimum(np.minimum(U*L,(1-U)*L),np.minimum(V*Hh,(1-V)*Hh));a=(np.clip(e/1.6+.5,0,1)*255).astype(np.uint8)
    x,y,w,h=cv2.boundingRect(a)
    if not w:return im
    s=np.s_[y:y+h,x:x+w];lit=np.clip(c[s]*(up(sh)[s])[...,None]+up(sp)[s][...,None]*np.array([95,85,75]),0,255).astype(np.uint8)
    im[s]=mix(im[s],lit,a[s]);return im
def _sky():
    g=np.linspace(0,1,H)[:,None];c=np.array([10,18,44])*(1-g[...,None])+np.array([92,84,120])*g[...,None];im=np.repeat(c,W,1).astype(np.float32)
    n=np.zeros((H//4,W//4),np.float32)
    for o,k in enumerate((3,6,12,24,48)):n+=cv2.resize(rs.rand(k*2,k).astype(np.float32),(W//4,H//4),interpolation=cv2.INTER_CUBIC)*.55**o
    n=cv2.resize((n-n.min())/np.ptp(n),(W,H),interpolation=cv2.INTER_CUBIC);im+=(np.clip(n-.45,0,1)*150)[...,None]*np.array([.75,.8,1.]);return np.clip(im,0,255).astype(np.uint8)
SKY=None
BOK=[(rs.uniform(-60,W+60),1560+rs.beta(2,1.3)*330,rs.uniform(16,46),[(255,190,110),(255,150,80),(255,225,180),(150,190,255)][rs.randint(4)],rs.uniform(0,6.3)) for _ in range(46)]
def flag(t,s,kind):
    """kind 'down': the red flag slides down its pole; 'swap': it reaches the bottom, then the tricolour goes up"""
    global SKY
    if SKY is None:SKY=_sky()
    k=1.06+.012*s;M=cv2.getRotationMatrix2D((W/2,H/2),0,k);M[0,2]-=10*s;im=cv2.warpAffine(SKY,M,(W,H),borderMode=cv2.BORDER_REFLECT)
    g=np.zeros((H//8,W//8),np.uint8);cv2.ellipse(g,(67,250),(110,60),0,0,360,170,-1);g=cv2.resize(cv2.GaussianBlur(g,(0,0),22),(W,H));im=mix(im,(255,196,150),cv2.multiply(g,.6))
    B_=np.zeros((H//4,W//4,3),np.uint8)
    for x,y,r,c,p in BOK:q=.45+.12*math.sin(t*2+p);o=np.zeros_like(B_);cv2.circle(o,(int((x-14*s)/4),int(y/4)),int(r/4),tuple(int(v*q) for v in c),-1,cv2.LINE_AA);B_=cv2.add(B_,o)
    im=cv2.add(im,cv2.resize(cv2.GaussianBlur(B_,(0,0),1.1),(W,H)))
    px=190+int(3*s);cv2.line(im,(px+4,160),(px+4,1930),(22,24,34),16,cv2.LINE_AA);cv2.line(im,(px,160),(px,1930),(176,182,196),11,cv2.LINE_AA);cv2.line(im,(px-3,160),(px-3,1930),(236,240,248),3,cv2.LINE_AA);cv2.circle(im,(px,150),17,(240,190,70),-1,cv2.LINE_AA)
    L,Hh=800,430
    if kind=='down':y=470+ease((s-.5)/3.4)*760;im=cloth(im,'ussr',px+6,y,L,Hh,t)
    else:
        y=440+ease((s-.3)/3.)*1530
        if y<1960:im=cloth(im,'ussr',px+6,y,L,Hh,t,.8)
        y2=1940-ease((s-2.7)/1.6)*1420
        if s>2.7:im=cloth(im,'rus',px+6,y2,L,Hh,t+1)
    return flakes(im,t)
# ---------- archive photos: layers move at different speeds
PH={}
def grade(a):
    a=cv2.fastNlMeansDenoisingColored(a,None,4,8,5,15)
    b=cv2.GaussianBlur(a,(0,0),2.2);a=cv2.addWeighted(a,1.3,b,-.3,0);l=cv2.cvtColor(a,cv2.COLOR_RGB2LAB);l[...,0]=cv2.addWeighted(l[...,0],.55,cv2.createCLAHE(1.6,(6,6)).apply(l[...,0]),.45,0);return cv2.cvtColor(l,cv2.COLOR_LAB2RGB)
def load(k,rects=(),crop=None):
    """rects: boxes (fractions) of the near things; GrabCut turns them into a foreground layer"""
    if k in PH:return PH[k]
    c=f'tmp/ph_{k}.npz'
    if os.path.exists(c):z=np.load(c);PH[k]=(z['bg'],z['fg']);return PH[k]
    a=np.asarray(Image.open(f'geo/ph/{k}.jpg').convert('RGB'))
    if crop:h,w=a.shape[:2];a=a[int(crop[1]*h):int(crop[3]*h),int(crop[0]*w):int(crop[2]*w)]
    f=2050/a.shape[0];a=grade(a) if f>1 else a;a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA if f<1 else cv2.INTER_LANCZOS4);a=grade(a) if f<=1 else a
    h,w=a.shape[:2];q=.25;s=cv2.resize(a,None,fx=q,fy=q,interpolation=cv2.INTER_AREA);m=np.zeros(s.shape[:2],np.uint8)
    for r in rects:
        g=np.full(s.shape[:2],cv2.GC_BGD,np.uint8);hh,ww=g.shape;x0,y0,x1,y1=[int(v*d) for v,d in zip(r[:4],(ww,hh,ww,hh))];g[y0:y1,x0:x1]=cv2.GC_PR_FGD
        if len(r)>4:
            for X0,Y0,X1,Y1 in r[4]:g[int(Y0*hh):int(Y1*hh),int(X0*ww):int(X1*ww)]=cv2.GC_FGD
        cv2.grabCut(s[...,::-1].copy(),g,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);b=np.where((g==1)|(g==3),255,0).astype(np.uint8)
        b=cv2.morphologyEx(cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((5,5))),cv2.MORPH_CLOSE,np.ones((9,9)));n,lb,st,_=cv2.connectedComponentsWithStats(b)
        if n>1:b=np.where(lb==1+st[1:,4].argmax(),255,0).astype(np.uint8)
        m=cv2.max(m,b)
    if m.any():
        M=cv2.resize(cv2.GaussianBlur(m,(0,0),1.6),(w,h),interpolation=cv2.INTER_CUBIC);bg=cv2.inpaint(s,cv2.dilate(m,np.ones((9,9))),7,cv2.INPAINT_TELEA)
        D=cv2.resize(cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),2),(w,h));bg=mix(a,cv2.resize(bg,(w,h),interpolation=cv2.INTER_CUBIC),D)
    else:M=np.zeros((h,w),np.uint8);bg=a
    fg=np.dstack([a,M]);np.savez(c,bg=bg,fg=fg);PH[k]=(bg,fg);return PH[k]
def photo(k,u,x=(.4,.6),y=(.5,.5),z=(1.,1.1),par=.05,rects=(),crop=None):
    """camera centre x,y as fractions of the photo, z zoom (1 = photo height fills the frame), par = extra foreground move"""
    bg,fg=load(k,rects,crop);h,w=bg.shape[:2];e=u*.7+ease(u)*.3;Z=lerp(*z,e)*H/h;hw,hh=W/2/Z,H/2/Z
    X=lerp(*x,e)*w;Y=lerp(*y,e)*h;X=min(w-hw,max(hw,X));Y=min(h-hh,max(hh,Y))
    im=cv2.warpAffine(bg,np.array([[Z,0,W/2-X*Z],[0,Z,H/2-Y*Z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if fg[...,3].any():
        Zf=Z*(1+par*e);d=(x[1]-x[0])*w*par*1.6*(e-.5)
        f=cv2.warpAffine(fg,np.array([[Zf,0,W/2-(X+d)*Zf],[0,Zf,H/2-Y*Zf+H*.5*par*e*.5]]),(W,H),flags=cv2.INTER_LINEAR);im=mix(im,f[...,:3].copy(),f[...,3].copy())
    return im
# ---------- the real 1991 ballot: lands on a table, the "no" line is struck out
def _wood():
    n=np.zeros((H,W),np.float32)
    for o,(a,b) in enumerate(((6,60),(12,120),(24,360))):n+=cv2.resize(rs.rand(a,b).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*.6**o
    n=(n-n.min())/np.ptp(n);yy,xx=np.mgrid[0:H,0:W];pl=(np.abs((xx%270)-1)<2)*.5
    return np.clip(np.array([74,45,28])*(.55+.9*n-pl)[...,None],0,255).astype(np.uint8)
WD=None;BL=None
def ballot(t,s,u):
    global WD,BL
    if WD is None:
        WD=_wood();a=np.asarray(Image.open('geo/ph/ballot.jpg').convert('L'))[20:860];a=cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);BL=cv2.merge([cv2.multiply(a,k) for k in (.97,.94,.86)])
    h,w=BL.shape[:2];q=ease(s/.42);c=ease((s-.45)/1.1);z=lerp(1.5,lerp(.58,.80,c),q);an=math.radians(lerp(-26,lerp(-5,-1.5,c),q))
    X,Y=w*lerp(.5,.505,c),h*lerp(.5,.72,c);sx=W/2+lerp(500,0,q);sy=lerp(-300,870,q)
    A=np.array([[math.cos(an),-math.sin(an)],[math.sin(an),math.cos(an)]])*z;M=np.c_[A,np.array([sx,sy])-A@np.array([X,Y])]
    zz=1.06+.10*u;im=cv2.warpAffine(WD,cv2.getRotationMatrix2D((W/2,H/2),0,zz),(W,H),borderMode=cv2.BORDER_REFLECT)
    m=np.full((h,w),255,np.uint8);lift=60*(1-q)+14;sh=cv2.warpAffine(m,M+np.array([[0,0,lift],[0,0,lift*1.3]]),(W,H));sh=cv2.resize(cv2.GaussianBlur(cv2.resize(sh,(W//4,H//4)),(0,0),2+lift/8),(W,H));im=mix(im,(8,5,3),cv2.multiply(sh,.6))
    p=BL.copy();r=min(1,max(0,(s-1.25)/.45))
    if r>0:   # red pen through "НІ, НЕ ПІДТВЕРДЖУЮ"
        n=max(2,int(60*r));xs=np.linspace(446,752,60)[:n]*2;ys=(715-20+7*np.sin(np.linspace(0,3,60))[:n]+np.linspace(3,-1,60)[:n])*2;cv2.polylines(p,[np.stack([xs,ys],1).astype(np.int32)],False,(206,18,30),15,cv2.LINE_AA)
    im=mix(im,cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_AREA),cv2.warpAffine(m,M,(W,H)))
    yy,xx=np.mgrid[0:H//8,0:W//8];l=np.clip(1.12-np.hypot((xx-60)/150,(yy-90)/190)*.55,.3,1.1).astype(np.float32);im=np.clip(im*cv2.resize(l,(W,H))[...,None],0,255).astype(np.uint8);return flakes(im,t,'dust',60)

_G=np.repeat((np.clip(1-np.abs(np.arange(H)-370)/330.,0,1)**.8*150).astype(np.uint8)[:,None],W,1)
def shade(im,k=1.):
    """soft dark band behind the title card"""
    return mix(im,(8,12,26),cv2.multiply(_G,k))
