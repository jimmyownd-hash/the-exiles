#!/usr/bin/env python3
"""Writes sketch.yml of the White Reach (chapter 2, Lord Alamar's country). Land: land.py."""
import json, math, os, sys, yaml, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import land
exec(open(HERE + '/../ch2lib/sketchlib.py', encoding='utf-8').read())
SX, SY = land.SPIRE; WX, WY = land.TOWER
S['ground'] = [{'material': 'snow', 'polygon': ALL}, {'material': 'grass', 'polygon': [[85, 26], [114, 26], [114, 104], [88, 104], [86, 80], [85, 64], [90, 62], [90, 56], [85, 52]], 'notes': 'The warm valley.'}, {'material': 'dirt', 'steeper_than': 440, 'polygon': ALL},
               trodden(WX, WY + 2, 2.2, "the tower's step"), trodden(92, 93, 2, 'a camp')]
road('valley', [(110, 58), (106, 58), (101, 60.6), (96, 58), (91.6, 59.4)]); road('crack', [(91.6, 59.4), (87.8, 57.2), (85.4, 60), (81.6, 58.6), (79.6, 61.8), (75.6, 60.6), (72.4, 61.6)])
road('avenue', [(42.6, 57), (39.6, 55.4), (37, 56.4), (34.4, 57.6), (31.4, 57.4), (28.6, 55.6), (28.4, 52), (28.4, 49)], 'lane', 'cobbles'); road('springs', [(101, 60.6), (101.4, 66), (96.4, 69), (95, 75), (98.6, 78.6), (100, 84), (97, 90), (93, 92.4)])
road('village', [(48.6, 74.6), (45, 78), (41, 82), (38.4, 85.6)]); road('peak', [(64, 75), (66.2, 81), (67.4, 86.8)])
S['roads'] = R; S['points'] = [{'id': 'entrance:start', 'at': [106, 58], 'facing': 'w'}]; S['areas'] = []
# ---------------------------------------------------------------- the warm valley
sign('sign_e', [102.6, 59.0], [('Gateway', '门户镇', 'e'), ("Lord Alamar's tower", '阿拉马领主的高塔', 'w'), ('Hot springs', '温泉', 's')])
st('spring_bench', 'platform', at=[96.4, 71.4], size=[176, 56], height=40, textures=WOOD, turn=80, **say('A bench', '长凳', 'Three towels, neatly folded, frozen as hard as planks.', '三条毛巾，叠得整整齐齐，冻得跟木板一样硬。'))
st('spring_board', 'sign', at=[96.8, 73.6], height=170, width=176, board_height=96, textures={'board': 'sign22', 'wall': 'bmplnk'}, **call('A board by the spring', '温泉边的牌子', 'if white_spring then white_spring() end'))
w('hidetent', [93.4, 94.2], 200); w('washline', [91.0, 92.0], 270); w('logstack', [90.6, 94.4], 0); w('fishrack', [94.0, 91.6], 60); fire('trap_fire', [92.2, 93.0]); w('bedroll', [91.4, 93.8], 40); chest('trap_chest', [90.0, 92.8], 3, 3)
team(212, 'wolves', [92.6, 34.0], [(86, 0, 0), (86, 1.1, .4), (87, -.6, 1.0), (85, -1.2, -.3), (85, .3, -1.1)]); chest('den_chest', [91.2, 31.6], 4, 2); w('ribcage', [94.6, 32.0], 30); team(213, 'wolves2', [95.4, 46.6], [(85, 0, 0), (86, .9, .6), (85, -.8, .5)])
team(214, 'valley', [101.4, 90.4], [(518, 0, 0), (517, .9, .6), (517, -.9, .4)]); deco('valley_ring', [101.4, 90.4], 'cmpfyr00')
# ---------------------------------------------------------------- the blue crack
for k, (at, l) in enumerate((([88.8, 55.6], 0), ([84.6, 61.6], 40), ([82.6, 57.0], 90), ([78.6, 63.2], 10), ([76.4, 59.2], 60), ([73.0, 63.2], 0))): w('icefangs', at, l)
team(211, 'crack', [81.0, 59.4], [(541, 0, 0), (541, -1.6, 1.6)]); w('iceknight', [86.8, 60.6], 350, **say('Somebody in a block of ice', '冰块里的人', 'He is pointing back the way you came.', '他正指着你们来的方向。'))
# ---------------------------------------------------------------- the frozen lake
w('spire', [SX, SY], 270, **call('The top of a bell tower', '钟楼的尖顶', 'if white_bell then white_bell() end'))
st('spire_way', 'platform', at=[SX + .02, SY + .42], size=[150, 60], height=46, textures=WOOD, **call('Down into the tower', '钻进钟楼', 'if white_down then white_down() end'))
w('icehulk', [71.6, 66.6], 70, **call('A ship, frozen in', '冻住的船', 'if white_look then white_look(1) end')); actor('hark', 602, [69.6, 65.4], group=205, npc=7160, hostile=False); w('snowman', [69.0, 64.4], 200); fire('hark_fire', [69.9, 66.2]); w('fishrack', [70.0, 67.4], 40)
for k, (at, l) in enumerate((([64.4, 50.2], 200), ([49.0, 66.2], 60), ([46.8, 52.6], 330)), 1): w('iceknight', at, l, **(call('Somebody in a block of ice', '冰块里的人', 'if white_knight then white_knight() end') if k == 1 else dict(title=T('Somebody in a block of ice', '冰块里的人'))))
actor('osric', 587, [65.2, 51.0], group=210, npc=7161, hostile=False, hidden=True)
st('ice_hole', 'platform', at=[52.6, 69.0], size=[120, 120], height=8, textures={'wall': 'gset07', 'top': 'gset07'}, **say('A hole in the ice', '冰窟窿', 'A line hangs in it. At the other end something is holding on just as patiently.', '里头垂着一根钓线。线的另一头，有个什么东西也在耐心地等着。')); w('perch', [52.0, 69.4], 0)
team(215, 'lake', [60.2, 66.6], [(532, 0, 0), (532, 1.4, .4), (533, -.9, 1.2)]); team(216, 'lake2', [47.6, 59.6], [(547, 0, 0), (548, .9, .8), (547, -.8, .6)]); chest('ice_chest', [45.4, 63.6], 4, 2)
# ---------------------------------------------------------------- the glacier
for k, (at, l) in enumerate((([53.4, 38.2], 0), ([66.2, 34.0], 30), ([57.0, 33.0], 70), ([62.6, 32.4], 120), ([58.8, 26.0], 0), ([70.2, 30.2], 60), ([51.8, 28.0], 20)), 1): w('icefangs', at, l)
team(217, 'glacier', [59.2, 35.2], [(541, 0, 0), (541, .3, -2.0)]); team(218, 'glacier2', [61.2, 27.4], [(533, 0, 0), (532, .5, -.9)]); chest('glacier_chest', [60.6, 25.4], 5, 4); chest('glacier_chest2', [68.8, 29.6], 4, 2); chest('glacier_chest3', [53.2, 29.0], 3, 3)
w('iceknight', [54.4, 31.0], 200, **say('Somebody in a block of ice', '冰块里的人', "He holds a sheet of paper against the ice from inside. It says: TURN LEFT.", '他从里面把一张纸贴在冰上，纸上写着：往左走。'))
# ---------------------------------------------------------------- the black tower and its avenue
w('blacktower', [WX, WY - .7], 270, **call('The black tower', '黑塔', 'if white_look then white_look(2) end'))
G = dict(tower=262, statues=209)
for k, (x, y, s) in enumerate(((40.4, 57.0, 0), (40.4, 53.6, 1), (36.0, 58.6, 0), (35.6, 54.8, 1), (31.0, 59.2, 0), (32.0, 55.4, 1), (30.4, 52.6, 0), (26.4, 52.6, 1)), 1):
    st('plinth_%d' % k, 'platform', at=[x, y], size=[112, 112], height=72, textures={'wall': 'CsBr128', 'top': 'CsTr128'}, title=T('A plinth', '石座')); actor('statue_%d' % k, 541, [x, y], group=G['statues'], hostile=False)
actor('corvin', 611, [30.6, 49.0], group=G['tower'], npc=7147, hostile=False); actor('griffin', 280, [25.6, 48.6], group=G['tower'], hostile=False)
st('corvin_tent', 'tent', at=[32.0, 47.4], size=[512, 448], turn=-90, height=320, wall_height=160, lean=24, open=True, textures={'canvas': 'tentwal3', 'inner': 'tentwal1', 'pole': 'bmplnk'}, title=T("The apprentice's tent", '学徒的帐篷'))
w('bookpost', [30.0, 50.0], 200, **say("The apprentice's notes", '学徒的笔记', "'Day 9. They do as they are told. Day 12. They do as they were told yesterday. Day 15. Who told them that?'", '“第九天。它们叫做什么就做什么。第十二天。它们做的是昨天叫它们做的。第十五天。这又是谁叫它们做的？”')); fire('corvin_fire', [31.4, 50.2])
for k, (at, h) in enumerate((([26.0, 46.4], 60), ([25.4, 47.2], 36), ([26.4, 47.6], 84)), 1): st('block_%d' % k, 'platform', at=at, size=[112, 88], height=h, turn=(20, 65, 40)[k - 1], textures={'wall': 'CsTr128', 'top': 'CsTr128'}, **(say('Cut stone', '方石', 'One of the stones lifts a finger\'s breadth, sees you looking, and lies down again.', '有块石头浮起来一指高，发现你们在看，又躺了回去。') if k == 3 else dict(title=T('Cut stone', '方石'))))
# ---------------------------------------------------------------- the drowned village
model('v_inn', 'C1TavernSnowS', [36.4, 84.6], 'S', 20, title=T('The Last Candle', '最后一支蜡烛'), effects=[{'lua': 'if white_look then white_look(3) end'}])
for i, name, at, want, sink, en, zh in (('v_1', 'C1HouseR1SnowN', [40.6, 89.6], 'W', 420, 'Only the ridge is above the snow. Somebody has swept it.', '雪面上只露着屋脊。屋脊有人扫过。'), ('v_2', '1 mid houseN_1', [33.4, 88.8], 'E', 400, 'You knock on the roof. Below, very far down, somebody says: use the door.', '你们敲了敲屋顶。很深很深的底下，有人说：走门。'),
        ('v_3', '2 Poor houseN', [38.0, 92.0], 'S', 230, 'Smoke comes out of the chimney. It is cold.', '烟囱在冒烟。摸上去，烟是凉的。'), ('v_4', 'hsemid1W', [42.4, 84.8], 'S', 330, 'A window, level with the snow. Behind it, a table laid for five.', '有扇窗正好跟雪面齐平，里头摆着一桌五个人的碗碟。'), ('v_5', 'LightN', [33.2, 83.6], 'E', 330, 'The chimney is just the height of a stool. There are five of them round it, for company.', '烟囱露出来的那截正好是一张凳子高。')):
    model(i, name, at, want, sink, title=T('A drowned house', '埋在雪里的房子'), effects=[{'text': T(en, zh)}])
actor('bess', 548, [37.0, 86.6], group=207, npc=7158, hostile=False)
for k, at in enumerate(([38.8, 87.2], [35.2, 86.4], [39.6, 91.0], [41.0, 87.0], [34.8, 90.4]), 1): actor('lodger_%d' % k, 547, at, group=208, hostile=False)
for k, at in enumerate(([39.8, 84.2], [35.0, 88.2], [40.6, 86.0]), 1): deco('lamp_%d' % k, at, 'dec06')
w('snowman', [38.2, 89.2], 90, **say('A snowman', '雪人', 'He has been standing here for sixty winters. He would like it known that he has not once complained.', '他在这儿站了六十个冬天。他想让大家知道，他一句怨言都没有过。')); w('snowman', [39.0, 89.5], 120); w('snowman', [37.6, 89.8], 60); w('washline', [35.6, 91.6], 0)
# ---------------------------------------------------------------- the astrologer's peak
CX, CY = 78.6, 92; w('skyglass', [CX + .6, CY - .5], 40, **call('A long brass eye', '黄铜长筒镜', 'if white_look then white_look(4) end')); actor('zodi', 612, [CX - .4, CY + .2], group=206, npc=7159, hostile=False)
st('zodi_hut', 'building', at=[CX - 1.7, CY + .1], size=[1.25, 1.25], facing='e', textures=RBL, windows='alternate', parts=[{'id': 'hut', 'shape': 'round', 'at': [320, 320], 'radius': 232, 'sides': 9, 'wall_height': 200, 'roof': 'cone', 'roof_height': 340, 'eaves': 40}], title=T("The astrologer's house", '星相家的屋子'))
team(219, 'peak', [71.0, 89.4], [(556, 0, 0), (557, .6, .9)])
# ---------------------------------------------------------------- small things; what grows
DOORS = [([36.4, 85.4], [37.0, 88.0])]
exec(open(HERE + '/../ch2lib/yardlib.py', encoding='utf-8').read())
lay('desk', [33.4, 49.6], 180, .26, **say('A desk', '书桌', 'Three letters to Lord Alamar, each begun with "All is well". None is finished.', '三封写给阿拉马领主的信，开头都是“一切顺利”。没有一封写完。')); lay('stool', [33.4, 50.1], 0, .1); lay('logstack', [27.0, 49.8], 0, .3); lay('plankpile', [25.6, 50.0], 0, .28); lay('bedroll', [32.8, 48.8], 0, .2)
lay('bedroll', [68.8, 66.4], 30, .2); lay('', [70.6, 64.6], r=.12, deco_='bigbarel'); lay('stool', [79.8, 92.6], 0, .1); lay('bookpost', [77.8, 90.8], 0, .2, **say('Old weeks', '用过的星期', 'A heap of used calendars. Week of the Imp. Week of the Rat. Week of the Rat, again. Somebody has written: SORRY.', '一堆用过的历书。小恶魔周。老鼠周。又是老鼠周。旁边有人写了一句：对不起。'))
print('lost', _lost)
exec(open(HERE + '/../ch2lib/hostlib.py', encoding='utf-8').read()); exec(open(HERE + '/host.py', encoding='utf-8').read())
CLEAR = [(SX, SY, 4), (71.6, 66.6, 3), (WX, WY, 5.4), (37.5, 87.2, 7.4), (CX, CY, 2.8), (92, 93, 2.6), (92.4, 32.8, 2.6), (106, 58, 2), (60.6, 26, 2), (97, 71.6, 1.4)] + HOST_CLEAR
exec(open(HERE + '/../ch2lib/plantlib.py', encoding='utf-8').read())
SNOW = {'rock12': 1} if _FIRST else {'the_exiles_snowpine': 5, 'the_exiles_snowfir': 3, 'the_exiles_snowsap': 3}; DARK = {'rock12': 1} if _FIRST else {'the_exiles_darkpine': 5, 'the_exiles_snowsap': 1, '6tree28': 1}
FRAME = _P([(19, 19), (109, 19), (109, 109), (19, 109)]); VAL = _P([(86.5, 28), (108, 28), (108, 104), (90, 104), (87.5, 80), (86.5, 62)]); LAKE_ = _P([(land.LAKEC[0] + (land.shore(a) + 1.2) * math.cos(math.radians(a)), land.LAKEC[1] + (land.shore(a) + 1.2) / 1.12 * math.sin(math.radians(a))) for a in range(0, 360, 6)]); ICE_ = _L([(66, 14), (64, 22), (60, 30), (58, 40), (56, 47)]).buffer(8)
HIGH = FRAME.difference(_P([(84, 0), (128, 0), (128, 128), (84, 128)])).difference(LAKE_).difference(ICE_).difference(_L([(28.4, 48), (28.6, 55.6), (34, 57.6), (42, 56)]).buffer(1.8)).difference(_Pt(CX, CY).buffer(13).difference(_Pt(CX, CY).buffer(0)) if False else _Pt(CX, CY).buffer(3))
def cells(g, step=22): return [g.intersection(_P([(x, y), (x + step, y), (x + step, y + step), (x, y + step)])) for x in range(19, 109, step) for y in range(19, 109, step)]
for k, g in enumerate(cells(HIGH)): grow('pine%d' % k, SNOW, .17, 1.4, g); grow('stone%d' % k, {'6rock01': 2, 'rock65': 1}, .05, 1.4, g)
for k, g in enumerate(cells(VAL)): grow('dark%d' % k, DARK, .30, 1.2, g); grow('under%d' % k, {'mushrm01': 1, 'mushrm03': 1, '6Flower07': 1}, .10, .8, g)
grow('hanging', SNOW, .10, 1.6, FRAME.intersection(_P([(66, 19), (84, 19), (84, 50), (74, 50)])), steep=True)
finish(sys.argv[1] if len(sys.argv) > 1 else 'sketch.yml')
