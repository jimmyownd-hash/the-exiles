"""Shared by the maps of chapter 2: exec'd by their gen_sketch.py (which sets HERE and imports its own land). Words come in
pairs, English and Chinese; zh.json keeps the Chinese."""
H = land.build(); ZH = {}
def T(en, zh=None):
    if zh is not None: ZH[en] = zh
    return en
def hz(x, y):
    i, j = min(int(x), 126), min(int(y), 126); fx, fy = x - i, y - j
    return float(H[j, i] * (1 - fx) * (1 - fy) + H[j, i + 1] * fx * (1 - fy) + H[j + 1, i] * (1 - fx) * fy + H[j + 1, i + 1] * fx * fy)
MODELS = json.load(open(os.path.join(HERE, '..', 'gate', 'models.json')))
KIND = getattr(land, 'KIND', {}); S = {'format': 0, 'grid': 512, 'map_cells': 128, 'notes': 'Written by gen_sketch.py.'}
S['frame'] = {'playable': [19, 19, 90, 90]}
rows = [[('~' if False else int(v) // 32) for v in r] for r in H]
S['heights'] = {'grid': {'step': 4, 'unit': 32, 'rows': [[int(H[4 * j:4 * j + 4, 4 * i:4 * i + 4].mean()) // 32 for i in range(32)] for j in range(32)]},
                'nodes': [{'at': [0, 0], 'unit': 32, 'rows': rows, 'notes': 'land.py'}]}
S['water'] = {'bodies': [{'id': 'water:' + k, 'kind': KIND.get(k, 'pond'), 'level': land.LEVEL[k], 'polygon': p, **({'tile_set': 'lavtyl'} if 'lava' in k else {})} for k, p in land.PONDS.items()]}
def circle(cx, cy, r, n=14, sq=1.0):
    q = [[round(cx + r * math.cos(2 * math.pi * k / n)), round(cy + sq * r * math.sin(2 * math.pi * k / n))] for k in range(n)]; return [p for k, p in enumerate(q) if p not in q[:k]]
ALL = [[0, 0], [128, 0], [128, 128], [0, 128]]
def bed(line): return [int(round(hz(x, y) / 32) * 32) for x, y in line]
R = []
def road(link, line, width='lane', surface='dirt'):
    pts = []
    for a, b in zip(line, line[1:]):
        n = max(1, round(math.dist(a, b) / 2.5)); pts += [[round((a[0] + (b[0] - a[0]) * k / n) * 2) / 2, round((a[1] + (b[1] - a[1]) * k / n) * 2) / 2] for k in range(n)]
    pts.append([round(v * 2) / 2 for v in line[-1]]); R.append({'link': 'link:' + link, 'line': pts, 'width': width, 'surface': surface, 'bed': bed(pts)})
import land as _l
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
FENCE = {'post': 'CedVWal1', 'rail': 'CedHWal1'}; WOOD = {'top': 'CedHWal1', 'wall': 'CedHWal1'}
RBL = {'wall': 'rblst', 'window': 'rblst', 'door': 'rokdr', 'post_left': 'rblle', 'post_right': 'rblre', 'roof': 'rblrf', 'trim': 'bmplnk', 'base': 'rblst', 'gable': 'rblst'}
STC = {'wall': 'stcplan', 'window': 'stc2wdw', 'door': 'stc2dr', 'post_left': 'stcplan', 'post_right': 'stcplan', 'roof': 'straw', 'trim': 'bmplnk', 'base': 'rblst', 'gable': 'stcplan'}
_FIRST = bool(os.environ.get('NO_HOUSES'))   # the first build: our own rows are not there yet
def trodden(x, y, r, note='a place', mat='dirt'): return {'material': mat, 'polygon': circle(x, y, r), 'notes': 'Trodden: %s.' % note}
def own(name, stand_in): return stand_in if _FIRST else name
def house(key): return {'house': HOUSE[key]} if not _FIRST else {}
def fire(i, at): deco(i, at, 'cmpfyr00')
def finish(out):
    yaml.safe_dump(S, open(out, 'w', encoding='utf-8'), sort_keys=False, default_flow_style=None, width=1000, allow_unicode=True); json.dump(ZH, open(HERE + '/zh.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
