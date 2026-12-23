# Round the mound: the marsh, the crag, the mines, the trail over the north, and a hollow in the south.
# ---- Eel Nan's hut in the reeds, and the bridge with a troll on it
w('reedhut', [77.4, 77.8], 215, **say("Eel Nan's hut", '鳝婆婆的棚子', 'Smoked eel, dried eel, eel in a jar. On the door, in chalk: GONE FOR EELS.', '熏鳝鱼，晒鳝鱼，罐子里泡着鳝鱼。门板上用粉笔写着：出门逮鳝鱼去了。'))
w('fishrack', [78.8, 78.6], 250, **call('Drying eels', '晾着的鳝鱼', 'if gate_look then gate_look(4) end')); w('upboat', [76.0, 78.4], 40); deco('nan_fire', [78.4, 77.0], 'cmpfyr00'); actor('nan', 595, [78.9, 77.3], group=G['marsh'], npc=7150, hostile=False)
_br = lambda a, r0, r1: [[round(v, 2) for v in _l.pol(a, r0)], [round(v, 2) for v in _l.pol(a, r1)]]
st('troll_bridge', 'bridge', line=_br(135, 18.9, 13.9), width=304, rise=72, kerb=40, piers=2, textures={'deck': 'CedHWal1', 'side': 'CedVWal1'}, title=T('The toll bridge', '收费桥'))
st('bridge_ne', 'bridge', line=_br(-45, 18.5, 14.5), width=304, rise=88, kerb=44, piers=1, textures={'deck': 'RblBW', 'side': 'stcplan'}, title=T('A white bridge', '白桥'))
st('bridge_nw', 'bridge', line=_br(-135, 18.7, 14.7), width=304, rise=56, kerb=52, piers=1, textures={'deck': 'gset07', 'side': 'gset07'}, title=T('A black bridge', '黑桥'))
st('troll_sign', 'sign', at=[46.9, 74.9], height=176, width=176, board_height=104, textures={'board': 'sign22', 'wall': 'bmplnk'}, **call('A crooked board', '歪牌子', 'if gate_look then gate_look(3) end'))
actor('grumm', 448, [46.2, 73.0], group=G['marsh'], npc=7153, hostile=False)
# ---- two obelisks that look at each other
for k, at in enumerate(([54.2, 36.6], [56.2, 36.0]), 1):
    st('obelisk_%d' % k, 'obelisk', at=at, height=640, width=128, taper=.62, turn=45, **call('An obelisk', '方尖碑', 'if gate_obelisk then gate_obelisk(%d) end' % k))
# ---- the faerie ring in the south, where the sprites came through
for k in range(9): a = 2 * math.pi * k / 9; deco('fae_%d' % k, [round(66.4 + 1.1 * math.cos(a), 2), round(83.4 + 1.1 * math.sin(a), 2)], ('mushrm01', 'mushrm03')[k % 2], title=T('A faerie ring', '仙女环'))
# ---- the crag: a way up, a ledge, a cave mouth
deco('ledge_bones', [46.2, 58.6], 'dec19', **say('Old bones', '老骨头', 'Cattle, sheep, one very old suit of armour with the visor up. It looks surprised.', '牛骨头，羊骨头，还有一副很老的盔甲，面罩掀着，看上去挺意外的。'))
deco('ledge_gold', [45.8, 61.6], 'dec22' if False else '7dec16', title=T('Charred timber', '烧焦的木头'))
st('crag_board', 'sign', at=[48.4, 61.4], height=170, width=176, board_height=96, textures={'board': 'sign22', 'wall': 'bmplnk'}, **say('A town notice', '镇上的告示', 'The dragons are ASLEEP. Pay day is the last day of the month. Kindly do not wake them on any other. By order, M. Hazard, Mayor', '龙在睡觉。发饷日是每月最后一天，其他日子请勿吵醒它们。镇长莫德·哈泽德 令'))
actor('dragon_a', 223, [40.6, 55.4], group=206, hostile=False); actor('dragon_b', 223, [41.2, 65.0], group=206, hostile=False)
w('dragonmouth', [44.0, 60.0], 0, **call('A cave mouth', '洞口', 'if gate_cave then gate_cave() end'))
# ---- the four mines of the middle
MINES = (('gold', [36.0, 76.4], 'Gold mine', '金矿', 'The best mine on the island. Nobody has worked it since the night the picks went on by themselves.', '全岛最好的矿。自从那天夜里镐头自己动了起来，就再没人下去过。'),
         ('gem', [88.0, 61.0], 'Gem mine', '宝石矿', 'Two boards over the mouth, and on the boards: NOT YET MINE. Four hands have crossed out the NOT, and four others have put it back.', '洞口钉着两块板子，上面写着：还不归我。有四个人划掉了“还不”，又有四个人给添了回去。'),
         ('sulfur', [75.6, 34.6], 'Sulfur mine', '硫磺矿', 'Yellow dust, yellow boots, one yellow glove. The other glove is not something to think about.', '黄色的粉末，黄色的靴子，一只黄色的手套。另一只手套去哪儿了，最好别想。'),
         ('crystal', [72.4, 86.8], 'Crystal mine', '水晶矿', 'It hums. The warlock says it is the note C. The barbarians say it is hungry.', '它在嗡嗡响。术士说那是个低音，野蛮人说它是饿了。'))
for key, at, en, zh, te, tz in MINES: w('pithead', at, {'gold': 0, 'gem': 180, 'sulfur': 270, 'crystal': 90}[key], **say(en, zh, te, tz))
w('orecart', [37.4, 77.4], 300); w('oreheap', [87.0, 62.2], 200); w('crust', [76.2, 35.8], 0); w('crust', [74.6, 35.8], 60); w('orecart', [71.4, 85.4], 40); w('oreheap', [73.4, 85.4], 100)
# ---- the shrine on its shelf, and two gazebos
model('shrine', 'shrineS', [85.8, 51.4], 'S', **call('A wayside shrine', '路边神龛', 'if gate_shrine then gate_shrine() end'))
for k, (at, en, zh, te, tz) in enumerate((([89.4, 38.6], 'A gazebo', '凉亭', '', ''), ([36.8, 88.6], 'A gazebo', '凉亭', '', '')), 1):
    if k == 2: continue      # the other one stands in the Rosewood
    st('gazebo_%d' % k, 'building', at=[at[0] - .5, at[1] - .5], size=[1, 1], facing='s', textures=RBL, windows='none', door='none', title=T('A gazebo', '凉亭'),
       parts=[{'id': 'roof', 'shape': 'round', 'at': [256, 256], 'radius': 200, 'sides': 8, 'wall_height': 208, 'posts': 20, 'roof': 'cone', 'roof_height': 160, 'eaves': 32, 'textures': {'post': 'WHTRIM', 'trim': 'WHTRIM', 'roof': 'plruf01'}, 'title': T('A gazebo', '凉亭'), 'effects': [{'lua': 'if gate_gazebo then gate_gazebo(%d) end' % k}]}])
# ---- the high trail: a terrace over everything
st('trail_cairn', 'platform', at=[62.6, 25.4], size=[128, 112], height=88, turn=20, textures={'wall': 'gset07', 'top': 'gset07'}, **call('A cairn', '石堆', 'if gate_look then gate_look(6) end'))
chest('trail_chest', [60.6, 24.8], 4, 3)
# ---- the hollow: what nobody guards
st('altar', 'platform', at=[62.0, 102.4], size=[144, 96], height=72, textures={'wall': 'gset07', 'top': 'gset07'}, **call('A stone table', '石台', 'if gate_altar then gate_altar() end'))
deco('altar_glint', [62.0, 102.4], 'ped04' if False else 'dec06', hidden=True)
chest('hollow_chest', [64.4, 100.6], 5, 3); chest('marsh_chest', [83.4, 68.4], 3, 3); chest('bay_chest', [71.6, 37.8], 4, 2)
# ---- who lives in the marsh, and who only eats there
team(211, 'bogs', [82.4, 66.4], [(589, 0, 0), (589, 1.1, .8), (589, -.6, 1.3)]); team(212, 'spin', [55.0, 83.4], [(635, 0, 0), (635, 1.0, -.7), (635, -1.1, .2), (636, .2, 1.0)])
team(213, 'reeds', [69.6, 38.2], [(228, -.8, 0), (228, .9, .3), (228, .1, -1.0), (589, 1.6, 1.0)]); team(214, 'wolves', [47.6, 82.2], [(85, 0, 0), (85, 1.0, .7), (85, -1.0, .6), (86, .1, -1.0)])
team(215, 'gold', [38.6, 76.0], [(547, 0, 0), (547, 1.2, .9), (547, -.4, 1.5), (629, 1.0, -.8)]); team(216, 'trail', [70.6, 23.6], [(556, 0, 0), (556, 1.2, .4), (556, -1.1, .5), (557, .1, -.8)])
team(217, 'trail_w', [50.0, 24.2], [(280, 0, 0), (280, 1.6, .5)]); team(218, 'gems', [85.8, 61.6], [(202, 0, 0), (538, 1.0, -.4), (538, -.7, -.9), (587, .4, -1.7)])
team(219, 'crystal', [71.0, 86.6], [(636, 0, 0), (635, 1.2, -.6), (635, 1.4, .5)]); team(220, 'slot', [60.6, 91.6], [(483, 0, -.4), (483, .3, .5), (483, .1, 1.3), (483, .8, 2.0)])
team(221, 'raiders', [82.6, 49.0], [(538, 0, 0), (202, .9, .7), (602, -.8, .6), (587, 0, -1.0)])
team(222, 'hollow', [62.4, 99.6], [(BOSS.get('sump', 591), 0, 0), (590, 1.4, 1.0), (590, -1.5, .8)])
