from fs import *
HOT=(1,.30,.05);RED=(1,.13,.02);DAY=(.72,.88,1);WH=(1,.80,.48)
def place(rx,ry,rz,loc=(0,0,0)):ROOT.rotation_euler=(rx,ry,rz);ROOT.location=loc
def base(kind,fog,fd,glow=1.,R=3.3,rough=.55,deb=None,nd=90,amb=(.02,.015,.012)):
    tb=tunnel(R,5,rough);tb.data.materials.append(wall(kind,fog,fd,glow));world(amb)
    o=[tb]
    for z in(-70,70):
        r=np.arange(24)/24*6.283;c=mesh('cap',np.stack([6*np.cos(r),6*np.sin(r),0*r+z],1),np.arange(24)[None]);c.data.materials.append(emis(fog[:3],fog[3]))
    if deb:o.append(debris(nd,3,deb))
    return o
def scroll(obs,v,t,z0=-28.):
    """walls and chunks move past; keyframed per frame so that motion blur follows the speed"""
    for i,o in enumerate(obs):
        k=1. if i==0 else .93
        f=S.frame_current;a=(z0+v*t*k);b=a+v*k/FPS;m=0
        o.animation_data_clear();o.location.z=a-m;o.keyframe_insert('location',index=2,frame=f);o.location.z=b-m;o.keyframe_insert('location',index=2,frame=f+1)
        try:
            for c in o.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
                for q in c.keyframe_points:q.interpolation='LINEAR'
        except Exception as e:print(e)
def camset(loc,tgt,lens,roll=0.,up='Y'):
    CAM.location=loc;CAMD.lens=lens;aim(CAM,tgt,roll,up)
rockm=None
def dm(col):
    w=N('chunk');w.b.inputs['Base Color'].default_value=(*col,1);w.b.inputs['Roughness'].default_value=.9;return w.m
D={}
def shot(f):D[f.__name__]=f;return f
# each shot: setup() -> update(t,u)   u=0..1 through the shot
@shot
def hook():
    o=base('crust',(*DAY,1.3),26,deb=dm((.12,.1,.09)));light('AREA',(0,0,9),900,DAY,3.5,(0,0,0));light('AREA',(.5,-1.2,-3.6),260,HOT,2.,(0,0,0));light('AREA',(-1.9,-.4,-1.2),60,(1,.75,.55),.8,(0,-.5,0))
    def up(t,u):
        scroll(o,11,t);person(flail(t,1.),SCREAM,t);place(math.radians(88+10*math.sin(t*2.1)),math.radians(9*math.sin(t*2.6+1)),math.radians(8*math.sin(t*1.7)),(.06*math.sin(t*3),.55+.05*math.sin(t*2.3),0))
        camset(Vector((.10,-.1,-2.35+.5*u))+shake(t),(.08,.12,0),25,.12*math.sin(t*1.3))
    return up
@shot
def fall1():
    o=base('rock',(*HOT,.9),30,deb=dm((.25,.17,.1)));light('AREA',(0,0,8),1500,DAY,3.5,(0,0,0));light('AREA',(0,0,-6),350,HOT,2.5,(0,0,0))
    def up(t,u):
        scroll(o,14,t);person(flail(t,.9),SCREAM,t);place(math.radians(78+9*math.sin(t*2)),math.radians(9*math.sin(t*2.4)),math.radians(14*math.sin(t*1.5)),(.05*math.sin(t*3),.35,0))
        camset(Vector((.4,-1.1,2.3-.3*u))+shake(t),(0,.05,-.5),33,math.pi+.1*math.sin(t*1.4))
    return up
@shot
def crust():
    o=base('crust',(*HOT,1.),26,deb=dm((.1,.09,.08)));light('AREA',(0,0,7),420,(.8,.85,1),3,(0,0,0));light('AREA',(.4,-.6,-3.2),330,HOT,1.8,(0,0,0));light('AREA',(-2.0,-1.9,.9),90,(1,.85,.7),.8,(0,0,0))
    def up(t,u):
        scroll(o,15,t);person(flail(t+1,1.),SCREAM,t);place(math.radians(64+10*math.sin(t*2.2)),math.radians(8*math.sin(t*2.)),math.radians(-28+10*u),(.05*math.sin(t*3),.35,0))
        camset(Vector((-.7+.4*u,-2.0,-1.1+.5*u))+shake(t),(0,0,-.02),30,-.1)
    return up
@shot
def mantle1():
    o=base('mantle',(*RED,.9),26,1.,deb=emis((1,.22,.02),2.5),nd=70);light('AREA',(.3,-.8,-3.4),300,HOT,2,(0,0,0));light('AREA',(-1.8,-.8,-1.3),75,(1,.6,.4),.8,(0,-.4,0));light('AREA',(0,1.,5),240,RED,2,(0,0,0))
    def up(t,u):
        scroll(o,17,t);person(flail(t+2,1.),SCREAM,t);place(math.radians(86+10*math.sin(t*2.)),math.radians(10*math.sin(t*2.3)),math.radians(20*math.sin(t*1.1)),(.05*math.sin(t*3),.5,0))
        camset(Vector((-.25,-.25,-2.25+.45*u))+shake(t),(0,.05,0),27,-.25+.35*u)
    return up
@shot
def mantle2():
    o=base('mantle',(1,.26,.04,1.2),26,1.15,deb=emis((1,.22,.02),2.5),nd=70);light('AREA',(0,0,-5),900,HOT,2.5,(0,0,0));light('AREA',(.6,-1.6,3),130,(1,.7,.55),1,(0,0,0))
    def up(t,u):
        scroll(o,19,t);person(flail(t+3,.9),SCREAM,t);place(math.radians(70+8*math.sin(t*2)),math.radians(9*math.sin(t*2.5)),math.radians(-16+20*u),(0,.35,-.3*u))
        camset(Vector((-.6+.3*u,-1.2,2.0))+shake(t),(0,.05,-.6),33,math.pi+.2-.2*u)
    return up
@shot
def core1():
    o=base('liquid',(1,.5,.1,1.3),26,1.,rough=.35,deb=emis((1,.5,.1),3),nd=80);light('AREA',(.2,-1.,-3.2),260,(1,.5,.15),2,(0,0,0));light('AREA',(-1.9,-1.5,.2),70,(1,.75,.5),.8,(0,0,0))
    def up(t,u):
        scroll(o,20,t);person(flail(t+4,1.),SCREAM,t);place(math.radians(72+10*math.sin(t*2)),math.radians(9*math.sin(t*2.1)),math.radians(30-22*u),(0,.3,0))
        camset(Vector((.9-.6*u,-1.75,-1.5+.4*u))+shake(t),(0,0,-.02),31,.18)
    return up
@shot
def core2():
    o=base('liquid',(1,.5,.1,1.3),26,1.,rough=.35,deb=emis((1,.5,.1),3),nd=80);light('AREA',(.4,-2.,-1.9),70,(1,.55,.2),1.2,(0,-.8,0));light('AREA',(-1.1,-1.9,-.9),30,(1,.85,.7),.5,(0,-.8,0))
    def up(t,u):
        scroll(o,21,t);person(flail(t+6,.8),SCREAM,t);place(math.radians(80+6*math.sin(t*2)),math.radians(8*math.sin(t*2.1)),math.radians(8*math.sin(t*1.3)),(0,.3,0))
        camset(Vector((.28,-.72,-1.45+.2*u))+shake(t,.7),(.02,-.42,0),32,-.1+.15*u)
    return up
@shot
def inner():
    o=base('inner',(1,.64,.24,1.25),28,1.,rough=.45,deb=emis((1,.8,.4),3),nd=60);light('AREA',(0,-1.,-3.),240,(1,.8,.5),2,(0,0,0));light('AREA',(1.9,-1.5,.2),60,(1,.9,.75),.8,(0,0,0))
    def up(t,u):
        scroll(o,22,t);person(flail(t+7,1.),AWE,t);place(math.radians(80+8*math.sin(t*2)),math.radians(8*math.sin(t*2.1)),math.radians(-20+30*u),(0,.4,0))
        camset(Vector((-.3,-.5,-2.5+.5*u))+shake(t),(0,0,0),27,.2-.3*u)
    return up
@shot
def float_():
    o=base('inner',(1,.62,.22,1.1),28,.85,R=4.4,rough=.5,deb=emis((1,.85,.5),2.5),nd=70);light('AREA',(-1.4,-3.,-1.),210,(1,.85,.6),2,(0,0,0));light('AREA',(2,1.6,2),160,(1,.7,.35),1.5,(0,0,0))
    def up(t,u):
        scroll(o,.7,t)
        s=math.sin;q={'upperarm01.L':rot(Z,10+5*s(t*1.4)),'upperarm01.R':rot(Z,-12-5*s(t*1.3)),'lowerarm01.L':rot(Y,-30)@rot(Z,18),'lowerarm01.R':rot(Y,30)@rot(Z,-18),'upperleg01.L':rot(X,-38+5*s(t*1.2)),'upperleg01.R':rot(X,-20+5*s(t*1.1)),'lowerleg01.L':rot(X,56),'lowerleg01.R':rot(X,38),'neck02':rot(X,-6),'foot.L':rot(X,20),'foot.R':rot(X,20)}
        person(q,CALM,t,.15);place(math.radians(20-22*u),math.radians(-16+22*u),math.radians(-18+26*u),(0,0,.1*u))
        camset((.45-.6*u,-2.3+.2*u,-2.3+.5*u),(0,0,.12),30,0)
    return up
@shot
def cant():
    o=base('liquid',(1,.6,.18,1.4),22,1.1,rough=.4,deb=emis((1,.55,.12),3),nd=130);light('AREA',(.3,-.8,-3.),260,(1,.5,.18),2,(0,0,0));light('AREA',(-1.7,-1.2,-1),70,(1,.8,.6),.8,(0,0,0))
    def up(t,u):
        scroll(o,35,t);person(flail(t*1.15+8,1.1,6.5),SCREAM,t,1.5);place(math.radians(84+10*math.sin(t*2.5)),math.radians(12*math.sin(t*2.9)),math.radians(-25+60*u),(0,.4,0))
        camset(Vector((.2,-.3,-2.5+.7*u))+shake(t,1.8),(0,0,0),25,.5*u-.2)
    return up
@shot
def up():
    o=base('rock',(*DAY,1.5),24,deb=dm((.25,.17,.1)),nd=50);light('AREA',(0,0,8),2600,DAY,3.5,(0,0,0));light('AREA',(-.6,-1.6,-3),170,(1,.75,.5),1.6,(0,0,0))
    def upd(t,u):
        v=26*(1-.6*u);scroll(o,-v,t,28);s=math.sin
        q=flail(t*.6+1,.5);q['upperarm01.L']=rot(Z,62+8*s(t*3));q['upperarm01.R']=rot(Z,-20+8*s(t*2.6));q['upperleg01.L']=rot(X,-30+10*s(t*3));q['upperleg01.R']=rot(X,-4)
        person(q,AWE,t,.7);place(math.radians(24+4*s(t*2)),math.radians(6*s(t*1.7)),math.radians(20-16*u),(0,.1,.5*u))
        camset(Vector((.35,-1.75,-2.5+.1*u))+shake(t,.6),(0,0,.55),26,.06*s(t))
    return upd
@shot
def fall2():
    o=base('rock',(*DAY,1.2),26,deb=dm((.25,.17,.1)));light('AREA',(0,0,8),1200,DAY,3.5,(0,0,0));light('AREA',(.5,-2.,-1.9),85,(1,.62,.35),1.2,(0,-.8,0));light('AREA',(-1.2,-1.8,-.6),35,(.8,.88,1),.5,(0,-.8,0))
    def up(t,u):
        scroll(o,16,t);person(flail(t+5,.8),SCREAM,t,1.2);place(math.radians(78+6*math.sin(t*2)),math.radians(8*math.sin(t*2.1)),math.radians(-8+6*math.sin(t*1.3)),(0,.3,0))
        camset(Vector((-.30,-.85,-1.55+.25*u))+shake(t,.7),(0,-.35,0),31,.12-.15*u)
    return up
@shot
def inner2():
    o=base('inner',(1,.64,.24,1.25),28,1.,rough=.45,deb=emis((1,.8,.4),3),nd=60);light('AREA',(.5,-2.,-1.9),75,(1,.7,.35),1.2,(0,-.8,0));light('AREA',(-1.1,-1.9,-.9),30,(1,.9,.75),.5,(0,-.8,0))
    def up(t,u):
        scroll(o,22,t);person(flail(t+9,.8),AWE,t);place(math.radians(80+6*math.sin(t*2)),math.radians(8*math.sin(t*2.1)),math.radians(10-14*u),(0,.3,0))
        camset(Vector((-.26,-.75,-1.5+.25*u))+shake(t,.7),(.0,-.40,0),31,-.12+.2*u)
    return up
@shot
def cant2():
    o=base('liquid',(1,.6,.18,1.4),22,1.1,rough=.4,deb=emis((1,.55,.12),3),nd=130);light('AREA',(0,0,-5),500,HOT,2.5,(0,0,0));light('AREA',(.6,-1.6,2.6),110,(1,.75,.55),1,(0,0,0))
    def up(t,u):
        scroll(o,34,t);person(flail(t*1.15+12,1.1,6.5),SCREAM,t,1.5);place(math.radians(66+9*math.sin(t*2.6)),math.radians(12*math.sin(t*2.4)),math.radians(18-26*u),(0,.35,0))
        camset(Vector((.55-.3*u,-1.25,2.0))+shake(t,1.6),(0,.05,-.6),32,math.pi-.25+.3*u)
    return up
def main():
    a=sys.argv;n=a[1];f0,f1=int(a[3]),int(a[4]);sc=float(a[5]) if len(a)>5 else 1.;NF=int(a[6]) if len(a)>6 else f1;spp=int(a[7]) if len(a)>7 else 40
    R=S.render;R.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=spp;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03;S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=2;S.cycles.diffuse_bounces=1;S.cycles.glossy_bounces=1;S.cycles.transparent_max_bounces=8;S.cycles.use_light_tree=True;S.cycles.sample_clamp_indirect=4
    R.use_motion_blur=True;R.motion_blur_shutter=.45;R.resolution_x=int(540*sc)*2;R.resolution_y=int(960*sc)*2;R.resolution_percentage=100;R.fps=FPS;R.use_persistent_data=True;R.image_settings.file_format='JPEG';R.image_settings.quality=96;S.view_settings.view_transform='Filmic';S.view_settings.look='High Contrast'
    u=D[n]();step=int(a[8]) if len(a)>8 else 1
    for f in range(f0,f1,step):
        S.frame_set(f);u(f/FPS,f/max(1,NF));S.frame_set(f);R.filepath=a[2]%f;bpy.ops.render.render(write_still=True)
