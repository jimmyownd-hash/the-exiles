# Chapter 2's own things (exec'd by props_wild.py before GATE): the big landmarks of the three countries and what stands round them.
# The big ones are walked round and looked up at; a looker stands at -y.
def ice(seed=95, base=(150, 196, 220)):
    n = noise(256, 256, 40, 26, seed); m = noise(256, 256, 7, 60, seed + 1); im = np.array(base, np.float32) * (.62 + .5 * n + .22 * m)[..., None]; g = random.Random(seed)
    for _ in range(26):
        x, y = g.randrange(256), g.randrange(256); pts = [(x, y)]
        for _k in range(5): x += g.randrange(-26, 27); y += g.randrange(4, 34); pts.append((x, y))
        cv2.polylines(im, [np.array(pts, np.int32)], False, (226, 240, 248), 1, cv2.LINE_AA)
    return im
def strata(seed=96):
    y = np.arange(256)[:, None] + 14 * noise(256, 256, 60, 60, seed); b = noise(256, 256, 400, 9, seed + 1); v = .5 + .5 * np.sin(y / 256 * 2 * np.pi * 5 + 5 * b); return (np.array((176, 92, 56), np.float32) * (1 - v)[..., None] + np.array((214, 142, 92), np.float32) * v[..., None]) * (.6 + .55 * noise(256, 256, 14, 8, seed + 2))[..., None]
def cap(seed=97):
    im = np.array((188, 44, 34), np.float32) * (.7 + .4 * noise(256, 256, 30, 30, seed))[..., None]; g = random.Random(seed)
    for _ in range(30): cv2.circle(im, (g.randrange(256), g.randrange(256)), g.randrange(5, 15), (238, 226, 202), -1, cv2.LINE_AA)
    return im
T.update({'ice': ice, 'strata': strata, 'cap': cap, 'gill': lambda: lin(128, 128, (222, 204, 168), 98, 3, 70, .5), 'oldbark': lambda: lin(256, 256, (112, 88, 66), 99, 7, 80, 1.0), 'rose': lambda: np.array((176, 40, 44), np.float32) * (.42 + .95 * noise(256, 256, 9, 9, 100))[..., None], 'pink': lambda: np.array((206, 112, 140), np.float32) * (.45 + .85 * noise(256, 256, 9, 9, 101))[..., None],
          'black_stone': lambda: P['stone'](256, 256, 102, (52, 50, 60)), 'white_stone': lambda: P['stone'](256, 256, 103, (222, 216, 204)), 'slate': lambda: planks(256, 256, 104, (70, 74, 92), 8), 'lampblue': lambda: np.array((120, 190, 255), np.float32) * (.7 + .5 * noise(64, 64, 9, 9, 105))[..., None]})
EMIT['lampblue'] = (.45, .75, 1.0)
def tube(mat, pts, rs, n=10, tile=110, close=True):   # a bent tube through points, with a radius at each
    rings = []; pu = None
    for k, p in enumerate(pts):
        a = V(*pts[max(k - 1, 0)]); b = V(*pts[min(k + 1, len(pts) - 1)]); d = b - a; d = d / np.linalg.norm(d); u = np.cross(d, V(0, 0, 1) if abs(d[2]) < .9 else V(1, 0, 0)) if pu is None else pu - d * (pu @ d); u = u / np.linalg.norm(u); v = np.cross(d, u); pu = u
        rings.append([V(*p) + rs[k] * (math.cos(2 * math.pi * i / n) * u + math.sin(2 * math.pi * i / n) * v) for i in range(n)])
    for k in range(len(pts) - 1):
        c = (V(*pts[k]) + V(*pts[k + 1])) / 2
        for i in range(n): j = (i + 1) % n; q = [rings[k][i], rings[k][j], rings[k + 1][j], rings[k + 1][i]]; face('m', mat, q, sum(q) / 4 - c, None, tile)
    if close:
        for r, s in ((rings[0], -1), (rings[-1], 1)): face('m', mat, r, s * (V(*pts[-1 if s > 0 else 1]) - V(*pts[-2 if s > 0 else 0])), None, tile)
def leaves(mats, x, y, z, r, seed, k=9, flat=.62):   # a crown: many small lumps on a ball
    g = random.Random(seed)
    for i in range(k):
        a = g.uniform(0, 6.283); u = g.uniform(-.35, 1); q = math.sqrt(max(0, 1 - u * u)) * r * .66; s = r * g.uniform(.38, .56); lump(g.choice(mats), x + q * math.cos(a), y + q * math.sin(a), z + u * r * flat * .7 - s * .4, s, s, s * .85, seed * 31 + i, 8, 120); bx, by, bz = x + q * math.cos(a), y + q * math.sin(a), z + u * r * flat * .7 - s * .4; m_ = mats[i % len(mats)]
        for t in range(8): a0, a1 = 2 * math.pi * t / 8, 2 * math.pi * (t + 1) / 8; face('m', m_, [V(bx + s * math.cos(a0), by + s * math.sin(a0), bz), V(bx + s * math.cos(a1), by + s * math.sin(a1), bz), V(bx, by, bz - s * .34)], V(math.cos(a0) * .4, math.sin(a0) * .4, -1), None, 120)
@prop()
def greattree():   # as high as a castle; a door between the roots, a stair of shelf fungus round it, lamps in the boughs
    g = random.Random(4); H0 = 2300
    tube('oldbark', [(0, 0, -60), (0, 0, 60), (12, -8, 380), (-20, 16, 900), (10, 20, 1500), (0, 0, H0 - 260)], [330, 262, 214, 186, 150, 96], 16, 300)
    for i in range(9):
        a = 2 * math.pi * i / 9 + .35 + g.uniform(-.12, .12)
        if abs((a + math.pi / 2 + math.pi) % (2 * math.pi) - math.pi) < .30: continue      # not across the door
        L = g.uniform(430, 600); c, s = math.cos(a), math.sin(a); tube('oldbark', [(150 * c, 150 * s, 300), (270 * c, 270 * s, 128), (400 * c, 400 * s, 44), (L * c, L * s, -50)], [96, 84, 56, 26], 7, 200)
    k = 0
    for z, m, L, r in ((980, 5, 620, 330), (1320, 6, 760, 390), (1700, 6, 640, 380), (2060, 5, 420, 330)):
        for i in range(m):
            a = 2 * math.pi * (i + (.5 if k % 2 else 0)) / m + g.uniform(-.2, .2); l = L * g.uniform(.82, 1.1); c, s = math.cos(a), math.sin(a); up = g.uniform(120, 260)
            tube('oldbark', [(90 * c, 90 * s, z), (l * .5 * c, l * .5 * s, z + up * .35), (l * c, l * s, z + up)], [66, 44, 20], 6, 180); leaves(('rose', 'rose', 'pink'), l * c, l * s, z + up + 40, r, 40 + k * 7 + i, 8)
            if i % 2 == 0: beamx('dark', (l * .62 * c, l * .62 * s, z + up * .5), (l * .62 * c, l * .62 * s, z + up * .5 - 190), 2.4); drum('m', 'lampblue', l * .62 * c, l * .62 * s, z + up * .5 - 226, [(0, 9), (10, 17), (26, 17), (38, 6)], n=8)
        k += 1
    leaves(('rose', 'pink', 'rose'), 0, 0, H0 - 60, 470, 9, 14)
    # the door, in a pointed frame of root
    hexa('m', 'dark', [(-58, -292, -20), (58, -292, -20), (58, -200, -20), (-58, -200, -20), (-58, -268, 196), (58, -268, 196), (58, -200, 196), (-58, -200, 196)], 120)
    for s in (-1, 1): tube('oldbark', [(s * 78, -300, -40), (s * 74, -290, 110), (s * 46, -276, 214), (0, -264, 262)], [24, 19, 15, 11], 7, 90)
    drum('m', 'brass', 36, -290, 84, [(0, 5), (5, 7), (10, 5)], n=8)
    for i in range(22):   # the stair
        a = -.9 + i * .33; z = 70 + i * 44; R = 252 - z * .062; c, s = math.cos(a), math.sin(a); lump('gill', (R + 34) * c, (R + 34) * s, z, 62, 62, 16, 900 + i, 9, 80)
    COL['greattree'] = [(-235, 235, -235, 235, -60, 1500)]
def _mush(x, y, h, r, R, seed, door=False, m='cap'):
    g = random.Random(seed); tx, ty = x + g.uniform(-20, 20), y + g.uniform(-12, 12); tube('gill', [(x, y, -30), (x, y, h * .3), ((x + tx) / 2, (y + ty) / 2, h * .7), (tx, ty, h)], [r * 1.18, r, r * .82, r * .7], 11, 120)
    rings = [(R * .30, -R * .16), (R * .98, -R * .18), (R, 0), (R * .86, R * .28), (R * .52, R * .48), (R * .16, R * .56)]
    n = 14; P3 = [[V(tx + q * math.cos(2 * math.pi * i / n), ty + q * math.sin(2 * math.pi * i / n), h + z) for i in range(n)] for q, z in rings]; mid = V(tx, ty, h)
    for k in range(5):
        for i in range(n): j = (i + 1) % n; q = [P3[k][i], P3[k][j], P3[k + 1][j], P3[k + 1][i]]; face('m', 'gill' if k == 0 else m, q, V(0, 0, -1) if k == 0 else sum(q) / 4 - mid, None, 170)
    face('m', m, P3[-1], V(0, 0, 1), None, 170)
    if door:
        B('dark', x - 34, x + 34, y - r * 1.12, y - r * .7, -10, 112, 90); tube('bark', [(x - 42, y - r * 1.12, -10), (x - 40, y - r * 1.12, 90), (x, y - r * 1.12, 134), (x + 40, y - r * 1.12, 90), (x + 42, y - r * 1.12, -10)], [7] * 5, 6, 60); drum('m', 'brass', x + 22, y - r * 1.13, 52, [(0, 3), (4, 5), (8, 3)], n=6)
        for q in (-1, 1): B('glow', x + q * r * .62 - 13, x + q * r * .62 + 13, y - r * .98, y - r * .6, 140, 170, 60); B('bark', x + q * r * .62 - 2, x + q * r * .62 + 2, y - r * 1.0, y - r * .98, 138, 172, 60)
@prop()
def mushhouse(): _mush(0, 0, 250, 128, 262, 3, True); _mush(196, 66, 104, 26, 74, 5); drum('m', 'stone' if 'stone' in T else 'grey_stone', 78, 40, 330, [(0, 20), (112, 17)], n=8); COL['mushhouse'] = [(-112, 112, -112, 112, -20, 300), (172, 220, 42, 90, -10, 120)]
@prop()
def giantcap(): _mush(0, 0, 470, 58, 246, 8, m='cap'); _mush(-120, 60, 170, 28, 96, 9); _mush(96, 92, 92, 18, 60, 10); COL['giantcap'] = [(-46, 46, -46, 46, -20, 460), (-142, -98, 38, 82, -10, 170)]
@prop()
def palecap(): _mush(0, 0, 330, 40, 170, 12, m='gill'); _mush(84, -40, 200, 26, 104, 13, m='gill'); COL['palecap'] = [(-32, 32, -32, 32, -20, 330), (64, 104, -60, -20, -10, 200)]
@prop()
def stump(): 
    tube('oldbark', [(0, 0, -40), (0, 0, 20), (0, 0, 74)], [104, 78, 70], 11, 110); face('m', 'cut', [V(69 * math.cos(2 * math.pi * i / 11), 69 * math.sin(2 * math.pi * i / 11), 75) for i in range(11)], V(0, 0, 1), None, 90)
    for i in range(5): a = 1.2566 * i + .4; tube('oldbark', [(50 * math.cos(a), 50 * math.sin(a), 34), (150 * math.cos(a), 150 * math.sin(a), -24)], [30, 10], 6, 80)
    beamx('wood', (18, -16, 78), (52, -74, 168), 4); hexa('m', 'iron', [(-4, -4, 70), (22, -6, 70), (22, 4, 70), (-4, 6, 70), (0, -22, 104), (30, -24, 100), (30, -14, 100), (0, -12, 104)], 60); COL['stump'] = [(-62, 62, -62, 62, -30, 74)]
@prop()
def sawmill():   # a great wheel of teeth in an open shed, a log on the bed, dust under it
    for x in (-230, 0, 230):
        for y in (-120, 120): beamx('dark', (x, y, -40), (x, y, 300 if y < 0 else 350), 12, 120)
        beamx('dark', (x, -140, 300), (x, 140, 356), 10, 120)
    for k in range(7): B('grey', -262, 262, -168 + k * 50, -112 + k * 50, 306 + k * 8, 314 + k * 8, 130)
    for s in (-1, 1): beamx('wood', (-300, s * 44, 74), (300, s * 44, 74), 9, 120)
    for x in (-280, -100, 100, 280): B('dark', x - 8, x + 8, -52, 52, -20, 74)
    tube('bark', [(-290, 0, 112), (30, 0, 112)], [40, 36], 10, 120); hexa('m', 'cut', [(30, -34, 82), (260, -34, 82), (260, 34, 82), (30, 34, 82), (30, -34, 92), (260, -34, 92), (260, 34, 92), (30, 34, 92)], 90)
    n = 22; c = V(40, 0, 120)
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; q = lambda a, r, y: V(c[0] + r * math.cos(a), y, c[2] + r * math.sin(a))
        for y, nn in ((-3, V(0, -1, 0)), (3, V(0, 1, 0))): face('m', 'iron', [q(a0, 14, y), q(a0, 112, y), q(a1, 132, y), q(a1, 112, y), q(a1, 14, y)], nn, None, 90)
    drum('m', 'dark', 40, 0, 104, [(0, 16), (32, 16)], n=8); lump('cut', 40, 0, -20, 120, 76, 46, 1101, 11, 70); COL['sawmill'] = [(-300, 300, -52, 52, -20, 130)] + [(x - 14, x + 14, y - 14, y + 14, -40, 200) for x in (-230, 0, 230) for y in (-120, 120)]
@prop()
def whitetower():   # Lady Lamanda's summer house: a slim tower, a gallery, a roof like a closed flower
    drum('m', 'white_stone', 0, 0, -60, [(0, 196), (70, 184), (100, 160), (700, 128), (940, 124), (960, 196), (1010, 204)], n=14, tile=200); drum('m', 'white_stone', 0, 0, 950, [(0, 200), (12, 200)], n=14, cap='white_stone')
    for i in range(10): a = 2 * math.pi * i / 10; drum('m', 'white_stone', 168 * math.cos(a), 168 * math.sin(a), 960, [(0, 14), (10, 10), (190, 10), (204, 16)], n=6, tile=90)
    drum('m', 'pink', 0, 0, 1160, [(0, 214), (30, 206), (170, 120), (330, 44), (470, 5)], n=14, tile=160); drum('m', 'brass', 0, 0, 1628, [(0, 10), (16, 20), (32, 8), (80, 1)], n=8)
    B('dark', -46, 46, -196, -140, -10, 128, 90); tube('white_stone', [(-58, -190, -10), (-56, -190, 116), (0, -186, 176), (56, -190, 116), (58, -190, -10)], [13] * 5, 6, 70)
    for z, a in ((300, -1.2), (430, -.2), (560, .8), (690, 1.8), (430, 2.6), (300, 3.8), (620, -2.2)): c, s = math.cos(a), math.sin(a); r = 164 - z * .055; B('glow', r * c - 15, r * c + 15, r * s - 15, r * s + 15, z, z + 66, 60)
    drum('m', 'lampblue', 0, 0, 1010, [(0, 10), (20, 34), (50, 34), (80, 8)], n=10); COL['whitetower'] = [(-140, 140, -140, 140, -60, 900)]
@prop()
def spire():   # what is left above the ice of a bell tower: leaning, a dark window half under, the bell still in it
    q = lambda x, y, z: (x + z * .13, y + z * .05, z)
    def block(m, r0, r1, z0, z1, t=130):
        a = [q(sx * r0, sy * r0, z0) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; b = [q(sx * r1, sy * r1, z1) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; hexa('m', m, a + b, t)
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        a = [q(sx * 150 + dx, sy * 150 + dy, z) for z in (-120, 300) for dx, dy in ((-34, -34), (34, -34), (34, 34), (-34, 34))]; hexa('m', 'grey_stone', a, 130)
    block('grey_stone', 184, 184, -120, 34); block('grey_stone', 184, 184, 236, 330); block('white_stone', 200, 200, 330, 352); block('slate', 196, 10, 352, 1010, 160)
    for s in (-1, 1): tube('grey_stone', [q(s * 116, -176, 34), q(s * 110, -176, 130), q(s * 60, -176, 206), q(0, -176, 238)], [14, 14, 14, 14], 6, 80)
    face('m', 'pitch', [q(-150, -20, 34), q(150, -20, 34), q(150, -20, 236), q(-150, -20, 236)], (0, -1, 0)); face('m', 'pitch', [q(-150, -170, 35), q(150, -170, 35), q(150, 150, 35), q(-150, 150, 35)], (0, 0, 1))
    beamx('dark', q(-150, -60, 226), q(150, -60, 226), 8); x, y, z = q(0, -60, 112); drum('m', 'brass', x, y, z, [(0, 58), (16, 48), (60, 36), (92, 26), (106, 8)], n=12, tile=80)
    tube('iron', [q(0, 0, 1000), q(0, 0, 1130)], [5, 4], 6); beamx('iron', q(-46, 0, 1092), q(34, 10, 1092), 3); hexa('m', 'iron', [q(34 + a, 8 + b, 1092 + c) for c in (-16, 16) for a, b in ((0, 0), (34, 4), (34, 7), (0, 3))], 40); lump('snowy', *q(-120, -60, 330), 92, 70, 40, 1201, 9, 90); lump('snowy', *q(70, 90, 332), 110, 60, 40, 1202, 9, 90)
    for i in range(7): x, y, z = q(-150 + 50 * i, -196, 330); hexa('m', 'ice', [(x - 7, y - 4, z), (x + 7, y - 4, z), (x + 7, y + 6, z), (x - 7, y + 6, z), (x - 1, y, z - 40 - 24 * (i % 3)), (x + 1, y, z - 40 - 24 * (i % 3)), (x + 1, y + 1, z - 40 - 24 * (i % 3)), (x - 1, y + 1, z - 40 - 24 * (i % 3))], 60)
    for i in range(11): a = 2 * math.pi * i / 11; lump('ice', 255 * math.cos(a), 255 * math.sin(a), -24, 74, 56, 30 + 26 * (i % 4), 1220 + i, 6, 90)
    COL['spire'] = [(-184, 184, 0, 184, -40, 330), (-184, -100, -184, 0, -40, 330), (100, 210, -184, 0, -40, 330), (-150, 250, -184, 184, 240, 360)]
@prop()
def blacktower():   # Lord Alamar's: the stones are stacked by themselves, so no storey is quite over the one below
    g = random.Random(7); z = -80; x = y = 0
    for k, (r, h) in enumerate(((290, 260), (252, 230), (236, 230), (214, 230), (206, 220), (188, 220), (178, 200))):
        drum('m', 'black_stone', x, y, z, [(0, r), (h - 26, r * .94), (h - 20, r * 1.10), (h, r * 1.10)], n=9, tile=190, cap='black_stone')
        for i in range(3 if k else 0): a = 2 * math.pi * i / 3 + k * .7; B('glow' if (k + i) % 3 else 'pitch', x + r * .97 * math.cos(a) - 17, x + r * .97 * math.cos(a) + 17, y + r * .97 * math.sin(a) - 17, y + r * .97 * math.sin(a) + 17, z + 70, z + 150, 60)
        z += h; x += g.uniform(-34, 34); y += g.uniform(-30, 30)
    for i in range(7): a = 2 * math.pi * i / 7; hexa('m', 'black_stone', [(x + 150 * math.cos(a) + dx, y + 150 * math.sin(a) + dy, z + q) for q in (0, 130 + 40 * (i % 2)) for dx, dy in ((-30, -20), (30, -20), (30, 20), (-30, 20))], 120)
    for i, (dx, dy, dz, s) in enumerate(((60, -250, 90, 60), (-230, 60, 210, 46), (170, 190, 320, 52), (-60, -60, 420, 64))): hexa('m', 'black_stone', [(x + dx + a, y + dy + b, z + dz + c + a * .3) for c in (0, s) for a, b in ((-s, -s * .7), (s, -s * .7), (s, s * .7), (-s, s * .7))], 120)   # the next stones, on their way
    drum('m', 'lampblue', x, y, z + 40, [(0, 12), (24, 44), (66, 44), (104, 8)], n=10); B('dark', -58, 58, -300, -230, -10, 150, 90)
    for s in (-1, 1): B('black_stone', s * 74 - 16, s * 74 + 16, -312, -240, -20, 176, 120)
    B('black_stone', -100, 100, -314, -240, 156, 196, 120); COL['blacktower'] = [(-235, 235, -235, 235, -80, 1300)]
@prop()
def iceknight():   # a block of clear ice, and somebody in it who has not finished his sentence
    g = random.Random(3); b = [(-84, -58), (76, -66), (88, 52), (-72, 62)]; t = [(-60, -48), (66, -50), (70, 44), (-64, 50)]
    drum('m', 'iron', 0, 0, 0, [(0, 22), (90, 26), (128, 34), (150, 14)], n=8); drum('m', 'silver', 0, 0, 150, [(0, 13), (20, 16), (40, 12), (50, 3)], n=8); B('black', -9, 9, -17, -13, 166, 171, 30); beamx('iron', (30, 0, 128), (62, -26, 190), 8); beamx('iron', (-30, 0, 128), (-46, -16, 76), 8); beamx('silver', (62, -28, 186), (58, -30, 216), 3)
    pts = [(x, y, -20) for x, y in b] + [(x, y, 226 + 20 * i) for i, (x, y) in enumerate(t)]
    for a in range(4):   # only the edges and a skin of frost: one looks in
        c = (a + 1) % 4; tube('ice', [pts[a], pts[a + 4]], [13, 9], 5, 60); tube('ice', [pts[a + 4], pts[c + 4]], [9, 9], 5, 60)
        p, q = V(*pts[a]), V(*pts[c]); face('m', 'ice', [p, q, q + (V(*pts[c + 4]) - q) * .30, p + (V(*pts[a + 4]) - p) * .20], (p + q) / 2, None, 90)
    lump('snowy', 0, 0, 232, 74, 58, 40, 1301, 9, 80); lump('ice', -60, -50, -10, 70, 50, 40, 1302, 6, 70); lump('ice', 78, 30, -10, 60, 60, 30, 1303, 6, 70); COL['iceknight'] = [(-82, 86, -62, 58, -20, 240)]
@prop()
def icefangs():
    g = random.Random(5)
    for i in range(9): a = g.uniform(0, 6.28); d = g.uniform(0, 110); h = g.uniform(110, 330) * (1 - d / 190); x, y = d * math.cos(a), d * math.sin(a); tube('ice', [(x, y, -40), (x + g.uniform(-14, 14), y + g.uniform(-14, 14), h * .55), (x + g.uniform(-40, 40), y + g.uniform(-40, 40), h)], [36, 22, 2], 6, 100)
    COL['icefangs'] = [(-80, 80, -80, 80, -40, 160)]
@prop()
def snowman():
    lump('snowy', 0, 0, -8, 52, 50, 66, 1401, 11, 80); lump('snowy', 0, 0, 46, 38, 36, 52, 1402, 10, 80); lump('snowy', 0, 0, 90, 27, 26, 40, 1403, 10, 80); beamx('ember', (0, -24, 108), (0, -56, 104), 4)
    for q in (-1, 1): B('black', q * 9 - 3, q * 9 + 3, -27, -22, 114, 120, 20); beamx('bark', (q * 34, 0, 74), (q * 86, -12, 104), 3); beamx('bark', (q * 74, -9, 97), (q * 88, -22, 90), 2)
    drum('m', 'iron', 0, 0, 122, [(0, 28), (6, 28), (8, 20), (32, 17), (40, 4)], n=9); COL['snowman'] = [(-36, 36, -36, 36, -8, 130)]
@prop()
def icehulk():   # a small ship, frozen in with her bow up; the anchor is out, as if that were the trouble
    n = 11; prof = []
    for i in range(n):
        u = i / (n - 1); x = -330 + 700 * u; wd = 112 * math.sin(math.pi * min(1, .28 + .78 * u)) ** .7 * (1 - .86 * ss_(.72, 1, u)); z = 30 + 130 * u; prof.append((x, wd, z))
    for a, b in zip(prof, prof[1:]):
        for s in (-1, 1):
            q = [(a[0], s * a[1] * .55, a[2] - 90), (b[0], s * b[1] * .55, b[2] - 90), (b[0], s * b[1], b[2] + 74), (a[0], s * a[1], a[2] + 74)]; face('m', 'tar', [V(*p) for p in q], V(0, s, .1), None, 120); face('m', 'tar', [V(*p) for p in q], V(0, -s, -.1), None, 120)
            tube('dark', [q[3], q[2]], [8, 8], 5, 60, False)
        face('m', 'grey', [V(a[0], -a[1] * .94, a[2] + 40), V(b[0], -b[1] * .94, b[2] + 40), V(b[0], b[1] * .94, b[2] + 40), V(a[0], a[1] * .94, a[2] + 40)], V(0, 0, 1), None, 120)
    x, wd, z = prof[0]; hexa('m', 'tar', [(x - 10, -wd, z - 80), (x + 10, -wd, z - 80), (x + 10, wd, z - 80), (x - 10, wd, z - 80), (x - 14, -wd, z + 150), (x + 6, -wd, z + 150), (x + 6, wd, z + 150), (x - 14, wd, z + 150)], 110)
    for q in (-46, 46): B('glow', x - 18, x - 8, q - 16, q + 16, z + 60, z + 96, 40)
    B('grey', -330, -200, -84, 84, 150, 160, 100); B('tar', -206, -196, -84, 84, 84, 152, 100)
    beamx('wood', (-20, 0, 60), (-110, 0, 620), 13, 120); beamx('wood', (-66, -170, 470), (-66, 170, 470), 7, 100); beamx('wood', (150, 0, 130), (90, 0, 480), 10, 120); beamx('wood', (330, 0, 230), (520, 0, 300), 9, 120)
    hexa('m', 'sail', [(-80, -160, 462), (-80, 40, 462), (-76, 44, 462), (-76, -160, 462), (-66, -150, 300), (-66, -40, 250), (-62, -40, 250), (-62, -150, 300)], 110)
    for i in range(12): a = 2 * math.pi * i / 12; lump('ice', 400 * math.cos(a), 170 * math.sin(a), -20, 86, 60, 40 + 22 * (i % 3), 1500 + i, 6, 90)
    beamx('iron', (300, -60, 210), (380, -190, 10), 3); lump('snowy', -262, 0, 158, 70, 76, 34, 1520, 9, 80); COL['icehulk'] = [(-340, 60, -112, 112, -20, 150), (60, 250, -96, 96, 0, 200), (250, 380, -50, 50, 60, 260)]
def ss_(a, b, v): t = min(1, max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t)
@prop()
def skyglass():   # the astrologer's long brass eye on a turning table, his calendar beside it
    drum('m', 'grey_stone', 0, 0, -20, [(0, 96), (30, 96), (34, 84), (50, 84)], n=12, cap='grey_stone'); drum('m', 'wood', 0, 0, 30, [(0, 40), (12, 40), (16, 14), (90, 12)], n=9); tube('brass', [(0, 60, 66), (0, -20, 142), (0, -110, 226), (0, -150, 264)], [12, 17, 24, 30], 10, 80); drum('m', 'brass', 0, 0, 110, [(0, 22), (26, 22)], n=9)
    B('dark', 128, 136, -40, 40, -10, 168, 80); B('paper', 122, 128, -36, 36, 60, 156, 90); COL['skyglass'] = [(-84, 84, -84, 84, -20, 120), (120, 138, -42, 42, -10, 168)]
@prop()
def rockarch():   # a bridge of red stone that nobody built: wide feet, a thin back
    pts = [(-560, 0, -120), (-520, 20, 160), (-420, 0, 430), (-230, -10, 610), (0, 10, 660), (220, 0, 610), (400, 10, 440), (490, -10, 200), (540, 0, -120)]; r = [210, 170, 140, 112, 96, 110, 140, 176, 220]
    p2 = [tuple((V(*pts[i]) * (1 - t) + V(*pts[i + 1]) * t)) for i in range(8) for t in (0, .5)] + [pts[-1]]; r2 = [r[i] * (1 - t) + r[i + 1] * t for i in range(8) for t in (0, .5)] + [r[-1]]; g = random.Random(2); tube('strata', p2, [q * g.uniform(.9, 1.12) for q in r2], 9, 260)
    for i in range(9): a = g.uniform(0, 6.28); lump('strata', (-1 if i % 2 else 1) * 560 + 190 * math.cos(a), 190 * math.sin(a), -30, 70, 60, 60, 1600 + i, 7, 120)
    COL['rockarch'] = [(-700, -400, -150, 150, -120, 380), (400, 700, -150, 150, -120, 380)]
def _hoodoo(seed, h, r):
    g = random.Random(seed); prof = [(-60, 1.5), (0, 1.2)]; z = 0
    while z < h * .78: z += h * g.uniform(.09, .15); prof.append((z, g.uniform(.55, .95)))
    z = h * .8; prof += [(z, .5), (z + h * .03, 1.35), (z + h * .13, 1.5), (z + h * .2, .9)]; x = [(g.uniform(-.14, .14) * r, g.uniform(-.14, .14) * r, q) for q, _ in prof]; tube('strata', x, [r * k for _, k in prof], 9, 200); COL_ = r * 1.1; return [(-COL_, COL_, -COL_, COL_, -60, h * .8)]
@prop()
def hoodoo(): COL['hoodoo'] = _hoodoo(3, 620, 84)
@prop()
def hoodoo2(): COL['hoodoo2'] = _hoodoo(11, 420, 70)
@prop()
def beastskull():   # the gate of the ogres' town: they say it was a small one
    U = 170; lump('bone', 0, 60, 150 + U, 250, 260, 230, 1700, 13, 160); hexa('m', 'bone', [(-150, -330, 170 + U), (150, -330, 170 + U), (190, -60, 190 + U), (-190, -60, 190 + U), (-120, -320, 262 + U), (120, -320, 262 + U), (170, -60, 372 + U), (-170, -60, 372 + U)], 150)
    for q in (-1, 1):
        lump('pitch', q * 128, -120, 250 + U, 62, 70, 66, 1710 + q, 9, 60); lump('ember', q * 128, -176, 268 + U, 15, 12, 15, 1720 + q, 7, 40); tube('bone', [(q * 190, 40, 300 + U), (q * 330, 20, 400 + U), (q * 430, -40, 560 + U), (q * 420, -130, 700 + U)], [54, 44, 28, 5], 8, 110)
        for i in range(5): x = q * (138 - 6 * i); y = -300 + 58 * i; hexa('m', 'bone', [(x - 17, y - 15, 178 + U), (x + 17, y - 15, 178 + U), (x + 17, y + 15, 178 + U), (x - 17, y + 15, 178 + U), (x - 3, y - 6, 82 + 12 * i + U), (x + 3, y - 6, 82 + 12 * i + U), (x + 3, y, 82 + 12 * i + U), (x - 3, y, 82 + 12 * i + U)], 80)
        tube('strata', [(q * 285, 40, -80), (q * 272, 50, 140), (q * 215, 60, 330 + U)], [92, 70, 58], 7, 180); lump('pitch', q * 34, -334, 214 + U, 16, 14, 20, 1730 + q, 7, 40)
    COL['beastskull'] = [(-360, -205, -40, 130, -60, 300), (205, 360, -40, 130, -60, 300)]
@prop()
def ribcage():
    tube('bone', [(-480, 0, 20), (-240, 0, 210), (60, 0, 250), (330, 0, 160), (520, 0, 30)], [22, 34, 36, 28, 12], 8, 110)
    for i in range(8):
        x = -330 + 92 * i; h = 210 + 40 * math.sin(i / 7 * math.pi); wd = 130 + 90 * math.sin(i / 7 * math.pi)
        for q in (-1, 1): tube('bone', [(x, 0, h), (x + 8, q * wd * .7, h * .92), (x + 14, q * wd, h * .5), (x + 6, q * wd * .82, -30)], [18, 17, 14, 9], 6, 90); COL.setdefault('ribcage', []).append((x - 12, x + 26, *sorted((q * wd * .72, q * wd * 1.08)), -30, 150))
@prop()
def ogrehall():   # Lord Slayer's hall: whole trunks, hides for a roof, a door for somebody much taller
    for s in (-1, 1):
        for i in range(11): x = -400 + 80 * i; tube('bark', [(x, s * 220, -60), (x + 4, s * 216, 250)], [44, 40], 8, 130)
    for i in range(6): y = -200 + 80 * i; tube('bark', [(400, y, -60), (400, y, 320 + 90 * (1 - abs(y) / 220))], [44, 40], 8, 130)
    for y in (-190, -140, 140, 190): tube('bark', [(-400, y, -60), (-400, y, 330)], [44, 40], 8, 130)
    for s in (-1, 1):
        for i in range(5): x = -450 + 180 * i; hexa('m', 'hide', [(x, s * 292, 214), (x + 190, s * 292, 214), (x + 190, 0, 470), (x, 0, 470), (x, s * 292, 230), (x + 190, s * 292, 230), (x + 190, 0, 488), (x, 0, 488)], 170)
    tube('dark', [(-520, 0, 486), (500, 0, 486)], [22, 20], 8, 120)
    for x, k in ((-470, 1), (450, 2)): tube('bone', [(x, 0, 470), (x - 20, -90, 560), (x, -150, 700)], [22, 15, 3], 7, 80); tube('bone', [(x, 0, 470), (x - 20, 90, 560), (x, 150, 700)], [22, 15, 3], 7, 80)
    B('dark', -414, -396, -96, 96, 306, 360, 100); COL['ogrehall'] = [(-440, 440, 170, 264, -60, 260), (-440, 440, -264, -170, -60, 260), (360, 444, -170, 170, -60, 300), (-440, -360, 110, 230, -60, 300), (-440, -360, -230, -110, -60, 300)]
@prop()
def fumarole():
    drum('m', 'black_stone', 0, 0, -20, [(0, 150), (40, 96), (78, 60), (84, 44), (60, 34)], n=11, tile=100); drum('m', 'ember', 0, 0, 34, [(0, 42), (6, 42)], n=9, cap='ember'); lump('sulf', 70, -40, 6, 46, 34, 22, 1801, 8, 60); lump('sulf', -76, 30, 6, 38, 30, 18, 1802, 8, 60); COL['fumarole'] = [(-86, 86, -86, 86, -20, 78)]
@prop()
def darkpine():
    a, T['snowy'] = T['snowy'], T['needle']; _pine(5, 780, 205, 7, 1); m = M['m']; m['needle'] = m.get('needle', []) + m.pop('snowy', []); T['snowy'] = a; COL['darkpine'] = [(-16, 16, -16, 16, -40, 600)]
@prop()
def windmill():
    drum('m', 'white_stone', 0, 0, -60, [(0, 176), (60, 168), (330, 132), (470, 118)], n=10, tile=190); drum('m', 'wood', 0, 0, 410, [(0, 134), (24, 134)], n=10); drum('m', 'slate', 0, 0, 434, [(0, 130), (60, 104), (120, 58), (160, 6)], n=10, tile=120)
    B('dark', -40, 40, -176, -130, -10, 116, 90); B('glow', -14, 14, -146, -110, 200, 240, 50); tube('dark', [(0, -90, 480), (0, -196, 472)], [13, 11], 7, 60); drum('m', 'iron', 0, -200, 462, [(0, 16), (20, 16)], n=8)
    for k in range(4):
        a = math.pi / 2 * k + .32; c, s = math.cos(a), math.sin(a); P_ = lambda r, w: V(r * c - w * s, -198, 472 + r * s + w * c); beamx('wood', P_(0, 0), P_(330, 0), 6)
        hexa('m', 'sail', [P_(70, 6), P_(320, 6), P_(320, 78), P_(70, 78), P_(70, 6) + V(0, 4, 0), P_(320, 6) + V(0, 4, 0), P_(320, 78) + V(0, 14, 0), P_(70, 78) + V(0, 14, 0)], 90)
        for q in range(5): beamx('dark', P_(80 + 58 * q, 2) - V(0, 3, 0), P_(80 + 58 * q, 80) - V(0, 1, 0), 2)
    COL['windmill'] = [(-150, 150, -150, 150, -60, 440)]
@prop()
def wheatbed():
    B('bark', -124, 124, -124, 124, -30, 6, 120); g = random.Random(4)
    for r in range(6):
        for i in range(9): x, y = -108 + 27 * i + g.uniform(-6, 6), -104 + 41 * r + g.uniform(-5, 5); lump('straw', x, y, 2, 13, 13, g.uniform(48, 74), 2000 + r * 10 + i, 5, 50)
@prop()
def cabbagebed():
    B('bark', -124, 124, -124, 124, -30, 6, 120); g = random.Random(6)
    for r in range(5):
        for i in range(6): lump(('green', 'green', 'snake')[(r + i) % 3], -104 + 42 * i + g.uniform(-4, 4), -100 + 50 * r + g.uniform(-4, 4), 2, 17, 17, g.uniform(16, 26), 2100 + r * 10 + i, 7, 50)
@prop()
def scarecrow():
    beamx('wood', (0, 0, -20), (0, 0, 176), 5); beamx('wood', (-74, 0, 132), (74, 0, 138), 4); hexa('m', 'sail', [(-34, -9, 70), (34, -9, 70), (34, 9, 70), (-34, 9, 70), (-26, -10, 146), (26, -10, 146), (26, 10, 146), (-26, 10, 146)], 60)
    for q in (-1, 1): hexa('m', 'hide', [(q * 26, -8, 124), (q * 78, -5, 126), (q * 78, 5, 126), (q * 26, 8, 124), (q * 26, -8, 146), (q * 78, -5, 142), (q * 78, 5, 142), (q * 26, 8, 146)], 50); lump('straw', q * 82, 0, 122, 9, 8, 22, 2200 + q, 6, 30)
    lump('linen', 0, 0, 148, 19, 18, 34, 2210, 9, 40); drum('m', 'red', 0, 0, 176, [(0, 34), (4, 34), (6, 20), (34, 12)], n=9); COL['scarecrow'] = [(-10, 10, -10, 10, -20, 180)]
def _lava():
    r = np.random.default_rng(91); n = 512; P_ = r.random((40, 2)) * n; yy, xx = np.mgrid[0:n, 0:n].astype(np.float32); d0 = np.full((n, n), 1e9, np.float32); d1 = d0.copy()
    wx = xx + 14 * np.sin(yy / n * 2 * np.pi * 3) + 6 * np.sin(xx / n * 2 * np.pi * 7); wy = yy + 14 * np.sin(xx / n * 2 * np.pi * 2)
    for x, y in P_: q = np.hypot((wx - x + n / 2) % n - n / 2, (wy - y + n / 2) % n - n / 2); d1 = np.minimum(d1, np.maximum(q, d0)); d0 = np.minimum(d0, q)
    e = np.exp(-(d1 - d0) / 7)[..., None]; w = np.exp(-(d1 - d0) / 26)[..., None]; k = (.6 + .6 * noise(n, n, 12, 12, 5))[..., None]; return np.array((40, 16, 12), np.float32) * k + w * np.array((180, 44, 6)) + e * np.array((60, 150, 50))
T['lava'] = _lava; EMIT['lava'] = (1.0, .9, .8)
@prop()
def lavapool():
    n = 28; R = 1500; c = [V(R * (1 + .05 * math.sin(3 * t)) * math.cos(t), R * .9 * (1 + .04 * math.cos(5 * t)) * math.sin(t), 40) for t in [2 * math.pi * i / n for i in range(n)]]
    for i in range(n): face('m', 'lava', [V(0, 0, 40), c[i], c[(i + 1) % n]], V(0, 0, 1), None, 900)
    g = random.Random(5)
    for i in range(34): a = 2 * math.pi * i / 34; r = R * 1.0; lump('black_stone', r * math.cos(a), r * .9 * math.sin(a), -30, g.uniform(110, 190), g.uniform(110, 170), g.uniform(70, 140), 3000 + i, 7, 160)
    for i in range(6): a = g.uniform(0, 6.28); r = R * g.uniform(.2, .75); lump('black_stone', r * math.cos(a), r * .9 * math.sin(a), 20, g.uniform(90, 170), g.uniform(80, 140), g.uniform(26, 46), 3100 + i, 7, 160)
    COL['lavapool'] = [(-1340, 1340, -760, 760, -20, 260), (-760, 760, -1240, 1240, -20, 260), (-1100, 1100, -1050, 1050, -20, 260)]
@prop()
def dragonmouth():   # a hole in the crag with claw marks round it, and the light of gold a long way in
    g = random.Random(8); pts = [(-200, 0, -80), (-206, 0, 90), (-170, 0, 230), (-80, 0, 330), (30, 0, 350), (130, 0, 300), (196, 0, 190), (214, 0, 60), (204, 0, -80)]
    for k, p in enumerate(pts): lump('black_stone', p[0] * 1.16, 60 + g.uniform(-20, 30), p[2] - 70, g.uniform(84, 120), 130, g.uniform(110, 160), 4000 + k, 8, 150)
    for k in range(7): a = math.pi * k / 6; lump('black_stone', 300 * math.cos(a), 190, 330 * math.sin(a) - 80, 170, 200, 190, 4020 + k, 8, 170)
    hexa('m', 'pitch', [(-200, 40, -60), (200, 40, -60), (200, 60, -60), (-200, 60, -60), (-130, 40, 300), (130, 40, 300), (130, 60, 300), (-130, 60, 300)]); lump('ember', 10, 26, -8, 60, 10, 26, 4040, 7, 60)
    for q in range(4): beamx('linen', (-250 + 16 * q, -44, 190 - 4 * q), (-222 + 16 * q, -50, 60), 2.4)
    COL['dragonmouth'] = [(-330, 330, 20, 330, -80, 380), (-330, -170, -60, 60, -80, 300), (170, 330, -60, 60, -80, 300)]
@prop()
def goldmound():   # three hundred years of wages, swept into a heap by a tail
    lump('coins', 0, 0, -14, 210, 160, 92, 2101, 14, 90); lump('coins', 150, -70, -12, 120, 96, 50, 2102, 12, 90); lump('coins', -150, 60, -12, 130, 110, 58, 2103, 12, 90); lump('coins', 40, 130, -10, 110, 70, 36, 2104, 10, 90)
    drum('m', 'brass', -60, -110, 34, [(0, 14), (5, 8), (22, 6), (40, 21), (44, 20)], n=10); drum('m', 'silver', 96, 60, 44, [(0, 11), (4, 6), (16, 5), (30, 16)], n=9)
    for a in range(8): q = a * math.pi / 4; B('brass', 10 + 17 * math.cos(q) - 3, 10 + 17 * math.sin(q) - 3, 78, 10 + 17 * math.cos(q) + 3, 10 + 17 * math.sin(q) + 3, 98 if a % 2 else 90)
    B('silver', -170, 20, 30, -100, 28, 38)
    COL['goldmound'] = [(-150, 150, -110, 110, -14, 60)]
@prop()
def bootheap():   # everybody who came for gold took his boots off here, as the board says; not everybody came back for them
    g = random.Random(2110)
    def boot(x, y, z, a, m, k=1.0, fallen=False):
        u, v = math.cos(a), math.sin(a); toe = (x + 15 * k * u, y + 15 * k * v, z + 3.4 * k)
        if fallen: beamx(m, (x, y, z + 5 * k), (x - 26 * k * u, y - 26 * k * v, z + 6 * k), 5.6 * k, 40); beamx(m, (x, y, z + 5 * k), (x - 14 * k * v, y + 14 * k * u, z + 5 * k), 4.6 * k, 40)
        else: beamx(m, (x, y, z), (x, y, z + 27 * k), 5.4 * k, 40); beamx(m, (x - 5 * k * u, y - 5 * k * v, z + 3.6 * k), toe, 4.6 * k, 40); beamx('black', (x - 6 * k * u, y - 6 * k * v, z + .6), (toe[0], toe[1], z + .6), 4.8 * k, 40); beamx('brass' if m == 'black' else 'black', (x, y, z + 24 * k), (x, y, z + 28 * k), 6.0 * k, 40)
    M = ('leather', 'black', 'leather', 'red', 'dark')
    for r in range(3):
        for c in range(5): boot(-64 + 32 * c + g.uniform(-5, 5), -44 + 34 * r + g.uniform(-4, 4), 0, -1.57 + g.uniform(-.5, .5), M[g.randrange(5)], g.uniform(.85, 1.1)); boot(-51 + 32 * c + g.uniform(-3, 3), -42 + 34 * r + g.uniform(-4, 4), 0, -1.57 + g.uniform(-.4, .4), M[g.randrange(5)], g.uniform(.85, 1.1))
    for k in range(9): boot(g.uniform(-46, 46), g.uniform(-26, 34), 25, g.uniform(0, 6.28), M[g.randrange(5)], g.uniform(.9, 1.1), True)
    boot(70, 46, 0, -1.2, 'brass', .55); boot(78, 40, 0, -1.4, 'brass', .55)
@prop()
def longtable():   # laid for everybody, three hundred years ago
    g = random.Random(2120); B('dark', -146, 146, -34, 34, 42, 48, 90)
    for x in (-110, 0, 110): B('dark', x - 5, x + 5, -28, 28, 0, 6, 60); B('dark', x - 4, x + 4, -7, 7, 6, 42, 60)
    B('dark', -110, 110, -3, 3, 18, 23, 90)
    for q in (-1, 1): B('bark', -140, 140, q * 58 - 9, q * 58 + 9, 24, 28, 90); [B('bark', x - 4, x + 4, q * 58 - 7, q * 58 + 7, 0, 24, 40) for x in (-120, 0, 120)]
    for k in range(9):
        for q in (-1, 1):
            if g.random() < .12: continue
            x = -128 + 32 * k + g.uniform(-3, 3); drum('m', 'cut', x, q * 20, 48, [(0, 5), (5, 10), (6, 8)], n=8, cap='black'); beamx('iron', (x + 13, q * 14, 48.6), (x + 13, q * 27, 48.6), .8)
    for x in (-64, 64): drum('m', 'iron', x, 0, 48, [(0, 9), (2, 4), (14, 3), (16, 7)], n=8); drum('m', 'linen', x, 0, 64, [(0, 3.4), (18, 3)], n=7); drum('m', 'glow', x, 0, 82, [(0, 1.6), (4, 2.2), (9, .4)], n=6)
    B('cut', -20, -8, -4, 4, 48, 54); COL['longtable'] = [(-146, 146, -36, 36, 0, 48)]
@prop()
def abbotchair():
    B('dark', -34, 34, -26, 28, 0, 8); B('dark', -30, 30, -22, 24, 8, 40); B('red', -26, 26, -24, 16, 40, 48, 50); B('dark', -32, 32, 18, 28, 8, 128)
    for q in (-1, 1): B('dark', q * 31 - 5, q * 31 + 5, -24, 24, 40, 66); B('brass', q * 31 - 6, q * 31 + 6, -28, -20, 64, 74); B('dark', q * 30 - 5, q * 30 + 5, 17, 29, 128, 142); lump('brass', q * 30, 23, 140, 7, 7, 9, 2130 + q, 7, 40)
    hexa('m', 'dark', [(-32, 18, 128), (32, 18, 128), (32, 28, 128), (-32, 28, 128), (-3, 18, 158), (3, 18, 158), (3, 28, 158), (-3, 28, 158)]); B('red', -20, 20, 14, 18, 58, 118, 60); COL['abbotchair'] = [(-36, 36, -28, 30, 0, 110)]
T.update({'caver': lambda: P['stone'](256, 256, 2200, (112, 88, 68)), 'caved': lambda: P['stone'](256, 256, 2201, (80, 70, 66)), 'green': lambda: cloth((38, 78, 52), 26), 'tan': lambda: cloth((150, 112, 70), 27), 'gold2': lambda: cv2.imread(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), '..', 'art', 'coin_tile.png'))[..., ::-1].astype(np.float32) * 1.25})
@prop()
def bookcase():   # what a writing room is for
    g = random.Random(2210); B('dark', -58, -52, -18, 18, 0, 172, 90); B('dark', 52, 58, -18, 18, 0, 172, 90); B('dark', -52, 52, 13, 18, 0, 168, 90); B('dark', -62, 62, -21, 21, 170, 178, 90); B('dark', -60, 60, -20, 20, 0, 7, 90)
    M = ('red', 'blue', 'leather', 'black', 'green', 'tan', 'leather', 'violet')
    for k in range(5):
        z = 7 + 33 * k; B('dark', -52, 52, -16, 14, z, z + 3, 90) if k else None; x = -51; z += 3
        while x < 46:
            w = g.uniform(4, 8.5); h = g.uniform(17, 26); m = M[g.randrange(8)]
            if g.random() < .07: x += g.uniform(5, 16); continue
            if x + w > 51: break
            if g.random() < .06 and x + 24 < 50: [B(M[g.randrange(8)], x + q, x + 22 - q, -11 + q, 9, z + 6 * q, z + 6 * q + 5.6, 60) for q in range(3)]; x += 24; continue
            d = g.uniform(-13, -8); B(m, x, x + w - .5, d, 11, z, z + h, 60); B('brass', x + .2, x + w - .7, d - .4, d, z + h * .72, z + h * .72 + 1.6, 40) if g.random() < .5 else None; x += w
    for q in range(3): drum('m', 'linen', -30 + 13 * q, 0, 178, [(0, 3), (9, 3)], n=6)
def _hang(seed, L, n):
    g = random.Random(seed)
    for i in range(n):
        a = g.uniform(0, 6.28); d = 0 if i == 0 else g.uniform(.16, .3) * L; l = L if i == 0 else L * g.uniform(.3, .7); x, y = d * math.cos(a), d * math.sin(a); r = l * g.uniform(.17, .22); q = [(0, 1.5), (.12, 1.05), (.3, .74), (.5, .5), (.7, .3), (.88, .14), (1, .02)]
        tube('caver', [(x + g.uniform(-.02, .02) * L, y + g.uniform(-.02, .02) * L, L + 40 - (l + 40) * t) for t, _ in q], [r * k * g.uniform(.86, 1.14) for _, k in q], 8, 150)
@prop()
def hangrock(): _hang(2220, 240, 5)
@prop()
def hangrock2(): _hang(2221, 420, 6)
@prop()
def icicles():   # a fringe under a cornice, its wall behind it at +y
    g = random.Random(2230); x = -146
    B('ice', -150, 150, 0, 10, 116, 124, 90)
    while x < 146:
        l = g.choice((g.uniform(16, 44), g.uniform(16, 44), g.uniform(50, 112))); r = 2.6 + l * .055; tube('ice', [(x, 4, 120), (x + g.uniform(-1, 1), 4, 120 - l * .55), (x + g.uniform(-1, 1), 4, 120 - l)], [r, r * .55, .3], 6, 60); x += r * 1.7 + g.uniform(0, 7)
@prop()
def icefount():   # the garth's fountain, stopped in the middle of a splash
    g = random.Random(2240); st = 'grey_stone'; drum('m', st, 0, 0, -24, [(0, 118), (10, 122), (12, 106), (34, 106), (38, 118), (50, 118)], n=8, cap='ice'); drum('m', st, 0, 0, 20, [(0, 34), (8, 34), (14, 22), (76, 17), (84, 26)], n=8); drum('m', st, 0, 0, 104, [(0, 26), (10, 62), (20, 72), (26, 72)], n=8, cap='ice'); drum('m', st, 0, 0, 130, [(0, 14), (30, 10), (36, 20), (44, 24)], n=8, cap='ice')
    for i in range(16):
        a = i * math.pi / 8 + g.uniform(-.12, .12); R = 72 + g.uniform(-4, 6); l = g.uniform(30, 92); tube('ice', [(R * math.cos(a), R * math.sin(a), 130), ((R + 6) * math.cos(a), (R + 6) * math.sin(a), 118), ((R + 8) * math.cos(a), (R + 8) * math.sin(a), 126 - l)], [8, 7, .6], 6, 60)
    for i in range(7):
        a = i * 2 * math.pi / 7; c, s_ = math.cos(a), math.sin(a); h = g.uniform(196, 226); tube('ice', [(4 * c, 4 * s_, 172), (18 * c, 18 * s_, h), (38 * c, 38 * s_, h - 6), (54 * c, 54 * s_, 168), (60 * c, 60 * s_, 128)], [6, 5, 5, 6, 8], 6, 60)
    tube('ice', [(0, 0, 170), (2, 0, 214), (5, 3, 262)], [10, 6, .6], 7, 60); COL['icefount'] = [(-110, 110, -110, 110, -24, 60), (-30, 30, -30, 30, 60, 170)]
@prop()
def goldchest():   # one of the chests it came in
    g = random.Random(2250); B('dark', -42, 42, -26, 26, 0, 34, 90)
    for x in (-34, 0, 34): B('iron', x - 3, x + 3, -27.5, 27.5, 0, 35, 40)
    hexa('m', 'dark', [(-42, 24, 34), (42, 24, 34), (42, 30, 34), (-42, 30, 34), (-42, 44, 82), (42, 44, 82), (42, 50, 80), (-42, 50, 80)]); lump('gold2', 0, 0, 26, 38, 23, 22, 2251, 11, 60); lump('gold2', -20, -40, -4, 44, 26, 17, 2252, 11, 60); lump('gold2', 34, -34, -4, 26, 18, 10, 2253, 9, 60)
    drum('m', 'silver', 16, -6, 42, [(0, 8), (3, 4), (12, 3.5), (22, 11)], n=9); beamx('brass', (-26, -4, 40), (-14, -20, 62), 2.4); lump('crys', -4, 8, 44, 6, 6, 7, 2254, 5, 30)
@prop()
def goldarms():   # somebody who came in with his boots on
    lump('gold2', 0, 0, -6, 64, 46, 30, 2260, 12, 60); B('silver', -3, 3, -1, 1, 14, 84, 40); B('brass', -13, 13, -2, 2, 74, 78, 40); drum('m', 'leather', 0, 0, 78, [(0, 2), (14, 2)], n=6); lump('brass', 0, 0, 92, 4, 4, 5, 2261, 6, 30)
    drum('m', 'iron', 34, -20, 14, [(0, 15), (12, 16), (22, 12), (28, 3)], n=9); B('black', 25, 43, -37, -33, 22, 25, 30); beamx('iron', (34, -36, 14), (34, -38, 28), 1.4)
    tube('blue', [(-46, -20, 16), (-44, -25, 18)], [27, 25], 10, 60); tube('brass', [(-44, -25, 18), (-42.6, -28, 19)], [8, 4], 8, 40)
@prop()
def goldcups():   # the good service
    g = random.Random(2270); lump('gold2', 0, 0, -5, 56, 44, 22, 2271, 11, 60); lump('gold2', -44, 26, -5, 34, 26, 14, 2272, 9, 60)
    for x, y, m, k in ((-10, -8, 'brass', 1.1), (24, 10, 'silver', .9), (-32, 14, 'silver', .7)): drum('m', m, x, y, 10, [(0, 9 * k), (4 * k, 4 * k), (16 * k, 3 * k), (20 * k, 10 * k), (34 * k, 13 * k)], n=10, cap='black')
    drum('m', 'silver', 34, -28, 3, [(0, 4), (3, 17), (4, 18)], n=12); tube('brass', [(-8, 30, 12), (-4, 30, 14)], [15, 15], 10, 40)
    for q in (-1, 1): beamx('brass', (6, -30 , 8), (6 + q * 26, -34, 20), 1.6); drum('m', 'linen', 6 + q * 26, -34, 20, [(0, 2.4), (12, 2)], n=6)
@prop()
def oldribs():   # whoever slept here before her
    k = .5; tube('bone', [(-480 * k, 0, 10), (-240 * k, 0, 105), (60 * k, 0, 125), (330 * k, 0, 80), (520 * k, 0, 8)], [11, 17, 18, 14, 5], 8, 110)
    for i in range(8):
        x = (-330 + 92 * i) * k; h = (210 + 40 * math.sin(i / 7 * math.pi)) * k; wd = (130 + 90 * math.sin(i / 7 * math.pi)) * k
        for q in (-1, 1):
            if (i, q) in ((2, 1), (5, -1)): continue
            tube('bone', [(x, 0, h), (x + 4, q * wd * .7, h * .92), (x + 7, q * wd, h * .5), (x + 3, q * wd * .82, -15)], [9, 8.5, 7, 4.5], 6, 90)
    lump('gold2', 20, 10, -8, 120, 60, 26, 2280, 13, 60)
COL['bootheap'] = [(-80, 80, -58, 58, -4, 36)]
COL.update({'bookcase': [(-60, 60, -20, 20, 0, 178)], 'hangrock': [(-30, 30, -30, 30, 120, 270)], 'hangrock2': [(-50, 50, -50, 50, 220, 450)], 'icicles': [(-150, 150, 0, 10, 100, 124)], 'goldchest': [(-42, 42, -28, 48, 0, 44)], 'goldarms': [(-50, 50, -36, 36, -6, 22)], 'goldcups': [(-46, 46, -34, 34, -5, 16)], 'oldribs': [(-150, 165, -20, 20, 90, 125)]})
CH2 = ('dragonmouth', 'lavapool', 'windmill', 'wheatbed', 'cabbagebed', 'scarecrow', 'darkpine', 'greattree', 'mushhouse', 'giantcap', 'palecap', 'stump', 'sawmill', 'whitetower', 'spire', 'blacktower', 'iceknight', 'icefangs', 'snowman', 'icehulk', 'skyglass', 'rockarch', 'hoodoo', 'hoodoo2', 'beastskull', 'ribcage', 'ogrehall', 'fumarole', 'goldmound', 'bootheap', 'longtable', 'abbotchair', 'bookcase', 'hangrock', 'hangrock2', 'icicles', 'icefount', 'goldchest', 'goldarms', 'goldcups', 'oldribs')
