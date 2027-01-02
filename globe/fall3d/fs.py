"""Falling through the Earth, Cycles. python fs.py SHOT out%04d.png f0 f1 [scale]   (30 fps)"""
import bpy,sys,os,math,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from human import *;import hb
from mathutils import Matrix,Euler,Vector
FPS=30
def ss(x,a=0.,b=1.):x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
def fbm(u,v,pu,pv,oct=5,seed=0):
    """value noise, periodic pu cells around, pv cells along"""
    r=np.random.RandomState(seed);o=np.zeros_like(u);a=1
    for i in range(oct):
        nu,nv=pu*2**i,pv*2**i;g=r.rand(nv,nu);x=u*nu;y=v*nv;xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);fx=x-xi;fy=y-yi;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy)
        G=lambda j,i_:g[j%nv,i_%nu];o+=a*((G(yi,xi)*(1-fx)+G(yi,xi+1)*fx)*(1-fy)+(G(yi+1,xi)*(1-fx)+G(yi+1,xi+1)*fx)*fy-.5);a*=.5
    return o
PER=36.
def tunnel(R=3.3,rep=5,rough=.55,seed=1,nu=220,nv=300):
    """rep periods of a displaced tube, periodic along z"""
    u,v=np.meshgrid(np.arange(nu)/nu,np.arange(nv*rep+1)/nv);n=fbm(u,v,6,10,5,seed);rd=np.abs(fbm(u,v,7,12,4,seed+9));lay=fbm(u*0,v,1,26,3,seed+5)
    r=R*(1+rough*(.34*n-.30*rd+.13+.14*lay));th=u*2*np.pi;V=np.stack([r*np.cos(th),r*np.sin(th),(v-rep/2)*PER],2).reshape(-1,3)
    i,j=np.meshgrid(np.arange(nu),np.arange(nv*rep));a=j*nu+i;b=j*nu+(i+1)%nu;F=np.stack([a,a+nu,b+nu,b],2).reshape(-1,4)
    return uvs(mesh('tube',V,F),np.stack([i,i,i+1,i+1],2)/nu,np.stack([j,j+1,j+1,j],2)/nv)
def mesh(n,V,F,smooth=True):
    me=bpy.data.meshes.new(n);k=F.shape[1];me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype('f4').ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.astype('i4').ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',(np.arange(len(F))*k).astype('i4'));me.update(calc_edges=True)
    me.polygons.foreach_set('use_smooth',np.full(len(F),smooth));o=bpy.data.objects.new(n,me);C.objects.link(o);return o
def uvs(o,a,b):
    l=o.data.uv_layers.new();l.data.foreach_set('uv',np.stack([a,b],-1).astype('f4').ravel());return o
class N:
    """tiny node helper"""
    def __init__(s,name):s.m=bpy.data.materials.new(name);s.m.use_nodes=True;s.t=s.m.node_tree;s.n=s.t.nodes;s.b=s.n['Principled BSDF'];s.out=s.n['Material Output']
    def a(s,ty,inp=None,**k):
        q=s.n.new('ShaderNode'+ty)
        for a,v in k.items():setattr(q,a,v)
        for a,v in(inp or {}).items():
            if hasattr(v,'is_output'):s.t.links.new(v,q.inputs[a])
            else:q.inputs[a].default_value=v
        return q
    def l(s,a,b):s.t.links.new(a,b)
    def math(s,op,a,b=0.,c=True):
        q=s.a('Math',{0:a,1:b},operation=op,use_clamp=c);return q.outputs[0]
    def ramp(s,f,st):
        q=s.a('ValToRGB',{0:f});e=q.color_ramp.elements
        while len(e)<len(st):e.new(.5)
        for x,(p,c) in zip(e,st):x.position=p;x.color=(*c,1)
        return q.outputs[0]
from scipy.spatial import cKDTree
TW,TH=1792,3072
def vor(u,v,nu,nv,seed):
    """periodic voronoi on the wall: distance to the nearest edge (in cells) and a random value per cell"""
    r=np.random.RandomState(seed);i,j=np.meshgrid(np.arange(nu),np.arange(nv));p=np.stack([(i+.1+.8*r.rand(nv,nu)).ravel(),(j+.1+.8*r.rand(nv,nu)).ravel()],1);val=r.rand(len(p))
    P=np.concatenate([p+[a*nu,b*nv] for a in(-1,0,1) for b in(-1,0,1)]);V=np.tile(val,9);q=np.stack([(u%1*nu).ravel(),(v%1*nv).ravel()],1);d,k=cKDTree(P).query(q,2,workers=-1)
    a,b=P[k[:,0]],P[k[:,1]];m=(a+b)/2;n=b-a;n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;e=np.abs(((q-m)*n).sum(1));return e.reshape(u.shape),V[k[:,0]].reshape(u.shape)
def rmp(f,st):return np.stack([np.interp(f,[p for p,_ in st],[c[k] for _,c in st]) for k in range(3)],-1)
def bake(kind):
    u,v=np.meshgrid((np.arange(TW)+.5)/TW,(np.arange(TH)+.5)/TH);F=lambda pu,pv,o,sd,a=u,b=v:fbm(a%1,b%1,pu,pv,o,sd)
    w1,w2=F(6,11,5,1),F(6,11,5,2);f1=F(24,44,7,3);f2=F(70,126,5,4);cl=lambda x:np.clip(x,0,1);sst=lambda x,a,b:(lambda q:q*q*(3-2*q))(cl((x-a)/(b-a)))
    if kind in('rock','crust'):
        b=.5+.62*F(1,22,5,5,u*0+.3,v+.045*w1+.012*f1)+.10*F(4,8,3,8);pal={'rock':[(.22,(.06,.035,.022)),(.38,(.20,.115,.06)),(.5,(.34,.22,.125)),(.62,(.13,.09,.06)),(.78,(.44,.33,.22))],'crust':[(.22,(.035,.032,.032)),(.4,(.12,.10,.095)),(.52,(.23,.185,.155)),(.64,(.08,.062,.055)),(.8,(.29,.245,.22))]}[kind]
        cr=.55*sst(.014-np.abs(F(12,22,7,11)+.02*f2),0,.014);c=rmp(b,pal)*(1+.9*f1+.7*f2)[...,None]*(1-.65*cr)[...,None];h=.5+.75*f1+.42*f2+.3*w2-.22*cr+.5*np.abs(F(14,26,6,21));return c,None,h
    if kind=='mantle':
        c=rmp(.5+.7*w2,[(.2,(.022,.013,.01)),(.5,(.075,.033,.02)),(.8,(.14,.065,.04))])*(1+.9*f1+.6*f2)[...,None]
        uu,vv=u+.035*w1+.012*f1,v+.020*w2+.007*F(24,44,6,7);e,_=vor(uu,vv,11,20,5);e2,_=vor(uu+.3,vv,34,62,6);g=.22+.78*sst(.5+F(5,9,3,9),.36,.62)
        h=np.maximum(cl(1-e/.13),.6*cl(1-e2/.15))*g;em=rmp(h,[(0,(0,0,0)),(.22,(.30,.014,0)),(.55,(1,.14,.008)),(1,(1,.52,.09))]);return c,em,.5+.5*f1+.3*f2+.25*w1-.5*h
    if kind=='liquid':
        a=F(9,7,6,12,u+.05*w1,v+.10*w2);b=F(20,14,6,13,u+.05*a,v+.14*a+.05*w1);h=.5+.75*a+.55*b;em=rmp(h,[(.18,(.10,.006,0)),(.38,(.80,.07,.003)),(.52,(1,.25,.018)),(.68,(1,.60,.13)),(.9,(1,.90,.5))]);return np.full((TH,TW,3),.08),em,h
    e,va=vor(u+.02*w1+.004*f1,v+.012*w2+.003*f1,14,25,15);h=.42*va+.55*cl(1-e/.07)+.45*f1+.28*w2+.10;em=rmp(h,[(.1,(.30,.045,.003)),(.40,(.95,.24,.018)),(.68,(1,.55,.10)),(1,(1.1,1.,.62))]);return np.full((TH,TW,3),.12),em,h
def im_(n,a):
    i=bpy.data.images.new(n,TW,TH,float_buffer=True,is_data=True);a=np.broadcast_to(a if a.ndim==3 else a[...,None],(TH,TW,3)).astype('f4');i.pixels.foreach_set(np.dstack([a,np.ones((TH,TW),'f4')]).ravel());i.pack() if 0 else None;return i
BK={}
def wall(kind,fog,fogd,glow=1.):
    """rock | crust | mantle | liquid | inner, baked once; fog = far colour (light at the end of the tunnel), fogd = e-folding metres"""
    c,em,h=bake(kind);w=N(kind);uv=w.a('TexCoord').outputs['UV'];tx=lambda n,a:w.a('TexImage',{'Vector':uv},image=im_(kind+n,a),extension='REPEAT').outputs['Color']
    w.l(tx('c',np.clip(c,0,1)),w.b.inputs['Base Color']);w.b.inputs['Roughness'].default_value=.8;w.l(w.a('Bump',{'Strength':.9,'Distance':.16,'Height':tx('h',h)}).outputs[0],w.b.inputs['Normal'])
    if em is not None:w.l(tx('e',em),w.b.inputs['Emission Color']);w.b.inputs['Emission Strength'].default_value=dict(mantle=1.6,liquid=1.15,inner=1.)[kind]*glow
    lp=w.a('LightPath');d=w.a('CameraData').outputs['View Distance'];fa=w.math('SUBTRACT',1,w.math('POWER',2.718,w.math('DIVIDE',w.math('MAXIMUM',w.math('SUBTRACT',d,4,False),0,False),-fogd,False),False));fa=w.math('MULTIPLY',w.math('POWER',fa,1.5),lp.outputs['Is Camera Ray'])
    fe=w.a('Emission',{'Color':(*fog[:3],1),'Strength':fog[3]});w.l(w.a('MixShader',{0:fa,1:w.b.outputs[0],2:fe.outputs[0]}).outputs[0],w.out.inputs['Surface']);w.m.cycles.emission_sampling='NONE';return w.m
def light(ty,loc,e,col,size=1.,tgt=None,rot=None):
    d=bpy.data.lights.new('l',ty);d.energy=e;d.color=col
    if ty=='AREA':d.size=size
    elif ty in('POINT','SPOT'):d.shadow_soft_size=size
    o=bpy.data.objects.new('l',d);o.location=loc;C.objects.link(o)
    if tgt is not None:aim(o,tgt)
    return o
def aim(o,t,roll=0.,up='Y'):
    q=(Vector(t)-o.location).to_track_quat('-Z',up);o.rotation_mode='QUATERNION';o.rotation_quaternion=q@Euler((0,0,roll)).to_quaternion()
# ---------------- character
H=Human();OBS=None;ROOT=bpy.data.objects.new('root',None);C.objects.link(ROOT)
def flail(t,k=1.,w=5.2):
    s=lambda f,p:math.sin(t*w*f+p)
    R={'upperarm01.L':rot(Z,32+22*k*s(1,0))@rot(Y,-18+24*k*s(.8,1)),'upperarm01.R':rot(Z,-34+24*k*s(1.1,2))@rot(Y,20+22*k*s(.9,.3)),
       'lowerarm01.L':rot(Z,26+24*k*s(1.2,1.4))@rot(Y,-22+18*k*s(1,2)),'lowerarm01.R':rot(Z,-24+24*k*s(1.3,.2))@rot(Y,24+18*k*s(1.1,1)),
       'wrist.L':rot(Z,14*s(1.6,.5)),'wrist.R':rot(Z,14*s(1.7,1.5)),
       'upperleg01.L':rot(X,-16+20*k*s(.9,.6))@rot(Z,9+5*k*s(.7,0)),'upperleg01.R':rot(X,-14+22*k*s(.95,3.4))@rot(Z,-9-5*k*s(.8,1)),
       'lowerleg01.L':rot(X,42+24*k*s(1.,2.2)),'lowerleg01.R':rot(X,46+24*k*s(1.05,5.)),'foot.L':rot(X,22),'foot.R':rot(X,24),
       'spine03':rot(X,-8+4*s(.6,0))@rot(Z,5*k*s(.7,1)),'neck02':rot(X,-14+4*s(.8,1))@rot(Y,7*k*s(.5,0)),'head':rot(X,-10)@rot(Y,6*k*s(.6,2))}
    return R
SCREAM={'mouth-open':1.,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-up':.9,'eyebrows-right-up':.9,'eyebrows-left-inner-up':.5,'eyebrows-right-inner-up':.5}
AWE={'mouth-open':.35,'eye-left-opened-up':.9,'eye-right-opened-up':.9,'eyebrows-left-up':.8,'eyebrows-right-up':.8}
CALM={'mouth-corner-puller':.7,'eyebrows-left-up':.3,'eyebrows-right-up':.3}
def person(R,ex,t,wind=1.):
    global OBS
    P=H.build(R,ex)
    if wind:
        out=[]
        for p in P:
            V=p[1]
            if p[0]=='hair':
                k=np.clip((V[:,1]-V[:,1].max()+1.1)/1.1,0,1)[:,None];V=V+k*wind*np.stack([.10*np.sin(t*23+V[:,0]*5),.16+.14*np.sin(t*19+V[:,2]*4+V[:,0]*3),-.10+.10*np.sin(t*27+V[:,0]*6)],1)
            if p[0]=='cloth':
                k=(np.clip(1-np.abs(V[:,1]-1.1)/1.5,0,1)*(np.abs(V[:,0])<2.2))[:,None]
                V=V+k*wind*np.stack([.05*np.sin(t*25+V[:,1]*7),0*V[:,0],.10*np.sign(V[:,2]-.1)*np.abs(np.sin(t*17+V[:,0]*4+V[:,1]*5))],1)
            out.append((p[0],V)+tuple(p[2:]))
        P=out
    if OBS is None:
        OBS=hb.make(P)
        for o in OBS:o.parent=ROOT
    else:hb.update(OBS,P)
def debris(n,seed,m,R0=.5,R1=2.9,s0=.015,s1=.11):
    """chunks spread through the tube, one mesh, periodic along z like the wall"""
    r=np.random.RandomState(seed);V=[];F=[];b=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float);f=np.array([[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]])
    for i in range(n):
        a=r.rand()*6.283;q=R0+(R1-R0)*r.rand()**.5;s=s0+(s1-s0)*r.rand()**4;M=np.linalg.qr(r.randn(3,3))[0];p=b*(.6+.8*r.rand(6,1))*s@M;z=r.rand()*PER
        for k in range(-2,2):F.append(f+len(V)*6);V.append(p+[q*math.cos(a),q*math.sin(a),z+k*PER])
    o=mesh('deb',np.concatenate(V),np.concatenate(F),False);o.data.materials.append(m);return o
def emis(c,k):
    w=N('e');w.l(w.a('Emission',{'Color':(*c,1),'Strength':k}).outputs[0],w.out.inputs['Surface']);w.m.cycles.emission_sampling='NONE';return w.m
def world(c,k=1.):
    W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;b=W.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=k;return W
CAMD=bpy.data.cameras.new('c');CAM=bpy.data.objects.new('c',CAMD);C.objects.link(CAM);S.camera=CAM;CAMD.sensor_fit='HORIZONTAL';CAMD.sensor_width=36
def shake(t,a=1.):return Vector((a*.035*math.sin(t*31)+a*.02*math.sin(t*53+1),a*.035*math.sin(t*37+2),a*.03*math.sin(t*29+1)))
