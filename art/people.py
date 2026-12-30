import sys; sys.path.insert(0, '/home/user/vu/art')
from kit import *
# skin, hair colour, hair style, top colour, backdrop, extras
P = {
 'L': ('#e8b592', '#b8432f', 'bun', '#e8b23f', '#31535e', ['earrings', 'freckles', 'smile']),
 'I': ('#c58a62', '#1f1613', 'wavy', '#5fa8a0', '#6b3b3a', ['smile', 'scrubs']),
 'T': ('#e3ad88', '#3a2418', 'messy', '#f1ece2', '#4c3328', ['beard', 'frown', 'apron']),
 'B': ('#edc4a8', '#e6e2de', 'curls', '#8d5a8c', '#3c4d38', ['glasses', 'smile', 'pearls']),
 'P': ('#dfa888', '#6b5846', 'slick', '#c9a878', '#2c3440', ['smirk', 'coat', 'tie']),
 'S': ('#b67c54', '#17110f', 'curly', '#d2693c', '#2b3d57', ['headphones', 'smile']),
 'G': ('#e6bb9e', '#c9c4bd', 'sides', '#3f2a44', '#54321f', ['moustache', 'monocle', 'bow']),
 'D': ('#a86c48', '#1a1210', 'pony', '#1f2c46', '#3d4a55', ['badge', 'flat']),
 'R': ('#dba286', '#d8d4cf', 'cap', '#4a5f46', '#59402a', ['bigmoustache', 'smile']),
 'N': ('#d19a72', '#2a1a14', 'bob', '#b7434a', '#35504a', ['glasses', 'flat']),
 'J': ('#edbf9f', '#c98f4a', 'long', '#7fa36b', '#4a3a5a', ['smile']),
 'C': ('#c08a60', '#1c1412', 'short', '#d6a53a', '#2c4a5f', ['beard', 'smile']),
 'F2': ('#e6b797', '#8f8a86', 'bob', '#4f6d8a', '#5a3b2c', ['pearls', 'smirk']),
 'M2': ('#d9a27c', '#5a3820', 'messy', '#6b7f4a', '#3a3f58', ['scarf', 'flat']),
 'M3': ('#dba384', '#a9a29a', 'short', '#8c3a34', '#38485a', ['bigmoustache', 'smirk']),
 'F3': ('#8a573a', '#d8d2cc', 'bun', '#a85f7a', '#33483f', ['glasses', 'smile']),
 'M4': ('#e8c0a4', '#2a1f1a', 'slick', '#23262e', '#5c2d2d', ['tie', 'frown', 'thinmoustache']),
 'F4': ('#c98f68', '#2b1a12', 'pigtails', '#e07a5a', '#3c5b62', ['smile', 'child']),
 'M5': ('#edc0a2', '#c67a34', 'cap2', '#3f7fa0', '#574527', ['camera', 'smile']),
}
def meld(objs, vox=.03, it=8):
    objs = [o for o in objs if o.type == 'MESH']
    for o in bpy.context.selected_objects: o.select_set(False)
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1: bpy.ops.object.convert(target='MESH'); bpy.ops.object.join()
    o = bpy.context.object; r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = vox; r.use_smooth_shade = True
    m = o.modifiers.new('m', 'SMOOTH'); m.iterations = it; m.factor = .5; return o
def person(k):
    skin, hc, style, top, bg, ex = P[k]
    reset(640, 640, 40, bg, .5)
    sk = mat(skin, .5, tex='noise', c2=skin, scale=60, bump=.05); h = mat(hc, .7, tex='noise', c2=hc, scale=18, bump=.5); dark = mat('#15100e', .15, coat=1)
    tp = mat(top, .85, tex='noise', c2=top, scale=70, bump=.35)
    box(0, 2.6, -3, 12, .1, 9, mat(bg, .9, tex='noise', c2=bg, scale=2), bev=0)
    ch = 'child' in ex; W = .88 if ch else 1
    # shoulders, neck, head
    lathe(0, .05, -1.75, [(0, 1.18), (.26, 1.15), (.5, 1.02), (.82 * W, .82), (.95 * W, .5), (.97 * W, 0), (0, 0)], tp).scale = (1.08, .68, 1)
    cyl(0, .04, -.72, .23, .36, sk); meld([sph(0, 0, .12, .66, sk, (.93, .9, 1.04)), sph(0, -.1, -.2, .47, sk, (1.02, .9, .8))], .03, 22)
    for i in (-1, 1): sph(i * .62, .04, .05, .13, sk, (.5, .8, 1.1))
    sph(0, -.62, .0, .1, sk, (.95, 1.05, 1.05))
    tired = 'frown' in ex or 'flat' in ex
    for i in (-1, 1):
        sph(i * .235, -.52, .15, .1, mat('#f7f3ee', .15, coat=1), (1, .55, 1.1)); sph(i * .225, -.578, .145, .056, dark, (1, .5, 1.1)); sph(i * .225 + .02, -.607, .17, .014, mat('#ffffff', .2, emit=2))
        a = {1: 12, 0: 0}['frown' in ex or 'smirk' in ex]
        tube([(i * .12, -.6, .3 - a * .003), (i * .23, -.6, .345), (i * .35, -.54, .31 + a * .002)], .026, h)
        if tired: sph(i * .235, -.535, .185, .104, sk, (1.02, .56, .75))
        sph(i * .37, -.425, -.08, .1, mat('#d98872', .85), (1, .3, .8), (0, 0, i * 38)) if 'smile' in ex else None
    lip = mat('#8c3f38', .4)
    if 'smile' in ex: tube([(-.17, -.555, -.2), (-.08, -.6, -.255), (.08, -.6, -.255), (.17, -.555, -.2)], .02, lip)
    elif 'smirk' in ex: tube([(-.13, -.58, -.24), (0, -.6, -.245), (.17, -.555, -.19)], .02, lip)
    elif 'frown' in ex: tube([(-.14, -.56, -.265), (0, -.6, -.225), (.14, -.56, -.265)], .02, lip)
    else: tube([(-.13, -.575, -.235), (0, -.6, -.235), (.13, -.575, -.235)], .02, lip)
    random.seed(ord(k[0])); before = names()
    def capsule(front=.42, drop=0):  # hair cap, tilted back so the face stays clear
        sph(0, .16, .26, .69, h, (.99, .92, 1.0))
        d = -1 if k in 'LTNM2P' else 1
        for t in range(9):  # a side-swept fringe made of overlapping locks
            a = math.radians(-78 + t * 19.5); lift = .5 + .16 * math.cos(a - d * .5); sph(.52 * math.sin(a), -.43 * math.cos(a) + .05, lift, .2, h, (1.15, .62, .62), (0, d * (28 - t * 3), math.degrees(a) * .9))
    if style in ('bun', 'wavy', 'curls', 'messy', 'slick', 'curly', 'pony', 'bob', 'long', 'short', 'pigtails'): capsule()
    if style == 'bun': sph(.05, .15, 1.05, .3, h); tor(.05, .13, .84, .16, .045, mat('#e8b23f', .5))
    if style == 'pony': sph(0, .75, .55, .24, h); tube([(0, .8, .5), (.3, .95, .2), (.5, .8, -.4)], .16, h)
    if style in ('wavy', 'long', 'bob'):
        L = {'bob': 5, 'wavy': 9, 'long': 10}[style]
        for i in (-1, 1):
            for j in range(L): sph(i * (.62 + (.05 * math.sin(j * 1.6) if style == 'wavy' else .02 * (j > 3))), .1, .35 - j * .125, .2, h, (.72, 1.35, 1))
        for j in range(L): sph(0, .42, .3 - j * .13, .45, h, (1.25, .6, .6))
    if style in ('curls', 'curly'):
        for i in range(90):
            a, b = random.uniform(-2.0, 2.0) + math.pi, random.uniform(.05, 1.5)
            x, y, z = math.sin(b) * math.sin(a), -math.sin(b) * math.cos(a) * 1, math.cos(b)
            if y < -.35 and z < .62: continue
            sph(x * .7, y * .62 + .08, .16 + z * .68, random.uniform(.12, .17), h)
    if style == 'messy':
        for i in range(26): a = random.uniform(-1.3, 1.3); cyl(.5 * math.sin(a), random.uniform(-.3, .35), .62 + .2 * math.cos(a), .12, .32, h, (random.uniform(-40, 10), a * 45, 0), .015)
    if style == 'pigtails':
        for i in (-1, 1): sph(i * .8, .1, .35, .22, h); sph(i * .92, .1, .1, .17, h); sph(i * .97, .1, -.1, .11, h); tor(i * .66, .1, .42, .1, .04, mat('#f2d04a', .5), (0, 70, 0))
    if style == 'sides':
        for i in (-1, 1):
            for j in range(6): sph(i * .6, .02 + j * .07, .22 - j * .03, .17, h, (.6, 1, 1.1))
    hs = [o for o in since(before) if o.data.materials and o.data.materials[0] == h]
    if hs: meld(hs, .028, 5 if style in ('messy', 'curls', 'curly') else 10)
    if style == 'cap':
        for i in (-1, 1): sph(i * .58, .08, .1, .17, h, (.5, 1, 1.2))
        c = mat('#2e4038', .8, tex='noise', c2='#26352f', scale=50, bump=.4); sph(0, .05, .52, .7, c, (1.03, 1, .55)); box(0, -.62, .42, .8, .42, .06, c, (12, 0, 0), .03)
    if style == 'cap2':
        for i in (-1, 1): sph(i * .56, .08, .15, .2, h, (.6, 1, 1.2))
        c = mat('#e8dcc0', .8, tex='noise', c2='#d8caa8', scale=40, bump=.3); cyl(0, .05, .48, .98, .05, c); cyl(0, .05, .5, .6, .42, c, r2=.5, bev=.1); tor(0, .05, .56, .59, .04, mat('#b5432f', .7))
    if 'earrings' in ex:
        for i in (-1, 1): tor(i * .64, -.05, -.2, .09, .018, mat('#d9a441', .2, 1), (90, 0, 25))
    if 'freckles' in ex:
        for i in range(12): x = random.uniform(-.34, .34); sph(x, -.6 + abs(x) * .38, random.uniform(-.08, .03), .011, '#a8653f')
    if 'glasses' in ex:
        g = mat('#b28a3c' if k != 'N' else '#1b1b20', .25, .8 if k != 'N' else 0)
        for i in (-1, 1): tor(i * .235, -.655, .14, .165, .02, g, (90, 0, 0)); tube([(i * .4, -.63, .17), (i * .62, -.2, .15)], .016, g, smooth=False)
        tube([(-.07, -.67, .16), (0, -.69, .18), (.07, -.67, .16)], .016, g)
    if 'monocle' in ex: tor(.235, -.64, .14, .15, .02, mat('#d9a441', .2, 1), (90, 0, 0)); tube([(.38, -.62, .08), (.5, -.55, -.3), (.42, -.55, -.75)], .009, mat('#d9a441', .2, 1))
    if 'beard' in ex:
        for i in range(70):
            a = random.uniform(-1.25, 1.25); z = random.uniform(-.62, -.3) + abs(a) * .3; sph(.52 * math.sin(a), -.5 * math.cos(a) - .02, z, .095, h)
    if 'moustache' in ex:
        for i in (-1, 1): tube([(0, -.65, -.12), (i * .15, -.64, -.15), (i * .3, -.56, -.1), (i * .36, -.53, .0)], .034, h)
    if 'bigmoustache' in ex:
        for i in (-1, 1): tube([(0, -.64, -.12), (i * .14, -.64, -.15), (i * .27, -.55, -.24)], .068, h)
    if 'thinmoustache' in ex:
        for i in (-1, 1): tube([(i * .02, -.64, -.13), (i * .12, -.63, -.15), (i * .2, -.58, -.17)], .014, h)
    if 'pearls' in ex:
        for i in range(15): a = math.radians(-100 + i * 14.3); sph(.37 * math.sin(a), -.06 - .33 * math.cos(a), -.62 - .07 * math.cos(a), .046, mat('#f6efe4', .15, coat=1))
    if 'headphones' in ex:
        m = mat('#e9e4da', .35, coat=.5); tube([(-.72, .05, .1), (-.72, .05, .75), (0, .05, 1.12), (.72, .05, .75), (.72, .05, .1)], .05, m)
        for i in (-1, 1): cyl(i * .74, .02, -.0, .19, .15, m, (0, 90, 0), bev=.04)
    if 'coat' in ex or 'tie' in ex:
        w = mat('#f4f0ea', .7); cyl(0, -.02, -.8, .3, .2, w, r2=.27)
        if 'coat' in ex:
            for i in (-1, 1): box(i * .27, -.52, -1.35, .3, .1, .75, tp, (-22, i * -24, i * 14), .04)
        box(0, -.6, -1.5, .17, .06, .74, mat('#7a2630' if k == 'P' else '#b28a3c', .4), (-24, 0, 0), .03); box(0, -.36, -.84, .14, .09, .12, mat('#7a2630' if k == 'P' else '#b28a3c', .4), bev=.03)
    if 'apron' in ex:
        a = mat('#2f4a63', .8, tex='noise', c2='#2a4258', scale=60, bump=.3); box(0, -.62, -1.75, .85, .08, .72, a, (-8, 0, 0), .04)
        for i in (-1, 1): tube([(i * .38, -.6, -1.08), (i * .34, -.36, -.7), (i * .22, .1, -.6)], .035, a)
    if 'scrubs' in ex:
        for i in (-1, 1): tube([(i * .27, -.2, -.62), (i * .16, -.46, -.85), (0, -.58, -1.08)], .05, mat('#3f7f78', .8))
        tube([(-.3, -.1, -.6), (-.35, -.55, -1.0), (-.1, -.7, -1.35), (.2, -.66, -1.2), (.33, -.45, -.8), (.28, -.05, -.6)], .025, mat('#20262b', .4)); cyl(-.1, -.72, -1.42, .09, .05, mat('#c9ced2', .2, 1), (80, 0, 0))
    if 'bow' in ex:
        b = mat('#a63a3a', .5)
        for i in (-1, 1): cyl(i * .14, -.42, -.88, .13, .2, b, (0, i * -90, 0), .04)
        sph(0, -.46, -.78, .055, b)
    if 'badge' in ex:
        w = mat('#d8dde6', .7); cyl(0, -.02, -.8, .3, .16, w, r2=.27); cyl(.36, -.58, -1.2, .1, .03, mat('#d9a441', .2, 1), (75, 0, 0), v=6)
        c = mat('#16203a', .6); cyl(0, .02, .55, .66, .16, c); cyl(0, .06, .68, .66, .2, c, r2=.8, bev=.06); box(0, -.62, .54, .72, .32, .04, mat('#0c0f18', .15, coat=1), (14, 0, 0), .02); cyl(0, -.68, .72, .09, .03, mat('#d9a441', .2, 1), (90, 0, 0), v=6)
    if 'scarf' in ex: tor(0, 0, -.62, .37, .13, mat('#c0513a', .9, tex='noise', c2='#a8432e', scale=50, bump=.6)); box(.25, -.55, -1.4, .24, .1, .75, mat('#c0513a', .9, tex='noise', c2='#a8432e', scale=50, bump=.6), (-10, 8, 0), .05)
    if 'camera' in ex:
        for i in (-1, 1): tube([(i * .3, -.05, -.62), (i * .4, -.55, -1.0), (i * .2, -.72, -1.25)], .025, mat('#4a2a1a', .6))
        box(0, -.76, -1.45, .46, .2, .3, mat('#1c1d20', .4), bev=.04); cyl(0, -.92, -1.4, .12, .14, mat('#0e0f12', .15, coat=1), (90, 0, 0))
    area(-2.6, -3.2, 2.6, 1.6, 190, '#ffd9b0', (0, 0, 0)); area(3.2, -1.2, 1.2, 1.4, 110, '#8fb8ff', (0, 0, .1)); area(.6, 2.2, 3, 1.2, 120, '#ffc27a', (0, 0, .4)); area(0, -5, -.5, 4, 28, '#ffffff', (0, 0, 0))
    cam((0, -7.2, .12), (0, 0, -.02), 78); save('p_' + k)
if __name__ == '__main__':
    for a in sys.argv[1:] or P: person(a)
