"""Places for small things: nothing in a road, in a door, in a wall or in a person."""
from shapely.geometry import Polygon as _P2, Point as _P3, LineString as _L2, box as _B2
from shapely.ops import unary_union as _U2
def _foot():
    o = []
    for d in S['structures']:
        if d.get('hidden') or 'at' not in d and 'line' not in d: continue
        if d['kind'] in ('wall', 'fence', 'bridge'): o.append(_L2(d['line']).buffer(.14)); continue
        x, y = d['at']
        if d['kind'] == 'model':
            m = MODELS[d['from']['models'][0]]; hx, hy = m['size'][0] / 1024, m['size'][1] / 1024
            if d.get('turn', 0) in (90, -90): hx, hy = hy, hx
            o.append(_B2(x - hx, y - hy, x + hx, y + hy).buffer(.12))
        elif d['kind'] == 'building': o.append(_B2(x, y, x + d['size'][0], y + d['size'][1]))
        elif d['kind'] == 'platform': o.append(_P3(x, y).buffer((d['radius'] / 512 if 'radius' in d else max(d['size']) / 1024) + .08))
        elif d['kind'] == 'tent': o.append(_P3(x, y).buffer(max(d['size']) / 1024 + .1))
        else: o.append(_P3(x, y).buffer(.22))
    return o + [_P3(a['at']).buffer(.28) for a in S['actors'] if not a.get('hidden')]
_R = _U2([_L2(r['line']).buffer(.42) for r in S['roads']]); _busy = _U2(_foot()); _put = []; _lost = []
_busy = _busy.union(_U2([_L2(d).buffer(.4) for d in DOORS] or [_P3(0, 0)]))
def free(at, r, road=True, tilt=70):
    q = _P3(at).buffer(r); zs = [hz(at[0] + a * r, at[1] + b * r) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    return not q.intersects(_busy) and not (road and q.intersects(_R)) and max(zs) - min(zs) < tilt
def near(at, r, reach=.9, **k):
    for d in (0, .2, .4, .6, .8, 1.0, 1.2):
        if d > reach: break
        for t in range(12 if d else 1):
            p = [round(at[0] + d * math.cos(t * math.pi / 6), 2), round(at[1] + d * math.sin(t * math.pi / 6), 2)]
            if free(p, r, **k): return p
def lay(prop, at, look=270, r=.24, deco_=None, **kw):
    global _busy
    p = near(at, r)
    if not p: _lost.append((prop, at)); return None
    if deco_: deco('yard_%d' % len(_put), p, deco_, **kw)
    else: w(prop, p, look, **kw)
    _put.append(p); _busy = _busy.union(_P3(p).buffer(r)); return p
def garden(cx, cy, hx, hy, open_, kinds, prop='wattle'):
    """a fenced bed, open on one side: n e s w"""
    global _busy
    for side, a, b, look in (('n', (-hx, -hy), (hx, -hy), 90), ('e', (hx, -hy), (hx, hy), 0), ('s', (-hx, hy), (hx, hy), 270), ('w', (-hx, -hy), (-hx, hy), 180)):
        if side in open_: continue
        L = math.dist(a, b); n = max(1, round(L / .47))
        for k in range(n):
            t = (k + .5) / n; p = [round(cx + a[0] + (b[0] - a[0]) * t, 2), round(cy + a[1] + (b[1] - a[1]) * t, 2)]; bar = _L2([(p[0] - .2 * (b[0] - a[0]) / L, p[1] - .2 * (b[1] - a[1]) / L), (p[0] + .2 * (b[0] - a[0]) / L, p[1] + .2 * (b[1] - a[1]) / L)]).buffer(.04)
            if bar.intersects(_busy) or bar.intersects(_R): _lost.append((prop, p)); continue
            w(prop, p, look); _put.append(p)
    r = random.Random(int(cx * 10)); m = int(hx * hy * 26)
    for k in range(m):
        p = [round(cx + r.uniform(-hx + .15, hx - .15), 2), round(cy + r.uniform(-hy + .15, hy - .15), 2)]
        if free(p, .06): deco('bed_%d_%d' % (int(cx * 10), k), p, r.choice(kinds))
    _busy = _busy.union(_B2(cx - hx, cy - hy, cx + hx, cy + hy))
FL = ['6Flower02', '6Flower07']; VEG = ['mushrm01', 'mushrm03', '6Flower07']
