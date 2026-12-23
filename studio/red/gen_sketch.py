#!/usr/bin/env python3
"""Writes sketch.yml of the Red Gorge (chapter 2, Lord Slayer's country). Land: land.py."""
import json, math, os, sys, yaml, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import land
exec(open(HERE + '/../ch2lib/sketchlib.py', encoding='utf-8').read())
TX, TY = land.TOWN
S['ground'] = [{'material': 'dirt', 'polygon': ALL}, {'material': 'volcanic', 'polygon': circle(*land.CONE, 17, 24), 'notes': 'The black foot of the cone.'}, {'material': 'dirt', 'steeper_than': 460, 'polygon': ALL},
               trodden(TX, TY, 7.4, 'the town'), trodden(36, 40, 2.4, "the goblin king's court"), trodden(56, 100, 2.6, 'a camp'), trodden(80, 45.4, 2, 'the mine')]
road('north', [(58, 17), (58, 21), (55, 27), (52.5, 34), (50, 41), (47.8, 47), (49, 52), (52.5, 56)]); road('landing', [(59, 58.6), (63.6, 61), (66.8, 63.6), (68.4, 67.2), (66.6, 70.4), (63, 71.4)]); road('riverside', [(63, 71.4), (57, 69.5), (50, 68.4), (42.5, 72.5), (37.5, 80), (35.6, 87), (36, 91)])
road('rim', [(52.5, 34), (60, 34), (66, 32.4), (74, 27), (80, 24.5), (88, 24), (98, 32), (103, 38), (104, 50), (100, 58), (99, 66), (97, 74), (92, 80)]); road('cone', [(92, 80), (87.6, 84), (86.4, 88), (88.4, 90.8)])
road('west', [(50, 58), (48, 58), (44, 60), (40, 58), (36, 60), (31, 66), (27, 73), (27, 80)]); road('southwest', [(27, 73), (33, 78), (35, 88), (33, 97), (34, 104), (38, 108), (39.8, 104.4), (39.2, 99.6), (36.4, 95), (36, 91)]); road('southrim', [(92, 80), (84, 86), (74, 88), (64, 86), (56, 90), (51, 98), (54, 106)])
road('warrens', [(40, 58), (38, 50), (36, 42)]); road('warrens2', [(36, 40), (41, 35), (45, 30), (52, 29)])
S['roads'] = R; S['points'] = [{'id': 'entrance:start', 'at': [58, 21], 'facing': 's'}]; S['areas'] = []
# ---------------------------------------------------------------- the way in: the first look down
sign('sign_n', [56.6, 23.2], [('Gateway', '门户镇', 'n'), ('Stonefoot', '石脚寨', 's'), ('The rim road', '崖边路', 'e')])
w('warflag', [59.6, 25.0], 90); w('warflag', [53.4, 25.2], 90); w('beastskull', [48.4, 49.6], 90, **say('A very large skull', '巨大的头骨', "'It was a small one,' says the ogre beside it, every time, before anybody can ask.", '“这还是只小的。”旁边的食人魔每回都抢着说，也不等人问。'))
w('rockarch', [66.6, 32.2], 0, **call('A stone arch', '天然石拱', 'if red_look then red_look(1) end'))
# ---------------------------------------------------------------- Stonefoot
def segs(line, gaps, prop, c, tilt=56, **kw):
    out = []
    for a, b in zip(line, line[1:]):
        L = math.dist(a, b); n = max(1, round(L / .468)); ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        for k in range(n):
            t = (k + .5) / n; p = [round(a[0] + (b[0] - a[0]) * t, 2), round(a[1] + (b[1] - a[1]) * t, 2)]; zs = [hz(p[0] + ux * q, p[1] + uy * q) for q in (-.24, 0, .24)]
            if any(math.dist(p, g[:2]) < g[2] for g in gaps) or max(zs) - min(zs) > tilt: continue
            nx, ny = uy, -ux
            if nx * (p[0] - c[0]) + ny * (p[1] - c[1]) < 0: nx, ny = -nx, -ny
            out.append((p, round(math.degrees(math.atan2(-ny, nx)))))
    for k, (p, l) in enumerate(out): w(prop, p, l, **(kw if k == len(out) // 2 else {}))
_ring = [[round(TX + (8.3 + .3 * math.sin(3 * t)) * math.cos(t), 2), round(TY + (8.0 + .3 * math.cos(2 * t)) * math.sin(t), 2)] for t in np.linspace(0, 2 * math.pi, 25)]
segs(_ring, [(49, 52, 1.6), (48, 58.6, 1.5), (64, 60.8, 1.6)], 'palis', (TX, TY), **say('Sharpened logs', '削尖的木桩', "Lord Slayer's rule for a town: a fence so that nobody can leave the party early.", '斯雷尔领主建寨的规矩：围一圈栅栏，省得有人提前离席。'))
w('ogrehall', [58.4, 51.8], 270, **call("Lord Slayer's hall", '斯雷尔领主的大屋', 'if red_look then red_look(2) end'))
for at, l in (([51.4, 60.8], 30), ([53.6, 63.0], 60), ([57.4, 63.6], 95), ([60.8, 62.6], 130), ([62.6, 56.2], 190), ([52.2, 53.2], -40), ([62.4, 53.6], 215)): w('hidetent', at, l)
w('totem', [54.4, 56.4], 270, **say("Lord Slayer's totem", '斯雷尔领主的图腾', 'Three skulls and a tally of victories. The last forty are feasts.', '三颗头骨，一排战绩。最后四十道刻的是饭局。')); w('spit', [56.4, 58.4], 0); fire('town_fire', [56.4, 58.4]); w('spit', [58.0, 57.4], 90); fire('town_fire2', [58.0, 57.4])
st('pot', 'well', at=[52.9, 56.0], radius=88, height=88, roofed=False, textures={'wall': 'gset07', 'top': 'gset07'}, **call("Mogga's pot", '莫佳的大锅', 'if red_pot then red_pot() end')) if False else deco('pot', [52.9, 56.2], 'cauld00', **call("Mogga's pot", '莫佳的大锅', 'if red_pot then red_pot() end'))
st('duel_ring', 'fence', line=[[round(60.2 + 1.5 * math.cos(2 * math.pi * k / 8 + .39), 2), round(59.9 + 1.5 * math.sin(2 * math.pi * k / 8 + .39), 2)] for k in range(8)], closed=False, post=20, rails=2, every=400, textures=FENCE, title=T('The ring', '角斗圈'))
st('lift_stone', 'platform', at=[54.6, 60.6], size=[120, 104], height=70, textures={'wall': 'gset07', 'top': 'gset07'}, **call('The lifting stone', '举重石', 'if red_stone then red_stone() end'))
G = dict(folk=201, udo=202, cook=203)
for k, (m, at) in enumerate(((592, [54.0, 61.4]), (550, [55.4, 61.4]), (593, [57.6, 55.2]), (592, [51.6, 58.2]), (551, [59.0, 58.8]), (550, [61.4, 61.8]), (594, [59.6, 54.9]), (550, [50.6, 54.8]), (592, [48.4, 51.6]), (551, [57.0, 61.8])), 1): actor('folk_%d' % k, m, at, group=G['folk'], hostile=False)
actor('udo', own(20539, 593), [60.2, 59.9], group=G['udo'], npc=7154, hostile=False); actor('mogga', 606, [53.6, 55.4], group=G['cook'], npc=7155, hostile=False); actor('bruna_home', 604, [57.2, 56.4], group=204, npc=7148, hostile=False, hidden=True)
for k, (x, y, l) in enumerate(((61.6, 71.0, 90), (35.0, 92.4, 0), (33.0, 104.0, 0), (28.2, 74.4, 200), (57.6, 60.6, 270)), 1): w('warflag', [x, y], l, title=T('A skull on a pole', '骷髅杆'))
# the trestle over the gorge
st('trestle', 'bridge', line=[[64.7, 54.2], [78.2, 46.3]], width=288, rise=-64, kerb=48, piers=9, textures={'deck': 'CedHWal1', 'side': 'CedVWal1'}, title=T('The long trestle', '长栈桥'))
# ---------------------------------------------------------------- the pyramid on its mesa: five steps, a stair, a table on top
PX, PY = 28.4, 84.4; _pz = hz(PX, PY)
for k in range(5): st('pyr_%d' % k, 'platform', at=[PX, PY], size=[2048 - 384 * k] * 2, height=128 * (k + 1), textures={'wall': 'CsBr128', 'top': 'CsTr128'}, title=T('The pyramid', '金字塔'))
for k in range(20): st('pyr_s%d' % k, 'platform', at=[round(PX + (1100 - 48 * k - 24) / 512, 3), PY], size=[56, 288 - 4 * k], height=32 * (k + 1) + (6 if k % 4 == 3 else 3), textures={'wall': 'CsTr128', 'top': 'CsTr128'}, title=T('The pyramid stair', '金字塔的台阶'))
st('pyr_table', 'platform', at=[PX - .1, PY], size=[128, 160], height=700, textures={'wall': 'gset07', 'top': 'gset07'}, **call('The table of the pyramid', '金字塔顶的石台', 'if red_pyramid then red_pyramid() end'))
team(219, 'pyramid', [31.4, 87.0], [(526, 0, 0), (526, -1.4, .9)])
# ---------------------------------------------------------------- the goblin king's court in the warrens
w('shed', [34.4, 38.6], 300); w('leanto', [38.2, 38.2], 230); w('loot', [35.2, 41.8], 60, **say('The royal treasure', '王室宝库', 'Nine spoons, a left boot, a crown drawn on a piece of bark. The guard counts it every hour. He can count to four.', '九把勺子，一只左脚的靴子，一顶画在树皮上的王冠。卫兵每个钟头点一遍数。他只会数到四。')); w('warflag', [34.6, 40.4], 330); w('warflag', [37.8, 40.6], 210); w('bcage', [38.6, 41.2], 200); fire('snik_fire', [36.4, 41.0]); w('bedroll', [35.0, 39.8], 0); w('bedroll', [37.6, 39.0], 90)
st('throne', 'platform', at=[36.0, 38.6], size=[112, 96], height=56, textures=WOOD, **say('The throne', '王座', "A barrel with a back to it. KING, it says, and under that, smaller: DO NOT ROLL.", '一只装了靠背的木桶。上面写着：王。下面还有一行小字：请勿滚动。'))
actor('snik', 552, [36.0, 39.6], group=220, npc=7156, hostile=False)
for k, (m, at) in enumerate(((551, [34.8, 40.8]), (550, [37.2, 40.2]), (550, [36.8, 42.4]), (551, [35.4, 38.0]), (550, [38.2, 39.4])), 1): actor('court_%d' % k, m, at, group=220, hostile=False)
team(213, 'patrol', [31.6, 51.4], [(550, 0, 0), (551, 1.0, .6), (550, -.9, .8), (552, .2, -1.0), (550, 1.4, -.6)]); team(223, 'patrol2', [38.6, 51.0], [(551, 0, 0), (550, .8, -.7), (550, -.8, .7)])
team(212, 'wolves', [42.4, 33.4], [(86, 0, 0), (85, 1.0, .5), (85, -1.0, .4), (87, .2, -1.0)])
# ---------------------------------------------------------------- the rim and the mine
team(211, 'harpies', [89.0, 23.0], [(556, 0, 0), (556, 1.4, .4), (557, -1.2, .6), (556, .4, 1.2)]); w('snest', [90.6, 22.2], 0); w('snest', [87.2, 22.6], 40); chest('nest_chest', [91.4, 23.2], 4, 2)
w('pithead', [81.0, 44.6], 250, **say('Ore mine', '矿石坑', "Lord Slayer's people do not dig. They sit on the hill until it gives up.", '斯雷尔的人不挖矿。他们就往山上一坐，坐到山服软为止。')); w('orecart', [79.4, 44.2], 300); w('oreheap', [81.8, 46.8], 200); w('logstack', [78.8, 46.9], 30); actor('miner_1', 592, [80.2, 46.4], group=G['folk'], hostile=False); actor('miner_2', 550, [79.6, 45.6], group=G['folk'], hostile=False)
w('ribcage', [101.6, 56.2], 120, **say('Ribs', '一副肋骨', 'Something came here to drink, a very long time ago, when there was more to drink.', '很久以前，有个什么东西来这儿喝水。那时候水比现在多。')); team(221, 'bones', [101.2, 58.2], [(629, 0, 0), (628, 1.0, .4), (628, -.9, .7), (630, .1, 1.2)]); chest('bone_chest', [103.2, 56.6], 4, 2)
# ---------------------------------------------------------------- Old Grumbler
for k, at in enumerate(([84.6, 85.4], [88.8, 85.6], [84.2, 90.4], [90.4, 84.2]), 1): w('fumarole', at, 90 * k)
team(216, 'fire', [87.0, 83.6], [(529, 0, 0), (529, 1.0, .4), (529, -1.0, .8)]); team(217, 'heart', [90.0, 90.6], [(530, 0, 0), (529, -.8, -.5)])
w('lavapool', land.CONE, 0)
st('ember_stone', 'platform', at=[90.6, 91.2], size=[96, 80], height=44, textures={'wall': 'gset07', 'top': 'gset07'}, **call('A glowing stone', '发光的石头', 'if red_ember then red_ember() end')); w('crust', [89.6, 91.6], 0)
# ---------------------------------------------------------------- the south rim: somebody lives off the caravans; and the river
w('leanto', [54.8, 101.2], 60); w('loot', [57.0, 101.4], 100); w('bedroll', [55.6, 99.2], 0); w('bedroll', [57.4, 99.0], 40); w('lookpost', [53.4, 98.6], 0); fire('thief_fire', [56.2, 100.2]); team(218, 'thieves', [56.0, 99.6], [(539, -.7, .3), (538, .8, .6), (538, .1, -1.0), (540, 1.2, -.4), (202, -1.2, -.8)]); chest('thief_chest', [57.8, 100.8], 5, 3)
team(214, 'cobras', [77.6, 50.6], [(494, 0, 0), (493, .8, .5), (493, -.8, .2), (495, .2, -.8)]); team(215, 'lizards', [83.0, 71.4], [(572, 0, 0), (571, .9, .3), (571, -.8, .5), (573, .2, -.7)]); w('fishrack', [84.2, 71.0], 0); w('reedhut', [82.0, 70.0], 270); w('upboat', [84.4, 73.0], 30); fire('lizard_fire', [83.4, 72.2])
team(222, 'gorge', [45.0, 82.4], [(494, 0, 0), (494, .7, -.8), (493, -.3, .9)]); chest('gorge_chest', [94.4, 29.8], 5, 3); w('bcage', [47.8, 88.4], 0); chest('shelf_chest', [48.4, 87.4], 4, 2)
st('swim_board', 'sign', at=[62.0, 72.2], height=170, width=176, board_height=96, textures={'board': 'sign22', 'wall': 'bmplnk'}, **say('A board by the water', '水边的牌子', 'NO SWIMMING. Below it, in another hand: NO SINKING EITHER.', '禁止游泳。下面换了个人的笔迹：也禁止沉底。'))
for i, q, show in (('ember', 150215, 'ember_stone'),):
    pass
# ---------------------------------------------------------------- balanced rocks, small things, what grows
DOORS = [([58.4, 53.0], [57.4, 56.0])]
exec(open(HERE + '/../ch2lib/yardlib.py', encoding='utf-8').read())
lay('dicetable', [58.8, 61.6], 0, .26, **say('A dice table', '骰子桌', 'Ogre dice. They have one side each.', '食人魔的骰子。每颗只有一面。')); lay('loot', [61.4, 57.8], 200, .28); lay('bcage', [51.0, 56.6], 0, .24); lay('logstack', [55.6, 52.6], 0, .32); lay('sawbuck', [54.2, 52.0], 30, .26); lay('counter', [55.0, 58.9], 0, .34, **say('The sharing table', '分肉桌', 'One for you, one for me, and one for whoever is looking.', '你一块，我一块，谁看着谁一块。'))
for at, l in (([52.8, 61.8], 30), ([59.4, 63.0], 90), ([61.2, 55.0], 200)): lay('bedroll', at, l, .2)
for at in ([57.2, 59.6], [53.8, 57.4], [60.2, 57.2]): lay('', at, r=.12, deco_='bigbarel')
_r = random.Random(12); _n = 0
for k in range(400):
    at = [round(_r.uniform(21, 107), 2), round(_r.uniform(21, 107), 2)]; h = hz(*at)
    if h < 1700 or h > 2700 or math.dist(at, land.CONE) < 19 or not free(at, .55, tilt=110): continue
    w(('hoodoo', 'hoodoo2')[_n % 2], at, _r.randrange(360)); _busy = _busy.union(_P3(at).buffer(2.6)); _n += 1
    if _n >= 26: break
print('hoodoos', _n, 'lost', _lost)
exec(open(HERE + '/../ch2lib/hostlib.py', encoding='utf-8').read()); exec(open(HERE + '/host.py', encoding='utf-8').read())
CLEAR = [(TX, TY, 9.4), (36, 40, 3), (56, 100, 3), (80, 45.4, 2.6), (28.4, 84.4, 3.6), (101.4, 57, 2.6), (89, 23, 2.4), (90, 91.4, 5), (83, 71.4, 2), (58, 21, 2), (66.6, 32.2, 1.6), (70.4, 66, 1.6)] + HOST_CLEAR
exec(open(HERE + '/../ch2lib/plantlib.py', encoding='utf-8').read())
RV = _L(land.RIVER); FRAME = _P([(19, 19), (109, 19), (109, 109), (19, 109)]); CONE_ = _Pt(*land.CONE).buffer(17); GORGE = RV.buffer(5).intersection(FRAME); TOP = FRAME.difference(RV.buffer(11)).difference(CONE_)
def cells(g, step=22): return [g.intersection(_P([(x, y), (x + step, y), (x + step, y + step), (x, y + step)])) for x in range(19, 109, step) for y in range(19, 109, step)]
for k, g in enumerate(cells(TOP)):
    grow('dry%d' % k, {'6tree28': 3, 'tree27': 2, 'tree26': 2}, .035, 2.2, g); grow('cac%d' % k, {'Cac2': 2, 'Cac15': 1, 'Cac18': 1, 'Cac9': 1}, .07, 1.3, g); grow('rock%d' % k, {'6rock01': 4, 'rock68': 1, 'rock65': 2}, .10, 1.0, g)
for k, g in enumerate(cells(GORGE)): grow('green%d' % k, {'6tree01': 2, '6tree03': 1, '6tree02': 1}, .16, 1.4, g); grow('pebble%d' % k, {'6rock01': 1}, .10, 1.0, g)
grow('rush', {'rush03': 1}, 1.2, .45, _wat.buffer(1.0).difference(_wat).intersection(GORGE), no=False)
grow('burnt', {'6tree28': 1}, .05, 2.0, CONE_.difference(_Pt(*land.CONE).buffer(8))); grow('slag', {'6rock01': 1}, .10, 1.2, CONE_.difference(_Pt(*land.CONE).buffer(5)))
finish(sys.argv[1] if len(sys.argv) > 1 else 'sketch.yml')
