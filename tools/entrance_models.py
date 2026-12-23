#!/usr/bin/env python3
"""The four ways in, as models in map coordinates (x east, y north, z up): studio/pass/ent_*.glb. One mesh a BModel;
the mesh called `door` runs the click. Usage: entrance_models.py <export.json of the built pass, for the ground>"""
import json, struct, math, random, os, sys
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open(sys.argv[1]))['map']['terrain'] if len(sys.argv) > 1 else None
def ground(x, y):
    fx, fy = x / 512 + 64, 64 - y / 512; i, j = int(fx), int(fy); u, v = fx - i, fy - j
    h = lambda a, b: T['height_map'][b * 128 + a] * 32
    return (h(i, j) * (1 - u) + h(i + 1, j) * u) * (1 - v) + (h(i, j + 1) * (1 - u) + h(i + 1, j + 1) * u) * v
M = {}
def V(*a): return np.array(a, float)
def face(mesh, mat, pts, out, uv=None, tile=192.0):
    """a convex face seen from the side `out` points to; uv None: tiled by size"""
    pts = [V(*p) for p in pts]
    n = sum(np.cross(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts)))
    if np.dot(n, V(*out)) < 0: pts = pts[::-1]; uv = uv[::-1] if uv else None
    if uv is None:
        a = int(np.argmax(np.abs(n)))
        uv = [((p[1] if a == 0 else p[0]) / tile, (-p[2] if a != 2 else -p[1]) / tile) for p in pts]
    M.setdefault(mesh, {}).setdefault(mat, []).append((pts, uv))
def panel(mesh, mat, centre, right, up, out, uvbox=(0, 0, 1, 1)):
    """a picture: `right` and `up` as the looker sees them, half extents"""
    c, r, u = V(*centre), V(*right), V(*up); a, b, d, e = uvbox
    face(mesh, mat, [c - r - u, c + r - u, c + r + u, c - r + u], out, [(a, e), (d, e), (d, b), (a, b)])
def hexa(mesh, mat, p, tile=192.0, fit=False):
    """a block from 8 corners: bottom ring 0-3, top ring 4-7"""
    p = [V(*q) for q in p]; mid = sum(p) / 8
    for f in ((0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
        q = [p[i] for i in f]; out = sum(q) / 4 - mid
        face(mesh, mat, q, out, [(0, 1), (1, 1), (1, 0), (0, 0)] if fit else None, tile)
def box(mesh, mat, x0, x1, y0, y1, z0, z1, **k):
    hexa(mesh, mat, [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], **k)
def beam(mesh, mat, a, b, r, **k):
    a, b = V(*a), V(*b); d = (b - a) / np.linalg.norm(b - a)
    s = np.cross(d, V(0, 0, 1) if abs(d[2]) < .9 else V(1, 0, 0)); s /= np.linalg.norm(s); t = np.cross(d, s)
    ring = lambda c: [c + (s * i + t * j) * r for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    hexa(mesh, mat, ring(a) + ring(b), **k)
def drum(mesh, mat, x, y, z, profile, n=8, cap=None, tile=96.0):
    """rings (height, radius) from the bottom up, round the upright axis"""
    ring = lambda h, r: [V(x + r * math.cos(2 * math.pi * i / n), y + r * math.sin(2 * math.pi * i / n), z + h) for i in range(n)]
    for (h0, r0), (h1, r1) in zip(profile, profile[1:]):
        a, b = ring(h0, r0), ring(h1, r1)
        for i in range(n):
            j = (i + 1) % n; q = [a[i], a[j], b[j], b[i]]; out = (a[i] + a[j]) / 2 - V(x, y, z + h0)
            face(mesh, mat, q, out, None, tile)
    face(mesh, cap or mat, ring(*profile[-1]), (0, 0, 1), None, tile)
def rock(mesh, mat, x, y, z, r, seed, squash=.8):
    g = random.Random(seed); n = 6
    lo = [V(x + r * g.uniform(.8, 1.2) * math.cos(i * math.pi / 3), y + r * g.uniform(.8, 1.2) * math.sin(i * math.pi / 3), z - 8) for i in range(n)]
    hi = [V(x + r * g.uniform(.45, .75) * math.cos(i * math.pi / 3 + .4), y + r * g.uniform(.45, .75) * math.sin(i * math.pi / 3 + .4), z + r * squash * g.uniform(.7, 1.1)) for i in range(n)]
    top = V(x, y, z + r * squash * 1.35); mid = V(x, y, z + r * .4)
    for i in range(n):
        j = (i + 1) % n
        for tri in ((lo[i], lo[j], hi[j]), (lo[i], hi[j], hi[i]), (hi[i], hi[j], top)):
            face(mesh, mat, tri, sum(tri) / 3 - mid, None, 160)

def write(name):
    nodes, meshes, mats, views, accs, blob = [], [], [], [], [], bytearray()
    def put(data, ctype, typ, count, target, mn=None, mx=None):
        while len(blob) % 4: blob.append(0)
        views.append({'buffer': 0, 'byteOffset': len(blob), 'byteLength': len(data), 'target': target}); blob.extend(data)
        a = {'bufferView': len(views) - 1, 'componentType': ctype, 'count': count, 'type': typ}
        if mn is not None: a['min'], a['max'] = mn, mx
        accs.append(a); return len(accs) - 1
    for mesh, bymat in M.items():
        prims = []
        for mat, faces in bymat.items():
            if mat not in mats: mats.append(mat)
            pos, uv, idx = [], [], []
            for pts, u in faces:
                b = len(pos); pos += pts; uv += u
                for i in range(1, len(pts) - 1): idx += [b, b + i, b + i + 1]
            P = np.array(pos, np.float32)
            prims.append({'attributes': {'POSITION': put(P.tobytes(), 5126, 'VEC3', len(P), 34962, P.min(0).tolist(), P.max(0).tolist()),
                                         'TEXCOORD_0': put(np.array(uv, np.float32).tobytes(), 5126, 'VEC2', len(uv), 34962)},
                          'indices': put(np.array(idx, np.uint16).tobytes(), 5123, 'SCALAR', len(idx), 34963), 'material': mats.index(mat)})
        meshes.append({'name': mesh, 'primitives': prims}); nodes.append({'name': mesh, 'mesh': len(meshes) - 1})
    j = json.dumps({'asset': {'version': '2.0'}, 'scene': 0, 'scenes': [{'nodes': list(range(len(nodes)))}], 'nodes': nodes, 'meshes': meshes,
                    'materials': [{'name': m} for m in mats], 'buffers': [{'byteLength': len(blob)}], 'bufferViews': views, 'accessors': accs}).encode()
    j += b' ' * (-len(j) % 4); blob.extend(b'\0' * (-len(blob) % 4))
    with open(f'{HERE}/studio/pass/{name}.glb', 'wb') as f:
        f.write(struct.pack('<III', 0x46546C67, 2, 28 + len(j) + len(blob)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(blob), 0x004E4942) + bytes(blob))
    M.clear()

WOOD, STONE, ROCK, BLOCK, BRASS = 'bmplnk', 'rblst', 'gset07', 'the__block', 'the__brass'
IRON, CANVAS, RED, WHITE = 'the__iron', 'tentwal1', 'the__mitt', 'the__glow'

def bell(mesh, x, y, z, s):
    """a brass bell hanging with its lip at z"""
    drum(mesh, BRASS, x, y, z, [(0, 16 * s), (6 * s, 13 * s), (18 * s, 10 * s), (28 * s, max(7, 7 * s)), (33 * s, max(6, 3 * s))], tile=64 * s)
    box(mesh, IRON, x - 2.5 * s, x + 2.5 * s, y - 2.5 * s, y + 2.5 * s, z + 33 * s, z + 41 * s)
    box(mesh, IRON, x - 3 * s, x + 3 * s, y - 3 * s, y + 3 * s, z - 6 * s, z + 2 * s)


def boulder(mesh, mat, x, y, z, rx, ry, rz, seed, yaw=0.0, tile=224):
    """a big angular stone, its middle at (x, y, z): 8 sides, three rings, a flat-ish crown"""
    g = random.Random(seed); n = 8; cy, sy = math.cos(yaw), math.sin(yaw); rings = []
    j = [g.uniform(.82, 1.14) for _ in range(n)]
    for h, r in ((-1.0, .80), (-.35, 1.0), (.40, .94), (.95, .58)):
        ring = []
        for i in range(n):
            a = (i + .5) * 2 * math.pi / n; k = r * j[i] * g.uniform(.93, 1.07)
            u, v = rx * k * math.cos(a), ry * k * math.sin(a)
            ring.append(V(x + u * cy - v * sy, y + u * sy + v * cy, z + rz * (h + g.uniform(-.07, .07))))
        rings.append(ring)
    mid = V(x, y, z)
    for lo, hi in zip(rings, rings[1:]):
        for i in range(n):
            k = (i + 1) % n
            for t in ((lo[i], lo[k], hi[k]), (lo[i], hi[k], hi[i])): face(mesh, mat, t, sum(t) / 3 - mid, None, tile)
    top = sum(rings[-1]) / n + V(0, 0, rz * .08)
    for i in range(n):
        t = (rings[-1][i], rings[-1][(i + 1) % n], top); face(mesh, mat, t, sum(t) / 3 - mid, None, tile)
TURF, TIMB = '6grastyl', 'the__turfw'

def fold():
    cx, back, z = -1536, -16462, 448; y = back + 6; out = (0, 1, 0)
    W, spring, R = 110, z + 146, 110
    arc = [(cx + R * math.cos(a), spring + R * math.sin(a)) for a in np.linspace(0, math.pi, 9)]
    pts = [(cx - W, y, z)] + [(cx - W, y, spring)] + [(px, y, pz) for px, pz in arc[::-1][1:-1]] + [(cx + W, y, spring), (cx + W, y, z)]
    # seen from the north, the looker's left is east (+x)
    face('door', 'the__fdoor', pts, out, [((cx + W - p[0]) / (2 * W), 1 - (p[2] - z) / 256) for p in pts])
    d0, d1 = back, back + 34
    for side in (-1, 1):
        for i in range(3):
            h0, h1 = z + i * 48, z + i * 48 + (46 if i < 2 else 48)
            box('arch', BLOCK, *sorted((cx + side * W, cx + side * (W + 40 + (i % 2) * 6))), d0 - 6, d1 - 2 + (i % 2) * 5, h0 - (0 if i else 4), h1, fit=True)
    ang = np.linspace(0, math.pi, 8)
    for i, (a, b) in enumerate(zip(ang, ang[1:])):
        a += .012; b -= .012; q = lambda t, r: (cx + r * math.cos(t), spring + r * math.sin(t))
        ring = [q(a, R - 2), q(b, R - 2), q(b, R + 42), q(a, R + 42)]; dd = d1 + (8 if i == 3 else (i % 2) * 4)
        hexa('arch', BLOCK, [(px, d0 - 6, pz) for px, pz in ring] + [(px, dd, pz) for px, pz in ring], fit=True)
    box('step', BLOCK, cx - 138, cx + 138, back - 10, back + 74, z, z + 9, fit=True)
    box('step', BLOCK, cx - 108, cx + 108, back + 74, back + 116, z, z + 5, fit=True)
    box('glow', WHITE, cx - 100, cx + 100, y + 2, y + 5, z + 9, z + 13)
    beam('bellarm', IRON, (cx, back + 2, spring + R + 100), (cx, back + 118, spring + R + 100), 6)
    beam('bellarm', IRON, (cx, back + 2, spring + R + 62), (cx, back + 92, spring + R + 102), 3)
    bell('bell', cx, back + 108, spring + R + 34, 1.7)
    # one child's mitten, left on the step
    hexa('mitten', RED, [(cx - 66, back + 42, z + 7), (cx - 42, back + 46, z + 7), (cx - 46, back + 66, z + 7), (cx - 66, back + 64, z + 7),
                         (cx - 65, back + 44, z + 17), (cx - 44, back + 48, z + 17), (cx - 48, back + 62, z + 15), (cx - 65, back + 60, z + 15)])
    box('mitten', RED, cx - 46, cx - 32, back + 50, back + 60, z + 5, z + 15); box('mitten', WHITE, cx - 72, cx - 64, back + 42, back + 65, z + 3, z + 18)
    # a turf house: three gables in a row, earth walls between them, the grass coming down to the ground at both ends
    yF, yB = back, back - 1000; z0 = z - 40
    def gable(mesh, gx, hw, eave, apex, wall, proj, trim, yb):
        f = yF + proj; e, a = z + eave, z + apex
        face(mesh, wall, [(gx - hw, f, z0), (gx + hw, f, z0), (gx + hw, f, e), (gx, f, a), (gx - hw, f, e)], out, None, 192)
        for s_ in (-1, 1):   # the roof: turf a hand thick over the boards, hung out over the front
            o = 26; k = (apex - eave) / hw; ex, ez = gx + s_ * (hw + 22), e - 22 * k
            face(mesh, TURF, [(ex, f + o, ez + 16), (gx, f + o, a + 16), (gx, yb, a + 16), (ex, yb, ez + 16)], (s_ * k, 0, 1), None, 256)
            face(mesh, WOOD, [(ex, f + o, ez), (gx, f + o, a), (gx, f - 4, a), (ex, f - 4, ez)], (-s_ * k, 0, -1), None, 128)
            beam(trim, WOOD, (gx + s_ * (hw + 26), f + o + 3, ez - 4), (gx - s_ * 26, f + o + 3 + s_, a + 26 * k + 8), 7)   # barge boards crossed at the top
    gable('house', cx, 196, 226, 452, 'the__plank', 0, 'boards', yB)
    for s_, sd in ((-1, 1), (1, 2)):
        gable('wing%d' % sd, cx + s_ * 372, 136, 122, 288, 'RblBW', -30, 'boards', yB + 60)
        # the earth wall between two gables, and the bank at the end, running down into the meadow
        a, b = sorted((cx + s_ * 200, cx + s_ * 232)); hexa('banks', TURF, [(a - 14, yF + 34, z0), (b + 14, yF + 34, z0), (b + 6, yB, z0), (a - 6, yB, z0), (a, yF + 14, z + 168), (b, yF + 14, z + 168), (b, yB, z + 168), (a, yB, z + 168)], 256)
        x0, x1 = cx + s_ * 508, cx + s_ * 760
        hexa('banks', TURF, [(x0, yF + 18, z0 - 60), (x1, yF - 60, z0 - 60), (x1, yB, z0 - 60), (x0, yB, z0 - 60), (x0, yF - 22, z + 138), (x0 + s_ * 40, yF - 70, z + 118), (x0 + s_ * 40, yB, z + 118), (x0, yB, z + 138)], 256)
        # a small deep window: starlight in the one, a lamp in the other
        wx, wy = cx + s_ * 372, yF - 30
        panel('panes', WHITE if s_ < 0 else BRASS, (wx, wy + 2, z + 104), (-30, 0, 0), (0, 0, 34), out)
        for dx in (-36, 36): box('window', WOOD, wx + dx - 5, wx + dx + 5, wy - 6, wy + 14, z + 68, z + 142)
        for dz in (64, 138): box('window', WOOD, wx - 46, wx + 46, wy - 10, wy + 17, z + dz, z + dz + 8)
        box('window', WOOD, wx - 3, wx + 3, wy - 3, wy + 10, z + 69, z + 141); box('window', WOOD, wx - 34, wx + 34, wy - 13, wy + 7, z + 102, z + 107)
    # the loft hatch over the door with its hoist, and the smoke hole
    box('window', WOOD, cx - 34, cx + 34, yF - 6, yF + 9, z + 366, z + 420)
    drum('smokehole', 'RblBW', cx + 372, yF - 420, z + 262, [(0, 46), (74, 38)], cap='the__iron')
    # the bell rack: eleven, and one smaller and lower
    rx, ry = cx - 420, back + 190; gz = z
    for px in (rx - 118, rx + 118): beam('rack', WOOD, (px, ry, gz - 16), (px, ry, gz + 160), 7); rock('rackfoot', ROCK, px, ry, gz, 22, int(abs(px)))
    for h in (gz + 152, gz + 96): beam('rack', WOOD, (rx - 132, ry, h), (rx + 132, ry, h), 5)
    for i in range(6): bell('bells', rx - 90 + i * 36, ry, gz + 112, .72)
    for i in range(5): bell('bells', rx - 90 + i * 36, ry, gz + 56, .72)
    bell('bells', rx + 90, ry, gz + 30, .42); beam('rack', IRON, (rx + 90, ry, gz + 48), (rx + 90, ry, gz + 93), 1.6)
    # a milk churn and a three-legged stool where someone kept watch
    mx, my = cx + 226, back + 96
    drum('churn', IRON, mx, my, z, [(0, 30), (60, 30), (78, 18), (96, 18), (102, 23)])
    drum('stool', WOOD, mx + 76, my + 40, z + 36, [(0, 28), (8, 28)])
    for a in (0, 2.1, 4.2): beam('stool', WOOD, (mx + 76 + 24 * math.cos(a), my + 40 + 24 * math.sin(a), z), (mx + 76 + 14 * math.cos(a), my + 40 + 14 * math.sin(a), z + 38), 3.5)
    write('ent_fold')

def stable():
    cx, wall, z = 13312, -16723, 800; out = (0, 1, 0); left = (-1, 0, 0)   # looker's right is west
    panel('door', 'the__sopen', (cx, wall + 4, z + 128), (-60, 0, 0), (0, 0, 128), out)
    panel('door', 'the__sleaf', (cx + 128, wall + 12, z + 128), (-60, 0, 0), (0, 0, 128), out)
    for x in (cx - 72, cx + 60): box('frame', WOOD, x, x + 12, wall - 3, wall + 26, z + 4, z + 268)
    box('frame', WOOD, cx - 82, cx + 82, wall - 8, wall + 30, z + 260, z + 280)
    box('step', BLOCK, cx - 84, cx + 84, wall - 6, wall + 64, z, z + 8, fit=True)
    # a porch: a gable run out from the roof on two posts, with the hayloft hatch and its hoist
    yF, yT = wall + 196, wall + 172; e, a_, hw = z + 284, z + 474, 212
    k = (a_ - e) / hw
    for s_ in (-1, 1):
        ex, ez = cx + s_ * (hw + 28), e - 28 * k
        yv = lambda zz: -16683 - max(0, zz - 1088) * 280 / 192 - 10
        face('porch', 'strroof1', [(ex, yF + 22, ez + 12), (cx, yF + 22, a_ + 12), (cx, yv(a_ + 12), a_ + 12), (ex, yv(ez + 12), ez + 12)], (s_ * k, 0, 1), None, 128)
        face('porch', WOOD, [(ex, yF + 22, ez), (cx, yF + 22, a_), (cx, wall, a_), (ex, wall, ez)], (-s_ * k, 0, -1), None, 128)
        beam('porchb', WOOD, (cx + s_ * (hw + 32), yF + 25, ez - 6), (cx + s_ * 4, yF + 25 + s_, a_ + 4), 8)
        px = cx + s_ * 184
        box('porchb', WOOD, px - 14, px + 14, yF - 34, yF - 6, z + 34, e - 14); box('porchf', 'rblst', px - 21, px + 21, yF - 41, yF + 1, z - 40, z + 34, tile=128)
        beam('porchb', WOOD, (px - s_ * 4, yF - 20, e - 86), (px - s_ * 78, yF - 20, e - 18), 6)
        box('porchb', WOOD, px - 9, px + 9, wall + 27, yF - 36, e - 26, e - 6)
    box('porchb', WOOD, cx - hw - 20, cx + hw + 20, yF - 32, yF - 10, e - 12, e + 12)
    face('porch', 'the__redbd', [(cx - hw, yF - 14, e + 6), (cx + hw, yF - 14, e + 6), (cx, yF - 14, a_)], out, None, 128)
    box('porchb', WOOD, cx - 40, cx + 40, yF - 20, yF - 5, e + 30, e + 110)
    beam('porchb', WOOD, (cx, yF - 20, a_ - 48), (cx, yF + 76, a_ - 48), 7)
    beam('hoist', CANVAS, (cx, yF + 66, a_ - 54), (cx, yF + 66, e + 92), 1.8)
    drum('hoist', 'the__sack', cx, yF + 66, e + 24, [(0, 20), (12, 27), (46, 25), (64, 9), (72, 13)], n=8, tile=96)
    # one horseshoe over the door, points up so the luck stays in
    a = np.linspace(math.radians(140), math.radians(400), 9)
    for n, (p, q) in enumerate(zip(a, a[1:])): beam('shoe', 'the__silv', (cx - 15 * math.cos(p), wall + 36, z + 294 + 15 * math.sin(p)), (cx - 15 * math.cos(q), wall + 36, z + 294 + 15 * math.sin(q)), 4 - n * .2)
    # the rail of halters (looker's left)
    ry = wall + 190
    for x in (cx + 250, cx + 490): beam('rail', WOOD, (x, ry, z - 24), (x, ry, z + 115), 9)
    beam('rail', WOOD, (cx + 236, ry, z + 104), (cx + 504, ry, z + 104), 7)
    for i in range(7):
        x = cx + 272 + i * 33; drop = 62 + (i * 37) % 17
        loop = [(x - 9, z + 110), (x + 9, z + 110), (x + 13, z + 104 - drop * .55), (x + 5, z + 104 - drop), (x - 6, z + 104 - drop), (x - 13, z + 104 - drop * .55)]
        for p, q in zip(loop, loop[1:] + loop[:1]): beam('halters', CANVAS, (p[0], ry + 9, p[1]), (q[0], ry + 9, q[1]), 2.2)
        box('tags', BRASS, x - 6, x + 6, ry + 10, ry + 14, z + 90 - drop, z + 104 - drop, fit=True)
    # one saddle on its stand, kept oiled (looker's right)
    sx, sy = cx - 312, wall + 170
    for dx in (-44, 44):
        for dy in (-32, 32): beam('stand', WOOD, (sx + dx * 1.15, sy + dy, z - 10), (sx + dx * .8, sy + dy * .2, z + 66), 5)
    beam('stand', WOOD, (sx - 52, sy, z + 68), (sx + 52, sy, z + 68), 9)
    L = 'the__leath'
    prof = [(-50, 74, 106), (-30, 76, 88), (0, 77, 84), (26, 76, 90), (50, 73, 120)]   # cantle, seat, pommel
    for (x0, b0, t0), (x1, b1, t1) in zip(prof, prof[1:]):
        hexa('saddle', L, [(sx + x0, sy - 20, z + b0), (sx + x1, sy - 20, z + b1), (sx + x1, sy + 20, z + b1), (sx + x0, sy + 20, z + b0),
                           (sx + x0, sy - 13, z + t0), (sx + x1, sy - 13, z + t1), (sx + x1, sy + 13, z + t1), (sx + x0, sy + 13, z + t0)], tile=64)
    for d in (-1, 1):
        hexa('saddle', L, [(sx - 28, sy + d * 38, z + 38), (sx + 24, sy + d * 38, z + 34), (sx + 24, sy + d * 42, z + 34), (sx - 28, sy + d * 42, z + 38),
                           (sx - 34, sy + d * 20, z + 80), (sx + 32, sy + d * 20, z + 82), (sx + 32, sy + d * 24, z + 82), (sx - 34, sy + d * 24, z + 80)], tile=64)
    for dy in (-34, 34):
        beam('stirrup', IRON, (sx, sy + dy * 1.35, z + 54), (sx, sy + dy * 1.35, z + 30), 2)
        for p, q, w in (((-13, 30), (13, 30), 4), ((-9, 30), (-9, 12), 2), ((9, 30), (9, 12), 2), ((-13, 12), (13, 12), 4)): beam('stirrup', IRON, (sx + p[0], sy + dy * 1.35, z + p[1]), (sx + q[0], sy + dy * 1.35, z + q[1]), w)
    # a water bucket and a sheaf of hay by the jamb
    drum('bucket', WOOD, cx - 128, wall + 120, z, [(0, 22), (40, 28)], cap='orwtr64')
    for x0, x1, y0, h0, h1 in ((cx - 452, cx - 352, wall + 40, -6, 52), (cx - 440, cx - 362, wall + 48, 52, 100)):
        box('hay', 'strroof1', x0, x1, y0, y0 + 64, z + h0, z + h1, tile=128)
        for bx in (x0 + 20, x1 - 24): box('twine', CANVAS, bx, bx + 4, y0 - 3, y0 + 67, z + h0 + 4, z + h1 + 3)
    write('ent_stable')

def hide():
    cx, back, z = 13568, -6120, 1824; y = back - 4; out = (0, -1, 0)
    # the white frame of the old hold (the very stones MM6 finds here fifty years on), alone in a stack of grey rock
    F0, F1 = back - 14, back - 74; W, H = 72, 178; T_ = 'CsTr128'
    pts = [(cx - W, F0, z - 30), (cx + W, F0, z - 30), (cx + W, F0, z + H), (cx + W * .55, F0, z + H + 40), (cx - W * .55, F0, z + H + 40), (cx - W, F0, z + H)]
    face('door', 'the__hpit', pts, out, [((p[0] - cx + W) / (2 * W), 1 - (p[2] - z + 30) / (H + 70)) for p in pts])
    inner = [(cx - W, z - 40), (cx - W, z + H), (cx - W * .55, z + H + 42), (cx + W * .55, z + H + 42), (cx + W, z + H), (cx + W, z - 40)]
    outer = [(cx - W - 34, z - 40), (cx - W - 34, z + H + 10), (cx - W * .55 - 14, z + H + 78), (cx + W * .55 + 14, z + H + 78), (cx + W + 34, z + H + 10), (cx + W + 34, z - 40)]
    for q in range(5):
        i0, i1, o0, o1 = inner[q], inner[q + 1], outer[q], outer[q + 1]
        ring = [i0, i1, o1, o0]
        hexa('frame', T_, [(px, F0 + 40, pz) for px, pz in ring] + [(px, F1, pz) for px, pz in ring], tile=128)
    box('frame', T_, cx - 104, cx + 104, F1 - 50, F0 + 6, z - 46, z + 6, tile=128)
    for n_, (dx, dy, dz, rx, ry, rz, yw) in enumerate((
            (-196, 74, 40, 128, 120, 170, .3), (204, 78, 30, 132, 118, 158, -.4), (-318, 150, -10, 120, 130, 128, .9), (330, 150, -40, 110, 130, 130, .2),
            (-88, 120, 322, 150, 118, 104, .1), (102, 128, 306, 142, 122, 96, -.2), (6, 236, 372, 190, 150, 130, .6), (-232, 230, 222, 140, 150, 120, -.3), (238, 236, 206, 140, 150, 120, .5),
            (0, 420, 210, 270, 220, 170, 1.1), (-250, 430, 90, 170, 200, 150, .2), (250, 430, 80, 170, 200, 150, -.6))):
        boulder('crag%d' % (n_ % 3), ROCK, cx + dx, back + dy, z + dz, rx, ry, rz, 70 + n_, yw)
    # the hatch's lid, off its hinges for years, leans on the rock
    hexa('lid', 'the__hlid', [(cx + 116, back - 112, z - 26), (cx + 236, back - 96, z - 26), (cx + 236, back - 88, z - 26), (cx + 116, back - 104, z - 26),
                              (cx + 116, back - 68, z + 124), (cx + 236, back - 52, z + 124), (cx + 236, back - 44, z + 124), (cx + 116, back - 60, z + 124)], fit=True)
    def crate(mesh, mat, x, yy, s, lift=0, turn=0):
        g = ground(x, yy) - 6 + lift; c, sn = math.cos(turn), math.sin(turn)
        ring = [(x + (i * c - j * sn) * s / 2, yy + (i * sn + j * c) * s / 2) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        hexa(mesh, mat, [(a, b, g) for a, b in ring] + [(a, b, g + s) for a, b in ring], fit=True)
    def barrel(x, yy, s=1.0):
        g = ground(x, yy) - 8
        drum('barrels', WOOD, x, yy, g, [(0, 26 * s), (30 * s, 34 * s), (62 * s, 34 * s), (92 * s, 26 * s)])
        for h, r in ((14, 31), (76, 31)): drum('hoops', IRON, x, yy, g + h * s, [(0, r * s + 1.5), (7 * s, r * s + 1.5)], cap=WOOD)
    crate('boxes', WOOD, cx - 206, back - 104, 66, turn=.2); crate('boxes', WOOD, cx - 262, back - 182, 70, turn=-.25); crate('boxes', WOOD, cx - 216, back - 110, 52, lift=66, turn=-.1)
    barrel(cx - 176, back - 184); barrel(cx + 176, back - 176); crate('boxes', WOOD, cx + 252, back - 168, 54, turn=.35)
    crate('clean', 'the__hbox', cx - 100, back - 236, 68, turn=.12)
    px, py = cx - 140, back - 116; g = ground(px, py)
    beam('post', WOOD, (px, py, g - 20), (px, py, g + 128), 6)
    panel('sign', 'the__heye', (px, py - 13, g + 118), (52, 0, 4), (0, 0, 26), out)
    box('sign', WOOD, px - 54, px + 54, py - 10, py - 2, g + 90, g + 146)
    sx, sy = cx + 74, back - 260; g = ground(sx, sy) + 3
    face('spoon', 'the__silv', [(sx + 14 * math.cos(a), sy + 9 * math.sin(a), g) for a in np.linspace(0, 2 * math.pi, 9)[:-1]], (0, 0, 1))
    beam('spoon', 'the__silv', (sx + 13, sy, g), (sx + 52, sy + 8, ground(sx + 52, sy + 8) + 3), 2.6)
    write('ent_hide')

def cave():
    back, cy, z = 12616, -10496, 640; x = back - 4; out = (-1, 0, 0)   # looker's left is north
    R, spring = 150, z + 122
    pts = [(x, cy + R, z), (x, cy + R, spring)] + [(x, cy + R * math.cos(a), spring + R * math.sin(a)) for a in np.linspace(0, math.pi, 9)[1:-1]] + [(x, cy - R, spring), (x, cy - R, z)]
    face('door', 'the__cdeep', pts, out, [((cy + R - p[1]) / (2 * R), 1 - (p[2] - z) / 272) for p in pts])
    fx = 12300
    # great stones, one on another, some fallen: no mason has been here
    for n_, (dx, dy, dz, rx, ry, rz, yw, m) in enumerate((
            (-40, 246, 60, 130, 112, 176, .2, 0), (-52, -250, 54, 128, 116, 186, -.3, 0), (-66, 330, -10, 118, 120, 120, .8, 0), (-60, -356, -14, 124, 126, 112, .4, 0),
            (-36, 214, 262, 122, 116, 104, -.4, 0), (-42, -206, 270, 118, 112, 100, .5, 0), (-58, 8, 366, 134, 236, 84, .06, 1), (30, 150, 440, 150, 150, 92, .7, 1), (24, -146, 446, 150, 150, 96, -.2, 1),
            (150, 330, 200, 210, 150, 190, .3, 2), (150, -330, 196, 210, 150, 200, -.4, 2), (260, 0, 440, 230, 270, 110, .1, 2), (-170, 420, -30, 74, 66, 58, .5, 2), (-190, -440, -30, 82, 70, 60, 1.2, 2), (-250, 348, -44, 44, 40, 34, .1, 2), (-262, -330, -44, 40, 46, 30, .9, 2))):
        boulder('stones%d' % m, (ROCK, '6dirttyl')[n_ % 5 == 3], fx + dx, cy + dy, z + dz, rx, ry, rz, 40 + n_, yw)
    g = random.Random(5)
    # webs in the two upper corners of the mouth
    for side in (1, -1):
        a = V(12206, cy + side * 168, z + 268)
        ends = [V(12206, cy + side * 40, z + 300), V(12206, cy + side * 66, z + 236), V(12206, cy + side * 112, z + 182), V(12206, cy + side * 168, z + 136)]
        for e in ends: beam('webs', 'the__web', a, e, 1.1)
        for t in (.38, .66, .9):
            q = [a + (e - a) * t for e in ends]
            for p, r in zip(q, q[1:]): beam('webs', 'the__web', p, (p + r) / 2 + (a - (p + r) / 2) * .12, .8); beam('webs', 'the__web', (p + r) / 2 + (a - (p + r) / 2) * .12, r, .8)
    sx, sy = 12080, cy + 128; gz = ground(sx, sy)
    drum('sack', 'the__sack', sx, sy, gz - 6, [(0, 30), (16, 40), (36, 36), (52, 22), (58, 10)], n=9, tile=96)
    drum('sack', 'the__sack', sx, sy, gz + 52, [(0, 9), (14, 17)], n=7, cap='the__brass', tile=96)
    for dx, dy, r, h in ((-6, -62, 44, 20), (-34, -92, 22, 10), (18, -96, 18, 8)):
        drum('grain', BRASS, sx + dx, sy + dy, ground(sx + dx, sy + dy) - 3, [(0, r), (h * .6, r * .55), (h, r * .12)], n=7, tile=48)
    bx, by = 12092, cy - 190; gz = ground(bx, by)
    beam('pole', WOOD, (bx + 16, by - 96, gz - 12), (bx + 40, by + 4, gz + 188), 6)
    beam('pole', WOOD, (bx + 30, by - 4, gz + 6), (bx + 10, by - 100, gz + 132), 5)
    beam('pole', WOOD, (bx + 40, by + 4, gz + 188), (bx + 26, by + 20, gz + 214), 4)
    # the torn flag, facing the looker (west)
    cloth = [(by + 14, 170), (by - 92, 160), (by - 108, 92), (by - 82, 62), (by - 90, 34), (by - 52, 56), (by - 36, 16), (by - 20, 66), (by + 6, 48), (by - 2, 108)]
    mid = (by - 46, 106)
    for p, q in zip(cloth, cloth[1:] + cloth[:1]):
        tri = [(bx, mid[0], gz + mid[1]), (bx, p[0], gz + p[1]), (bx, q[0], gz + q[1])]
        face('banner', 'the__cwolf', tri, out, [((by + 14 - t[1]) / 122, 1 - (t[2] - gz - 16) / 154) for t in tri])
    write('ent_cave')

fold(); stable(); hide(); cave()
