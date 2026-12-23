"""Small helpers shared by the two guild dungeons (stable, fold): rooms, openings, things, events, strings."""
import yaml, json, os, math
_SZ = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'art/texsizes.json')))
class Dungeon:
    def __init__(s, theme, ambient=12):
        s.themes, s.rooms, s.opens = [], [], []; s.R = {}; s.theme0 = theme; s.ambient = ambient
        s.O = {k: [] for k in ('doors', 'switches', 'chests', 'monsters', 'decorations', 'lights', 'items', 'exits')}
        s.E = []; s.zh = {}; s.start = None
    def T(s, en, zh): s.zh[en] = zh; return en
    def tex(s, name, size):   # our own pictures lie once over their face, named at their native size
        if not name.startswith('the__'): return {'texture': name, 'size': size}
        door = name[5:] in ('paw', 'drop', 'oats', 'star', 'dice', 'scale', 'ear', 'horsd', 'faces')
        return {'texture': name, 'size': [128, 256 if door else 128], 'fit': True}
    def theme(s, i, wall, floor, ceil, **kw):
        s.themes.append(dict({'id': 'theme:' + i, 'wall': s.tex(*wall), 'floor': s.tex(*floor), 'ceiling': s.tex(*ceil)}, **kw))
    def poly(s, i, name, pts, floor, ceil, theme=None, **kw):
        a = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))
        if a < 0: pts = pts[::-1]
        r = {'id': 'room:' + i, 'name': name, 'outline': [list(map(int, p)) for p in pts], 'floor': floor, 'ceiling': ceil}
        if theme: r['theme'] = 'theme:' + theme
        r.update(kw); s.rooms.append(r); s.R[i] = r; return r
    def box(s, i, name, x0, y0, x1, y1, floor, ceil, theme=None, **kw):
        return s.poly(i, name, [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], floor, ceil, theme, **kw)
    def oct(s, i, name, cx, cy, rx, ry, floor, ceil, theme=None, cut=0.42, **kw):
        a, b = int(rx * cut / 8) * 8, int(ry * cut / 8) * 8
        return s.poly(i, name, [[cx - a, cy - ry], [cx + a, cy - ry], [cx + rx, cy - b], [cx + rx, cy + b], [cx + a, cy + ry],
                                [cx - a, cy + ry], [cx - rx, cy + b], [cx - rx, cy - b]], floor, ceil, theme, **kw)
    def path(s, i, name, pts, width, height, theme=None, **kw):
        r = {'id': 'room:' + i, 'name': name, 'path': [list(p) for p in pts], 'width': width, 'floor': pts[0][2], 'ceiling': pts[0][2] + height}
        if theme: r['theme'] = 'theme:' + theme
        r.update(kw); s.rooms.append(r); s.R[i] = r; return r
    def open(s, a, b, width='full', height='full', **kw):
        o = {'id': 'open:%s_%s' % (a, b), 'from': 'room:' + a, 'to': 'room:' + b, 'width': width, 'height': height}
        o.update(kw); s.opens.append(o); return o['id']
    def add(s, _k, **kw): s.O[_k].append(kw); return kw
    def door(s, i, opening, tex=('BeemDorC', [128, 128]), kind='slide_up', **kw):
        return s.add('doors', id='door:' + i, opening=opening, kind=kind, thickness=16, surface=s.tex(*tex), **kw)
    def deco(s, i, room, name, at, **kw): return s.add('decorations', id='deco:' + i, room='room:' + room, decoration=name, at=list(at), **kw)
    def torch(s, i, room, wall, along, h=130, name='6torch01'): return s.add('decorations', id='deco:' + i, room='room:' + room, decoration=name, wall=wall, along=along, height=h)
    def light(s, i, room, at, r, c): return s.add('lights', id='light:' + i, room='room:' + room, at=list(at), radius=r, color=list(c))
    def mon(s, i, room, num, at, group, **kw):
        d = dict(id='mon:' + i, room='room:' + room, monster=num, at=list(at), hostile=True, group=group); d.update(kw); return s.add('monsters', **d)
    def crew(s, camp, room, gid, parts):
        """parts: (monster, part, [x, y] ...): who fights, and how (host_talk.py); host.json is read by tools/gen400.py"""
        s.PARTS = getattr(s, 'PARTS', {}); s.AMB = getattr(s, 'AMB', [])
        for m, role, *at in parts:
            for p in at: i = 'c%d_%d' % (camp, len(s.PARTS)); s.mon(i, room, m, p, gid); s.PARTS['mon:' + i] = (role, camp)
    def part(s, role, camp, *ids):
        s.PARTS = getattr(s, 'PARTS', {})
        for i in ids: s.PARTS['mon:' + i] = (role, camp)
    def ambush(s, gid, at, r, en, zh): s.AMB = getattr(s, 'AMB', []); s.AMB.append([gid, at[0], at[1], r, s.T(en, zh)])
    def host_done(s):
        al = [m['id'] for m in s.O['monsters']]; json.dump({'roles': [[al.index(i), str(s.O['monsters'][al.index(i)]['monster']), r, c] for i, (r, c) in s.PARTS.items()], 'ambush': getattr(s, 'AMB', []), 'count': len(al)}, open('host.json', 'w'), ensure_ascii=False)
    def boss(s, i, room, own, base, at, group, **kw):   # our own kind once the mod's tables are mounted
        if s.PROPS: s.O['relations'] = [{'of': [own], 'toward': 'party', 'relation': 'hostile'}]
        return s.mon(i, room, own if s.PROPS else base, at, group, **kw)
    def chest(s, i, room, at, lvl, n, **kw):   # with the event that opens it: a chest without one is only a box
        if not s.PROPS: kw.pop('items', None)   # the first pass knows none of the mod's things
        s.ev('chest_' + i, 'chest', 'chest:' + i, title='Chest')
        return s.add('chests', id='chest:' + i, room='room:' + room, at=list(at), kind='ch1', treasure_level=lvl, random_items=n, **kw)
    def plat(s, i, room, at, size, rise, tex=('cr64', [64, 64]), **kw):
        p = dict({'id': 'plat:' + i, 'at': list(at), 'size': list(size), 'rise': rise, 'surface': s.tex(*tex)}, **kw)
        s.R[room].setdefault('platforms', []).append(p); return p
    def straw(s, i, room, at, size):   # a flat patch of straw: drawn, walked over, never in the way
        p = {'id': 'plat:' + i, 'at': list(at), 'size': list(size), 'rise': 4, 'solid': False, 'surface': s.tex('straw', [256, 256])}
        s.R[room].setdefault('platforms', []).append(p)
    def ev(s, i, preset, source=None, **kw):
        e = {'id': 'evt:' + i, 'preset': preset}
        if source: e['source'] = source
        e.update(kw); s.E.append(e); return e
    def read(s, i, source, title, text, **kw): return s.ev(i, 'text', source, title=title, text=text, window=True, **kw)
    def keep(s, i, source, item, title, text):   # read it, and the first time keep a copy
        v = i + '_kept'; n = [{'message': text}]
        g = [{'set': {'var': {'map_var': v}, 'value': 1}}] + ([{'give_item': item}] if s.PROPS else []) + n
        return s.ev(i, 'script', source, title=title, condition={'not': {'map_var': v}}, else_effects=n, effects=g)
    # ---- 0.7.0 dressing: whole looks from the game's own sets, and our own furniture (tools/props.py) in place of blocks
    SZ = _SZ
    PROPS = not os.environ.get('HIDE_NOKEY')   # the first pass of make_mod.sh builds before the mod's records exist
    def sf(s, n):   # a surface by name at its native size; (name, size) as given
        if isinstance(n, tuple): return {'texture': n[0], 'size': list(n[1])}
        return {'texture': n, 'size': s.SZ[n.lower()] if n.lower() in s.SZ else [128, 128]}
    def look(s, rooms, wall, floor, ceil, bands=(), reveal=None, ends=None):
        """bands: (height above the floor where it ends, texture) from the floor up; the wall goes on above them"""
        i = 'theme:look%d' % len(s.themes); t = {'id': i, 'wall': s.sf(wall), 'floor': s.sf(floor), 'ceiling': s.sf(ceil)}
        if bands: t['bands'] = [{'height': h, 'surface': s.sf(n)} for h, n in bands]
        if reveal: t['reveal'] = s.sf(reveal)
        if ends: t['ends'] = {'length': ends[0], 'surface': s.sf(ends[1])}
        s.themes.append(t)
        for r in rooms.split(): s.R[r]['theme'] = i
    def rafters(s, room, axis='x', every=256, width=24, depth=24, tex='bmplnk', drop=0):
        """bars under the ceiling across a convex room; axis: the way each bar runs"""
        r = s.R[room]; o = r['outline']; a = 0 if axis == 'x' else 1; b = 1 - a; lo, hi = min(p[b] for p in o), max(p[b] for p in o)
        n = max(1, round((hi - lo) / every)); step = (hi - lo) / n
        for k in range(1, n) if n > 1 else [.5]:
            v = round(lo + k * step); cut = []
            for p, q in zip(o, o[1:] + o[:1]):
                if (p[b] - v) * (q[b] - v) < 0: cut.append(p[a] + (q[a] - p[a]) * (v - p[b]) / (q[b] - p[b]))
            if len(cut) < 2: continue
            x0, x1 = math.ceil(min(cut)) + 1, math.floor(max(cut)) - 1; f = lambda u: [u, v] if a == 0 else [v, u]
            r.setdefault('beams', []).append({'path': [f(x0), f(x1)], 'width': width, 'depth': depth, 'bottom': r['ceiling'] - depth - drop, 'surface': s.sf(tex)})
    def posts(s, rooms, tex):   # the room's pillars in a surface of their own
        for k in rooms.split():
            for q in s.R[k].get('pillars', []): q['surface'] = s.sf(tex)
    def prop(s, i, room, name, at=None, facing=270, wall=None, along=.5, height=0, block=None, **kw):
        if not s.PROPS: return
        d = dict(id='deco:' + i, room='room:' + room, decoration='the_exiles_' + name, **kw)
        if wall is not None: d.update(wall=wall, along=along, height=height)
        else: d.update(at=list(at), facing=facing)
        if height and wall is None: d['height'] = height
        if block: s.plat('blk_' + i, room, at, block[:2], block[2], ('bmplnk', [256, 256]), visible=False); d['inside'] = 'plat:blk_' + i; d['floor_height'] = s.R[room]['floor']
        s.O['decorations'].append(d)
    def swap(s, name, *ids, facing=270, height=0):
        """our own model where a block stood: the block stays as an unseen solid, the model takes its click"""
        if not s.PROPS: return
        for i in ids:
            for rid, r in s.R.items():
                for p in r.get('platforms', []):
                    if p['id'] == 'plat:' + i:
                        p['visible'] = False; s.O['decorations'].append({'id': 'deco:' + i, 'room': 'room:' + rid, 'decoration': 'the_exiles_' + name, 'at': list(p['at']), 'facing': facing, 'floor_height': next((l['floor'] for l in r.get('levels', []) if min(q[0] for q in l['outline']) < p['at'][0] < max(q[0] for q in l['outline']) and min(q[1] for q in l['outline']) < p['at'][1] < max(q[1] for q in l['outline'])), r['floor']), 'inside': p['id'], **({'height': height} if height else {})})
            for e in s.E:
                if e.get('source') == 'plat:' + i and e.get('trigger') != 'step': e['source'] = 'deco:' + i
    def write(s, notes=''):
        y = lambda o, f: yaml.safe_dump(o, open(f, 'w', encoding='utf-8'), sort_keys=False, width=200, default_flow_style=None, allow_unicode=True)
        y({'format': 0, 'themes': s.themes, 'defaults': {'theme': 'theme:' + s.theme0, 'ambient': s.ambient}, 'rooms': s.rooms, 'openings': s.opens}, 'rooms.yml')
        o = {'format': 0, 'start': s.start}; o.update({k: v for k, v in s.O.items() if v}); y(o, 'objects.yml')
        import re
        vs = list(dict.fromkeys(re.findall(r'"map_var": "([a-z_0-9]+)"', json.dumps(s.E)))); vs.sort(key=lambda v: v.endswith('_kept'))   # later ones last: saves keep the numbers
        y({'format': 0, 'variables': vs, 'events': s.E}, 'wiring.yml')
        json.dump(s.zh, open('zh.json', 'w', encoding='utf-8'), ensure_ascii=False)
        print(len(s.rooms), 'rooms,', len(s.O['monsters']), 'monsters,', len(s.E), 'events')
# A question asked with buttons: tools/choices.py turns the typed question of the built script into a choice box.
def choices(ask, options, wrong, message=None):
    """options: strings, the right one with a leading *"""
    q = {'ask': ask, 'answers': ['@'] + options, 'wrong_text': wrong}
    if message: q['message'] = message
    return q
