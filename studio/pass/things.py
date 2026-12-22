# Executed by gen_sketch.py: roads, points, areas, plants, structures, people and events of Pillar Pass.
Q0_SENT = 150062   # the first journal line: go down to the camp
Q = dict(q1=150001, q1done=150002, q2=150003, q2done=150004, q3=150005, q3done=150006, q4=150007, q4done=150008,
         q5=150009, q5done=150010, bounty=150011, bountydone=150012, lost1=150021, lost2=150022, lost3=150023,
         lost3dead=150024, pillar1=150031, pillar2=150032, pillar3=150033, letter=150034, spiders=150041,
         peasant_home=150042, intro=150061, q0=150062, q0done=150063)
ITEM = dict(token=14101, seal=14102, letter=14103, stake=14104, badge=14105, fang=14106)
NPCN = dict(lost1=7131, lost2=7132, lost3=7133, lord=7101, kilburn=7102, quarter=7103, messenger=7104, knight=7105, wife=7106, hunter=7107, peasant=7108)
HOUSE = dict(tent=2101, supply=2102, hut=2103, healer=2104, drill=2105, smith=2106,
             r1=2111, r2=2112, r3=2113, r4=2114, r5=2115, r6=2116)
G = dict(folk=85, guards=55, lost1=61, lost2=62, lost3=63, spiders=64, snake=70, settlers=66, watch=87, raid=88)
SEER_DOOR = [-3891, 19712, 3296]   # west of the Seer's door on his star-shaped deck, Castle Ironfist (outd3)
TXT = {}
def T(key, text):
    TXT[key] = text
    return text

# Road beds follow the land as built without roads (peaks and terraces included): a bed read from the plain land
# under them cut trenches through the downs. make_mod.sh builds the land once without roads into /tmp/pp_land.json.
_BUILT = None
if os.path.exists('/tmp/pp_land.json') and not os.environ.get('NO_ROADS'):
    import json as _j
    _BUILT = _j.load(open('/tmp/pp_land.json'))['map']['terrain']['height_map']
def _built_land(x, y):
    i, j = int(x), int(y); fx, fy = x - i, y - j; h = lambda a, b: _BUILT[b * 128 + a] * 32
    return h(i, j) * (1 - fx) * (1 - fy) + h(i + 1, j) * fx * (1 - fy) + h(i, j + 1) * (1 - fx) * fy + h(i + 1, j + 1) * fx * fy
def bed(line):
    f = _built_land if _BUILT else land
    return [int(round(f(x, y) / 32) * 32) for x, y in line]

def road(link, line, width='lane', surface='dirt', beds=None, **kw):
    r = {'link': link, 'line': [list(p) for p in line], 'width': width, 'surface': surface}
    r['bed'] = beds if beds else bed(line)
    r.update(kw)
    return r

R = []
R.append(road('link:pass_road', [[64, 31], [69, 34], [71, 37], [66, 39.5], [60, 41.5], [58, 44], [62, 46], [64, 47]], 'road',
              beds=[GATE, 2656, 2432, 2208, 1984, 1792, 1664, COURT]))
R.append(road('link:camp_street', [[64, 47], [64, 51], [64, 52.5], [64, 61]], 'road', beds=[COURT, COURT, CAMP, CAMP]))
R.append(road('link:valley_road', [[64, 61], [64, 63], [67, 64.5], [65, 66.5], [62, 68], [62, 72], [62, 76]], 'road',
              beds=[CAMP, 1120, 896, 640, 480, 416, VALLEY]))
R.append(road('link:valley_path', [[62, 76], [62, 86], [65, 92], [67, 94]]))
R.append(road('link:shelf_path', [[52, 52], [51.5, 48.5], [49, 45.5], [46, 42.5], [43, 41], [40, 41.5]],
              beds=[CAMP, CAMP, 1600, 1856, SHELF, SHELF]))
R.append(road('link:crag_path', [[40, 41.5], [36, 41], [33.5, 39.5], [32, 38]], beds=[SHELF, SHELF, 2240, 2464]))
R.append(road('link:ridge_path', [[76, 54], [79, 53], [82, 50], [84.5, 48], [86, 47]], beds=[CAMP, 1536, 1856, 2112, 2272]))
R.append(road('link:lookout_path', [[75, 50], [77, 48], [78.5, 46]], beds=[CAMP, 1696, 2048]))
R.append(road('link:ravine_path', [[62, 76], [70, 77], [78, 77], [82, 74], [82, 63]], beds=[VALLEY, VALLEY, VALLEY, 448, 448]))
R.append(road('link:cave_path', [[78, 77], [83, 81], [86.5, 84]]))
R.append(road('link:rocks_path', [[62, 80], [55, 80], [53, 80]]))
R.append(road('link:rocks_path', [[48.5, 80], [44, 83], [38, 88], [33, 93]]))
S['roads'] = [] if os.environ.get('NO_ROADS') else R

S['points'] = [
    {'id': 'entrance:glimmer', 'at': [64, 29], 'facing': 's'},
    {'id': 'entrance:cave_door', 'at': [86, 84], 'facing': 'w'},
]

def area(pid, slot, at, r, count=1, **kw):
    a = {'id': pid, 'kind': 'encounter', 'count': count, 'slot': slot, 'circle': {'at': list(at), 'r': r}}
    a.update(kw); return a
S['areas'] = [
    area('pop:tarn_suckers', 2, [38, 42], 2),
    area('pop:shelf_suckers', 3, [34, 54], 2),
    area('pop:crag_suckers', 3, [33, 38], 2),
    area('pop:ridge_suckers', 2, [85, 48], 2),
    area('pop:ravine_cobras', 1, [82, 67], 1),
    area('pop:edge_cobras', 1, [73, 73], 2),
    area('pop:valley_suckers', 3, [56, 93], 3, count=2),
    area('pop:hill_suckers', 3, [74, 91], 3),
    area('pop:rocks_cobras', 1, [34, 92], 3, count=2),
    area('pop:cave_cobras', 1, [84, 82], 2),
    {'id': 'zone:camp', 'kind': 'keep_clear', 'polygon': [[52, 46], [76, 46], [77, 59], [73, 62], [55, 62], [51, 58]]},
    {'id': 'zone:gate', 'kind': 'keep_clear', 'circle': {'at': [64, 28], 'r': 4}},
    {'id': 'zone:valley', 'kind': 'items', 'count': 2, 'level': 1, 'circle': {'at': [58, 96], 'r': 3}},
    {'id': 'zone:rocks', 'kind': 'items', 'count': 2, 'level': 2, 'circle': {'at': [30, 96], 'r': 2}},
]

VALLEY_POLY = [[42, 68], [79, 68], [84, 75], [84, 98], [76, 104], [46, 104], [38, 96], [38, 75]]
S['scatter'] = [
    {'id': 'scatter:valley_wood_w', 'kinds': {'6tree01': 5, '6tree02': 3, '6tree05': 1}, 'count': 46, 'spacing': 1.4,
     'polygon': [[39, 70], [47, 69], [47, 87], [42, 88], [38, 82]], 'edge_thin': {'width': 3, 'keep': 0.33}},
    {'id': 'scatter:valley_wood_s', 'kinds': {'6tree01': 5, '6tree02': 3, '6tree05': 1}, 'count': 60, 'spacing': 1.4,
     'polygon': [[46, 98], [58, 97], [66, 99], [76, 99], [76, 104], [46, 104]], 'edge_thin': {'width': 3, 'keep': 0.33}},
    {'id': 'scatter:valley_wood_e', 'kinds': {'6tree01': 4, '6tree02': 3, '6tree05': 1}, 'count': 44, 'spacing': 1.4,
     'polygon': [[72, 84], [84, 84], [84, 98], [76, 98], [72, 92]], 'edge_thin': {'width': 3, 'keep': 0.33}},
    {'id': 'scatter:great_trees', 'kinds': {'6tree01': 1, '6tree05': 1}, 'count': 16, 'spacing': 2.5,
     'polygon': [[53, 70], [60, 70], [60, 88], [53, 88]], 'notes': 'The great trees of the second letter, standing apart.'},
    {'id': 'scatter:slope_pines_w', 'kinds': {'6tree19': 2, '6tree03': 2, '6tree04': 1}, 'count': 46, 'spacing': 1.3,
     'steep': True, 'polygon': [[30, 58], [44, 58], [42, 68], [38, 76], [28, 86], [24, 80]]},
    {'id': 'scatter:slope_pines_e', 'kinds': {'6tree19': 2, '6tree03': 2, '6tree04': 1}, 'count': 50, 'spacing': 1.3,
     'steep': True, 'polygon': [[86, 62], [96, 62], [96, 96], [86, 96]]},
    {'id': 'scatter:shelf_pines', 'kinds': {'6tree19': 2, '6tree03': 1}, 'count': 22, 'spacing': 1.3,
     'polygon': [[31, 40], [44, 40], [44, 44], [35, 44], [35, 53], [44, 55], [31, 56]]},
    {'id': 'scatter:pass_pines', 'kinds': {'6tree19': 1, '6tree04': 1}, 'count': 26, 'spacing': 1.5, 'steep': True,
     'polygon': [[52, 32], [58, 31], [57, 46], [50, 46]]},
    {'id': 'scatter:pass_pines_e', 'kinds': {'6tree19': 1, '6tree04': 1}, 'count': 26, 'spacing': 1.5, 'steep': True,
     'polygon': [[72, 31], [80, 32], [82, 44], [73, 46]]},
    {'id': 'scatter:crag_pines_w', 'kinds': {'6tree29': 2, '6tree30': 2, '6tree19': 1}, 'count': 30, 'spacing': 1.6,
     'steep': True, 'polygon': [[24, 24], [54, 24], [54, 29], [44, 32], [28, 34], [24, 30]]},
    {'id': 'scatter:crag_pines_e', 'kinds': {'6tree29': 2, '6tree30': 2, '6tree19': 1}, 'count': 30, 'spacing': 1.6,
     'steep': True, 'polygon': [[74, 24], [104, 24], [104, 32], [96, 34], [80, 31], [74, 28]]},
    {'id': 'scatter:marsh_trees', 'kinds': {'swptree1': 2, 'swptree2': 2, 'swptree3': 1, 'swptree4': 1}, 'count': 14, 'spacing': 1.5,
     'polygon': [[33, 43], [43, 43], [43, 54], [33, 54]]},
    {'id': 'scatter:dead_foothills', 'kinds': {'6tree28': 3, 'stump5a': 1}, 'count': 22, 'spacing': 1.5,
     'polygon': [[76, 75], [93, 75], [93, 92], [81, 95], [76, 89]]},
    {'id': 'scatter:ridge_stones', 'decoration': 'rock12', 'count': 18, 'spacing': 1.0, 'steep': True,
     'polygon': [[78, 38], [96, 38], [96, 62], [86, 64], [78, 58]]},
    {'id': 'scatter:pass_rocks', 'decoration': '6rock01', 'count': 34, 'spacing': 0.8, 'steep': True,
     'polygon': [[57, 31], [73, 31], [74, 46], [56, 46]]},
    {'id': 'scatter:rock_field', 'decoration': '6rock01', 'count': 40, 'spacing': 0.7, 'steep': True,
     'polygon': [[26, 88], [37, 88], [37, 101], [26, 101]]},
    {'id': 'scatter:ravine_rocks', 'decoration': '6rock01', 'count': 12, 'spacing': 0.6,
     'polygon': [[80, 61], [84, 61], [84, 73], [80, 73]]},
    {'id': 'scatter:ridge_rocks', 'decoration': '6rock01', 'count': 30, 'spacing': 0.8, 'steep': True,
     'polygon': [[78, 40], [92, 40], [92, 60], [78, 60]]},
    {'id': 'scatter:scarp_rocks', 'decoration': '6rock01', 'count': 20, 'spacing': 0.7, 'steep': True,
     'polygon': [[44, 58], [78, 58], [78, 66], [44, 66]]},
    {'id': 'scatter:meadow', 'kinds': {'6Flower02': 1, '6Flower07': 1}, 'count': 60, 'spacing': 0.8, 'clusters': 9,
     'cluster_radius': 2, 'polygon': VALLEY_POLY},
    {'id': 'scatter:shelf_flowers', 'kinds': {'6Flower02': 1, '6Flower07': 1}, 'count': 14, 'spacing': 0.8,
     'polygon': [[35, 41], [44, 41], [44, 44], [35, 44]]},
    {'id': 'scatter:cave_mushrooms', 'kinds': {'mushrm01': 1, 'mushrm02': 1, 'mushrm03': 1}, 'count': 10, 'spacing': 0.6,
     'circle': {'at': [85, 83], 'r': 3}},
    {'id': 'scatter:stumps', 'decoration': 'stump5a', 'count': 12, 'spacing': 1.0,
     'polygon': [[56, 62], [72, 62], [72, 67], [56, 67]], 'notes': 'Trees felled for the camp, below the plateau.'},
]

ST = []
def deco(i, at, name, **kw):
    d = {'id': 'thing:' + i, 'kind': 'decoration', 'at': list(at), 'decoration': name}; d.update(kw); ST.append(d); return d
def tent(i, at, size, title, house, turn=0, **kw):
    d = {'id': 'thing:' + i, 'kind': 'tent', 'at': list(at), 'size': list(size), 'turn': turn, 'height': kw.pop('height', 320),
         'wall_height': kw.pop('wall_height', 160), 'lean': 24, 'open': False,
         'textures': {'canvas': kw.pop('canvas', 'tentwal1'), 'inner': 'tentwal1', 'pole': 'CedVWal1',
                      'door': kw.pop('door', 'tentdor1')},
         'title': title, 'house': house, **({'hint': title} if house in (HOUSE['healer'], HOUSE['drill'], HOUSE['supply'], HOUSE['tent']) else {'hint': 'Tent', 'hint_shared': True})}
    d.update(kw); ST.append(d); return d

# ---- the gate
ST.append({'id': 'thing:gate', 'kind': 'trilithon', 'at': [64, 21], 'stone': [288, 224, 960], 'gap': 704,
           'lintel': [224, 128], 'title': T('gate', 'The Gate'),
           'effects': [{'text': T('s_wall', 'A wall that no one can see bars the way.')}],
           'notes': 'The gate of the first letter, as the manual draws it: two uprights under a lintel in the defile.'})
ST.append({'id': 'thing:gate_wall', 'kind': 'barrier', 'line': [[62, 21.5], [66, 21.5]], 'height': 1600,
           'notes': 'The invisible barrier of the first letter.'})
ST.append({'id': 'thing:pillar_box', 'kind': 'obelisk', 'at': [65.5, 25.4], 'height': 448, 'width': 112, 'taper': 0.8,
           'title': T('pillar_box', "The Messenger's Pillar"),
           'effects': [{'text': T('s_box', 'A box of letters is fastened to the pillar. None has been taken.')}]})
deco('glimmer', [64, 28.2], 'rock65', title=T('glimmer', 'A faint glimmer'),
     question={'ask': T('s_glimmer', 'The air glimmers faintly here. Return to the present?'), 'answers': ['Yes']},
     effects=[{'teleport': {'to': SEER_DOOR, 'direction': 0, 'map': 'outd3.odm'}}],
     notes='The way back: the rune stone marks where the air glimmers.')
deco('gate_fire', [62.6, 26.2], 'cmpfyr00', notes="The messenger's fire.")
deco('gate_keg', [62.2, 25.4], 'smlbarel')

# ---- the wreck on the pass road
ST.append({'id': 'thing:wreck_crate_1', 'kind': 'crate', 'at': [70.3, 36.2], 'title': T('crate_broken', 'Broken crate'),
           'chest': {'level': 1, 'random_items': 2}})
ST.append({'id': 'thing:wreck_crate_2', 'kind': 'crate', 'at': [71.6, 37.9], 'title': TXT['crate_broken'],
           'chest': {'level': 1, 'random_items': 1}})
deco('wreck_barrel', [70.9, 37.1], 'bigbarel')
deco('wreck_bones', [72, 36.6], 'dec19', title=T('pack_horse', 'The bones of a pack horse'))

# ---- the camp (0.2.0): compact and in levels. The road comes down onto the lord's court; steps lead down to the
# commons round the cookfire and the well; the store yard stands on a rise to the west, the forge and the drill ring
# to the east; the healer's tent and a row of tents look south over the scarp. Wagons, tents and the well are the
# shipped models of Might and Magic 6 (Free Haven's caravan camp on outd2, New Sorpigal's well on oute3).
def model(i, src, names, at, ground, bottom, sink=6, **kw):
    d = {'id': 'thing:' + i, 'kind': 'model', 'from': {'map': src, 'models': names}, 'at': list(at),
         'raise': ground - bottom - sink}
    d.update(kw); ST.append(d); return d

# the lord's court
tent('lords_tent', [64, 48.7], [768, 960], T('h_tent', "Lord's Tent"), HOUSE['tent'], height=448, wall_height=224,
     canvas='tentwal3', door='tentdor7', door_width=192)
deco('banner', [62.3, 50.4], 'fla1__01', title=T('banner', "King Ragnar's banner"))
deco('banner_2', [65.7, 50.4], 'fla1__01', title=TXT['banner'])
deco('court_brazier_1', [61.2, 48.2], 'brazir2f')
deco('court_brazier_2', [66.8, 48.2], 'brazir2f')
deco('court_chest', [66.2, 47.6], '7dec21', title=T('lord_cask', "The lord's wine: one cask, and it is nearly empty."))
FENCE_TEX = {'post': 'CedVWal1', 'rail': 'CedHWal1'}
for i, line in enumerate([[[59.9, 47.1], [63.2, 47.1]], [[64.8, 47.1], [68.1, 47.1]]], 1):
    ST.append({'id': 'thing:palisade_%d' % i, 'kind': 'fence', 'line': line, 'post': 24, 'rails': 2,
               'every': 256, 'textures': FENCE_TEX, 'title': T('palisade', 'Palisade'),
               'notes': 'The first stretch of the palisade, across the court where the road comes in.'})
deco('stake_heap', [59.6, 47.9], '7dec12', title=T('stake_heap', 'Logs for the rest of the palisade'))

# the commons
deco('cookfire', [65.8, 56.4], 'ckfyr00', title=T('cookfire', 'Cookfire'),
     effects=[{'text': T('s_cookfire', 'Bark soup again. The pot is nearly empty.')}],
     condition={'not': {'qbit': Q['q2done']}},
     else_effects=[{'text': T('s_cookfire2', 'The pot is full, and it smells of fresh bread.')}])
deco('cook_cauldron', [66.3, 56.8], 'cauld00')
deco('cook_bowl', [65.2, 57.1], 'foodbowl')
deco('cook_bucket', [66.4, 55.7], 'Bucket')
for i, (x, y) in enumerate([(65.0, 55.7), (67.0, 56.4), (65.3, 57.8), (66.8, 57.7)], 1):
    deco('seat_%d' % i, [x, y], 'stump5a', title=T('seat', 'A log to sit on'))
model('well', 'oute3.odm', ['WellS'], [62.2, 55.2], CAMP, 160, title=T('well', 'The well'),
      effects=[{'text': T('s_well', 'The first thing the camp dug. The water is cold and tastes of iron.')}])
deco('well_bucket', [62.7, 54.8], 'Bucket')
for i, (x, y, turn) in enumerate([(60.2, 54.3, -90), (60.2, 57.0, -90), (68.0, 54.3, 90), (62.2, 59.8, 180),
                                  (65.8, 59.8, 180), (68.0, 57.0, 90)], 1):
    tent('retainer_tent_%d' % i, [x, y], [384, 448], T('h_r%d' % i, 'Tent'), HOUSE['r%d' % i], turn=turn)
# tents of the knights' men, nobody's house
model('men_tent_1', 'outd2.odm', ['Tent1S'], [57.6, 59.6], CAMP, 156)
model('men_tent_2', 'outd2.odm', ['Tent3S'], [74.0, 48.2], CAMP, 160)
model('men_tent_3', 'outb3.odm', ['Tent2N'], [58.3, 57.6], CAMP, 224)
deco('wash_tub', [61.4, 58.6], 'Bucket')
deco('commons_trash', [59.4, 59.0], 'trasheap')

# the store yard
tent('supply_tent', [54.4, 51.6], [640, 768], T('h_supply', 'Supply Tent'), HOUSE['supply'], turn=-90, canvas='tentwal2',
     door='tentdor2')
model('supply_wagon', 'outd2.odm', ['Wag_TopN', 'Wag_WheelsN', 'Wag_WheelsN_1'], [55, 54.8], YARD, 160, sink=24,
      title=T('wagon', 'Supply wagon'),
      effects=[{'text': T('s_wagon', 'The last wagon of the train that came through the gate. One wheel is lashed with rope.')}])
for i, (x, y) in enumerate([(56.6, 50.6), (57.1, 51.1), (56.3, 51.4)], 1):
    ST.append({'id': 'thing:supply_crate_%d' % i, 'kind': 'crate', 'at': [x, y], 'title': T('crate', 'Crate'),
               'chest': {'level': 1, 'random_items': 1}})
for i, (x, y, n) in enumerate([(56.8, 52.4, 'floursac'), (57.1, 52.8, 'floursac'), (56.6, 53.0, 'bag_A'),
                               (53.2, 50.4, 'bigbarel'), (53.7, 50.3, 'bigbarel'), (53.4, 50.9, 'smlbarel'),
                               (56.9, 55.6, '7dec21'), (53.2, 55.7, 'haybale2'), (57.1, 54.0, 'bag01')], 1):
    deco('yard_prop_%d' % i, [x, y], n)

# the healer's tent, under the yard
tent('healers_tent', [55.8, 58.3], [512, 640], T('h_healer', "Healer's Tent"), HOUSE['healer'], turn=-90)
deco('healer_bowl', [57, 58.9], 'foodbowl')
deco('healer_fire', [57.2, 57.9], 'cmpfyr00')

# the forge and the drill
ST.append({'id': 'thing:forge', 'kind': 'building', 'at': [71.6, 49.6], 'size': [1.5, 1.25], 'facing': 's',
           'textures': {'roof': 'straw', 'wall': 'CedVWal1', 'trim': 'CedVWal1', 'post_left': 'CedVWal1',
                        'post_right': 'CedVWal1', 'window': 'CedVWal1'},
           'parts': [{'id': 'shed', 'at': [64, 64], 'size': [640, 512], 'wall_height': 224, 'roof': 'lean_to',
                      'roof_height': 128}],
           'title': T('h_smith', "The Smith's Forge"), 'house': HOUSE['smith'],
           'notes': 'A plank shed: the smith who came with the exiles (the blacksmith of the third letter comes later).'})
deco('forge_fire', [72.3, 51.3], 'brazir2f')
deco('forge_wood', [71.2, 51.8], '7dec16')
deco('forge_barrel', [71.3, 49.4], 'bigbarel')
model('timber_cart', 'outd2.odm', ['Wag_TopE', 'Wag_WheelsE', 'Wag_WheelsE_1'], [63.0, 73.0], 416, 160, sink=6,
      title=T('cart', 'Timber cart'), effects=[{'text': T('s_cart', 'Logs from the valley, for the palisade.')}])
tent('drill_tent', [73.6, 52.0], [512, 640], T('h_drill', 'Drill Ground'), HOUSE['drill'], turn=90, canvas='tentwal2',
     door='tentdor2')
ST.append({'id': 'thing:drill_yard', 'kind': 'fence', 'line': [[71.6, 55], [74.6, 55], [74.6, 58.2], [70.9, 58.2]],
           'post': 16, 'rails': 1, 'every': 320, 'textures': FENCE_TEX})
deco('drill_hay_1', [74.1, 57.7], 'haybale2', title=T('target', 'A straw target, full of holes'))
deco('drill_rack', [71.2, 55.4], '7dec32')
deco('grave', [53.6, 58.8], 'rock68', hidden=True, title=T('grave', 'A fresh grave'),
     effects=[{'text': T('s_grave', 'A copper clasp lies on the stone. Varn is a long way off.')}])
deco('overlook', [60, 60.4], '6rock01', title=T('overlook', 'The edge of the plateau'),
     effects=[{'text': T('s_overlook', 'Below, the valley and its stream; beyond the downs, the sea. Smoke rises from nowhere else.')}])

# ---- the lookout
ST.append({'id': 'thing:lookout', 'kind': 'platform', 'at': [79, 45], 'size': [384, 384], 'height': 48,
           'textures': {'top': 'RblBW', 'wall': 'RblBW'}, 'title': T('lookout', 'The Homeward Lookout'),
           'effects': [{'text': T('s_lookout', 'From here the exiles watch the gate. It has not opened.')}]})
deco('lookout_beacon', [79.6, 44.4], 'dec60')

# ---- waters
# (waterfall upper_fall removed: the Studio waterfall drew stretched faces and open boxes in game)
# (waterfall lower_fall removed: the Studio waterfall drew stretched faces and open boxes in game)
ST.append({'id': 'thing:fall_chest', 'kind': 'chest', 'at': [53.6, 51.0], 'title': 'Chest',
           'chest': {'level': 2, 'random_items': 3}, 'notes': 'By the pool, below the tarn shelf.'})
ST.append({'id': 'thing:footbridge', 'kind': 'bridge', 'line': [[53, 80], [49, 80]], 'width': 256, 'rise': 64, 'kerb': 48,
           'piers': 0, 'textures': {'deck': 'CedHWal1', 'side': 'CedVWal1'}})
def drink(i, at, title, var, stat_text, effect, store):
    deco(i, at, '6rock01', title=title, condition={'map_var': var},
         else_effects=[{'text': T('s_refreshing', 'Refreshing!')}],
         effects=[{'subtract': {'var': {'map_var': var}, 'value': 1}}, effect, {'text': stat_text}])
drink('drink_pool', [50.4, 51], T('drink_pool', 'Drink from the Pool'), 'pool_store',
      T('s_hp', '+5 Hit points restored.'), {'add': {'var': 'CurrentHealth', 'value': 5}}, 30)
drink('drink_tarn', [39.5, 43.6], T('drink_tarn', 'Drink from the Tarn'), 'tarn_store',
      T('s_sp', '+5 Spell points restored.'), {'add': {'var': 'CurrentSpellPoints', 'value': 5}}, 30)
deco('spring', [41.5, 85], '6rock01', title=T('spring', 'Drink from the Spring'),
     condition={'not': {'stat': {'name': 'MightBonus', 'at_least': 10}}},
     else_effects=[{'text': TXT['s_refreshing']}],
     effects=[{'set': {'var': 'MightBonus', 'value': 10}}, {'text': T('s_might', '+10 Might temporary.')}],
     notes="New Sorpigal's north-east fountain, as a spring.")

# ---- lost retainers
def lost(n, at):
    deco('lost_%d' % n, at, 'dec24x', title=T('ashes', 'Ashes'),
         effects=[{'text': T('s_lost_idle', 'The ashes of a small fire.')}])
lost(1, [37.2, 42.8])
lost(2, [34.4, 54.2])
lost(3, [82, 62.6])

# ---- boundary points
def boundary(n, at, flag_at):
    ST.append({'id': 'thing:pillar_%d' % n, 'kind': 'obelisk', 'at': list(at), 'height': 512, 'width': 128, 'hidden': True,
               'title': T('pillar', 'Boundary Pillar'),
               'effects': [{'text': T('s_pillar_read', "In the name of Ragnar, King of Varn. Claimed by his loyal cousin.")}]})
    deco('flag_%d' % n, flag_at, 'fla3__01', hidden=True)
    deco('cairn_%d' % n, [at[0] + 0.5, at[1] + 0.4], '6rock01', title=T('cairn', 'A good place for a boundary pillar'),
         condition={'all': [{'qbit': Q['q3']}, {'not': {'qbit': Q['pillar%d' % n]}}]},
         else_effects=[{'text': T('s_cairn', 'The ground is firm here, and the whole valley can be seen.')}],
         effects=[{'qbit': Q['pillar%d' % n]}, {'show': ['thing:pillar_%d' % n, 'thing:flag_%d' % n]},
                  {'text': T('s_pillar', 'The pillar is up, and the banner opens in the wind.')}])
boundary(1, [30.5, 36], [31.2, 35.6])     # the west crag
boundary(2, [88, 45.5], [88.6, 45])       # the east ridge
boundary(3, [70, 97], [70.6, 96.6])       # the lone oak hill
deco('lone_oak', [69.4, 97.4], '6tree05', title=T('lone_oak', 'The lone oak'))
ST.append({'id': 'thing:crag_chest', 'kind': 'chest', 'at': [29.8, 36.6], 'title': 'Chest', 'chest': {'level': 2, 'random_items': 2}})

# ---- the valley: the peasant, the first hut, the settlers to come
ST.append({'id': 'thing:peasant_hut', 'kind': 'building', 'at': [57, 77.4], 'size': [1.5, 1.5], 'facing': 'e',
           'textures': {'roof': 'straw'}, 'parts': [{'id': 'hut', 'at': [128, 128], 'size': [512, 512],
                                                      'wall_height': 192, 'roof': 'hip', 'roof_height': 256, 'eaves': 48}],
           'windows': 'none', 'title': T('h_hut', "Peasant's Hut"), 'house': HOUSE['hut']})
ST.append({'id': 'thing:site_fence', 'kind': 'fence', 'line': [[67, 79], [70.5, 79], [70.5, 82.5], [67, 82.5]], 'closed': False,
           'post': 16, 'rails': 1, 'every': 384, 'textures': FENCE_TEX, 'title': T('site', 'The building site')})
deco('stake_pile', [68.7, 80.7], '7dec16', title=T('stakes', 'A pile of stakes'),
     condition={'all': [{'qbit': Q['q5']}, {'qbit': Q['spiders']}, {'not': {'map_var': 'stake_taken'}}]},
     else_effects=[{'text': T('s_stakes', 'Sharpened stakes, wrapped in spider silk.')}],
     effects=[{'set': {'var': {'map_var': 'stake_taken'}, 'value': 1}}, {'give_item': ITEM['stake']},
              {'text': T('s_stake_take', 'You pull the first stake free.')}])
for i, (x, y, f) in enumerate([(66.2, 78.6, 's'), (69.4, 77.6, 's'), (71.4, 80.2, 'w'), (66.4, 83.4, 'n')], 1):
    ST.append({'id': 'thing:settler_hut_%d' % i, 'kind': 'building', 'at': [x, y], 'size': [1.25, 1.25], 'facing': f,
               'textures': {'roof': 'straw'}, 'hidden': True, 'windows': 'none', 'door': 'none',
               'parts': [{'id': 'hut', 'at': [64, 64], 'size': [512, 512], 'wall_height': 192, 'roof': 'hip',
                          'roof_height': 256, 'eaves': 48}],
               'title': T('settler_hut', 'Straw hut'), 'notes': 'Built once the first hut stands: "If you build it, they will come."'})
for i, (x, y) in enumerate([(58.3, 79.6), (59.2, 79.9), (58.7, 80.9), (60.1, 80.6)], 1):
    deco('apple_%d' % i, [x, y], 'tree06a', title=T('tree', 'Tree'), condition={'not': {'map_var': 'apple_%d' % i}},
         else_effects=[{'text': TXT['tree']}],
         effects=[{'set': {'var': {'map_var': 'apple_%d' % i}, 'value': 1}}, {'add': {'var': 'Food', 'value': 1}},
                  {'text': T('s_apple', 'You pick an apple.')}, {'hide': ['thing:apple_%d' % i]}, {'show': ['thing:bare_%d' % i]}])
    deco('bare_%d' % i, [x, y], '6tree06', title=T('tree', 'Tree'), hidden=True, effects=[{'text': TXT['tree']}])

# ---- the rock field and the cave
ST.append({'id': 'thing:rocks_chest', 'kind': 'chest', 'at': [29.6, 96.4], 'title': 'Chest',
           'chest': {'level': 3, 'random_items': 3, 'trapped': True}})
deco('rocks_bones', [31.2, 93.2], 'dec19')
deco('rocks_skeleton', [32.6, 95.4], 'Corpse16', title=T('skeleton', 'A skeleton in strange armor'))
ST.append({'id': 'thing:cave', 'kind': 'cave_mouth', 'at': [89, 84.5], 'size': [512, 1024], 'turn': 90, 'floor': 640,
           'textures': {'shell': 'gset07'}, 'mouth': {'width': 352, 'height': 320, 'depth': 256},
           'title': T('m_cave', 'Foothill Cave'), 'hint': T('cave_hint', 'A cave in the hillside'),
           'into': {'map': 'foothillcave.blv', 'at': [192, 0, 1], 'facing': 0}})
deco('cave_sack_1', [85.6, 83.2], 'floursac', title=T('torn_sack', 'A torn grain sack'))
deco('cave_bones', [86.2, 85.1], 'dec19')
S['structures'] = ST

# ---- people
A = []
def actor(i, monster, at, **kw):
    a = {'id': 'actor:' + i, 'monster': monster, 'at': list(at)}; a.update(kw); A.append(a)
actor('guards_north', '553', [64, 46.3], count=2, spread=0.8, group=G['guards'], hostile=False)
actor('guards_south', '553', [64, 60.6], count=2, spread=0.8, group=G['guards'], hostile=False)
actor('guard_yard', '553', [55.8, 50.6], group=G['guards'], hostile=False)
actor('guard_court', '553', [61.6, 49.6], group=G['guards'], hostile=False)
actor('knights', '586', [72.8, 56.6], count=3, spread=1.0, group=G['guards'], hostile=False, notes='At drill.')
actor('night_watch', '553', [63.0, 53.4], count=3, spread=1.2, group=G['watch'], hostile=False, hidden=True, notes='Appears at night.')
actor('raiders_a', '550', [64, 66.0], count=3, spread=1.4, group=G['raid'], hostile=True, hidden=True)
actor('raiders_b', '551', [64.6, 67.6], count=1, spread=0.5, group=G['raid'], hostile=True, hidden=True)
actor('folk_fire', '595', [66, 58.2], count=3, spread=1.1, group=G['folk'])
actor('folk_well', '607', [62.8, 54.2], count=2, spread=0.8, group=G['folk'])
actor('folk_yard', '608', [55.6, 53.2], count=2, spread=0.8, group=G['folk'])
actor('folk_forge', '598', [72.8, 51.0], count=1, spread=0, group=G['folk'])
actor('folk_tents', '607', [66.4, 57.8], count=2, spread=0.8, group=G['folk'])
actor('kilburn', '586', [65.4, 50.9], spread=0, group=G['guards'], npc=NPCN['kilburn'], hostile=False)
actor('messenger', '607', [64.8, 25.9], spread=0, group=G['folk'], npc=NPCN['messenger'])
actor('wounded_knight', '586', [57.4, 58.6], spread=0, group=G['guards'], npc=NPCN['knight'], hostile=False)
actor('wife', '595', [60.6, 57.6], spread=0, group=G['folk'], npc=NPCN['wife'])
actor('huntsman', '608', [67.4, 59], spread=0, group=G['folk'], npc=NPCN['hunter'])
actor('tolly', '601', [92.4, 73.4], spread=0, group=G['folk'], npc=7134, hostile=False)
actor('peasant', '609', [58.6, 78.2], spread=0, group=G['folk'], npc=NPCN['peasant'])
actor('lost_1', '607', [37.6, 43.2], spread=0, group=G['lost1'], npc=NPCN['lost1'], hostile=False)
actor('lost_2', '608', [34.8, 54.6], spread=0, group=G['lost2'], npc=NPCN['lost2'], hostile=False)
actor('lost_3', '607', [82.3, 63], spread=0, group=G['lost3'], npc=NPCN['lost3'], hostile=False)
actor('site_spiders', '634', [69.2, 81.2], count=5, spread=1.4, group=G['spiders'], hostile=True, hidden=True)
actor('king_cobra', '493', [31, 94.4], spread=0, group=G['snake'], hostile=True, carries=ITEM['fang'],
      notes='The great snake of the bounty; its fang is the proof.')
actor('settlers', '595', [68.8, 84.2], count=4, spread=2.5, group=G['settlers'], hidden=True)
actor('settlers_m', '607', [67, 79.5], count=3, spread=2, group=G['settlers'], hidden=True)
S['actors'] = A

S['sounds'] = [
    {'id': 'sound:cookfire', 'at': [65.8, 56.4], 'sound': 'torch loop', 'radius': 1600, 'inner_radius': 400, 'volume': 0.5},
    {'id': 'sound:forge', 'at': [72.3, 51.3], 'sound': 'torch loop2', 'radius': 1400, 'inner_radius': 300, 'volume': 0.45},
    {'id': 'sound:drill', 'at': [72.8, 56.6], 'sound': 'sword fight loop01', 'radius': 2400, 'inner_radius': 600,
     'volume': 0.35, 'day_only': True},
    {'id': 'sound:camp_dog', 'at': [58, 55], 'sound': 'dog', 'radius': 3000, 'inner_radius': 800, 'volume': 0.4,
     'loop': False, 'wait': [25, 70]},
    {'id': 'sound:yard_horse', 'at': [55, 54.8], 'sound': 'horse', 'radius': 2200, 'inner_radius': 500, 'volume': 0.4,
     'loop': False, 'wait': [30, 90]},
    {'id': 'sound:gate_wind', 'at': [64, 23], 'sound': 'whistling wind', 'radius': 5000, 'inner_radius': 1600, 'volume': 0.5},
    {'id': 'sound:tarn', 'at': [39, 48], 'sound': 'water lapping loop', 'radius': 3000, 'inner_radius': 1000, 'volume': 0.6},
    {'id': 'sound:pool', 'at': [50, 51], 'sound': 'water lapping loop', 'radius': 1800, 'inner_radius': 500, 'volume': 0.4},
    {'id': 'sound:stream_1', 'at': [49, 66], 'sound': 'rushing water loop', 'radius': 2400, 'inner_radius': 700, 'volume': 0.5},
    {'id': 'sound:stream_2', 'at': [51, 80], 'sound': 'rushing water loop', 'radius': 2400, 'inner_radius': 700, 'volume': 0.5},
    {'id': 'sound:birds_valley', 'at': [60, 92], 'sound': 'bird03', 'radius': 6000, 'inner_radius': 2000, 'volume': 0.45,
     'loop': False, 'wait': [6, 20], 'day_only': True},
    {'id': 'sound:birds_downs', 'at': [42, 80], 'sound': 'bird07', 'radius': 5000, 'inner_radius': 1500, 'volume': 0.45,
     'loop': False, 'wait': [8, 25], 'day_only': True},
    {'id': 'sound:crows_rocks', 'at': [31, 94], 'sound': 'Crowcaw', 'radius': 4000, 'inner_radius': 1200, 'volume': 0.5,
     'loop': False, 'wait': [15, 45]},
    {'id': 'sound:owl_wood', 'at': [80, 92], 'sound': 'owl01', 'radius': 5000, 'inner_radius': 1500, 'volume': 0.45,
     'loop': False, 'wait': [15, 40], 'night_only': True},
    {'id': 'sound:ridge_wind', 'at': [87, 48], 'sound': 'whistling wind', 'radius': 4000, 'inner_radius': 1200, 'volume': 0.35},
]

def sm(text):
    return 'evt.SimpleMessage("%s")' % text.replace('"', '\\"')
S['events'] = [
    {'id': 'evt:arrival', 'trigger': 'timer', 'every': 1, 'condition': {'not': {'qbit': Q['intro']}},
     'effects': [{'qbit': Q['intro']}, {'lua': sm(T('s_arrival',
        'You stand below a mountain pass. The sun has a strange yellow hue, and a stone that rolls from the cliff falls '
        'slower than it should. Behind you, in the narrow way, something no one can see bars the road. '
        'The smoke of campfires rises from below. By a small fire at the foot of the gate, a young man in a blue '
        'tabard waves to you.'))}, {'qbit': Q0_SENT}],
     'notes': 'The opening, in place of an intro film: shown once, on the first arrival. Every detail is from the first letter.'},
    {'id': 'evt:night_on', 'trigger': 'daily', 'hour': 20, 'effects': [{'show_actors': G['watch']}, {'show': ['thing:watch_fire_1', 'thing:watch_fire_2']}],
     'notes': 'The night watch comes out with torches at eight in the evening.'},
    {'id': 'evt:night_off', 'trigger': 'daily', 'hour': 6, 'effects': [{'hide_actors': G['watch']}, {'hide': ['thing:watch_fire_1', 'thing:watch_fire_2']}]},
    {'id': 'evt:raid_start', 'trigger': 'daily', 'hour': 22,
     'condition': {'all': [{'qbit': Q['q2done']}, {'not': {'map_var': 'raid_on'}}, {'not': {'map_var': 'raid_done'}}]},
     'effects': [{'set': {'var': {'map_var': 'raid_on'}, 'value': 1}}, {'show_actors': G['raid']},
                 {'text': T('s_raid', 'A horn sounds from the south gate. Raiders from the downs are coming up the street!')}]},
    {'id': 'evt:raid_over', 'trigger': 'timer', 'every': 2,
     'condition': {'all': [{'map_var': 'raid_on'}, {'not': {'map_var': 'raid_done'}}, {'kills': {'group': G['raid']}}]},
     'effects': [{'set': {'var': {'map_var': 'raid_done'}, 'value': 1}}, {'add': {'var': 'Gold', 'value': 150}},
                 {'text': T('s_raid_done', 'The raiders are down. The camp cheers, and the quartermaster presses a purse into your hand. +150 gold.')}]},
    {'id': 'evt:stores_daily', 'trigger': 'daily', 'hour': 0,
     'effects': [{'set': {'var': {'map_var': 'pool_store'}, 'value': 30}}, {'set': {'var': {'map_var': 'tarn_store'}, 'value': 30}},
                 {'set': {'var': {'map_var': 'tavern_eaten'}, 'value': 0}}, {'set': {'var': {'map_var': 'shrine_prayed'}, 'value': 0}}],
     'notes': "As New Sorpigal's fountains: each store back to 30 at midnight."},
    {'id': 'evt:found_1', 'trigger': 'load', 'condition': {'qbit': Q['lost1']}, 'effects': [{'hide_actors': G['lost1']}]},
    {'id': 'evt:found_2', 'trigger': 'load', 'condition': {'qbit': Q['lost2']}, 'effects': [{'hide_actors': G['lost2']}]},
    {'id': 'evt:found_3', 'trigger': 'load', 'condition': {'any': [{'qbit': Q['lost3']}, {'qbit': Q['lost3dead']}]},
     'effects': [{'hide_actors': G['lost3']}]},
    {'id': 'evt:found_1t', 'trigger': 'timer', 'every': 2, 'condition': {'qbit': Q['lost1']}, 'effects': [{'hide_actors': G['lost1']}]},
    {'id': 'evt:found_2t', 'trigger': 'timer', 'every': 2, 'condition': {'qbit': Q['lost2']}, 'effects': [{'hide_actors': G['lost2']}]},
    {'id': 'evt:found_3t', 'trigger': 'timer', 'every': 2, 'condition': {'qbit': Q['lost3']}, 'effects': [{'hide_actors': G['lost3']}]},
    {'id': 'evt:late_3', 'trigger': 'timer', 'every': 2,
     'condition': {'all': [{'qbit': Q['q2done']}, {'not': {'qbit': Q['lost3']}}, {'not': {'qbit': Q['lost3dead']}}]},
     'effects': [{'qbit': Q['lost3dead']}, {'hide_actors': G['lost3']}, {'show': 'thing:grave'}],
     'notes': 'Too late for the wounded man: once the grain quest is done he is gone and a grave stands in the camp.'},
    {'id': 'evt:grave', 'trigger': 'load', 'condition': {'qbit': Q['lost3dead']}, 'effects': [{'show': 'thing:grave'}],
     'notes': 'If the wounded man was found too late, a grave stands in the camp.'},
    {'id': 'evt:site_spiders', 'trigger': 'load', 'condition': {'all': [{'qbit': Q['q5']}, {'not': {'qbit': Q['spiders']}}]},
     'effects': [{'show_actors': G['spiders']}], 'notes': 'The spiders of the building site come with quest 5.'},
    {'id': 'evt:site_spiders_now', 'trigger': 'timer', 'every': 2,
     'condition': {'all': [{'qbit': Q['q5']}, {'not': {'qbit': Q['spiders']}}, {'not': {'map_var': 'site_shown'}}]},
     'effects': [{'set': {'var': {'map_var': 'site_shown'}, 'value': 1}}, {'show_actors': G['spiders']}],
     'notes': 'The spiders also come at once when the quest is taken, not only the next time the map loads.'},
    {'id': 'evt:settlers', 'trigger': 'load', 'condition': {'qbit': Q['q5done']},
     'effects': [{'show': ['thing:settler_hut_%d' % n for n in range(1, 5)]}, {'show_actors': G['settlers']}],
     'notes': 'After the first hut: straw huts and peasants in the valley. "If you build it, they will come."'},
    {'id': 'evt:spiders_dead', 'trigger': 'timer', 'every': 2,
     'condition': {'all': [{'qbit': Q['q5']}, {'not': {'qbit': Q['spiders']}}, {'kills': {'group': G['spiders']}}]},
     'effects': [{'qbit': Q['spiders']}, {'text': T('s_spiders', 'The building site is clear of spiders.')}]},
]
for n in (1, 2, 3):
    S['events'].append({'id': 'evt:pillar_stands_%d' % n, 'trigger': 'load', 'condition': {'qbit': Q['pillar%d' % n]},
                        'effects': [{'show': ['thing:pillar_%d' % n, 'thing:flag_%d' % n]}]})
for i in range(1, 5):
    S['events'].append({'id': 'evt:bare_apple_%d' % i, 'trigger': 'load', 'condition': {'map_var': 'apple_%d' % i},
                        'effects': [{'hide': ['thing:apple_%d' % i]}, {'show': ['thing:bare_%d' % i]}]})
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'extras.py')).read())
import json as _json
_json.dump(TXT, open(os.path.join(os.path.dirname(os.path.abspath(out)) or '.', 'strings.en.json'), 'w'), indent=1)
