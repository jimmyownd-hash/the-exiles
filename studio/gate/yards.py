# Everybody has a bit of ground of his own: gardens, washing, wood for the winter, stalls on the square, and what a camp leaves lying.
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
        elif d['kind'] == 'platform': o.append(_P3(x, y).buffer(max(d['size']) / 1024 + .08))
        elif d['kind'] == 'tent': o.append(_P3(x, y).buffer(max(d['size']) / 1024 + .1))
        else: o.append(_P3(x, y).buffer(.22))
    return o + [_P3(a['at']).buffer(.28) for a in S['actors'] if not a.get('hidden')]
_R = _U2([_L2(r['line']).buffer(.42) for r in S['roads']]); _busy = _U2(_foot()); _put = []; _lost = []
_doors = [([60, 55.5], [60, 57]), ([65.4, 58.6], [63, 58.9]), ([65.1, 62], [63, 61.6]), ([60.2, 64.4], [60.2, 63.4]), ([56.3, 64.6], [57.4, 63.4]), ([54.6, 55.5], [56, 57])]
_busy = _busy.union(_U2([_L2(d).buffer(.4) for d in _doors])).union(_P3(60, 60).buffer(1.0))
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
# ---- the town
garden(68.0, 57.0, .6, .5, 'w', FL); garden(55.0, 67.0, .55, .45, 's', VEG); garden(63.6, 69.2, .5, .4, 'n', FL); garden(65.4, 53.4, .45, .45, 'w', FL)
lay('washline', [67.6, 60.4], 200, .26, **say('Washing', '晾着的衣服', "Four aprons, each with a lord's arms embroidered on it. Three have been unpicked.", '四条围裙，每条都绣过一位领主的纹章。有三条已经拆掉了。'))
lay('washline', [58.8, 51.0], 90, .26); lay('washline', [53.8, 60.9], 0, .26)
lay('logstack', [53.4, 64.4], 0, .3); lay('sawbuck', [54.6, 66.0], 40, .26); lay('plankpile', [68.0, 64.4], 20, .28, **say('A stack of planks', '一堆木板', 'Keep out of the rain. For the next lord\'s house.', '别淋着雨。给下一位领主盖房用的。'))
lay('haypile', [56.8, 69.2], 0, .26); lay('trough', [58.4, 66.6], 0, .22); lay('hitchrail', [64.6, 57.4], 180, .24)
for k, (at, l, te, tz, en, zh) in enumerate((([57.4, 58.7], 0, 'A stall', '货摊', 'WOOD FOR ORE, TEN FOR ONE. In smaller letters: better rates if you own more markets.', '木头换矿石，十换一。下面还有行小字：名下市场越多，价钱越公道。'),
    ([57.4, 60.4], 0, 'A stall', '货摊', 'Second-hand crowns. No returns.', '二手王冠。售出概不退换。'), ([62.9, 60.9], 180, 'A stall', '货摊', 'Eel pie, eel broth, eel on a stick. Beside it, very small: also turnips.', '鳝鱼馅饼，鳝鱼汤，鳝鱼串。旁边写着很小的字：也有萝卜。')), 1):
    if lay('counter', at, l, .30, **say(te, tz, en, zh)): lay('stool', [at[0] + (-.45 if l == 0 else .45), at[1]], 0, .1)
for at in ([57.0, 59.5], [61.6, 55.2]): lay('', at, r=.12, deco_=('bigbarel', 'smlbarel')[len(_put) % 2])
lay('loot', [58.4, 66.2], 0, .26, title=T('Sacks and crates', '麻袋和箱子')); lay('perch', [61.0, 50.6], 0, .2); lay('oldgun', [68.6, 61.8], 0, .24, **say('An old gun', '一门老炮', 'It points at the dragons. A bird has nested in the barrel, and the town has decided not to disturb the bird.', '炮口对着龙。炮管里有只鸟筑了巢，镇上开会决定：不要打扰那只鸟。'))
# ---- the picket: a trench, lances, and somebody's cards on a drum
lay('dutypost', [95.4, 90.2], 0, .22); lay('bedroll', [97.6, 89.9], 0, .22); lay('bedroll', [98.6, 92.9], 60, .22); lay('tiltpost', [100.8, 94.2], 0, .24, title=T('A tilting post', '枪靶')); lay('quintain', [102.2, 91.4], 90, .26); lay('washline', [100.6, 88.9], 90, .26); lay('logstack', [96.2, 94.6], 0, .3); lay('saddlerack', [101.0, 89.6], 0, .2)
# ---- Nan, and Grumm under his bridge
lay('washline', [76.6, 76.4], 45, .26); lay('reedwall', [79.6, 77.4], 0, .26); lay('reedwall', [79.6, 76.9], 0, .26); lay('stool', [78.9, 76.7], 0, .1); garden(79.6, 80.0, .5, .4, 'n', VEG, 'reedwall')
lay('bedroll', [45.8, 74.2], 60, .22); deco('grumm_fire', near([45.6, 73.4], .2), 'cmpfyr00'); lay('coinheap', [45.4, 74.6], 0, .16, **say("Grumm's savings", '格鲁姆的积蓄', 'Eleven coppers, sorted by size.', '十一枚铜板，按大小排好了。')); lay('fishrack', [46.6, 75.8], 90, .24)
# ---- the crag: what dragons leave
r_ = random.Random(3)
for k in range(46):
    a = r_.uniform(0, 6.28); d = r_.uniform(3.5, 9.5); at = [round(38.6 + d * math.cos(a), 2), round(60 + d * math.sin(a), 2)]
    if _wat0.contains(_P3(at)) or math.dist(at, (45, 60)) < 2.4 or _P3(at).intersects(_busy): continue
    deco('crag_%d' % k, at, ('6rock01', 'rock65', 'rock68', '6rock01', '6tree28')[k % 5])
print('yards: %d put, left out %s' % (len(_put), _lost))
