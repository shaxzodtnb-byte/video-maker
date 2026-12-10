import bpy, math, sys, random
random.seed(7)
argv = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
out = argv[0] if argv else '/tmp/sample.png'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.samples = 64; sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.filepath = out; sc.render.image_settings.file_format = 'PNG'
try: sc.view_settings.view_transform = 'AgX'
except Exception: sc.view_settings.view_transform = 'Filmic'
sc.view_settings.exposure = -0.3

def mat(name, col, rough=0.5, sss=0.0, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    for k in ('Subsurface Weight','Subsurface'):
        if k in b.inputs: b.inputs[k].default_value = sss; break
    if emit:
        for k in ('Emission Color','Emission'):
            if k in b.inputs: b.inputs[k].default_value = (*col,1); break
        if 'Emission Strength' in b.inputs: b.inputs['Emission Strength'].default_value = emit
    return m
def fin(o, m, smooth=True):
    o.data.materials.append(m)
    if smooth: bpy.ops.object.shade_smooth()
    return o
def sph(loc, sc_, m, seg=40, rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg//2, location=loc, scale=sc_, rotation=rot)
    return fin(bpy.context.object, m)
def box(loc, sc_, m, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, scale=sc_, rotation=rot)
    return fin(bpy.context.object, m, False)
def cyl(loc, r, d, m, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot)
    return fin(bpy.context.object, m)

skin=mat('skin',(0.80,0.52,0.38),0.5,0.2); hair=mat('hair',(0.06,0.035,0.02),0.8)
white=mat('white',(0.95,0.95,0.95),0.2); dark=mat('dark',(0.01,0.01,0.01),0.1)
shirt=mat('shirt',(0.18,0.32,0.30),0.8); pants=mat('pants',(0.12,0.13,0.2),0.8)
wood=mat('wood',(0.42,0.24,0.12),0.55); floor=mat('floor',(0.30,0.17,0.09),0.4)
wall=mat('wall',(0.55,0.30,0.20),0.9); cream=mat('cream',(0.9,0.8,0.62),0.7)
fur=mat('fur',(0.95,0.5,0.15),1.0,0.1); furl=mat('furl',(1.0,0.82,0.55),1.0,0.1)
lamp=mat('lamp',(1.0,0.75,0.4),0.3,emit=12); screen=mat('screen',(0.5,0.75,1.0),0.2,emit=3)
sky=mat('sky',(1.0,0.78,0.5),0.5,emit=6); metal=mat('metal',(0.6,0.6,0.62),0.3)

w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
bgn=w.node_tree.nodes['Background']; bgn.inputs[0].default_value=(0.4,0.25,0.15,1); bgn.inputs[1].default_value=0.3

# room
box((0,0,-0.05),(4,4,0.05),floor)
box((0,3,2),(4,0.1,2),wall)
box((-4,0,2),(0.1,4,2),wall); box((4,0,2),(0.1,4,2),wall)
box((0,2.9,2.1),(1.4,0.02,1.0),sky)                 # window glow
for x in (-1.4,0,1.4): box((x,2.85,2.1),(0.04,0.03,1.0),wood)
box((0,2.85,2.1),(1.4,0.03,0.04),wood); box((0,2.85,3.1),(1.45,0.04,0.05),wood); box((0,2.85,1.1),(1.45,0.05,0.05),wood)
box((-2.9,2.8,1.2),(0.6,0.12,1.2),wood)             # counter
box((-2.9,2.78,2.5),(0.6,0.03,0.3),cream)           # shelf sign
# pendant lamps
for x in (-1.5,0,1.5):
    cyl((x,0.5,3.6),0.01,1.2,dark); sph((x,0.5,2.95),(0.22,0.22,0.2),lamp,24)

# table + chair
box((0,0.9,0.78),(1.0,0.55,0.04),wood)
for sx in (-1,1):
    for sy in (-1,1): box((sx*0.9,0.9+sy*0.45,0.38),(0.04,0.04,0.38),wood)
box((0,1.9,0.5),(0.4,0.4,0.04),wood); box((0,2.3,1.0),(0.4,0.04,0.5),wood)
for sx in (-1,1):
    for sy in (-1,1): box((sx*0.35,1.9+sy*0.35,0.25),(0.03,0.03,0.25),wood)

# man seated behind table (faces camera at -y)
mx,my=0,1.75
sph((mx,my,1.25),(0.42,0.3,0.5),shirt)              # torso
sph((mx,my,1.95),(0.40,0.36,0.42),skin)             # head
for i in range(26):
    a=random.uniform(0,6.28); r=random.uniform(0.28,0.42); z=random.uniform(0,0.3)
    sph((mx+math.cos(a)*r*0.9,my+0.05+math.sin(a)*r*0.7,2.18+z*0.6),(0.12,0.12,0.12),hair,12)
for i in range(18):
    a=random.uniform(3.4,6.0); z=random.uniform(-0.05,0.18)
    sph((mx+math.cos(a)*0.28,my-0.2-abs(math.sin(a))*0.12,1.82-z),(0.1,0.09,0.09),hair,12)
for s in (-1,1):
    sph((mx+s*0.16,my-0.31,1.99),(0.09,0.05,0.11),white)
    sph((mx+s*0.16,my-0.35,1.99),(0.055,0.035,0.075),dark)
    sph((mx+s*0.15,my-0.375,2.02),(0.018,0.012,0.02),white,12)
    sph((mx+s*0.4,my,1.95),(0.05,0.07,0.1),skin,16)
    # arms to laptop
    sph((mx+s*0.38,my-0.3,1.05),(0.09,0.35,0.09),shirt,16,(0.25,0,0))
sph((mx,my-0.35,1.9),(0.05,0.04,0.04),skin,12)
# laptop
box((0,1.0,0.84),(0.38,0.26,0.015),metal)
box((0,1.22,1.05),(0.38,0.015,0.24),metal,(math.radians(-100)+math.pi/2,0,0))
box((0,1.205,1.05),(0.35,0.01,0.21),screen,(0,0,0))
# cup
cyl((0.7,0.8,0.86),0.07,0.1,cream)

# pomeranian on floor, right
dx,dy=1.4,-0.6
sph((dx,dy,0.42),(0.38,0.42,0.34),fur,32); sph((dx,dy+0.02,0.5),(0.42,0.38,0.36),furl,32)
sph((dx,dy-0.35,0.72),(0.27,0.26,0.25),fur,32); sph((dx,dy-0.55,0.66),(0.11,0.09,0.08),furl,24)
sph((dx,dy-0.64,0.68),(0.04,0.03,0.03),dark,12)
for s in (-1,1):
    sph((dx+s*0.1,dy-0.58,0.79),(0.04,0.025,0.05),dark,12)
    sph((dx+s*0.15,dy-0.3,0.95),(0.07,0.05,0.12),fur,16,(0,s*0.3,0))
    sph((dx+s*0.18,dy-0.05,0.13),(0.1,0.12,0.12),furl,16)
sph((dx,dy+0.4,0.62),(0.24,0.2,0.26),furl,32)

# lights
bpy.ops.object.light_add(type='AREA',location=(0,2.2,2.4)); K=bpy.context.object
K.data.energy=900; K.data.size=3; K.data.color=(1.0,0.75,0.5); K.rotation_euler=(math.radians(90),0,0)
for x in (-1.5,0,1.5):
    bpy.ops.object.light_add(type='POINT',location=(x,0.5,2.8)); P=bpy.context.object
    P.data.energy=120; P.data.color=(1.0,0.72,0.4); P.data.shadow_soft_size=0.2
bpy.ops.object.light_add(type='AREA',location=(0,-5,3)); F=bpy.context.object
F.data.energy=150; F.data.size=5; F.data.color=(0.8,0.85,1.0); F.rotation_euler=(math.radians(65),0,0)

bpy.ops.object.camera_add(location=(0.2,-4.6,1.9)); C=bpy.context.object
sc.camera=C; C.data.lens=42; C.data.dof.use_dof=True; C.data.dof.focus_distance=6.2; C.data.dof.aperture_fstop=3.2
t=bpy.data.objects.new('t',None); sc.collection.objects.link(t); t.location=(0.3,1.0,1.25)
cn=C.constraints.new('TRACK_TO'); cn.target=t; cn.track_axis='TRACK_NEGATIVE_Z'; cn.up_axis='UP_Y'
bpy.ops.render.render(write_still=True)
