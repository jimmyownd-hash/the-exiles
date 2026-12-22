# 0.9.1 (exec'd at the end of build50.py, after wilds91.py): whoever sleeps out of doors has drawn a line round it, and
# the shores have things on them worth bending down for. A wall is a row of 240-wide pieces; a piece is left out where the
# ground falls away (the drop is the wall there), on a road, or where something already stands.
import json as _j, random as _rd
_hf = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'art', 'heights.json'); _H = _j.load(open(_hf))   # the map's height nodes (from /tmp/pp.json after a build; renew it when the land changes)
def _land(x, y):
    i, j = int(x), int(y); fx, fy = x - i, y - j; h = lambda a, b: _H[min(b, 127) * 128 + min(a, 127)] * 32
    return h(i, j) * (1 - fx) * (1 - fy) + h(i + 1, j) * fx * (1 - fy) + h(i, j + 1) * (1 - fx) * fy + h(i + 1, j + 1) * fx * fy
def _dist(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; t = 0 if dx == dy == 0 else max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return _m.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)
def _half(x):
    s = x.get('size')
    if s: k = 1 if max(s) < 40 else 512; return max(s) / k / 2 * .92
    return {'model': .55, 'chest': .2, 'sign': .15, 'crate': .15, 'obelisk': .3}.get(x['kind'], .12)
def _free(p, half=.2, road=.5, skip=()):
    for r in S['roads']:
        if any(_dist(p, a, b) < road for a, b in zip(r['line'], r['line'][1:])): return False
    for x in S['structures']:
        if x.get('at') and not x['id'][6:].startswith(tuple(skip) or ('~',)) and _m.hypot(x['at'][0] - p[0], x['at'][1] - p[1]) < half + _half(x): return False
        if x.get('line') and any(_dist(p, a, b) < half for a, b in zip(x['line'], x['line'][1:])): return False
    return all(_m.hypot(a['at'][0] - p[0], a['at'][1] - p[1]) > .3 for a in S['actors'])
_left = []
def _wall(prop, pts, centre, gaps=(), rise=52, say=None):
    n0 = _cnt.get(prop, 0); new = []
    for a, b in zip(pts, pts[1:]):
        L = _m.hypot(b[0] - a[0], b[1] - a[1]); n = max(1, round(L / .468)); ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        for k in range(n):
            t = (k + .5) / n; p = [round(a[0] + (b[0] - a[0]) * t, 2), round(a[1] + (b[1] - a[1]) * t, 2)]
            if any(_m.hypot(p[0] - g[0], p[1] - g[1]) < g[2] for g in gaps): continue
            zs = [_land(p[0] + ux * q, p[1] + uy * q) for q in (-.24, -.12, 0, .12, .24)] + [_land(p[0] - uy * q, p[1] + ux * q) for q in (-.1, .1)]
            if max(zs) - min(zs) > rise or not _free(p, .1, .5, [w for w in ('w_' + prop,)]): _left.append((prop, p, round(max(zs) - min(zs)))); continue
            nx, ny = uy, -ux
            if nx * (p[0] - centre[0]) + ny * (p[1] - centre[1]) < 0: nx, ny = -nx, -ny
            new.append((p, round(_m.degrees(_m.atan2(-ny, nx)))))
    for k, (p, l) in enumerate(new): _w(prop, p, l, **(say if say and k == len(new) // 2 else {}))
    return len(new)
def _arc(c, r, a0, a1, n=5): return [[round(c[0] + r * _m.cos(_m.radians(a0 + (a1 - a0) * k / n)), 2), round(c[1] - r * _m.sin(_m.radians(a0 + (a1 - a0) * k / n)), 2)] for k in range(n + 1)]
if True:
    # ---- the lairs
    S['structures'][:] = [x for x in S['structures'] if not x['id'].startswith('thing:w_palis_')]; _cnt['palis'] = 0
    _wall('palis', [[46.6, 77.4], [46.5, 76.2], [41.8, 76.2], [41.8, 80.4], [46.4, 80.4], [46.6, 79.0]], [44, 78.3], say=_say('palis', 'Sharpened logs', 'Goblin carpentry: the points go outward. On two of them they go inward. Nobody has dared to tell Gruk.'))
    _wall('thorn', [[83.9, 48.6], [88.7, 48.6], [88.7, 53.1], [83.9, 53.1], [83.9, 48.6]], [86.3, 50.8], [(86.2, 48.6, .75), (86.4, 53.1, .5)], say=_say('thorn', 'A thorn fence', 'Cut brush, points outward. There is a gap at the front for guests, and a smaller one at the back for the hosts.'))
    _wall('reedwall', [[99.6, 91.25], [96.8, 91.25], [96.8, 96.6]], [98.6, 94], [(96.8, 94.4, .7)], say=_say('reedwall', 'A reed wall', 'It keeps the wind out, and the sand, and the neighbours. The sand is winning.'))
    _wall('wreckwall', [[59.2, 104.6], [59.2, 102.7], [64.9, 102.7], [64.9, 104.4]], [62, 104.2], [(61.0, 102.7, .6)], say=_say('wreckwall', "Orlo's wall", 'First a bed, then a wall, then a table: the proper order of things. One notch in the planks for every day. They stop at a Friday.'))
    # ---- the small camps
    _wall('screen', _arc([39.7, 108.0], 1.5, 40, 170), [39.7, 108.0]); _wall('reedwall', _arc([31.2, 108.4], 1.5, 20, 160), [31.2, 108.4])
    _wall('screen', _arc([99.2, 65.0], 1.5, 100, 290), [99.2, 65.0]); _wall('thorn', _arc([50.4, 66.2], 1.7, 0, 180, 4), [50.4, 66.2], [(50.4, 64.5, .5)])
    _wall('thorn', _arc([90.0, 73.2], 2.0, 60, 330, 7), [90.0, 73.2], [(88.2, 74, .6)]); _wall('palis', _arc([75.6, 82.8], 1.0, 20, 200, 4), [75.6, 82.8])
    _wall('wattle', [[57.2, 86.5], [61.6, 86.5], [61.6, 90.4]], [59.4, 88.6])
    for _p, _l in (([85.6, 51.7], 20), ([87.0, 51.7], 300), ([85.3, 50.7], 100), ([49.9, 66.0], 250), ([51.3, 65.7], 290), ([98.7, 64.9], 200), ([89.4, 72.2], 40), ([90.8, 72.4], 330), ([39.0, 107.3], 60)): 
        if _free(_p, .12, .3): _w('bedroll', _p, _l)
    _w('bedroll', [61.4, 103.6], 290, **_say('bedroll', "Orlo's bed", 'He sleeps with his boots pointed at the sea, so that he can leave without turning round.'))
    # ---- the families in the camp: everybody has a yard, since the first one had
    _fam = {'a': ([[58.95, 51.3], [58.95, 48.55], [61.9, 48.55]], [60.4, 50.0]), 'b': ([[66.0, 48.55], [68.95, 48.55], [68.95, 51.3]], [67.4, 50.0]),
            'c': ([[67.6, 60.95], [70.3, 60.95], [70.6, 60.2], [70.6, 58.1]], [69.0, 59.3]), 'd': ([[55.2, 55.6], [52.65, 55.6], [52.65, 58.5], [54.2, 58.5]], [54.2, 57.2])}
    _ft = {'a': _say('yard_a', 'A woven fence', 'The Brannocks drew a line in the dirt. The next morning there was a fence on the line. By noon every family in the camp had one.'), 'b': _say('yard_b', 'A woven fence', 'A board says: MIND THE DOG. There is no dog. The board was cheaper.'),
           'c': _say('yard_c', 'A woven fence', 'This yard is one hand wider than its neighbour. Both families know it. Neither has said so yet.'), 'd': _say('yard_d', 'A woven fence', 'Four steps by five. Somebody has written over the gate: Varn, the small one.')}
    for _k, (_pts, _c) in _fam.items(): _wall('wattle', _pts, _c, say=_ft[_k])
    for _p, _l, _s in (([61.75, 50.3], 0, _say('wash_a', 'Washing', 'Three shirts and a surcoat. The surcoat is Lord Kilburn\'s. Nobody has said anything yet.')), ([66.1, 50.6], 0, {}), ([67.6, 59.9], 90, {}), ([55.3, 56.6], 90, {})):
        for _dx, _dy in ((0, 0), (.2, 0), (-.2, 0), (0, .2), (0, -.2), (.3, .3), (-.3, .3), (.3, -.3), (-.3, -.3)):
            _q = [round(_p[0] + _dx, 2), round(_p[1] + _dy, 2)]
            if _free(_q, .22, .6): _w('washline', _q, _l, **_s); break
        else: _left.append(('washline', _p, 0))
    for _x, _c in ((60.1, 58.5), (68.1, 69.7)): _wall('wattle', [[_x - .47, 55.65], [_x + .47, 55.65]], [_x, 57])
    # ---- what the water brings
    _rs = _rd.Random(911); _sea = next(b for b in S['water']['bodies'] if b['id'] == 'water:sea')['polygon']; _line = [p for p in _sea if 20 < p[0] < 107 and 66 < p[1] < 115]
    _spots = []
    for _a, _b in zip(_line, _line[1:]):
        for _k in range(int(_m.hypot(_b[0] - _a[0], _b[1] - _a[1]) / .4)):
            _t = _k * .4 / _m.hypot(_b[0] - _a[0], _b[1] - _a[1]); _x, _y = _a[0] + (_b[0] - _a[0]) * _t, _a[1] + (_b[1] - _a[1]) * _t; _dx, _dy = 60 - _x, 80 - _y; _d = _m.hypot(_dx, _dy)
            for _o in range(-4, 16):   # the first dry ground, going inland
                _p = [round(_x + _dx / _d * _o * .25, 2), round(_y + _dy / _d * _o * .25, 2)]; _z = [_land(_p[0] + u, _p[1] + v) for u in (-.25, 0, .25) for v in (-.25, 0, .25)]
                if min(_z) > 24:
                    if max(_z) - min(_z) < 90 and max(_z) < 420: _spots.append(_p)
                    break
    def _take(n, gap, used, half=.25):
        out = []; pool = _spots[:]; _rs.shuffle(pool)
        for p in pool:
            if len(out) == n: break
            if all(_m.hypot(p[0] - q[0], p[1] - q[1]) > gap for q in out) and all(_m.hypot(p[0] - q[0], p[1] - q[1]) > .45 for q in used) and _free(p, half, .3): out.append(p)
        used += out; return out
    _used = []
    for _k, _p in enumerate(_take(11, 4.5, _used)): _w('wrack', _p, _rs.randrange(0, 360), **(_say('wrack', 'Washed ashore', 'Weed, broken shells, half a barrel lid. On the lid: PROPERTY OF THE KING. It does not say which.') if _k == 3 else {}))
    for _k, _p in enumerate(_take(7, 7, _used, .4)): _w('drift', _p, _rs.randrange(0, 360))
    def _put(name, item, spots):
        for k, p in enumerate(spots, 1): S['items'].append({'id': 'item:%s_%d' % (name, k), 'item': 1437, 'at': p, 'notes': 'becomes %d' % item})   # tools/leaders.py: the first build knows only the game's items
    _put('shell', 14143, _take(16, 2.6, _used, .15)); _put('bottle_a', 14148, _take(1, 9, _used)); _put('bottle_b', 14149, _take(1, 9, _used)); _put('bottle_c', 14150, _take(1, 9, _used)); _put('sunfish', 14147, _take(3, 9, _used))
    def _near(c, r=1.2):
        for k in range(200):
            q = [round(c[0] + _rs.uniform(-r, r) * min(1, k / 20), 2), round(c[1] + _rs.uniform(-r, r) * min(1, k / 20), 2)]; z = [_land(q[0] + u, q[1] + v) for u in (-.2, 0, .2) for v in (-.2, 0, .2)]
            if max(z) - min(z) < 70 and _free(q, .15, .35) and not any(_P(b['polygon']).buffer(.35).contains(_P([(q[0] - .01, q[1]), (q[0], q[1] + .01), (q[0] + .01, q[1])])) for b in S['water']['bodies']): return q
        raise AssertionError(c)
    _put('pearl', 14144, [_near(c) for c in ([43.0, 89.0], [57.8, 93.6], [42.2, 48.6], [84.9, 90.2])])
    _put('feather', 14145, [_near(c) for c in ([78.4, 45.6], [32.6, 38.6], [24.5, 47.0], [84.4, 56.6], [81.0, 60.0])])
    _put('clover', 14146, [_near(c) for c in ([58.5, 95.6], [74.5, 95.0], [69.5, 84.5])])
    _put('tiny_town', 14151, [min((p for p in _spots if _free(p, .15)), key=lambda p: p[0])])
    print('plots:', {k: _cnt[k] for k in ('palis', 'thorn', 'reedwall', 'wreckwall', 'screen', 'wattle', 'washline', 'bedroll', 'wrack', 'drift') if k in _cnt}, 'left out', len(_left), 'shore', len(_spots)); print([l for l in _left if l[0] in ('washline', 'wattle')])
