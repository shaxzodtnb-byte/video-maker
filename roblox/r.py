import numpy as np,cv2,sys,subprocess,math
from PIL import Image,ImageDraw,ImageFont
W,H,FPS,DUR=1080,1920,30,17.0
F=1650.0
FONT='/tmp/eg/fonts/Montserrat-ExtraBold.ttf'
ease=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)));lerp=lambda a,b,u:a+(b-a)*u
L=np.array([-.45,.8,-.55]);L/=np.linalg.norm(L)
def rot(ax,a):
    c,s=math.cos(a),math.sin(a)
    if ax=='x':return np.array([[1,0,0],[0,c,-s],[0,s,c]])
    if ax=='y':return np.array([[c,0,s],[0,1,0],[-s,0,c]])
    return np.array([[c,-s,0],[s,c,0],[0,0,1]])
FACES=[((1,3,7,5),(1,0,0)),((0,4,6,2),(-1,0,0)),((2,6,7,3),(0,1,0)),((0,1,5,4),(0,-1,0)),((4,5,7,6),(0,0,1)),((0,2,3,1),(0,0,-1))]
def box(c,s,col,R=None,pivot=None):
    c=np.array(c,float);h=np.array(s,float)/2
    v=np.array([[c[0]+h[0]*(1 if i&1 else -1),c[1]+h[1]*(1 if i&2 else -1),c[2]+h[2]*(1 if i&4 else -1)] for i in range(8)])
    n=np.array([f[1] for f in FACES],float)
    if R is not None:
        p=np.array(pivot if pivot is not None else c,float);v=(v-p)@R.T+p;n=n@R.T
    return [v,n,col]
def xform(b,M,t):return [b[0]@M.T+t,b[1]@M.T,b[2]]
class Cam:
    def __init__(s,pos,tgt):
        s.p=np.array(pos,float);f=np.array(tgt,float)-s.p;f/=np.linalg.norm(f);r=np.cross([0,1,0],f);r/=np.linalg.norm(r);u=np.cross(f,r);s.M=np.array([r,u,f])
    def pr(s,v):
        q=(v-s.p)@s.M.T;z=q[:,2];return np.c_[W/2+F*q[:,0]/np.maximum(z,.1),H*.52-F*q[:,1]/np.maximum(z,.1)],z
def draw(im,cam,b,edge=True):
    v,n,col=b;p,z=cam.pr(v)
    if z.min()<.5:return
    for k,(idx,_) in enumerate(FACES):
        idx=list(idx)
        if np.dot(n[k],cam.p-v[idx].mean(0))<=0:continue
        sh=.52+.55*max(0,np.dot(n[k],L))+.08*max(0,n[k][1])
        fog=min(.55,max(0,(z[idx].mean()-30)/80))
        c=np.clip(np.array(col)*sh,0,255)*(1-fog)+np.array([255,205,170])*fog
        q=np.int32(p[idx]*16)
        cv2.fillConvexPoly(im,q,c.tolist(),cv2.LINE_AA,4)
        if edge:cv2.polylines(im,[q],True,(c*.66).tolist(),2,cv2.LINE_AA,4)
def depth(cam,b):return float(((b[0].mean(0)-cam.p)@cam.M[2]))
def circle3(im,cam,cen,r,col,n=14):
    a=np.linspace(0,2*np.pi,n,endpoint=False);v=np.c_[cen[0]+r*np.cos(a),np.full(n,cen[1]),cen[2]+r*np.sin(a)];p,z=cam.pr(v)
    if z.min()>.5:cv2.fillConvexPoly(im,np.int32(p*16),col,cv2.LINE_AA,4)
# colours are BGR
RED=(60,60,230);ORG=(40,150,250);YEL=(50,215,255);GRN=(90,200,80);BLU=(235,150,50);PUR=(220,90,170);WHT=(245,245,245);DARK=(45,42,40)
SKIN=(140,190,240);SHIRT=(55,85,135);PANTS=(95,80,70);HAIR=(235,235,238)
# platforms: x, top y, width, depth, colour
PL=[(0,0,6,6,GRN),(7,.4,3.4,3.4,BLU),(13,.8,3.4,3.4,YEL),(19,1.0,3.2,3.2,PUR),(25,1.2,3.4,3.4,ORG),(33,1.6,6.5,6.5,(60,200,250))]
def plat_z(i,t):
    if i==3:return 5.2*ease((t-7.9)/.45)*(1-ease((t-10.6)/.6))
    return 0
def plats(t):
    out=[]
    for i,(x,y,w,d,col) in enumerate(PL):
        z=plat_z(i,t);out.append((x,y,z,w,d,col))
    return out
# ---------- grandpa
def jump(t,t0,x0,x1,y0,y1,dur=.75,hgt=2.6):
    u=(t-t0)/dur;return (lerp(x0,x1,u),lerp(y0,y1,u)+4*hgt*u*(1-u),u)
JUMPS=[(3.35,0,1),(5.25,1,2),(11.7,2,3),(12.75,3,4),(13.8,4,5)]
FALL=8.05;SPLASH=9.05;RESPAWN=10.55
def state(t):
    """feet position, pose, airborne"""
    cur=0
    for t0,a,b in JUMPS[:2]:
        if t>=t0+.75:cur=b
    x,y=PL[cur][0],PL[cur][1];air=0
    for t0,a,b in JUMPS[:2]:
        if t0<=t<t0+.75:x,y,air=jump(t,t0,PL[a][0],PL[b][0],PL[a][1],PL[b][1])
    if FALL<=t<RESPAWN:
        u=t-FALL;x=PL[2][0]+4.4*min(u,1.0);y=PL[2][1]+7.2*u-13*u*u;air=.5
    if t>=RESPAWN:
        cur=2;x,y=PL[2][0],PL[2][1];air=0
        for t0,a,b in JUMPS[2:]:
            if t>=t0+.75:x,y=PL[b][0],PL[b][1]
            elif t>=t0:x,y,air=jump(t,t0,PL[a][0],PL[b][0],PL[a][1],PL[b][1])
    return np.array([x,y,0.]),air
def grandpa(t):
    pos,air=state(t)
    legA=legB=armA=armB=0.;headpitch=0;yawf=np.array([1,0,-.85]);bob=0;dance=0
    armA=.05*math.sin(t*2);armB=-armA
    if air>0:
        legA=-.9;legB=.55;armA=-2.5;armB=-2.3
        if FALL<=t<RESPAWN:armA=-2.6+.9*math.sin(t*28);armB=-2.6-.9*math.sin(t*28);legA=.9*math.sin(t*24);legB=-legA
    for t0,_,_ in JUMPS:            # crouch before and after a jump
        for tc in (t0-.12,t0+.83):
            k=max(0,1-abs(t-tc)/.14);bob-=.35*k
    if t<2.6:armA=-2.7+.45*math.sin(t*9) if .5<t<2.3 else armA
    if 7.2<t<FALL:headpitch=.18
    if t>=14.6:
        dance=1;s=math.sin((t-14.6)*9);armA=-2.7+.5*s;armB=-2.7-.5*s;legA=.35*s;legB=-.35*s;bob=.35*abs(s)
    face=yawf/np.linalg.norm(yawf)
    if t>=14.6:face=np.array([.45,0,-1.]);face/=np.linalg.norm(face)
    yaw=math.atan2(face[0],face[2]);M=rot('y',yaw)
    if dance:M=rot('y',yaw+.5*math.sin((t-14.6)*4.5))
    base=pos+[0,bob,0]
    def limb(c,s,col,ang,piv,extra=()):
        R=rot('x',ang);bs=[box(c,s,col,R,piv)]
        for ec,es,ecol in extra:bs.append(box(ec,es,ecol,R,piv))
        return bs
    parts={}
    parts['legL']=limb((-.5,1,0),(.98,2,1),PANTS,legA,(-.5,2,0),[((-.5,.2,.18),(1.02,.42,1.4),DARK)])
    parts['legR']=limb((.5,1,0),(.98,2,1),PANTS,legB,(.5,2,0),[((.5,.2,.18),(1.02,.42,1.4),DARK)])
    parts['torso']=[box((0,3,0),(2,2,1),SHIRT),box((0,3.35,.52),(.55,1.3,.06),WHT),box((0,2.55,.53),(.12,.12,.08),YEL),box((0,2.1,.0),(2.04,.22,1.04),DARK)]
    parts['armL']=limb((-1.52,3,0),(.98,2,.98),SHIRT,armA,(-1.52,3.7,0),[((-1.52,1.85,0),(.9,.4,.9),SKIN)])
    cane=[]
    if t<2.9 or t>=15.0:pass
    parts['armR']=limb((1.52,3,0),(.98,2,.98),SHIRT,armB,(1.52,3.7,0),[((1.52,1.85,0),(.9,.4,.9),SKIN)]+([((1.55,1.0,.55),(.2,2.1,.2),(40,90,150)),((1.55,2.0,.75),(.2,.2,.62),(40,90,150))] if air==0 and t<14.6 else []))
    hp=(0,4.1,0);R=rot('x',headpitch)
    B=lambda c,s,col:box(c,s,col,R,hp)
    head=[B((0,4.75,0),(1.5,1.4,1.4),SKIN)]
    face_=[]
    for sx in(-1,1):
        head+= [B((sx*.79,4.62,-.12),(.14,.72,1.0),HAIR)]
        face_+=[B((sx*.34,5.2,.73),(.52,.13,.08),HAIR)]
        face_+=[B((sx*.34,4.93,.72),(.17,.22,.04),DARK)]
        for dx,dy,ww,hh in((0,.21,.56,.07),(0,-.21,.56,.07),(-.27,0,.07,.46),(.27,0,.07,.46)):
            face_.append(B((sx*.34+dx,4.92+dy,.79),(ww,hh,.05),(30,30,35)))
    face_+=[B((0,4.97,.8),(.16,.07,.05),(30,30,35)),B((0,4.64,.8),(.24,.3,.2),(120,165,225))]
    mouth_open=1 if (FALL<t<SPLASH) else 0
    face_+=[B((-.32,4.42,.8),(.56,.22,.18),HAIR),B((.32,4.42,.8),(.56,.22,.18),HAIR)]
    face_+=[B((0,4.02-.1*mouth_open,.72),(1.34,.46,.3),HAIR),B((0,3.68-.1*mouth_open,.7),(.84,.34,.28),HAIR),B((0,4.3,.74),(.4,.12+.14*mouth_open,.1),(60,60,150))]
    head+=[B((0,4.6,-.74),(1.6,.85,.14),HAIR),B((-.12,5.48,-.1),(.2,.1,.6),HAIR)]
    parts['head']=head;parts['face']=face_
    out={k:[xform(b,M,base) for b in v] for k,v in parts.items()}
    return out,pos,air,M,base
# ---------- camera (smoothed follow)
TS=np.arange(0,int(DUR*FPS))/FPS
raw=np.array([state(t)[0] for t in TS]);raw[(TS>=FALL)&(TS<RESPAWN),1]=np.maximum(raw[(TS>=FALL)&(TS<RESPAWN),1],-2.5)
k=np.exp(-.5*(np.arange(-18,19)/7)**2);k/=k.sum()
SM=np.stack([np.convolve(np.pad(raw[:,i],18,mode='edge'),k,'valid') for i in range(3)],1)
def camera(t,i):
    c=SM[i];close=1-ease((t-1.7)/1.3)
    tgt=c+[lerp(2.0,.1,close),lerp(2.0,4.3,close),0];off=np.array([lerp(11,5.6,close),lerp(9.5,1.9,close),lerp(-24,-11.5,close)])
    if t>=14.6:
        u=ease((t-14.6)/1.6);tgt=c+[.3,3.0,0];off=np.array([lerp(11,7,u),lerp(9.5,4.5,u),lerp(-24,-19,u)])
    if SPLASH<t<SPLASH+.5:off=off+np.random.RandomState(int(t*90)).randn(3)*(SPLASH+.5-t)*.7
    return Cam(tgt+off*(1 if close>.9 else lerp(.84,1,close)),tgt)
# ---------- backdrop
rs=np.random.RandomState(3)
def tile(n,cut):
    f=np.fft.fftfreq(n)*n;r=np.hypot(*np.meshgrid(f,f));a=np.real(np.fft.ifft2(np.fft.fft2(rs.rand(n,n))*np.exp(-(r/cut)**2)*(r>0)));return (a/a.std()).astype(np.float32)
N1=tile(512,11)+.35*tile(512,30);N1=np.clip(.52+.17*N1,0,1).astype(np.float32)
lut=np.zeros((256,3),np.float32)
for i in range(256):
    v=i/255
    stops=[(0,(10,25,120)),(.4,(10,55,215)),(.55,(10,120,250)),(.68,(40,210,255)),(1,(150,245,255))]
    for (a,ca),(b,cb) in zip(stops,stops[1:]):
        if a<=v<=b:lut[i]=np.array(ca)+(np.array(cb)-ca)*((v-a)/(b-a))
SH=2
yy,xx=np.mgrid[0:H//SH,0:W//SH].astype(np.float32)*SH
clouds=[(rs.uniform(-200,1300),rs.uniform(60,520),rs.uniform(60,130)) for _ in range(9)]
def back(cam,t):
    d=np.stack([(xx-W/2)/F,-(yy-H*.52)/F,np.ones_like(xx)],-1)@cam.M
    hor=d[...,1]
    g=np.clip(hor*3.2,0,1)[...,None]
    sky=np.array([255,215,160],np.float32)*(1-g)+np.array([230,140,70],np.float32)*g
    k=(-7-cam.p[1])/np.minimum(d[...,1],-.001)
    wx=cam.p[0]+d[...,0]*k;wz=cam.p[2]+d[...,2]*k
    u=np.mod(wx*11+t*9+20*np.sin(wz*.13+t),512).astype(np.float32);v=np.mod(wz*11+t*5,512).astype(np.float32)
    n=cv2.remap(N1.astype(np.float32),u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    lava=lut[np.clip(n*255,0,255).astype(np.uint8)]
    fog=np.clip((k-30)/90,0,1)[...,None];lava=lava*(1-fog)+np.array([110,185,255],np.float32)*fog
    out=np.where((hor<-.004)[...,None],lava,sky)
    return cv2.resize(out.astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)
CL=np.zeros((600,W),np.float32)
for x,y,r in clouds:
    for j in range(6):cv2.circle(CL,(int(x+rs.uniform(-1.4,1.4)*r),int(y+rs.uniform(-.25,.25)*r)),int(r*rs.uniform(.35,.6)),1.0,-1)
CL=cv2.GaussianBlur(CL,(0,0),9)[...,None]*.85
# ---------- particles
def cubes(t,t0,origin,cols,n,spd,seed,size,grav=16,up=9):
    r=np.random.RandomState(seed);u=t-t0;out=[]
    for i in range(n):
        v=np.array([r.uniform(-1,1)*spd,r.uniform(.3,1)*up,r.uniform(-1,1)*spd]);p=origin+v*u+[0,-grav*u*u/2,0]
        R=rot('x',u*r.uniform(-9,9))@rot('y',u*r.uniform(-9,9))
        out.append(box(p,(size,size,size),cols[i%len(cols)],R))
    return out
def text(im,s,y,size,col=(255,255,255),sc=1.0):
    f=ImageFont.truetype(FONT,int(size*sc));l,t,r,b=f.getbbox(s,stroke_width=int(size*.11));tw,th=r-l,b-t
    if tw>W-60:return text(im,s,y,size*(W-60)/tw,col,1.0)
    lay=Image.new('RGBA',(tw+8,th+16));d=ImageDraw.Draw(lay)
    d.text((4-l,12-t),s,font=f,fill=(0,0,0,255),stroke_width=int(size*.11),stroke_fill=(0,0,0,255))
    d.text((4-l,4-t),s,font=f,fill=col+(255,),stroke_width=int(size*.11),stroke_fill=(20,16,30,255))
    a=np.asarray(lay).astype(np.float32);x=(W-a.shape[1])//2;y=int(y-a.shape[0]/2)
    r_=im[y:y+a.shape[0],x:x+a.shape[1]];al=a[...,3:]/255;r_[:]=r_*(1-al)+a[...,2::-1]*al
CAP=[(.3,2.3,"GRANDPA'S FIRST OBBY",(255,255,255)),(3.2,4.5,"JUMP 1... EASY!",(120,255,120)),(4.95,6.4,"JUMP 2... TOO EASY!",(120,255,120)),(7.3,8.9,"JUMP 3...",(255,215,60)),(9.25,10.4,"OOF!",(255,80,70)),(10.95,12.7,"NEVER GIVE UP!",(255,255,255)),(15.0,17,"LEGEND.",(255,215,60))]
def frame(t,i):
    cam=camera(t,i);im=back(cam,t)
    hy=int(min(600,max(120,H*.52+F*(cam.M[1,1]*0+cam.M[2,1]/cam.M[2,2])*.0+0)))
    d0=np.array([cam.M[2,0],0,cam.M[2,2]]);d0/=np.linalg.norm(d0);p,_=cam.pr(np.array([cam.p+d0*1000]));hy=int(p[0,1])
    if hy>80:
        hh=min(600,hy-20);a=CL[:hh]*np.clip((hy-np.arange(hh))/150,0,1)[:,None,None];im[:hh]=(im[:hh]*(1-a)+255*a).astype(np.uint8)
    # platforms far to near
    pls=plats(t)
    for x,y,z,w,dp,col in sorted(pls,key=lambda q:-float((np.array([q[0],q[1],q[2]])-cam.p)@cam.M[2])):
        draw(im,cam,box((x,-3.6,z),(w*.32,6.0,dp*.32),(120,120,135)))
        draw(im,cam,box((x,y-.45,z),(w,.9,dp),col))
        for gx in np.arange(-w/2+.6,w/2-.3,1.1):
            for gz in np.arange(-dp/2+.6,dp/2-.3,1.1):
                circle3(im,cam,(x+gx,y+.001,z+gz),.3,[c*.82 for c in col])
                circle3(im,cam,(x+gx,y+.1,z+gz),.27,[min(255,c*1.08+14) for c in col])
    # trophy on the last platform
    fx,fy=PL[5][0]+2.0,PL[5][1];tr=[box((fx,fy+.25,1.6),(1.1,.5,1.1),DARK),box((fx,fy+.9,1.6),(.35,.8,.35),YEL),box((fx,fy+1.75,1.6),(1.3,1.0,1.3),YEL),box((fx-.85,fy+1.85,1.6),(.3,.6,.3),YEL),box((fx+.85,fy+1.85,1.6),(.3,.6,.3),YEL)]
    for b in tr:draw(im,cam,b)
    parts,pos,air,M,base=grandpa(t)
    visible=not(SPLASH<=t<RESPAWN)
    if visible:
        ground=None
        for x,y,z,w,dp,col in pls:
            if abs(pos[0]-x)<w/2 and abs(pos[2]-z)<dp/2 and y<=pos[1]+.05:ground=y
        if ground is not None:
            ov=im.copy();circle3(ov,cam,(pos[0],ground+.12,pos[2]),max(.6,1.35-(pos[1]-ground)*.2),(20,20,30),24);cv2.addWeighted(ov,.38,im,.62,0,im)
        order=sorted([k for k in parts if k!='face'],key=lambda k:-depth(cam,parts[k][0]))
        if 'head' in order:order.remove('head');order.append('head')
        for k_ in order:
            bs=parts[k_]
            if k_=='head':
                hc=bs[0][0].mean(0)
                for b in sorted(bs[1:],key=lambda b:-depth(cam,b)):
                    if depth(cam,b)>depth(cam,bs[0]):draw(im,cam,b)
                draw(im,cam,bs[0])
                for b in bs[1:]:
                    if depth(cam,b)<=depth(cam,bs[0]):draw(im,cam,b)
                front=bs[0][1][4]
                if np.dot(front,cam.p-hc)>0:
                    for b in sorted(parts['face'],key=lambda b:-depth(cam,b)):draw(im,cam,b,edge=False)
            else:
                draw(im,cam,bs[0])
                for b in sorted(bs[1:],key=lambda b:-depth(cam,b)):
                    if depth(cam,b)<depth(cam,bs[0])+.6:draw(im,cam,b)
    ex=np.array([PL[2][0]+4.4,-6.4,0])
    if SPLASH<=t<RESPAWN:
        for b in cubes(t,SPLASH,ex+[0,.5,0],[SKIN,SHIRT,SHIRT,PANTS,HAIR,HAIR],24,5,1,.75,grav=20,up=18):draw(im,cam,b)
        for b in cubes(t,SPLASH,ex,[(30,120,255),(40,200,255),(20,70,230)],50,6,2,.38,grav=22,up=15):draw(im,cam,b,False)
    if RESPAWN<=t<RESPAWN+.8:
        for b in cubes(t,RESPAWN,pos+[0,3,0],[(255,240,180),(255,255,255),(255,220,90)],40,5,4,.24,grav=0,up=4):draw(im,cam,b,False)
    for t0,_,pl in JUMPS:
        land=t0+.75
        if land<=t<land+.45:
            for b in cubes(t,land,np.array([PL[pl][0],PL[pl][1]+.1,0.]),[(235,235,235)],14,5,int(land*10),.22*(1-(t-land)/.45),grav=8,up=3):draw(im,cam,b,False)
    if t>=14.55:
        for b in cubes(t,14.55,np.array([PL[5][0],PL[5][1]+4,0.]),[RED,ORG,YEL,GRN,BLU,PUR],130,7,7,.3,grav=7,up=14):draw(im,cam,b,False)
    for a,b,s,col in CAP:
        if a<=t<b:
            u=(t-a)/.18;sc=1+.35*max(0,1-u)*(1) if u<1 else 1
            text(im,s,330,118 if len(s)<12 else 96,col,sc)
    if t>=8.9 and t<RESPAWN+.0 and t>=SPLASH:
        ov=im.copy();ov[:]=(30,30,200);k=max(0,.45-(t-SPLASH)*.6)
        if k>0:cv2.addWeighted(ov,k,im,1-k,0,im)
    deaths=1 if t>=SPLASH else 0
    cv2.rectangle(im,(40,70),(360,160),(25,20,30),-1)
    lay=Image.fromarray(im[70:160,40:360,::-1].copy());d=ImageDraw.Draw(lay);d.text((160,45),f'DEATHS: {deaths}',font=ImageFont.truetype(FONT,40),fill=(255,255,255),anchor='mm');im[70:160,40:360]=np.asarray(lay)[:,:,::-1]
    return im
if __name__=='__main__':
    if sys.argv[1]=='test':
        for t in map(float,sys.argv[2:]):cv2.imwrite(f'tmp/t{t}.jpg',frame(t,int(t*FPS)))
    else:
        k,n=int(sys.argv[1]),int(sys.argv[2]);N=int(DUR*FPS);a,b=N*k//n,N*(k+1)//n
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 18 -threads 1 -pix_fmt yuv420p tmp/s{k}.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/FPS,i).tobytes())
        p.stdin.close();p.wait()
