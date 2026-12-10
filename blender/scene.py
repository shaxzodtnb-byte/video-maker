import bpy, math, sys, random
random.seed(4)
argv = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
out = argv[0] if argv else '/tmp/sample.png'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.samples = 48
sc.cycles.use_denoising = True
sc.cycles.device = 'CPU'
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.filepath = out
sc.render.image_settings.file_format = 'PNG'

def mat(name, col, rough=0.5, sss=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1)
    b.inputs['Roughness'].default_value = rough
    try: b.inputs['Subsurface Weight'].default_value = sss
    except KeyError:
        try: b.inputs['Subsurface'].default_value = sss
        except KeyError: pass
    return m
def obj(o, m, smooth=True):
    o.data.materials.append(m)
    if smooth: bpy.ops.object.shade_smooth()
    return o
def sphere(loc, scale, m, seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg//2, location=loc, scale=scale)
    return obj(bpy.context.object, m)
def cube(loc, scale, m):
    bpy.ops.mesh.primitive_cube_add(location=loc, scale=scale)
    return obj(bpy.context.object, m, False)
def cyl(loc, r, d, m, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot)
    return obj(bpy.context.object, m)

skin = mat('skin',(0.95,0.68,0.55),0.55,0.25)
red = mat('red',(0.75,0.06,0.05),0.8)
white = mat('white',(0.95,0.95,0.95),0.2)
dark = mat('dark',(0.02,0.015,0.01),0.1)
blue = mat('blue',(0.12,0.28,0.6),0.7)
tan = mat('tan',(0.55,0.4,0.28),0.9)
fur = mat('fur',(0.95,0.55,0.2),1.0,0.1)
furl = mat('furl',(1.0,0.78,0.5),1.0,0.1)
stone = mat('stone',(0.62,0.5,0.42),0.9)
wall = mat('wall',(0.55,0.28,0.2),0.95)
hair = mat('hair',(0.25,0.14,0.07),0.8)

# world: warm sky
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value=(1.0,0.82,0.6,1); bg.inputs[1].default_value=0.9

# stairs (autumn)
for i in range(6):
    cube((0,-1.6+i*0.9, i*0.28-0.1),(3.2,0.45,0.14),stone)
cube((0,4.2,1.2),(5,0.3,3),wall)
for sx in (-3.3,3.3):
    cube((sx,1.0,0.9),(0.12,3.4,0.5),stone)

# leaves
leafcols=[(0.8,0.3,0.05),(0.9,0.55,0.08),(0.6,0.12,0.04),(0.85,0.7,0.1)]
for i in range(70):
    c=random.choice(leafcols); m=mat(f'l{i}',c,0.8)
    x=random.uniform(-3,3); yi=random.randint(0,5); y=-1.6+yi*0.9+random.uniform(-0.4,0.4)
    z=yi*0.28+0.06
    sphere((x,y,z),(0.13,0.1,0.015),m,12).rotation_euler=(random.uniform(-.3,.3),random.uniform(-.3,.3),random.uniform(0,6))

# toddler
tx,ty,tz = -0.5,0.8,0.5
sphere((tx,ty,tz+0.55),(0.38,0.34,0.4),blue)             # body
sphere((tx,ty,tz+1.25),(0.55,0.5,0.52),skin)             # head
for s in (-1,1):
    sphere((tx+s*0.2,ty-0.42,tz+1.3),(0.13,0.07,0.15),white)
    sphere((tx+s*0.2,ty-0.47,tz+1.3),(0.08,0.05,0.11),dark)
    sphere((tx+s*0.17,ty-0.5,tz+1.34),(0.025,0.02,0.03),white)
    sphere((tx+s*0.34,ty-0.38,tz+1.1),(0.1,0.04,0.07),mat(f'ch{s}',(1.0,0.5,0.45),0.6))
    sphere((tx+s*0.55,ty,tz+1.25),(0.08,0.1,0.14),skin)
    sphere((tx+s*0.5,ty-0.15,tz+0.6),(0.1,0.1,0.3),skin).rotation_euler=(0,s*0.5,0)
sphere((tx,ty-0.5,tz+1.17),(0.05,0.04,0.04),skin)
sphere((tx,ty-0.45,tz+1.03),(0.1,0.03,0.04),dark)
sphere((tx,ty+0.05,tz+1.55),(0.56,0.52,0.3),red)          # beanie
sphere((tx,ty,tz+1.82),(0.12,0.12,0.12),red)              # pom
for s in (-1,1): sphere((tx+s*0.16,ty,tz+0.18),(0.12,0.2,0.1),dark)

# pomeranian
dx,dy,dz = 1.3,0.2,0.4
sphere((dx,dy,dz+0.35),(0.5,0.55,0.42),fur,32)
sphere((dx-0.02,dy-0.2,dz+0.45),(0.52,0.45,0.4),furl,32)
sphere((dx,dy-0.55,dz+0.72),(0.36,0.34,0.32),fur,32)
sphere((dx,dy-0.8,dz+0.65),(0.14,0.12,0.1),furl,24)
sphere((dx,dy-0.92,dz+0.68),(0.05,0.04,0.04),dark,12)
for s in (-1,1):
    sphere((dx+s*0.13,dy-0.82,dz+0.82),(0.05,0.03,0.06),dark,12)
    cyl((dx+s*0.2,dy-0.5,dz+1.0),0.1,0.2,fur,(0,s*0.3,0))
sphere((dx,dy+0.55,dz+0.7),(0.3,0.25,0.3),furl,32)        # tail

# flower bucket
cyl((-2.4,-0.3,0.45),0.35,0.5,mat('buck',(0.3,0.3,0.32),0.3))
for i in range(9):
    a=i/9*6.28; fm=mat(f'f{i}',random.choice([(0.9,0.1,0.2),(1,0.4,0.5),(0.95,0.8,0.1)]),0.5)
    sphere((-2.4+math.cos(a)*0.2,-0.3+math.sin(a)*0.2,0.9+random.uniform(0,0.15)),(0.12,0.12,0.1),fm,16)

# light
bpy.ops.object.light_add(type='SUN',location=(4,-5,6)); L=bpy.context.object
L.data.energy=4.5; L.data.color=(1.0,0.78,0.5); L.rotation_euler=(math.radians(50),math.radians(10),math.radians(35)); L.data.angle=math.radians(8)
bpy.ops.object.light_add(type='AREA',location=(-3,-4,3)); F=bpy.context.object
F.data.energy=250; F.data.size=4; F.data.color=(0.7,0.8,1.0); F.rotation_euler=(math.radians(70),0,math.radians(-35))

# camera with shallow DoF
bpy.ops.object.camera_add(location=(0.4,-5.2,2.3)); C=bpy.context.object
sc.camera=C; C.data.lens=50; C.data.dof.use_dof=True; C.data.dof.focus_distance=6.0; C.data.dof.aperture_fstop=2.4
tgt=bpy.data.objects.new('t',None); sc.collection.objects.link(tgt); tgt.location=(0.3,0.6,1.3)
cn=C.constraints.new('TRACK_TO'); cn.target=tgt; cn.track_axis='TRACK_NEGATIVE_Z'; cn.up_axis='UP_Y'

bpy.ops.render.render(write_still=True)
