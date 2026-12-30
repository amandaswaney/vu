"""Small modelling kit for the miniature look: bevelled clay shapes, warm lamps, real brick and wood."""
import bpy, math, random
from mathutils import Vector
D = bpy.data
FONT = None
def hexc(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in c) + (1,)
def reset(w, h, samples=64, world='#0b0f1a', strength=.35):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = samples; s.cycles.use_denoising = True
    s.cycles.max_bounces = 6; s.cycles.adaptive_threshold = .03
    s.render.resolution_x, s.render.resolution_y = w, h
    s.view_settings.look = 'AgX - Medium High Contrast'
    wd = D.worlds.new('w'); s.world = wd; wd.use_nodes = True
    b = next(n for n in wd.node_tree.nodes if n.type == 'BACKGROUND'); b.inputs[0].default_value = hexc(world); b.inputs[1].default_value = strength
    M.clear(); random.seed(4); return s
M = {}
def mat(c, rough=.55, metal=0, emit=0, trans=0, coat=0, tex=None, c2=None, scale=6, bump=.15):
    k = (c, rough, metal, emit, trans, coat, tex, c2, scale, bump)
    if k in M: return M[k]
    m = D.materials.new('m'); m.use_nodes = True; nt = m.node_tree
    p = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); i = p.inputs
    i['Base Color'].default_value = hexc(c); i['Roughness'].default_value = rough; i['Metallic'].default_value = metal
    i['Transmission Weight'].default_value = trans; i['Coat Weight'].default_value = coat
    if emit: i['Emission Color'].default_value = hexc(c); i['Emission Strength'].default_value = emit
    if tex:
        co = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); nt.links.new(co.outputs['Object'], mp.inputs[0])
        if tex == 'brick':
            mp.inputs['Rotation'].default_value = (math.pi / 2, 0, 0); mp.inputs['Scale'].default_value = (1, 1, 1)
            t = nt.nodes.new('ShaderNodeTexBrick'); t.inputs['Color1'].default_value = hexc(c); t.inputs['Color2'].default_value = hexc(c2 or c); t.inputs['Mortar'].default_value = hexc('#6f6259')
            t.inputs['Scale'].default_value = scale; t.inputs['Mortar Size'].default_value = .018
            nt.links.new(mp.outputs[0], t.inputs['Vector']); col, fac = t.outputs[0], t.outputs[1]
        elif tex == 'wood':
            mp.inputs['Scale'].default_value = (1, 1, .12); t = nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale * 2; t.inputs['Detail'].default_value = 6
            nt.links.new(mp.outputs[0], t.inputs['Vector']); r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .65
            r.color_ramp.elements[0].color = hexc(c); r.color_ramp.elements[1].color = hexc(c2 or c); nt.links.new(t.outputs[0], r.inputs[0]); col, fac = r.outputs[0], t.outputs[0]
        else:
            t = nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = 8
            nt.links.new(co.outputs['Object'], t.inputs['Vector']); r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].position = .7
            r.color_ramp.elements[0].color = hexc(c); r.color_ramp.elements[1].color = hexc(c2 or c); nt.links.new(t.outputs[0], r.inputs[0]); col, fac = r.outputs[0], t.outputs[0]
        nt.links.new(col, i['Base Color']); b = nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = .02
        if tex == 'brick': b.invert = True
        nt.links.new(fac, b.inputs['Height']); nt.links.new(b.outputs[0], i['Normal'])
    M[k] = m; return m
def fin(o, m, rot=None, bev=0, smooth=False, sub=0):
    if rot: o.rotation_euler = [math.radians(a) for a in rot]
    if m: o.data.materials.append(m if not isinstance(m, str) else mat(m))
    if bev:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3; b.limit_method = 'ANGLE'
    if sub:
        x = o.modifiers.new('s', 'SUBSURF'); x.levels = x.render_levels = sub
    if smooth or bev:
        for f in o.data.polygons: f.use_smooth = smooth
    return o
def box(x, y, z, sx, sy, sz, m, rot=None, bev=.02):
    """Centre at x,y; base at z."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z + sz / 2)); o = bpy.context.object; o.scale = (sx, sy, sz)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); return fin(o, m, rot, min(bev, sx / 3, sy / 3, sz / 3))
def cyl(x, y, z, r, h, m, rot=None, r2=None, bev=.01, v=48):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r if r2 is None else r2, depth=h, location=(x, y, z + h / 2)); o = bpy.context.object
    fin(o, m, rot, 0, True)
    if bev:
        b = o.modifiers.new('b', 'BEVEL'); b.width = min(bev, h / 4, r / 4); b.segments = 3; b.limit_method = 'ANGLE'
    o.data.set_sharp_from_angle(angle=.7); return o
def sph(x, y, z, r, m, s=(1, 1, 1), rot=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=r, location=(x, y, z)); o = bpy.context.object; o.scale = s; return fin(o, m, rot, 0, True)
def tor(x, y, z, R, r, m, rot=None, s=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=64, minor_segments=20, location=(x, y, z)); o = bpy.context.object; o.scale = s; return fin(o, m, rot, 0, True)
def lathe(x, y, z, prof, m, steps=64):
    v, f = [], []; n = len(prof)
    for i in range(steps):
        a = 2 * math.pi * i / steps
        for r, h in prof: v.append((r * math.cos(a), r * math.sin(a), h))
    for i in range(steps):
        for j in range(n - 1):
            a, b = i * n + j, ((i + 1) % steps) * n + j; f.append((a, b, b + 1, a + 1))
    me = D.meshes.new('l'); me.from_pydata(v, [], f); o = D.objects.new('l', me); bpy.context.collection.objects.link(o); o.location = (x, y, z)
    fin(o, m, None, 0, True, 2); return o
def tube(pts, r, m, closed=False, smooth=True):
    c = D.curves.new('c', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 6; c.use_fill_caps = True
    s = c.splines.new('NURBS' if smooth else 'POLY'); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    s.use_cyclic_u = closed
    if smooth: s.use_endpoint_u = True; s.order_u = min(4, len(pts))
    o = D.objects.new('c', c); bpy.context.collection.objects.link(o); c.materials.append(m if not isinstance(m, str) else mat(m)); return o
def text(t, x, y, z, size, m, rot=(90, 0, 0), ext=.01, bev=0, align='CENTER'):
    global FONT
    c = D.curves.new('t', 'FONT'); c.body = t; c.size = size; c.extrude = ext; c.bevel_depth = bev; c.align_x = align; c.align_y = 'CENTER'
    c.font = D.fonts.load('/home/user/vu/build/b700.ttf', check_existing=True)
    o = D.objects.new('t', c); bpy.context.collection.objects.link(o); o.location = (x, y, z); o.rotation_euler = [math.radians(a) for a in rot]
    c.materials.append(m if not isinstance(m, str) else mat(m)); return o
def area(x, y, z, size, e, c='#ffffff', at=(0, 0, 0)):
    l = D.lights.new('a', 'AREA'); l.size = size; l.energy = e; l.color = hexc(c)[:3]; o = D.objects.new('a', l); bpy.context.collection.objects.link(o)
    o.location = (x, y, z); o.rotation_euler = (Vector(at) - o.location).to_track_quat('-Z', 'Y').to_euler(); return o
def bulb(x, y, z, e, c='#ffc27a', r=.05):
    l = D.lights.new('p', 'POINT'); l.energy = e; l.color = hexc(c)[:3]; l.shadow_soft_size = r; o = D.objects.new('p', l); bpy.context.collection.objects.link(o); o.location = (x, y, z); return o
def cam(pos, at, lens=50, f=None, focus=None):
    c = D.cameras.new('c'); c.lens = lens; o = D.objects.new('c', c); bpy.context.collection.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(at) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.camera = o
    if f: c.dof.use_dof = True; c.dof.aperture_fstop = f; c.dof.focus_distance = (Vector(focus or at) - Vector(pos)).length
    return o
def group(objs, loc=(0, 0, 0), rot=(0, 0, 0), s=1):
    e = D.objects.new('g', None); bpy.context.collection.objects.link(e)
    for o in objs:
        if o.parent is None: o.parent = e
    e.location = loc; e.rotation_euler = [math.radians(a) for a in rot]; e.scale = (s, s, s); return e
def since(n): return [o for o in D.objects if o.name not in n and o.type not in ('CAMERA',)]
def names(): return {o.name for o in D.objects}
def room(wall='#6d3b34', floor='#5a3a24', floor2='#3b2416', back=2.2, w=9):
    box(0, back, 0, w, .1, 6, mat(wall, .8, tex='noise', c2=wall, scale=30, bump=.08), bev=0)
    box(0, 0, -.1, w, 9, .1, mat(floor, .45, tex='wood', c2=floor2, scale=3, bump=.1), bev=0)
def table(c='#7a4a2a', c2='#54301a'):
    box(0, .4, -.115, 9, 6, .12, mat(c, .4, tex='wood', c2=c2, scale=2.5, bump=.1), bev=.03)
def snow(w=14, d=10, y=0): 
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=120, y_subdivisions=90, size=1, location=(0, y, 0)); o = bpy.context.object; o.scale = (w, d, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    t = D.textures.new('t', 'CLOUDS'); t.noise_scale = 1.2; d2 = o.modifiers.new('d', 'DISPLACE'); d2.texture = t; d2.strength = .22; d2.mid_level = .6
    return fin(o, mat('#e6ecf6', .7, tex='noise', c2='#d5deee', scale=60, bump=.1), None, 0, True)
def flakes(n, bx, by, bz, r=.012):
    m = mat('#ffffff', .8, emit=.5)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=r); a = bpy.context.object; bpy.ops.object.shade_smooth(); a.data.materials.append(m); a.location = (0, 0, -50)
    for _ in range(n):
        o = D.objects.new('f', a.data); bpy.context.collection.objects.link(o); o.location = (random.uniform(*bx), random.uniform(*by), random.uniform(*bz)); k = random.uniform(.6, 1.7); o.scale = (k, k, k)
def cat(x, y, z, rot=0, s=1):
    n = names(); br = mat('#8a5230', .85, tex='noise', c2='#6b3c20', scale=40, bump=.4); 
    sph(0, .1, .3, .34, br, (1, 1.25, .85)); sph(0, -.32, .52, .23, br, (1.08, .95, .92))
    for i in (-1, 1):
        cyl(i * .13, -.3, .66, .08, .17, br, r2=.01); sph(i * .085, -.53, .55, .035, mat('#e8c64a', .1, coat=1)); sph(i * .085, -.56, .55, .016, mat('#0a0a0a', .1)); cyl(i * .13, -.3, 0, .065, .3, br)
    sph(0, -.55, .48, .03, '#d98a86'); tube([(0, .5, .2), (.35, .6, .15), (.5, .3, .1), (.42, 0, .09)], .055, br)
    return group(since(n), (x, y, z), (0, 0, rot), s)
def save(name, q=90):
    s = bpy.context.scene; s.render.image_settings.file_format = 'PNG'; s.render.filepath = f'/home/user/vu/build/r/{name}.png'; bpy.ops.render.render(write_still=True)
