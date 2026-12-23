"""The land of Gateway (chapter 2), node by node: H[y][x] in map units (nodes 0..127; x east, y south).
A lake in a ring of grey cliffs, a town on the island in the middle, five narrow ways over the water, and round it four
countries that have nothing to do with one another: meadow (south-east, the knight's), red woods (north-east, the
sorceress's), snow (north-west, the warlock's) and cracked badlands (south-west, the barbarian's)."""
import numpy as np, math, cv2
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
N = 128
yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)
def noise(cell, seed, octaves=4):
    r = np.random.default_rng(seed); out = np.zeros((N, N), np.float32); a = 1.0; t = 0
    for o in range(octaves):
        n = max(2, int(N / cell * 2 ** o) + 3); g = r.random((n, n), np.float32); out += a * cv2.resize(g, (N, N), interpolation=cv2.INTER_CUBIC); t += a; a *= .5
    return out / t * 2 - 1
def ridged(cell, seed): return 1 - np.abs(noise(cell, seed)) * 2.2
def seg(line):
    best = np.full((N, N), 1e9, np.float32); along = np.zeros((N, N), np.float32); L = 0; tot = sum(math.dist(a, b) for a, b in zip(line, line[1:]))
    for a, b in zip(line, line[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy); t = np.clip(((xx - a[0]) * dx + (yy - a[1]) * dy) / (l * l), 0, 1)
        d = np.hypot(xx - a[0] - t * dx, yy - a[1] - t * dy); m = d < best; best[m] = d[m]; along[m] = ((L + t * l) / tot)[m]; L += l
    return best, along
def ss(a, b, v): t = np.clip((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, k): return a * (1 - k) + b * k
C = (60, 60); WATER = 224; BANK = 272
def pol(a, r): return (C[0] + r * math.cos(math.radians(a)), C[1] + r * math.sin(math.radians(a)))
def shore(a):   # how far out the lake reaches, by direction; it draws back from the crag in the west
    a = (a + 180) % 360 - 180; r = 21.4 + 1.5 * math.sin(math.radians(a * 3 + 40)) + 1.0 * math.sin(math.radians(a * 5 + 10)) + .6 * math.sin(math.radians(a * 11))
    w = max(0, 1 - ((180 - abs(a)) / 38) ** 4); return r * (1 - w) + 13.9 * w
# the ways over the water: outer end, and where the water runs through under a bridge (distances from the middle)
CAUSE = {'se': (45, None), 'ne': (-45, (15.2, 17.8)), 'nw': (-135, (15.4, 18.0)), 'sw': (135, (14.6, 18.2)), 'w': (180, None)}
def lake():
    ring = Polygon([pol(a, shore(a)) for a in range(-180, 180, 4)]).difference(Polygon([pol(a, 11.7 + .4 * math.sin(math.radians(a * 4))) for a in range(0, 360, 8)]))
    land = []
    for a, gap in CAUSE.values():
        parts = [(9, 26)] if not gap else [(9, gap[0]), (gap[1], 26)]
        for r0, r1 in parts: land.append(LineString([pol(a, r0), pol(a, r1)]).buffer(2.05, cap_style=2))
    land.append(LineString([(65, 34), (65, 41.2)]).buffer(2.6)); land.append(Point(77.2, 77.4).buffer(1.5))   # the cloister's spit, Nan's landing
    w = ring.difference(unary_union(land)); out = {}
    for k, g in enumerate(sorted(getattr(w, 'geoms', [w]), key=lambda g: -g.area)):
        if g.area < 3: continue
        q = [[round(x), round(y)] for x, y in g.simplify(.25).exterior.coords[:-1]]; q = [p for i, p in enumerate(q) if p != q[i - 1]]; p = Polygon(q)
        if not p.is_valid: p = p.buffer(0); p = max(getattr(p, 'geoms', [p]), key=lambda z: z.area); q = [[round(x), round(y)] for x, y in p.exterior.coords[:-1]]
        out['lake%d' % (k + 1)] = q
    out['tarn'] = [[28, 34], [31, 33], [33, 35], [32, 37], [29, 37]]   # the frozen pool in the snow
    return out
PONDS = lake(); LEVEL = {k: (1472 if k == 'tarn' else WATER) for k in PONDS}
WAYS = {
    'se': ([(127, 95), (109, 93), (101, 92), (94, 89), (88, 86), (82, 81), (77, 77)], [1400, 1400, 1376, 1216, 900, 480, 300], 3.2),
    'ne': ([(104.5, 14), (104, 20), (102, 26), (95, 32), (89, 36), (84, 39.5), (78, 42.5)], [1500, 1480, 1400, 1250, 1040, 700, 300], 3.0),
    'nw': ([(14, 22), (20, 23), (26, 25), (33, 30), (38, 35), (42, 41)], [1760, 1760, 1680, 1536, 1000, 300], 2.6),
    'sw': ([(24, 114), (24, 107), (26, 100), (32, 95), (38, 88), (42.5, 78.5)], [1300, 1300, 1250, 1180, 860, 300], 3.0),
}
LOBES = {'se': ((97, 92), 8.0, 1376), 'ne': ((95, 31), 9.5, 1250), 'nw': ((31.5, 29), 8.5, 1536), 'sw': ((30, 97), 9.8, 1184)}
def quarter():   # weights of the four countries, 0..1, blending over a few cells
    dx, dy = xx - C[0] + 2.5 * noise(16, 90), yy - C[1] + 2.5 * noise(16, 91); e = ss(-5, 5, dx); s = ss(-5, 5, dy); return {'se': e * s, 'ne': e * (1 - s), 'nw': (1 - e) * (1 - s), 'sw': (1 - e) * s}
def build():
    r = np.hypot(xx - C[0], yy - C[1]); ang = np.degrees(np.arctan2(yy - C[1], xx - C[0])); Q = quarter()
    sh = np.vectorize(shore)(ang).astype(np.float32); out = r - np.maximum(sh, 21)      # cells beyond the lake's shore
    # a flat shore to walk on, then the cliffs: steps of rock, each higher than a house, with ledges between
    raw = 120 + 3300 * ss(2.8, 24, out + 1.6 * noise(10, 3)) + 620 * ridged(15, 5) * ss(5, 15, out) + 260 * noise(6, 8) * ss(4, 9, out)
    step = 560; f = raw / step + .25 * noise(20, 15); k = np.floor(f); cliff = (k + ss(.52, .98, f - k)) * step
    mount = cliff * .82 + raw * .18
    shoreland = BANK + 26 + 22 * noise(7, 11); H = mix(shoreland, np.maximum(mount, shoreland), ss(2.4, 4.6, out + .8 * noise(8, 12)))
    # the snow country stands highest and roundest, the badlands are cut flat
    H += Q['nw'] * 420 * ss(8, 18, out); flat = np.minimum(H, 1720 + 60 * noise(9, 44)); H = mix(H, flat, Q['sw'] * ss(4, 8, out) * .85)
    for key, (line, hs, w) in WAYS.items():
        d, t = seg(line); s = [0]
        for a, b in zip(line, line[1:]): s.append(s[-1] + math.dist(a, b))
        fl = np.interp(t, np.array(s) / s[-1], hs).astype(np.float32) + 40 * noise(8, 21); K = 1 - ss(w, w + 6.5, d + 1.4 * noise(9, 33)); H = mix(H, np.minimum(H, fl + np.maximum(0, d - w) ** 1.5 * 60), K)
    for key, ((cx, cy), rad, h) in LOBES.items():
        d = np.hypot(xx - cx, yy - cy) + 1.8 * noise(8, int(cx)); H = mix(H, h + 30 * noise(7, int(cy)), 1 - ss(rad - 2, rad + 3, d))
    # the knight's hills are farmed: broad steps, a stone lip on each
    fx, fy = xx - 93, yy - 90; fm = ss(19, 12, np.hypot(fx, fy * 1.15)) * Q['se']; roll = H + 420 * ss(-6, 10, fx * .5 - fy * .9) + 300 * noise(12, 77); st_ = 192; ff = roll / st_ + .5 * noise(16, 78); kk = np.floor(ff); steps = (kk + ss(.80, .98, ff - kk)) * st_; H = mix(H, steps, fm * ss(1.2, 3.4, seg(WAYS['se'][0])[0]))
    # ---- each country's own shapes
    for cx, cy, rad, h in ((23.6, 91.6, 2.2, 620), (38.6, 98.4, 2.6, 760), (35.6, 104.8, 2.0, 520), (22.8, 101.8, 1.7, 420), (40.8, 92.6, 1.5, 340), (28.6, 107.4, 1.8, 560)):   # buttes
        d = np.hypot(xx - cx, (yy - cy) * 1.1) + .5 * noise(4, int(cx * 7)); H = np.maximum(H, mix(H, 1184 + h, 1 - ss(rad, rad + 1.5, d)))
    for cx, cy, rad, h in ((101.5, 33.5, 3.6, 300), (90.2, 25.6, 3.4, 260), (103.6, 24.0, 3.2, 340), (88.4, 31.0, 2.6, 160)):   # knolls under the red woods
        d = np.hypot(xx - cx, yy - cy); H = H + h * (1 - ss(0, rad, d))
    for cx, cy, rx, ry, h in ((24.5, 33.5, 1.6, 4.2, 330), (38.6, 24.6, 4.0, 1.5, 380), (25.4, 22.8, 3.4, 1.4, 260)):   # drifts
        d = np.hypot((xx - cx) / rx, (yy - cy) / ry); H = H + h * (1 - ss(0, 1.5, d))
    for cx, cy, rad, h in ((97, 92, 11, 0), (90.6, 95.0, 4.6, 0), (103, 87.6, 4.4, 130)): d = np.hypot(xx - cx, yy - cy); H = H + h * (1 - ss(rad * .4, rad, d))
    # ---- the crag: a fang of grey rock straight out of the water, two shelves high up, and one low ledge that looks at the town
    crag = np.full((N, N), -1e9, np.float32)
    for (cx, cy), h, rad, fl in (((37, 60), 2300, 8.2, 3.6), ((40.0, 55.4), 2850, 6.4, 1.8), ((40.4, 65.0), 2520, 6.2, 1.7), ((35.4, 58.6), 3500, 5.8, 1.0)):
        d = np.hypot(xx - cx, (yy - cy) * 1.03) + .9 * noise(5, int(cx * 3 + cy)); crag = np.maximum(crag, h - (h - 200) * ss(fl, rad, d) ** .72)
    q = crag / 420; k = np.floor(q); crag = ((k + ss(.45, .95, q - k)) * .7 + q * .3) * 420 + 70 * noise(3, 41); H = np.maximum(H, crag)
    for (cx, cy), h in (((40.6, 55.2), 2688), ((41.0, 65), 2368)): d = np.hypot(xx - cx, yy - cy); H = mix(H, h, 1 - ss(1.1, 2.0, d))
    d = np.maximum(np.abs(xx - 45.0) / 2.0, np.abs(yy - 60) / 2.2); H = mix(H, 896, 1 - ss(.85, 1.5, d))
    # ---- the island
    d = r + .4 * np.sin(np.radians(ang * 4 + 60)); H = mix(H, 608, 1 - ss(9.6, 11.6, d))
    # ---- the lake, its bed level, its banks low; then the ways over it
    for key, poly in PONDS.items():
        m = np.zeros((N, N), np.uint8); cv2.fillPoly(m, [np.round(np.array(poly) * 16).astype(np.int32)], 1, shift=4); near = cv2.distanceTransform(1 - m, cv2.DIST_L2, 5); lv = LEVEL[key]
        if key != 'tarn': H = mix(H, np.minimum(H, lv + 56), 1 - ss(.9, 1.9, near)) if True else H
        else: H = mix(H, np.full_like(H, lv + 32), 1 - ss(.8, 2.4, near))
        H[m > 0] = lv
    for key, (a, gap) in CAUSE.items():
        if key == 'w': continue
        outer = {'se': 300, 'ne': 300, 'nw': 300, 'sw': 300}[key]
        for r0, r1 in ([(9.6, 25)] if not gap else [(9.6, gap[0]), (gap[1], 25)]):
            hs = [608 if v < 10.5 else 400 if v < 13 else 352 if v < 21 else outer for v in np.linspace(r0, r1, 7)]; path(H, [pol(a, v) for v in np.linspace(r0, r1, 7)], hs, 1.15, .8)
    # over to the crag and up it, round the south side
    path(H, [(50.8, 60), (48.8, 60.4), (47.4, 62.0), (46.9, 64.6), (45.8, 67.2), (43.9, 67.9), (43.4, 65.6), (44.6, 63.4), (45.0, 61)], [608, 480, 448, 480, 560, 672, 768, 848, 896], 1.0, 1.0)
    # ---- the cloister's spit; bays for the mines and the shrine
    path(H, [(65, 34.4), (65, 41)], [320, 288], 2.0, 1.2)
    for (cx, cy), rad, h in (((87.4, 61), 2.4, 384), ((75.4, 35.2), 2.2, 416), ((72.4, 86.2), 2.4, 384), ((36.6, 76.4), 2.4, 416), ((85.6, 51.6), 2.2, 640)): d = np.hypot(xx - cx, yy - cy); H = mix(H, h, 1 - ss(rad, rad + 1.8, d))
    path(H, [(82, 56), (84, 54), (85.6, 52)], [320, 460, 640], 1.0, 1.4); path(H, [(41, 76), (38.6, 76.6), (36.6, 76.4)], [300, 352, 416], 1.2, 1.6)
    path(H, [(72, 39), (74, 37), (75.4, 35.2)], [300, 352, 416], 1.2, 1.6); path(H, [(71, 82), (72, 84), (72.4, 86.2)], [300, 336, 384], 1.2, 1.6); path(H, [(82, 61), (85, 61), (87.4, 61)], [300, 336, 384], 1.2, 1.6)
    # ---- the high trail across the north: from the red woods into the snow, with a terrace that looks down on it all
    path(H, [(90, 26), (84, 23.5), (77, 25), (70, 23), (62, 25.5), (54, 23.5), (47, 25), (40, 25.5), (35, 27)], [1290, 1560, 1760, 1930, 2048, 1984, 1820, 1660, 1536], 1.15, 2.0)
    d = np.hypot((xx - 62) * .8, yy - 26.5); H = mix(H, 2048, 1 - ss(1.9, 3.2, d)); d = np.hypot((xx - 62), (yy - 31.5) * .9); H = mix(H, np.minimum(H, 1800), 1 - ss(2.0, 4.5, d))
    # ---- the slot in the south cliffs: a crack behind the reeds, two bends, and a hollow nobody has looked into for years
    path(H, [(60, 83.4), (59.5, 86.4), (62.5, 89.6), (60.5, 93), (62, 97)], [300, 330, 384, 416, 384], .9, 1.1); d = np.hypot((xx - 62), (yy - 100) * 1.1); H = mix(H, 384 + 24 * noise(6, 71), 1 - ss(4.2, 5.8, d))
    # a level way round the lake
    ring = [pol(a, max(shore(a), 19) + 1.9) for a in range(-172, 173, 6)]; ring = [p for p in ring if not (abs(p[1] - 60) < 16 and p[0] < 46)]
    path(H, ring, [300] * len(ring), .8, 1.3)
    for x0, y0, x1, y1 in ((66.0, 54.4, 67.2, 55.6), (62.2, 67.0, 63.4, 68.2), (57.1, 51.8, 58.1, 53.0), (62.1, 51.6, 65.1, 53.6), (56.7, 66.6, 58.5, 68.3), (53.8, 53.7, 55.4, 55.5)):   # the houses at the edge of the mound stand level
        d = np.hypot(np.maximum(0, np.maximum(x0 - xx, xx - x1)), np.maximum(0, np.maximum(y0 - yy, yy - y1))); H[:] = mix(H, np.full_like(H, 608), 1 - ss(.75, 2.3, d))
    level(H, ((89.4, 38.6, .9), (28.8, 104.8, .7), (57.6, 67.4, 1.0), (55.4, 67.7, .5), (102.6, 95.6, .8)))
    return np.clip(np.round(H / 32) * 32, 0, 8160)
def level(H, spots):   # a level place for whatever stands there: (x, y, radius), at the height the land has
    for x, y, r in spots:
        d = np.hypot(xx - x, yy - y); h = float(np.round(H[d < r + .3].mean() / 32) * 32); H[:] = mix(H, np.full_like(H, h), 1 - ss(r, r + 1.6, d))
def path(H, line, hs, w, side):
    d, t = seg(line); s = [0]
    for a, b in zip(line, line[1:]): s.append(s[-1] + math.dist(a, b))
    f = np.interp(t, np.array(s) / s[-1], hs).astype(np.float32); H[:] = mix(H, f, 1 - ss(w, w + side, d))
if __name__ == '__main__':
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    H = build(); fig = plt.figure(figsize=(17, 8.5), dpi=75); ax = fig.add_subplot(1, 2, 1); gy, gx = np.gradient(H, 512); shd = np.clip(.65 - (gx * .5 + gy * .5) * .8, .15, 1.2); Q = quarter()
    col = sum(Q[k][..., None] * np.array(c) for k, c in dict(se=(.42, .62, .28), ne=(.72, .42, .24), nw=(.9, .93, .98), sw=(.72, .5, .36)).items()); sl = np.hypot(gx, gy); col = mix(col, np.array((.5, .5, .5)), ss(.45, .8, sl)[..., None])
    for k, p in PONDS.items():
        m = np.zeros((N, N), np.uint8); cv2.fillPoly(m, [np.round(np.array(p) * 16).astype(np.int32)], 1, shift=4); col[m > 0] = (.25, .42, .55)
    im = np.clip(col * shd[..., None], 0, 1); ax.imshow(im); ax.plot([19, 109, 109, 19, 19], [19, 19, 109, 109, 19], 'r', lw=.6); ax.set_xticks(range(0, 128, 8)); ax.set_yticks(range(0, 128, 8))
    a3 = fig.add_subplot(1, 2, 2, projection='3d'); a3.plot_surface(xx, yy, H, rstride=1, cstride=1, facecolors=im, linewidth=0, antialiased=False); a3.view_init(50, 60); a3.set_zlim(0, 12000); a3.set_box_aspect((1, 1, .5)); plt.tight_layout(); plt.savefig('/tmp/land.png')
