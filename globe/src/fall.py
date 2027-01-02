from ui import *
from numba import njit,prange
import earth as EA
from scape import nz,starf,tone
T=json.load(open('timing.json'))['fall'];S=T['s'];TOT=T['total'];CP=caps(S)
FD=np.load('fall.npy');TC=FD[-1,0]
def sim(m):
    """minutes -> depth km below Spain, speed km/s (PREM free fall, mirrored after the centre)"""
    s=m*60;a=min(s,2*TC-s);d=float(np.interp(a,FD[:,0],FD[:,1]));v=float(np.interp(a,FD[:,0],FD[:,2]));return (d if s<=TC else 12742-d),v
N1=nz(1024,21);N2=nz(1024,22,6,16);N3=nz(1024,23,4,4)
LANDL=(EA.LAND**2*1.15).astype(np.float32);E3=EA.hm('globe',1)[0].astype(np.float32)
def uv(la,lo):la,lo=math.radians(la),math.radians(lo);return np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)])
AX=uv(40.4,-3.7)
@njit(fastmath=True,inline='always')
def b2(a,x,y):
    h,w=a.shape;i=math.floor(x);j=math.floor(y);fx=x-i;fy=y-j;i=int(i);j=int(j);return (a[j%h,i%w]*(1-fx)+a[j%h,(i+1)%w]*fx)*(1-fy)+(a[(j+1)%h,i%w]*(1-fx)+a[(j+1)%h,(i+1)%w]*fx)*fy
@njit(parallel=True,fastmath=True)
def cutg(eye,D,RR,U,k,sx,sy,A,B1,B2,phi,sun,land,hm,N1,N2,N3,W,H,t):
    """globe with a wedge taken out around the axis A (half angle phi around B1)"""
    O=np.zeros((H,W,4),np.float32);h0,w0=land.shape[:2];h1,w1=hm.shape;c_=eye@eye-1
    ca,sa=math.cos(phi),math.sin(phi);P=np.zeros((2,3));Q=np.zeros((2,3))
    for s in range(2):
        g=1 if s else -1
        for c in range(3):P[s,c]=ca*B1[c]+g*sa*B2[c];Q[s,c]=-g*sa*B1[c]+ca*B2[c]
    for j in prange(H):
        for i in range(W):
            u=(i+.5-W/2-sx)*k;v=-(j+.5-H/2-sy)*k;dx=D[0]+u*RR[0]+v*U[0];dy=D[1]+u*RR[1]+v*U[1];dz=D[2]+u*RR[2]+v*U[2];q=1/math.sqrt(dx*dx+dy*dy+dz*dz);dx*=q;dy*=q;dz*=q
            b=eye[0]*dx+eye[1]*dy+eye[2]*dz;cc=b*b-c_;d=math.sqrt(max(0.,c_+1-b*b))-1
            if cc<=0:
                a=math.exp(-d*38)*.75+math.exp(-d*9)*.18;O[j,i,0]=a;O[j,i,1]=a*.5;O[j,i,2]=a*.18;O[j,i,3]=0;continue
            s=math.sqrt(cc);t0=-b-s;t1=-b+s;x=eye[0]+t0*dx;y=eye[1]+t0*dy;z=eye[2]+t0*dz
            p1=x*B1[0]+y*B1[1]+z*B1[2];p2=x*B2[0]+y*B2[1]+z*B2[2];hitc=-1;tt=1e9
            if phi>.001 and p1*ca>-1e9 and math.atan2(abs(p2),p1)<phi:
                for m in range(2):
                    dn=dx*Q[m,0]+dy*Q[m,1]+dz*Q[m,2]
                    if abs(dn)<1e-9:continue
                    w=-(eye[0]*Q[m,0]+eye[1]*Q[m,1]+eye[2]*Q[m,2])/dn
                    if w<t0 or w>t1:continue
                    X=eye[0]+w*dx;Y=eye[1]+w*dy;Z=eye[2]+w*dz
                    if X*P[m,0]+Y*P[m,1]+Z*P[m,2]>=0 and w<tt:tt=w;hitc=m
                if hitc>=0:x=eye[0]+tt*dx;y=eye[1]+tt*dy;z=eye[2]+tt*dz
            O[j,i,3]=1
            if hitc<0:
                la=math.asin(min(1.,max(-1.,z)));lo=math.atan2(y,x);X=(lo/math.pi+1)*w0/2-.5;Y=min(max((.5-la/math.pi)*h0-.5,0.),h0-1.01);hx=(lo/math.pi+1)*w1/2-.5;hy=min(max((.5-la/math.pi)*h1-.5,1.),h1-2.01);e=b2(hm,hx,hy)
                gx=(max(0.,b2(hm,hx+1,hy))-max(0.,b2(hm,hx-1,hy)))*6e-4;gy=(max(0.,b2(hm,hx,hy+1))-max(0.,b2(hm,hx,hy-1)))*6e-4
                ex,ey=-math.sin(lo),math.cos(lo);nx=x-gx*ex-gy*math.sin(la)*math.cos(lo);ny=y-gx*ey-gy*math.sin(la)*math.sin(lo);nz_=z+gy*math.cos(la);q=1/math.sqrt(nx*nx+ny*ny+nz_*nz_)
                df=max(0.,(nx*sun[0]+ny*sun[1]+nz_*sun[2])*q);fr=max(0.,-(x*dx+y*dy+z*dz));a=max(0.,1-fr)**3*.6;sea=min(1.,max(0.,-e/40+.5));dp=math.exp(min(0.,e)/1500.)
                for c in range(3):
                    L=b2(land[:,:,c],X,Y);w_=(.30+.16*dp,.09+.17*dp,.03+.05*dp)[c];O[j,i,c]=(L*(1-sea)+w_*sea)*(.22+1.15*df);O[j,i,c]+=((1.,.55,.2)[c]-O[j,i,c])*a
            else:
                r=math.sqrt(x*x+y*y+z*z);ax=x*A[0]+y*A[1]+z*A[2];th=math.acos(min(1.,max(-1.,ax/(r+1e-9))));n=b2(N1,th*170+r*60,r*420)*.5+b2(N2,th*300,r*700)*.35
                if r>.9945:c0,c1,c2=.13,.17,.22
                elif r>.894:f=(r-.894)/.1;c0,c1,c2=.045,.11,.50-.10*f
                elif r>.546:f=(r-.546)/.348;c0,c1,c2=.03+.0*f,.20-.10*f,.85-.38*f
                elif r>.1917:
                    f=(r-.1917)/.354;n=b2(N3,th*110+t*9+6*math.sin(r*20),r*330-t*7)*.7+b2(N1,th*240-t*16,r*520+t*6)*.35;c0,c1,c2=.10-.05*f,.62-.22*f,1.25-.1*f
                else:n*=.4;c0,c1,c2=.55,1.0,1.35
                for e,wd in((.9945,.0016),(.894,.002),(.546,.003),(.1917,.003)):
                    g=math.exp(-((r-e)/wd)**2)*.7;c0+=g*.25;c1+=g*.5;c2+=g*.8
                l=(1.,.72)[hitc]*(1+.20*n);O[j,i,0]=c0*l;O[j,i,1]=c1*l;O[j,i,2]=c2*l
    return O
def gcam(dist,yaw,pitch,fov=34,roll=0.):
    """orbits the centre with the tunnel axis upright; yaw 0 faces the cut"""
    B=uv(-20,-75);B=B-(B@AX)*AX;B/=np.linalg.norm(B);B_2=np.cross(AX,B);y,p=math.radians(yaw),math.radians(pitch);e=(math.cos(y)*B+math.sin(y)*B_2)*math.cos(p)+math.sin(p)*AX;eye=e*dist;D=-e;R=np.cross(D,AX);R/=np.linalg.norm(R);U=np.cross(R,D)
    c,s=math.cos(roll),math.sin(roll);R,U=R*c+U*s,U*c-R*s;return eye,D,R,U,math.tan(math.radians(fov)/2)/(W/2),B,B_2
def cut(t,dist,yaw,pitch,phi,sx=0,sy=0,depth=0,fov=34):
    eye,D,R,U,k,B1,B_2=gcam(dist,yaw,pitch,fov);s=-.55*R+.55*U-.65*D;s/=np.linalg.norm(s);O=cutg(eye,D,R,U,k,sx*W,sy*W,AX,B1,B_2,math.radians(phi),s,LANDL,E3,N1,N2,N3,W,H,float(t))
    im=O[...,:3]+starf(W,H,5,1100)*.8*(1-O[...,3:]);im=tone(im,1.25)
    def pr(d):
        v=AX*(1-d/6371)-eye;z=v@D;return W/2+sx*W+v@R/z/k,H/2+sy*W-v@U/z/k
    return im.astype(np.float32),pr
def tube(im,p,q,w=9,col=(.10,.05,.03)):
    a,b=[tuple(int(c*16) for c in z) for z in(p,q)];cv2.line(im,a,b,(.45,.85,1.),w+6,cv2.LINE_AA,4);cv2.line(im,a,b,col,w,cv2.LINE_AA,4)
def dot(im,x,y,t,r=17):
    yy,xx=np.mgrid[-90:90,-90:90];x0,y0=int(x),int(y)
    if x0<95 or y0<95 or x0>W-95 or y0>H-95:return
    g=np.exp(-(xx**2+yy**2)/(2*(26+4*math.sin(t*9))**2))[...,None]*.8;q=im[y0-90:y0+90,x0-90:x0+90];q[:]=q*(1-g)+g*np.array([1,.9,.35]);cv2.circle(im,(x0,y0),r,(.1,.05,.03),-1,cv2.LINE_AA);cv2.circle(im,(x0,y0),r-4,(1,1,1),-1,cv2.LINE_AA)
# ---------- shaft seen from inside / from above
LAY={'crust':((.055,.085,.13),(.20,.29,.40),.0),'mantle':((.02,.05,.20),(.04,.20,.80),.35),'outer':((.02,.18,.80),(.10,.62,1.5),.8),'inner':((.35,.75,1.2),(.7,1.1,1.5),1.),'grass':((.16,.20,.26),(.30,.36,.42),.0)}
@njit(parallel=True,fastmath=True)
def shaft(W,H,k,cx,cy,rot,zc,zs,N1,N2,N3,c0,c1,em,liq,far,fogd,gr,gc,t,rx,ry):
    """camera on the axis looking along it. zc>0: height above the ground plane (radius-1 hole); zs: how far the wall has scrolled"""
    O=np.zeros((H,W,3),np.float32);cr,sr=math.cos(rot),math.sin(rot)
    for j in prange(H):
        for i in range(W):
            u=(i+.5-W/2-cx)*k;v=(j+.5-H/2-cy)*k;u,v=u*cr-v*sr,u*sr+v*cr
            if zc>0:
                gx=u*zc+rx;gy=v*zc+ry;r=math.sqrt(gx*gx+gy*gy);a=math.atan2(gy,gx);edge=1+.035*b2(N3,a*325.949,30.)+.014*b2(N1,a*325.949,9.)
                if r>edge:
                    n=b2(N1,gx*60+99,gy*60+40);big=b2(N3,gx*14,gy*14);wa=.5*big
                    m=b2(N2,gx*520+40*wa,gy*170+60*wa);l=b2(N2,gx*520+40*wa+1.5,gy*170+60*wa+1.5);f=b2(N1,gx*900,gy*300+40*n);st=b2(N1,gx*210+55,gy*210+13);st2=b2(N1,gx*210+58,gy*210+16)
                    d=math.exp(-(r-edge)/.13)*(1+.3*m);d=min(1.,max(0.,d+.16*n-.07));s=.74+.34*(m-l)+.13*f;dr=min(1.,max(0.,(big-.2)*.9))*.55;rk=min(1.,max(0.,(st-1.75)*6))*min(1.,max(0.,(n+.2)*2))
                    for c in range(3):
                        q=gr[c]*(1+.30*n+.10*big);q=q*(1-dr)+(.10,.27,.33)[c]*dr;q=q*(1-d)+(.10,.17,.25)[c]*d*(1+.25*n);q=q*(1-rk)+(.33,.36,.38)[c]*rk*(1+.5*(st-st2));O[j,i,c]=max(.12,s)*q*gc*(1-.55*math.exp(-(r-edge)/.025))
                    continue
            # inside the cylinder: |o+z*(u,v)|=1
            A=u*u+v*v+1e-9;B=u*rx+v*ry;C=rx*rx+ry*ry-1;z=(-B+math.sqrt(max(0.,B*B-A*C)))/A;px=rx+z*u;py=ry+z*v;a=math.atan2(py,px);dep=z-max(0.,zc);w=z+zs;ta=a*1024/(2*math.pi)
            fo=math.exp(-dep/fogd);lod=min(1.,14/z)
            if liq>0:
                x1=ta*.5+14*math.sin(w*.35+t*1.3);n=b2(N3,x1,w*9+t*20)*.8+b2(N1,ta*1.-t*30,w*16)*.45*lod;n2=b2(N3,x1+3,w*9+t*20)*.8;s=1+.5*(n-n2)*2
            else:
                st=b2(N3,ta*.25,w*6);n=(b2(N1,ta,w*26)*.65+b2(N2,ta*2,w*70)*.5*lod+.5*st);n2=b2(N1,ta+3,w*26+3)*.65+b2(N2,ta*2+2.5,w*70+3)*.5*lod+.5*st;s=1+.55*(n-n2)
            f=min(1.,max(0.,.42+.26*n));cr_=max(0.,1-abs(b2(N1,ta*.5+300,w*13+77))*5.5)*(em>0)*lod
            lg=(1.,(.25+.9*math.exp(-dep*.5))*(1+.45*math.cos(a-2.2))*(1+.16*math.sin(w*9+.8*n)))[1] if zc>0 and em==0 else 1.
            if em==0 and zc<=0:lg=1+.30*math.sin(w*2.1+1.2*b2(N3,w*40.,3.))+.18*math.sin(w*5.3+.6*n)
            for c in range(3):
                q=(c0[c]*(1-f)+c1[c]*f)*max(.15,s)*lg+cr_*em*(.05,.5,1.6)[c];O[j,i,c]=q*fo+far[c]*(1-fo)
    return O
# ---------- astronaut (signed distance field)
@njit(fastmath=True,inline='always')
def cap(px,py,pz,a,b,r):
    bx,by,bz=b[0]-a[0],b[1]-a[1],b[2]-a[2];qx,qy,qz=px-a[0],py-a[1],pz-a[2];h=min(1.,max(0.,(qx*bx+qy*by+qz*bz)/(bx*bx+by*by+bz*bz)));qx-=bx*h;qy-=by*h;qz-=bz*h;return math.sqrt(qx*qx+qy*qy+qz*qz)-r
@njit(fastmath=True,inline='always')
def sm(a,b,k):
    h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25
@njit(fastmath=True)
def body(x,y,z,J):
    """J: joints sh0,el0,ha0,sh1,el1,ha1,hi0,kn0,fo0,hi1,kn1,fo1. returns distance, material"""
    d=cap(x,y,z,np.array([0.,.12,0.]),np.array([0.,.42,0.]),.215);d=sm(d,cap(x,y,z,np.array([0.,-.05,0.]),np.array([0.,.05,0.]),.19),.1)
    for s in range(2):
        d=sm(d,cap(x,y,z,J[s*3],J[s*3+1],.088),.06);d=min(d,cap(x,y,z,J[s*3+1],J[s*3+2],.078));d=sm(d,cap(x,y,z,J[6+s*3],J[7+s*3],.115),.07);d=min(d,cap(x,y,z,J[7+s*3],J[8+s*3],.10))
    m=0
    for s in range(2):
        g=cap(x,y,z,J[s*3+2],J[s*3+2]+(J[s*3+2]-J[s*3+1])*.28,.088)
        if g<d:d=g;m=2
        f=J[8+s*3];g=cap(x,y,z,f+np.array([0.,-.05,-.02]),f+np.array([0.,-.05,.13]),.10)
        if g<d:d=g;m=2
        a=J[s*3]*.42+J[s*3+1]*.58;b=J[s*3]*.34+J[s*3+1]*.66;g=cap(x,y,z,a,b,.093)
        if g<d:d=g;m=3
    hx,hy,hz=x,y-.80,z;r=math.sqrt(hx*hx+hy*hy+hz*hz);g=r-.235
    if g<d:d=g;m=0
    vx,vy,vz=x/1.12,y-.80,z-.055;g=(math.sqrt(vx*vx+(vy/.9)**2+vz*vz)-.20)
    if g<d and z>.1:d=g;m=1
    qx,qy,qz=abs(x)-.17,abs(y-.34)-.24,abs(z+.25)-.07;ox,oy,oz=max(qx,0.),max(qy,0.),max(qz,0.);g=math.sqrt(ox*ox+oy*oy+oz*oz)+min(max(qx,max(qy,qz)),0.)-.045
    if g<d:d=g;m=4
    qx,qy,qz=abs(x)-.10,abs(y-.28)-.065,abs(z-.215)-.03;ox,oy,oz=max(qx,0.),max(qy,0.),max(qz,0.);g=math.sqrt(ox*ox+oy*oy+oz*oz)+min(max(qx,max(qy,qz)),0.)-.015
    if g<d:d=g;m=5
    return d,m
@njit(parallel=True,fastmath=True)
def man(n,M,J,key,kc,rim,amb):
    """orthographic render in an n*n box spanning 3 units; M: world->model rotation"""
    O=np.zeros((n,n,4),np.float32)
    for j in prange(n):
        for i in range(n):
            X=((i+.5)/n-.5)*3.;Y=-((j+.5)/n-.5)*3.;ox,oy,oz=[M[c,0]*X+M[c,1]*Y+M[c,2]*2. for c in range(3)];oy+=.18;dx,dy,dz=-M[0,2],-M[1,2],-M[2,2];t=0.;mn=9.;hit=False;m=0
            for s in range(60):
                d,m=body(ox+t*dx,oy+t*dy,oz+t*dz,J);mn=min(mn,d)
                if d<.002:hit=True;break
                t+=d*.9
                if t>4:break
            if not hit:
                a=max(0.,1-mn*n/3.);
                if a<=0:continue
                O[j,i,3]=a;c_=.12
                for c in range(3):O[j,i,c]=a*(.25*amb[c]+.5*rim[c])
                continue
            x,y,z=ox+t*dx,oy+t*dy,oz+t*dz;e=.004;g0=body(x+e,y,z,J)[0]-body(x-e,y,z,J)[0];g1=body(x,y+e,z,J)[0]-body(x,y-e,z,J)[0];g2=body(x,y,z+e,J)[0]-body(x,y,z-e,J)[0];q=1/math.sqrt(g0*g0+g1*g1+g2*g2+1e-12);g0*=q;g1*=q;g2*=q
            nx,ny,nz_=[M[0,c]*g0+M[1,c]*g1+M[2,c]*g2 for c in range(3)]
            ao=min(1.,max(.25,body(x+.09*g0,y+.09*g1,z+.09*g2,J)[0]/.09));df=max(0.,nx*key[0]+ny*key[1]+nz_*key[2]);fr=(1-max(0.,nz_))**2.2
            hx,hy,hz=key[0],key[1],key[2]+1;q=1/math.sqrt(hx*hx+hy*hy+hz*hz);sp=max(0.,(nx*hx+ny*hy+nz_*hz)*q)
            sh=1-.25*max(0.,math.sin(y*60))**8 if m==0 else 1.
            if m==0:a0,a1,a2,s_=.80,.80,.80,.10
            elif m==1:a0,a1,a2,s_=.03,.10,.16,1.3
            elif m==2:a0,a1,a2,s_=.30,.30,.32,.15
            elif m==3:a0,a1,a2,s_=.05,.28,.95,.1
            elif m==4:a0,a1,a2,s_=.62,.60,.58,.12
            else:a0,a1,a2,s_=.55,.35,.15,.3
            O[j,i,3]=1
            for c in range(3):
                v=(a0,a1,a2)[c]*(amb[c]*ao+kc[c]*df*(.4+.6*ao))*sh+rim[c]*fr*.9*ao+kc[c]*sp**(90 if m==1 else 18)*s_
                if m==1:v+=(.10,.45,.9)[c]*max(0.,g1*.6+.25)*.5*amb[c]*3
                O[j,i,c]=v
    return O
def joints(a0,a1,e0,e1,l0,l1,k0,k1,f0=0.,f1=0.,g0=0.,g1=0.):
    """arm raise / elbow bend / leg spread / knee bend, degrees; f forward swing of arms, g of legs"""
    J=np.zeros((12,3));r=math.radians
    for s,(a,e,f) in enumerate(((a0,e0,f0),(a1,e1,f1))):
        x=-1 if s==0 else 1;J[s*3]=(x*.20,.45,0);d=np.array([x*math.sin(r(a))*math.cos(r(f)),-math.cos(r(a)),math.sin(r(f))]);d/=np.linalg.norm(d);J[s*3+1]=J[s*3]+d*.27;b=a+e;d=np.array([x*math.sin(r(b))*math.cos(r(f)),-math.cos(r(b)),math.sin(r(f))+.2]);d/=np.linalg.norm(d);J[s*3+2]=J[s*3+1]+d*.25
    for s,(l,k,g) in enumerate(((l0,k0,g0),(l1,k1,g1))):
        x=-1 if s==0 else 1;J[6+s*3]=(x*.11,-.12,0);d=np.array([x*math.sin(r(l)),-math.cos(r(l))*math.cos(r(g)),math.sin(r(g))]);d/=np.linalg.norm(d);J[7+s*3]=J[6+s*3]+d*.36;g=g-k;d=np.array([x*math.sin(r(l))*.5,-math.cos(r(g)),math.sin(r(g))]);d/=np.linalg.norm(d);J[8+s*3]=J[7+s*3]+d*.36
    return J
def rotm(rx,ry,rz):
    rx,ry,rz=map(math.radians,(rx,ry,rz));X=np.array([[1,0,0],[0,math.cos(rx),-math.sin(rx)],[0,math.sin(rx),math.cos(rx)]]);Y=np.array([[math.cos(ry),0,math.sin(ry)],[0,1,0],[-math.sin(ry),0,math.cos(ry)]]);Z=np.array([[math.cos(rz),-math.sin(rz),0],[math.sin(rz),math.cos(rz),0],[0,0,1]]);return (Z@X@Y).T
def astro(im,x,y,size,J,rot,key=(-.45,.6,.66),kc=(1.,1.,1.),rim=(.2,.2,.2),amb=(.3,.3,.3),a=1.,lin=True):
    """size = body height in px"""
    n=int(size*1.55)
    if n<16:return
    s=min(n,760);q=man(s,rotm(*rot),J,np.array(key,float)/np.linalg.norm(key),np.array(kc,float),np.array(rim,float),np.array(amb,float))
    if s!=n:q=cv2.resize(q,(n,n),interpolation=cv2.INTER_LINEAR)
    put(im,q,x,y,1,a)
def flail(t,k=1.):
    s=lambda f,p:math.sin(t*f+p)*k
    return joints(95+22*s(5,0),100+22*s(5.3,2),30+18*s(6,1),25+18*s(5.6,3),22+6*s(3,0),24+6*s(3.4,1),35+22*s(4.5,0),30+22*s(4.1,2),18*s(4,1),18*s(4.4,0),14*s(4,0),14*s(4.2,2.5))
FG=joints(100,100,25,25,22,22,30,35)
def wall(t,lay,zs,cx=0,cy=0,rot=0.,far=None,fogd=9.,zc=-1.,gr=(.05,.20,.13),gc=1.,fov=78,rx=0.,ry=0.,bright=1.):
    c0,c1,em=LAY[lay];far=far or tuple(np.array(c1)*(.15 if em==0 else 1.3));return shaft(W,H,math.tan(math.radians(fov)/2)/(W/2),float(cx),float(cy),float(rot),float(zc),float(zs),N1,N2,N3,np.array(c0)*bright,np.array(c1)*bright,float(em),float(lay=='outer'),np.array(far,float),float(fogd),np.array(gr),float(gc),float(t),float(rx),float(ry))
def streaks(im,t,n,col,cx,cy,sp=1.,seed=1):
    r=np.random.RandomState(seed)
    for i in range(n):
        a=r.rand()*6.283;z=(r.rand()-t*sp*(.6+.8*r.rand()))%1;d0=70/(z+.05);d1=d0*(1+.10*sp);c=math.cos(a),math.sin(a);p0=(W/2+cx+c[0]*d0,H/2+cy+c[1]*d0);p1=(W/2+cx+c[0]*d1,H/2+cy+c[1]*d1)
        if max(abs(p0[0]-W/2),abs(p0[1]-H/2))<1500:
            l=im.copy() if 0 else im;cv2.line(l,tuple(int(q*8) for q in p0),tuple(int(q*8) for q in p1),[c_*(.5+.5*(1-z)) for c_ in col],1+int(3*(1-z)**2),cv2.LINE_AA,3)
def hud(im,name,m,t,t0=.05,col=WHITE,y=205):
    d,v=sim(m);big(im,name,t,t0,y,104,col);s=int(m*60);put(im,txt(f'{d:,.0f} km DEEP' if d<=6371 else f'{12742-d:,.0f} km TO GO',62,GOLD,6),W/2,y+104,1,ss(t,t0,t0+.15));put(im,txt(f'{s//60}:{s%60:02d} MIN    {v:.1f} km/s',48,CY,5),W/2,y+182,1,ss(t,t0,t0+.15))
GRS,GRN=(.07,.21,.20),(.045,.22,.10)
def above(t,zc,gr,rot=0,rx=0.,ry=0.,cy=0):return wall(t,'crust',zs=0,zc=zc,gr=gr,gc=1.25,rot=rot,far=(.004,.004,.006),fogd=1.9,bright=1.15,rx=rx,ry=ry,cy=cy)
SUNK=dict(key=(-.5,.55,.67),kc=(1.15,1.25,1.35),rim=(.25,.2,.15),amb=(.34,.30,.28))
def sh_hook(t,d):
    k=ss(t,.0,d+.1);z=lerp(3.3,.25,k**1.3);im=above(t,z,GRS,rot=.5*t,cy=-120) if z>.02 else wall(t,'crust',2*(t))
    im=tone(im,1.3);s=lerp(640,210,ss(t,0,d));astro(im,W/2,H/2-120,s,flail(t*1.5),(-62,40*t+10,35*math.sin(t*2)),**SUNK)
    big(im,'WHAT IF YOU FELL',t,-1,215,92);big(im,'THROUGH THE EARTH?',t,-1,325,98,GOLD);return im
def sh_dig(t,d):
    o=ss(t,.75,1.7);im,pr=cut(t,lerp(3.9,4.55,ss(t,.5,1.5)),lerp(-45,-27,ss(t,0,1.7))+4*t,lerp(50,9,ss(t,.3,1.6)),54*o,sy=lerp(-.1,-.15,o));a=pr(0);b=pr(12742);q=ss(t,1.35,2.5)
    if o>.5:tube(im,a,(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q))
    pin(im,a[0],a[1],'SPAIN',t,.1,dy=-130,z=70)
    if t>2.3:cv2.circle(im,(int(b[0]),int(b[1])),9,(.31,.78,1),-1,cv2.LINE_AA);big(im,'NEW ZEALAND',t,2.3,b[1]+62,66)
    if t>1.7:big(im,'12,742 km',t,1.75,(a[1]+b[1])/2,60,GOLD,x=b[0]+205)
    return im
WD=lambda i:[x for g,_,_ in CP for x in g if S[i]['a']-.02<=x[1]<=S[i]['b']]
def sh_jump(t,d):
    w=WD(2);a0=S[2]['a']-.1;tj=w[-2][1]-a0-.3;z=lerp(3.1,2.35,ss(t,0,d));im=tone(above(t,z,GRS,rot=.06*t+.4,cy=60),1.3);ex=1/(z*math.tan(math.radians(39))/(W/2));k=max(0,(t-tj)/.75)
    if k<=0:
        c=.5+.5*math.sin(t*7);x,y=W/2+ex*1.22,H/2+60;J=joints(28+6*c,30+6*c,20,20,10,10,18+10*c,18+10*c,10,10);astro(im,x-10,y-20,400,J,(-48,-60,14),**SUNK)
    else:
        k=min(k,1);x=lerp(W/2+ex*1.22,W/2,ss(k,0,.6));y=H/2+40-90*math.sin(min(1,k*1.6)*math.pi)*(k<.63);s=lerp(400,455,k/.3) if k<.3 else lerp(455,40,((k-.3)/.7)**.7);astro(im,x,y,s,flail(t*2),(-60,-60+260*k,20),a=1-ss(k,.85,1),**SUNK)
    n=[i for i,q in enumerate(w) if re.sub(r'\W','',q[0]).lower() in('heat','air','spin')]
    for j,i in enumerate(n[:3]):
        t0=w[i][1]-a0;s=('HEAT','AIR','SPIN')[j];x=W/2+(j-1)*320
        if t>t0:
            big(im,s,t,t0,250,88,x=x);l=fl(s,88)/2+14;q=ss(t,t0+.12,t0+.3)
            if q>0:
                for c,wd in(((.08,.05,.03),22),((.25,.3,1.),12)):cv2.line(im,(int(x-l),268),(int(x-l+2*l*q),int(268-36*q)),c,wd,cv2.LINE_AA)
    return im
GL=dict(crust=dict(key=(.0,.5,.85),kc=(.9,.9,.9),rim=(.1,.15,.2),amb=(.30,.28,.27)),mantle=dict(key=(.1,-.3,.9),kc=(.45,.65,1.0),rim=(.05,.35,1.2),amb=(.25,.28,.40)),outer=dict(key=(.1,-.3,.9),kc=(.55,.9,1.2),rim=(.1,.7,1.6),amb=(.32,.38,.5)),inner=dict(key=(.1,.3,.9),kc=(.65,.72,.8),rim=(.3,.6,.9),amb=(.34,.38,.42)))
def inside(t,lay,sp,fo=9,man_=True,size=430,y=-30,spin=70,sc=(.6,.8,1),n=60,far=None,bright=1.):
    cx,cy=40*math.sin(t*1.7),y+25*math.sin(t*2.3);im=wall(t,lay,sp*t+5,cx,cy,.25*math.sin(t*.8),fogd=fo,far=far,bright=bright);im=tone(im,1.25);streaks(im,t,n,sc,cx,cy,1.2)
    if man_:astro(im,W/2+cx*.4+22*math.sin(t*2.1),H/2+cy+24*math.sin(t*2.9),size,flail(t),(-58+12*math.sin(t*1.9),spin*t+20,24*math.sin(t*1.3)),**GL[lay])
    return im
def sh_crust(t,d):im=inside(t,'crust',13,7,far=(.012,.03,.10));hud(im,'THE CRUST',1.41*ss(t,0,d-.3)**.8,t);return im
def sh_mantle(t,d):
    m=lerp(1.41,12.7,ss(t,0,d)*.5+t/d*.5)
    if t<2.0:im=inside(t,'mantle',17,8,sc=(.2,.6,1))
    else:im=cutdot(t,m,d)
    hud(im,'THE MANTLE',m,t,.05);return im
def cutdot(t,m,d,zoom=5.0,sy=.0):
    im,pr=cut(t,zoom,-22+5*t,7,54,sy=sy);a,b=pr(0),pr(12742);tube(im,a,b);p=pr(sim(m)[0]);dot(im,*p,t)
    for q in range(1,9):
        g=pr(sim(max(0,m-.45*q))[0]);cv2.circle(im,(int(g[0]),int(g[1])),max(2,9-q),(1,.85,.35),-1,cv2.LINE_AA)
    return im
def sh_outer(t,d):
    im=inside(t,'outer',15,9,sc=(.5,.9,1),spin=90);hud(im,'OUTER CORE' if t<2.25 else 'LIQUID IRON',lerp(12.72,17.0,t/d),t if t<2.25 else t-2.25)
    if t<.3:im+=np.array([.3,.7,1],np.float32)*(1-t/.3)*.5
    return im
def sh_center(t,d):
    if t<2.05:
        m=lerp(17.0,19.08,ss(t,0,1.75));z=lerp(5.0,4.3,ss(t,0,2.05));im=cutdot(t,m,d,z,-.05);hud(im,'INNER CORE' if t<1.7 else 'THE CENTER',m,t,.05);return im
    im=inside(t,'inner',20,10,sc=(1,1,1),far=(1.,1.35,1.5),bright=.62);big(im,'5,400°C',t,2.1,225,150,GOLD);big(im,"LIKE THE SUN'S SURFACE",t,2.35,345,66);return im
def sh_zero(t,d):
    im=tone(wall(t,'inner',1.5*t+40,0,-110,.1*t,fogd=10,far=(1.,1.35,1.5),bright=.55),1.2);astro(im,W/2,H/2-110+10*math.sin(t*3),500,joints(80,85,35,30,20,20,45,40,20,15,25,20),(-10+8*t,-28+30*t,-12+10*t),**GL['inner']);big(im,'WEIGHT: 0',t,.05,250,128,GOLD)
    for i in range(8):
        a=i*math.pi/4+.39;k=ss(t,.1+.04*i,.35+.04*i);r0=355;r1=r0+90*k+10*math.sin(t*8);c,s=math.cos(a),math.sin(a);p0=(int(W/2+c*r0),int(H/2-110+s*r0));p1=(int(W/2+c*r1),int(H/2-110+s*r1))
        if k>0:
            for cl,wd in(((.08,.05,.03),22),((1,.85,.35),12)):cv2.arrowedLine(im,p0,p1,cl,wd,cv2.LINE_AA,0,.42)
    return im
def sh_fast(t,d):
    im=inside(t+3,'inner' if t<.9 else 'outer',46,12,sc=(1,1,1),n=150,size=380,spin=150,bright=.6 if t<.9 else 1.);big(im,'9.9 km EVERY SECOND',t,.05,230,100);
    if t>1.35:big(im,'LONDON TO PARIS IN 35 SECONDS',t,1.35,345,70,GOLD)
    return im
def sh_up(t,d):m=lerp(20.,37.6,ss(t,0,d)*.45+t/d*.55);im=cutdot(t,m,d,5.0);hud(im,'SLOWING DOWN',m,t);return im
def sh_nz(t,d):
    # rises out of the hole, hangs at the top, one beat of stillness
    k=ss(t,.1,1.5);z=2.6;im=tone(above(t,z,GRN,rot=-.05*t-.6,cy=40),1.3);s=lerp(40,560,k**1.6);astro(im,W/2+10*math.sin(t*2),H/2+40-60*k+8*math.sin(t*3),s,flail(t*(1.4-.9*k),1-.5*k),(-50+25*k,160+70*min(t,2.2),16*math.sin(t*1.4)),**SUNK)
    big(im,'NEW ZEALAND',t,.5,225,112);big(im,'38 MINUTES LATER',t,.8,330,70,GOLD)
    if t>2.6:big(im,'0 km/h',t,2.6,430,76,CY)
    return im
def sh_back(t,d):
    k=ss(t,.55,d+.25);z=lerp(2.6,.9,k);im=tone(above(t,z,GRN,rot=-.2-.25*t,cy=40-160*k),1.3);h=ss(t,0,.5);s=lerp(560,150,ss(t,.5,d)**.8);J=flail(t*2.2,1.3) if t>.6 else joints(150,150,10,10,16,16,20,20,20,20)
    astro(im,W/2+(90*math.sin(t*6)*(t<.6)),H/2-20-100*k,s,J,(-25-35*k,300+60*t+120*k,20*math.sin(t*3)),**SUNK);big(im,'GRAB THE EDGE!',t,.05,250,112,GOLD,t1=1.25)
    if t>1.3:big(im,'ROUND TRIP: 76 MINUTES',t,1.35,250,80)
    return im
st=lambda i:S[i]['a']-.1
SH=[(0,sh_hook)]+[(st(i+1),f) for i,f in enumerate((sh_dig,sh_jump,sh_crust,sh_mantle,sh_outer,sh_center,sh_zero,sh_fast,sh_up,sh_nz,sh_back))]+[(TOT,None)]
def frame(t):
    i=[j for j in range(len(SH)-1) if SH[j][0]<=t][-1];a,f=SH[i];b=SH[i+1][0];im=np.ascontiguousarray(f(t-a,b-a),np.float32)
    if t-a<.1 and i:im=im+.16*(1-(t-a)/.1)
    im=finish(im,t);caption(im,CP,t);return im
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[3:]] or [x for a,b in zip(SH,SH[1:]) for x in (a[0]+.3*(b[0]-a[0]),a[0]+.9*(b[0]-a[0]))];print([round(x,1) for x in ts]);stills(frame,ts,sys.argv[2])
    else:p,n=map(int,sys.argv[1].split('/'));encode(frame,TOT,f'out/fall_{p}.mp4',p,n)
