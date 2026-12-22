#!/usr/bin/env python3
"""Writes sketch.yml of Pillar Pass (the_exiles, chapter 1) from the design below.
Cells: x east, y south, 0..128. Heights are map units. Run: python3 gen_sketch.py && oymap fmt . && oymap validate ."""
import math, yaml, sys, os

GATE, CAMP, SHELF, VALLEY = 2880, 1408, 2048, 400
COURT, YARD, RING = 1632, 1536, 1280
TARN_W, POOL_W, STREAM_W = 1984, 1344, 336

# ---------------------------------------------------------------- land
def lerp_profile(pts, t):
    if t <= pts[0][0]: return pts[0][1]
    for (a, ha), (b, hb) in zip(pts, pts[1:]):
        if t <= b:
            return ha + (hb - ha) * (t - a) / (b - a)
    return pts[-1][1]

# East-west cross-sections of the land at chosen rows (y: [(x, height), ...]); between rows the land is interpolated.
SECTIONS = {
    0:   [(0, 5400), (128, 5400)],
    16:  [(0, 5000), (40, 4800), (60, 4500), (62, 4300), (66, 4300), (68, 4500), (90, 4800), (128, 5000)],
    24:  [(0, 4600), (30, 4200), (52, 3800), (58, 3200), (60, GATE), (68, GATE), (70, 3200), (76, 3800), (100, 4200), (128, 4400)],
    31:  [(0, 4400), (26, 3900), (40, 3300), (54, 3000), (58, GATE), (70, GATE), (74, 3000), (84, 3200), (100, 3900), (128, 4200)],
    39:  [(0, 4200), (24, 3700), (30, 2700), (32, 2250), (44, 2150), (52, 2200), (58, 2250), (64, 2180), (72, 2300),
          (80, 2400), (86, 2500), (92, 2300), (100, 3300), (128, 4000)],
    47:  [(0, 4200), (24, 3600), (29, 2600), (31, SHELF), (45, SHELF), (46, CAMP), (76, CAMP), (80, 1700), (86, 2400),
          (90, 2000), (98, 3000), (128, 3900)],
    56:  [(0, 4100), (24, 3500), (29, 2500), (31, SHELF), (45, SHELF), (46, CAMP), (76, CAMP), (80, 1500), (84, 1800),
          (88, 2300), (92, 1900), (100, 2900), (128, 3800)],
    61:  [(0, 4000), (24, 3300), (30, 2300), (38, 1800), (44, 1500), (48, 1350), (54, CAMP), (73, CAMP), (78, 1300),
          (84, 1700), (88, 2100), (92, 1700), (100, 2700), (128, 3700)],
    67:  [(0, 3900), (24, 3100), (32, 1900), (38, 900), (42, 450), (79, 450), (84, 1300), (87, 2000), (92, 1500),
          (98, 700), (102, 140), (106, 0), (128, 0)],
    74:  [(0, 3800), (22, 2900), (30, 1500), (36, 700), (38, 560), (46, 520), (49, VALLEY), (60, 520), (84, 560), (86, 1500), (90, 1300), (96, 500), (101, 100), (105, 0), (128, 0)],
    86:  [(0, 3700), (20, 2800), (25, 900), (28, 560), (38, 420), (84, VALLEY), (88, 700), (92, 1100), (97, 400), (101, 90), (105, 0), (128, 0)],
    98:  [(0, 3600), (20, 2700), (25, 800), (30, 520), (38, VALLEY), (84, VALLEY), (88, 800), (94, 500), (100, 90), (104, 0), (128, 0)],
    104: [(0, 3600), (20, 2700), (30, 1000), (40, 300), (80, 300), (92, 250), (100, 60), (105, 0), (128, 0)],
    108: [(0, 3600), (22, 2000), (28, 500), (34, 60), (100, 60), (104, 0), (128, 0)],
    112: [(0, 2600), (24, 600), (30, 0), (128, 0)],
    128: [(0, 0), (128, 0)],
}
_ROWS = sorted(SECTIONS)

def land(x, y):
    y = max(0, min(128, y))
    for a, b in zip(_ROWS, _ROWS[1:]):
        if y <= b:
            ha, hb = lerp_profile(SECTIONS[a], x), lerp_profile(SECTIONS[b], x)
            return ha + (hb - ha) * (y - a) / (b - a)
    return lerp_profile(SECTIONS[128], x)

def grid_rows():
    return [[int(round(land(4 * i + 2, 4 * j + 2) / 32)) for i in range(32)] for j in range(32)]

S = {'format': 0, 'grid': 512, 'map_cells': 128}
S['notes'] = ("Pillar Pass, the first year after the exile. A bowl of mountains: the shut gate in a defile high in the north, "
              "a switchback road down to the exiles' camp on its plateau, a tarn on the west shelf that falls in two falls "
              "to the valley's stream, a ridge and a ravine in the east, the quiet valley in the south. Written by gen_sketch.py.")
S['frame'] = {
    'playable': [20, 20, 88, 88],
    'rim': [
        {'side': 'north', 'form': 'ridge', 'height': [5000, 6400], 'floor': 4400, 'crest': 8, 'roughness': 110,
         'notes': 'The Varnal side: the highest wall, the gate\'s defile runs into it.'},
        {'side': 'east', 'span': [0, 58], 'form': 'ridge', 'height': [4200, 5400], 'floor': 3300, 'crest': 10, 'roughness': 100},
        {'side': 'east', 'span': [58, 128], 'form': 'level', 'height': 0, 'meet': 6,
         'notes': 'The sea: the island of Gateway, the south-east lobe where Ironfist first set foot.'},
        {'side': 'south', 'form': 'level', 'height': 0, 'meet': 6, 'notes': 'The sea.'},
        {'side': 'west', 'span': [0, 40], 'form': 'ridge', 'height': [4300, 5600], 'floor': 3500, 'crest': 10, 'roughness': 100},
        {'side': 'west', 'span': [40, 54], 'form': 'level', 'height': [2100, 2500], 'meet': 6,
         'notes': 'The saddle: the way north-west through the forest to the heart of the island.'},
        {'side': 'west', 'span': [54, 128], 'form': 'ridge', 'height': [3000, 4200], 'floor': 2600, 'crest': 10, 'roughness': 100},
    ],
    'edge': {'north': 5200, 'east': 0, 'south': 0, 'west': 3200},
}

H = {}
H['grid'] = {'step': 4, 'unit': 32, 'rows': grid_rows()}
H['terraces'] = [
    {'polygon': [[20, 44], [30, 44], [31, 46], [31, 50], [20, 50]], 'height': 2240, 'slope': 2,
     'notes': 'The saddle west of the tarn shelf: from here the forest falls away toward the heart of the island.'},
    {'polygon': [[60, 25], [68, 25], [70, 27], [70, 30], [67, 32], [61, 32], [58, 30], [58, 27]], 'height': GATE, 'slope': 2,
     'notes': 'The gate terrace: the arrival glimmer and the messenger\'s pillar.'},
    {'polygon': [[47, 48], [54, 47], [74, 47], [76, 50], [76, 58], [73, 61], [55, 61], [52, 58], [47, 58]], 'height': CAMP,
     'slope': 1, 'notes': 'The camp plateau and the pool bench west of it.'},
    {'polygon': [[31, 40], [42, 40], [45, 43], [45, 56], [31, 56]], 'height': SHELF, 'slope': 2,
     'notes': 'The tarn shelf on the west slopes.'},
    {'polygon': [[66, 78], [76, 78], [76, 87], [66, 87]], 'height': VALLEY, 'slope': 2,
     'notes': 'The building site: a level patch among the downs.'},
    {'polygon': [[54, 75], [60, 75], [60, 80], [54, 80]], 'height': VALLEY, 'slope': 2, 'notes': "The peasant's yard."},
    {'polygon': [[76, 91], [80, 90], [82, 93], [79, 96], [76, 95]], 'height': 208, 'slope': 3,
     'notes': 'The hidden dell: a hollow among the east downs, herbs and a chest.'},
    # The camp in levels (after the plateau, so these win): the lord's court up where the road comes in, the store
    # yard on a dry rise to the west, the drill ring sunk a step in the east, and the commons in the middle.
    {'polygon': [[59.5, 46.6], [68.5, 46.6], [69, 51], [59, 51]], 'height': COURT, 'slope': 1.5,
     'notes': "The lord's court: the lord's tent and his banner over the commons, where the pass road arrives."},
    {'polygon': [[51.8, 49.6], [57.8, 49.6], [57.8, 56.4], [51.8, 56.4]], 'height': YARD, 'slope': 1,
     'notes': 'The store yard on a dry rise: the supply tent, the wagon, sacks and casks.'},
    {'polygon': [[70.6, 54.6], [75, 54.6], [75, 58.6], [70.6, 58.6]], 'height': RING, 'slope': 1,
     'notes': 'The drill ring, trodden a step down into the plateau.'},
]
H['cuts'] = [
    {'polygon': [[62, 17], [66, 17], [66, 25], [62, 25]], 'floor': GATE, 'open': [2], 'slope': 0,
     'notes': 'The defile: the narrow pass of the first letter. The gate stands in it; a wall no one can see closes it.'},
    {'polygon': [[47, 63], [52, 63], [52, 74], [47, 74]], 'floor': 560, 'open': [2], 'slope': 2,
     'notes': 'The gorge south-west of the camp: seen from the plateau edge, reached from the valley; a dead end in the north.'},
    {'polygon': [[80, 61], [84, 61], [84, 73], [80, 73]], 'floor': 448, 'open': [2], 'slope': 2,
     'notes': 'The ravine under the east ridge, open to the valley in the south; a dead end in the north.'},
]
# No cliffs: the scarps round the plateau are the land's own slopes (a cliff left a sheer break that the party
# could drop into and not climb out of, and the land under the old falls did not meet the models).
H['cliffs'] = []
H['ridges'] = [
    {'line': [[86, 40], [88, 46], [88, 56], [87, 66], [86, 74]], 'height': [2500, 2400, 2300, 2000, 1500], 'width': 2,
     'slope': 5, 'notes': 'The east ridge.'},
    {'line': [[68, 89], [73, 88], [78, 87.5], [83, 88.5]], 'height': [720, 880, 820, 960], 'width': 1, 'slope': 3,
     'notes': 'The long rise across the valley: the dell lies hidden behind it.'},
    {'line': [[39, 71], [41, 76], [43, 80]], 'height': [800, 950, 700], 'width': 1, 'slope': 3,
     'notes': 'The spine of the west downs, up to the outcrop.'},
]
H['peaks'] = [
    {'polygon': [[78, 44], [80, 44], [80, 46], [78, 46]], 'count': 1, 'height': 2080, 'radius': 3, 'profile': 'round',
     'width': 2, 'seed': 3, 'notes': 'The lookout crag over the camp.'},
    {'polygon': [[29, 35], [31, 35], [31, 37], [29, 37]], 'count': 1, 'height': 2720, 'radius': 4, 'profile': 'round',
     'width': 2, 'seed': 5, 'notes': 'The west crag over the tarn: the west boundary point.'},
    {'polygon': [[26, 88], [37, 88], [37, 101], [26, 101]], 'count': 9, 'rise': [120, 340], 'radius': [3, 4],
     'profile': 'cone', 'spacing': 2.5, 'seed': 11, 'notes': 'The rock field: needles and knolls.'},
    {'polygon': [[69, 96], [71, 96], [71, 98], [69, 98]], 'count': 1, 'height': 640, 'radius': 3, 'profile': 'round',
     'width': 2, 'seed': 2, 'notes': 'The lone oak hill: the south boundary point.'},
]
H['peaks'] += [
    {'polygon': [[22, 22], [54, 22], [54, 36], [28, 36], [28, 60], [22, 60]], 'count': 14, 'rise': [250, 900],
     'radius': [3, 5], 'profile': 'cone', 'spacing': 4, 'seed': 21, 'notes': 'Crags of the north-west upland.'},
    {'polygon': [[74, 22], [106, 22], [106, 62], [94, 62], [94, 36], [74, 36]], 'count': 16, 'rise': [250, 900],
     'radius': [3, 5], 'profile': 'cone', 'spacing': 4, 'seed': 22, 'notes': 'Crags of the north-east upland.'},
    {'polygon': [[22, 62], [30, 62], [26, 84], [22, 84]], 'count': 5, 'rise': [200, 700], 'radius': [3, 4],
     'profile': 'cone', 'spacing': 4, 'seed': 23},
    {'polygon': [[90, 64], [95, 64], [95, 80], [90, 80]], 'count': 3, 'rise': [200, 500], 'radius': [3, 4],
     'profile': 'round', 'spacing': 4, 'seed': 24, 'notes': 'Knolls on the coastal ridge.'},
]
H['peaks'] += [
    {'polygon': [[95, 31], [97, 31], [97, 33], [95, 33]], 'count': 1, 'height': 3500, 'radius': 5, 'profile': 'round',
     'width': 2, 'seed': 41, 'notes': 'The north-east beacon crag: a landmark seen from the camp.'},
    {'polygon': [[89, 73], [92, 73], [92, 76], [89, 76]], 'count': 1, 'rise': [850, 950], 'radius': [4, 5],
     'profile': 'cone', 'seed': 42, 'notes': 'The crag over the cave.'},
]
H['peaks'] += [
    {'polygon': [[38, 77], [46, 77], [45, 84], [40, 86], [38, 83]], 'count': 2, 'rise': [450, 750], 'radius': [6, 7],
     'profile': 'round', 'spacing': 4, 'seed': 31, 'notes': 'The west downs.'},
    {'polygon': [[39, 72], [41, 72], [41, 74], [39, 74]], 'count': 1, 'height': 1150, 'radius': 4, 'profile': 'round',
     'width': 1, 'seed': 32, 'notes': 'The outcrop: a knob of rock over the west downs; a chest on top.'},
    {'polygon': [[59, 98], [67, 98], [67, 104], [58, 104]], 'count': 2, 'rise': [380, 650], 'radius': [6, 7],
     'profile': 'round', 'spacing': 4, 'seed': 33, 'notes': 'The south downs.'},
    {'polygon': [[82, 86], [85, 86], [85, 92], [82, 92]], 'count': 1, 'rise': [550, 700], 'radius': [6, 7],
     'profile': 'round', 'seed': 35, 'notes': 'The east downs, between the cave and the dell.'},
    {'polygon': [[54, 82], [58, 82], [58, 86], [54, 86]], 'count': 1, 'rise': [300, 380], 'radius': [4, 5],
     'profile': 'round', 'seed': 36, 'notes': 'A knoll between the stream and the valley path.'},
]
H['rough'] = [
    {'polygon': [[40, 68], [82, 68], [84, 100], [44, 104], [38, 90]], 'amount': 70, 'scale': 6, 'seed': 7,
     'notes': 'The valley floor is never quite level.'},
    {'polygon': [[22, 22], [56, 22], [56, 40], [30, 40], [30, 60], [22, 60]], 'amount': 70, 'scale': 4, 'seed': 8},
    {'polygon': [[72, 22], [106, 22], [106, 60], [90, 60], [90, 40], [72, 40]], 'amount': 70, 'scale': 4, 'seed': 9},
]
# 0.5.0 the mountain: a flat-topped mesa over the sea in the south-east, the seat of a castle to be (the shape of the hill
# Castle Ironfist stands on), with one ramp up from the downs, and a stepped round hill of rings beside it.
H['terraces'] += [
    {'polygon': [[95.2, 103.0], [94.2, 106.1], [91.6, 107.9], [88.4, 107.9], [85.8, 106.1], [84.8, 103.0], [85.8, 99.9], [88.4, 98.1], [91.6, 98.1], [94.2, 99.9]], 'height': 2080, 'slope': 2.2, 'notes': 'The mesa: a flat-topped mountain over the sea; a castle will stand here one day.'},
]
H['terraces'] += [
    {'polygon': [[78.5, 100.0], [77.5, 102.9], [75.0, 104.8], [72.0, 104.8], [69.5, 102.9], [68.5, 100.0], [69.5, 97.1], [72.0, 95.2], [75.0, 95.2], [77.5, 97.1]], 'height': 560, 'slope': 1, 'notes': 'The stepped hill, ring 1.'},
    {'polygon': [[77.4, 100.0], [76.7, 102.3], [74.7, 103.7], [72.3, 103.7], [70.3, 102.3], [69.6, 100.0], [70.3, 97.7], [72.3, 96.3], [74.7, 96.3], [76.7, 97.7]], 'height': 760, 'slope': 1, 'notes': 'The stepped hill, ring 2.'},
    {'polygon': [[76.3, 100.0], [75.8, 101.6], [74.4, 102.7], [72.6, 102.7], [71.2, 101.6], [70.7, 100.0], [71.2, 98.4], [72.6, 97.3], [74.4, 97.3], [75.8, 98.4]], 'height': 960, 'slope': 1, 'notes': 'The stepped hill, ring 3.'},
    {'polygon': [[75.2, 100.0], [74.9, 101.0], [74.0, 101.6], [73.0, 101.6], [72.1, 101.0], [71.8, 100.0], [72.1, 99.0], [73.0, 98.4], [74.0, 98.4], [74.9, 99.0]], 'height': 1160, 'slope': 1, 'notes': 'The stepped hill, the top.'},
]
H['ridges'] += [
    {'line': [[78.5, 99.0], [81.0, 100.0], [83.0, 101.0], [85.0, 102.0], [86.8, 102.8]], 'height': [700, 1050, 1450, 1820, 2080], 'width': 2,
     'slope': 3, 'notes': 'The ramp up the mesa: the only easy way.'},
]
S['heights'] = H

S['water'] = {
    'bodies': [
        {'id': 'water:tarn', 'kind': 'lake', 'level': TARN_W,
         'polygon': [[35, 44], [40, 44], [41, 47], [41, 51], [39, 53], [35, 52]]},
        {'id': 'water:pool', 'kind': 'pond', 'level': POOL_W, 'polygon': [[48, 49], [52, 49], [52, 53], [48, 53]]},
        {'id': 'water:sea', 'kind': 'sea', 'level': 0,
         'polygon': [[107, 64], [128, 62], [128, 128], [0, 128], [0, 115], [14, 114], [24, 113], [33, 111], [42, 111],
                     [50, 110], [56, 109], [62, 108], [68, 109], [76, 110], [86, 110], [94, 109], [100, 107],
                     [103, 103], [104, 98], [101, 94], [101, 90], [103, 87], [105, 82], [104, 77], [105, 72], [106, 68]]},
        {'id': 'water:pond', 'kind': 'pond', 'level': STREAM_W,
         'polygon': [[44, 88], [56, 88], [58, 92], [56, 97], [46, 98], [42, 94]]},
    ],
    'rivers': [
        {'id': 'water:stream', 'line': [[49, 67], [51, 74], [51, 84], [50, 88]], 'width_cells': 2,
         'level': STREAM_W},
    ],
}
S['ground'] = [
    {'material': 'grass', 'polygon': [[0, 0], [128, 0], [128, 128], [0, 128]]},
    {'material': 'dirt', 'steeper_than': 460, 'polygon': [[0, 0], [128, 0], [128, 128], [0, 128]],
     'notes': 'Bare rock and earth on every steep face.'},
    # 0.3.1 regions: each part of the island has its own ground, so crossing one is felt underfoot.
    {'material': 'grass_meadow', 'polygon': [[42, 68], [84, 68], [84, 98], [76, 104], [46, 104], [38, 96], [38, 75]],
     'notes': 'The valley: bright meadow.'},
    {'material': 'grass_patchy', 'polygon': [[31, 40], [45, 40], [45, 56], [31, 56]], 'notes': 'The tarn shelf: upland turf.'},
    {'material': 'soil', 'polygon': [[33, 43], [43, 43], [43, 54], [33, 54]], 'notes': 'The marsh round the tarn.'},
    {'material': 'soil_stony', 'polygon': [[22, 22], [56, 22], [56, 29], [44, 33], [27, 35], [22, 30]], 'notes': 'The frozen north-west crags.'},
    {'material': 'soil_stony', 'polygon': [[72, 22], [106, 22], [106, 33], [97, 36], [79, 32], [72, 29]], 'notes': 'The frozen north-east crags.'},
    {'material': 'soil_stony', 'polygon': [[78, 38], [96, 38], [96, 62], [86, 64], [78, 58]], 'notes': 'The east ridge: stone and scree.'},
    {'material': 'dirt_cracked', 'polygon': [[76, 75], [93, 75], [93, 92], [81, 95], [76, 89]], 'notes': 'The dark foothills round the cave.'},
    {'material': 'dirt_cracked', 'polygon': [[24, 84], [46, 84], [46, 104], [24, 104]], 'notes': 'The rock field: dry, cracked earth.'},
    {'material': 'dirt_cracked', 'polygon': [[36, 69], [48, 69], [48, 86], [37, 86]], 'notes': 'The west downs.'},
    {'material': 'dirt', 'polygon': [[55, 48], [73, 48], [75, 51], [75, 57], [72, 60], [56, 60], [53, 57], [53, 51]],
     'notes': 'The trodden ground of the camp.'},
    {'material': 'dirt', 'polygon': [[60, 25], [68, 25], [70, 27], [70, 30], [67, 32], [61, 32], [58, 30], [58, 27]]},
    {'material': 'dirt', 'polygon': [[62, 17], [66, 17], [66, 25], [62, 25]]},
    {'material': 'sand', 'polygon': [[97, 62], [110, 62], [110, 114], [24, 114], [30, 105], [92, 103], [96, 96]],
     'notes': 'The beach along the island shore.'},
]
out = sys.argv[1] if len(sys.argv) > 1 else 'sketch.yml'
if os.environ.get('LAND_ONLY'):
    S['points'] = [{'id': 'entrance:glimmer', 'at': [64, 29], 'facing': 's'}]
    yaml.safe_dump(S, open(out, 'w'), sort_keys=False, default_flow_style=None, width=1000)
    sys.exit(0)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'things.py')).read())
yaml.safe_dump(S, open(out, 'w'), sort_keys=False, default_flow_style=None, width=1000)
