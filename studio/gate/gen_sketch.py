#!/usr/bin/env python3
"""Writes sketch.yml of Gateway (the_exiles, chapter 2). Land: land.py (node by node). Cells: x east, y south, 0..128.
Words come in pairs, English and Chinese: zh.json keeps the Chinese for fill_po.py."""
import json, math, os, sys, yaml, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import land
H = land.build(); ZH = {}
def T(en, zh=None):
    if zh is not None: ZH[en] = zh
    return en
def hz(x, y):
    i, j = min(int(x), 126), min(int(y), 126); fx, fy = x - i, y - j
    return float(H[j, i] * (1 - fx) * (1 - fy) + H[j, i + 1] * fx * (1 - fy) + H[j + 1, i] * (1 - fx) * fy + H[j + 1, i + 1] * fx * fy)
MODELS = json.load(open(HERE + '/models.json'))
S = {'format': 0, 'grid': 512, 'map_cells': 128, 'notes': 'Gateway: written by gen_sketch.py.'}
S['frame'] = {'playable': [19, 19, 90, 90]}
rows = [[('~' if False else int(v) // 32) for v in r] for r in H]
S['heights'] = {'grid': {'step': 4, 'unit': 32, 'rows': [[int(H[4 * j:4 * j + 4, 4 * i:4 * i + 4].mean()) // 32 for i in range(32)] for j in range(32)]},
                'nodes': [{'at': [0, 0], 'unit': 32, 'rows': rows, 'notes': 'land.py'}]}
S['water'] = {'bodies': [{'id': 'water:' + k, 'kind': 'pond', 'level': land.LEVEL[k], 'polygon': p} for k, p in land.PONDS.items()]}
def circle(cx, cy, r, n=14, sq=1.0):
    q = [[round(cx + r * math.cos(2 * math.pi * k / n)), round(cy + sq * r * math.sin(2 * math.pi * k / n))] for k in range(n)]; return [p for k, p in enumerate(q) if p not in q[:k]]
ALL = [[0, 0], [128, 0], [128, 128], [0, 128]]
S['ground'] = [   # the kinds the game knows (footsteps, plants); what is seen is painted by tools/gate_materials.py
    {'material': 'dirt', 'polygon': ALL},
    {'material': 'grass', 'polygon': [[60, 62], [66, 60], [128, 60], [128, 128], [62, 128], [61, 84]], 'notes': 'The meadows of the south-east.'},
    {'material': 'swamp', 'polygon': [[62, 58], [62, 34], [60, 20], [60, 0], [128, 0], [128, 58], [84, 59], [70, 60]], 'notes': 'The red woods of the north-east.'},
    {'material': 'grass', 'polygon': circle(60, 60, 11, 20), 'notes': 'The island.'},
    {'material': 'dirt', 'steeper_than': 400, 'polygon': ALL},
    {'material': 'dirt', 'polygon': [[57, 57], [63, 57], [63, 63], [57, 63]], 'notes': 'Trodden: the square.'},
    {'material': 'dirt', 'polygon': circle(28, 100, 2.4), 'notes': 'Trodden by ogres.'},
    {'material': 'dirt', 'polygon': circle(97, 92, 3), 'notes': 'Trodden: the picket.'}, {'material': 'dirt', 'polygon': circle(99, 28, 2), 'notes': 'Trodden: the grove.'},
] + [{'material': 'dirt', 'polygon': circle(x, y, 2.2), 'notes': 'Trodden: a mine.'} for x, y in ((87.2, 61), (75.2, 35.4), (72.4, 86), (36.8, 76.4))] + [{'material': 'dirt', 'polygon': circle(45, 60, 2), 'notes': 'Trodden: the ledge.'}
]
def bed(line): return [int(round(hz(x, y) / 32) * 32) for x, y in line]
R = []
def road(link, line, width='lane', surface='dirt'):
    pts = []
    for a, b in zip(line, line[1:]):
        n = max(1, round(math.dist(a, b) / 2.5)); pts += [[round((a[0] + (b[0] - a[0]) * k / n) * 2) / 2, round((a[1] + (b[1] - a[1]) * k / n) * 2) / 2] for k in range(n)]
    pts.append([round(v * 2) / 2 for v in line[-1]]); R.append({'link': 'link:' + link, 'line': pts, 'width': width, 'surface': surface, 'bed': bed(pts)})
import land as _l
_p = lambda a, r: tuple(round(v, 1) for v in _l.pol(a, r))
road('se', [(111, 93), (101, 92), (94, 89), (88, 86), (82, 81), (77, 77), (68, 68), (64, 63.5)], 'road', 'cobbles')
road('ne', [(104.5, 20), (103, 25), (95, 32), (89, 36), (84, 39.5), (77.5, 42.5), (72.8, 47.2)], 'lane', 'cobbles'); road('ne2', [(70.6, 49.4), (67.6, 52.4), (63.5, 57)], 'lane', 'cobbles')
road('nw', [(20, 23.5), (24, 24.5), (33, 31.5), (38, 35), (42.4, 42.4), (47.2, 47.2)], 'lane', 'cobbles'); road('nw2', [(49.2, 49.2), (52.6, 52.6), (57, 57.4)], 'lane', 'cobbles')
road('sw', [(24, 109), (24.6, 103.4), (32, 95), (38, 88), (42.5, 78.5), (46.8, 73.2)]); road('sw2', [(49.8, 70.2), (52.6, 67.4), (57, 63)])
road('west', [(49, 60), (52.5, 60), (57.5, 60)], 'lane', 'cobbles')
_rg = lambda a0, a1: [_p(a, max(_l.shore(a), 19) + 1.9) for a in range(a0, a1 + 1, 7)]
road('ring_n', _rg(-132, -48)); road('ring_e', _rg(-42, 42)); road('ring_s', _rg(48, 132))
S['roads'] = R
S['points'] = [{'id': 'entrance:start', 'at': [106, 93], 'facing': 'w'}]
S['areas'] = [{'id': 'zone:town', 'kind': 'keep_clear', 'polygon': circle(60, 60, 11, 16)}]
S['structures'], S['actors'], S['events'], S['items'], S['sounds'], S['scatter'] = [], [], [], [], [], []
BY = {}
def st(i, kind, **kw):
    d = {'id': 'thing:' + i, 'kind': kind}; d.update(kw); assert i not in BY, i; S['structures'].append(d); BY[i] = d; return d
def deco(i, at, name, **kw): return st(i, 'decoration', at=list(at), decoration=name, **kw)
_cnt = {}
def w(prop, at, look=270, **kw):   # our own models: tools/gate_names.py gives them their name after the first build
    _cnt[prop] = _cnt.get(prop, 0) + 1; t = -look % 360; return deco('w_%s_%d' % (prop, _cnt[prop]), at, 'rock12', turn=round(t - 360 if t > 180 else t), **kw)
def say(ten, tzh, en, zh): return dict(title=T(ten, tzh), effects=[{'text': T(en, zh)}])
def call(ten, tzh, lua): return dict(title=T(ten, tzh), effects=[{'lua': lua}])
def model(i, name, at, want=None, sink=6, **kw):
    m = MODELS[name]; have = name.rstrip('0123456789_')[-1]; turn = 0
    if want: turn = ('NESW'.index(want) - 'NESW'.index(have)) * 90 % 360
    if turn: kw['turn'] = turn - 360 if turn > 180 else turn
    hx, hy = m['size'][0] / 1024, m['size'][1] / 1024
    if turn in (90, 270): hx, hy = hy, hx
    g = min(hz(at[0] + a * hx * .9, at[1] + b * hy * .9) for a in (-1, 0, 1) for b in (-1, 0, 1))
    return st(i, 'model', **{'from': {'map': m['map'], 'models': [name]}, 'at': list(at), 'raise': int(g - m['z'] - sink)}, **kw)
def actor(i, monster, at, **kw):
    a = {'id': 'actor:' + i, 'monster': str(monster), 'at': list(at), 'spread': 0}; a.update(kw); S['actors'].append(a); return a
def team(gid, key, at, parts, hostile=True, **kw):
    for n, p in enumerate(parts, 1): actor('%s_%d' % (key, n), p[0], [round(at[0] + p[1], 2), round(at[1] + p[2], 2)], group=gid, hostile=hostile, **({'carries': p[3]} if len(p) > 3 else {}), **kw)
def chest(i, at, level, n, **kw): return st(i, 'chest', at=list(at), title='Chest', chest={'level': level, 'random_items': n}, **kw)
def scatter(i, kinds, count, spacing, poly, **kw): S['scatter'].append(dict({'id': 'scatter:' + i, 'kinds': kinds, 'count': count, 'spacing': spacing, 'polygon': poly}, **kw))
def sign(i, at, arms): st(i, 'sign', at=list(at), title=T('Signpost', '路标'), arms=[{'title': T(en, zh), 'toward': d} for en, zh, d in arms])
def wall(i, line, tex, h=208, th=56, **kw): return st(i, 'wall', line=[list(p) for p in line], thickness=th, height=h, top='follow', textures={'wall': tex[0], 'top': tex[1]}, **kw)
def fire(i, at): deco(i, at, 'cmpfyr00')
FENCE = {'post': 'CedVWal1', 'rail': 'CedHWal1'}; WOOD = {'top': 'CedHWal1', 'wall': 'CedHWal1'}
RBL = {'wall': 'rblst', 'window': 'rblst', 'door': 'rokdr', 'post_left': 'rblle', 'post_right': 'rblre', 'roof': 'rblrf', 'trim': 'bmplnk', 'base': 'rblst', 'gable': 'rblst'}
STC = {'wall': 'stcplan', 'window': 'stc2wdw', 'door': 'stc2dr', 'post_left': 'stcplan', 'post_right': 'stcplan', 'roof': 'straw', 'trim': 'bmplnk', 'base': 'rblst', 'gable': 'stcplan'}
from shapely.geometry import Polygon as _Pw; from shapely.ops import unary_union as _Uw
_wat0 = _Uw([_Pw(p).buffer(.4) for p in land.PONDS.values()])
BOSS = {} if os.environ.get('NO_HOUSES') else dict(foreman=20545, karel=20530, vet=20533, bow=20536, sump=20542)   # our own kinds, once the tables are staged
for _pt in ('town.py', 'camps.py', 'marsh.py', 'yards.py', 'night.py', '../ch2lib/hostlib.py', 'host.py', 'plants.py'): exec(open(os.path.join(HERE, _pt), encoding='utf-8').read())
out = sys.argv[1] if len(sys.argv) > 1 else 'sketch.yml'
yaml.safe_dump(S, open(out, 'w', encoding='utf-8'), sort_keys=False, default_flow_style=None, width=1000, allow_unicode=True)
json.dump(ZH, open(HERE + '/zh.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
