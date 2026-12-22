"""0.7.0 the look of the Foothill Cave over the hand-made rooms.base.yml and objects.base.yml: warm rock at the mouth, a green
glowing grotto, old timbers in the grain store, violet crystal where the rift bled in, grey thread-hung stone for the Mother."""
import yaml, os, copy
os.chdir(os.path.dirname(os.path.abspath(__file__))); PROPS = not os.environ.get('HIDE_NOKEY')
r = yaml.safe_load(open('rooms.base.yml')); o = yaml.safe_load(open('objects.base.yml'))
sf = lambda n, w, h: {'texture': n, 'size': [w, h]}
r['themes'] = [t for t in r['themes'] if t['id'] == 'theme:cave'] + [
    {'id': 'theme:grotto', 'wall': sf('d6uniqa', 256, 256), 'floor': sf('d6florb', 128, 128), 'ceiling': sf('d6uniqa1', 256, 256)},
    {'id': 'theme:mine', 'wall': sf('t3ll4', 256, 256), 'floor': sf('crdflr4', 128, 128), 'ceiling': sf('d2ceil2', 256, 256)},
    {'id': 'theme:rift', 'wall': sf('gset07', 256, 256), 'floor': sf('crstont', 128, 128), 'ceiling': sf('gset07', 256, 256)},
    {'id': 'theme:web', 'wall': sf('vlcwl4b', 128, 256), 'floor': sf('d8florf', 128, 128), 'ceiling': sf('tewd', 256, 256)}]
TH = {'grotto': 'grotto', 'grotto_way': 'grotto', 'grotto_east': 'mine', 'store': 'mine', 'store_way': 'mine', 'nest': 'rift', 'nest_way': 'web', 'nest_down': 'web', 'descent': 'web', 'lair': 'web'}
for x in r['rooms']:
    x.pop('theme', None); k = x['id'][5:]
    if k in TH: x['theme'] = 'theme:' + TH[k]
yaml.safe_dump(r, open('rooms.yml', 'w'), sort_keys=False, width=200, default_flow_style=None)
C = {'light:grotto': (60, 230, 190), 'light:nest_rift': (150, 84, 220), 'light:gallery': (235, 170, 110)}
for l in o['lights']:
    if l['id'] in C: l['color'] = list(C[l['id']])
    elif l['room'] == 'room:lair': l['color'] = [150, 190, 130]; l['radius'] = max(1300, l.get('radius', 0))
    elif l['room'] == 'room:nest': l['color'] = [96, 96, 170]
o['lights'] += [{'id': 'light:store_lamp', 'room': 'room:store', 'at': [3820, 1840], 'radius': 900, 'color': [235, 170, 95]}, {'id': 'light:hall_warm', 'room': 'room:hall', 'at': [3300, 300], 'radius': 1100, 'color': [170, 130, 95]},
                {'id': 'light:roost_day', 'room': 'room:roost', 'at': [700, -1500], 'radius': 1200, 'color': [170, 190, 220]}, {'id': 'light:lair_mid', 'room': 'room:lair', 'at': [7300, 300], 'radius': 1500, 'color': [120, 160, 120]}]
if PROPS:
    n = [0]
    def p(room, name, at=None, facing=0, wall=None, along=.5, height=0, **k):
        n[0] += 1; d = {'id': 'deco:d%d' % n[0], 'room': 'room:' + room, 'decoration': 'the_exiles_' + name, **k}
        d.update({'wall': wall, 'along': along, 'height': height} if wall is not None else {'at': at, 'facing': facing}); o['decorations'].append(d)
    for a, f in (([1250, 1500], 10), ([1900, 1150], 80), ([2150, 1700], 200), ([1650, 1850], 140), ([2350, 1450], 300)): p('grotto', 'glowcaps', a, f)
    for a, f in (([5150, -1480], 0), ([5480, -1560], 120), ([5900, -1100], 240)): p('nest', 'crystals', a, f)
    for a, f in (([5250, -1150], 30), ([5760, -1500], 90)): p('nest', 'eggs', a, f)
    for a, f in (([6700, -700], 20), ([7500, 850], 140), ([7000, 500], 260), ([7850, 150], 200)): p('lair', 'cocoon', a, f)
    for a, f in (([6500, 300], 60), ([7300, -500], 150), ([7700, 600], 10)): p('lair', 'eggs', a, f)
    for a, f in (([6420, -120], 20), ([7250, 150], 75), ([7650, -350], 130)): p('lair', 'webveil', a, f)
    for w, a in ((0, .5), (2, .5), (4, .5), (6, .5)): p('lair', 'webwall', wall=w, along=a, height=120)
    for w, a in ((1, .5), (3, .5)): p('nest', 'webwall', wall=w, along=a, height=90)
    for w, a in ((2, .5), (5, .5)): p('hall', 'webwall', wall=w, along=a, height=80)
    p('hall', 'cocoon', [3900, -300], 40); p('hall', 'webveil', [4150, 150], 85)
    p('store', 'grainheap', [4080, 1900], 0); p('store', 'grainheap', [3500, 1950], 120); p('store', 'hanglamp', [3820, 1840], 0); o['decorations'][-1].update(height=150, hangs=True)
for i, (rm, x, y, k) in enumerate([('mouth', 330, -380, 1), ('hall', 3150, 760, 2), ('hall', 4300, -420, 1), ('hall', 3400, -200, 3), ('roost', 260, -1650, 1), ('roost', 1150, -1850, 2), ('roost', 1250, -1250, 3), ('gallery', 2560, -1860, 1), ('gallery', 3560, -1560, 3)]):
    o['decorations'].append({'id': 'deco:st%d' % i, 'room': 'room:' + rm, 'decoration': 'stlmite%d' % k, 'at': [x, y]})
if PROPS:
    for rm, a in (('mouth', 1), ('mouth', 4), ('roost', 2), ('gallery', 3)): p(rm, 'webwall', wall=a, along=.5, height=110)
    for rm, at, h in (('mouth', [500, 300], 240), ('mouth', [1050, -150], 240), ('roost', [700, -1700], 330)): p(rm, 'roots', at, 40); o['decorations'][-1].update(height=h, hangs=True)
o['lights'] += [{'id': 'light:mouth_moss', 'room': 'room:mouth', 'at': [700, 200], 'radius': 1000, 'color': [150, 120, 90]}, {'id': 'light:gallery_b', 'room': 'room:gallery', 'at': [2700, -1700], 'radius': 900, 'color': [215, 150, 92]}]
if PROPS:
    _b = next(m for m in o['monsters'] if m.get('name') == 'Spider Mother'); _b['monster'] = 20512; _b.pop('hp', None); o['relations'] = [{'of': [20512], 'toward': 'party', 'relation': 'hostile'}]
yaml.safe_dump(o, open('objects.yml', 'w'), sort_keys=False, width=200, default_flow_style=None, allow_unicode=True)
