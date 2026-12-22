# Exploration layer of Pillar Pass (exec'd at the end of things.py): herbs on the ground as New Sorpigal has them
# (its 38 Poppysnaps, Phirna Roots and Widoweeps Berries and 4 horseshoes), more chests in the out-of-the-way places,
# more encounter markers, and small scenes that reward looking around.
import random as _r

HERB = {'poppy': 1762, 'phirna': 1763, 'widow': 1764}
HORSESHOE = 2083


def _inside(p, poly):
    x, y = p; c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def _seg_d(p, a, b):
    (px, py), (ax, ay), (bx, by) = p, a, b
    dx, dy = bx - ax, by - ay
    t = 0 if dx == dy == 0 else max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return ((px - ax - t * dx) ** 2 + (py - ay - t * dy) ** 2) ** 0.5


def _clear(p, gap=0.8):
    for b in S['water']['bodies']:
        if _inside(p, b['polygon']):
            return False
    for rv in S['water']['rivers']:
        if any(_seg_d(p, a, b) < rv['width_cells'] / 2 + 0.6 for a, b in zip(rv['line'], rv['line'][1:])):
            return False
    for rd in S['roads']:
        if any(_seg_d(p, a, b) < gap for a, b in zip(rd['line'], rd['line'][1:])):
            return False
    for a in S['areas']:
        if a.get('kind') == 'keep_clear' and 'polygon' in a and _inside(p, a['polygon']):
            return False
    for st in S['structures']:
        if 'at' in st and ((st['at'][0] - p[0]) ** 2 + (st['at'][1] - p[1]) ** 2) ** 0.5 < 0.9:
            return False
    return True


S.setdefault('items', [])
_rng = _r.Random(61)


def herbs(name, kind, centre, r, n):
    got = 0; tries = 0
    while got < n and tries < 400:
        tries += 1
        p = [round(centre[0] + _rng.uniform(-r, r), 2), round(centre[1] + _rng.uniform(-r, r), 2)]
        if ((p[0] - centre[0]) ** 2 + (p[1] - centre[1]) ** 2) ** 0.5 > r or not _clear(p):
            continue
        got += 1
        S['items'].append({'id': 'item:%s_%d' % (name, got), 'item': HERB[kind], 'at': p})


# Phirna Root by water, Poppysnaps on open meadow, Widoweeps Berries at the edge of the woods and rocks.
herbs('tarn_root', 'phirna', [39, 48], 5, 5)
herbs('stream_root', 'phirna', [51, 70], 4, 4)
herbs('lake_root', 'phirna', [50, 99.5], 3, 3)
herbs('meadow_poppy', 'poppy', [66, 93], 4, 5)
herbs('downs_poppy', 'poppy', [43, 80], 4, 4)
herbs('rocks_poppy', 'poppy', [33, 90], 3, 3)
herbs('slope_berry', 'widow', [34, 64], 4, 4)
herbs('gate_berry', 'widow', [70, 30], 3, 3)
herbs('ridge_berry', 'widow', [84, 56], 3, 3)
herbs('dell_mix', 'poppy', [78.5, 93], 2.2, 2)
herbs('dell_berry', 'widow', [78.5, 93], 2.2, 2)
# One horseshoe, at the messenger's relay post by the gate, where the riders change horses.
S['items'] += [{'id': 'item:shoe_post', 'item': HORSESHOE, 'at': [66.9, 27.1], 'notes': "At the relay post."}]
for i, (at, name) in enumerate([([67.4, 26.3], 'haybale2'), ([67.9, 26.9], 'haybale2'), ([66.6, 26.1], 'smlbarel'),
                                 ([67.2, 27.7], 'foodbowl')], 1):
    S['structures'].append({'id': 'thing:post_%d' % i, 'kind': 'decoration', 'at': at, 'decoration': name})

# Chests in the places one has to look for, levels as New Sorpigal's crates (1 to 3, the far ones trapped).
for cid, at, lvl, n, trap, note in [
        ('outcrop_chest', [40, 73], 2, 2, False, 'On top of the outcrop over the west downs.'),
        ('dell_chest', [77.6, 92.4], 1, 3, False, 'In the hidden dell.'),
        ('ravine_chest', [82, 62.2], 2, 3, True, 'At the dead end of the ravine.'),
        ('ridge_chest', [88.2, 51], 2, 2, True, 'On the crest of the east ridge.'),
        ('oak_chest', [70.8, 96.2], 1, 2, False, 'Among the roots of the lone oak.')]:
    S['structures'].append({'id': 'thing:' + cid, 'kind': 'chest', 'at': at, 'title': 'Chest',
                            'chest': dict({'level': lvl, 'random_items': n}, **({'trapped': True} if trap else {})),
                            'notes': note})

# More encounter markers, where the new features draw the party (New Sorpigal has 56 markers).
S['areas'] += [
    area('pop:outcrop_cobras', 1, [42, 75], 2),
    area('pop:downs_suckers', 2, [42, 82], 3),
    area('pop:dell_cobras', 1, [80, 96], 2),
    area('pop:southdowns_suckers', 3, [63, 101], 3),
    area('pop:eastdowns_cobras', 1, [83, 89], 2),
    area('pop:slope_suckers', 3, [34, 66], 2),
]

# Small scenes.
S['scatter'] += [
    {'id': 'scatter:downs_boulders', 'kinds': {'rock65': 1, 'rock68': 1}, 'count': 18, 'spacing': 2.0,
     'polygon': [[38, 70], [46, 70], [46, 86], [38, 86]], 'notes': 'Boulders on the west downs, landmarks to climb by.'},
    {'id': 'scatter:east_boulders', 'kinds': {'rock65': 1, 'rock68': 1}, 'count': 12, 'spacing': 2.0,
     'polygon': [[74, 86], [86, 86], [86, 102], [74, 102]]},
    {'id': 'scatter:valley_logs', 'decoration': '7dec16', 'count': 10, 'spacing': 3.0,
     'polygon': [[40, 68], [82, 68], [84, 100], [44, 104], [38, 90]], 'notes': 'Windfall in the long grass.'},
    {'id': 'scatter:dell_flowers', 'kinds': {'6Flower02': 1, '6Flower07': 1}, 'count': 16, 'spacing': 0.6,
     'polygon': [[76, 91], [80, 90], [82, 93], [79, 96], [76, 95]]},
    {'id': 'scatter:dell_mushrooms', 'kinds': {'mushrm01': 1, 'mushrm02': 1, 'mushrm03': 1}, 'count': 7, 'spacing': 0.5,
     'circle': {'at': [77, 94.5], 'r': 1.2}, 'notes': 'A fairy ring at the bottom of the dell.'},
]

# ---- The end of chapter 1: the saddle west of the tarn, the scout's view toward the heart of the island.
Q6, Q6DONE, SCOUTED = 150064, 150065, 150066
(S['roads'] if not os.environ.get('NO_ROADS') else []).append(road('link:saddle_path', [[33.5, 47.5], [31, 47.5], [27, 47.5], [23, 47.5]],
                       beds=[SHELF, 2160, 2240, 2240]))
S['structures'] += [
    {'id': 'thing:saddle_cairn', 'kind': 'decoration', 'at': [22.5, 46.6], 'decoration': 'rock68',
     'title': T('saddle', 'The saddle'), 'condition': {'all': [{'qbit': Q6}, {'not': {'qbit': SCOUTED}}]},
     'effects': [{'qbit': SCOUTED}, {'lua': 'evt.SetMessage("%s")' % T('s_saddle_view',
        "From the saddle the forest falls away to the north-west. Far off, columns of smoke rise from camps that are not "
        "yours, and over them fly banners you have never seen. Beyond them, on a hill in the middle of the island, stands a "
        "walled town. Something huge circles above it, too large for any bird.")}],
     'else_effects': [{'text': T('s_saddle_idle', 'The forest falls away to the north-west, toward the heart of the island.')}],
     'notes': "Chapter 1's last step: the first sight of the rival lords and of Gateway with its dragon guardian."},
]
S['scatter'] += [
    {'id': 'scatter:saddle_forest', 'kinds': {'6tree19': 2, '6tree03': 2, '6tree01': 1}, 'count': 40, 'spacing': 1.2,
     'polygon': [[20, 38], [31, 38], [31, 44], [26, 45], [20, 45]], 'notes': 'The forest on the way to the island\'s heart.'},
    {'id': 'scatter:saddle_forest_s', 'kinds': {'6tree19': 2, '6tree03': 2, '6tree01': 1}, 'count': 30, 'spacing': 1.2,
     'polygon': [[20, 50], [30, 50], [30, 56], [20, 56]]},
]

# ---- The camp's people and the time rifts (texts in /home/claude/exiles_build/stories_text.py).
import sys as _sys
_sys.path.insert(0, '/home/claude/exiles_build')
from stories_text import T as _ST
_E = lambda k: _ST[k][0]
_lq = lambda s: s.replace('\\', '\\\\').replace('"', '\\"')

# Game trails for the huntsman (QBit 150085 taken; 150086-150088 found).
for i, (at, key) in enumerate([([79.5, 91.4], 's_track1'), ([41.2, 74.6], 's_track2'), ([88.4, 53.6], 's_track3')], 1):
    S['structures'].append({'id': 'thing:tracks_%d' % i, 'kind': 'decoration', 'at': at, 'decoration': 'stump5a',
                            'title': _E('ti_tracks'),
                            'condition': {'all': [{'qbit': 150085}, {'not': {'qbit': 150085 + i}}]},
                            'effects': [{'qbit': 150085 + i}, {'text': _E(key)}],
                            'else_effects': [{'text': _E('s_track_idle')}]})
    S['structures'].append({'id': 'thing:tracks_bones_%d' % i, 'kind': 'decoration', 'at': [at[0] + 0.6, at[1] + 0.3], 'decoration': 'dec19',
                            'title': _E('ti_tracks'),
                            'condition': {'all': [{'qbit': 150085}, {'not': {'qbit': 150085 + i}}]},
                            'effects': [{'qbit': 150085 + i}, {'text': _E(key)}],
                            'else_effects': [{'text': _E('s_track_idle')}]})
    S['structures'].append({'id': 'thing:tracks_glow_%d' % i, 'kind': 'decoration', 'at': [at[0], at[1] + 0.05], 'decoration': 'outlight2'})

# Three time rifts: a stone hangs in the air over a column of stones stopped in their fall. Touching it shows the
# future of the place, gives +2 to one stat for the whole party (as New Sorpigal's well gives Luck), and the stones
# drop. QBits 150091-150093; the fourth rift is in the Foothill Cave. Mist volumes in atmosphere.yml, a hum nearby.
RIFTS = [(1, [61.4, 27.4], 'v_rift1', 'BaseEndurance'), (2, [50.6, 55.6], 'v_rift2', 'BasePersonality'),
         (3, [52.6, 99.3], 'v_rift3', 'BaseMight')]
for n, (x, y), vision, stat in RIFTS:
    qb = 150090 + n
    floaters = []
    for k, (dx, dy, rise, deco) in enumerate([(0.25, 0.1, 190, 'rock65'), (-0.2, 0.25, 300, '6rock01'),
                                               (0.1, -0.25, 420, 'rock68'), (-0.15, -0.1, 560, '6rock01')], 1):
        fid = 'thing:rift%d_float%d' % (n, k); floaters.append(fid)
        S['structures'].append({'id': fid, 'kind': 'decoration', 'at': [x + dx, y + dy], 'decoration': deco, 'raise': rise})
    fallen = []
    for k, (dx, dy) in enumerate([(0.35, 0.2), (-0.3, 0.3), (0.2, -0.35)], 1):
        fid = 'thing:rift%d_fallen%d' % (n, k); fallen.append(fid)
        S['structures'].append({'id': fid, 'kind': 'decoration', 'at': [x + dx, y + dy], 'decoration': '6rock01',
                                'hidden': True})
    S['structures'].append({
        'id': 'thing:rift%d' % n, 'kind': 'decoration', 'at': [x, y], 'decoration': 'rock68', 'raise': 96,
        'title': _E('n_rift'),
        'condition': {'not': {'qbit': qb}},
        'effects': [{'qbit': qb}, {'hide': floaters + ['thing:rift%d' % n, 'thing:rift%d_light' % n]}, {'show': fallen},
                    {'lua': 'evt.ForPlayer(Players.All)\nAddValue(%s, 2)\nevt.ForPlayer(Players.Current)\nevt.SetMessage("%s")'
                            % (stat, _lq(_E(vision)))}],
        'notes': 'Time rift %d: %s +2 for the party, once.' % (n, stat)})
    S['structures'].append({'id': 'thing:rift%d_light' % n, 'kind': 'decoration', 'at': [x, y + 0.05], 'decoration': 'outlight2'})
    S['events'].append({'id': 'evt:rift%d_closed' % n, 'trigger': 'load', 'condition': {'qbit': qb},
                        'effects': [{'hide': floaters + ['thing:rift%d' % n, 'thing:rift%d_light' % n]}, {'show': fallen}]})
    S.setdefault('sounds', []).append({'id': 'sound:rift%d' % n, 'at': [x, y], 'sound': '7humming.wav',
                                       'radius': 1800, 'inner_radius': 600, 'volume': 0.35})

# ---- Heroes of Might and Magic touches, after the objects of Ironfist's own corner of the original Gateway map
# (CAMP1.CMP: two chests, two campfires, a sawmill with a woodpile, a faerie ring, a gazebo, a peasants' house).
# Chest: the original's choice, keep the gold or give it to the people for experience (gold - 500 = experience,
# as Heroes chests pay). Yes/No buttons; once.
for i, (at, gold, title_key) in enumerate([([98.2, 79.6], 1000, 'h_box1'), ([24.6, 52.6], 1500, 'h_box2'),
                                           ([43.2, 91.6], 2000, 'h_box3')], 1):
    xp = gold - 500
    S['structures'].append({
        'id': 'thing:strongbox_%d' % i, 'kind': 'platform', 'at': at, 'size': [96, 64], 'height': 56,
        'textures': {'top': 'cr64', 'wall': 'cr64'}, 'title': T('h_box_t', 'A strongbox from the pack train'),
        'condition': {'not': {'map_var': 'box_%d' % i}},
        'else_effects': [{'text': T('h_box_empty', 'An empty strongbox.')}],
        'question': {'ask': T('h_box_ask_%d' % gold, 'Keep the %d gold, or give it to the camp folk?' % gold),
                     'answers': ['Yes'],
                     'message': T('h_box_msg', 'A strongbox that fell from the pack train when the gate took it. The '
                                  'lord\'s seal is on it, but the lord is far away and the camp is hungry.'),
                     'wrong_text': T('h_box_gift', 'The camp folk thank you, and you learn much from their stories.'),
                     'wrong_effects': [{'set': {'var': {'map_var': 'box_%d' % i}, 'value': 1}},
                                       {'lua': 'evt.ForPlayer(Players.All)\nAddValue(Experience, %d)\nevt.ForPlayer(Players.Current)' % xp}]},
        'effects': [{'set': {'var': {'map_var': 'box_%d' % i}, 'value': 1}}, {'add': {'var': 'Gold', 'value': gold}}],
        'notes': 'Heroes chest: %d gold or %d experience each.' % (gold, xp)})
# Campfires: someone camped here; a pouch of coins in the ashes (Heroes: gold and a resource).
for i, at in enumerate([[99.4, 86.2], [36.2, 66.4]], 1):
    S['structures'].append({'id': 'thing:wild_fire_%d' % i, 'kind': 'decoration', 'at': at, 'decoration': 'cmpfyr00',
                            'title': T('h_fire_t', 'A cold campfire'), 'once': True,
                            'effects': [{'add': {'var': 'Gold', 'value': 300}},
                                        {'text': T('h_fire_s', 'One of the lost retainers slept here. In the ashes lies a pouch of coins.')}]})
# The faerie ring in the hidden dell: Luck for the day, as Heroes' ring gives it for the next battle (MM6 fountains: +10 temporary).
S['structures'].append({'id': 'thing:faerie_ring', 'kind': 'decoration', 'at': [77.2, 94.4], 'decoration': 'mushrm02',
                        'title': T('h_ring_t', 'A faerie ring'),
                        'effects': [{'add': {'var': 'LuckBonus', 'value': 10}},
                                    {'text': T('h_ring_s', 'You step into the ring of mushrooms and feel lucky. +10 Luck temporary.')}]})
# The sawpit below the camp, where the trees are felled (the original's sawmill and woodpile).
S['structures'] += [
    {'id': 'thing:sawpit', 'kind': 'decoration', 'at': [66.6, 65.6], 'decoration': 'stump5a',
     'title': T('h_saw_t', 'The sawpit'), 'effects': [{'text': T('h_saw_s', 'Logs for the palisade, and the smell of fresh sawdust. The camp builds with what the valley gives.')}]},
    {'id': 'thing:woodpile_1', 'kind': 'decoration', 'at': [67.4, 65.2], 'decoration': '7dec12'},
    {'id': 'thing:woodpile_2', 'kind': 'decoration', 'at': [68.2, 66.0], 'decoration': '7dec16'},
]

# ===================================================================================================================
# 0.2.3 the wilds: strongholds, a burnt watchtower, the scouts' trail to a wreck's cache, a three-stele puzzle.
# ===================================================================================================================
def _A(pid, slot, at, r, count):
    S['areas'].append({'id': pid, 'kind': 'encounter', 'count': count, 'slot': slot, 'circle': {'at': list(at), 'r': r}})
def _chest(i, at, level, n, **kw):
    d = {'id': 'thing:' + i, 'kind': 'chest', 'at': list(at), 'title': 'Chest', 'chest': {'level': level, 'random_items': n}, 'raise': 40}
    d.update(kw); S['structures'].append(d); return d
def _deco(i, at, name, **kw):
    d = {'id': 'thing:' + i, 'kind': 'decoration', 'at': list(at), 'decoration': name}; d.update(kw)
    S['structures'].append(d); return d

# Strongholds: monsters in clusters with a guarded chest, the land between them left quiet.
_deco('hold_west_fire', [44, 78.6], 'cmpfyr00', title=T('cold_fire', 'A cold campfire'))
_chest('hold_west_chest', [45.6, 79.6], 3, 2)
_deco('hold_east_bones', [83.4, 90.4], 'dec19')
_chest('hold_east_chest', [82.6, 92.4], 3, 2)
_chest('hold_ridge_chest', [87.4, 52.2], 3, 2)

_chest('hold_beach_s_chest', [64.2, 105.6], 3, 2)
_chest('hold_beach_e_chest', [100.2, 93.4], 3, 2)

# The burnt watchtower below the camp: a beacon-fire marks it from the camp, the first of three scout clues.
S['structures'].append({'id': 'thing:ruin_tower', 'kind': 'platform', 'at': [47, 73], 'size': [320, 320], 'height': 96,
                        'textures': {'top': 'wood013', 'wall': 'RblBW'}, 'title': T('ruin_t', 'Burnt Watchtower'),
                        'effects': [{'text': T('s_ruin', 'Blackened stone and fallen beams. Something burned this place.')}]})
# a smouldering fire with a column of smoke, seen from the camp (the blue beacon flame of the first pass looked wrong)
_deco('ruin_beacon', [47.2, 72.8], 'cmpfyr00')
for _k, (_dx, _dy) in enumerate([(0.0, 0.0), (0.5, -0.4), (-0.5, 0.4)], 1):
    _deco('ruin_smoke_%d' % _k, [47.2 + _dx, 72.8 + _dy], 'smoke')
_deco('ruin_ash_1', [48.4, 74.2], 'dec24x'); _deco('ruin_ash_2', [45.8, 72.2], 'dec24x')
_deco('relic_1', [46.2, 74.6], 'floursac', title=T('relic1_t', "A scout's satchel"),
      condition={'not': {'map_var': 'relic1'}},
      else_effects=[{'text': TXT['s_relic1']}] if 's_relic1' in TXT else [{'text': T('s_relic1', "Burnt timbers, and a satchel under them. A note inside: \"Burned from the south by something with too many legs. I am going west to the big rock on the downs. If I do not come back, look for me there.\"")}],
      effects=[{'set': {'var': {'map_var': 'relic1'}, 'value': 1}}, {'text': T('s_relic1', "Burnt timbers, and a satchel under them. A note inside: \"Burned from the south by something with too many legs. I am going west to the big rock on the downs. If I do not come back, look for me there.\"")}])
# second clue: the dead scout by the rock on the west downs
_deco('relic_2', [40.2, 75.6], 'Corpse16', title=T('relic2_t', 'A scout who did not come back'),
      effects=[{'set': {'var': {'map_var': 'relic2'}, 'value': 1}},
               {'text': T('s_relic2', "A skeleton leans against the rock, a scrap in its hand: \"The pack train's captain ran his boat onto the east shore. His log says where the cache is. I could not walk that far.\"")}])
# third: the wreck on the east beach and the captain's log; the cache opens only after the log is read
S['structures'].append({'id': 'thing:wreck', 'kind': 'platform', 'at': [99.4, 96], 'size': [448, 160], 'height': 40,
                        'textures': {'top': 'CedHWal1', 'wall': 'CedVWal1'}, 'title': T('wreck_t', 'The wrecked boat'),
                        'effects': [{'text': T('s_wreck', 'A boat run aground long ago. The planks are bare.')}]})
_deco('relic_3', [98.4, 94.4], 'dec19', title=T('relic3_t', "The captain's log"),
      condition={'map_var': 'relic2'},
      else_effects=[{'text': T('s_relic3_no', 'The planks are bare. Nothing to find here yet.')}],
      effects=[{'set': {'var': {'map_var': 'relic3'}, 'value': 1}}, {'show': ['thing:relic_chest']},
               {'text': T('s_relic3', "The log is water-stained but legible: \"We hid the best of the cargo in the hold, under the planks. If the exiles find this, it is theirs.\" You pry up the planks.")}])
_chest('relic_chest', [99.6, 94.8], 3, 3, hidden=True)

# The tarn shelf puzzle: three steles to read, three cairns, one of them hides a chest.
for i, (at, key, txt) in enumerate([([43.4, 45.0], 's_stele1', 'The old letters say: "The hoard is not by the water."'),
                                    ([43.4, 50.4], 's_stele2', 'The old letters say: "Nor where the pines grow thick."'),
                                    ([43.4, 55.0], 's_stele3', 'The old letters say: "It lies where the first light falls."')], 1):
    _deco('stele_%d' % i, at, 'rock65', title=T('stele_t', 'Weathered stele'),
          condition={'not': {'map_var': 'stele_%d' % i}},
          else_effects=[{'text': T('s_stele_done', 'A weathered stele. The letters are worn, but you have read them.')}],
          effects=[{'set': {'var': {'map_var': 'stele_%d' % i}, 'value': 1}}, {'text': T(key, txt)}])
_ALL3 = [{'map_var': 'stele_1'}, {'map_var': 'stele_2'}, {'map_var': 'stele_3'}]
for i, at in enumerate([[36.6, 55.8], [32.4, 48.6]], 1):
    _deco('cairn_wrong_%d' % i, at, 'rock68', title=T('cairn_t', 'A cairn'), effects=[{'text': T('s_cairn_no', 'Only stones.')}])
_deco('cairn_right', [45.6, 41.8], 'rock68', title=T('cairn_t', 'A cairn'),
      condition={'all': _ALL3 + [{'not': {'map_var': 'puzzle_done'}}]},
      else_effects=[{'text': TXT['s_cairn_no']}],
      effects=[{'set': {'var': {'map_var': 'puzzle_done'}, 'value': 1}}, {'show': ['thing:puzzle_chest']},
               {'text': T('s_cairn_yes', 'The stones shift. Beneath them is a hollow, and in the hollow a chest.')}])
_chest('puzzle_chest', [46.4, 42.6], 3, 3, hidden=True)

# Mixed holds: each is a small force with roles, front melee, back ranged or caster, and a leader, placed as actors.
def _force(gid, key, at, parts, spread=1.0):
    """parts: list of (monster id, dx, dy); the force stands in formation around at."""
    for n, part in enumerate(parts, 1):
        mon, dx, dy = part[:3]
        a = {'id': 'actor:%s_%d' % (key, n), 'monster': str(mon), 'at': [at[0] + dx, at[1] + dy],
             'spread': 0, 'group': gid, 'hostile': True}
        if len(part) > 3: a['carries'] = part[3]
        S['actors'].append(a)
# West downs: a goblin war band. Goblins in front, the shaman behind them, the hobgoblin watching.
_force(71, 'war_band', [44, 78], [(550, 0, 1.6), (550, 1.6, 1.0), (550, -1.6, 1.0), (551, 0, -1.2), (551, 1.4, -1.6), (272, -0.8, -0.2, 14108)])
# East downs: a nest. Poison in front, a flier with lightning above, the elder in the middle.
_force(72, 'nest', [82, 91], [(493, -1.4, 1.2), (493, 1.4, 1.2), (94, -1.0, -0.8), (94, 1.0, -0.8), (9, 0, 2.2), (95, 0, 0, 14109)])
# East ridge: outlaws. Hunters rush, the crossbowman and the mage shoot from the rocks, the assassin waits.
_force(73, 'outlaws', [86, 51], [(602, -1.2, 1.4), (602, 1.2, 1.4), (475, -1.8, -1.0), (611, 1.8, -1.2), (603, 0, -0.4, 14110)])
# East beach: lizardmen from the wreck. A line of spears and two archers behind.
_force(74, 'lizards', [99, 94], [(571, -1.0, 1.4), (571, 0.6, 1.8), (571, 1.8, 1.2), (572, -1.2, -1.0, 14111), (572, 1.2, -1.2)])
# South beach: shipwrecked pirates. Glass cannons: three casters guarded by two cutpurses.
_force(75, 'pirates', [62, 105], [(601, -1.0, 1.4), (601, 1.0, 1.4), (188, -1.4, -0.6), (188, 1.4, -0.6), (189, 0, -1.0, 14112)])


# Locked chests in out-of-the-way places; each opens with the key a stronghold's leader carries (the key's bow is cut
# with the same mark as the keyhole).
for key, at, nm, locked in [(14108, [38.5, 33.5], 'locked1', 'Locked. By the keyhole: a tarn and a crag.'), (14109, [92.5, 86.5], 'locked2', 'Locked. By the keyhole: a cave mouth and an arrow pointing east.'), (14110, [99.5, 43.5], 'locked3', 'Locked. By the keyhole: a sun above a ridge.'), (14111, [19.5, 54.5], 'locked4', 'Locked. By the keyhole: a tree and a setting sun.'), (14112, [66.5, 18.5], 'locked5', 'Locked. By the keyhole: a gate, and the lock on its far side.')]:
    _chest(nm, at, 3, 3, title='Locked chest',
           condition={'any': [{'item': key}, {'map_var': nm + '_open'}]},
           locked_text=T('l_' + nm, locked),
           effects=[{'take_item': key}, {'set': {'var': {'map_var': nm + '_open'}, 'value': 1}},
                    {'text': T('s_key_turns', 'The key turns, and the lock gives way.')}])

# A little joke in the east valley: goblins lit a fire in a sealed hut and were smoked out of it.
GX, GY = 73.6, 81.2
S['structures'].append({'id': 'thing:smokehouse', 'kind': 'building', 'at': [GX, GY], 'size': [1.4, 1.4], 'facing': 's',
                        'textures': {'roof': 'straw'}, 'windows': 'none', 'door': 'none',
                        'parts': [{'id': 'hut', 'at': [64, 64], 'size': [512, 512], 'wall_height': 192, 'roof': 'hip',
                                   'roof_height': 256, 'eaves': 48, 'title': T('smokehouse_t', 'Goblin Smokehouse'),
                                   'effects': [{'text': T('s_smokehouse', 'A hut with no windows, no chimney and no door worth the name. Black smoke leaks from every crack, and somebody inside is cooking.')}]}],
                        'title': TXT['smokehouse_t']})
for i, (dx, dy) in enumerate([(0.2, -0.4), (-0.5, 0.3), (0.6, 0.2)], 1):
    _deco('smoke_%d' % i, [GX + dx, GY + dy], 'smoke')
_deco('smokehouse_fire', [GX + 0.1, GY - 0.1], 'cmpfyr00')
_deco('goblin_post', [GX + 2.4, GY + 1.2], 'dec87', title=T('cookbook_t', 'Goblin cookbook'),
      effects=[{'text': T('s_cookbook', 'A scrap nailed to a post, in crooked letters: "Rule one: fire needs air. Rule two: see rule one. Rule three: do not ask the shaman."')}])
_deco('goblin_bucket', [GX - 1.8, GY + 1.9], 'Bucket', title=T('bucket_t', 'A bucket of water'),
      effects=[{'text': T('s_bucket', 'A full bucket of water, a few steps from a burning hut. Nobody thought of it.')}])
_deco('goblin_rack', [GX + 2.2, GY - 1.6], '7dec24', title=T('rack_t', 'A rack of meat'),
      effects=[{'text': T('s_rack', 'Strips of meat hung on a rack, cured black. If it was meat once, it has long since given up being meat.')}])
_deco('goblin_stew', [GX - 2.2, GY + 0.2], 'cauld00', title=T('stew_t', 'A cauldron of stew'),
      condition={'not': {'map_var': 'stew_eaten'}},
      else_effects=[{'text': T('s_stew_empty', 'The cauldron is scraped clean.')}],
      effects=[{'set': {'var': {'map_var': 'stew_eaten'}, 'value': 1}}, {'add': {'var': 'Food', 'value': 2}},
               {'text': T('s_stew', 'You take a ladle of stew. It is mostly boot, and it tastes of smoke, but it is food. +2 Food.')}])
_deco('goblin_bones', [GX + 1.0, GY + 2.6], 'dec19')
# the smoked-out cooks, coughing in front of their door: two goblins and a shaman who set the fire
_force(76, 'smoked', [GX, GY + 2.6], [(550, -1.2, 0.4), (550, 1.4, 0.2), (551, 0, 1.4)])


# 0.3.2 filling the empty stretches: small groups and one landmark each, no chests.
_deco('fill_wreck_w', [40, 108.4], 'dec19', title=T('f_wreck_t', 'Ship ribs'), effects=[{'text': T('f_wreck_s', 'The ribs of a boat, long stripped of anything useful. Something has made a camp in the shade of it.')}])
_force(77, 'fill_w', [40, 109.6], [(601, -1.0, 0.6), (601, 1.0, 0.4), (188, 0, -0.8)])
_deco('fill_net', [31.4, 108.6], 'dec24x', title=T('f_net_t', 'Burnt fishing racks'), effects=[{'text': T('f_net_s', 'Racks for drying fish, burnt through. The ash is a few days old.')}])
_force(78, 'fill_sw', [31, 110.4], [(550, -1.2, 0.4), (550, 1.2, 0.2), (551, 0, -0.8)])
_deco('fill_cairn_s', [77, 107.2], 'rock43', title=T('f_cairn_t', 'A cairn on the shore'), effects=[{'text': T('f_cairn_s', 'Stones stacked by someone who meant to be found. Nobody came.')}])
_force(79, 'fill_se', [77.4, 108.6], [(571, -1.0, 0.8), (571, 1.0, 0.6), (572, 0, -0.6)])
_deco('fill_boat', [81.6, 106.4], 'Corpse16', title=T('f_boat_t', 'A washed-up sailor'), effects=[{'text': T('f_boat_s', 'He has been here since the storm. His purse is empty; someone got here first.')}])
_force(80, 'fill_s', [82.6, 107.0], [(601, -1.0, 0.6), (188, 1.0, 0.4), (188, 0, -0.8)])
_deco('fill_ledge_fire', [99, 64.2], 'cmpfyr00', title=T('f_ledge_t', 'A hunters\' fire'), effects=[{'text': T('f_ledge_s', 'A small fire on a ledge, still warm. Whoever lit it watches the road from here.')}])
_force(81, 'fill_ledge', [99.4, 65.6], [(602, -1.0, 0.6), (602, 1.0, 0.4), (475, 0, -0.8)])

# 0.3.2 things seen from afar: smoke over each stronghold, a lone light by each locked chest, so a place is glimpsed
# long before it is reached and the eye is pulled toward it.
for n, (at, nm) in enumerate([([44, 77.6], 'w'), ([82, 90.2], 'e'), ([86, 50.4], 'r'), ([99, 92.8], 'b'), ([62, 104.0], 's')], 1):
    _deco('far_smoke_%s' % nm, at, 'smoke')
for n, at in enumerate([[38.5, 32.2], [92.5, 85.2], [99.5, 42.2], [19.5, 53.2], [66.5, 17.2]], 1):
    _deco('far_light_%d' % n, at, 'outlight2')
    _deco('far_stone_%d' % n, [at[0] + 0.8, at[1] + 0.4], 'rock38')

# The gorge under the camp: a light burns at its dead end, seen from the plateau long before the way in is found.
_deco('gorge_light', [49.5, 64.6], 'cmpfyr00', title=T('g_fire_t', 'A fire at the end of the gorge'), effects=[{'text': T('g_fire_s', 'Someone keeps this fire alive, down where the walls close in. The ashes hold a few burnt arrow shafts.')}])
_deco('gorge_smoke', [49.5, 64.0], 'smoke')
_deco('gorge_bones', [48.6, 66.0], 'dec19')
_force(82, 'gorge', [52.0, 66.6], [(602, -1.0, 0.8), (602, 1.0, 0.8), (475, 0, 0), (611, 0, 1.6)])

# 0.3.2 the night watch's torches, a sign at the camp's gate, and the walls of the gorge and the east ravine.
_deco('watch_fire_1', [62.2, 53.0], 'cmpfyr00', hidden=True)
_deco('watch_fire_2', [65.8, 53.6], 'cmpfyr00', hidden=True)
for n, (at, nm) in enumerate([([46.2, 64.0], 'rock50'), ([46.0, 67.0], 'rock43'), ([46.2, 70.2], 'rock50'), ([46.4, 73.0], 'rock43'),
                              ([52.9, 64.4], 'rock43'), ([53.0, 67.4], 'rock50'), ([52.8, 70.6], 'rock43'), ([53.0, 73.2], 'rock50'),
                              ([48.0, 62.6], 'rock38'), ([51.0, 62.6], 'rock38'),
                              ([79.2, 63.0], 'rock50'), ([79.0, 67.0], 'rock43'), ([79.2, 71.0], 'rock50'),
                              ([84.9, 63.4], 'rock43'), ([85.0, 67.4], 'rock50'), ([84.8, 71.2], 'rock43')], 1):
    _deco('wall_rock_%d' % n, at, nm)

# ===================================================================================================================
# 0.4.0 building the camp: it starts ragged; the Quartermaster, the retainer's wife and the huntsman take materials
# (timber, iron ore, sulfur) and a building stands. Three sites: tavern (SE), shrine (SW, by the graves), watchtower (N).
# ===================================================================================================================
TIMBER, ORE, SULFUR = 14113, 686, 212
for _i, _at in enumerate([[65.6, 66.8], [67.2, 66.8], [68.2, 64.8], [66.0, 64.6], [66.4, 81.2], [64.6, 80.6], [72.2, 83.0], [60.6, 84.0], [70.4, 62.4]], 1):
    _deco('timber_%d' % _i, _at, '7dec12', title=T('t_logs_t', 'Fallen logs'),
          condition={'not': {'map_var': 'timber_taken_%d' % _i}},
          else_effects=[{'text': T('t_logs_gone', 'Nothing useful is left here.')}],
          effects=[{'set': {'var': {'map_var': 'timber_taken_%d' % _i}, 'value': 1}}, {'give_item': TIMBER},
                   {'text': T('t_logs_s', 'You pick out a sound log and shoulder it. Timber for the camp.')}])
for _i, _at in enumerate([[31.4, 92.0], [34.4, 96.6], [87.6, 58.0], [82.0, 65.4], [46.4, 76.6], [60.4, 100.4]], 1):
    S['items'].append({'id': 'item:ore_%d' % _i, 'item': ORE, 'at': _at})
for _i, _at in enumerate([[44.8, 77.2], [83.2, 89.6], [86.4, 49.8]], 1):
    S['items'].append({'id': 'item:sulfur_%d' % _i, 'item': SULFUR, 'at': _at})

BUILD_SITES = {
    'tavern': {'q': 150043, 'at': [71.5, 60.5], 'rag': [('rock03', 0.0, 0.0), ('dec24x', 1.0, 0.8), ('cstump3a', -1.0, 0.6)]},
    'shrine': {'q': 150044, 'at': [49.5, 59.5], 'rag': [('rock10', 0.0, 0.0), ('6tree28', 1.2, -0.6), ('dec19', -0.8, 0.8)]},
    'barracks': {'q': 150046, 'at': [77.0, 59.6], 'rag': [('rock03', 0.0, 0.0), ('dec24x', 0.9, 0.6), ('cstump3a', -0.8, 0.8)]},
    'tower':  {'q': 150045, 'at': [55.5, 46.8], 'rag': [('rock12', 0.0, 0.0), ('rock03', 1.0, 0.6), ('cstump3a', -1.0, 0.4)]},
}
_ragged = {}
for _nm, _b in BUILD_SITES.items():
    _ragged[_nm] = []
    for _k, (_d, _dx, _dy) in enumerate(_b['rag']):
        _id = 'rag_%s_%d' % (_nm, _k)
        _deco(_id, [_b['at'][0] + _dx, _b['at'][1] + _dy], _d); _ragged[_nm].append('thing:' + _id)
_tx, _ty = BUILD_SITES['tavern']['at']
S['structures'].append({'id': 'thing:b_tavern', 'kind': 'building', 'at': [_tx, _ty], 'size': [2.2, 1.6], 'facing': 'w',
                        'textures': {'roof': 'straw'}, 'hidden': True, 'windows': 'none',
                        'parts': [{'id': 'hall', 'at': [64, 64], 'size': [1024, 768], 'wall_height': 224, 'roof': 'hip',
                                   'roof_height': 288, 'eaves': 48, 'title': T('b_tavern_t', "The Wolf's Rest"),
                                   'effects': [{'text': T('b_tavern_s', 'Benches, a plank bar and a barrel of something brown. The camp has a place to sit down at last.')}]}],
                        'title': TXT['b_tavern_t']})
_deco('b_tavern_pot', [_tx - 1.6, _ty + 1.4], 'cauld00', hidden=True, title=T('b_pot_t', "The tavern's stew pot"),
      condition={'not': {'map_var': 'tavern_eaten'}},
      else_effects=[{'text': T('b_pot_empty', 'The pot is empty until tomorrow.')}],
      effects=[{'set': {'var': {'map_var': 'tavern_eaten'}, 'value': 1}}, {'add': {'var': 'Food', 'value': 2}},
               {'text': T('b_pot_s', 'A bowl of hot stew, ladled by someone who is glad of the company. +2 Food.')}])
_kx, _ky = BUILD_SITES['barracks']['at']
S['structures'].append({'id': 'thing:b_barracks', 'kind': 'building', 'at': [_kx, _ky], 'size': [2.4, 1.7], 'facing': 'w',
                        'textures': {'roof': 'straw'}, 'hidden': True, 'windows': 'none',
                        'parts': [{'id': 'long', 'at': [64, 64], 'size': [1152, 832], 'wall_height': 224, 'roof': 'hip',
                                   'roof_height': 256, 'eaves': 48, 'title': T('b_barracks_t', 'The barracks'),
                                   'effects': [{'text': T('b_barracks_s', 'Bunks in two rows, a rack of spears at the door. The lord\'s men no longer sleep under a wagon.')}]}],
                        'title': TXT['b_barracks_t']})
_deco('b_rack', [_kx - 2.0, _ky + 0.2], '7dec16', hidden=True, title=T('b_rack_t', 'The weapon rack'),
      condition={'not': {'map_var': 'rack_taken'}},
      else_effects=[{'text': T('b_rack_empty', 'Spears and shields for the camp guard. The quartermaster has counted every one.')}],
      effects=[{'set': {'var': {'map_var': 'rack_taken'}, 'value': 1}}, {'give_item': 104},
               {'text': T('b_rack_s', 'The sergeant lets you take a spare buckler off the rack. Mind the dents, he says.')}])
S['actors'].append({'id': 'actor:barracks_men', 'monster': '586', 'at': [_kx - 3.6, _ky + 1.6], 'count': 3, 'spread': 1.2,
                    'group': 90, 'hostile': False, 'hidden': True})
S['events'].append({'id': 'evt:barracks_men_load', 'trigger': 'load', 'condition': {'qbit': 150046}, 'effects': [{'show_actors': 90}]})
S['events'].append({'id': 'evt:barracks_men_now', 'trigger': 'timer', 'every': 2,
                    'condition': {'all': [{'qbit': 150046}, {'not': {'map_var': 'barracks_men_shown'}}]},
                    'effects': [{'set': {'var': {'map_var': 'barracks_men_shown'}, 'value': 1}}, {'show_actors': 90}]})
_barracks_things = ['thing:b_barracks', 'thing:b_rack']
_tavern_things = ['thing:b_tavern', 'thing:b_tavern_pot']
_sx, _sy = BUILD_SITES['shrine']['at']
S['structures'].append({'id': 'thing:b_shrine', 'kind': 'platform', 'at': [_sx, _sy], 'size': [256, 256], 'height': 48, 'hidden': True,
                        'textures': {'top': 'RblBW', 'wall': 'RblBW'}, 'title': T('b_shrine_t', 'The shrine')})
_deco('b_shrine_stone', [_sx, _sy], 'rock43', hidden=True, title=T('b_stone_t', 'The shrine stone'),
      condition={'not': {'map_var': 'shrine_prayed'}},
      else_effects=[{'text': T('b_stone_empty', 'You have prayed here today. The stone is quiet.')}],
      effects=[{'set': {'var': {'map_var': 'shrine_prayed'}, 'value': 1}}, {'add': {'var': 'LuckBonus', 'value': 10}},
               {'text': T('b_stone_s', 'You kneel at the shrine and think of home. Something answers. +10 Luck temporary.')}])
_deco('b_shrine_light', [_sx + 0.9, _sy + 0.6], 'outlight2', hidden=True)
_shrine_things = ['thing:b_shrine', 'thing:b_shrine_stone', 'thing:b_shrine_light']
_wx, _wy = BUILD_SITES['tower']['at']
S['structures'].append({'id': 'thing:b_tower', 'kind': 'platform', 'at': [_wx, _wy], 'size': [320, 320], 'height': 288, 'hidden': True,
                        'textures': {'top': 'wood013', 'wall': 'RblBW'}, 'title': T('b_tower_t', 'The watchtower'),
                        'effects': [{'text': T('b_tower_s', 'A tower of rough stone and new beams. The watch can see the whole pass from up there.')}]})
_deco('b_tower_fire', [_wx + 1.8, _wy + 1.2], 'cmpfyr00', hidden=True)
_deco('b_tower_smoke', [_wx + 1.8, _wy + 0.8], 'smoke', hidden=True)
_tower_things = ['thing:b_tower', 'thing:b_tower_fire', 'thing:b_tower_smoke']
for _nm, _things in (('barracks', _barracks_things), ('tavern', _tavern_things), ('shrine', _shrine_things), ('tower', _tower_things)):
    _q = BUILD_SITES[_nm]['q']
    _eff = [{'show': _things}, {'hide': _ragged[_nm]}]
    S['events'].append({'id': 'evt:built_%s_load' % _nm, 'trigger': 'load', 'condition': {'qbit': _q}, 'effects': _eff})
    S['events'].append({'id': 'evt:built_%s_now' % _nm, 'trigger': 'timer', 'every': 3, 'condition': {'qbit': _q}, 'effects': _eff})
# the tower brings two archers to the walls and the night watch grows with the camp
S['actors'].append({'id': 'actor:tower_archers', 'monster': '553', 'at': [_wx, _wy + 2.4], 'count': 2, 'spread': 0.8,
                    'group': 55, 'hostile': False, 'hidden': True})
S['events'].append({'id': 'evt:tower_archers', 'trigger': 'timer', 'every': 2,
                    'condition': {'all': [{'qbit': 150045}, {'not': {'map_var': 'archers_shown'}}]},
                    'effects': [{'set': {'var': {'map_var': 'archers_shown'}, 'value': 1}}, {'show_actors': 55}]})
S['events'].append({'id': 'evt:tower_archers_load', 'trigger': 'load', 'condition': {'qbit': 150045}, 'effects': [{'show_actors': 55}]})

# ===================================================================================================================
# 0.4.1 resource sites: a guarded sawmill, ore pit and sulfur vent. Kill the guards and the flag goes up; then each week
# one unit is stacked at the site (as in Heroes 3, a week brings the growth), four in all, and the site is spent.
# (A map holds at most 75 variables: 9 per site.)
# ===================================================================================================================
QUOTA = 4
MINES = {
    'saw': dict(at=[59.2, 88.4], item=TIMBER, deco='7dec12', pile='7dec16', grp=91,
                guards=[(602, -1.2, 1.0), (602, 1.2, 0.8), (475, 0, -1.2)],
                title=('Outlaw sawmill', '盗匪锯木场'), cap_en='The loggers are down. A banner goes up over the sawmill, and the camp will cut timber here.',
                pile_en='Cut logs', take_en='You shoulder a stack of newly cut logs.', gone_en='Nothing is stacked here yet. Come back in a week.'),
    'ore': dict(at=[33.5, 82.5], item=ORE, deco='rock12', pile='rock03', grp=92,
                guards=[(550, -1.2, 1.0), (550, 1.2, 0.8), (551, 0, -1.2), (592, 2.6, -0.6)],
                title=('Goblin ore pit', '哥布林矿坑'), cap_en='The pit is cleared. A banner goes up over the mine, and the camp will dig here.',
                pile_en='Heaped ore', take_en='You fill a sack with fresh ore.', gone_en='Nothing is heaped here yet. Come back in a week.'),
    'sul': dict(at=[50.5, 106.5], item=SULFUR, deco='rock50', pile='dec24x', grp=93,
                guards=[(571, -1.2, 1.0), (571, 1.2, 0.8), (572, 0, -1.2)],
                title=('Sulfur vent', '硫磺喷口'), cap_en='The shore is clear. A banner goes up over the vent, and the camp will gather sulfur here.',
                pile_en='Yellow crust', take_en='You scrape the yellow crust into a pouch.', gone_en='Nothing is gathered here yet. Come back in a week.'),
}
_deco('mine_sul_smoke', [50.5, 106.5], 'smoke')   # the smoke alone cannot be clicked
for _k, _m in MINES.items():
    _x, _y = _m['at']; _t = _m['title']
    _deco('mine_%s_site' % _k, [_x, _y], _m['deco'], title=T('mine_%s_t' % _k, _t[0]),
          effects=[{'text': T('mine_%s_look' % _k, 'There is no way in; the work is all done up here. Beat every guard around it, and the camp will take it over and pile up what it yields, week by week.')}])
    _deco('mine_%s_flag' % _k, [_x + 0.9, _y - 0.5], 'fla3__01', hidden=True)
    _force(_m['grp'], 'mine_' + _k, [_x, _y + 1.6], _m['guards'])
    _spots = [[_x - 1.6, _y + 0.2], [_x - 1.6, _y + 1.4], [_x - 0.6, _y + 2.4], [_x + 0.8, _y + 2.4]]
    for _u in range(1, QUOTA + 1):
        _deco('mine_%s_p%d' % (_k, _u), _spots[_u - 1], _m['pile'], hidden=True, title=T('mine_%s_pile' % _k, _m['pile_en']),
              effects=[{'set': {'var': {'map_var': 'mine_%s_t%d' % (_k, _u)}, 'value': 1}},
                       {'give_item': _m['item']}, {'hide': ['thing:mine_%s_p%d' % (_k, _u)]},
                       {'text': T('mine_%s_take' % _k, _m['take_en'])}])
    S['events'].append({'id': 'evt:mine_%s_cap' % _k, 'trigger': 'timer', 'every': 2,
                        'condition': {'all': [{'not': {'map_var': 'mine_%s_cap' % _k}}, {'kills': {'group': _m['grp']}}]},
                        'effects': [{'set': {'var': {'map_var': 'mine_%s_cap' % _k}, 'value': 1}},
                                    {'show': ['thing:mine_%s_flag' % _k]}, {'text': T('mine_%s_cap' % _k, _m['cap_en'])}]})
    S['events'].append({'id': 'evt:mine_%s_flag_load' % _k, 'trigger': 'load', 'condition': {'map_var': 'mine_%s_cap' % _k},
                        'effects': [{'show': ['thing:mine_%s_flag' % _k]}]})
    # weekly, units checked from the last to the first so that one week adds one unit only
    for _u in range(QUOTA, 0, -1):
        _cond = [{'map_var': 'mine_%s_cap' % _k}, {'not': {'map_var': 'mine_%s_u%d' % (_k, _u)}}]
        if _u > 1: _cond.insert(1, {'map_var': 'mine_%s_u%d' % (_k, _u - 1)})
        S['events'].append({'id': 'evt:mine_%s_week%d' % (_k, _u), 'trigger': 'weekly', 'condition': {'all': _cond},
                            'effects': [{'set': {'var': {'map_var': 'mine_%s_u%d' % (_k, _u)}, 'value': 1}},
                                        {'show': ['thing:mine_%s_p%d' % (_k, _u)]}]})
        S['events'].append({'id': 'evt:mine_%s_pile%d_load' % (_k, _u), 'trigger': 'load',
                            'condition': {'all': [{'map_var': 'mine_%s_u%d' % (_k, _u)}, {'not': {'map_var': 'mine_%s_t%d' % (_k, _u)}}]},
                            'effects': [{'show': ['thing:mine_%s_p%d' % (_k, _u)]}]})

# 0.5.0 the mesa and the stepped hill: nothing is built yet; the stones say that someone has been here before.
_deco('mesa_stone_1', [93.6, 104.8], 'rock50')
_deco('mesa_stone_2', [92.1, 106.1], 'rock43')
_deco('mesa_stone_3', [90.0, 106.6], 'rock50')
_deco('mesa_stone_4', [87.9, 106.1], 'rock43')
_deco('mesa_stone_5', [86.4, 104.8], 'rock50')
_deco('mesa_stone_6', [85.8, 103.0], 'rock43')
_deco('mesa_stone_7', [86.4, 101.2], 'rock50')
_deco('mesa_stone_8', [87.9, 99.9], 'rock43')
_deco('mesa_stone_9', [90.0, 99.4], 'rock50')
_deco('mesa_stone_10', [92.1, 99.9], 'rock43')
_deco('mesa_stone_11', [93.6, 101.2], 'rock50')
_deco('mesa_post', [90.0, 103.0], 'dec14', title=T('mesa_t', 'The empty mountain'),
      effects=[{'text': T('mesa_s', 'A ring of old stones on the flat top, and the sea on three sides. Nothing stands here yet. The wind has all the room it wants.')}])
_deco('step_stone', [73.5, 100.0], 'rock43', title=T('step_t', 'The stepped hill'),
      effects=[{'text': T('step_s', 'Ring on ring of cut earth, climbing to a single stone. No one in the camp knows who made it, or when.')}])
_deco('step_fire', [74.4, 100.8], 'cmpfyr00')

# 0.3.1 roadside vignettes: small stops along the roads, text only, no fights.
_deco('vig_tally', [61.2, 33.0], 'rock65', title=T('vig_tally_t', 'A scratched rock'),
      effects=[{'text': T('s_vig_tally', 'Scratched into the stone: a column of marks, one for each day. Someone gave up counting at thirty.')}])
_deco('vig_scout_fire', [67.6, 41.0], 'cmpfyr00', title=T('vig_scout_t', 'A scouts\' fire pit'),
      effects=[{'text': T('s_vig_scout', 'A fire pit, cold for days. Two bedrolls were pulled up in a hurry, and boot prints lead off toward the camp.')}])
_deco('vig_scout_sack', [66.8, 41.6], 'floursac')
_deco('vig_grain', [63.4, 69.6], 'floursac', title=T('vig_grain_t', 'A torn grain sack'),
      effects=[{'text': T('s_vig_grain', 'Grain trickles from a torn sack. Something dragged the rest toward the foothills, and not long ago.')}])
_deco('vig_mule', [72.0, 70.8], 'Corpse16', title=T('vig_mule_t', 'A pack animal\'s bones'),
      effects=[{'text': T('s_vig_mule', 'The bones of a pack mule, its harness still on, its load long gone. The pass is hard on beasts.')}])
_deco('vig_mule_bones', [72.6, 71.2], 'dec19')
# 0.3.1 landmarks: signal fires on the three crags, seen from the camp and from far down the valley.
for _i, (_at, _r) in enumerate([([79.0, 45.0], 0), ([30.0, 36.0], 0), ([96.0, 32.0], 0)], 1):
    _deco('crag_fire_%d' % _i, _at, 'cmpfyr00')
    _deco('crag_smoke_%d' % _i, [_at[0], _at[1] - 0.2], 'smoke')
# Signposts at the crossroads, and the notice board in the camp.
def _sign(i, at, arms):
    S['structures'].append({'id': 'thing:' + i, 'kind': 'sign', 'at': list(at), 'title': T('sign_t', 'Signpost'),
                            'arms': [{'title': T('arm_' + k, v), 'toward': d} for k, v, d in arms]})
_sign('sign_valley', [63.6, 75.2], [('camp', 'Camp', 'n'), ('cave', 'Foothill Cave', 'e'), ('rocks', 'The rock field', 'w'), ('valley', 'The valley', 's')])
_sign('sign_shelf', [51.0, 54.0], [('shelf', 'The tarn and the saddle', 'w'), ('camp', 'Camp', 'e')])
_sign('sign_ridge', [77.6, 55.6], [('ridge', 'The east ridge', 'e'), ('lookout', 'The lookout', 'n'), ('camp', 'Camp', 'w')])
_sign('sign_ravine', [79.6, 78.6], [('cave', 'Foothill Cave', 'e'), ('ravine', 'The ravine', 'n'), ('valley', 'The valley', 'w')])
_sign('sign_camp', [65.4, 48.8], [('c_board', 'Notice board and commons', 's'), ('c_yard', 'Store yard', 'w'), ('c_drill', 'Drill ring', 'e')])
# The camp feeds again: fires and stores appear around the commons once the board is read after the grain is home.
_rags = []
for _i, (_at, _nm) in enumerate([([48.6, 48.8], 'cstump3a'), ([70.4, 46.8], 'rock03'), ([46.8, 58.6], 'rock10'),
                                 ([56.8, 47.6], 'dec19'), ([63.0, 62.4], 'cstump3a'), ([69.8, 62.0], 'rock03')]):
    _deco('camp_rag_%d' % _i, _at, _nm); _rags.append('thing:camp_rag_%d' % _i)
_grow = []
for _i, (_at, _nm) in enumerate([([60.2, 58.6], 'cmpfyr00'), ([67.0, 58.2], 'cmpfyr00'), ([59.6, 54.6], 'floursac'),
                                 ([67.6, 54.0], 'floursac'), ([60.8, 60.0], 'Bucket')]):
    _deco('camp_grow_%d' % _i, _at, _nm, hidden=True); _grow.append('thing:camp_grow_%d' % _i)
S['structures'].append({'id': 'thing:notice_board', 'kind': 'sign', 'at': [62.4, 56.4], 'title': T('board_t', 'Notice board'),
                        'condition': {'qbit': 150004},
                        'else_effects': [{'text': T('s_board_1', 'Notice: rations are cut to one meal a day until the grain is found. Sign your name, and do not ask for more. - Kilburn')}],
                        'effects': [{'show': _grow}, {'hide': _rags}, {'text': T('s_board_2', 'Notice: the grain is back. Full rations from tonight. The camp thanks the vanguard. - Kilburn')}]})

# ===================================================================================================================
# 0.4.1 the Ironfist legacy: a shadow hideout (ledger), a dragoon's bones at the cave, a sword in the stone on the stepped
# hill. QBits 150047 (ledger read), 150048 (dragoon's tip), 150049 (sword taken). No map variables.
# ===================================================================================================================
_force(94, 'hideout', [90.0, 73.0], [(602, -1.4, 1.2), (602, 1.4, 1.2), (475, -1.8, -0.4), (611, 1.8, -0.4), (603, 0, -1.2)])
_deco('hide_fire', [90.0, 71.4], 'cmpfyr00', title=T('hide_fire_t', 'A banked fire'))
_deco('hide_post_1', [87.8, 73.4], 'dec14', title=T('hide_post_t', 'A black-painted post'),
      effects=[{'text': T('s_hide_post', 'A post painted black. A lidless eye is cut into it, and under the eye, a tally of small notches.')}])
_deco('hide_post_2', [92.2, 73.4], 'dec14', title=T('hide_post_t', 'A black-painted post'), effects=[{'text': TXT['s_hide_post']}])
_deco('hide_barrel', [88.4, 71.2], 'bigbarel', title=T('hide_barrel_t', 'A barrel'),
      effects=[{'text': T('s_hide_barrel', 'The barrel holds lockpicks, loaded dice and sacks of coin that rings wrong.')}])
_deco('hide_flag', [91.8, 71.2], 'fla3__01', title=T('hide_flag_t', 'A black rag on a pole'))
_deco('hide_ledger', [90.4, 74.4], 'haybale2', title=T('ledger_t', 'The guild ledger'),
      condition={'kills': {'group': 94}},
      else_effects=[{'text': T('s_ledger_no', 'A ledger lies on the table, but the men who keep it are still standing.')}],
      effects=[{'qbit': 150047}, {'show': ['thing:sword_glint']},
               {'text': T('s_ledger', 'The Guild of Shadows keeps good books. Dues owed to the Guild: a tenth of everything, no exceptions. A torn page: the blade on the stepped hill is no legend, and we have failed to pull it twice. Margin note: it wants Might, Bob, not Intellect. And above the last line: the Dragoons knew a trick to it. Look in their cave.')}])

_deco('dragoon_bones', [85.4, 86.4], 'Corpse16', title=T('dragoon_t', "A dragoon's bones"),
      effects=[{'qbit': 150048},
               {'text': T('s_dragoon', "A rider's skeleton in rusted mail, a scrap clutched in the hand. It reads: They said ride it first and ask later. Wrong order. One more thing for whoever finds this: the blade in the stone comes easier to a firm grip. Might 30 will do if you brace a boot against the stone.")}])
_deco('dragoon_banner', [86.6, 82.4], 'fla3__01', title=T('dragoon_flag_t', 'A torn banner'),
      effects=[{'text': T('s_dragoon_flag', 'A rearing wyrm on a torn field. The motto reads: Mount first. The stable below the hill is older than the camp, and bigger than it ought to be.')}])

_deco('sword_glint', [73.5, 99.4], 'dec10', hidden=True)
for _nm, _tm in (('load', 'load'), ('now', 'timer')):
    _e = {'id': 'evt:sword_glint_%s' % _nm, 'trigger': _tm, 'condition': {'qbit': 150047}, 'effects': [{'show': ['thing:sword_glint']}]}
    if _tm == 'timer': _e['every'] = 3
    S['events'].append(_e)

_deco('sword_stone', [73.5, 100.9], 'rock65', title=T('sword_t', 'A sword in a stone'),
      condition={'all': [{'not': {'qbit': 150049}},
                         {'any': [{'stat': {'name': 'ActualMight', 'at_least': 40}},
                                  {'all': [{'qbit': 150048}, {'stat': {'name': 'ActualMight', 'at_least': 30}}]}]}]},
      else_effects=[{'text': T('s_sword_no', 'A sword stands in the stone to the crossguard. You pull until your face goes red. A passing sheep looks at you with pity. The sword does not move. It wants Might 40, at the very least.')}],
      effects=[{'qbit': 150049}, {'give_item': 15}, {'hide': ['thing:sword_stone']}, {'show': ['thing:sword_empty']},
               {'text': T('s_sword_yes', 'The blade slides out as if it had been waiting. On the pommel one word: IRONFIST. Under it in small letters: if found, return to the owner. Someone is going to want to hear of this.')}])
_deco('sword_empty', [73.5, 100.9], 'rock65', title=T('sword_empty_t', 'An empty stone'), hidden=True,
      effects=[{'text': T('s_sword_empty', 'A slot in the stone, worn smooth. The stepped hill feels a little less like a riddle now.')}])
S['events'].append({'id': 'evt:sword_taken_load', 'trigger': 'load', 'condition': {'qbit': 150049},
                    'effects': [{'hide': ['thing:sword_stone']}, {'show': ['thing:sword_empty']}]})

# the cellar hatch of the Unsworn hold leads down into the hideout (map 9683)
S['structures'].append({'id': 'thing:hide_hatch', 'kind': 'hatch', 'at': [90.5, 75.5], 'size': [512, 512], 'turn': 0,
                        'form': 'wedge', 'textures': {'shell': 'gset07'}, 'title': T('m_hide', 'The Unsworn Hideout'), 'hint': T('hide_hint', 'A cellar hatch, swept clean of dust'),
                        'mouth': {'width': 192, 'height': 160},
                        'into': {'map': 'unsworn_hideout.blv', 'at': [0, -144, 1], 'facing': 512}})

# 0.4.2 an ordinary tree with a scroll in its fork (an Easter egg: Meteor Shower, as in the old Castle Ironfist)
_deco('scroll_tree', [78.0, 95.0], '6tree03', title=T('tree_t', 'An old tree'),
      condition={'not': {'qbit': 150058}},
      effects=[{'qbit': 150058}, {'give_item': 308},
               {'text': T('s_tree_yes', 'Something is wedged in the fork of the tree. A scroll, a little damp, marked with a falling star. Finders keepers.')}],
      else_effects=[{'text': T('s_tree_no', 'Just a tree. Quite a good one.')}])

# 0.4.3 placement audit: nothing inside a tent, nothing touching a tent wall, no tree against a building
for _x in S['structures']:
    if _x['id'] == 'thing:fall_chest': _x['at'] = [52.6, 51.2]
    if _x['id'] == 'thing:camp_grow_3': _x['at'] = [67.0, 52.7]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build50.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'heroes50.py'), encoding='utf-8').read())
