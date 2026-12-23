"""Shapes for the dungeons of chapter 2: vaults with ribs, trusses, arcades, frozen windows; and rock that is not a box."""
import math, random
def rect(r): o = r['outline']; return min(p[0] for p in o), min(p[1] for p in o), max(p[0] for p in o), max(p[1] for p in o)
def vault(D, room, eave, ridge, axis, surf=None, end=1):   # a pointed barrel: the ridge runs along `axis`
    r = D.R[room]; r['ceiling'] = eave; l = {'ceiling': ridge, 'top_scale': [end, 0] if axis == 'x' else [0, end]}
    if surf: l['edge'] = l['surface'] = D.sf(surf)
    r['ceiling_levels'] = [l]
def ribs(D, room, axis, at, tex, w=20, d=18, pil=None, rise=None, skip=()):
    """raking pairs under a vault, and with `pil` = (width, depth) a pilaster under each foot"""
    r = D.R[room]; x0, y0, x1, y1 = rect(r); lo, hi = (y0, y1) if axis == 'x' else (x0, x1); m = (lo + hi) / 2; e, t = r['ceiling'], r['ceiling_levels'][0]['ceiling']; f = (lambda u, v: [u, v]) if axis == 'x' else (lambda u, v: [v, u])
    for i, u in enumerate(at):
        for s, wall in ((0, lo), (1, hi)):
            q = 1 if s == 0 else -1; k = (t - e) / (m - lo)
            r.setdefault('beams', []).append({'path': [f(u, wall + q * 2), f(u, m)], 'width': w, 'depth': d, 'bottom': round(e + 2 * k - d - 1), 'bottom_end': round(t - d - 1), 'surface': D.sf(tex)})
            if pil and (i, s) not in skip: D.plat('pil_%s_%d%d' % (room, i, s), room, f(u, wall + q * (pil[1] / 2 + 1)), list(f(pil[0], pil[1])), (rise or e - r['floor'] - d - 2), tex)
def ridge(D, room, axis, tex, w=16, d=14):
    r = D.R[room]; x0, y0, x1, y1 = rect(r); t = r['ceiling_levels'][0]['ceiling']; m = ((y0 + y1) / 2, (x0 + x1) / 2)[axis == 'y']; a, b = ((x0, x1), (y0, y1))[axis == 'y']; f = (lambda u, v: [u, v]) if axis == 'x' else (lambda u, v: [v, u])
    r.setdefault('beams', []).append({'path': [f(a + 4, m), f(b - 4, m)], 'width': w, 'depth': d, 'bottom': t - 40 - d, 'surface': D.sf(tex)})
def ties(D, room, axis, at, tex, w=24, d=24, drop=0):   # the tie beams of a truss, wall to wall at the eaves
    r = D.R[room]; x0, y0, x1, y1 = rect(r); lo, hi = (y0, y1) if axis == 'x' else (x0, x1); f = (lambda u, v: [u, v]) if axis == 'x' else (lambda u, v: [v, u])
    for u in at: r.setdefault('beams', []).append({'path': [f(u, lo + 2), f(u, hi - 2)], 'width': w, 'depth': d, 'bottom': r['ceiling'] - d - 2 - drop, 'surface': D.sf(tex)})
def panes(D, room, wall, offs, length, bottom, height, tex, **kw):
    r = D.R[room]; e = next((w for w in r.setdefault('walls', []) if w['wall'] == wall), None)
    if e is None: e = {'wall': wall, 'panels': []}; r['walls'].append(e)
    for o in offs: e.setdefault('panels', []).append(dict({'offset': o, 'length': length, 'bottom': bottom, 'height': height, 'surface': {'texture': tex[0], 'size': list(tex[1]), 'fit': True}}, **kw))
def inside(o, x, y, gap):
    c = False
    for (x1, y1), (x2, y2) in zip(o, o[1:] + o[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
        L = math.hypot(x2 - x1, y2 - y1); t = max(0, min(1, ((x - x1) * (x2 - x1) + (y - y1) * (y2 - y1)) / L ** 2))
        if math.hypot(x - x1 - t * (x2 - x1), y - y1 - t * (y2 - y1)) < gap: return False
    return c
def depth_in(o, x, y):
    return min(math.hypot(x - x1 - (t := max(0, min(1, ((x - x1) * (x2 - x1) + (y - y1) * (y2 - y1)) / ((x2 - x1) ** 2 + (y2 - y1) ** 2)))) * (x2 - x1), y - y1 - t * (y2 - y1)) for (x1, y1), (x2, y2) in zip(o, o[1:] + o[:1]))
def cavern(D, room, eave, top, seed, step=256, rough=(160, 44), k=1.3, wob=60, high=()):
    """rock overhead: low at the walls, rising toward the middle, never level; and walls that are not straight"""
    r = D.R[room]; g = random.Random(seed); o = r['outline']; x0, y0, x1, y1 = rect(r); r['ceiling'] = eave; P = []
    y = y0 + step * .5
    while y < y1:
        x = x0 + step * (.5 if int((y - y0) / step) % 2 else .95)
        while x < x1:
            u, v = round(x + g.uniform(-.24, .24) * step), round(y + g.uniform(-.24, .24) * step)
            if inside(o, u, v, 90): P.append([u, v, round(min(top, eave + k * (depth_in(o, u, v) - 20)) + g.uniform(-wob, wob * .4))])
            x += step
        y += step
    P = [[a, b, max([eave + 24, c] + [h + c % 40 for X, Y, R, h in high if math.hypot(a - X, b - Y) < R])] for a, b, c in P]
    r['ceiling_points'] = P + [[*p, h] for p in o for X, Y, R, h in high if math.hypot(p[0] - X, p[1] - Y) < R]
    if rough: r['rough'] = {'step': rough[0], 'depth': rough[1]}
def tunnel(D, room, w, h, belly=40, crown=.5):   # an eight-sided way through rock instead of a square one
    r = D.R[room]; a = round(w / 2); r.pop('width', None); r['section'] = {'outline': [[-a, 0], [a, 0], [a + belly, round(h * .42)], [round(a * crown), h], [-round(a * crown), h], [-a - belly, round(h * .42)]]}; r['ceiling'] = r['floor'] + h
def stals(D, room, seed, n, r0=(26, 70), l0=(90, 260), clear=(), gap=130, tex=None):
    r = D.R[room]; g = random.Random(seed); o = r['outline']; x0, y0, x1, y1 = rect(r); out = []; t = 0
    while len(out) < n and t < 4000:
        t += 1; x, y = round(g.uniform(x0, x1)), round(g.uniform(y0, y1))
        if inside(o, x, y, gap) and all(math.hypot(x - a, y - b) > c for a, b, c in clear) and all(math.hypot(x - a['at'][0], y - a['at'][1]) > 170 for a in out): out.append(dict({'at': [x, y], 'radius': round(g.uniform(*r0)), 'length': round(g.uniform(*l0)), 'sides': 7}, **({'surface': D.sf(tex)} if tex else {})))
    r['stalactites'] = out
