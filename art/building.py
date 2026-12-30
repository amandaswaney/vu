import sys; sys.path.insert(0, '/home/user/vu/art')
from kit import *
import math, random
def window(x, z, lit, w=.62, h=1.0, curtain='#d9b38a', person=False, y=0):
    fr = mat('#efe6d8', .5)
    box(x, y - .02, z, w + .16, .14, h + .16, fr, bev=.02)
    if lit:
        box(x, y - .08, z + .08, w, .04, h, mat('#ff9a3c', .4, emit=1.15), bev=0)
        cu = mat(curtain, .9, emit=.12)
        for s in (-1, 1): box(x + s * w * .38, y - .105, z + .08, w * .22, .03, h, cu, bev=.01)
        if person: sph(x + .02, y - .11, z + .52, .1, '#1a1210', (1, .2, 1.1)); sph(x + .02, y - .11, z + .2, .19, '#1a1210', (1, .2, 1.2))
    else: box(x, y - .08, z + .08, w, .04, h, mat('#141c2b', .12, coat=1), bev=0)
    box(x, y - .12, z + .08, .035, .03, h, fr, bev=0); box(x, y - .12, z + .08 + h * .55, w, .03, .035, fr, bev=0)
    box(x, y - .1, z - .02, w + .3, .26, .09, mat('#b9ad9c', .8), bev=.02); box(x, y - .1, z + .065, w + .26, .22, .06, mat('#eef2fa', .8), bev=.03)
def build(st, w=1080, h=1620, samples=40, hero=False):
    reset(w, h, samples, '#12203a', .55)
    clean = st >= 7
    br = mat('#8c4130' if clean else '#6a3a30', .85, tex='brick', c2='#6e2f24' if clean else '#533028', scale=3.4, bump=.6)
    stone = mat('#b7a792' if clean else '#8b8175', .8, tex='noise', c2='#a08f7b' if clean else '#756c62', scale=12)
    # body, 5.2 wide, 7.4 high
    box(0, 1.6, 0, 5.2, 3.2, 7.2, br, bev=.03); box(0, -.02, 0, 5.3, .2, 2.05, stone, bev=.02)
    box(0, -.06, 2.0, 5.5, .4, .16, stone, bev=.03); box(0, 1.5, 7.15, 5.6, 3.6, .2, stone, bev=.04); box(0, 1.5, 7.34, 5.5, 3.5, .1, mat('#eef2fa', .8), bev=.05)
    for i in range(14): box(-2.5 + i * .385, -.2, 6.95, .12, .2, .2, stone, bev=.02)
    # attic (number 10)
    box(0, 1.7, 7.4, 2.5, 2.2, 1.15, mat('#3c4a52', .6, tex='noise', c2='#2f3b42', scale=9), bev=.05); box(0, 1.7, 8.55, 2.7, 2.4, .12, mat('#eef2fa', .8), bev=.05)
    window(0, 7.5, True, .6, .75, '#c98a6a', st >= 9, y=.62)
    box(1.9, 2.0, 7.3, .5, .5, 1.3, br); box(1.9, 2.0, 8.6, .62, .62, .1, stone)
    # upper windows
    cur = ['#d9b38a', '#a7c0a0', '#d98a7a', '#c9b4d8', '#e0c070', '#90b4c4']
    for r, z in enumerate((2.75, 4.95)):
        for c, x in enumerate((-1.75, 0, 1.75)):
            lit = (r == 0 and st >= 2) or (r == 1 and st >= 6) or (r == 0 and c == 0)
            window(x, z, lit, .72, 1.25, cur[r * 3 + c], lit and (c + r) % 2 == 0)
            if st >= 8:
                box(x, -.24, z - .02, .8, .2, .16, mat('#5b3420', .8), bev=.02)
                for i in range(9): sph(x - .36 + i * .09, -.25, z + .2 + random.uniform(-.02, .04), .07, mat('#2f5a3a', .8))
                for i in range(5): sph(x - .3 + i * .15, -.32, z + .22, .032, mat('#d8413a', .3, emit=.3))
    # shop window
    box(-.95, -.12, .3, 2.7, .14, 1.45, mat('#20493c' if st >= 3 else '#3d4642', .4, coat=.5), bev=.03)
    if st >= 4:
        box(-.95, -.15, .42, 2.44, .1, 1.2, mat('#c97a35', .6, emit=.45), bev=0)
        for x, hh, c in ((-1.95, .5, '#7a4a2a'), (-1.5, .75, '#2c5a63'), (-1.0, .4, '#a5433a'), (-.55, .62, '#5a3a24'), (-.1, .5, '#b28a3c')):
            if hh > .6: lathe(x, -.23, .42, [(0, 0), (.12, 0), (.17, .15), (.15, .3), (.06, .42), (.09, .5), (.07, .5)], mat(c, .25, coat=1))
            else: box(x, -.23, .42, .28, .1, hh, mat(c, .4), bev=.03)
        bulb(-.95, -.7, 1.3, 26)
    else: box(-.95, -.15, .42, 2.44, .1, 1.2, mat('#10161f', .15, coat=1), bev=0)
    for x in (-1.35, -.53): box(x, -.2, .42, .04, .06, 1.2, mat('#20493c' if st >= 3 else '#3d4642', .4), bev=0)
    # sign
    box(-.95, -.2, 1.72, 2.8, .16, .36, mat('#1b4437' if st >= 3 else '#4a4a46', .35, coat=.6), (0, 0 if st >= 3 else 3, 0), bev=.03)
    text('BROCANTE', -.95, -.3, 1.9, .3, mat('#ffd08a', .3, emit=4) if st >= 3 else mat('#77736a', .8), rot=(90, 0 if st >= 3 else 3, 0), ext=.012)
    if st >= 3:
        for x in (-1.9, 0): tube([(x, -.25, 2.3), (x, -.55, 2.35), (x, -.6, 2.2)], .02, mat('#b28a3c', .3, 1)); bulb(x, -.6, 2.12, 9)
    # door
    dc = '#1f6a52' if st >= 1 else '#54483f'
    box(1.55, -.1, 0, 1.05, .2, 1.9, stone, bev=.03); box(1.55, -.18, .06, .8, .1, 1.7, mat(dc, .28 if st >= 1 else .8, coat=.8 if st >= 1 else 0), bev=.02)
    for z in (.2, .95): box(1.55, -.24, z, .56, .04, .62, mat(dc, .28 if st >= 1 else .8, coat=.8 if st >= 1 else 0), bev=.02)
    sph(1.83, -.28, .9, .045, mat('#d9a441', .2, 1))
    if st >= 1:
        lathe(1.55, -.5, 2.12, [(0, .28), (.05, .27), (.2, .05), (.18, .04), (0, .1)], mat('#b28a3c', .3, 1)); sph(1.55, -.5, 2.13, .06, mat('#ffd9a0', .3, emit=14)); bulb(1.55, -.6, 2.02, 30)
        tor(1.55, -.29, 1.42, .16, .05, mat('#2f5a3a', .8, tex='noise', c2='#1e3f29', scale=20, bump=.6), (90, 0, 0)); sph(1.55, -.34, 1.27, .045, '#c0392b')
    # spiral stair on the right side
    iron = mat('#1c2126' if st >= 5 else '#4d3a30', .45, .6)
    n = 26
    for i in range(n):
        a = -90 + i * 11; z = .1 + i * .172; r = math.radians(a); cx, cy = 3.12, -.35
        box(cx + .38 * math.cos(r), cy + .38 * math.sin(r), z, .75, .24, .035, iron, (0, 0, a), .005)
        if not (st < 5 and 9 < i < 15):
            x, y = cx + .74 * math.cos(r), cy + .74 * math.sin(r); cyl(x, y, z, .012, .5, iron, bev=0, v=10)
            if st >= 5 and i % 2 == 0: sph(x, y, z + .55, .035, mat('#ffcf8a', .3, emit=9))
    cyl(3.12, -.35, 0, .05, 4.9, iron)
    if st >= 5:
        tube([(3.12 + .74 * math.cos(math.radians(-90 + i * 11)), -.35 + .74 * math.sin(math.radians(-90 + i * 11)), .6 + i * .172) for i in range(n)], .02, iron); bulb(3.3, -1.0, 2.2, 14)
    box(2.85, .1, 4.72, .8, 1.3, .08, iron)
    # street
    snow(26, 16, -3.5); box(0, -1.35, -.02, 9, 1.0, .1, mat('#8d95a5', .9, tex='noise', c2='#747c8c', scale=30), bev=.02)
    if st < 1:
        for x, r in ((1.3, .4), (1.9, .32), (-.4, .5), (-1.6, .42)): sph(x, -.55, .02, r, mat('#e6ecf6', .8), (1.3, .8, .7))
    # lamp post and tree
    cyl(-3.3, -1.9, 0, .07, 3.6, mat('#1a2024', .4, .6), r2=.045); tube([(-3.3, -1.9, 3.55), (-3.3, -1.9, 3.95), (-2.95, -1.9, 3.95), (-2.85, -1.9, 3.75)], .035, mat('#1a2024', .4, .6))
    sph(-2.85, -1.9, 3.62, .13, mat('#ffdca8', .3, emit=16)); bulb(-2.85, -1.9, 3.4, 230, r=.15)
    random.seed(9)
    def branch(p, d, l, r, k):
        q = [p[i] + d[i] * l for i in range(3)]; tube([p, [(p[i] + q[i]) / 2 + random.uniform(-.04, .04) for i in range(3)], q], r, mat('#2b2320', .9))
        if k:
            for _ in range(3): branch(q, [d[0] * .6 + random.uniform(-.7, .7), d[1] * .6 + random.uniform(-.4, .4), abs(d[2]) * .8 + random.uniform(0, .25)], l * .68, r * .6, k - 1)
    branch((-3.9, -.3, 0), (0.02, 0, 1), 1.9, .1, 3)
    if st >= 8:
        for i in range(5): cyl(-2.75, -1.0, .1 + i * .3, .5 - i * .09, .42, mat('#24503a', .9, tex='noise', c2='#183828', scale=14, bump=.8), r2=.04)
        for i in range(34): a = i * 2.4; z = .25 + i * .043; rr = .5 - i * .0135; sph(-2.75 + rr * math.cos(a), -1.0 + rr * math.sin(a), z, .03, mat(('#ffcf8a', '#ff7a5a', '#9fd8c8')[i % 3], .3, emit=6))
        cyl(-2.75, -1, 0, .08, .2, '#4a3020')
    if st >= 10:
        box(.35, -.95, .3, 1.1, .36, .06, mat('#7a4a2a', .5)); box(.35, -.8, .42, 1.1, .05, .4, mat('#7a4a2a', .5))
        for x in (-.1, .8): box(x, -.95, 0, .06, .34, .32, mat('#1a2024', .4, .6))
        cat(.3, -.98, .36, 20, .55)
        for i in range(27):
            x = -2.6 + i * .2; sph(x, -.36, 6.85 - .22 * abs(math.sin(i * .5)), .04, mat(('#ffcf8a', '#ffe6bf')[i % 2], .3, emit=10))
    flakes(260, (-5, 5), (-6, -.6), (0, 10))
    area(-6, -9, 9, 5, 420, '#8fb0ff', (0, 0, 4)); area(7, -5, 7, 4, 160, '#b59cff', (0, 0, 3)); area(0, -8, 1.5, 4, 60, '#ffd0a0', (0, 0, 2))
    if hero: cam((-.2, -21, 3.4), (.1, 0, 4.35), 60)
    else: cam((-3.2, -19.5, 4.6), (.05, .3, 4.35), 58, 2.2, (0, -.2, 3))
if __name__ == '__main__':
    for a in sys.argv[1:]: build(int(a)); save(f'b{a}')
