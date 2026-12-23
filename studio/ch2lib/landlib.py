"""What the four lands of chapter 2 have in common: noise, lines, steps, pools. Heights H[y][x] in map units, nodes 0..127."""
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
def ss(a, b, v): t = np.clip((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, k): return a * (1 - k) + b * k
def curve(line, n=8, closed=False):   # a smooth line through the points (Catmull-Rom)
    p = list(line); q = []; m = len(p)
    for i in range(m if closed else m - 1):
        a, b, c, d = (p[(i + k) % m] if closed else p[min(max(i + k, 0), m - 1)] for k in (-1, 0, 1, 2))
        for s in range(n):
            t = s / n; q.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return q if closed else q + [tuple(p[-1][:2])]
def seg(line):
    best = np.full((N, N), 1e9, np.float32); along = np.zeros((N, N), np.float32); L = 0; tot = sum(math.dist(a, b) for a, b in zip(line, line[1:]))
    for a, b in zip(line, line[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy) or 1e-6; t = np.clip(((xx - a[0]) * dx + (yy - a[1]) * dy) / (l * l), 0, 1)
        d = np.hypot(xx - a[0] - t * dx, yy - a[1] - t * dy); m = d < best; best[m] = d[m]; along[m] = ((L + t * l) / tot)[m]; L += l
    return best, along
def path(H, line, hs, w, side):   # a way of its own height: hs along the points; w half its width; side its shoulders
    d, t = seg(line); s = [0]
    for a, b in zip(line, line[1:]): s.append(s[-1] + math.dist(a, b))
    H[:] = mix(H, np.interp(t, np.array(s) / s[-1], hs).astype(np.float32), 1 - ss(w, w + side, d))
def level(H, spots):   # a level place for whatever stands there: (x, y, radius), at the height the land has
    for x, y, r in spots:
        d = np.hypot(xx - x, yy - y); h = float(np.round(H[d < r + .3].mean() / 32) * 32); H[:] = mix(H, np.full_like(H, h), 1 - ss(r, r + 1.6, d))
def spot(H, x, y, r, h, side=2.5, rough=0, seed=1):   # a level place
    d = np.hypot(xx - x, yy - y) + rough * noise(6, seed); H[:] = mix(H, h, 1 - ss(r, r + side, d))
def terrace(v, step, sharp=.6, wobble=0, seed=9):   # hills cut into steps
    f = v / step + (wobble * noise(18, seed) if wobble else 0); k = np.floor(f); return (k + ss(sharp, .98, f - k)) * step
def whole(poly):   # water outlines are whole cells
    q = [[int(round(x)), int(round(y))] for x, y in poly]; q = [p for i, p in enumerate(q) if p != q[i - 1]]; p = Polygon(q)
    if not p.is_valid: p = p.buffer(0); p = max(getattr(p, 'geoms', [p]), key=lambda z: z.area); q = [[round(x), round(y)] for x, y in p.exterior.coords[:-1]]
    return q
def ribbon(line, w):   # a river: whole cells round a line
    g = unary_union([box(math.floor(x), math.floor(y), math.floor(x) + 1, math.floor(y) + 1) for x in np.arange(0, N - 1) for y in np.arange(0, N - 1) if LineString(line).distance(Point(x + .5, y + .5)) < w])
    g = max(getattr(g, 'geoms', [g]), key=lambda z: z.area); g = g.simplify(0.01); return [[int(a), int(b)] for a, b in g.exterior.coords[:-1]]
def flood(H, ponds, level, bank=56, reach=(.9, 1.9)):   # beds at the water's level, banks no lower and not much higher
    for k, poly in ponds.items():
        m = np.zeros((N, N), np.uint8); cv2.fillPoly(m, [np.array(poly, np.int32)], 1); near = cv2.distanceTransform(1 - m, cv2.DIST_L2, 5); lv = level[k]
        H[:] = np.where(near < reach[1] + .2, np.maximum(H, lv + 32), H); H[:] = mix(H, np.minimum(H, lv + bank), 1 - ss(*reach, near)); H[m > 0] = lv
def ring(H, lo=19, hi=109, height=2600, seed=4):   # the mountains at the edge of the world: high, in shoulders, not in spikes
    e = np.minimum.reduce([xx - lo, yy - lo, hi - xx, hi - yy]) + 2.2 * noise(9, seed); return H + ss(3, -9, e) * (height + 700 * noise(12, seed + 1))
def done(H): return np.clip(np.round(H / 32) * 32, 0, 8160)
def show(H, ponds, out, paint=None, marks=()):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    gy, gx = np.gradient(H, 512); shd = np.clip(.7 - (gx * .5 + gy * .5) * .8, .15, 1.25); col = paint if paint is not None else np.dstack([np.full((N, N), c) for c in (.7, .6, .45)]); sl = np.hypot(gx, gy); col = mix(col, np.array((.45, .43, .42)), ss(.45, .9, sl)[..., None])
    for k, p in ponds.items():
        m = np.zeros((N, N), np.uint8); cv2.fillPoly(m, [np.array(p, np.int32)], 1); col[m > 0] = (1, .35, .1) if 'lava' in k else (.25, .45, .6)
    im = np.clip(col * shd[..., None], 0, 1); fig = plt.figure(figsize=(20, 9), dpi=80); ax = fig.add_subplot(1, 2, 1); ax.imshow(im); ax.contour(H, levels=range(256, 6000, 256), colors='k', linewidths=.25); ax.set_xticks(range(0, 128, 8)); ax.set_yticks(range(0, 128, 8)); ax.plot([19, 109, 109, 19, 19], [19, 19, 109, 109, 19], 'r', lw=.6)
    for n, x, y in marks: ax.text(x, y, n, fontsize=8, color='yellow'); ax.plot(x, y, 'y.')
    a3 = fig.add_subplot(1, 2, 2, projection='3d'); s = slice(14, 114); a3.plot_surface(xx[s, s], yy[s, s], H[s, s], rstride=1, cstride=1, facecolors=im[s, s], linewidth=0, antialiased=False); a3.view_init(48, 62); a3.set_zlim(0, 9000); a3.set_box_aspect((1, 1, .3), zoom=1.35); a3.set_axis_off(); plt.tight_layout(); plt.savefig(out); plt.close()
