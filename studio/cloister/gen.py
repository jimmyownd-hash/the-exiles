"""The Sunken Cloister (map 9687): the house under the ice. One square walk round a garth whose sky is the lake; the stone
watchmen still count everybody who stands still, and carry him to bed. Coordinates: x east, y north; the way in is the bell
tower in the north."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from dunlib import Dungeon
from archlib import *
D = Dungeon('stone', 10); T = D.T; F, C = -640, -376
D.theme('stone', ('t1w11a', [128, 256]), ('OFlr1', [128, 128]), ('t1c2', [64, 64])); D.theme('raw', ('d2ceil4', [256, 256]), ('D2flor5', [128, 128]), ('d2ceil4', [256, 256]))
sq = lambda x, y, r=24: {'outline': [[x - r, y - r], [x + r, y - r], [x + r, y + r], [x - r, y + r]]}
# ---- rooms
D.box('belfry', 'Under the bell', -160, 1664, 160, 1984, 0, 288, ambient=14)
D.path('stair', 'The bell stair', [[400, 1120, -640], [800, 1120, -520], [800, 1824, -240], [192, 1824, 0]], 176, 216, 'raw')
D.box('warming', 'The warming house', -200, 768, 368, 1280, F, C + 16, pillars=[sq(84, 1024)])
D.box('garth', 'The garth', -480, -480, 480, 480, F, 96, ambient=12, levels=[{'id': 'level:ice', 'outline': [[-288, -288], [288, -288], [288, 288], [-288, 288]], 'floor': F - 24, 'surface': {'texture': 'the__deep', 'size': [256, 256]}, 'notes': 'What was a herb garden, under a hand of clear water.'}])
D.box('walk_n', 'The north walk', -736, 512, 736, 736, F, C); D.box('walk_s', 'The south walk', -736, -736, 736, -512, F, C); D.box('walk_w', 'The west walk', -736, -480, -512, 480, F, C); D.box('walk_e', 'The east walk', 512, -480, 736, 480, F, C)
D.box('dorter', 'The dormitory', 768, -416, 1856, 416, F, C + 48, ambient=9, pillars=[sq(1120, 0), sq(1504, 0)])
D.box('frater', 'The refectory', -480, -1504, 608, -768, F, C + 128, pillars=[sq(x, y, 28) for x in (-176, 304) for y in (-1312, -960)])
D.box('library', 'The writing room', -1696, 192, -768, 736, F, C + 32, pillars=[sq(-1232, 464)])
D.oct('chapter', 'The chapter house', -1168, -240, 400, 352, F, C + 144)
D.path('down', 'The way to the abbots', [[-2000, -900, F - 320], [-2000, -240, F - 144], [-1600, -240, F]], 176, 200, 'raw')
D.box('crypt', 'Where the abbots lie', -2368, -1664, -1680, -932, F - 320, F - 72, 'raw', ambient=7, pillars=[sq(-2208, -1296), sq(-1840, -1296)])
D.path('drain', 'The drain', [[-1648, -1440, F - 320], [-1360, -1440, F - 288], [-1000, -1760, F - 224], [-332, -1760, F - 128]], 192, 224, 'raw')
D.box('cellar', 'A cellar', -300, -1984, 212, -1568, F - 128, F + 96, 'raw', ambient=12)
# ---- openings
def sec(a, b): o = D.open(a, b, shape='section'); D.opens[-1].pop('width'); D.opens[-1].pop('height'); return o
sec('belfry', 'stair'); sec('warming', 'stair'); D.open('warming', 'walk_n', 192, 200)
BAYS = (-312, 0, 312)   # three arches on each side; the piers between them carry the ribs of the walks
for q in 'nswe':
    for i, u in enumerate(BAYS): D.open('garth', 'walk_' + q, 232, (104 if i != 1 else 120), id='open:arc_%s%d' % (q, i), along=(u + 480) / 960, shape=('gable' if i != 1 else 'arch'), apex=(188 if i != 1 else 212), sill=(28 if i != 1 else 0))
for a in 'ns':
    for b in 'we': D.open('walk_' + a, 'walk_' + b, 'full', 'full')
dd = D.open('walk_e', 'dorter', 160, 200); D.open('walk_s', 'frater', 224, 208); D.open('walk_w', 'library', 160, 200) if False else D.open('walk_n', 'library', 160, 200) if False else None
dl = D.open('walk_w', 'library', 160, 200); dc = D.open('walk_w', 'chapter', 192, 208); sec('chapter', 'down'); sec('down', 'crypt'); dw = sec('crypt', 'drain'); sec('drain', 'cellar')
D.start = {'room': 'room:belfry', 'at': [0, 1840], 'facing': 'e'}
D.add('exits', id='exit:up', room='room:belfry', wall='north', size=[128, 208], surface=D.tex('dkwdr', [128, 208]), to='exit:bell'); D.ev('exit', 'exit', 'exit:up', title=T('Up to the bell and out on the ice', '爬上钟楼，回到冰面'))
D.add('exits', id='exit:tally', room='room:cellar', wall='south', size=[128, 192], surface=D.tex('dkwdr', [128, 208]), to='exit:inn')
D.ev('exit_inn', 'exit', 'exit:tally', title=T('A cellar door with a chalk mark', '画着粉笔记号的地窖门'), effects=[{'qbit': 150246}, {'text': T('Somebody has kept a tally on the inside: ONE CASK, MONKS. ONE CASK, MONKS. ONE CASK, MONKS. It goes on for a hundred years.', '门背后有人记着账：一桶，修士。一桶，修士。一桶，修士。足足记了一百年。')}])
# ---- doors
D.door('dorter', dd, ('rokdr', [128, 256]) if False else ('BeemDorC', [128, 128]))
D.ev('dorter', 'door', 'door:dorter', title=T('The dormitory door', '寝室的门'), action='open', condition={'qbit': 150245}, locked_text=T('Bolted from inside. A small brass plate says: SLEEPERS ONLY. The watchmen see to it.', '从里面闩上了。小铜牌上写着：只准睡觉的人进。由守夜人负责。'))
D.door('chapter', dc); D.ev('chapter', 'door', 'door:chapter', title=T('A heavy door', '沉重的门'), action='open')
# ---- what is written
D.plat('daybook', 'library', [-1488, 464], [96, 64], 56, ('the__oak', [192, 192]))
D.ev('daybook', 'script', 'plat:daybook', title=T("The abbot's day-book", '院长的日志'), effects=[{'lua': 'if clo_read then clo_read(1) end'}])
D.plat('chair', 'frater', [72, -1440], [96, 64], 120, ('the__oak', [192, 192])); D.ev('chair', 'script', 'plat:chair', title=T("The abbot's chair", '院长的椅子'), effects=[{'lua': 'if clo_read then clo_read(2) end'}])
D.plat('lastbed', 'dorter', [1760, 0], [96, 176], 36, ('CedHWal1', [128, 128])); D.ev('lastbed', 'script', 'plat:lastbed', title=T('The bed by the wall', '靠墙的那张床'), effects=[{'lua': 'if clo_read then clo_read(3) end'}])
D.plat('tomb', 'crypt', [-2024, -1552], [192, 96], 56, ('the__slab', [128, 128]))
D.read('tomb', 'plat:tomb', T('The newest stone', '最新的一块石板'), T('ODO, the last abbot. He counted three hundred and twelve in, and went back up the stair for the three hundred and thirteenth, with a lantern, in the snow. That night the ice came. There is a second, very small stone beside it. It has a paw on it, and no name; only: 313.', '奥多，末任院长。他数进来三百一十二个，提着灯，冒着雪，又上楼去找第三百一十三个。那天夜里，湖封冻了。旁边还有一块很小很小的石板，上面刻着一只爪印，没有名字，只有一个数：313。'))
for i, (x, y) in enumerate(((-2288, -1552), (-1760, -1552), (-2288, -1040), (-1760, -1040))): D.plat('grave%d' % i, 'crypt', [x, y], [96, 160] if False else [120, 72], 40, ('the__slab', [128, 128]))
for i, x in enumerate((880, 1072, 1264, 1456, 1648)):
    for j, y in enumerate((-328, 328)): D.plat('bed%d%d' % (i, j), 'dorter', [x, y], [88, 152], 34, ('CedHWal1', [128, 128]))
D.read('beds', 'plat:bed00', T('A bed, made', '铺好的床'), T('The blanket is folded back at one corner, as for a child. It has been folded back every evening for three hundred years.', '被子掀开了一角，就像给孩子铺的床那样。三百年来，天天晚上都有人把它掀开一角。'))
for i, y in enumerate((-1312, -960)): D.plat('table%d' % i, 'frater', [64, y], [288, 72], 48, ('the__oak', [192, 192]))
D.read('table', 'plat:table0', T('A long table', '长桌'), T('Bowls, spoons, a crust. Three hundred and thirteen places are laid, and one of them is on the floor.', '碗，勺子，一块面包皮。一共摆了三百一十三份餐具，有一份摆在地上。'))
D.plat('hearth', 'warming', [288, 1200], [112, 112], 40, ('CsBr128', [128, 128])); D.read('hearth', 'plat:hearth', T('The hearth', '壁炉'), T('Ashes, quite cold. A board over it: THE ONLY FIRE IN THE HOUSE. ONE HOUR EACH. DO NOT STAND STILL IN THE WALKS AFTER DARK; YOU WILL BE PUT TO BED.', '灰，早就凉透了。上面挂着一块板：全院只此一炉火，每人限烤一个钟头。天黑以后不许在回廊里站着不动，否则会有人送你上床。'))
# ---- who is here
for i, (rm, x, y, f) in enumerate((('walk_n', -624, 624, 315), ('walk_n', 624, 624, 225), ('walk_s', -624, -624, 45), ('walk_s', 624, -624, 135))): D.mon('watch%d' % i, rm, 541, [x, y], 1, hostile=False, immobile=True, facing=f)
for i, (rm, n, x, y, g) in enumerate((('stair', 483, 700, 1824, 2), ('stair', 483, 800, 1500, 2), ('stair', 483, 800, 1250, 2), ('warming', 628, -80, 900, 3), ('warming', 629, 240, 960, 3), ('warming', 629, -100, 1160, 3),
    ('frater', 547, -330, -1130, 4), ('frater', 548, 440, -1130, 4), ('frater', 629, 64, -1130, 4), ('frater', 547, -330, -1400, 4), ('frater', 547, 440, -1400, 4), ('frater', 548, 440, -860, 4), ('library', 532, -1100, 330, 5), ('library', 532, -1560, 590, 5), ('library', 629, -1000, 590, 5), ('library', 547, -1300, 590, 5),
    ('chapter', 549, -1168, -240, 6), ('chapter', 548, -1360, -100, 6), ('chapter', 548, -1360, -380, 6), ('chapter', 547, -980, -100, 6), ('chapter', 547, -980, -380, 6), ('crypt', 630, -2024, -1296, 7), ('crypt', 629, -2240, -1160, 7), ('crypt', 629, -1810, -1160, 7), ('crypt', 629, -2120, -1450, 7), ('crypt', 630, -1860, -1430, 7), ('crypt', 548, -2024, -1040, 7),
    ('drain', 590, -1040, -1735, 8), ('cellar', 590, 40, -1800, 8), ('cellar', 589, -160, -1880, 8), ('garth', 533, 0, 210, 9), ('garth', 532, 210, -200, 9), ('garth', 532, -210, -200, 9))): D.mon('m%d' % i, rm, n, [x, y], g)
D.chest('library', 'library', [-1616, 260], 4, 3); D.chest('crypt', 'crypt', [-2300, -1300], 5, 4, gold=600); D.chest('dorter', 'dorter', [832, 0], 3, 3) if False else None; D.chest('cellar', 'cellar', [140, -1900], 4, 3)
# ---- light: a lamp where somebody might still come, and the blue of the lake over the garth
for i, (rm, w, a) in enumerate((('warming', 'west', .5), ('frater', 'south', .15), ('frater', 'south', .85), ('library', 'north', .3), ('library', 'south', .7), ('chapter', 1, .5), ('chapter', 5, .5), ('crypt', 'south', .3), ('crypt', 'south', .7), ('cellar', 'west', .5), ('dorter', 'north', .5), ('dorter', 'south', .5))): D.torch('t%d' % i, rm, w, a, 128)
for i, (rm, x, y, r, c) in enumerate((('belfry', 0, 1824, 700, (170, 200, 225)), ('stair', 800, 1500, 700, (70, 100, 130)), ('warming', 84, 1000, 800, (190, 140, 90)), ('garth', 190, 190, 1500, (90, 170, 210)), ('walk_n', 0, 624, 900, (60, 105, 135)), ('walk_s', 0, -624, 900, (60, 105, 135)), ('walk_w', -624, 0, 700, (60, 105, 135)), ('walk_e', 624, 0, 700, (60, 105, 135)),
    ('dorter', 1310, 0, 1100, (170, 130, 90)), ('frater', 64, -1130, 1100, (170, 130, 95)), ('library', -1232, 464, 900, (165, 135, 95)), ('chapter', -1168, -240, 900, (110, 120, 170)), ('crypt', -2024, -1296, 900, (90, 110, 120)), ('drain', -1040, -1760, 600, (60, 90, 80)), ('cellar', -44, -1776, 700, (180, 135, 85)))): D.light('l%d' % i, rm, [x, y], r, tuple(int(v * (.4 if rm[:4] != 'gart' else .62)) for v in c))
for i, (rm, n, x, y) in enumerate((('cellar', 'bigbarel', 168, -1610), ('cellar', 'smlbarel', 60, -1610), ('library', 'Bucket', -840, 690))): D.deco('d%d' % i, rm, n, [x, y])
# ---- the look: pale stone, slate and frost. Pointed vaults over the walks, timber over the brothers, ice over the garth
A_, S_, R_, W_, I_, V_ = ('the__abst', (320, 320)), ('the__abfl', (288, 288)), ('the__abtr', (96, 96)), ('the__oak', (192, 192)), ('the__ice', (512, 512)), ('the__vault', (512, 512))
BM = ('the__beam', (256, 64)); PANE = ('the__pane', (64, 64)); B16 = [(20, R_)]
D.look('belfry warming dorter frater library', A_, S_, A_, B16, reveal=R_)
D.look('walk_n walk_s walk_w walk_e', A_, S_, A_, [(20, R_), (134, A_), (142, R_)], reveal=R_)
D.look('garth', A_, S_, I_, [(20, R_), (134, A_), (142, R_), (330, A_), (352, R_), (900, I_)], reveal=R_)
D.look('chapter', A_, S_, V_, B16, reveal=R_)
D.look('crypt cellar', ('the__cvdk', (560, 560)), S_, ('the__cvdk', (560, 560)), B16, reveal=R_)
D.look('stair down drain', ('the__cvdk', (560, 560)), ('the__abfl', (256, 256)), ('the__cvdk', (560, 560)))
for q in 'ns': vault(D, 'walk_' + q, F + 236, F + 344, 'x'); ribs(D, 'walk_' + q, 'x', (-468, -156, 156, 468), R_, pil=(28, 18))
for q in 'we': vault(D, 'walk_' + q, F + 236, F + 344, 'y'); ribs(D, 'walk_' + q, 'y', (-156, 156), R_, pil=(28, 18))
G = D.R['garth']; G['ceiling'] = F + 640; G['ceiling_levels'] = [{'ceiling': F + 1000, 'top_scale': .42, 'edge': D.sf(I_), 'surface': D.sf(I_)}]
for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)): G.setdefault('beams', []).append({'path': [[sx * 474, sy * 474], [sx * 214, sy * 214]], 'width': 40, 'depth': 40, 'bottom': F + 592, 'bottom_end': F + 944, 'surface': D.sf(R_)})
vault(D, 'dorter', F + 236, F + 470, 'x', W_); ribs(D, 'dorter', 'x', (900, 1104, 1312, 1520, 1724), BM, 26, 26); ties(D, 'dorter', 'x', (900, 1104, 1312, 1520, 1724), BM, 24, 26, 26)
vault(D, 'frater', F + 260, F + 500, 'x', W_); ribs(D, 'frater', 'x', (-320, -96, 128, 352, 520), BM, 26, 26); ties(D, 'frater', 'x', (-320, -96, 128, 352, 520), BM, 24, 28, 26)
vault(D, 'library', F + 232, F + 400, 'x', W_); ribs(D, 'library', 'x', (-1560, -1390, -1070, -900), BM, 24, 24); ties(D, 'library', 'x', (-1560, -1390, -1070, -900), BM, 22, 24, 24)
vault(D, 'warming', F + 244, F + 400, 'y', A_); ribs(D, 'warming', 'y', (880, 1160), R_, pil=(28, 18))
for k in ('dorter', 'frater', 'library', 'warming', 'crypt'): D.R[k].pop('pillars', None)
C_ = D.R['chapter']; C_['ceiling'] = F + 280; C_['ceiling_levels'] = [{'ceiling': F + 560, 'top_scale': .3, 'edge': D.sf(V_), 'surface': D.sf(V_)}]
for x, y in C_['outline']: C_.setdefault('beams', []).append({'path': [[round(-1168 + (x + 1168) * .985), round(-240 + (y + 240) * .985)], [round(-1168 + (x + 1168) * .3), round(-240 + (y + 240) * .3)]], 'width': 22, 'depth': 22, 'bottom': F + 260, 'bottom_end': F + 536, 'surface': D.sf(R_)})
vault(D, 'crypt', F - 320 + 220, F - 320 + 350, 'y', ('the__cvdk', (560, 560))); ribs(D, 'crypt', 'y', (-1560, -1296, -1040), R_, pil=(32, 24))
D.R['cellar']['ceiling'] = F - 128 + 232; D.rafters('cellar', 'y', 170, 24, 24)
B = D.R['belfry']; B['ceiling'] = 300; B['ceiling_levels'] = [{'ceiling': 700, 'top_scale': 0, 'edge': D.sf(W_), 'surface': D.sf(W_)}]
tunnel(D, 'stair', 176, 236, 30); tunnel(D, 'down', 176, 210, 30); tunnel(D, 'drain', 192, 210, 40)
# windows with the lake behind them, and books
panes(D, 'dorter', 'east', (120, 376, 632), 80, 92, 128, PANE); panes(D, 'dorter', 'north', (90, 298, 714, 920), 72, 92, 120, PANE); panes(D, 'dorter', 'south', (90, 298, 714, 920), 72, 92, 120, PANE)
panes(D, 'frater', 'south', (60, 290, 510, 740, 950), 84, 96, 140, PANE); panes(D, 'frater', 'east', (330,), 84, 96, 140, PANE); panes(D, 'library', 'west', (100, 360), 84, 92, 124, PANE)
panes(D, 'frater', 'west', (188,), 360, 60, 180, ('the__tap', (256, 128))); panes(D, 'crypt', 'west', (152, 412), 168, 28, 168, ('the__loft', (128, 128))); panes(D, 'crypt', 'east', (412,), 168, 28, 168, ('the__loft', (128, 128)))
for w in ('north', 'south', 'east', 'west'): panes(D, 'garth', w, (284, 596), 80, 372, 124, PANE)
for i, u in enumerate((-156, 156)):
    for q, (x, y, a, b) in enumerate(((u, 467, 40, 24), (u, -467, 40, 24), (467, u, 24, 40), (-467, u, 24, 40))): D.plat('pier%d%d' % (i, q), 'garth', [x, y], [a, b], 326, R_)
for i, u in enumerate((-310, 0, 310)):
    for q, (x, y, f) in enumerate(((u, 468, 270), (u, -468, 90), (468, u, 180), (-468, u, 0))): D.prop('icy%d%d' % (i, q), 'garth', 'icicles', [x, y], f, height=512)
D.prop('fount', 'garth', 'icefount', [0, 0], 0, block=(210, 210, 70))
for d in D.O['decorations']:
    if d['id'] == 'deco:fount': d['floor_height'] = F - 24   # it stands in the pool
D.swap('desk', 'daybook', facing=90); D.swap('longtable', 'table0', 'table1', facing=270); D.swap('abbotchair', 'chair', facing=90); D.swap('bunk', *['bed%d%d' % (i, j) for i in range(5) for j in range(2)], 'lastbed', facing=0)
for i, (x, y, f) in enumerate([(x, 712, 270) for x in (-1640, -1500, -1360, -1220, -1080, -940)] + [(x, 216, 90) for x in (-1460, -1320, -1040, -900)]): D.prop('sh%d' % i, 'library', 'bookcase', [x, y], f, block=(124, 42, 170))
for i, (rm, x, y, h) in enumerate((('frater', 16, -1136, F + 100), ('frater', 240, -1136, F + 100), ('frater', -208, -1136, F + 100), ('dorter', 1208, 0, F + 100), ('dorter', 1416, 0, F + 100), ('library', -1230, 464, F + 100))): D.prop('lamp%d' % i, rm, 'hanglamp', [x, y], 0, height=104)
for i, (x, y, f) in enumerate(((-1168, 40, 270), (-1168, -520, 90))): D.prop('pew%d' % i, 'chapter', 'pew', [x, y], f, block=(150, 40, 40))
for i, (x, y) in enumerate(((-420, 420), (420, -420))): D.prop('fang%d' % i, 'garth', 'icefangs', [x, y], 40 * i, block=(130, 130, 150))
D.prop('ghostcat', 'dorter', 'fleeces', [1560, 40], 30)
C_['levels'] = [{'id': 'level:sky', 'outline': [[-1168 + round(190 * __import__('math').cos((k + .5) * .785398)), -240 + round(190 * __import__('math').sin((k + .5) * .785398))] for k in range(8)], 'floor': F - 8, 'surface': D.sf(V_), 'notes': 'The same stars, underfoot.'}]
# ---- how they fight: the choir sings, the servants still lay the table, the abbots do not lie as still as they should
D.part('loose', 1, 'm0', 'm1', 'm2'); D.crew(1, 'stair', 2, [(483, 'loose', [800, 1650], [800, 1380], [620, 1120])])
D.part('shield', 2, 'm4', 'm5'); D.part('soldier', 2, 'm3'); D.crew(2, 'warming', 3, [(628, 'soldier', [-60, 1040], [220, 1130]), (547, 'caster', [60, 1200])])
D.crew(3, 'walk_s', 10, [(547, 'soldier', [-300, -624], [280, -624]), (548, 'captain', [0, -640])]); D.crew(3, 'walk_e', 10, [(547, 'soldier', [624, 160]), (628, 'soldier', [624, -200])]); D.crew(3, 'walk_w', 10, [(628, 'soldier', [-624, 200], [-624, -60])])
D.part('caster', 4, 'm6', 'm9', 'm10'); D.part('soldier', 4, 'm7'); D.part('shield', 4, 'm8'); D.part('chanter', 4, 'm11'); D.crew(4, 'frater', 4, [(629, 'shield', [-160, -1130], [260, -1130]), (628, 'soldier', [-160, -1420], [-160, -850], [300, -1420], [320, -850])])
D.part('soldier', 5, 'm12', 'm13'); D.part('shield', 5, 'm14'); D.part('caster', 5, 'm15'); D.crew(5, 'library', 5, [(548, 'chanter', [-1230, 330]), (547, 'caster', [-1000, 330], [-1560, 320])])
OWN = lambda own, base: own if D.PROPS else base
D.part('soldier', 6, 'm16', 'm17', 'm18', 'm19', 'm20'); D.crew(6, 'chapter', 6, [(OWN(20563, 549), 'choir', [-1330, -240])]); D.crew(6, 'chapter', 6, [(547, 'soldier', [-1168, -60], [-1168, -430])])
D.part('captain', 7, 'm21'); D.part('shield', 7, 'm22', 'm23', 'm24'); D.part('chanter', 7, 'm26'); D.part('soldier', 7, 'm25'); D.crew(7, 'crypt', 11, [(454, 'loose', [-2180, -1300], [-1880, -1160], [-1900, -1300]), (421, 'loose', [-2160, -1080], [-1900, -1040]), (422, 'captain', [-2060, -1440])])
D.ambush(11, [-2024, -1240], 230, 'The small stones shift, one after another. Nobody told the lay brothers that they might stay down.', '那些小石板一块接一块地挪开了。没人告诉过杂役修士，他们可以不用起来了。')
D.part('ooze', 8, 'm27', 'm28'); D.part('soldier', 8, 'm29'); D.crew(8, 'drain', 8, [(589, 'soldier', [-1300, -1480], [-760, -1760], [-520, -1760])]); D.crew(8, 'cellar', 8, [(589, 'soldier', [0, -1700], [-120, -1760]), (628, 'soldier', [90, -1840])])
D.part('soldier', 9, 'm30', 'm31', 'm32'); D.crew(9, 'garth', 9, [(133, 'soldier', [220, 180], [-220, 180])]); D.crew(10, 'dorter', 12, [(547, 'soldier', [1210, 120], [1590, -120])])
D.plat('slate', 'cellar', [-250, -1640], [24, 72], 72, ('the__oak', [192, 192])); D.ev('slate', 'script', 'plat:slate', title=T('A slate for the guests', '住客石板'), effects=[{'lua': 'if thread then thread(6) end'}])
D.host_done()
D.write()
