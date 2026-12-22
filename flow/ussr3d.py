"""USSR Short (1080x1920): real 3D perspective map (extruded cut-outs with parallax) + Google Flow clip.
TEST=t1,t2 -> stills; SEG=i/n -> slice of frames. Needs geo/tex.pkl (ussr_tex.py), flow/timing.json (voice.py), flow/clip.mp4 (Flow, optional)."""
import json,os,sys,math,pickle,re,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from pyproj import Transformer
cv2.setNumThreads(1)
sys.path.insert(0,'flow');import scenes as PS
W,H,FPS=1080,1920,30;f_=1750.;CX,CY=540.,880.
TM=json.load(open('flow/timing.json'));TOT=TM['_total'];SC=json.load(open('flow/ussr_script.json'))['beats'];at=lambda k:TM[k]['at']
G,PC=pickle.load(open('geo/tex.pkl','rb'));T=Transformer.from_crs(4326,'+proj=laea +lat_0=56 +lon_0=60 +R=6371000 +units=km',always_xy=True)
ll=lambda lo,la:np.array(T.transform(lo,la))
ease=lambda x:(lambda u:u*u*(3-2*u))(min(1,max(0,x)));lerp=lambda a,b,u:a+(b-a)*u
def back(x):
    x=min(1,max(0,x));c=1.6;return 1+(c+1)*(x-1)**3+c*(x-1)**2
SU='RUS UKR BLR MDA EST LVA LTU GEO ARM AZE KAZ UZB TKM KGZ TJK'.split()
RED=(196,22,24)
COL=dict(zip(SU,[(206,38,44),(255,205,30),(38,170,84),(140,84,240),(38,136,240),(190,44,120),(255,150,24),(240,240,244),(255,104,30),(14,180,176),(36,184,240),(46,196,110),(150,96,255),(255,78,136),(184,220,40)]))
NAME=dict(RUS='RUSSIA',UKR='UKRAINE',BLR='BELARUS',MDA='MOLDOVA',EST='ESTONIA',LVA='LATVIA',LTU='LITHUANIA',GEO='GEORGIA',ARM='ARMENIA',AZE='AZERBAIJAN',KAZ='KAZAKHSTAN',UZB='UZBEKISTAN',TKM='TURKMENISTAN',KGZ='KYRGYZSTAN',TJK='TAJIKISTAN')
def mips(im):
    o=[im]
    while min(o[-1].shape[:2])>200 and len(o)<5:o.append(cv2.resize(o[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return o
for g in G:
    g['mip']=mips(g['im']);h,w=g['im'].shape[:2];e=min(h,w)//7;a=np.zeros((h,w),np.uint8);a[e:h-e,e:w-e]=255
    if g is G[0]:   # the wide ground is a round planet disc with a soft rim
        yy,xx=np.mgrid[0:h//10,0:w//10];q=np.hypot(g['x0']+(xx*10+5)*g['res'],g['y1']-(yy*10+5)*g['res']);a=(np.clip((8700-q)/420,0,1)*255).astype(np.uint8);g['rim']=(np.exp(-((q-8450)/520)**2)*255).astype(np.uint8);g['a']=mips(cv2.resize(a,(w,h)))
    else:g['a']=mips(cv2.resize(cv2.blur(cv2.resize(a,None,fx=.1,fy=.1),(int(e*.19)|1,)*2),(w,h)))
    del g['im']
for k,p in PC.items():
    M=mips(p['m']);L=mips(p['l']);p['mip']=[np.dstack([l,m,cv2.GaussianBlur(cv2.subtract(m,cv2.erode(m,np.ones((5,5),np.uint8))),(0,0),.7)]) for l,m in zip(L,M)]
    s=M[-1];pad=40;p['sh']=(cv2.copyMakeBorder(s,pad,pad,pad,pad,cv2.BORDER_CONSTANT),pad,2**(len(M)-1))
class Cam:
    def __init__(s,x,y,d,pitch,yaw,sx=0,sy=0):
        p,q=math.radians(pitch),math.radians(yaw)
        s.F=np.array([math.sin(q)*math.cos(p),math.cos(q)*math.cos(p),-math.sin(p)]);s.R=np.array([math.cos(q),-math.sin(q),0.]);s.U=np.cross(s.R,s.F)
        s.pos=np.array([x,y,0.])-s.F*d;s.d=d;s.cx=CX+sx;s.cy=CY+sy;s.kpp=d/f_
    def pr(s,P):
        v=np.atleast_2d(P)-s.pos;z=v@s.F;z=np.where(z<1,1,z);return np.stack([s.cx+f_*(v@s.R)/z,s.cy-f_*(v@s.U)/z],1),z
    def H(s,z,x0,y1,res,dx=0,dy=0):
        K=np.array([[f_,0,s.cx],[0,f_,s.cy],[0,0,1.]]);A=np.stack([s.R,-s.U,s.F]);t=np.array([0,0,z])-s.pos
        M=np.stack([A[:,0],A[:,1],A@t],1);D=np.array([[res,0,x0+dx+res/2],[0,-res,y1+dy-res/2],[0,0,1.]]);return K@M@D
def lvl(c,res,n):return int(min(n-1,max(0,round(math.log2(max(1e-6,c.kpp/res))-.1))))
YY,XX=np.mgrid[0:H//8,0:W//8].astype(np.float32);XX=XX*8+4;YY=YY*8+4
rs=np.random.RandomState(4);STAR=np.zeros((H,W,3),np.uint8)
for _ in range(420):cv2.circle(STAR,(rs.randint(W),rs.randint(H)),1,(int(rs.randint(60,210)),)*3,-1,cv2.LINE_AA)
def noise(n):
    a=np.zeros((n,n),np.float32)
    for o,k in enumerate((4,8,16,32,64,128)):a+=cv2.resize(rs.rand(k,k).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC)*.55**o
    a=(a-a.min())/np.ptp(a);return (np.clip((a-.56)*3.2,0,1)*255).astype(np.uint8)
CLOUD=cv2.GaussianBlur(noise(1024),(0,0),1.5);_e=np.clip((1-np.abs(np.linspace(-1,1,1024)))/.25,0,1);CLOUD=(CLOUD*_e[:,None]*_e[None]).astype(np.uint8)
def over(im,col,a):
    """blend colour image/tuple onto im with uint8 alpha, only inside the alpha's box"""
    x,y,w,h=cv2.boundingRect(a)
    if not w:return
    s=np.s_[y:y+h,x:x+w];al=cv2.merge([a[s]]*3);src=col[s] if isinstance(col,np.ndarray) else np.full((h,w,3),col,np.uint8)
    im[s]=cv2.add(cv2.multiply(src,al,scale=1/255),cv2.multiply(im[s],255-al,scale=1/255))
def ground(c,t,clouds=.5):
    dx=(XX-c.cx)/f_;dy=-(YY-c.cy)/f_;D=c.F[None,None]+dx[...,None]*c.R+dy[...,None]*c.U;dz=D[...,2];hit=dz<-1e-3
    s=np.where(hit,-c.pos[2]/np.where(hit,dz,-1),1e9)
    el=np.degrees(np.arctan2(dz,np.hypot(D[...,0],D[...,1])))
    hz=np.clip((s/c.d-1.5)/2.2,0,1);hz[~hit]=1;hz=hz*hz*(3-2*hz)
    glow=np.exp(-np.clip(el+2,0,90)/5.5)[...,None];sky=np.array([10,20,44])*(1-glow)+np.array([110,176,232])*glow
    im=np.zeros((H,W,3),np.uint8)
    for i,g in enumerate(G):
        if i and c.kpp>3.2:break
        l=lvl(c,g['res'],len(g['mip']));Hm=c.H(0,g['x0'],g['y1'],g['res']*2**l)
        b=cv2.warpPerspective(g['mip'][l],Hm,(W,H),flags=cv2.INTER_LINEAR)
        a=cv2.warpPerspective(g['a'][l],Hm,(W,H),flags=cv2.INTER_LINEAR)
        if i==0:
            im=cv2.add(np.full((H,W,3),(6,12,30),np.uint8),STAR);r_=cv2.warpPerspective(g['rim'],c.H(0,g['x0'],g['y1'],g['res']*10),(W,H),flags=cv2.INTER_LINEAR)
            g_=cv2.resize(cv2.GaussianBlur(cv2.resize(r_,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),7),(W,H));over(im,(96,170,240),cv2.multiply(g_,.8))
        over(im,b,a)
        if i==0:over(im,(120,190,245),cv2.multiply(r_,.45))
    up=lambda q:cv2.resize(q.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)
    ha=(up(hz)*255).astype(np.uint8);sk=up(sky).astype(np.uint8);st=(up(np.clip((el-6)/10,0,1))[...,None]*STAR).astype(np.uint8)
    over(im,cv2.add(sk,st),ha);return im,ha,sk
def cloud(im,c,t,k,z=260):
    if k<=0:return
    a=cv2.warpPerspective(CLOUD,c.H(z,-7600+t*40,7400,14.5),(W,H),flags=cv2.INTER_LINEAR)
    over(im,(236,242,250),cv2.multiply(a,k*.75))
def shadow(im,c,S):
    A=np.zeros((H//4,W//4),np.uint8);q=np.diag([.25,.25,1.])
    for k,s in S.items():
        z=s['z']+s['h']
        if z<4:continue
        m,pad,f=PC[k]['sh'];r=PC[k]['res']*f
        Hm=q@c.H(0,PC[k]['x0']-pad*r,PC[k]['y1']+pad*r,r,s['dx']+z*.75,s['dy']-z*.85)
        A=cv2.max(A,cv2.warpPerspective(m,Hm,(W//4,H//4)))
    A=cv2.resize(cv2.GaussianBlur(A,(0,0),4),(W,H));over(im,(3,8,18),cv2.multiply(A,.62))
LUT=np.clip(128*(np.arange(256)/128.)**2.1,0,255).astype(np.uint8)
def slab(im,c,k,s,t):
    p=PC[k];l=lvl(c,p['res'],len(p['mip']));r=p['res']*2**l;tx=p['mip'][l];mk=tx[...,1]
    ctr=np.array([[p['c'][0]+s['dx'],p['c'][1]+s['dy'],s['z']]]);e=np.array([[0,0,s['h']]])
    if s['h']>1:
        a,_=c.pr(ctr);b,_=c.pr(ctr+e);n=int(min(40,max(3,np.hypot(*(b-a)[0])/2.2)))
        for i in range(n):
            u=i/n;A=cv2.warpPerspective(mk,c.H(s['z']+s['h']*u,p['x0'],p['y1'],r,s['dx'],s['dy']),(W,H),flags=cv2.INTER_LINEAR)
            q=.20+.32*u;over(im,tuple(int(v*q) for v in s['col']),A)
    w=cv2.warpPerspective(tx,c.H(s['z']+s['h'],p['x0'],p['y1'],r,s['dx'],s['dy']),(W,H),flags=cv2.INTER_LINEAR)
    x,y,ww,hh=cv2.boundingRect(w[...,1])
    if not ww:return
    sl=np.s_[y:y+hh,x:x+ww];L=LUT[w[sl][...,0]]
    lit=cv2.merge([cv2.multiply(L,v/128.*s.get('lum',1.)) for v in s['col']])
    if s.get('sheen') is not None:   # soft light band gliding over the slab
        g=np.exp(-(((XX+YY*.55)-s['sheen'])/150)**2)*36;g=cv2.resize(g,(W,H))[sl].astype(np.uint8);lit=cv2.add(lit,cv2.merge([g]*3))
    sub=im[sl];al=cv2.merge([w[sl][...,1]]*3);sub[:]=cv2.add(cv2.multiply(lit,al,scale=1/255),cv2.multiply(sub,255-al,scale=1/255))
    ed=cv2.multiply(w[sl][...,2],s.get('edge',.9));g=cv2.merge([ed]*3);sub[:]=cv2.add(cv2.multiply(np.full_like(sub,255),g,scale=1/255),cv2.multiply(sub,255-g,scale=1/255))
def glowadd(im,lay,s=14,k=1.):
    b=cv2.resize(cv2.GaussianBlur(cv2.resize(lay,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),s/4),(W,H));im[:]=cv2.add(im,cv2.add(cv2.multiply(b,1.6*k),cv2.multiply(lay,k)))
def P_(k,col=None,z=0,h=0,dx=0,dy=0,**o):return dict(col=col or COL[k],z=z,h=h,dx=dx,dy=dy,**o)
# ---------- text
B='brand/fonts/';FN=lambda n,s:ImageFont.truetype(B+n,s);TC={}
def txt(s,size,fill=(255,255,255),st=7,font='Montserrat-ExtraBold.ttf',sfill=(8,14,30)):
    k=(s,size,fill,st)
    if k not in TC:
        f=FN(font,size);x0,y0,x1,y1=f.getbbox(s,stroke_width=st);im=Image.new('RGBA',(int(x1-x0)+24,int(y1-y0)+30),(0,0,0,0));d=ImageDraw.Draw(im)
        for o in range(8,0,-2):d.text((12-x0,10-y0+o),s,font=f,fill=sfill+(150,),stroke_width=st,stroke_fill=sfill+(150,))
        d.text((12-x0,10-y0),s,font=f,fill=fill,stroke_width=st,stroke_fill=sfill);TC[k]=np.asarray(im)
    return TC[k]
def put(im,t,x,y,sc=1.,a=1.):
    if a<=.01 or sc<=.03:return
    if abs(sc-1)>.004:t=cv2.resize(t,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR)
    h,w=t.shape[:2];x=int(x-w/2);y=int(y-h/2);x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    q=t[y0-y:y1-y,x0-x:x1-x];al=cv2.merge([cv2.multiply(q[...,3],a)]*3);r=im[y0:y1,x0:x1];r[:]=cv2.add(cv2.multiply(q[...,:3].copy(),al,scale=1/255),cv2.multiply(r,255-al,scale=1/255))
def card(im,s,sub,t0,t,y=330,col=(255,206,60)):
    u=(t-t0)/.32
    if u<=0:return
    put(im,txt(s,150 if len(s)<8 else 118 if len(s)<11 else 92,col,9),W/2,y,.5+.5*back(u),min(1,u*2))
    if sub:put(im,txt(sub,50,(255,255,255),5),W/2,y+118,1,ease((t-t0-.18)/.25))
def label(im,c,k,s,t0,t,size=54,off=0,dx=0):
    p,_=c.pr([[PC[k]['c'][0]+s['dx'],PC[k]['c'][1]+s['dy'],s['z']+s['h']]]);u=(t-t0)/.3
    if u>0:put(im,txt(NAME[k],size,(255,255,255),6),p[0,0]+dx,p[0,1]+off,.4+.6*back(u),min(1,u*2))
WORDS=[]
SHOW={'nineteen ninety':'1990','ninety-one':"'91",'one sixth':'1/6','ninety percent':'90%','december first':'DEC 1','december twenty-fifth':'DEC 25','thirty-five':'35','fifteen':'15','eleven':'11','three days':'3 DAYS'}
CH=[]
for b in SC:
    for s,(a,e) in zip([x.strip() for x in re.findall(r'[^.?!]+[.?!]',b['say'])],TM[b['id']]['s']):
        ws=s.split();L=sum(len(w)+2 for w in ws);x=a;tw=[]
        for w in ws:d=(e-a)*(len(w)+2)/L;tw.append([x,x+d,w]);x+=d
        i=0
        while i<len(tw):
            for k,v in sorted(SHOW.items(),key=lambda q:-len(q[0])):
                n=len(k.split())
                if ' '.join(re.sub(r"[^\w'-]",'',q[2]).lower() for q in tw[i:i+n])==k:
                    tail=re.sub(r'^.*?([,.?!]*)$',r'\1',tw[i+n-1][2]);tw[i:i+n]=[[tw[i][0],tw[i+n-1][1],v+tail]];break
            i+=1
        cur=[]
        for w in tw:
            cur.append(w)
            if len(cur)==3 or w[2][-1] in '.?!,':CH.append(cur);cur=[]
        if cur:CH.append(cur)
def caption(im,t):
    for i,ch in enumerate(CH):
        end=min(ch[-1][1]+.25,CH[i+1][0][0]-.04 if i+1<len(CH) else 99)
        if ch[0][0]-.04<=t<end:
            act=max([j for j,w in enumerate(ch) if w[0]<=t] or [0]);X=[txt(w[2].upper().strip(',.'),84,(255,206,60) if j==act else (255,255,255),8) for j,w in enumerate(ch)]
            rows=[X] if sum(x.shape[1] for x in X)<W-150 else [X[:2],X[2:]] if len(X)==3 and sum(x.shape[1] for x in X[:2])<W-120 else [X[:1],X[1:]]
            pop=1+.10*(1-ease((t-ch[0][0]+.04)/.12))
            for r,row in enumerate(rows):
                tw=sum(x.shape[1]-4 for x in row);x=W/2-tw/2
                for q in row:put(im,q,x+q.shape[1]/2,1330+104*r,pop);x+=q.shape[1]-4
            return
# ---------- Flow clip (only used when flow/clip.mp4 is there; otherwise our own cloth flag)
CLIP=os.path.exists('flow/clip.mp4')
def clip(t0,t,src0,z=0.):
    d='tmp/flag'
    if not os.path.exists('flow/clip.mp4'):
        im=np.zeros((H,W,3),np.uint8);im[:]=(26,34,60);put(im,txt('FLOW CLIP',110),W/2,800);return im
    n=int((src0+t-t0)*24)+1;n=min(len(os.listdir(d)),max(1,n));im=cv2.imread(f'{d}/{n:04d}.jpg')[...,::-1];k=1.0+z*(t-t0)
    M=cv2.getRotationMatrix2D((W/2,H*.42),0,k);return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC).copy()
if os.path.exists('flow/clip.mp4') and not os.path.isdir('tmp/flag'):
    os.makedirs('tmp/flag');subprocess.run(['ffmpeg','-v','error','-i','flow/clip.mp4','-vf',f'delogo=x=590:y=1130:w=70:h=70,fps=24,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6','-q:v','2','tmp/flag/%04d.jpg'],check=True) if 0 else subprocess.run(['ffmpeg','-v','error','-i','flow/clip.mp4','-vf',f'fps=24,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6','-q:v','2','tmp/flag/%04d.jpg'],check=True)
# ---------- scenes
MOS=ll(37.6,55.75);VIS=ll(24.3,52.6);BALT=['EST','LVA','LTU']
def view(a,b,u):u=u*.75+ease(u)*.25;return [lerp(x,y,u) for x,y in zip(a,b)]
def spread(k,e):
    d=PC[k]['c']-np.array([-250.,-350.]);
    if k=='RUS':return 260*e,420*e
    n=np.hypot(*d)+1;m={'EST':(-330,640),'LVA':(-560,360),'LTU':(-760,130),'BLR':(-560,-10),'UKR':(-520,-260),'MDA':(-800,-430),'GEO':(-420,-230),'ARM':(-560,-560),'AZE':(-190,-560),'KAZ':(130,-190),'TKM':(-150,-640),'UZB':(110,-500),'TJK':(420,-760),'KGZ':(560,-440)}[k];return m[0]*e,m[1]*e
SPARK=[]
for k in SU:
    if k!='RUS':
        for e in PC[k]['edge'][:1]:
            for i in rs.randint(0,len(e),26 if k in('KAZ','UKR','UZB') else 12):SPARK.append((e[i],rs.uniform(-600,600,2),rs.uniform(500,1900),rs.uniform(.5,1.3),rs.uniform(1.5,4)))
def finish(im,ha,sk,k=.55):over(im,sk,cv2.multiply(ha,k))
def order(c,S):return sorted(S,key=lambda k:-((np.array([PC[k]['c'][0]+S[k]['dx'],PC[k]['c'][1]+S[k]['dy'],0])-c.pos)@c.F))
def world(c,t,S,clouds=.5,draw=None):
    im,ha,sk=ground(c,t);shadow(im,c,S)
    for k in (['SU'] if 'SU' in S else [])+[k for k in order(c,S) if k!='SU']:slab(im,c,k,S[k],t)
    if draw:draw(im)
    cloud(im,c,t,clouds);finish(im,ha,sk);return im
def base(h=150,**o):return P_('SU',RED,0,h,**o)
S0=at('flag1')+3.0
# archive photos: camera path + small credit line (author and licence, also needed in the description)
PHOTO=dict(
 train=dict(k='train',cr='Trans-Siberian train, 1982. Photo: Smiley.toerist, CC BY-SA 3.0'),
 chain=dict(k='green',cr='Vilnius, August 1989. Photo: J. Kernagis, Lithuanian Central State Archives, CC BY 4.0'),
 tanks=dict(k='t4',cr='Moscow, August 1991. Photo: Almog'),
 dzer=dict(k='dzer',cr='Moscow, 22 August 1991. Photo: Dmitry Borko, CC BY-SA 4.0'),
 kyiv=dict(k='maidan',cr='Kyiv, September 1991. Photo: M. Yakovenko, V. Biletskyi'),
 sign=dict(k='sign',cr='Viskuli, 8 December 1991. Photo: U. Ivanov, RIA Novosti archive, CC BY-SA 3.0',x=(.2,.72),y=(.34,.38),z=(1.34,1.48)))
def credit(im,s):
    f=FN('Montserrat-SemiBold.ttf',24);q=txt(s,24 if f.getlength(s)<980 else int(24*980/f.getlength(s)),(235,238,245),3,'Montserrat-SemiBold.ttf');put(im,q,W/2,1590,1,.85)
SCN=[(0,'flagA'),(S0,'rise'),(at('size'),'size'),(at('size')+2.05,'train'),(at('zones'),'zones'),(at('ltu'),'ltuA'),(at('ltu')+1.9,'chain'),(at('ltu')+3.45,'ltuB'),(at('coup'),'tanks'),(at('coup')+1.65,'coupA'),(at('coup')+2.85,'dzer'),(at('ukr'),'ballot'),(at('ukr')+2.4,'ukrB'),(at('ukr')+3.75,'kyiv'),(at('forest'),'forest'),(at('forest')+1.95,'sign'),(at('split')-.1,'split'),(at('flag2')-.05,'flagB'),(at('end')-.1,'end')]
def scene(t):
    i=max(j for j,(a,_) in enumerate(SCN) if t>=a or j==0);a,n=SCN[i];b=SCN[i+1][0] if i+1<len(SCN) else TOT;return n,a,(t-a)/(b-a),t-a,b
def frame(t):
    n,t0,u,s,t1=scene(t);V=lambda a,b:Cam(*view(a,b,u))
    if n in PHOTO:
        p=dict(PHOTO[n]);k,cr=p.pop('k'),p.pop('cr');im=PS.photo(k,u,**p);im=PS.flakes(im,t,'dust',90);im=PS.shade(im,.75*ease(s/.4) if n in('tanks','dzer','sign','kyiv') else 0);credit(im,cr)
        if n=='tanks':card(im,'AUG 1991','A COUP IN MOSCOW',t0+.15,t)
        elif n=='dzer':card(im,'3 DAYS','AND IT WAS OVER',t0+.1,t)
        elif n=='sign':card(im,'SIGNED','DECEMBER 8, 1991',t0+.5,t)
        elif n=='kyiv':card(im,'YES','TO INDEPENDENCE',t0+.05,t)
    elif n=='ballot':
        im=PS.shade(PS.ballot(t,s,u),ease((s-.3)/.3));card(im,'DEC 1, 1991','THE REAL BALLOT',t0+.4,t)
    elif n=='flagA':
        im=clip(t0,t,.15,.03) if CLIP else PS.flag(t,s,'down');card(im,'35 YEARS','AGO THIS WEEK',.35,t)
    elif n=='rise':
        c=V((300,300,17500,50,14),(500,500,11500,44,26));h=260*back((s-.15)/.7);im=world(c,t,{'SU':base(max(0,h),sheen=-300+s*1100)},.55)
        card(im,'THE USSR','1922 - 1991',t0+.2,t)
    elif n=='size':
        c=V((-1500,-300,7200,31,62),(300,200,8200,36,74));im=world(c,t,{'SU':base(230,sheen=-400+s*620)},.5);card(im,'1/6','OF ALL LAND ON EARTH',t0+.5,t)
    elif n=='zones':
        c=V((-1200,200,9000,52,18),(2300,1500,9000,46,42));S={'SU':base(200)}
        def d(im):
            L=np.zeros_like(im)
            for i in range(11):
                k=(s-.1-i*.12)/.2
                if k<=0:continue
                lo=30+15*i;q=np.array([[*ll(lo if lo<180 else 179.9,la),215] for la in np.linspace(36,78,46)]);p,_=c.pr(q);ins=[]
                m=PC['SU'];g=[(int((y1-0)),0) for y1 in ()]
                for (X,Y,_z) in q:
                    a_=int((X-m['x0'])/m['res']);b_=int((m['y1']-Y)/m['res']);ins.append(0<=b_<m['m'].shape[0] and 0<=a_<m['m'].shape[1] and m['m'][b_,a_]>0)
                cc=tuple(int(v*min(1,k)) for v in ((255,214,90) if (s-.1-i*.12)<.35 else (255,190,120)))
                for j in range(len(p)-1):
                    if ins[j] and ins[j+1]:cv2.line(L,tuple(map(int,p[j])),tuple(map(int,p[j+1])),cc,5,cv2.LINE_AA)
            glowadd(im,L,16)
        im=world(c,t,S,.35,d);card(im,str(min(11,max(1,int((s-.1)/.12)+1))),'TIME ZONES',t0+.1,t)
    elif n in('ltuA','ltuB'):
        L=PC['LTU']['c'];S={'SU':base(60)}
        if n=='ltuA':c=V((L[0]+250,L[1]-150,4600,40,40),(L[0]+60,L[1]-40,2300,46,28));S['LTU']=P_('LTU',tuple(int(lerp(a,b,ease((s-.7)/.5))) for a,b in zip(RED,COL['LTU'])),0,62);im=world(c,t,S,.4);card(im,'MARCH 1990',None,t0+.7,t)
        else:c=V((L[0],L[1]+20,1900,34,-30),(L[0],L[1]+20,1650,40,12));h=62+100*back((s-.05)/.55);S['LTU']=P_('LTU',None,60,h-60,sheen=-300+s*900);im=world(c,t,S,.3);label(im,c,'LTU',S['LTU'],t0+.25,t,84,-120);card(im,'FIRST TO LEAVE',None,t0+.7,t)
    elif n in('coupA','coupB'):
        S={'SU':base(70)}
        for k in('LTU',):S[k]=P_(k,None,70,60)
        c=V((MOS[0],MOS[1],5200,60,-12),(MOS[0],MOS[1],2900,48,4)) if n=='coupA' else V((MOS[0],MOS[1]-60,2900,40,46),(MOS[0],MOS[1]-60,4300,44,24))
        if n=='coupA':sh=7*math.exp(-s*1.2);c.cx+=sh*math.sin(t*41);c.cy+=sh*math.cos(t*37)
        def d(im):
            L=np.zeros_like(im);A=np.linspace(0,2*math.pi,90);k=1 if n=='coupA' else max(0,1-(s-.3)/.9)
            for j in range(4):
                q=((t*.75+j/4)%1);r=60+820*q;p,_=c.pr(np.stack([MOS[0]+r*np.cos(A),MOS[1]+r*np.sin(A),A*0+75],1));v=(1-q)*k;cv2.polylines(L,[p.astype(np.int32)],True,(int(255*v),int(170*v),int(60*v)),6,cv2.LINE_AA)
            a_,_=c.pr([[*MOS,75]]);b_,_=c.pr([[*MOS,75+520*(k if n=='coupB' else ease(s/.4))]]);cv2.line(L,tuple(map(int,a_[0])),tuple(map(int,b_[0])),(255,190,90),9,cv2.LINE_AA);cv2.circle(L,tuple(map(int,a_[0])),13,(255,240,200),-1,cv2.LINE_AA);glowadd(im,L,20)
            put(im,txt('MOSCOW',66,(255,255,255),6),a_[0,0],a_[0,1]+62)
        im=world(c,t,S,.4,d);0 if n=='coupA' else card(im,'3 DAYS','AND IT WAS OVER',t0+.35,t)
    elif n in('ukrA','ukrB'):
        U=PC['UKR']['c'];S={'SU':base(60)}
        for k in BALT:S[k]=P_(k,None,60,80)
        g=ease((s-.9)/.5) if n=='ukrA' else 1;h=0 if n=='ukrA' else 230*back((s-.02)/.6)
        S['UKR']=P_('UKR',tuple(int(lerp(a,b,g)) for a,b in zip(RED,COL['UKR'])),60 if h else 0,h if h else 62,sheen=(-300+s*800) if h else None)
        c=V((U[0]+500,U[1]+100,5200,46,-28),(U[0],U[1]+30,2900,50,-8)) if n=='ukrA' else V((U[0],U[1],2700,33,38),(U[0],U[1],2500,38,8))
        im=world(c,t,S,.35);label(im,c,'UKR',S['UKR'],t0+(1.2 if n=='ukrA' else 0),t,92)
        card(im,'DEC 1, 1991','THE VOTE',t0+.15,t) if n=='ukrA' else card(im,f'{int(90*ease((s-.1)/.8))}%','VOTED YES',t0+.1,t)
    elif n=='forest':
        S={'SU':base(50)};g=ease((s-.2)/.4)
        for k in BALT:S[k]=P_(k,None,50,70)
        S['RUS']=P_('RUS',tuple(int(lerp(a,b,g)) for a,b in zip(RED,(214,60,66))),0,52+50*g)
        for k in('BLR','UKR'):S[k]=P_(k,tuple(int(lerp(a,b,g)) for a,b in zip(RED,COL[k])),0,52+60*g)
        c=V((VIS[0]+700,VIS[1]-100,5200,50,14),(VIS[0]+260,VIS[1]-40,2700,40,34))
        def d(im):
            if s<.8:return
            r=ease((s-.8)/.35);L=np.zeros_like(im);a_,_=c.pr([[*VIS,115]]);b_,_=c.pr([[*VIS,115+170*r]]);cv2.line(L,tuple(map(int,a_[0])),tuple(map(int,b_[0])),(150,255,170),8,cv2.LINE_AA);cv2.circle(L,tuple(map(int,b_[0])),15,(230,255,235),-1,cv2.LINE_AA);glowadd(im,L,18);put(im,txt('VISKULI FOREST',50,(255,255,255),5),min(W-250,max(250,b_[0,0])),b_[0,1]-48,1,r)
        im=world(c,t,S,.35,d)
        label(im,c,'BLR',S['BLR'],t0+.4,t,54,14,70);label(im,c,'UKR',S['UKR'],t0+.4,t,60)
        p,_=c.pr([[*(MOS+[60,60]),110]]);put(im,txt('RUSSIA',60,(255,255,255),6),p[0,0],p[0,1],1,ease((s-.4)/.3));card(im,'DEC 8, 1991',None,t0+.2,t)
    elif n=='flagB':
        im=clip(t0,t,3.4,.025) if CLIP else PS.flag(t,s,'swap');card(im,'DEC 25, 1991','MOSCOW',t0+.3,t)
    else:
        sp=n=='split';e=back((s-.35)/.9)*.55 if sp else .55+.06*ease(u);g=ease((s-.2)/.35) if sp else 1
        c=V((500,150,13000,58,2),(420,-60,12200,48,10)) if sp else V((20,-560,11900,45,-10),(120,-500,11300,50,8))
        S={}
        for k in SU:
            dx,dy=spread(k,max(0,e));S[k]=P_(k,tuple(int(lerp(a,b,g)) for a,b in zip(RED,COL[k])),0 if sp and s<.3 else 60*max(0,e),200,dx,dy,sheen=(-300+s*1000) if not sp else None)
        if sp and s<.5:q=12*(1-s/.5);c.cx+=q*math.sin(t*63);c.cy+=q*math.cos(t*51)
        def d(im):
            if not sp:return
            L=np.zeros_like(im)
            if s<.45:
                v=math.sin(min(1,s/.3)*math.pi/2)*(1 if s<.3 else 1-(s-.3)/.15)
                for k in SU:
                    if k!='RUS':
                        for ed in PC[k]['edge']:p,_=c.pr(np.c_[ed,np.full(len(ed),205)]);cv2.polylines(L,[p.astype(np.int32)],True,(int(255*v),int(196*v),int(96*v)),4,cv2.LINE_AA)
            q=s-.3
            if q>0:
                for x,vv,vz,li,sz in SPARK:
                    if q<li:
                        p,_=c.pr([[x[0]+vv[0]*q*1.5,x[1]+vv[1]*q*1.5,200+vz*q-900*q*q],[x[0]+vv[0]*(q-.03)*1.5,x[1]+vv[1]*(q-.03)*1.5,200+vz*(q-.03)-900*(q-.03)**2]]);v=1-q/li;cv2.line(L,tuple(map(int,p[0])),tuple(map(int,p[1])),(int(255*v),int(170*v),int(70*v)),int(sz),cv2.LINE_AA)
            glowadd(im,L,14)
        im=world(c,t,S,.35,d)
        if sp:card(im,'15','NEW COUNTRIES',t0+.75,t)
        else:
            for i,k in enumerate(SU):
                p,_=c.pr([[*( (PC[k]['c'] if k!='RUS' else np.array([300.,500.]))+[S[k]['dx'],S[k]['dy']]),S[k]['z']+200]]);v=(s-.25-i*.05)/.25
                if v>0:put(im,txt('?',74 if k in('RUS','KAZ','UKR') else 52,(255,255,255),6),p[0,0],p[0,1],back(v),1)
            card(im,'NAME ALL 15','IN THE COMMENTS',t0+.2,t)
    if s<.10 and t0>0:im=cv2.add(im,np.full_like(im,int(70*(1-s/.10))))   # flash on the cut
    im=cv2.multiply(im,VIG,scale=1/255);caption(im,t);return im
v=1-.42*np.clip((np.hypot((XX-W/2)/W*1.25,(YY-H/2)/H*1.25)-.42)/.5,0,1);VIG=cv2.merge([cv2.resize((v*255).astype(np.uint8),(W,H))]*3)
if __name__=='__main__':
    if os.environ.get('TEST'):
        import time;ts=[float(x) for x in os.environ['TEST'].split(',')];z=time.time();I=[frame(x) for x in ts];print((time.time()-z)/len(ts),'s/frame',SCN)
        cv2.imwrite(os.environ.get('OUT','tmp/test.jpg'),np.hstack([cv2.resize(i,(W//2,H//2),interpolation=cv2.INTER_AREA) for i in I])[...,::-1],[1,90]);sys.exit()
    i,n=map(int,os.environ.get('SEG','0/1').split('/'));N=round(TOT*FPS);A0,B0=map(int,os.environ.get('FR',f'0,{N}').split(','));a,b=A0+(B0-A0)*i//n,A0+(B0-A0)*(i+1)//n;os.makedirs('out',exist_ok=True)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-threads','1','-pix_fmt','yuv420p',os.environ.get('OUT',f'out/u{i}.mp4')],stdin=subprocess.PIPE)
    for k in range(a,b):p.stdin.write(frame(k/FPS).tobytes())
    p.stdin.close();p.wait()
