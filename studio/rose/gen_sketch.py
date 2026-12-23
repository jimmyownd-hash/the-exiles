#!/usr/bin/env python3
"""Writes sketch.yml of the Rosewood (chapter 2, Lady Lamanda's country). Land: land.py."""
import json, math, os, sys, yaml, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import land
exec(open(HERE + '/../ch2lib/sketchlib.py', encoding='utf-8').read())
TX, TY = land.TREE; GX, GY = land.GLADE; IX, IY = land.ISLE; L_ = land.LANES
S['ground'] = [{'material': 'grass', 'polygon': ALL}, {'material': 'dirt', 'steeper_than': 520, 'polygon': ALL}, trodden(TX, TY + .6, 3.0, 'the city'), trodden(30.5, 88.5, 6.4, 'the clearing of stumps'), trodden(28.4, 60, 2.4, 'the gully')]
def lane(k, a=0, b=None): q = land.curve(L_[k][0], 3); return q[a:b]
road('south', lane(0, 2)); road('main', lane(1)); road('east', lane(2)[:16]); road('shore', lane(2)[15:]); road('mill', lane(3)); road('gully', lane(4)[:13]); road('gully2', lane(4)[12:]); road('lake1', lane(5)); road('lake2', lane(6)); road('up', lane(7)); road('isle', [(90.4, 38.6), (92, 36.6)])
S['roads'] = R; S['points'] = [{'id': 'entrance:start', 'at': [62, 106], 'facing': 'n'}]; S['areas'] = []
# ---------------------------------------------------------------- the south way
w('palecap', [60.4, 103.6], 270); w('palecap', [63.8, 103.4], 200); sign('sign_s', [63.4, 105.2], [('Gateway', '门户镇', 's'), ('The great tree', '大树', 'n')])
G = dict(folk=201, grove=261)
actor('guard_1', 247, [60.8, 102.0], group=G['folk'], hostile=False); actor('guard_2', 247, [62.6, 101.8], group=G['folk'], hostile=False)
st('wood_board', 'sign', at=[62.6, 92.8], height=176, width=190, board_height=112, textures={'board': 'sign22', 'wall': 'bmplnk'}, **say('A leaf nailed to a post', '钉在木桩上的叶子', 'THE WOOD TURNS. If you know where you are going, you will not get there. Start with the smallest. L.', '林子会转弯。知道自己要去哪儿的人，是到不了的。从最小的开始。拉'))
# ---------------------------------------------------------------- the turning glade: four toadstools, smallest first
for k, (at, p, l) in enumerate((([61.6, 84.6], 'giantcap', 0), ([58.2, 84.4], 'palecap', 40), ([61.8, 81.2], 'palecap', 200), ([58.6, 81.4], 'giantcap', 120)), 1): pass
SH = (([58.0, 84.8], 96, 1), ([62.4, 84.4], 150, 2), ([58.2, 81.0], 220, 3), ([61.9, 81.0], 300, 4))
for at, h, k in SH: st('glade_%d' % k, 'platform', at=at, size=[(60, 74, 88, 104)[k - 1]] * 2, height=h, turn=(20, 65, 35, 10)[k - 1], textures={'wall': 'gset07', 'top': 'gset07'}, **call('A mossy stone', '长苔的石头', 'if rose_stone then rose_stone(%d) end' % k))
w('giantcap', [60.0, 86.4], 270, **call('A giant toadstool', '巨大的毒蘑菇', 'if rose_look then rose_look(1) end')); w('palecap', [63.6, 82.6], 180)
# ---------------------------------------------------------------- the city round the tree
w('greattree', [TX, TY], 270, **call('The great tree', '参天大树', 'if rose_look then rose_look(2) end'))
HS = [('A house in a mushroom', '蘑菇屋', "It smells of soup. The door is as high as your belt, and somebody has written on it: BIGGER ON THE INSIDE. It is not.", '飘着一股汤味。门只到你们的腰那么高，门上写着：里面大得很。其实不大。'), ('A house in a mushroom', '蘑菇屋', 'The roof is being repainted. White spots, by hand, one at a time. The painter has an opinion about every one of them.', '屋顶正在重新上漆。白点子得一个一个用手画，漆匠对每一个都有意见。'),
      ('A house in a mushroom', '蘑菇屋', 'A line of very small boots stands before the door. One pair is still walking.', '门口排着一溜小小的靴子。有一双还在自己走。'), ('A house in a mushroom', '蘑菇屋', "TO LET, it says. 'It was not to let yesterday,' says the owner, coming home.", '门上写着：招租。“昨天可没说招租。”刚到家的主人说。'),
      ('A house in a mushroom', '蘑菇屋', 'It has grown since the spring. The people inside have started a second storey.', '开春以来它又长高了。里头的人已经在盖第二层了。'), ('A house in a mushroom', '蘑菇屋', 'After rain it is moved a little to the left. Nobody admits to moving it.', '每回下过雨，它都会往左挪一点。谁也不承认是自己挪的。'), ('A house in a mushroom', '蘑菇屋', 'Somebody is practising the flute inside, or somebody is being very unkind to a duck.', '里头有人在练笛子，要不就是有人在欺负鸭子。')]
for k, a in enumerate((18, 62, 128, 162, 205, 248, 318)):
    r = 6.5 + .5 * math.sin(k * 2.1); at = [round(TX + r * math.cos(math.radians(a)), 2), round(TY + r * math.sin(math.radians(a)), 2)]; w('mushhouse', at, (180 - a) % 360, **say(*HS[k]))
for k, (a, r) in enumerate(((40, 8.2), (145, 8.4), (185, 8.6), (228, 8.0), (290, 7.4), (340, 8.3))): w('giantcap' if k % 2 else 'palecap', [round(TX + r * math.cos(math.radians(a)), 2), round(TY + r * math.sin(math.radians(a)), 2)], a)
actor('rowan', 517, [54.5, 57.6], group=G['grove'], npc=7146, hostile=False)
for k, (m, at) in enumerate(((247, [57.4, 57.8]), (517, [50.6, 58.4]), (248, [57.6, 52.0]), (247, [49.6, 53.6]), (517, [58.4, 55.6]), (247, [52.2, 60.0])), 1): actor('elf_%d' % k, m, at, group=G['folk'], hostile=False)
for k, at in enumerate(([55.8, 58.6], [52.4, 58.6], [56.6, 59.6]), 1): actor('sprite_home_%d' % k, 244, at, group=238, npc=7151, hostile=False, hidden=True)
for k in range(11): a = 2 * math.pi * k / 11; deco('ring_%d' % k, [round(56.4 + 1.0 * math.cos(a), 2), round(60.0 + 1.0 * math.sin(a), 2)], ('mushrm01', 'mushrm02', 'mushrm03')[k % 3], **call('A ring of mushrooms', '蘑菇圈', 'if rose_ring then rose_ring() end'))
# ---------------------------------------------------------------- the lake, the white bridge, the summer house
for k, (a, b) in enumerate((((79.4, 51.6), (84.8, 45.4)), ((84.8, 45.4), (90.3, 39.1)))): st('white_bridge_%d' % k, 'bridge', line=[list(a), list(b)], width=320, height=(400 if k == 0 else 400), kerb=52, piers=4, textures={'deck': 'RblBW', 'side': 'stcplan'}, title=T('The white bridge', '白桥')) if False else None
st('white_bridge', 'bridge', line=[[79.2, 51.8], [90.4, 39.0]], width=320, rise=176, kerb=52, piers=8, textures={'deck': 'RblBW', 'side': 'stcplan'}, title=T('The white bridge', '白桥'))
w('whitetower', [IX + .4, IY - 1.0], 270, **call('A white tower', '白塔', 'if rose_look then rose_look(3) end')); actor('unicorn', 109, [IX - 1.6, IY - .6], group=G['folk'], hostile=False); actor('unicorn2', 109, [IX + 2.0, IY + .6], group=G['folk'], hostile=False)
st('isle_bench', 'platform', at=[IX - 1.2, IY + 1.6], size=[176, 56], height=40, textures={'wall': 'stcplan', 'top': 'RblBW'}, turn=60, title=T('A white bench', '白石长凳')); chest('isle_chest', [IX + 2.6, IY - 1.6], 5, 3)
w('upboat', [70.6, 47.0], 30); w('fishrack', [71.6, 46.2], 200); team(214, 'shore', [68.8, 44.0], [(532, 0, 0), (532, .7, 1.0), (228, -.6, .8), (228, .5, -.8)])
# ---------------------------------------------------------------- the white basins
st('basin_top', 'platform', at=[30.0, 26.6], size=[112, 112], height=88, turn=45, textures={'wall': 'stcplan', 'top': 'RblBW'}, **call('A white bowl', '白石碗', 'if rose_pool then rose_pool() end'))
st('basin_board', 'sign', at=[44.6, 42.4], height=170, width=176, board_height=96, textures={'board': 'sign22', 'wall': 'bmplnk'}, **say('A board by the path', '路边的牌子', 'THE WHITE BASINS. Six baths, each a little warmer. The Lady bathes in the top one. Do not look up.', '白石池。一共六池，一池比一池暖。最上面那池是女士的。请勿抬头。'))
team(215, 'basins', [35.6, 40.6], [(517, 0, 0), (518, .8, .4)]); chest('basin_chest', [26.6, 25.2], 4, 3)
# ---------------------------------------------------------------- the sawmill
w('sawmill', [30.4, 87.4], 270, **call('The sawmill', '锯木厂', 'if rose_look then rose_look(4) end')); w('logstack', [27.4, 90.2], 0); w('logstack', [26.8, 88.8], 90); w('sawbuck', [32.6, 90.6], 40); w('plankpile', [33.8, 88.2], 20); w('plankpile', [33.4, 86.6], 90); w('leanto', [27.6, 85.0], 300); w('bedroll', [28.8, 85.4], 0); w('loot', [26.6, 86.6], 0); fire('mill_fire', [30.6, 90.6]); w('orecart', [31.6, 84.4], 200)
actor('grist', 540, [31.0, 89.4], group=224, npc=7157, hostile=False)
for k, (m, at) in enumerate(((539, [28.6, 89.6]), (538, [33.0, 89.6]), (538, [29.4, 84.6]), (539, [34.4, 90.4]), (592, [27.8, 87.6])), 1): actor('cutter_%d' % k, m, at, group=224, hostile=False)
_r = random.Random(5); _st = []
for k in range(300):
    a, r = _r.uniform(0, 6.283), _r.uniform(3.6, 7.6); p = [round(30.5 + r * math.cos(a), 2), round(88.5 + r * math.sin(a), 2)]
    if any(math.dist(p, q) < 1.15 for q in _st) or any(math.dist(p, s['at']) < .9 for s in S['structures'] if 'at' in s) or min(math.dist(p, q) for q in R[4]['line'] if True) < 1.1: continue
    _st.append(p); w('stump', p, _r.randrange(360), **(say('A stump', '树桩', 'Two hundred and four rings, and one from this summer that is not finished.', '两百零四圈年轮，外加今年夏天没长完的一圈。') if len(_st) == 1 else {}))
    if len(_st) >= 16: break
# ---------------------------------------------------------------- the gully, the heights
for at, l in (([27.0, 58.4], 0), ([29.8, 61.4], 40)): w('snest', at, l)
team(212, 'spin', [28.0, 60.2], [(636, 0, 0), (635, 1.2, .4), (635, -1.0, .8), (635, .4, -1.2), (636, -1.0, -.8)]); chest('gully_chest', [26.4, 60.8], 4, 3); team(213, 'spin2', [31.2, 54.2], [(635, 0, 0), (635, .9, -.4)])
for k in range(7): a = 2 * math.pi * k / 7; st('stone_%d' % k, 'platform', at=[round(96 + 2.3 * math.cos(a), 2), round(76 + 2.3 * math.sin(a), 2)], size=[96, 64], turn=round((90 - math.degrees(a)) / 5) * 5 % 180, height=(260, 210, 288, 236, 190, 272, 224)[k], textures={'wall': 'gset07', 'top': 'gset07'}, title=T('A druid stone', '德鲁伊立石'))
team(216, 'heights', [96.2, 76.0], [(518, 0, 0), (517, 1.0, .4), (517, -.9, -.5), (109, .2, 1.3)]); chest('heights_chest', [98.8, 78.0], 4, 3); team(217, 'eastwolves', [79.6, 77.0], [(86, 0, 0), (85, .7, -.6), (87, -.5, .8)]); team(218, 'gogs', [90.4, 83.4], [(556, 0, 0), (557, .8, .3)])
st('gazebo', 'building', at=[96.5, 59.5], size=[1, 1], facing='s', textures=RBL, windows='none', door='none', title=T('A gazebo', '凉亭'), parts=[{'id': 'roof', 'shape': 'round', 'at': [256, 256], 'radius': 200, 'sides': 8, 'wall_height': 208, 'posts': 20, 'roof': 'cone', 'roof_height': 160, 'eaves': 32, 'textures': {'post': 'WHTRIM', 'trim': 'WHTRIM', 'roof': 'plruf01'}, 'title': T('A gazebo', '凉亭'), 'effects': [{'lua': 'if rose_look then rose_look(5) end'}]}])
# ---------------------------------------------------------------- small things; what grows
DOORS = [([54, 57.0], [54, 59])]
exec(open(HERE + '/../ch2lib/yardlib.py', encoding='utf-8').read())
garden(50.0, 60.6, .6, .5, 'e', VEG, 'screen'); garden(59.6, 58.4, .5, .5, 'w', FL + VEG, 'screen'); lay('loom', [51.2, 51.6], 30, .26, title=T('A loom', '织机')); lay('chimes', [57.2, 54.0], 0, .2, **say('Chimes', '风铃', 'They ring when somebody tells a lie. They are ringing.', '有人撒谎，它就会响。这会儿正响着。')); lay('washline', [49.0, 57.4], 180, .26, **say('Washing', '晾着的衣服', 'Eleven shirts for somebody a hand high, and one for somebody who has let himself go.', '十一件巴掌大的小衬衫，还有一件是给一个长胖了的。'))
lay('bedroll', [51.4, 50.6], 0, .2); lay('counter', [57.8, 60.6], 90, .32, **say('A stall', '货摊', 'Dew by the drop. Shadows, second-hand. Change given in acorns.', '露水论滴卖。二手影子。找零用橡果。')); lay('stool', [55.2, 60.8], 0, .1); lay('smalltable', [54.8, 61.2], 0, .16)
print('lost', _lost)
exec(open(HERE + '/../ch2lib/hostlib.py', encoding='utf-8').read()); exec(open(HERE + '/host.py', encoding='utf-8').read())
CLEAR = [(TX, TY, 9.2), (GX, GY, 3.6), (30.5, 88.5, 8.4), (IX, IY, 2.6), (28.4, 60, 2.6), (96, 76, 3.4), (97, 60, 1.6), (62, 106, 1.8), (30, 26.6, 1.2)] + [(c[0], c[1], a + .8) for c, a, b, h in land.POOLS] + HOST_CLEAR
exec(open(HERE + '/../ch2lib/plantlib.py', encoding='utf-8').read())
RED = {'6tree03': 30, '6tree04': 40, '6tree05': 2}; FRAME = _P([(18, 18), (110, 18), (110, 110), (18, 110)]); LK = _P(land.SHORE)
def cells(g, step=15): return [g.intersection(_P([(x, y), (x + step, y), (x + step, y + step), (x, y + step)])) for x in range(18, 110, step) for y in range(18, 110, step)]
for k, g in enumerate(cells(FRAME.difference(LK))): grow('red%d' % k, RED, .40, 1.15, g, steep=True); grow('caps%d' % k, {'mushrm01': 1, 'mushrm02': 1, 'mushrm03': 1}, .06, .9, g)
grow('isle', RED, .20, 1.3, _Pt(IX, IY).buffer(5.4)); grow('rush', {'rush03': 1}, 1.1, .5, _wat.buffer(.9).difference(_wat).intersection(LK.buffer(3)), no=False)
if not _FIRST:
    _r = random.Random(8); _n = 0
    for k in range(700):   # tall caps along the lanes, where the wood is oldest
        q = R[_r.randrange(len(R) - 1)]['line']; p = q[_r.randrange(len(q))]; at = [round(p[0] + _r.choice((-1, 1)) * _r.uniform(1.0, 1.9), 2), round(p[1] + _r.choice((-1, 1)) * _r.uniform(1.0, 1.9), 2)]
        if math.dist(at, land.TREE) < 10 or math.dist(at, land.GLADE) < 4 or math.dist(at, (30.5, 88.5)) < 9 or not free(at, .34, tilt=130) or _wat.distance(_P3(at)) < 1: continue
        w(('giantcap', 'palecap', 'palecap')[_n % 3], at, _r.randrange(360)); _busy = _busy.union(_P3(at).buffer(3)); _n += 1
        if _n >= 26: break
    print('caps', _n)
finish(sys.argv[1] if len(sys.argv) > 1 else 'sketch.yml')
