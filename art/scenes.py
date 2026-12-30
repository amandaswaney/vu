import sys; sys.path.insert(0, '/home/user/vu/art')
from kit import *
W = dict(c='#8a5a34', rough=.4, tex='wood', c2='#5d3719', scale=2.5, bump=.12)
def wood(a='#8a5a34', b='#5d3719', r=.4): return mat(a, r, tex='wood', c2=b, scale=2.5, bump=.12)
BR = lambda: mat('#c9973f', .22, 1)
def lit(warm=260, cool=90, at=(0, 0, .8)):
    area(-3.4, -3, 4.2, 1.6, warm, '#ffd2a0', at); area(4, -2.5, 3, 2, cool, '#8fb0ff', at); area(0, 1.5, 4.5, 2, 50, '#ffb070', at)
def mug(x, y, z, c='#e8e0d2', s=1, coffee=True):
    n = names(); lathe(0, 0, 0, [(0, .02), (.2, 0), (.23, .05), (.24, .42), (.215, .42), (.2, .08), (0, .06)], mat(c, .2, coat=1)); tor(.28, 0, .22, .12, .03, mat(c, .2, coat=1), (90, 0, 0))
    if coffee: cyl(0, 0, .34, .212, .02, mat('#3a1d0e', .1, coat=1), bev=0)
    group(since(n), (x, y, z), (0, 0, -35), s)
def carton(x, y, z, rot=0, s=1):
    n = names(); c = mat('#e9ddc4', .5); box(0, 0, 0, .5, .5, .95, c, bev=.02); box(0, 0, .95, .5, .16, .28, c, bev=.02); box(0, -.255, .12, .42, .012, .62, mat('#3f7f78', .5), bev=0); text('AVOINE', 0, -.268, .55, .115, '#f6efe0'); 
    for i in range(3): tube([(-.06 + i * .06, -.27, .2), (-.08 + i * .08, -.27, .36)], .012, '#e6c27a')
    group(since(n), (x, y, z), (0, 0, rot), s)
def paper(x, y, z, w, h, c='#efe6d2', rot=0): return box(x, y, z, w, h, .012, mat(c, .85), (0, 0, rot), 0)
def frame(x, y, z, w, h, art=True):
    f = wood('#b98a3a', '#8a5f1e', .3)
    for i in (-1, 1): box(x + i * (w / 2 + .05), y, z - .1, .16, .14, h + .2, f, bev=.04); box(x, y, z + (h / 2 + .05) * (1 + i) - .1 - .0, w + .26, .14, .16, f, bev=.04)
def redlady(x, y, z, s=1):
    n = names(); box(0, 0, 0, 1.5, .05, 1.9, mat('#3b4a4a', .7, tex='noise', c2='#2a3230', scale=5, bump=.5), bev=0)
    box(.18, -.035, .62, .85, .02, 1.05, mat('#d9b36a', .7, tex='noise', c2='#8fa3a8', scale=3, bump=.6), bev=0); box(.18, -.05, .62, .04, .02, 1.05, '#5a3a22', bev=0); box(.18, -.05, 1.12, .85, .02, .04, '#5a3a22', bev=0)
    r = mat('#b3261e', .6, tex='noise', c2='#7d1712', scale=7, bump=.6); sph(-.22, -.05, .42, .36, r, (1, .12, 1.35)); sph(-.3, -.05, .12, .4, r, (1.1, .12, .8)); sph(-.16, -.06, .98, .155, mat('#d9a886', .6), (1, .3, 1.15)); sph(-.21, -.055, 1.04, .175, mat('#2a1712', .7), (1, .25, 1.05)); sph(-.33, -.06, 1.02, .1, mat('#2a1712', .7), (1, .3, 1))
    group(since(n), (x, y, z), (0, 0, 0), s)
def suitcase(x, y, z, rot=0, c='#c8512f', s=1):
    n = names(); m = mat(c, .45, coat=.3); box(0, 0, .06, 1.7, .6, 1.15, m, bev=.12); 
    for i in (-1, 1): box(i * .5, 0, .05, .14, .64, 1.18, mat('#5b3420', .5), bev=.03); box(i * .5, -.33, .75, .18, .04, .12, BR(), bev=.015)
    tube([(-.22, 0, 1.2), (-.2, 0, 1.38), (.2, 0, 1.38), (.22, 0, 1.2)], .04, '#5b3420')
    for a, b, c2, r in ((-.1, .75, '#f0d9a0', 8), (.15, .3, '#6fa8a0', -12)): box(a, -.31, b, .42, .012, .26, mat(c2, .6), (0, r, 0), 0)
    group(since(n), (x, y, z), (0, 0, rot), s)
S = {}
def scene(f): S[f.__name__] = f; return f
@scene
def suitcase_(): 
    room('#41626a', '#7a4d2c', '#5a3519'); suitcase(-.1, .3, 0, 8, s=1.15); lit(300)
    frame(1.55, 2.1, 1.7, .8, .8); box(1.55, 2.13, 1.7, .8, .02, .8, '#e0b060', bev=0)
    n = names(); sph(0, 0, .05, .5, mat('#e6cf9a', .9, tex='noise', c2='#d1b67c', scale=60, bump=.5), (1, 1, .1)); sph(0, 0, .12, .27, mat('#e6cf9a', .9), (1, 1, .75)); tor(0, 0, .12, .27, .035, mat('#a63a2e', .8)); group(since(n), (.05, .25, 1.5), (0, 14, 0), 1.15)
    paper(-1.5, -.6, 0, .5, .32, '#e9e0cc', 20); cat(1.35, -.5, 0, -25, .85); cam((-.6, -6.3, 2.0), (0, .2, 1.0), 52, 2.8, (0, -.2, 1))
@scene
def mirror():
    room('#2f4a42', '#6b4526', '#472c14'); m = mat('#ffffff', .02, 1); gold = mat('#c9973f', .3, 1, tex='noise', c2='#9a6d22', scale=20, bump=.5)
    n = names(); sph(0, .02, 0, .95, m, (.78, .04, 1.15)); tor(0, 0, 0, .95, .1, gold, (90, 0, 0), (.8, 1.18, 1))
    for i in range(28): a = i * math.tau / 28; sph(.84 * math.cos(a), -.03, 1.2 * math.sin(a), .085, gold)
    for i in (-1, 1): tube([(0, -.05, 1.28), (i * .2, -.05, 1.5), (i * .42, -.05, 1.38), (i * .36, -.05, 1.24)], .05, gold)
    sph(0, -.05, 1.42, .12, gold); group(since(n), (0, 1.2, 1.55), (-7, 0, -6)); tube([(-.3, 1.05, 2.2), (-.1, 1.05, 1.9), (-.18, 1.05, 1.7), (.1, 1.05, 1.35)], .006, '#20262a', smooth=False)
    box(1.65, 1, 0, 1.1, .9, .85, wood()); lathe(1.6, .9, .85, [(0, 0), (.22, 0), (.25, .06), (.07, .14), (.06, .6), (.1, .66)], BR()); sph(1.6, .9, 1.65, .2, mat('#ffd9a0', .4, emit=6)); bulb(1.6, .5, 1.7, 40)
    for i, (c, h) in enumerate((('#7a2f2a', .5), ('#2f5a63', .42), ('#c49a4a', .55))): box(-1.7 + i * .2, 1.1, 0, .17, .5, h * 1.6, mat(c, .6), bev=.02)
    lit(200, 70); cam((.7, -5, 1.9), (.1, 1, 1.45), 48, 2.4, (0, 1.1, 1.5))
@scene
def kitchen():
    room('#55605a', '#4a4a4a', '#3a3a3a'); st = mat('#aeb4b8', .25, .9); box(0, .7, 0, 4.6, 1.5, .95, st, bev=.03)
    for x in (-1.1, 0, 1.1): cyl(x, .5, .95, .38, .03, mat('#1a1a1c', .5))
    cop = mat('#c56b3a', .2, 1); lathe(-1.1, .5, .98, [(0, 0), (.36, 0), (.38, .05), (.38, .42), (.35, .42), (.34, .06), (0, .05)], cop); tube([(-1.45, .3, 1.3), (-2.1, -.1, 1.36)], .035, cop)
    n = names(); lathe(0, 0, 0, [(0, 0), (.36, 0), (.48, .14), (.46, .14), (.35, .03), (0, .03)], mat('#1c1c1e', .35, .5)); tube([(.42, 0, .12), (1.1, 0, .22)], .04, '#2b1d14'); group(since(n), (0, .4, .99), (0, 0, -60))
    for i in range(16): tor(random.uniform(-.25, .25), .4 + random.uniform(-.25, .25), 1.06, .075, .018, mat('#2a1206' if i % 3 else '#7a3a12', .6), (random.uniform(-30, 30), 0, 0))
    for i in range(5): x = -1.6 + i * .8; tube([(x, 2.05, 3.05), (x, 2.0, 2.8)], .015, '#22252a'); cyl(x, 1.95, 2.05, .26 - i * .02, .1, cop, (80, 0, 0)); box(x, 1.95, 2.3, .06, .04, .5, cop)
    box(0, 2.0, 3.05, 4.4, .08, .06, '#22252a'); sph(1.3, 0, 1.12, .17, mat('#b9753a', .35)); sph(1.65, .15, 1.1, .15, mat('#b9753a', .35)); lit(220, 80); bulb(0, .2, 2.6, 45); cam((.2, -5, 2.6), (0, .5, 1.45), 50, 2.6, (0, .3, 1.1))
@scene
def dinner():
    room('#5a2f2b'); cyl(0, 0, 0, 1.35, .08, wood(), bev=.03); cyl(0, 0, .08, 1.3, .012, mat('#e9dfcf', .9)); pl = mat('#f3ede2', .15, coat=1)
    for i in (-1, 1):
        lathe(i * .62, -.15, .1, [(0, 0), (.25, 0), (.42, .06), (.42, .075), (.24, .02), (0, .02)], pl); lathe(i * .62, .55, .1, [(0, 0), (.14, 0), (.02, .03), (.018, .3), (.12, .38), (.14, .55), (.11, .7)], mat('#ffffff', .02, trans=1)); sph(i * .62, .55, .55, .115, mat('#6d1020', .08, coat=1), (1, 1, .8))
        for k in range(7): tor(i * .62 + random.uniform(-.14, .14), -.15 + random.uniform(-.14, .14), .15 + k * .008, .08, .02, mat('#5a2a10', .4), (random.uniform(-25, 25), 0, 0))
    cyl(0, .3, .1, .05, .5, mat('#efe6d6', .5)); sph(0, .3, .7, .05, mat('#ffb040', .3, emit=30), (.7, .7, 1.7)); bulb(0, .3, .8, 38); lit(110, 50, (0, 0, .3)); cam((0, -4.2, 2.5), (0, .1, .3), 52, 2.4, (0, -.1, .3))
@scene
def cafe():
    room('#6a4a34'); table(); mug(-.75, .1, 0, '#2f6f68', 1.5); carton(.35, .5, 0, -12, 1.4); carton(1.05, .85, 0, 10, 1.4); carton(-.2, 1.05, 0, 4, 1.4); lit(240); 
    for i in range(12): sph(-.2 + random.uniform(-.5, .9), -.5 + random.uniform(-.25, .2), .04, .045, mat('#4a2412', .4), (1, 1.4, .7), (0, 0, random.uniform(0, 180)))
    cam((-.3, -4.6, 1.9), (.1, .4, .75), 50, 2.4, (0, .1, .6))
@scene
def grocery():
    room('#7a6a4a', '#8a8478', '#77705f'); bag = mat('#b98c58', .85, tex='noise', c2='#a87b48', scale=20, bump=.4); box(0, .3, 0, 1.3, .8, 1.35, bag, bev=.03)
    carton(-.35, .3, .75, 8, 1); carton(.1, .45, .8, -8, 1); sph(.42, .2, 1.4, .18, mat('#b9302a', .25, coat=.5)); tube([(.3, .5, 1.2), (.55, .5, 2.1)], .1, mat('#d9a25a', .7, tex='noise', c2='#b87a35', scale=10))
    text('Leduc', 0, -.115, .75, .34, '#2f5a43', ext=.004); n = names(); box(0, 0, 0, .06, .05, .75, mat('#3fa0a0', .3), bev=.02); box(0, -.05, .55, .05, .08, .2, '#f2f2ee', bev=.01); group(since(n), (1.05, -.3, .05), (0, 82, 20), 1); lit(260); cam((.4, -4.8, 1.7), (.1, .2, .95), 50, 2.6, (0, -.1, .8))
@scene
def condo():
    reset_world('#7a8fb0', .8); snow(20, 16); gl = mat('#8fb0c4', .08, .3, coat=1); wh = mat('#d8dde0', .4)
    for i in range(9): box(0, 1.5, i * .5, 2.6, 2, .1, wh, bev=.01); box(0, 1.5, i * .5 + .1, 2.4, 1.85, .4, gl, bev=0)
    box(0, 1.5, 4.5, 2.6, 2, .1, wh); 
    y = mat('#e0a52a', .4); box(2.4, 1.2, 0, .16, .16, 6, y, bev=0); box(1.5, 1.2, 5.6, 4.2, .14, .14, y, bev=0); tube([(0, 1.2, 5.6), (0, 1.2, 5.0)], .015, '#20242a')
    box(-1.9, -1, 0, .08, .08, 1.2, '#4a3a2a'); box(-1.1, -1, 0, .08, .08, 1.2, '#4a3a2a'); box(-1.5, -1.05, .75, 1.5, .06, .75, mat('#c9b08a', .6)); text('BIENTÔT', -1.5, -1.1, 1.25, .26, '#3a2a1c', ext=.004); text('60 logements', -1.5, -1.1, .95, .14, '#3a2a1c', ext=.004)
    area(-5, -6, 6, 4, 700, '#ffd9b0', (0, 1, 2)); area(6, -4, 5, 4, 300, '#9fb8ff', (0, 1, 2)); cam((-2.6, -9, 1.3), (.1, 1, 2.5), 42)
@scene
def hallway():
    wl = mat('#7d5a3c', .8, tex='noise', c2='#6f4e33', scale=20, bump=.1); box(-1.6, 3, 0, .1, 9, 4, wl, bev=0); box(1.6, 3, 0, .1, 9, 4, wl, bev=0); box(0, 7, 0, 3.4, .1, 4, wl, bev=0); box(0, 3, -.1, 3.4, 9, .1, wood('#5a3820', '#3f2512')); box(0, 3, 0, 1.5, 9, .02, mat('#7a2a2a', .95, tex='noise', c2='#651f20', scale=40, bump=.3), bev=0); box(0, 3, 3.6, 3.4, 9, .1, wl, bev=0)
    for i, y in enumerate((1.5, 4)): 
        for s in (-1, 1): box(s * 1.53, y, 0, .06, 1.0, 2.3, mat('#1f5a48', .35, coat=.6)); sph(s * 1.46, y - .38, 1.1, .05, BR()); text(str(7 + i * 2 + (s > 0)), s * 1.49, y, 1.75, .26, BR(), (90, 0, -90 * s))
        sph(0, y + 1, 3.3, .14, mat('#ffd9a0', .4, emit=9)); bulb(0, y + 1, 3.0, 55)
    n = names(); c = mat('#cdb083', .8); lathe(0, 0, .1, [(0, 0), (.44, 0), (.4, .9), (.34, 1.3), (.16, 1.52), (0, 1.55)], c).scale = (1, .7, 1); sph(0, 0, 1.78, .21, mat('#5d4a3a', .8)); 
    for i in (-1, 1): cyl(i * .15, 0, 0, .09, .2, '#1c1a1a'); tube([(i * .3, 0, 1.45), (i * .48, 0, 1.0), (i * .44, -.05, .72)], .1, c)
    box(-.55, -.05, .35, .5, .16, .36, '#3a2216', bev=.04); group(since(n), (0, 5, 0), (0, 0, 0), 1.15); cam((.1, -3.3, 1.5), (0, 4, 1.45), 38, 2.8, (0, 4.8, 1.3))
@scene
def painting():
    room('#3c3430'); table('#5a3a24', '#3a2414'); redlady(-.1, .7, .06, .95); 
    for i in (-1, 1):
        n = names(); sk = mat('#e8b592', .5); sph(0, 0, 0, .2, sk, (.8, .55, 1)); 
        for k in range(4): tube([(-.12 + k * .08, -.02, .1), (-.12 + k * .085, -.08, .32)], .042, sk)
        tube([(0, 0, -.15), (i * 2, -1.2, -1.6)], .2, mat('#e8b23f', .9, tex='noise', c2='#c9952c', scale=40, bump=.5)); group(since(n), (-.1 + i * .82, .45, .72), (0, i * -28, 0))
    lit(170, 60); area(-.2, -2.5, 3, .6, 70, '#fff0d8', (-.1, .7, 1)); cam((-.1, -4.3, 1.5), (-.1, .5, .95), 50, 2.2, (-.1, .6, 1))
@scene
def museum():
    room('#5c2430', '#8a6a4a', '#6d4f32'); 
    for i, x in enumerate((-2.1, 0, 2.1)): 
        frame(x, 2.05, 1.6, 1.2, 1.5); 
        if x == 0: box(0, 2.1, 1.6, 1.2, .02, 1.5, mat('#33141b', .9), bev=0); text('?', 0, 2.05, 2.35, .7, '#c9973f', ext=.01)
        else: box(x, 2.1, 1.6, 1.2, .02, 1.5, mat(('#4a6a72', '', '#8a7a3a')[i], .7, tex='noise', c2=('#c9b07a', '', '#3f5a4a')[i], scale=2.2, bump=.5), bev=0)
        l = area(x, .6, 3.9, .4, 60, '#ffe0b0', (x, 2.1, 2.2))
    for x in (-1.2, 0, 1.2): cyl(x, .9, 0, .16, .04, BR()); cyl(x, .9, .04, .025, .85, BR()); sph(x, .9, .93, .055, BR())
    for x in (-.6, .6): tube([(x - .6, .9, .82), (x, .9, .6), (x + .6, .9, .82)], .035, mat('#8f1f2a', .8))
    lit(90, 40); cam((0, -5.4, 1.7), (0, 1.6, 1.7), 40, 4, (0, 2, 2))
@scene
def cables():
    room('#26344a'); table('#4a3a30', '#33261e'); box(-.1, .6, 0, 1.5, 1.0, .26, mat('#e8e6e0', .35, coat=.4), bev=.09)
    for i in range(3): cyl(-.7 + i * .6, .95, .2, .035, 1.0, mat('#d8d6d0', .4), (0, -12 + i * 12, 0))
    for i in range(5): sph(-.5 + i * .2, .11, .15, .028, mat('#6fffa0' if i != 2 else '#ff5a4a', .3, emit=9))
    for i, c in enumerate(('#d2693c', '#3f8f8a', '#e0b040', '#9a5a8a', '#e8e6e0')): random.seed(i + 3); tube([(-.6 + i * .25, 1.0, .12)] + [(random.uniform(-2, 2), random.uniform(-.8, .9), .05 + random.uniform(0, .25)) for _ in range(7)], .04, mat(c, .45))
    mug(1.4, 0, 0, '#d2693c', 1.2); lit(150, 150); cam((.2, -4.4, 2.1), (0, .3, .3), 48, 2.4, (0, .1, .2))
def reset_world(c, s): b = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); b.inputs[0].default_value = hexc(c); b.inputs[1].default_value = s
def street(storm=False):
    reset_world('#22345a' if not storm else '#3a4a66', .7); snow(24, 20); 
    for k, s in enumerate((-1, 1)):
        for i in range(5):
            c = ('#7a3a2e', '#3f5a52', '#8a6a42', '#54405c', '#6a2f30')[(i + k * 2) % 5]; y = i * 2.3; x = s * 3.4; hh = 3.6 + (i * 7 % 3) * .45; box(x, y, 0, 2.6, 2.2, hh, mat(c, .85, tex='noise', c2=c, scale=8, bump=.2), bev=.03); box(x, y, hh, 2.7, 2.3, .14, mat('#eef2fa', .8), bev=.05)
            for z in (.7, 2.1):
                for yy in (-.5, .5): box(x - s * 1.31, y + yy, z, .05, .5, .85, mat('#ff9a3c', .4, emit=1.6) if (i + int(z) + (yy > 0) + k) % 3 else mat('#16203a', .1, coat=1), bev=0); box(x - s * 1.33, y + yy, z - .07, .1, .62, .07, mat('#eef2fa', .8), bev=.01)
    for i in range(4): y = i * 2.8 - .8; cyl(-1.75, y, 0, .05, 2.6, mat('#1a2024', .4, .6)); sph(-1.75, y, 2.7, .14, mat('#ffdca8', .3, emit=14)); bulb(-1.75, y, 2.5, 60)
    for i, c in enumerate(('#8a2f2a', '#c9b08a')): 
        y = .4 + i * 2.6; box(1.45, y, .12, .85, 1.7, .42, mat(c, .25, coat=1), bev=.12); box(1.45, y + .1, .5, .72, .95, .36, mat('#1a2230', .1, coat=1), bev=.12); box(1.45, y + .1, .84, .7, .9, .1, mat('#eef2fa', .8), bev=.05)
    flakes(500 if storm else 260, (-3, 3), (-2.5, 8), (0, 5), .03 if storm else .018); area(0, -8, 6, 5, 200, '#9fb8ff', (0, 2, 1))
@scene
def snowstreet(): street(); cam((-.2, -6.5, 1.7), (.1, 3, 1.6), 38, 3, (0, 1.5, 1.5))
@scene
def storm(): street(True); box(0, -1.5, .1, 2.3, .06, .5, mat('#c9973f', .5), (0, -6, 0)); text('FERMÉ', 0, -1.55, .36, .4, '#1c1a1a', (90, -6, 0), .006); cam((.5, -6.8, 1.1), (0, 2, 1.4), 40, 3, (0, -1, .6))
@scene
def newspaper():
    room('#4a3a34'); table(); n = names(); p = mat('#e6dcc6', .9); box(0, 0, 0, 2.3, 1.6, .05, p, bev=.01); box(0, 0, .05, 2.28, .02, .004, '#bdb29a', bev=0)
    text('Le Journal du Plateau', 0, .62, .056, .2, '#211c18', (0, 0, 0), .001); text('Un tableau volé refait surface', 0, .38, .056, .125, '#211c18', (0, 0, 0), .001); box(-.6, -.2, .05, .9, .85, .006, mat('#8a8276', .8), bev=0); sph(-.68, -.25, .06, .22, '#7d1712', (1, 1.3, .06)); sph(-.65, .06, .06, .09, '#d9a886', (1, 1, .1))
    for c in (.17, .75):
        for i in range(13): box(c + .02, .12 - i * .062, .05, .48 - (i % 4 == 3) * .15, .02, .003, '#5a5248', bev=0)
    group(since(n), (-.05, .1, 0), (0, 0, 7)); mug(1.45, .5, 0, '#a63a3a', 1.2); n = names(); g = BR()
    for i in (-1, 1): tor(i * .22, 0, .2, .18, .018, g, (75, 0, 0))
    tube([(-.04, 0, .22), (.04, 0, .22)], .016, g); group(since(n), (.75, -.75, .02), (0, 0, -20), 1.1); lit(280, 70, (0, 0, 0)); cam((-.1, -3.3, 3.0), (.05, .0, 0), 46, 3, (0, -.1, 0))
@scene
def attic():
    w = wood('#6a4a30', '#4a3018', .7); box(0, 0, -.1, 9, 9, .1, w); box(-2.3, .6, .0, .12, 7, 4.6, w, (0, 38, 0)); box(2.3, .6, .0, .12, 7, 4.6, w, (0, -38, 0)); box(0, 3, 0, 9, .1, 5, w, bev=0)
    box(0, 2.9, 1.7, 1.1, .1, 1.1, mat('#efe6d8', .5)); box(0, 2.85, 1.78, .94, .06, .94, mat('#1a2c52', .1, coat=1, emit=.6), bev=0); box(0, 2.8, 1.78, .04, .05, .94, '#efe6d8', bev=0); box(0, 2.8, 2.23, .94, .05, .04, '#efe6d8', bev=0)
    box(-.75, 1.1, 0, 1.9, 1.1, .28, mat('#d8cbb4', .9), bev=.1); box(-.6, 1.05, .22, 1.7, 1.16, .16, mat('#3f7f78', .95, tex='noise', c2='#357069', scale=14, bump=.6), bev=.07); box(-1.45, 1.1, .26, .42, .7, .2, mat('#f0e8da', .9), bev=.09)
    random.seed(2)
    for i in range(9): box(1.35 + random.uniform(-.05, .05), .9, i * .11, .62, .46, .1, mat(('#7a2f2a', '#2f5a63', '#c49a4a', '#4a3a5a', '#5a6a3a')[i % 5], .7), (0, 0, random.uniform(-14, 14)), .015)
    carton(.75, .1, 0, 15, .55); cat(.15, .05, 0, 20, .7); lathe(1.35, .9, .99, [(0, 0), (.16, 0), (.18, .04), (.04, .09), (.04, .3)], BR()); sph(1.35, .9, 1.42, .15, mat('#ffcf8a', .4, emit=9)); bulb(1.2, .5, 1.5, 85); area(0, 2.4, 2.4, .8, 30, '#7fa0ff', (0, 0, 0)); area(0, -4, 3, 2, 60, '#ffb070', (0, 1, .5)); cam((-.1, -4.4, 1.7), (.1, 1, .95), 38, 2.8, (.2, .5, .6))
@scene
def voicemail():
    room('#2a3a34'); table(); r = mat('#8f2a24', .22, coat=1); box(0, .5, 0, 1.5, 1.15, .3, r, bev=.12); box(0, .62, .28, 1.1, .7, .28, r, bev=.12)
    n = names(); cyl(0, 0, 0, .36, .06, mat('#efe6d6', .3)); cyl(0, 0, .06, .13, .02, r)
    for i in range(10): a = i * math.tau / 12 - .6; sph(.26 * math.cos(a), .26 * math.sin(a), .062, .05, mat('#2a1a16', .3), (1, 1, .3))
    group(since(n), (0, -.02, .3), (62, 0, 0), .95)
    tube([(-.8, .72, .75), (-.75, .72, .9), (0, .72, .95), (.75, .72, .9), (.8, .72, .75)], .1, r); 
    for i in (-1, 1): cyl(i * .8, .72, .6, .2, .16, r, bev=.05)
    tube([(.72, .8, .1)] + [(.95 + .08 * math.cos(i), .4 - i * .03, .08 + .06 * math.sin(i)) for i in range(40)], .02, '#1c1614'); box(-1.45, .2, 0, .75, .8, .2, mat('#2c2c30', .4), bev=.05); sph(-1.6, -.1, .22, .04, mat('#ff4a3a', .3, emit=14)); bulb(-1.6, -.3, .4, 4, '#ff5a40'); lit(200, 90); cam((-.3, -4.2, 1.9), (-.15, .4, .4), 50, 2.4, (0, .1, .4))
# shop objects on a plinth
def plinth(bg='#24473c'):
    box(0, 2.4, -2, 12, .1, 9, mat(bg, .9, tex='noise', c2=bg, scale=3), bev=0); cyl(0, 0, -.5, 1.3, .5, wood('#7a4f2e', '#54321a'), bev=.05, v=96); cyl(0, 0, 0, 1.18, .02, mat('#7a2430', .95, tex='noise', c2='#68202a', scale=50, bump=.3), bev=0, v=96)
    area(-2.8, -3, 3.6, 1.4, 260, '#ffd8ac', (0, 0, .7)); area(3.2, -2, 2.2, 1.4, 110, '#8fb8ff', (0, 0, .7)); area(.5, 2, 3, 1, 90, '#ffc27a', (0, 0, .8)); cam((0, -6.4, 1.9), (0, 0, .72), 62)
@scene
def o_lamp():
    plinth(); lathe(0, 0, .02, [(0, 0), (.42, 0), (.44, .08), (.16, .16), (.1, .3), (.17, .5), (.2, .7), (.08, .9), (.05, 1.05)], BR()); lathe(0, 0, .9, [(.62, 0), (.34, .62), (.33, .62), (.6, .01)], mat('#e3b56a', .7, emit=.9)); bulb(0, 0, 1.1, 14); tube([(.12, -.4, .06), (.2, -.36, .13), (.16, -.2, .2)], .008, '#1a120a', smooth=False)
@scene
def o_typewriter():
    plinth(); m = mat('#2f6a66', .3, coat=.7); k = mat('#efe6d6', .3); box(0, .1, .02, 1.6, 1.15, .26, m, bev=.09); box(0, .38, .2, 1.5, .55, .34, m, bev=.12); cyl(0, .48, .58, .12, 1.7, mat('#1a1a1c', .5), (0, 90, 0)).location.z = .64
    for i in (-1, 1): cyl(i * .92, .48, .56, .15, .1, mat('#1a1a1c', .4), (0, 90, 0)).location.z = .64
    box(0, .55, .66, 1.1, .012, .85, '#f2ead9', (-10, 0, 0), 0)
    for i in range(3): box(-.05, .42 - 0.02 * i, 1.32 - i * .11, .8 - i * .2, .014, .025, '#3a322a', (-10, 0, 0), 0)
    for r in range(4):
        for c in range(10):
            if (r, c) != (2, 4): cyl(-.63 + c * .135 + r * .03, -.02 - r * .125, .29 - r * .035, .05, .06, k, bev=.012)
@scene
def o_skates():
    plinth()
    for i in (-1, 1):
        n = names(); w = mat('#ece4d6', .45); lathe(0, .2, .32, [(0, 0), (.27, 0), (.25, .3), (.28, .72), (.25, .72), (.2, .3), (0, .2)], w); sph(0, -.22, .42, .27, w, (.95, 1.75, .72)); box(0, -.05, .24, .3, 1.15, .06, '#5a2f1c', bev=.02); box(0, -.05, .04, .025, 1.3, .16, mat('#cfd5da', .12, 1), bev=.01)
        for y in (-.4, .25): box(0, y, .14, .09, .12, .12, mat('#cfd5da', .15, 1), bev=.02)
        for k in range(5): tube([(-.12, -.12 + k * .02, .56 + k * .1), (.12, -.1 + k * .02, .62 + k * .1)], .02, mat('#b9302a', .7))
        tor(0, .2, 1.03, .26, .05, mat('#d9c9a8', .95, tex='noise', c2='#c9b890', scale=30, bump=.7)); group(since(n), (i * .4, .05, 0), (0, 0, -38 + i * 14), 1)
@scene
def o_clock():
    plinth(); w = wood('#7a4a26', '#4f2c12', .3); box(0, .1, .02, 1.35, .6, .16, w, bev=.04); box(0, .1, .18, 1.05, .5, .8, w, bev=.04); cyl(0, .1, .74, .525, .5, w, (90, 0, 0), bev=.03).location.z = .98
    cyl(0, 0, 0, .4, .06, mat('#f2ead8', .4), (90, 0, 0)).location = (0, -.17, .95); tor(0, -.2, .95, .41, .035, BR(), (90, 0, 0))
    for i in range(12): a = i * math.tau / 12; box(.32 * math.sin(a), -.205, .95 + .32 * math.cos(a) - .025, .022, .01, .05, '#1c1612', (0, math.degrees(a), 0), 0)
    tube([(0, -.22, .95), (-.13, -.22, 1.1)], .016, '#1c1612', smooth=False); tube([(0, -.22, .95), (.04, -.22, 1.24)], .011, '#1c1612', smooth=False); sph(0, -.22, .95, .03, BR()); sph(0, .1, 1.56, .08, BR())
    for i in (-1, 1): sph(i * .55, .1, .06, .07, BR())
@scene
def o_vase():
    plinth(); m = mat('#eef0ee', .1, coat=1); b = mat('#2a4a8f', .15, coat=1); lathe(0, 0, .02, [(0, 0), (.3, 0), (.32, .05), (.5, .45), (.52, .72), (.36, 1.05), (.17, 1.2), (.16, 1.34), (.27, 1.48), (.25, 1.48), (.13, 1.34)], m, 96)
    for z, r in ((.14, .365), (1.1, .33), (1.28, .172)): tor(0, 0, z, r, .018, b)
    for i in range(9):
        a = i * math.tau / 9
        for k in range(6): c = k * math.tau / 6; aa = a + .15 * math.cos(c); sph(.525 * math.sin(aa), -.525 * math.cos(aa), .66 + .08 * math.sin(c), .042, b)
        sph(.53 * math.sin(a), -.53 * math.cos(a), .66, .035, '#c9973f')
@scene
def o_bear():
    plinth(); f = mat('#b98550', .95, tex='noise', c2='#a06f3e', scale=45, bump=.9); l = mat('#e0c098', .95, tex='noise', c2='#d0ac80', scale=45, bump=.7); sph(0, .05, .48, .43, f, (1, .85, 1.1)); sph(0, -.24, .46, .27, l, (1, .5, 1.1)); sph(0, 0, 1.12, .36, f, (1.05, .95, .95)); sph(0, -.29, 1.04, .16, l, (1.1, .8, .8)); sph(0, -.42, 1.09, .05, '#22140e', (1.3, .8, .8))
    for i in (-1, 1): sph(i * .28, .02, 1.42, .13, f); sph(i * .28, -.08, 1.42, .08, l); sph(i * .46, -.12, .62, .15, f, (.85, .9, 1.7), (0, i * 28, 0)); sph(i * .3, -.42, .17, .18, f, (1, 1.45, .95)); sph(i * .3, -.67, .18, .11, l, (1, .3, 1))
    sph(-.14, -.32, 1.2, .045, mat('#15100e', .1, coat=1)); cyl(.14, -.36, 1.16, .06, .025, mat('#3f7fa0', .3), (90, 0, 0)); tube([(-.08, -.4, .97), (0, -.43, .95), (.08, -.4, .97)], .012, '#22140e')
    for i in (-1, 1): sph(i * .13, -.32, .82, .1, '#b9302a', (1.2, .5, .8))
    sph(0, -.35, .82, .05, '#8f1f1a')
@scene
def o_camera():
    plinth(); b = mat('#1d1d20', .75, tex='noise', c2='#141416', scale=60, bump=.6); s = mat('#c8ccd0', .22, 1); box(0, 0, .16, 1.55, .5, .62, b, bev=.1); box(0, 0, .74, 1.55, .5, .2, s, bev=.08); box(0, 0, .9, .55, .44, .2, s, bev=.07); box(0, 0, .1, 1.55, .5, .1, s, bev=.04)
    for r, d, m in ((.36, .3, s), (.33, .42, b), (.28, .5, s)): cyl(0, -.25 - d / 2, 0, r, d, m, (90, 0, 0), bev=.02).location = (0, -.25 - d / 2, .5)
    sph(0, -.72, .5, .23, mat('#26304a', .03, coat=1), (1, .3, 1)); cyl(.55, 0, .94, .11, .1, s); cyl(-.5, 0, .94, .14, .07, s); sph(-.55, -.25, .84, .05, mat('#e8c27a', .1, coat=1), (1.4, .4, 1)); tube([(-.8, 0, .8), (-1.1, -.3, .3), (-.9, -.8, .05), (-.2, -.95, .04), (.6, -.9, .04), (1.05, -.4, .3), (.8, 0, .8)], .04, '#5b3420')
@scene
def o_cane():
    plinth(); n = names(); cyl(0, 0, 0, .05, 1.9, wood('#4a2c18', '#2c180c', .2), bev=0); cyl(0, 0, 1.86, .062, .1, BR()); g = mat('#d9b45a', .18, 1); sph(0, 0, 2.08, .16, g); sph(0, -.14, 2.05, .07, g, (1, 1.6, .7)); 
    for i in (-1, 1): cyl(i * .08, 0, 2.17, .05, .13, g, r2=.01)
    cyl(0, 0, -.02, .056, .1, BR()); group(since(n), (-.5, 0, .05), (0, 22, 0), .86); n = names(); g = BR(); tor(0, 0, 0, .13, .03, g); cyl(0, 0, 0, .028, .5, g, (90, 0, 0)).location = (0, -.38, 0)
    for y in (-.5, -.6): box(.06, y, -.02, .12, .05, .04, g, bev=.01)
    group(since(n), (.05, -.45, .06), (0, 0, 35), 1)
@scene
def icon():
    """D whose counter is a lit doorway: somebody has just left."""
    reset_world('#0b1512', .3); g = mat('#1c5a47', .22, coat=1); box(0, 1.2, -4, 12, .1, 9, mat('#123229', .8, tex='brick', c2='#0f2a22', scale=1.6, bump=.7), bev=0)
    def dshape(w, h, r, y, d, m, off=0, bev=.05):
        c = D.curves.new('d', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = d; c.bevel_depth = bev; c.bevel_resolution = 4
        def sp(x0, x1, z0, z1, rr):
            pts = [(x0, z0)] + [(x1 - rr + rr * math.sin(a), (z0 + z1) / 2 - (z1 - z0) / 2 * math.cos(a)) for a in [i * math.pi / 32 for i in range(33)]] + [(x0, z1)]
            s = c.splines.new('POLY'); s.points.add(len(pts) - 1); s.use_cyclic_u = True
            for p, q in zip(s.points, pts): p.co = (q[0], q[1], 0, 1)
        sp(-1.15, 1.25, -1.45, 1.45, 1.35)
        if off: sp(-.45, .62, -.85, .85, .8)
        o = D.objects.new('d', c); bpy.context.collection.objects.link(o); o.rotation_euler = (math.pi / 2, 0, 0); o.location.y = y; c.materials.append(m); return o
    dshape(0, 0, 0, 0, .28, g, 1); box(.1, .36, -.95, 1.5, .02, 1.9, mat('#ffb050', .5, emit=2.6), bev=0); bulb(.1, 0, 0, 90, '#ffb45e')
    n = names(); cat(0, 0, 0, 0, 1); group(since(n), (.08, .02, -.82), (0, 0, 150), .66)
    area(-3.5, -4, 4, 2, 330, '#ffe0c0', (0, 0, 0)); area(4, -3, -1, 2, 90, '#8fd0ff', (0, 0, 0)); cam((0, -9, 0), (0.05, 0, 0), 62)
@scene
def neon():
    """The title as an old street sign, with one dead letter."""
    reset_world('#0a1020', .3); box(0, .6, -4, 14, .1, 10, mat('#5a2c24', .85, tex='brick', c2='#46211b', scale=2.2, bump=.8), bev=0)
    import itertools; x = -2.55; f = D.fonts.load('/home/user/vu/build/b700.ttf', check_existing=True)
    c = D.curves.new('t', 'FONT'); c.font = f; c.size = 1.25; adv = {'D': .66, 'i': .3, 's': .53, 'p': .62, 'a': .57, 'r': .42, 'u': .62, 'e': .58}
    for i, ch in enumerate('Disparue'):
        o = text(ch, 0, .28, 0, 1.25, mat('#ff8a4a', .3, emit=5) if ch != 'a' else mat('#6a6460', .5), ext=.03, bev=.012, align='LEFT'); bpy.context.view_layer.update(); w = o.dimensions.x; o.location = (x - o.bound_box[0][0], .28, 0); 
        if ch != 'a': bulb(x + w / 2, -.05, 0, 9, '#ff8a4a', .2)
        x += w + .085
    for px in (-2.2, 0, 2.2): tube([(px, .55, .9), (px, .3, .75)], .02, '#1c1c1e')
    flakes(90, (-4, 4), (-3, 0), (-2, 2.6), .016); area(-3, -5, 4, 2, 50, '#8fb0ff', (0, 0, 0)); cam((0, -9.5, -.1), (0, .3, .05), 60)
if __name__ == '__main__':
    for k in sys.argv[1:] or S:
        r = {'icon': (1024, 1024), 'neon': (1080, 540)}.get(k, (800, 800) if k.startswith('o_') else (1080, 1080))
        reset(*r, 40, '#1a1c26', .4); S[k](); save(k)
