"""Blender test: a town built on the sleeping giant Seven. python town.py still t out.png [W H spp] | python town.py seg k n dir [W H spp]"""
import bpy,sys,math,random,os,time
from mathutils import Vector
import addon_utils;D=os.path.dirname(os.path.abspath(__file__));R=random.Random(7);DUR=5.5;FPS=24
bpy.ops.wm.read_factory_settings(use_empty=True);addon_utils.enable('cycles');addon_utils.enable('io_scene_gltf2')
S=bpy.context.scene;C=S.collection
def mat(n,c,rough=.55,em=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];c=tuple(((x/12.92) if x<=.04045 else ((x+.055)/1.055)**2.4) for x in[(c>>16&255)/255,(c>>8&255)/255,(c&255)/255])+(1,)
    b.inputs['Base Color'].default_value=c;b.inputs['Roughness'].default_value=rough
    if em:b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=em
    return m
def mesh(name,parts):
    """parts: (kind,x,y,z,sx,sy,sz,material,bevel)"""
    vs=[];fs=[];mi=[];ms=[]
    import bmesh
    out=bpy.data.meshes.new(name);bm=bmesh.new()
    for k,x,y,z,sx,sy,sz,m,bv in parts:
        if m not in ms:ms.append(m)
        b=bmesh.new()
        if k=='roof':
            v=[b.verts.new(p) for p in((-.5,-.5,-.5),(.5,-.5,-.5),(.5,.5,-.5),(-.5,.5,-.5),(0,-.5,.5),(0,.5,.5))]
            for f in((3,2,1,0),(0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5)):b.faces.new([v[i] for i in f])
        elif k=='cone':bmesh.ops.create_cone(b,cap_ends=True,segments=8,radius1=.5,radius2=.03,depth=1)
        else:bmesh.ops.create_cube(b,size=1)
        bmesh.ops.scale(b,vec=(sx,sy,sz),verts=b.verts)
        if bv:bmesh.ops.bevel(b,geom=b.edges[:],offset=bv,segments=2,affect='EDGES',profile=.5)
        bmesh.ops.translate(b,vec=(x,y,z),verts=b.verts)
        for f in b.faces:f.material_index=ms.index(m)
        t=bpy.data.meshes.new('t');b.to_mesh(t);bm.from_mesh(t);bpy.data.meshes.remove(t);b.free()
    bm.to_mesh(out);bm.free()
    for m in ms:out.materials.append(m)
    return out
def put(me,x,y,z,rz=0,s=1,par=None):
    o=bpy.data.objects.new(me.name,me);o.location=(x,y,z);o.rotation_euler=(0,0,rz);o.scale=(s,s,s) if not isinstance(s,tuple) else s;C.objects.link(o)
    if par:o.parent=par
    return o
def glb(f):
    a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'{D}/glb/{f}.glb');n=[o for o in bpy.data.objects if o not in a]
    r=[o for o in n if o.parent is None][0];P={o.name.split('.')[0]:o for o in n}
    for o in n:o.rotation_mode='XYZ'
    return r,P
town=bpy.data.objects.new('town',None);C.objects.link(town)
G,gp=glb('seven-7cs');K=40;G.scale=(K,)*3;G.rotation_euler=(-math.pi/2,0,0);G.parent=town
for k,z in(('la',.14),('ra',-.14)):gp[k].rotation_euler.y+=z
TOP=.5505*K
for o in G.children_recursive:
    if o.type=='MESH' and len(o.data.vertices)==4 and abs(o.location.y)>.5 and abs(o.location.y)<.6:o.location.y=-.551;print('seven plate',o.name)
# houses
W=mat('win',0xffe9a8,.3,1.6);DR=mat('door',0x7a4527);WH=mat('trim',0xfdf7ee);CH=mat('chim',0x9b5b4a)
HS=[]
for i,(c,r) in enumerate([(0xff8a65,0xb93a32),(0xffd166,0xd9702b),(0x8ad7c1,0x2a7f8e),(0xf6f0e4,0xd6453d),(0xb79cf0,0x5b3fa8),(0xff9fc0,0xb83a6d)]):
    for h in(4.2,6.4):
        a=mat(f'w{i}',c);b=mat(f'r{i}',r);p=[('c',0,0,h/2,5,5,h,a,.18),('roof',0,0,h+1.3,6,5.8,2.6,b,.12),('c',0,-2.55,1.1,1.2,.25,2.2,DR,.06),('c',1.5,1,h+2,.8,.8,2.4,CH,.08)]
        for zz in range(1,int(h/2.1)+1):
            for x in(-1.55,1.55):p+=[('c',x,-2.52,zz*2.1-.1+(.3 if zz==1 else 0),1.15,.2,1.15,WH,.05),('c',x,-2.6,zz*2.1-.1+(.3 if zz==1 else 0),.85,.2,.85,W,.03)]
            for y in(-1.3,1.3):
                for sx in(-1,1):p.append(('c',sx*2.52,y,zz*2.1,.2,1,1,W,.03))
        HS.append(mesh(f'house{i}{h}',p))
TR=mat('trunk',0x8a5a35);LF=[mat('l0',0x4fb84a),mat('l1',0x2f9e57),mat('l2',0x86cf4d)]
TREE=[mesh(f'tree{i}',[('c',0,0,.9,.6,.6,1.8,TR,.08),('c',0,0,2.6,2.4,2.4,2.1,m,.3),('c',.1,.1,4,1.6,1.6,1.3,m,.25)]) for i,m in enumerate(LF)]
PINE=[mesh(f'pine{i}',[('c',0,0,1.5,1.2,1.2,3,TR,.1),('cone',0,0,5,7,7,6,m,0),('cone',0,0,8.5,5.4,5.4,5,m,0),('cone',0,0,11.6,3.6,3.6,4,m,0)]) for i,m in enumerate([mat('p0',0x2c8a50),mat('p1',0x3da35a),mat('p2',0x237a5a)])]
LP=mesh('lamp',[('c',0,0,1.6,.18,.18,3.2,mat('iron',0x39415c),.03),('c',0,0,3.4,.6,.6,.6,mat('bulb',0xffd27a,.3,5),.1)])
SK=[mat('s0',0xf2b98a),mat('s1',0xc98755),mat('s2',0x8a5636)];PN=mat('pn',0x35466f);HR=[mat('h0',0x3a2318),mat('h1',0xe0a83c),mat('h2',0x8c3b1f)]
FOLK=[mesh(f'folk{i}',[('c',0,0,3,2,1.1,2.05,mat(f'sh{i}',c),.14),('c',-.5,0,1,.92,1,2,PN,.1),('c',.5,0,1,.92,1,2,PN,.1),('c',-1.48,0,3,.9,.9,2,mat(f'sh{i}',c),.12),('c',1.48,0,3,.9,.9,2,mat(f'sh{i}',c),.12),('c',0,0,4.85,1.6,1.5,1.5,SK[i%3],.18),('c',0,.08,5.55,1.75,1.65,.5,HR[i%3],.12),('c',-.35,-.76,4.95,.2,.05,.34,HR[0],0),('c',.35,-.76,4.95,.2,.05,.34,HR[0],0)]) for i,c in enumerate([0xe84a5f,0x2a9d8f,0xffc93c,0x6a4c93,0x4d96ff,0xf77f00])]
spots=[]
def block(x0,x1,y0,y1,z,step=9.2,skip=None):
    nx=int((x1-x0)//step);ny=int((y1-y0)//step);ox=(x1-x0-(nx-1)*step)/2 if nx>1 else (x1-x0)/2;oy=(y1-y0-(ny-1)*step)/2
    for i in range(nx):
        for j in range(ny):
            x=x0+ox+i*step;y=y0+oy+j*step
            if skip and skip(x,y):spots.append((x,y,z));continue
            if R.random()<.12:put(R.choice(TREE),x-1.5,y,z,R.random()*6,1.1,town);put(R.choice(TREE),x+1.8,y+1,z,R.random()*6,.9,town)
            else:put(R.choice(HS),x,y,z-.05,R.choice([0,0,0,math.pi/2,-math.pi/2,math.pi]),R.uniform(.92,1.08),town)
            if R.random()<.55:put(LP,x+step/2-.4,y-step/2+.4,z,0,1,town)
            for _ in range(2):put(R.choice(FOLK),x+R.choice([-1,1])*step/2+R.uniform(-.5,.5),y+R.uniform(-4,4),z,R.random()*6.28,.42,town)
block(-39,39,85,158,TOP,9.2,lambda x,y:abs(x)<27 and 96<y<148 or abs(x)<10 and y<101)
for s in(-1,1):block(s*20.8-18,s*20.8+18,22,78,.51*K,9)
for x,y,z in spots:
    for _ in range(2):put(R.choice(FOLK),x+R.uniform(-4,4),y+R.uniform(-4,4),z,R.random()*6.28,.42,town)
# meadow, pines, hills
bpy.ops.mesh.primitive_plane_add(size=5000,location=(0,0,-21));bpy.context.object.data.materials.append(mat('grass',0x7ccf5a,.9))
for i in range(620):
    a=R.random()*6.283;r=125+R.random()**1.3*620;x=math.cos(a)*r;y=110+math.sin(a)*r*1.25
    if y<-60 and abs(x)<60:continue
    put(R.choice(PINE),x,y,-21,R.random()*6,R.uniform(1.1,2.3))
HM=[mat('hill0',0x5cb85c,.9),mat('hill1',0x4aa37a,.9),mat('hill2',0x6fa8c9,.9)]
for i in range(34):
    a=.1+i/33*2.95;r=720+R.random()*420;h=R.uniform(110,300);o=put(mesh(f'hill{i}',[('c',0,0,0,1,1,1,HM[min(2,int((r-720)/140))],.12)]),math.cos(a)*r,110+math.sin(a)*r,-40,a,(R.uniform(150,260),R.uniform(150,260),h))
CL=mat('cloud',0xffffff,.9,.25)
for i in range(16):
    a=.25+R.random()*2.6;r=R.uniform(330,650);x,y,z=math.cos(a)*r,110+math.sin(a)*r,R.uniform(120,260)
    put(mesh(f'cl{i}',[('c',R.uniform(-30,30),R.uniform(-8,8),R.uniform(-6,9),R.uniform(26,46),R.uniform(20,30),R.uniform(12,22),CL,4) for _ in range(5)]),x,y,z)
# Tobi in the street
H,hp=glb('hero-shock');H.location=(0,93,TOP);H.scale=(.5,)*3;H.parent=town
B7,bp7=glb('seven-7a');bpy.data.objects.remove(B7,do_unlink=True) if False else None
B7.location=(2.1,93.6,TOP);B7.scale=(.4,)*3;B7.rotation_euler.z=-.25;B7.parent=town
# Zzz
Z=[]
for i in range(3):
    c=bpy.data.curves.new('z','FONT');c.body='Z';c.size=26+i*11;c.extrude=2.2;c.bevel_depth=.6;c.align_x='CENTER';c.materials.append(mat('zz',0xffffff,.4,.9));o=bpy.data.objects.new('z',c);C.objects.link(o);Z.append(o)
# light
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');rm=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs['Z'],rm.inputs[0]);nt.links.new(rm.outputs[0],bg.inputs[0]);e=rm.color_ramp.elements;e[0].position=0;e[0].color=(1,.72,.5,1);e[1].position=.55;e[1].color=(.09,.3,.85,1);q=e.new(.16);q.color=(.5,.74,1,1);bg.inputs[1].default_value=.95
l=bpy.data.lights.new('sun','SUN');l.energy=4.2;l.angle=.03;l.color=(1,.86,.68);o=bpy.data.objects.new('sun',l);C.objects.link(o);o.rotation_euler=(math.radians(48),0,math.radians(-52))
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);C.objects.link(cam);S.camera=cam;cd.clip_end=6000;cd.sensor_fit='VERTICAL'
S.view_settings.view_transform='AgX'
try:S.view_settings.look='AgX - Medium High Contrast'
except Exception:pass
S.view_settings.exposure=.25
def ease(u):u=max(0,min(1,u));return u*u*(3-2*u)
def pose(t):
    town.location.z=1.3*math.sin(t*1.5)
    u=ease((t-.35)/3.6);p0=Vector((-58,-92,172));p1=Vector((-.7,83.9,TOP+2.1));q0=Vector((0,124,14));q1=Vector((1.0,94,TOP+2.3))
    # high to street, on an arc: height falls faster at the end
    v=ease(u);p=p0.lerp(p1,v);p.z=p0.z+(p1.z-p0.z)*(1-(1-v)**1.25);p.x+=14*math.sin(v*math.pi)
    q=q0.lerp(q1,min(1,v*1.02));p.z+=town.location.z*v;q.z+=town.location.z*v
    cam.location=p;cam.rotation_euler=(q-p).to_track_quat('-Z','Y').to_euler();cd.angle=math.radians(50-6*v)
    for i,o in enumerate(Z):
        k=((t*.34+i/3)%1);o.location=(26+k*52,206,60+k*95);s=min(1,k*5)*min(1,(1-k)*5);o.scale=(s*(.6+k*.6),)*3;o.rotation_euler=(cam.rotation_euler.x,0,.2*math.sin(t*2+i))
    hop=abs(math.sin(t*5))*.0;H.rotation_euler.z=.12*math.sin(t*1.3)
    hp['hd'].rotation_euler.x=-.1+.12*math.sin(t*2);b=bp7['ra'] if 'ra' in bp7 else None
    if b:b.rotation_euler.x=2.6;b.rotation_euler.z=.35*math.sin(t*9)
a=sys.argv[1:];S.render.engine='CYCLES';cy=S.cycles;cy.use_denoising=True;cy.max_bounces=4;cy.diffuse_bounces=2;cy.glossy_bounces=1;cy.transparent_max_bounces=6;cy.caustics_reflective=cy.caustics_refractive=False;S.render.use_persistent_data=True;S.render.image_settings.file_format='JPEG' if a[0]=='seg' else 'PNG'
r=list(map(int,a[-3:])) if len(a)>=6 else[540,960,24];S.render.resolution_x,S.render.resolution_y,cy.samples=r;S.render.image_settings.quality=95 if a[0]=='seg' else 15
def shot(t,f):pose(t);S.render.filepath=f;z=time.time();bpy.ops.render.render(write_still=True);print('T',round(t,2),round(time.time()-z,1),flush=True)
if a[0]=='still':shot(float(a[1]),a[2])
else:
    k,n=int(a[1]),int(a[2]);os.makedirs(a[3],exist_ok=True)
    for i in range(k,int(DUR*FPS),n):
        f=f'{a[3]}/{i:04d}.jpg'
        if not os.path.exists(f):shot(i/FPS,f)
