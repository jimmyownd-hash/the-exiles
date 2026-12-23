# The town in the middle: every lord who held it built one house, in the way his people build, and lost it again.
HOUSE = dict(hall=2121, tavern=2122, smith=2123, store=2124, magic=2125, temple=2126, train=2127)
def house(key): return {'house': HOUSE[key]} if not os.environ.get('NO_HOUSES') else {}
model('hall', 'townhallS', [60, 54.5], 'S', title=T('Town Hall', '镇公所'), **house('hall'))
model('tavern', 'volc_tavernS', [66.4, 58.6], 'W', title=T('The Four Flags', '四旗酒馆'), **house('tavern'))
model('smith', 'volc_smithW', [66.2, 62.0], 'W', title=T('The Lava Smith', '熔岩铁匠铺'), **house('smith'))
model('store', 'genstorS', [60.2, 65.4], 'N', title=T('General Store', '杂货店'), **house('store'))
model('magic', 'arcane_guild', [54.6, 54.6], None, title=T('Magic Shop', '魔法商店'), **house('magic'))
model('temple', 'newtonS', [55.2, 64.6], 'E', title=T('Temple of the Mound', '土丘神殿'), **house('temple'))
model('train', 'training2N', [64.4, 65.0], 'N', title=T('Training Hall', '训练大厅'), **house('train'))
for i, name, at, want, ten, tzh, en, zh in (
    ('h_desert', 'desert_h2N', [66.6, 55.0], 'S', 'A house of baked clay', '泥砖房', 'Built by the first lord, who came from a desert. The roof is flat, for sleeping on. It has rained here every night since.', '头一位领主是从沙漠里来的，这房子就是他盖的。屋顶修成平的，好躺上去睡觉。打那以后，这儿天天夜里下雨。'),
    ('h_volcano', 'volc_HseMW', [62.8, 67.6], 'W', 'A tall dark house', '黑色高楼', 'The door stands two steps up, in case of lava. There has been no lava yet, says the woman at the window, and shuts it.', '门口垫高了两级，防岩浆。窗口的女人说：“岩浆倒是还没来过。”说完就把窗关上了。'),
    ('h_snow', 'C1TavernSnowS', [57.6, 52.4], 'S', 'A narrow house with two chimneys', '双烟囱小楼', 'There is snow on the roof. It is painted.', '屋顶上积着雪。凑近一看，是拿漆刷的。'),
    ('h_snow2', 'C1HouseR1SnowN', [63.6, 52.6], 'S', 'A steep-roofed house', '陡顶大屋', 'The third lord built it so that snow would slide off. Now it is the children who slide off.', '第三位领主把屋顶修得这么陡，好让雪往下滑。如今往下滑的是孩子。'),
    ('h_round', 'D2_HousePN_1', [52.8, 57.2], 'E', 'A round red house', '红色圆屋', 'It came here on wheels. The lord who owned it left in the night and forgot which house was his.', '这屋子是装着轮子拉来的。它的主人趁夜跑路，临走忘了哪间才是自己的。'),
    ('h_porch', 'hsemid1W', [57.6, 67.4], 'N', 'A house with a deep porch', '深廊屋', 'A name is scratched out beside the door. Under it is another, scratched out. Under that is a third. The fourth space is empty and has been sanded smooth.', '门边刻着一个名字，划掉了。下面又是一个，也划掉了。再下面是第三个。第四格空着，已经提前打磨平了。'),
    ('h_brick', 'E2MdHouseN_2', [52.6, 62.6], 'E', 'A brick house', '砖房', 'The only house in the town that was built by somebody who lives here. It leans.', '全镇只有这一间是镇上人自己盖的。有点歪。')):
    model(i, name, at, want, title=T(ten, tzh), effects=[{'text': T(en, zh)}])
# (the house on stilts was a borrowed shop that has no back wall; now it is our own hut)
w('reedhut', [55.4, 67.7], 60, **say('A house on stilts', '高脚屋', 'On the only hill for miles, and still on stilts. Swamp people take no chances.', '方圆几里就这么一座小丘，它盖在丘上，还架着高脚。沼泽里来的人就是稳当。'))
# ---- the square: a flagpole without a flag
st('pole_step', 'platform', at=[60, 60], size=[352, 352], height=24, textures={'top': 'RblBW', 'wall': 'rblst'}); st('pole_step2', 'platform', at=[60, 60], size=[224, 224], height=48, textures={'top': 'RblBW', 'wall': 'rblst'})
st('pole', 'obelisk', at=[60, 60], height=760, width=32, taper=.7, tip=16, textures={'wall': 'bmplnk', 'top': 'bmplnk'}, **call('The flagpole', '旗杆', 'if gate_pole then gate_pole() end'))
deco('flag_iron', [60, 60.05], 'fla1__01', hidden=True, **{'raise': 430})

model('well', 'WellS', [57.7, 62.4], None, **call('The well', '水井', 'if gate_look then gate_look(1) end'))
st('board', 'sign', at=[62.6, 57.7], height=170, width=150, board_height=96, textures={'board': 'sign22', 'wall': 'bmplnk'}, **call('Notice board', '布告板', 'if gate_board then gate_board() end'))
# the feast that will not end: Lord Slayer's people at the town's long tables
for k, x in enumerate((58.8, 60.1, 61.4), 1):
    st('table_%d' % k, 'building', at=[x - .5, 62.0], size=[1, 1], facing='s', textures=RBL, windows='none', door='none', title=T('A long table', '长桌'),
       parts=[{'id': 'top', 'at': [96, 216], 'size': [320, 96], 'wall_height': 60, 'posts': 14, 'roof': 'flat', 'fascia': 8, 'textures': {'post': 'bmplnk', 'trim': 'CedHWal1', 'roof': 'CedHWal1'}, **say('A long table', '长桌', 'Bones, crumbs, a boot. The town laid it for one evening. That was nineteen days ago.', '骨头、面包渣、一只靴子。镇上本来只备了一晚的饭，那是十九天前的事了。')}])
    for j, dy in enumerate((-.24, .24)): st('bench_%d%d' % (k, j), 'platform', at=[x, 62.5 + dy], size=[288, 28], height=30, textures=WOOD, title=T('A bench', '长凳'))
deco('feast_keg_a', [62.4, 62.3], 'bigbarel'); deco('feast_keg_b', [62.5, 62.75], 'smlbarel'); w('spit', [58.3, 63.6], 90); deco('feast_fire', [58.3, 63.6], 'cmpfyr00')
# ---- the wall: four stretches, four builders, three gates
def ring(a0, a1, r=10.4, step=11):
    n = max(1, round(abs(a1 - a0) / step)); return [[round(60 + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), 2), round(60 + r * math.sin(math.radians(a0 + (a1 - a0) * k / n)), 2)] for k in range(n + 1)]
GR = 10.3
wall('wall_e', ring(-36, 36, GR), ('rblst', 'RblBW'), 224, 72, **say('The town wall', '镇墙', 'Rough stone, laid by a knight. It is the best stretch of the five, and says so on a plaque.', '粗石墙，一位骑士领主砌的。五段墙里数它最结实，墙上还嵌了块牌子专门说明这一点。'))
wall('wall_s', ring(54, 126, GR), ('CsBr128', 'CsTr128'), 240, 56, **say('The town wall', '镇墙', "Brick. It stops for a hand's breadth in the middle, where the masons changed lords.", '砖墙。中间有一道巴掌宽的缝，砌到那儿的时候换了领主。'))
wall('wall_sw', ring(144, 173, GR), ('gstmed', 'bmplnk'), 256, 48, **say('The town wall', '镇墙', 'Logs, with the bark on. A barbarian lord said a wall should smell of something.', '原木墙，皮都没剥。有位野蛮人领主说过：墙嘛，总得有点味道。'))
wall('wall_nw', ring(187, 216, GR), ('gset07', 'gset07'), 264, 64, **say('The town wall', '镇墙', 'Black stone, and cold to the touch. The warlock who raised it did so in one night, and complained about the noise.', '黑石墙，摸上去冰凉。砌墙的术士只用了一个晚上，还嫌镇上太吵。'))
wall('wall_n', ring(234, 306, GR), ('stcplan', 'WHTRIM'), 192, 56, **say('The town wall', '镇墙', 'White plaster and very pretty. You could push it over.', '白灰墙，漂亮得很。使点劲就能推倒。'))
for i, ang, en, zh in (('gate_se', 45, 'GATEWAY. Under Lord Karel. Under Queen Odile. Under the Brothers Voss. UNDER NOBODY (ask again on Monday)', '门户镇。归卡雷尔领主。归欧迪尔女王。归沃斯兄弟。暂归无人所有（下礼拜一再问）'),
                      ('gate_ne', -45, 'GATEWAY. Wipe your hooves', '门户镇。进门请蹭蹄子'), ('gate_nw', -135, 'GATEWAY. Please leave the weather outside', '门户镇。请把天气留在门外'),
                      ('gate_sw', 135, 'GATEWAY. Kitchen closed', '门户镇。厨房打烊'), ('gate_w', 180, 'TO THE DRAGONS. Please walk softly', '往龙那边去。请放轻脚步')):
    c = [round(60 + GR * math.cos(math.radians(ang)), 2), round(60 + GR * math.sin(math.radians(ang)), 2)]
    st(i, 'trilithon', at=c, stone=[96, 96, 416], gap=1040 if i != 'gate_w' else 800, lintel=[56, 44], turn=(ang + 90) % 180, title=T('The town gate', '镇门'))
    st(i + '_board', 'sign', at=c, hang=True, height=412, width=288, board_height=104, turn=(ang + 90) % 180, textures={'board': 'sign22', 'wall': 'CedHWal1'}, title=T(en, zh))
model('lighthouse', 'lighthouse', [60.6, 51.6], None, **call('A lighthouse', '灯塔', 'if gate_look then gate_look(2) end'))
model('tower_se', 'GuardTwr_2', [68.2, 63.2], None, title=T('A watchtower', '哨塔'))
# ---- people
G = dict(folk=201, gargoyles=202, feast=203, guards=204, slayers=207, bruna_home=208, statues=209, grove=261, tower=262, udo=263, marsh=264)
actor('mayor', 595, [60.9, 58.7], group=205, npc=7144, hostile=False)
for k, (m, at) in enumerate(((607, [57.4, 61.4]), (608, [63.4, 59.4]), (595, [56.6, 57.2]), (610, [62.0, 64.0]), (607, [64.6, 63.4]), (596, [55.6, 60.4]), (608, [59.4, 52.6]), (595, [65.0, 55.4])), 1): actor('folk_%d' % k, m, at, group=G['folk'], hostile=False)
for k, (m, at) in enumerate(((592, [58.2, 61.5]), (592, [60.0, 61.5]), (550, [59.4, 63.1]), (551, [60.8, 63.1]), (592, [61.4, 61.5]), (550, [57.6, 63.4])), 1): actor('feast_%d' % k, m, at, group=G['feast'], hostile=False)
actor('bruna', 604, [59.6, 63.9], group=G['feast'], npc=7148, hostile=False)
for k, (ang, r) in enumerate(((24, 9.3), (-24, 9.3), (62, 9.2), (110, 9.2), (158, 9.2), (202, 9.2), (240, 9.2), (278, 9.2)), 1): actor('garg_%d' % k, 541, [round(60 + r * math.cos(math.radians(ang)), 2), round(60 + r * math.sin(math.radians(ang)), 2)], group=G['gargoyles'], hostile=False, **({'npc': 7152} if k == 1 else {}))
for k, at in enumerate(([59.3, 57.9], [64.2, 65.4], [52.0, 59.6], [66.6, 56.0]), 1): deco('lamp_%d' % k, at, 'cndlabra' if False else 'dec06')
