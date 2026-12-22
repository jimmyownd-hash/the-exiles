#!/usr/bin/env python3
"""The mod's own dungeon furniture: art/props/<name>.glb (own shapes, own painted pictures), cooked into the mod by
make_mod.sh. Local axes: x right, y back (the wall side), z up, in game units; a looker stands at -y.
SIZE[name] = height the binding gives it; WALL = hung on a wall. Usage: props.py [name ...]"""
import sys, os, math, json, struct, random, io
import numpy as np, cv2
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(HERE + '/tools/make_textures.py', encoding='utf-8').read(); sys.argv_ = sys.argv
P = {'__name__': 'lib', '__file__': HERE + '/tools/make_textures.py'}; _a = sys.argv; sys.argv = ['x', '/tmp/props_tex']; os.makedirs('/tmp/props_tex', exist_ok=True)
exec(compile(src[:src.index("def cut(")], 'mt', 'exec'), P); sys.argv = _a
e = open(HERE + '/tools/entrance_models.py', encoding='utf-8').read(); E = {'__name__': 'lib', '__file__': HERE + '/tools/entrance_models.py'}
_a = sys.argv; sys.argv = ['x']; exec(compile(e[:e.index("WOOD, STONE, ROCK")], 'em', 'exec'), E); sys.argv = _a
V, face, panel, hexa, box, beam, drum, M = (E[k] for k in ('V', 'face', 'panel', 'hexa', 'box', 'beam', 'drum', 'M'))
noise, grain, planks, stone, Pen, paint = (P[k] for k in ('noise', 'grain', 'planks', 'stone', 'Pen', 'paint'))
from numpy import clip
# ---------------------------------------------------------------- pictures (rgb or rgba float 0..255)
def lin(w, h, base, seed, sx=4, sy=60, k=.55): return np.array(base, np.float32) * (1 - k / 2 + k * (.6 * noise(w, h, sx, sy, seed) + .4 * noise(w, h, 40, 40, seed + 9)))[..., None]
def straw(seed=5, base=(196, 158, 78)):
    g = random.Random(seed); im = np.full((256, 256, 3), (74, 54, 24), np.float32)
    for i in range(1500):
        x, y, a, l = g.randrange(256), g.randrange(256), g.uniform(-.9, .9), g.uniform(18, 60); k = g.uniform(.5, 1.25)
        for ox in (-256, 0, 256): cv2.line(im, (int(x + ox), y), (int(x + ox + l * math.cos(a)), int(y + l * math.sin(a))), tuple(min(255, c * k) for c in base), g.choice((1, 1, 2)), cv2.LINE_AA)
    return im
def cloth(base, seed=3): 
    im = lin(256, 256, base, seed, 30, 3, .35); im[::3] *= .9; im[:, ::3] *= .92; return im
def fleece(seed=8):
    n = .5 * noise(256, 256, 28, 28, seed) + .5 * noise(256, 256, 60, 60, seed + 1); return np.array((232, 224, 204), np.float32) * (.55 + .5 * clip((n - .25) * 1.6, 0, 1))[..., None]
def web(seed=2, half=False):
    im = np.zeros((512, 512, 4), np.float32); im[..., :3] = (214, 218, 226); g = random.Random(seed); a = np.zeros((512, 512), np.uint8)
    c = (6, 6) if half else (250, 262); spokes = [i * (90 / 9 if half else 360 / 17) + g.uniform(-3, 3) for i in range(10 if half else 17)]
    R = 690 if half else 330; L = lambda s, r: (int(c[0] + r * math.cos(math.radians(s))), int(c[1] + r * math.sin(math.radians(s))))
    for s in spokes: cv2.line(a, c, L(s, R), 210, 2, cv2.LINE_AA)
    for r in range(26, R, 30 if half else 20):
        for i in range(len(spokes) - (1 if half else 0)):
            s0, s1 = spokes[i], spokes[(i + 1) % len(spokes)] + (360 if i == len(spokes) - 1 else 0)
            if g.random() < .1: continue
            m = L((s0 + s1) / 2, r * .9); pts = np.array([[(1 - t) ** 2 * L(s0, r)[k] + 2 * t * (1 - t) * m[k] + t * t * L(s1, r)[k] for k in (0, 1)] for t in np.linspace(0, 1, 7)], np.int32); cv2.polylines(a, [pts], False, 170, 1 if r < 80 else 2, cv2.LINE_AA)
    b = cv2.GaussianBlur(a, (0, 0), 7).astype(np.float32) * .9; im[..., 3] = clip(a.astype(np.float32) * .8 + b * .12, 0, 215); return im
def rgba(pen): rgb, al = pen.layer(); return np.dstack([rgb, al[..., 0] * 255])
def horse_banner(col, k, gold=(222, 178, 82)):
    im = cloth(col, 21); im = cv2.resize(im, (256, 512)); p = Pen(256, 512, 128, 215, 190)
    p.shape([(26, 78), (34, 50, 38, 34, 54, 24), (56, 12), (63, 22), (72, 26, 80, 40, 90, 56), (92, 64), (82, 68), (70, 62, 64, 60, 60, 64), (64, 76, 72, 84, 74, 96), (20, 96)], k)
    p.line([(54, 24), (38, 34, 34, 50, 26, 78)], gold, 5); p.oval(70, 40, 2.6, 2.6, col)
    im = paint(im, p, 4, .2); im[:18] = im[:18] * .3 + np.array(gold) * .7; im[:, :10] = np.array(gold) * .85; im[:, -10:] = np.array(gold) * .85
    q = Pen(256, 512, 128, 420, 90); q.shape([(50, 0), (62, 38), (100, 38), (70, 60), (82, 100), (50, 74), (18, 100), (30, 60), (0, 38), (38, 38)], gold); im = paint(im, q, 6, .2)
    al = np.full((512, 256), 255, np.float32); yy, xx = np.mgrid[0:512, 0:256]; al[(yy > 512 - 70 + np.abs(xx - 128) * .0 - 0) & (yy > 442 + np.abs(((xx) % 128) - 64) * 1.05)] = 0
    folds = 1 + .16 * np.sin(xx / 256 * 2 * math.pi * 3.2 + .5); return np.dstack([im * folds[..., None], al])
def ghost():
    p = Pen(512, 512, 256, 262, 470); K = (150, 206, 255)
    p.shape([(24, 40), (22, 30, 20, 20, 12, 22), (5, 24, 2, 30, 5, 34), (10, 35, 13, 33, 16, 36), (14, 46, 18, 56, 24, 60), (24, 74, 20, 84, 22, 96), (28, 96), (28, 84, 34, 74, 36, 62), (50, 66, 60, 66, 70, 61), (76, 70, 72, 82, 76, 96), (82, 96), (80, 82, 86, 72, 84, 58), (90, 60, 92, 72, 90, 84), (98, 70, 96, 48, 84, 40), (66, 34, 50, 42, 40, 42), (36, 30, 32, 18, 24, 12), (22, 6), (18, 13), (14, 16, 14, 18, 12, 22), (20, 20, 22, 30, 24, 40)], K)
    p.shape([(31, 62), (33, 76, 28, 84, 31, 95), (36, 95), (35, 84, 41, 74, 42, 62)], (92, 150, 210)); p.shape([(64, 62), (68, 74, 64, 84, 67, 95), (72, 95), (71, 84, 76, 72, 74, 60)], (92, 150, 210))
    im = rgba(p); a = im[..., 3]; g = cv2.GaussianBlur(a, (0, 0), 14); n = noise(512, 512, 9, 9, 3); d = cv2.distanceTransform((a > 90).astype(np.uint8), cv2.DIST_L2, 5)
    rim = np.exp(-d / 13); out = clip(a / 255 * (55 + 170 * rim) * (.55 + .8 * n) + g * .35, 0, 235); yy = np.mgrid[0:512, 0:512][0] / 512; out *= clip(1.5 - 1.05 * yy, .25, 1)
    im[..., :3] = np.array((150, 208, 255)) * (.75 + .35 * rim[..., None]); im[a < 40, :3] = (120, 180, 255); im[..., 3] = out; return im
def books(seed=1):
    g = random.Random(seed); im = np.full((256, 512, 3), (18, 12, 8), np.float32); x = 4
    while x < 500:
        w, h = g.randrange(12, 30), g.randrange(180, 244); c = np.array(g.choice([(112, 34, 28), (44, 66, 58), (52, 48, 88), (120, 90, 44), (70, 44, 26), (38, 38, 42)]), np.float32)
        s = np.sin(np.linspace(.35, 2.8, w))[None, :, None]; im[256 - h:, x:x + w] = c * (.45 + .7 * s); 
        for b in (.2, .32, .8): im[256 - int(h * b) - 4:256 - int(h * b), x + 1:x + w - 1] = np.array((196, 154, 72)) * (.4 + .6 * s[:, 1:-1])
        x += w + 1
    return im
def coins(seed=4):
    g = random.Random(seed); im = np.full((256, 256, 3), (96, 60, 14), np.float32)
    for i in range(420):
        x, y, r = g.randrange(256), g.randrange(256), g.randrange(9, 15); k = g.uniform(.7, 1.1); cv2.ellipse(im, (x, y), (r, int(r * g.uniform(.45, 1))), g.uniform(0, 180), 0, 360, (84 * k, 52 * k, 10), -1, cv2.LINE_AA); cv2.ellipse(im, (x, y - 2), (r - 1, int(r * .7)), g.uniform(0, 40), 0, 360, (238 * k, 188 * k, 64 * k), -1, cv2.LINE_AA); cv2.ellipse(im, (x, y - 2), (max(2, r - 5), max(2, int(r * .35))), 0, 0, 360, (196 * k, 142 * k, 36 * k), 1, cv2.LINE_AA)
    return im
def crystal(col): 
    n = noise(256, 256, 5, 18, 7); m = noise(256, 256, 30, 30, 8); return np.array(col, np.float32) * (.45 + .9 * n + .25 * m)[..., None]
def silk(): 
    im = np.full((256, 256, 3), (178, 178, 172), np.float32); g = random.Random(3)
    for i in range(520): y = g.randrange(-40, 296); s = g.uniform(-.5, .5); k = g.uniform(.6, 1.2); cv2.line(im, (0, y), (256, int(y + 256 * s)), (min(255, 206 * k), min(255, 208 * k), min(255, 210 * k)), 1, cv2.LINE_AA)
    return im
def rugwool(): 
    im = cloth((168, 44, 36), 31); 
    for y, c in ((30, (230, 214, 180)), (60, (40, 62, 84)), (90, (230, 214, 180)), (150, (212, 164, 74)), (210, (40, 62, 84))): 
        for x in range(0, 256, 16): cv2.fillPoly(im, [np.array([(x, y), (x + 8, y - 9), (x + 16, y), (x + 8, y + 9)])], tuple(map(float, c)), cv2.LINE_AA)
    return im * (.8 + .3 * noise(256, 256, 50, 50, 2))[..., None]
def slate():
    im = stone(256, 256, 77, (52, 60, 66)); p = Pen(256, 256, 128, 128, 220)
    for i in range(9): p.line([(8 + (i % 2) * 6, 10 + i * 10), (50 + (i * 17) % 40, 11 + i * 10)], (216, 214, 200), 1.6)
    return paint(im, p, 5, .4)
def moss(): n = noise(256, 256, 40, 40, 61); m = noise(256, 256, 6, 6, 62); return np.array((74, 98, 42), np.float32) * (.45 + .7 * n + .35 * m)[..., None]
def wolf():   # a white wolf's head on blue, one ear missing
    im = cloth((40, 62, 118), 63); p = Pen(256, 256, 128, 132, 200); W = (232, 232, 226); D = (40, 62, 118)
    p.shape([(20, 44), (26, 10), (42, 28), (58, 28), (66, 24), (78, 42), (74, 62), (60, 74), (56, 94), (44, 94), (40, 74), (24, 62)], W)
    p.shape([(32, 48), (44, 52), (36, 56)], D); p.shape([(68, 48), (56, 52), (64, 56)], D); p.shape([(45, 84), (55, 84), (50, 91)], D); p.line([(50, 58), (50, 80)], (176, 180, 186), 2.5)
    im = paint(im, p, 5, .25); im[:10] = im[-10:] = (206, 154, 62); im[:, :10] = im[:, -10:] = (206, 154, 62); return im * (.8 + .3 * noise(256, 256, 30, 30, 64))[..., None]
T = {'moss': moss, 'wolf': wolf, 'wood': lambda: planks(256, 256, 11, (112, 74, 42), 3), 'dark': lambda: planks(256, 256, 12, (74, 44, 26), 3), 'grey': lambda: planks(256, 256, 13, (126, 112, 92), 4), 'walnut': lambda: lin(256, 256, (92, 50, 28), 14, 3, 50),
     'iron': lambda: stone(128, 128, 15, (74, 76, 82)), 'brass': lambda: stone(128, 128, 16, (206, 154, 62)), 'silver': lambda: stone(128, 128, 17, (190, 194, 202)), 'leather': lambda: stone(256, 256, 18, (122, 66, 34)), 'black': lambda: stone(128, 128, 19, (34, 30, 30)),
     'red': lambda: cloth((146, 28, 30), 20), 'blue': lambda: cloth((44, 62, 112), 22), 'linen': lambda: cloth((206, 192, 160), 23), 'violet': lambda: cloth((74, 42, 96), 24), 'felt': lambda: cloth((28, 92, 58), 25), 'straw': straw, 'grain': lambda: straw(9, (224, 178, 84)), 'fleece': fleece,
     'marble': lambda: stone(256, 256, 26, (212, 200, 190)), 'grey_stone': lambda: stone(256, 256, 27, (112, 112, 112)), 'web': web, 'webh': lambda: web(6, True), 'silk': silk, 'banner': lambda: horse_banner((128, 24, 28), (238, 226, 200)), 'ghost': ghost, 'books': books, 'coins': coins,
     'crys': lambda: crystal((170, 110, 255)), 'cryb': lambda: crystal((96, 190, 255)), 'egg': lambda: stone(128, 128, 28, (214, 206, 176)), 'glow': lambda: np.full((32, 32, 3), (255, 196, 96), np.float32), 'water': lambda: lin(128, 128, (52, 96, 112), 29, 12, 12, .5), 'weave': rugwool, 'paper': lambda: stone(128, 128, 30, (224, 206, 164)), 'slate': slate, 'bone': lambda: stone(128, 128, 32, (214, 200, 168)), 'moss': lambda: stone(256, 256, 33, (70, 112, 52)), 'cap': lambda: crystal((64, 220, 190))}
ALPHA = {'web', 'webh', 'banner', 'ghost'}; EMIT = {'glow': (1.6, 1.2, .6), 'ghost': (.9, 1.1, 1.4), 'crys': (.55, .35, .9), 'cryb': (.3, .6, .95), 'cap': (.25, .8, .65), 'coins': (.12, .09, .02)}; TWO = {'web', 'webh', 'ghost', 'banner'}
_png = {}
def png(m):
    if m not in _png:
        im = T[m](); im = clip(im, 0, 255).astype(np.uint8); im = im[..., [2, 1, 0] + ([3] if im.shape[2] == 4 else [])]; _png[m] = cv2.imencode('.png', im)[1].tobytes()
    return _png[m]
def write(name):
    pos, nor, uv, prims, views, accs, blob = [], [], [], [], [], [], bytearray(); mats = []
    def put(data, target=None):
        while len(blob) % 4: blob.append(0)
        v = {'buffer': 0, 'byteOffset': len(blob), 'byteLength': len(data)}; blob.extend(data)
        if target: v['target'] = target
        views.append(v); return len(views) - 1
    by = {}
    for mesh in M.values():
        for mat, fs in mesh.items(): by.setdefault(mat, []).extend(fs)
    for mat, fs in by.items():
        mats.append(mat); Pp, N, U, I = [], [], [], []
        for pts, u in fs:
            pts = [V(p[0], p[2], -p[1]) for p in pts]; n = sum(np.cross(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))); L = np.linalg.norm(n)
            if L < 1e-6: continue
            b = len(Pp); Pp += pts; N += [n / L] * len(pts); U += u
            for i in range(1, len(pts) - 1): I += [b, b + i, b + i + 1]
        A = np.array(Pp, np.float32); k = len(accs)
        accs += [{'bufferView': put(A.tobytes(), 34962), 'componentType': 5126, 'count': len(A), 'type': 'VEC3', 'min': A.min(0).tolist(), 'max': A.max(0).tolist()},
                 {'bufferView': put(np.array(N, np.float32).tobytes(), 34962), 'componentType': 5126, 'count': len(A), 'type': 'VEC3'},
                 {'bufferView': put(np.array(U, np.float32).tobytes(), 34962), 'componentType': 5126, 'count': len(A), 'type': 'VEC2'},
                 {'bufferView': put(np.array(I, np.uint32).tobytes(), 34963), 'componentType': 5125, 'count': len(I), 'type': 'SCALAR'}]
        prims.append({'attributes': {'POSITION': k, 'NORMAL': k + 1, 'TEXCOORD_0': k + 2}, 'indices': k + 3, 'material': len(mats) - 1})
    nodes = [{'name': name, 'mesh': 0}]; meshes = [{'name': name, 'primitives': prims}]
    if COL.get(name):   # plain boxes nobody sees
        Pp, I = [], []
        for x0, x1, y0, y1, z0, z1 in COL[name]:
            b = len(Pp); Pp += [V(x, z, -y) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
            for q in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)): I += [b + q[0], b + q[1], b + q[2], b + q[0], b + q[2], b + q[3]]
        A = np.array(Pp, np.float32); k = len(accs)
        accs += [{'bufferView': put(A.tobytes(), 34962), 'componentType': 5126, 'count': len(A), 'type': 'VEC3', 'min': A.min(0).tolist(), 'max': A.max(0).tolist()}, {'bufferView': put(np.array(I, np.uint32).tobytes(), 34963), 'componentType': 5125, 'count': len(I), 'type': 'SCALAR'}]
        nodes.append({'name': 'collision_' + name, 'mesh': 1}); meshes.append({'name': 'collision_' + name, 'primitives': [{'attributes': {'POSITION': k}, 'indices': k + 1, 'material': 0}]})
    images = [{'name': 'the_exiles_prop_' + m, 'mimeType': 'image/png', 'bufferView': put(png(m))} for m in mats]; ms = []
    for i, m in enumerate(mats):
        d = {'name': m, 'pbrMetallicRoughness': {'baseColorTexture': {'index': i}, 'metallicFactor': 0, 'roughnessFactor': .9}, 'doubleSided': m in TWO}
        if m in ALPHA: d['alphaMode'] = 'MASK' if m == 'banner' else 'BLEND'; d.update({'alphaCutoff': .35} if m == 'banner' else {})
        if m in EMIT: d['emissiveFactor'] = [min(1, x) for x in EMIT[m]]; d['emissiveTexture'] = {'index': i}
        ms.append(d)
    j = json.dumps({'asset': {'version': '2.0'}, 'scene': 0, 'scenes': [{'nodes': list(range(len(nodes)))}], 'nodes': nodes, 'meshes': meshes, 'materials': ms, 'textures': [{'source': i, 'sampler': 0} for i in range(len(mats))], 'samplers': [{'magFilter': 9729, 'minFilter': 9987}], 'images': images,
                    'buffers': [{'byteLength': len(blob) + (-len(blob) % 4)}], 'bufferViews': views, 'accessors': accs}).encode(); j += b' ' * (-len(j) % 4); blob.extend(b'\0' * (-len(blob) % 4))
    open(f'{HERE}/art/props/the_exiles_{name}.glb', 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(j) + len(blob)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(blob), 0x004E4942) + bytes(blob))
    zs = [p[2] for mesh in M.values() for fs in mesh.values() for pts, _ in fs for p in pts]; ys = [p[1] for mesh in M.values() for fs in mesh.values() for pts, _ in fs for p in pts]; M.clear(); return max(zs) - min(zs), min(zs), max(ys)
# ---------------------------------------------------------------- shapes
def lump(mat, x, y, z, rx, ry, rz, seed, n=9, tile=70):
    g = random.Random(seed); rings = []
    for h, r in ((0, 1.0), (.35, 1.0), (.7, .72), (.93, .36)): rings.append([V(x + rx * r * g.uniform(.86, 1.1) * math.cos(2 * math.pi * i / n), y + ry * r * g.uniform(.86, 1.1) * math.sin(2 * math.pi * i / n), z + rz * h) for i in range(n)])
    mid = V(x, y, z)
    for a, b in zip(rings, rings[1:]):
        for i in range(n):
            j = (i + 1) % n
            for t in ((a[i], a[j], b[j]), (a[i], b[j], b[i])): face('m', mat, t, sum(t) / 3 - mid, None, tile)
    top = V(x, y, z + rz)
    for i in range(n): t = (rings[-1][i], rings[-1][(i + 1) % n], top); face('m', mat, t, V(0, 0, 1), None, tile)
def B(mat, x0, x1, y0, y1, z0, z1, tile=96, **k): box('m', mat, x0, x1, y0, y1, z0, z1, tile=tile, **k)
def beamx(mat, a, b, r, tile=96): beam('m', mat, a, b, r, tile=tile)
def bell(x, y, z, s): drum('m', 'brass', x, y, z, [(0, 16 * s), (6 * s, 13 * s), (18 * s, 10 * s), (28 * s, 7 * s), (33 * s, 3 * s)], n=10, tile=64)
def saddle(x, y, z):
    for a, b in (((-26, 0), (-14, 9)), ((-14, 9), (12, 7)), ((12, 7), (26, 16))):
        hexa('m', 'leather', [(x + a[0], y - 15, z + a[1] - 5), (x + b[0], y - 15, z + b[1] - 5), (x + b[0], y + 15, z + b[1] - 5), (x + a[0], y + 15, z + a[1] - 5), (x + a[0], y - 10, z + a[1] + 3), (x + b[0], y - 10, z + b[1] + 3), (x + b[0], y + 10, z + b[1] + 3), (x + a[0], y + 10, z + a[1] + 3)], 60)
    for s in (-1, 1): B('red', x - 22, x + 18, y + s * 17 - 1.5, y + s * 17 + 1.5, z - 34, z + 4, 60); beamx('leather', (x, y + s * 20, z), (x, y + s * 21, z - 38), 1.8); B('iron', x - 5, x + 5, y + s * 21 - 3, y + s * 21 + 3, z - 47, z - 38)
def candle(x, y, z, h=16): drum('m', 'linen', x, y, z, [(0, 3), (h, 2.6)], n=6); drum('m', 'glow', x, y, z + h, [(0, 1.2), (4, 2.4), (10, .4)], n=5)
def mug(x, y, z): drum('m', 'wood', x, y, z, [(0, 6), (12, 5.4)], n=8, cap='linen'); B('iron', x + 5, x + 9, y - 1, y + 1, z + 3, z + 9)
F = {}; WALL = set()
def prop(wall=False):
    def d(f): F[f.__name__] = f; wall and WALL.add(f.__name__); return f
    return d
@prop()
def manger():
    for x in (-34, 34):
        for s in (-1, 1): beamx('dark', (x, s * 18, 0), (x, -s * 14, 46), 3.4)
    for s in (-1, 1): hexa('m', 'grey', [(-40, s * 4, 22), (40, s * 4, 22), (40, s * 8, 20), (-40, s * 8, 20), (-40, s * 20, 50), (40, s * 20, 50), (40, s * 24, 48), (-40, s * 24, 48)], 90)
    for x in (-40, 37): hexa('m', 'grey', [(x, -6, 20), (x + 3, -6, 20), (x + 3, 6, 20), (x, 6, 20), (x, -21, 50), (x + 3, -21, 50), (x + 3, 21, 50), (x, 21, 50)], 90)
    lump('straw', 0, 0, 38, 36, 18, 24, 1)
@prop()
def saddlerack():
    for y in (-130, 130):
        for s in (-1, 1): beamx('dark', (s * 24, y, 0), (0, y, 72), 4)
        B('dark', -16, 16, y - 2, y + 2, 26, 32)
    beamx('wood', (0, -142, 72), (0, 142, 72), 5)
    n = {'m': None}
    for k, y in enumerate((-86, 0, 86)):
        keep = {m: {t: list(f) for t, f in v.items()} for m, v in M.items()}; M.clear(); saddle(0, 0, 80)
        for mat, fs in M['m'].items(): keep.setdefault('m', {}).setdefault(mat, []).extend([([V(-p[1], p[0] + y, p[2]) for p in pts], u) for pts, u in fs])
        M.clear(); M.update(keep)
@prop()
def trough():
    for x0, x1, y0, y1 in ((-64, 64, -32, -25), (-64, 64, 25, 32), (-64, -57, -25, 25), (57, 64, -25, 25)): B('grey_stone', x0, x1, y0, y1, 0, 42, 110)
    B('grey_stone', -60, 60, -27, 27, 0, 10); face('m', 'water', [(-57, -25, 33), (57, -25, 33), (57, 25, 33), (-57, 25, 33)], (0, 0, 1), None, 90)
    for x in (-40, 40): B('iron', x - 3, x + 3, -34, -31, 6, 40)
@prop()
def bunk():
    for x in (-44, 44):
        for y in (-74, 74): B('dark', x - 4, x + 4, y - 4, y + 4, 0, 52 if y > 0 else 38)
    for x in (-44, 44): B('wood', x - 2, x + 2, -74, 74, 18, 27)
    for y in (-74, 74): B('wood', -44, 44, y - 2, y + 2, 18, 27)
    B('wood', -42, 42, 72, 75, 32, 48); B('linen', -40, 40, -70, 70, 24, 32); B('red', -43, 43, -72, 30, 30, 35, 80); B('linen', -28, 28, 42, 68, 31, 40, 60)
    B('leather', -16, 14, -96, -80, 0, 16, 60); B('iron', -3, 1, -97, -95, 6, 11)
@prop()
def desk():
    B('walnut', -52, 52, -34, 34, 40, 45); B('walnut', -48, -20, -30, 30, 0, 40); B('walnut', 20, 48, -30, 30, 0, 40); B('walnut', -20, 20, 26, 30, 12, 40)
    for z in (6, 18, 30):
        for x in (-34, 34): B('dark', x - 11, x + 11, -32, -30, z, z + 9); B('brass', x - 2, x + 2, -34, -32, z + 3, z + 6)
    hexa('m', 'paper', [(-22, -20, 45), (8, -26, 45), (14, 6, 45), (-16, 12, 45), (-22, -20, 46), (8, -26, 46), (14, 6, 46), (-16, 12, 46)], fit=True); B('leather', 20, 42, -8, 20, 45, 53); B('paper', 21, 41, -9, 19, 47, 51)
    drum('m', 'black', -36, 16, 45, [(0, 5), (6, 5), (8, 3)], n=8); candle(38, 26, 45)
@prop(True)
def banner():
    beamx('dark', (-58, 8, 178), (58, 8, 178), 3.2)
    for x in (-60, 60): drum('m', 'brass', x, 8, 174, [(0, 4), (4, 6), (8, 4)], n=6)
    panel('m', 'banner', (0, 7, 88), (48, 0, 0), (0, 0, 88), (0, -1, 0)); B('iron', -3, 3, 8, 13, 172, 184)
@prop(True)
def lances():
    for z in (30, 118): B('dark', -76, 76, 4, 13, z, z + 10)
    for i, x in enumerate((-60, -36, -12, 12, 36, 60)):
        beamx('wood', (x, 0, 4), (x + 3, 2, 158), 2.6); drum('m', 'silver', x + 3, 2, 158, [(0, 4), (8, 5), (28, .5)], n=4)
        hexa('m', ('red', 'linen')[i % 2], [(x + 4, 1, 134), (x + 28, 1, 141), (x + 28, 2, 141), (x + 4, 2, 134), (x + 4, 1, 153), (x + 28, 1, 146), (x + 28, 2, 146), (x + 4, 2, 153)], 60)
@prop(True)
def tack():
    B('dark', -74, 74, 8, 14, 60, 74)
    for i, x in enumerate((-58, -30, -2, 26, 54)):
        beamx('iron', (x, 8, 66), (x, -2, 69), 1.6); r = 11 + i % 2 * 3
        for a in range(10):
            u, v = 2 * math.pi * a / 10, 2 * math.pi * (a + 1) / 10; f = lambda t: (x + r * math.sin(t), 0 + (i % 2), 66 - r * 1.7 + r * 1.7 * math.cos(t)); beamx('leather', f(u), f(v), 1.6, 40)
        beamx('leather', (x - r, 1, 66 - r * 1.7), (x + r, 1, 66 - r * 1.7), 1.4); B('brass', x - 5, x + 5, -1.5, .5, 66 - r * 3.4 - 8, 66 - r * 3.4 - 1)
@prop()
def haypile(): lump('straw', 0, 0, 0, 84, 66, 58, 3, 12, 90); lump('straw', 48, -30, 0, 46, 38, 30, 4, 9, 90); beamx('wood', (-30, -20, 30), (-74, -50, 118), 2); beamx('iron', (-30, -20, 30), (-22, -14, 14), 1.4)
@prop()
def quintain():
    B('dark', -40, 40, -6, 6, 0, 8); B('dark', -6, 6, -40, 40, 0, 8); beamx('wood', (0, 0, 6), (0, 0, 118), 6); beamx('wood', (-70, 0, 122), (76, 0, 122), 4.5); drum('m', 'iron', 0, 0, 116, [(0, 9), (12, 9)], n=8)
    drum('m', 'straw', -56, 0, 84, [(0, 15), (18, 20), (34, 13)], n=9, tile=70); drum('m', 'linen', -56, 0, 126, [(0, 9), (10, 12), (22, 5)], n=9); B('black', -64, -48, -13, -11, 132, 135)
    drum('m', 'iron', -56, 0, 142, [(0, 13), (3, 11), (14, 4)], n=9); B('red', -76, -36, -23, -20, 88, 116, 60)
    beamx('leather', (70, 0, 120), (70, 0, 92), 1.6); drum('m', 'leather', 70, 0, 68, [(0, 7), (10, 13), (22, 8), (26, 3)], n=8, tile=50)
@prop()
def dutypost():
    beamx('dark', (0, 0, 0), (0, 0, 132), 8); drum('m', 'dark', 0, 0, 128, [(0, 14), (6, 14), (14, 3)], n=4)
    panel('m', 'slate', (0, -10, 88), (24, 0, 0), (0, 0, 24), (0, -1, 0)); B('wood', -27, 27, -10, -8, 61, 115)
    for i in range(20): a = (-1) ** i; B('iron', a * 8 - 1, a * 8 + 1.5, -8 + (i % 4) * 5, -6 + (i % 4) * 5, 14 + i * 2.2, 16 + i * 2.2)
@prop()
def tiltpost(): 
    B('dark', -14, 14, -14, 14, 0, 6); beamx('wood', (0, 0, 4), (0, 0, 96), 4.5)
    for r, m, y in ((20, 'linen', -5), (13, 'red', -6.5), (6, 'brass', -8)):
        ring = [(r * math.cos(2 * math.pi * i / 14), y, 100 + r * math.sin(2 * math.pi * i / 14)) for i in range(14)]; face('m', m, ring, (0, -1, 0), None, 60)
        if m == 'linen': face('m', 'wood', [(p[0], 1, p[2]) for p in ring], (0, 1, 0), None, 60); [face('m', 'dark', [ring[i], ring[(i + 1) % 14], (ring[(i + 1) % 14][0], 1, ring[(i + 1) % 14][2]), (ring[i][0], 1, ring[i][2])], (ring[i][0], 0, ring[i][2] - 100), None, 40) for i in range(14)]
@prop()
def ghosthorse(): panel('m', 'ghost', (0, 0, 92), (96, 0, 0), (0, 0, 92), (0, -1, 0))
@prop()
def loom():
    for x in (-84, 84): B('dark', x - 5, x + 5, -8, 8, 0, 150); B('dark', x - 6, x + 6, -30, 30, 0, 9)
    for z in (22, 144): beamx('wood', (-92, 0, z), (92, 0, z), 6)
    B('weave', -70, 70, -3, 0, 24, 84, 128); 
    for i in range(24): x = -69 + i * 6; beamx('linen', (x, -1.5, 84), (x, -1.5, 140), .8)
    B('wood', -78, 78, -9, -4, 92, 98); B('wood', 20, 44, -12, -6, 86, 90); lump('red', -104, -12, 0, 13, 13, 16, 5, 7, 40); lump('blue', -108, 14, 0, 12, 12, 15, 6, 7, 40)
@prop()
def woolbale():
    B('linen', -46, 46, -30, 30, 0, 44, 70); lump('fleece', 0, 0, 42, 42, 27, 16, 7, 10)
    for x in (-22, 22): B('leather', x - 2, x + 2, -31.5, 31.5, 0, 46)
@prop()
def fleeces(): lump('fleece', 0, 0, 0, 62, 48, 34, 8, 11); lump('fleece', 40, -26, 0, 36, 30, 24, 9, 9); lump('fleece', -34, 22, 14, 34, 30, 32, 10, 9)
@prop(True)
def crooks():
    B('wood', -66, 66, 8, 13, 100, 112)
    for i, x in enumerate((-52, -28, -4, 20)):
        beamx('wood', (x, 4, 2), (x, 5, 128), 2.2); pts = [(x + 11 - 11 * math.cos(a), 5, 128 + 12 * math.sin(a)) for a in np.linspace(0, 3.7, 7)]
        for a, b in zip(pts, pts[1:]): beamx('wood', a, b, 2)
    B('linen', 34, 60, 2, 9, 44, 104, 60); beamx('iron', (47, 8, 106), (47, 0, 108), 1.5)
@prop()
def pew():
    B('walnut', -96, 96, -20, 14, 26, 31); hexa('m', 'walnut', [(-96, 13, 30), (96, 13, 30), (96, 18, 30), (-96, 18, 30), (-96, 20, 74), (96, 20, 74), (96, 24, 74), (-96, 24, 74)], 96)
    for x in (-96, -3, 90): B('dark', x, x + 6, -20, 20, 0, 27)
    for x in (-98, 94): B('dark', x, x + 5, -21, 25, 0, 52); B('dark', x - 1, x + 6, 15, 27, 50, 84)
@prop()
def chimes():
    for x in (-36, 36): B('wood', x - 4, x + 4, -5, 5, 0, 92); B('wood', x - 6, x + 6, -18, 18, 0, 6)
    B('wood', -46, 46, -5, 5, 88, 97)
    for i, (x, s) in enumerate(((-24, .62), (-9, .5), (5, .42), (17, .34), (27, .27))): beamx('iron', (x, 0, 88), (x, 0, 82), .8); drum('m', 'silver', x, 0, 82 - 33 * s, [(0, 16 * s), (6 * s, 13 * s), (18 * s, 10 * s), (28 * s, 7 * s), (33 * s, 3 * s)], n=10, tile=64)
@prop()
def bellstand():
    for x in (-24, 24): beamx('dark', (x, 0, 0), (x * .8, 0, 56), 3)
    B('dark', -28, 28, -4, 4, 54, 61); bell(0, 0, 14, 1.15)
@prop()
def dicetable():
    for x in (-98, 98):
        for y in (-52, 52): drum('m', 'dark', x, y, 0, [(0, 9), (8, 6), (30, 8), (40, 9)], n=8)
    B('walnut', -112, 112, -64, 64, 38, 46); B('felt', -102, 102, -54, 54, 46, 47.5, 90)
    for a in ((-112, 112, -64, -54), (-112, 112, 54, 64), (-112, -102, -54, 54), (102, 112, -54, 54)): B('walnut', *a, 46, 52)
    B('linen', -100, 100, -1, 1, 47.5, 48.2)
    for x, y, r in ((-14, 14, 4), (4, 22, 4)): B('bone', x - 5, x + 5, y - 5, y + 5, 47.5, 57.5, 20); [B('black', x + a - 1, x + a + 1, y + b - 1, y + b + 1, 57.5, 58) for a in (-2.5, 2.5) for b in (-3, 0, 3)]
    drum('m', 'leather', 36, 18, 47.5, [(0, 7), (17, 9)], n=9, cap='black'); lump('coins', 68, -26, 47, 20, 16, 12, 11, 9, 40); lump('coins', -70, 28, 47, 14, 12, 8, 12, 8, 40); mug(-82, -30, 47); mug(84, 34, 47); candle(0, -40, 47)
@prop()
def bar():
    B('dark', -160, 160, -22, 22, 0, 60, 96); B('walnut', -166, 166, -29, 29, 60, 67)
    for i in range(6): x = -134 + i * 53.5; B('walnut', x - 21, x + 21, -25, -22, 10, 52)
    for x, y in ((-120, -8), (-96, 6), (-20, -4), (60, 8), (118, -6)): mug(x, y, 67)
    for x, m in ((20, 'moss'), (32, 'blue'), (92, 'red')): drum('m', m, x, 14, 67, [(0, 5), (14, 5), (19, 2), (26, 2)], n=8)
    beamx('brass', (-156, -34, 12), (156, -34, 12), 1.8)
@prop()
def shelf():
    for x in (-82, 76): B('dark', x, x + 6, -18, 18, 0, 168)
    B('dark', -80, 80, 15, 18, 0, 168)
    for z in (4, 44, 84, 124, 162): B('wood', -78, 78, -18, 16, z, z + 4)
    g = random.Random(5)
    for z in (8, 48, 88, 128):
        x = -66
        while x < 64:
            k = g.random(); 
            if k < .3: drum('m', g.choice(('silver', 'brass')), x, -2, z, [(0, 7), (3, 4), (12, 3), (20, 8)], n=8)
            elif k < .55: B(g.choice(('leather', 'red', 'blue')), x - 8, x + 8, -10, 8, z, z + g.uniform(12, 22), 40)
            elif k < .8: drum('m', g.choice(('moss', 'violet', 'linen')), x, 0, z, [(0, 6), (12, 6), (17, 2.4), (22, 2.6)], n=8)
            else: lump('coins', x, 0, z, 9, 8, 7, int(x) + z, 7, 40)
            x += g.uniform(20, 27)
@prop()
def counter():
    B('walnut', -160, 160, -30, 30, 0, 44, 128); B('dark', -166, 166, -36, 36, 44, 50)
    for i in range(5): x = -124 + i * 62; B('dark', x - 26, x + 26, -32, -30, 8, 38)
    beamx('brass', (70, 0, 50), (70, 0, 88), 1.6); beamx('brass', (48, 0, 86), (92, 0, 90), 1.3)
    for x, z in ((48, 66), (92, 70)): drum('m', 'brass', x, 0, z, [(0, 5), (3, 11)], n=9); beamx('brass', (x, 0, z + 3), (x, 0, z + 18), .5)
    lump('coins', -20, -4, 50, 20, 14, 9, 14, 8, 40); B('leather', -110, -76, -16, 12, 50, 58); B('silver', 112, 132, -8, 8, 50, 56); candle(-138, 14, 50)
@prop()
def coinheap(): lump('coins', 0, 0, 0, 60, 48, 32, 15, 12, 60); lump('coins', 44, -24, 0, 30, 24, 14, 16, 9, 60); drum('m', 'brass', -14, 4, 22, [(0, 9), (4, 5), (14, 4), (26, 13)], n=9); B('silver', 6, 26, -8, 10, 24, 30, 30)
@prop(True)
def webwall(): panel('m', 'web', (0, 9, 90), (92, 0, 0), (0, 0, 90), (0, -1, 0))
@prop(True)
def webcorner(): panel('m', 'webh', (0, 9, 70), (70, 0, 0), (0, 0, 70), (0, -1, 0))
@prop()
def webveil():
    panel('m', 'web', (0, 0, 120), (120, 0, 0), (0, 0, 120), (0, -1, 0)); panel('m', 'web', (18, 26, 130), (100, 24, 0), (0, 0, 110), (0, -1, 0))
@prop()
def cocoon():
    drum('m', 'silk', 0, 0, 0, [(0, 12), (14, 23), (44, 27), (78, 22), (98, 16), (112, 6)], n=10, tile=70); beamx('silk', (0, 0, 108), (4, 2, 168), 2); beamx('silk', (0, 0, 108), (-16, 6, 168), 1.4)
    for a in range(5): beamx('silk', (20 * math.cos(a), 20 * math.sin(a), 12), (52 * math.cos(a * 1.3), 52 * math.sin(a * 1.3), 0), 1.2)
@prop()
def eggs():
    g = random.Random(9)
    for i in range(13): a, r = g.uniform(0, 6.28), g.uniform(0, 46); s = g.uniform(9, 16); drum('m', 'egg', r * math.cos(a), r * math.sin(a), 0, [(0, s * .5), (s * .7, s), (s * 1.6, s * .8), (s * 2.1, s * .25)], n=8, tile=40)
@prop()
def crystals():
    g = random.Random(4)
    for i in range(11): a, r = g.uniform(0, 6.28), g.uniform(0, 40); h = g.uniform(34, 130) * (1 - r / 70); w = h * .12 + 3; x, y = r * math.cos(a), r * math.sin(a); lx, ly = x * .7, y * .7; m = 'crys' if i % 3 else 'cryb'; n = 6; q = lambda k, rr, dx, dy, z: (x + dx + rr * math.cos(k * math.pi / 3), y + dy + rr * math.sin(k * math.pi / 3), z); 
    g = random.Random(4)
    for i in range(11):
        a, r = g.uniform(0, 6.28), g.uniform(0, 40); h = g.uniform(34, 130) * (1 - r / 70); w = h * .1 + 3.5; x, y = r * math.cos(a), r * math.sin(a); m = 'crys' if i % 3 else 'cryb'
        q = lambda k, rr, t: V(x * (1 + .9 * t) + rr * math.cos(k * math.pi / 3), y * (1 + .9 * t) + rr * math.sin(k * math.pi / 3), h * t - 4 * (t == 0)); mid = V(x * 1.4, y * 1.4, h * .5)
        for k in range(6): f = [q(k, w, 0), q(k + 1, w, 0), q(k + 1, w * .9, .78), q(k, w * .9, .78)]; face('m', m, f, sum(f) / 4 - V(*(x * 1.35, y * 1.35, h * .39)), None, 60); f = [q(k, w * .9, .78), q(k + 1, w * .9, .78), q(0, 0, 1)]; face('m', m, f, V(math.cos((k + .5) * math.pi / 3), math.sin((k + .5) * math.pi / 3), .6), None, 60)
@prop()
def glowcaps():
    g = random.Random(6)
    for i in range(9): a, r = g.uniform(0, 6.28), g.uniform(4, 50); s = g.uniform(.5, 1.4); x, y = r * math.cos(a), r * math.sin(a); drum('m', 'bone', x, y, 0, [(0, 4 * s), (30 * s, 3 * s)], n=6); drum('m', 'cap', x, y, 28 * s, [(0, 15 * s), (6 * s, 13 * s), (13 * s, 5 * s), (15 * s, 1)], n=9, tile=50); face('m', 'cap', [(x + 15 * s * math.cos(k * 2 * math.pi / 9), y + 15 * s * math.sin(k * 2 * math.pi / 9), 28 * s) for k in range(9)], (0, 0, -1), None, 50)
@prop()
def grainheap(): lump('grain', 0, 0, 0, 96, 78, 52, 17, 12, 80); lump('grain', 70, 40, 0, 44, 40, 24, 18, 9, 80); B('wood', -50, -24, -72, -60, 0, 18)
@prop()
def hanglamp():
    beamx('iron', (0, 0, 40), (0, 0, 92), 1.2); drum('m', 'iron', 0, 0, 34, [(0, 14), (4, 12), (10, 3)], n=6); drum('m', 'iron', 0, 0, 0, [(0, 9), (4, 12)], n=6); drum('m', 'glow', 0, 0, 5, [(0, 6), (16, 7), (26, 4)], n=6)
    for k in range(6): a = k * math.pi / 3; beamx('iron', (12 * math.cos(a), 12 * math.sin(a), 3), (13 * math.cos(a), 13 * math.sin(a), 35), 1)
@prop()
def roots():
    g = random.Random(12)
    for i in range(9):
        p = V(g.uniform(-50, 50), g.uniform(-34, 34), 170); r = g.uniform(4, 8)
        for k in range(6): q = p + V(g.uniform(-17, 17), g.uniform(-14, 14), -g.uniform(18, 32)); beamx('dark', p, q, r * (1 - k * .15), 60); p = q
@prop()
def smalltable():
    for x in (-24, 24):
        for y in (-44, 44): B('dark', x - 4, x + 4, y - 4, y + 4, 0, 38)
    B('walnut', -29, 29, -53, 53, 38, 44); mug(-8, -30, 44); mug(12, 18, 44); candle(4, -6, 44, 12); B('linen', -20, -4, 22, 40, 44, 45.5)
@prop()
def stool():
    drum('m', 'walnut', 0, 0, 22, [(0, 19), (6, 20)], n=10)
    for a in (0.4, 2.5, 4.6): beamx('dark', (17 * math.cos(a), 17 * math.sin(a), 0), (10 * math.cos(a), 10 * math.sin(a), 22), 2.6)
# ---- 0.8.0: what is left of the first year, fifty years on (Castle Ironfist, the game's own map)
@prop()
def oldpillar():   # one of the four boundary pillars: leaning, mossy, the king's badge worn flat
    drum('m', 'grey_stone', 0, 0, 0, [(0, 46), (14, 44), (18, 34)], n=8, tile=110)
    a = V(0, 0, 14); b = V(16, 6, 250); beamx('grey_stone', a, b, 25, 110); lump('grey_stone', 18, 7, 240, 28, 26, 30, 41, 7, 90); lump('grey_stone', -52, -30, 0, 30, 24, 22, 42, 7, 90)
    drum('m', 'brass', 8, -26, 150, [(0, 0), (.1, 15), (1, 15)], n=10) if False else None
    B('slate', -8, 26, -30, -24, 120, 166); B('brass', -10, 28, -28, -24, 118, 121); B('brass', -10, 28, -28, -24, 165, 168)
    lump('moss', -6, -18, 0, 40, 20, 10, 43, 9, 60); lump('moss', 16, 10, 262, 24, 20, 9, 44, 7, 60)
@prop()
def emptystone():   # the stone the sword came out of
    lump('grey_stone', 0, 0, 0, 74, 58, 74, 51, 10, 110); lump('grey_stone', 58, -34, 0, 34, 28, 26, 52, 8, 90); B('black', -9, 9, -3, 3, 60, 75); lump('moss', -40, -28, 0, 44, 30, 14, 53, 9, 60)
    B('brass', -20, 20, -61, -57, 20, 36)
@prop()
def wolfstone():   # Lord Kilburn's: a plain stone, a white wolf on blue
    B('grey_stone', -52, 52, -24, 24, 0, 20, 110); B('grey_stone', -38, 38, -14, 14, 20, 130, 110); drum('m', 'grey_stone', 0, 0, 130, [(0, 0.1)], n=3) if False else None
    B('grey_stone', -28, 28, -14, 14, 130, 146, 110); panel('m', 'wolf', (0, -15, 92), (28, 0, 0), (0, 0, 28), (0, -1, 0)); B('brass', -31, 31, -16, -14, 61, 64); B('brass', -31, 31, -16, -14, 120, 123)
    for x in (-30, -14, 20, 34): lump('moss', x, -26, 0, 9, 7, 7, 60 + x, 6, 40); lump('bone', x, -28, 6, 4, 4, 4, 80 + x, 5, 40)
@prop()
def hitchrail():   # a rail, a full trough, no horses
    for x in (-110, 110): beamx('dark', (x, 40, 0), (x, 40, 84), 7)
    beamx('wood', (-126, 40, 74), (126, 40, 74), 6)
    for x0, x1, y0, y1 in ((-64, 64, -32, -25), (-64, 64, 25, 32), (-64, -57, -25, 25), (57, 64, -25, 25)): B('grey', x0, x1, y0, y1, 0, 40, 110)
    B('grey', -60, 60, -27, 27, 0, 10); face('m', 'water', [(-57, -25, 32), (57, -25, 32), (57, 25, 32), (-57, 25, 32)], (0, 0, 1), None, 90)
    for i, x in enumerate((-92, -78, 84, 98)): beamx('leather', (x, 33, 74), (x + 3, 33, 40), 1.6); beamx('leather', (x + 3, 33, 40), (x + 10, 33, 74), 1.6)
@prop()
def crookpost():   # a crook planted upright and a ring of white flowers
    beamx('wood', (0, 0, 0), (3, 0, 150), 3.4); p = [(3 + 15 + 15 * math.cos(t), 0, 150 + 16 * math.sin(t)) for t in [math.pi - k * math.pi / 5 for k in range(7)]]
    for q, r in zip(p, p[1:]): beamx('wood', q, r, 3.2)
    lump('grey_stone', 0, 0, 0, 22, 20, 12, 71, 8, 60); g = random.Random(40)
    for i in range(40): a = i * 2 * math.pi / 40; r = 78 + g.uniform(-9, 9); x, y = r * math.cos(a), r * math.sin(a); beamx('moss', (x, y, 0), (x + g.uniform(-2, 2), y, 13), .8); lump('bone', x, y, 12, 4.6, 4.6, 4, 90 + i, 5, 30)
# ---- 0.9.1: what the wyrm kept
@prop()
def bridles():   # seven bridles in a heap
    g = random.Random(7); lump('leather', 0, 0, 0, 50, 36, 15, 91, 11, 50)
    for i in range(7):
        a = i * 2 * math.pi / 7; cx, cy, r = 27 * math.cos(a), 19 * math.sin(a), 13 + i % 3 * 3; z = 15 + i % 3 * 3; t0 = g.uniform(-.5, .5); t1 = g.uniform(-.5, .5)
        p = [V(cx + r * math.cos(t), cy + r * math.sin(t), z + r * (t0 * math.cos(t) + t1 * math.sin(t))) for t in [k * math.pi / 5 for k in range(11)]]
        for q, w in zip(p, p[1:]): beamx('leather', q, w, 2.1, 40)
        drum('m', 'iron', p[2][0], p[2][1], p[2][2] - 2, [(0, 4), (3, 4)], n=8); B('brass', p[7][0] - 3, p[7][0] + 3, p[7][1] - 3, p[7][1] + 3, p[7][2] - 2, p[7][2] + 3)
        beamx('leather', p[5], V(cx * 2.1, cy * 2.2, 2), 1.8, 40)
@prop()
def dullhorn():   # the company horn, lying on the heap
    p = [V(-34 + 68 * k / 9, -4 + 16 * math.sin(math.pi * k / 9), 24 + 15 * (k / 9) ** 2) for k in range(10)]
    for k, (q, w) in enumerate(zip(p, p[1:])): beamx('brass', q, w, 1.6 + 7.5 * (k / 8) ** 1.6, 50)
    for k in (2, 5): beamx('red', p[k], p[k] + (p[k + 1] - p[k]) * .4, 4.6 + k, 40)
exec(open(HERE + '/tools/props_wild.py', encoding='utf-8').read())
if __name__ == '__main__':
    out = {}
    for n in (sys.argv[1:] or F):
        F[n](); h, z0, y1 = write(n); out[n] = [round(h, 1), round(z0, 1), n in WALL]
    if len(sys.argv) == 1: json.dump(out, open(HERE + '/art/props/index.json', 'w'), indent=0)
    print(len(out), out)
