# "The Last Coffee" - 50s vertical Pixar-style short. Original characters: Karim + Bobo.
import bpy, math, sys, random, os
random.seed(11)
argv = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
outdir = argv[0]; mode = argv[1]
if mode == 'preview':
    FRAMES = [30, 90, 190, 340, 520, 640, 850, 960, 1050, 1170]
else:
    a, b = int(argv[2]), int(argv[3]); FRAMES = list(range(a, b+1))
FPS = 24
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS; sc.frame_start = 0; sc.frame_end = 1199
sc.render.engine = 'CYCLES'; cy = sc.cycles
cy.device = 'CPU'; cy.samples = 40; cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.02
cy.use_denoising = True
try: cy.denoiser = 'OPENIMAGEDENOISE'
except Exception as e: print('DENOISER', e)
cy.max_bounces = 5; cy.diffuse_bounces = 3; cy.glossy_bounces = 2; cy.transparent_max_bounces = 4
cy.caustics_reflective = False; cy.caustics_refractive = False
cy.blur_glossy = 1.0
sc.render.use_persistent_data = True
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.image_settings.file_format = 'PNG'
try: sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass
sc.view_settings.exposure = 0.0

def mat(name, col, rough=0.5, sss=0.0, emit=0.0, spec=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bs = m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value = (*col, 1); bs.inputs['Roughness'].default_value = rough
    if 'Subsurface Weight' in bs.inputs: bs.inputs['Subsurface Weight'].default_value = sss
    if 'Subsurface Radius' in bs.inputs and sss: bs.inputs['Subsurface Radius'].default_value = (0.3, 0.12, 0.08)
    if spec is not None and 'Specular IOR Level' in bs.inputs: bs.inputs['Specular IOR Level'].default_value = spec
    if emit:
        bs.inputs['Emission Color'].default_value = (*col, 1); bs.inputs['Emission Strength'].default_value = emit
    return m
def fin(o, m, smooth=True, parent=None):
    if m: o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
    if parent: o.parent = parent; o.matrix_parent_inverse.identity()
    return o
def sph(loc, s, m, seg=40, rot=(0,0,0), parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg//2, location=loc, scale=s, rotation=rot)
    return fin(bpy.context.object, m, True, parent)
def box(loc, s, m, rot=(0,0,0), parent=None, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(location=loc, scale=s, rotation=rot); o = bpy.context.object
    if bevel:
        md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 3
        o.modifiers.new('w', 'WEIGHTED_NORMAL')
    return fin(o, m, bool(bevel), parent)
def cyl(loc, r, d, m, rot=(0,0,0), parent=None, v=48):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=d, location=loc, rotation=rot)
    return fin(bpy.context.object, m, True, parent)
def empty(name, loc, parent=None):
    e = bpy.data.objects.new(name, None); sc.collection.objects.link(e); e.location = loc
    if parent: e.parent = parent
    return e
def key(o, f, loc=None, rot=None, scl=None, interp=None):
    if loc is not None: o.location = loc; o.keyframe_insert('location', frame=f)
    if rot is not None: o.rotation_euler = rot; o.keyframe_insert('rotation_euler', frame=f)
    if scl is not None: o.scale = scl; o.keyframe_insert('scale', frame=f)
def set_interp(o, kind):
    if o.animation_data and o.animation_data.action:
        try:
            fcs = o.animation_data.action.fcurves
        except AttributeError:
            fcs = [fc for l in o.animation_data.action.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
        for fc in fcs:
            for kp in fc.keyframe_points: kp.interpolation = kind
R = math.radians

# ---------- materials ----------
skin = mat('skin', (0.78, 0.50, 0.36), 0.45, 0.25)
cheek = mat('cheek', (0.85, 0.42, 0.36), 0.5, 0.2)
hairm = mat('hair', (0.10, 0.055, 0.03), 0.65)
white = mat('white', (0.92, 0.92, 0.92), 0.15)
iris = mat('iris', (0.20, 0.11, 0.05), 0.1)
dark = mat('dark', (0.005, 0.005, 0.005), 0.05)
shirt = mat('shirt', (0.16, 0.34, 0.31), 0.85)
wood = mat('wood', (0.38, 0.21, 0.10), 0.45)
wood2 = mat('wood2', (0.26, 0.14, 0.07), 0.5)
floorm = mat('floor', (0.22, 0.12, 0.07), 0.35)
wallm = mat('wall', (0.62, 0.38, 0.27), 0.9)
wallb = mat('wallb', (0.20, 0.28, 0.27), 0.85)
cream = mat('cream', (0.93, 0.86, 0.74), 0.35)
coffee = mat('coffee', (0.12, 0.06, 0.03), 0.1)
fur = mat('fur', (0.92, 0.45, 0.12), 0.95, 0.15)
furl = mat('furl', (0.98, 0.78, 0.52), 0.95, 0.15)
nose = mat('nose', (0.02, 0.015, 0.015), 0.2)
tongue = mat('tongue', (0.85, 0.3, 0.35), 0.4)
lampm = mat('lamp', (1.0, 0.72, 0.42), 0.3, emit=4)
screenm = mat('screen', (0.55, 0.78, 1.0), 0.3, emit=1.6)
metal = mat('metal', (0.55, 0.56, 0.6), 0.28)
outside = mat('outside', (0.55, 0.62, 0.85), 0.5, emit=1.4)
snowm = mat('snow', (1, 1, 1), 0.5, emit=1.5)
plant = mat('plant', (0.15, 0.38, 0.14), 0.7)
pot = mat('pot', (0.7, 0.33, 0.2), 0.6)
textm = mat('textm', (0.03, 0.05, 0.12), 0.5)
greenm = mat('greenm', (0.1, 0.6, 0.25), 0.4, emit=1.0)

w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
bgn = w.node_tree.nodes['Background']; bgn.inputs[0].default_value = (0.25, 0.17, 0.12, 1); bgn.inputs[1].default_value = 0.25

# ---------- room ----------
box((0, 0, -0.05), (5, 6, 0.05), floorm)
# back wall with window hole x[-1.4,1.4] z[1.1,3.1]
for loc, s in [((-2.7, 3.05, 2), (1.3, 0.08, 2)), ((2.7, 3.05, 2), (1.3, 0.08, 2)),
               ((0, 3.05, 0.55), (1.4, 0.08, 0.55)), ((0, 3.05, 3.55), (1.4, 0.08, 0.45))]:
    box(loc, s, wallm)
box((0, 3.0, 0.45), (4, 0.06, 0.45), wallb)               # wainscot
box((-4.0, 0, 2), (0.08, 6, 2), wallm); box((4.0, 0, 2), (0.08, 6, 2), wallm)
box((0, 0, 4.02), (5, 6, 0.05), wood2)
box((0, 6.0, 2), (5, 0.05, 2), outside)                   # dusk sky outside
for x in (-0.7, 0.7): box((x, 2.98, 2.1), (0.03, 0.05, 1.0), wood, bevel=0.01)
box((0, 2.98, 2.1), (1.4, 0.05, 0.03), wood, bevel=0.01)
box((0, 2.95, 1.08), (1.55, 0.12, 0.05), wood, bevel=0.01)
# silhouette trees/buildings outside
for i in range(6):
    x = -2.4 + i * 0.95
    box((x, 5.5, 0.9 + random.uniform(0, 0.8)), (0.35, 0.3, 1.0 + random.uniform(0, 0.8)), mat(f'bld{i}', (0.18, 0.2, 0.32), 0.9))
# counter + shelf + cups + plants
box((-2.9, 2.5, 0.55), (0.9, 0.35, 0.55), wood2, bevel=0.02)
box((-2.9, 2.5, 1.12), (0.95, 0.38, 0.03), wood, bevel=0.01)
box((-2.9, 2.93, 2.2), (0.8, 0.12, 0.02), wood, bevel=0.005)
for i in range(5): cyl((-3.5 + i * 0.3, 2.9, 2.3), 0.07, 0.16, cream)
cyl((2.9, 2.6, 0.35), 0.25, 0.7, pot)
for i in range(9): sph((2.9 + random.uniform(-.25, .25), 2.6 + random.uniform(-.2, .2), 0.95 + random.uniform(0, .6)), (0.22, 0.22, 0.26), plant, 20)
box((3.94, 0.5, 2.2), (0.02, 0.6, 0.45), mat('poster', (0.85, 0.6, 0.25), 0.8))
# pendant lamps
for x in (-1.6, 0.0, 1.6):
    cyl((x, 0.9, 3.55), 0.008, 0.9, dark)
    cyl((x, 0.9, 3.08), 0.2, 0.12, wood2, v=32)
    sph((x, 0.9, 2.98), (0.12, 0.12, 0.1), lampm, 24)

# ---------- table, chair, stool ----------
box((0, 0.9, 0.80), (1.0, 0.55, 0.035), wood, bevel=0.015)
for sx in (-1, 1):
    for sy in (-1, 1): cyl((sx * 0.88, 0.9 + sy * 0.44, 0.39), 0.035, 0.78, wood2, v=16)
box((0, 1.9, 0.5), (0.42, 0.38, 0.035), wood, bevel=0.01); box((0, 2.28, 1.0), (0.42, 0.035, 0.45), wood, bevel=0.01)
for sx in (-1, 1):
    for sy in (-1, 1): cyl((sx * 0.36, 1.9 + sy * 0.32, 0.25), 0.025, 0.5, wood2, v=12)
cyl((1.45, 1.2, 0.78), 0.34, 0.06, wood, v=48)
for i in range(3):
    a = i * 2.094; cyl((1.45 + math.cos(a) * 0.22, 1.2 + math.sin(a) * 0.22, 0.38), 0.025, 0.76, wood2, v=12)

# ---------- laptop + timer text ----------
box((0, 1.0, 0.85), (0.36, 0.25, 0.012), metal, bevel=0.006)
box((0, 1.02, 0.865), (0.3, 0.12, 0.002), mat('keys', (0.15, 0.15, 0.17), 0.5))
lid = box((0, 0.755, 1.07), (0.36, 0.012, 0.22), metal, rot=(R(-8), 0, 0), bevel=0.006)
scr = box((0, 0.77, 1.07), (0.33, 0.002, 0.195), screenm, rot=(R(-8), 0, 0))
def mktext(body, size, loc, m):
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = body; cu.size = size; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    cu.extrude = 0.001
    o = bpy.data.objects.new('t', cu); sc.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (R(90 + 8), 0, R(180)); o.data.materials.append(m); return o
timer = mktext('00:59', 0.13, (0, 0.776, 1.06), textm)
label = mktext('DEADLINE', 0.045, (0, 0.778, 1.19), textm)
sendbtn = mktext('[ SEND ]', 0.05, (0, 0.78, 0.93), greenm)

# ---------- Karim ----------
K = empty('K', (0, 1.78, 0))
sph((0, 1.8, 1.22), (0.42, 0.32, 0.48), shirt, parent=K)
sph((0, 1.8, 1.62), (0.2, 0.18, 0.12), skin, parent=K)          # neck
H = empty('Khead', (0, 1.78, 1.72), K)                         # pivot at neck
def hp(x, y, z): return (x, y - 1.78, z - 1.72)
sph(hp(0, 1.78, 1.98), (0.40, 0.36, 0.42), skin, parent=H)
for i in range(34):
    a = random.uniform(0, 2 * math.pi); r = random.uniform(0.25, 0.40); z = random.uniform(0, 0.28)
    sph(hp(math.cos(a) * r * 0.95, 1.83 + math.sin(a) * r * 0.75, 2.2 + z * 0.55), (0.12, 0.12, 0.115), hairm, 16, parent=H)
for i in range(22):  # beard around jaw, leave mouth area free
    a = random.uniform(R(200), R(340)); z = random.uniform(0, 0.12)
    rr = 0.33
    sph(hp(math.cos(a) * rr, 1.78 + math.sin(a) * rr * 0.9, 1.74 + z - abs(math.cos(a)) * 0.0), (0.09, 0.08, 0.085), hairm, 14, parent=H)
EYES = []
for s in (-1, 1):
    e = empty(f'eye{s}', hp(s * 0.15, 1.45, 2.02), H)
    sph((0, 0, 0), (0.085, 0.05, 0.1), white, parent=e)
    sph((0, -0.035, -0.005), (0.055, 0.03, 0.068), iris, parent=e)
    sph((0, -0.05, -0.005), (0.03, 0.02, 0.038), dark, parent=e)
    sph((s * -0.012, -0.062, 0.025), (0.014, 0.01, 0.016), white, 12, parent=e)
    EYES.append(e)
    box(hp(s * 0.15, 1.44, 2.14), (0.07, 0.015, 0.015), hairm, rot=(0, s * R(-8), 0), parent=H)   # brows
    sph(hp(s * 0.28, 1.5, 1.9), (0.06, 0.03, 0.04), cheek, 16, parent=H)
    sph(hp(s * 0.40, 1.78, 1.98), (0.05, 0.07, 0.09), skin, 16, parent=H)
sph(hp(0, 1.42, 1.93), (0.055, 0.05, 0.05), skin, 20, parent=H)
mouth = sph(hp(0, 1.45, 1.82), (0.06, 0.02, 0.018), dark, 20, parent=H)
# arms: shoulder empty -> damped track to hand target; segment scaled to reach
L = 0.6
ARM = {}
for side, s in (('R', -1), ('Lf', 1)):
    sh = empty(f'sh{side}', (s * 0.36, 1.78, 1.42))
    tg = empty(f'tg{side}', (s * 0.16, 1.1, 0.9))
    c = sh.constraints.new('DAMPED_TRACK'); c.target = tg; c.track_axis = 'TRACK_NEGATIVE_Y'
    seg = sph((0, -L / 2, 0), (0.085, L / 2 + 0.03, 0.085), shirt, 24, parent=sh)
    sph((0, 0, 0), (0.05, 0.06, 0.04), skin, 20, parent=tg)
    ARM[side] = (sh, tg)

def arm_key(side, f, pos):
    sh, tg = ARM[side]
    key(tg, f, loc=pos)
    d = math.dist(sh.location, pos)
    key(sh, f, scl=(1, d / L, 1))

# ---------- Bobo (pomeranian) ----------
B = empty('Bobo', (1.45, 1.2, 0.81)); B.scale = (0.62, 0.62, 0.62)
sph((0, 0, 0.36), (0.38, 0.44, 0.33), fur, 32, parent=B)
sph((0, -0.12, 0.42), (0.42, 0.36, 0.36), furl, 32, parent=B)
for i in range(14):
    a = random.uniform(0, 6.28)
    sph((math.cos(a) * 0.3, -0.1 + math.sin(a) * 0.3, 0.5 + random.uniform(-.1, .12)), (0.17, 0.17, 0.17), random.choice([fur, furl]), 16, parent=B)
for sx in (-1, 1):
    for sy in (-1, 1): sph((sx * 0.2, sy * 0.25, 0.08), (0.09, 0.11, 0.09), furl, 16, parent=B)
BH = empty('Bhead', (0, -0.32, 0.62), B)
sph((0, -0.05, 0.08), (0.27, 0.25, 0.24), fur, 32, parent=BH)
sph((0, -0.26, 0.02), (0.1, 0.09, 0.075), furl, 24, parent=BH)
sph((0, -0.35, 0.04), (0.035, 0.025, 0.03), nose, 16, parent=BH)
tg_ = sph((0, -0.3, -0.04), (0.03, 0.02, 0.012), tongue, 12, parent=BH)
EARS = []
for s in (-1, 1):
    sph((s * 0.1, -0.27, 0.14), (0.04, 0.025, 0.045), dark, 16, parent=BH)
    sph((s * 0.09, -0.295, 0.16), (0.012, 0.008, 0.013), white, 10, parent=BH)
    ep = empty(f'ear{s}', (s * 0.13, -0.05, 0.27), BH)
    sph((0, 0, 0.06), (0.06, 0.035, 0.09), fur, 16, rot=(0, s * R(-15), 0), parent=ep)
    EARS.append(ep)
BT = empty('Btail', (0, 0.4, 0.5), B)
sph((0, 0.05, 0.15), (0.2, 0.17, 0.22), furl, 24, parent=BT)
sph((0, 0.02, 0.28), (0.15, 0.13, 0.13), fur, 20, parent=BT)

# ---------- coffee cup ----------
CUP = empty('cup', (0.6, 0.5, 0.835))
cyl((0, 0, 0.05), 0.055, 0.1, cream, parent=CUP)
cyl((0, 0, 0.098), 0.048, 0.004, coffee, parent=CUP)
bpy.ops.mesh.primitive_torus_add(location=(0.065, 0, 0.05), rotation=(R(90), 0, 0), major_radius=0.028, minor_radius=0.009)
fin(bpy.context.object, cream, True, CUP)
cyl((0, 0, 0.003), 0.08, 0.006, cream, parent=CUP)   # saucer stays on cup

# ---------- snow ----------
SNOW = []
for i in range(160):
    x = random.uniform(-1.35, 1.35); y = random.uniform(3.25, 5.2)
    o = sph((x, y, 4.6), (0.018, 0.018, 0.018), snowm, 8)
    st = random.randint(1080, 1170); dur = random.randint(60, 110)
    key(o, 0, loc=(x, y, 4.6)); key(o, st, loc=(x, y, 3.35)); key(o, st + dur, loc=(x + random.uniform(-.2, .2), y, 0.95))
    set_interp(o, 'LINEAR')

# ================= ANIMATION =================
def F(t): return int(round(t * FPS))
# typing with jitter
TYPE = [(0, 600), (700, 768), (950, 966)]
def typing(side, a, b, base):
    f = a; i = 0
    while f <= b:
        dz = 0.035 if i % 2 == 0 else 0.0
        dx = random.uniform(-0.05, 0.05)
        arm_key(side, f, (base[0] + dx, base[1] + random.uniform(-0.02, 0.02), base[2] + dz))
        f += random.choice([3, 4, 5]); i += 1
RB = (-0.13, 1.05, 0.9); LB = (0.13, 1.05, 0.9)
for a, b in TYPE: typing('R', a, b, RB)
typing('Lf', 0, 596, LB)
# left hand: catch
arm_key('Lf', 612, (0.2, 1.0, 1.05))
arm_key('Lf', 636, (0.22, 0.9, 1.2))
arm_key('Lf', 640, (0.2, 0.88, 1.22))
arm_key('Lf', 700, (0.21, 0.89, 1.21))
arm_key('Lf', 740, (0.5, 1.15, 0.96))
arm_key('Lf', 760, (0.5, 1.15, 0.96))
arm_key('Lf', 790, LB)
typing('Lf', 792, 768 + 0, LB) if False else None
arm_key('Lf', 940, LB)
# send press with left finger
arm_key('Lf', 955, (0.0, 0.96, 0.95)); arm_key('Lf', 962, (0.0, 0.96, 0.88)); arm_key('Lf', 968, (0.05, 1.0, 0.94))
# pet Bobo (Bobo will be at ~(0.85,0.8))
arm_key('Lf', 1010, (0.35, 1.05, 1.0))
arm_key('Lf', 1040, (0.78, 0.78, 1.33))
for i, f in enumerate(range(1046, 1100, 8)):
    arm_key('Lf', f, (0.78 + (0.05 if i % 2 else -0.05), 0.78, 1.33 + (0.02 if i % 2 else 0)))
arm_key('Lf', 1150, (0.74, 0.8, 1.3))
arm_key('R', 790, RB); arm_key('R', 940, RB); arm_key('R', 1000, RB); arm_key('R', 1199, (-0.1, 1.12, 0.9))

# head
key(H, 0, rot=(R(6), 0, 0)); key(H, 600, rot=(R(6), 0, 0)); key(H, 640, rot=(R(6), 0, 0))
key(H, 700, rot=(R(4), 0, 0)); key(H, 780, rot=(R(4), 0, 0))
key(H, 806, rot=(R(-2), 0, R(48))); key(H, 930, rot=(R(-2), R(-6), R(48)))
key(H, 948, rot=(R(8), 0, 0)); key(H, 975, rot=(R(5), 0, R(8)))
key(H, 1005, rot=(R(0), 0, R(42))); key(H, 1199, rot=(R(0), R(-5), R(40)))
# body breathing/lean
for f in range(0, 1200, 48): key(K, f, scl=(1, 1, 1.0 + (0.01 if (f // 48) % 2 else 0)))
# eyes: wide at 70, blinks
def eyes(f, sz):
    for e in EYES: key(e, f, scl=(1, 1, sz))
eyes(0, 1.0); eyes(68, 1.0); eyes(76, 1.35); eyes(110, 1.35); eyes(130, 1.0)
for bf in (240, 470, 905, 1120):
    eyes(bf - 2, 1.0); eyes(bf, 0.1); eyes(bf + 3, 1.0)
eyes(640, 1.0); eyes(645, 1.25); eyes(690, 1.25); eyes(700, 1.0)
eyes(855, 1.0); eyes(864, 0.45); eyes(930, 0.45); eyes(940, 1.0)
eyes(1040, 1.0); eyes(1048, 0.5); eyes(1110, 0.5)
# mouth: O at hook, smile later
key(mouth, 0, scl=(0.06, 0.02, 0.018)); key(mouth, 70, scl=(0.06, 0.02, 0.018)); key(mouth, 78, scl=(0.045, 0.02, 0.04))
key(mouth, 120, scl=(0.045, 0.02, 0.04)); key(mouth, 130, scl=(0.05, 0.02, 0.016))
key(mouth, 850, scl=(0.05, 0.02, 0.016)); key(mouth, 864, scl=(0.11, 0.02, 0.035))
key(mouth, 930, scl=(0.11, 0.02, 0.035)); key(mouth, 945, scl=(0.07, 0.02, 0.02))
key(mouth, 1040, scl=(0.07, 0.02, 0.02)); key(mouth, 1050, scl=(0.1, 0.02, 0.03))

# Bobo: lying on stool, ear twitch, crawl to table, turn, tail flick
P0 = (1.45, 1.2, 0.81); P1 = (0.88, 0.85, 0.835)
key(B, 0, loc=P0, rot=(0, 0, R(-90))); key(B, 264, loc=P0, rot=(0, 0, R(-90)))
steps = 10
for i in range(steps + 1):
    t = i / steps; f = 264 + int(t * 140)
    x = P0[0] + (P1[0] - P0[0]) * t; y = P0[1] + (P1[1] - P0[1]) * t; z = P0[2] + (P1[2] - P0[2]) * t + (0.03 if i % 2 else 0)
    key(B, f, loc=(x, y, z), rot=(0, 0, R(-90 - 25 * t)))
key(B, 432, loc=P1, rot=(0, 0, R(-115)))
key(B, 470, loc=(0.9, 0.82, 0.835), rot=(0, 0, R(-232)))
key(B, 900, loc=(0.9, 0.82, 0.835), rot=(0, 0, R(-232)))
key(B, 990, loc=(0.85, 0.8, 0.835), rot=(0, 0, R(-205)))  # turns toward Karim for petting
key(B, 1199, loc=(0.85, 0.8, 0.835), rot=(0, 0, R(-205)))
# Bobo head
key(BH, 0, rot=(R(15), 0, 0)); key(BH, 160, rot=(R(15), 0, 0)); key(BH, 176, rot=(R(-5), 0, R(10)))
key(BH, 260, rot=(R(-5), 0, R(10))); key(BH, 300, rot=(0, 0, 0))
key(BH, 400, rot=(R(10), 0, R(-20))); key(BH, 430, rot=(R(10), 0, R(-20)))
key(BH, 800, rot=(0, 0, 0)); key(BH, 812, rot=(R(-8), 0, R(-25)))   # looks back at Karim
key(BH, 830, rot=(R(28), R(18), R(-20))); key(BH, 930, rot=(R(28), R(18), R(-20)))  # guilty bow + tilt
key(BH, 1050, rot=(R(-15), R(-8), 0)); key(BH, 1199, rot=(R(-12), R(6), 0))
# ears: twitch at 170-200, droop at 830
for e, s in zip(EARS, (-1, 1)):
    key(e, 0, rot=(0, 0, 0)); key(e, 170, rot=(0, 0, 0)); key(e, 175, rot=(R(-20), s * R(10), 0)); key(e, 182, rot=(0, 0, 0))
    key(e, 192, rot=(R(-20), s * R(10), 0)); key(e, 199, rot=(0, 0, 0))
    key(e, 820, rot=(0, 0, 0)); key(e, 838, rot=(R(55), s * R(-35), 0)); key(e, 1040, rot=(R(55), s * R(-35), 0)); key(e, 1056, rot=(0, 0, 0))
# tail: idle sway, big flick at 488-505, wag at end
key(BT, 0, rot=(0, 0, 0))
for f in range(40, 470, 40): key(BT, f, rot=(0, 0, R(12 if (f // 40) % 2 else -12)))
key(BT, 486, rot=(0, 0, R(-35))); key(BT, 500, rot=(R(-20), 0, R(55))); key(BT, 520, rot=(0, 0, R(10)))
for i, f in enumerate(range(1050, 1200, 6)): key(BT, f, rot=(0, 0, R(30 if i % 2 else -30)))
# tongue out when happy
key(tg_, 0, scl=(0.03, 0.02, 0.012)); key(tg_, 1050, scl=(0.03, 0.02, 0.012)); key(tg_, 1060, scl=(0.04, 0.05, 0.015))

# cup flight (slow motion) and catch
key(CUP, 0, loc=(0.6, 0.5, 0.835), rot=(0, 0, 0)); key(CUP, 500, loc=(0.6, 0.5, 0.835), rot=(0, 0, 0))
key(CUP, 560, loc=(0.45, 0.62, 1.52), rot=(R(40), R(-25), R(30)))
key(CUP, 610, loc=(0.3, 0.8, 1.45), rot=(R(80), R(-40), R(60)))
key(CUP, 640, loc=(0.2, 0.88, 1.17), rot=(R(15), 0, R(20)))
key(CUP, 700, loc=(0.21, 0.89, 1.16), rot=(R(15), 0, R(20)))
key(CUP, 740, loc=(0.5, 1.15, 0.84), rot=(0, 0, R(20))); key(CUP, 1199, loc=(0.5, 1.15, 0.84), rot=(0, 0, R(20)))

# ---------- lights ----------
def area(loc, rot, e, size, col):
    bpy.ops.object.light_add(type='AREA', location=loc); o = bpy.context.object
    o.data.energy = e; o.data.size = size; o.data.color = col; o.rotation_euler = rot; return o
area((0.3, -2.2, 3.2), (R(55), 0, R(8)), 420, 3.0, (1.0, 0.86, 0.72))      # key front soft
area((2.6, 1.0, 2.6), (R(60), 0, R(70)), 160, 2.0, (1.0, 0.7, 0.45))       # warm side
area((0, 2.6, 2.2), (R(-90), 0, 0), 90, 2.4, (0.6, 0.7, 1.0))              # cool rim from window
for x in (-1.6, 0.0, 1.6):
    bpy.ops.object.light_add(type='POINT', location=(x, 0.9, 2.88)); p = bpy.context.object
    p.data.energy = 55; p.data.color = (1.0, 0.7, 0.4); p.data.shadow_soft_size = 0.15

# ---------- cameras (switched by markers) ----------
def cam(name, lens, keys, target, fstop=2.8):
    bpy.ops.object.camera_add(); c = bpy.context.object; c.name = name
    c.data.lens = lens; c.data.dof.use_dof = True; c.data.dof.aperture_fstop = fstop
    t = target if isinstance(target, bpy.types.Object) else empty(name + 't', target)
    tr = c.constraints.new('TRACK_TO'); tr.target = t; tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'
    c.data.dof.focus_object = t
    for f, l in keys: key(c, f, loc=l)
    return c
cA = cam('A', 58, [(0, (1.15, 2.5, 2.38)), (60, (1.05, 2.38, 2.3)), (936, (1.12, 2.45, 2.35)), (1000, (1.02, 2.33, 2.27))], (0, 0.77, 1.06), 4)
cB = cam('B', 60, [(60, (0.18, -0.75, 1.82)), (120, (0.12, -0.55, 1.84))], (0, 1.5, 1.95), 2.2)
orb = []
for i in range(7):
    t = i / 6; a = R(-128 + 76 * t); f = 120 + int(144 * t)
    orb.append((f, (0.25 + math.cos(a) * 4.0, 1.0 + math.sin(a) * 4.0, 2.1 - 0.2 * t)))
cC = cam('C', 34, orb, (0.25, 1.1, 1.15), 3.5)
cD = cam('D', 42, [(264, (2.7, -0.3, 1.15)), (432, (2.1, -0.75, 1.2))], B, 2.4)
cE = cam('E', 36, [(432, (1.95, -1.1, 1.55)), (600, (1.75, -1.0, 1.65))], (0.55, 0.7, 1.12), 3.2)
cF = cam('F', 46, [(600, (0.45, -2.2, 1.45)), (768, (0.38, -1.85, 1.48))], (0.2, 0.95, 1.3), 3.0)
cG = cam('G', 38, [(768, (1.9, -2.3, 1.7)), (936, (1.75, -2.1, 1.72)), (1000, (2.0, -2.2, 1.6)), (1104, (1.75, -1.9, 1.62))], (0.45, 1.2, 1.25), 3.2)
cH = cam('H', 30, [(1104, (-1.4, -3.4, 1.7)), (1199, (-0.9, -2.5, 1.85))], (0.2, 2.2, 1.7), 5.6)
for f, c in [(0, cA), (60, cB), (120, cC), (264, cD), (432, cE), (600, cF), (768, cG), (936, cA), (1000, cG), (1104, cH)]:
    m = sc.timeline_markers.new(c.name + str(f), frame=f); m.camera = c

def timer_text(f):
    if f >= 965: return '00:01', 'SENT!'
    secs = max(1, 59 - int(f / 965 * 58))
    return f'00:{secs:02d}', 'DEADLINE'

os.makedirs(outdir, exist_ok=True)
MK = sorted([(m.frame, m.camera) for m in sc.timeline_markers], key=lambda x: x[0])
for f in FRAMES:
    sc.frame_set(f)
    sc.camera = [c for fr, c in MK if fr <= f][-1]
    t, lb = timer_text(f); timer.data.body = t; label.data.body = lb
    sendbtn.hide_render = f >= 968
    sc.render.filepath = os.path.join(outdir, f'{f:04d}.png')
    bpy.ops.render.render(write_still=True)
