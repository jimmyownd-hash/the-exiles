"""The Dragoons' Stable (map 9684): Lord Ironfist's own cavalry lost their horses at the gate and dug in under the empty
mountain. A friendly hall at the front, a long stable whose dead still stand their watch, a tilting yard, a wyrm below,
and a way up onto the flat top of the mountain. Coordinates: x east, y north; the way in is in the east."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from dunlib import Dungeon, choices
D = Dungeon('stable'); T = D.T
D.theme('stable', ('D8wlC', [128, 256]), ('D8florE', [128, 128]), ('bmplnk', [256, 256]))
D.theme('rock', ('gset07', [256, 256]), ('D8florF', [128, 128]), ('gset07', [256, 256]))
D.theme('stall', ('CedVWal1', [128, 128]), ('T3OOR1', [128, 128]), ('bmplnk', [256, 256]))
R = {'depth': 24, 'step': 160}
# ---- rooms
D.oct('mouth', 'The mouth', 0, 0, 448, 416, 0, 320, 'rock', ambient=20)
D.path('way_in', 'The bridle path', [[-480, 0, 0], [-896, 0, -64]], 256, 256, 'rock')
D.poly('muster', 'The muster hall', [[-1920, -640], [-1088, -640], [-928, -480], [-928, 480], [-1088, 640], [-1920, 640], [-2080, 480], [-2080, -480]],
       -64, 320, 'stable', ambient=16, pillars=[{'outline': [[x - 32, y - 32], [x + 32, y - 32], [x + 32, y + 32], [x - 32, y + 32]]} for x in (-1760, -1248) for y in (-320, 320)])
D.box('bunks', 'The bunk room', -1824, -1376, -1184, -672, -64, 176, 'stable')
D.box('tack', 'The tack room', -1824, 672, -1184, 1184, -64, 192, 'stable')
D.box('long', 'The long stable', -4640, -192, -2112, 192, -64, 224, 'stable')
XS = [-2432, -3040, -3648, -4256]
STALLS = [('n1', XS[0], 1), ('s1', XS[0], -1), ('n2', XS[1], 1), ('s2', XS[1], -1), ('n3', XS[2], 1), ('s3', XS[2], -1), ('n4', XS[3], 1), ('s4', XS[3], -1)]
for k, x, s in STALLS:
    D.box('st_' + k, 'A stall', x - 176, 224 if s > 0 else -544, x + 176, 544 if s > 0 else -224, -64, 152, 'stall')
D.box('tilt', 'The tilting yard', -3104, 1312, -1184, 2016, -64, 352, 'stable', ambient=18)
D.box('armory', 'The armoury', -3712, 1440, -3136, 1888, -64, 160, 'stable')
D.path('slide', 'The way they dragged them', [[-4256, 576, -64], [-4256, 1024, -192], [-4800, 1472, -352], [-5376, 1472, -448]], 256, 240, 'rock')
D.poly('lair', "The wyrm's larder", [[-6880, 480], [-6176, 384], [-5600, 704], [-5408, 1200], [-5408, 1760], [-5728, 2240], [-6240, 2432], [-6496, 2432], [-7040, 2176], [-7264, 1568], [-7200, 896]],
       -448, 352, 'rock', ambient=14, rough=R,
       pillars=[{'outline': [[-6240, 1040], [-6048, 1024], [-6016, 1200], [-6176, 1264]]}, {'outline': [[-6560, 1760], [-6400, 1712], [-6336, 1872], [-6512, 1936]]}],
       levels=[{'id': 'level:shelf', 'outline': [[-7136, 960], [-6784, 896], [-6784, 1280], [-6880, 1536], [-7168, 1504]], 'floor': -320, 'notes': "The wyrm's shelf."}],
       flights=[{'from': [-6480, 1216], 'to': [-6784, 1216], 'width': 192}])
D.path('chimney', 'The chimney path', [[-6368, 2464, -448], [-6368, 2880, -320], [-5760, 3200, -160], [-5120, 3200, 0]], 224, 240, 'rock')
D.oct('crown', 'Under the ring of stones', -4704, 3200, 384, 320, 0, 256, 'rock', ambient=22)
# ---- openings
D.open('mouth', 'way_in'); D.open('way_in', 'muster', 'full', 224)
D.open('muster', 'bunks', 160, 200); D.open('muster', 'tack', 160, 200); D.open('muster', 'long', 288, 176, shape='arch', apex=256)
for k, x, s in STALLS: D.open('long', 'st_' + k, 224, 200)
gate = D.open('tack', 'tilt', 192, 200); arm = D.open('tilt', 'armory', 160, 200)
loose = D.open('st_n4', 'slide', 160, 200)
D.open('slide', 'lair', 'full', 'full'); D.open('lair', 'chimney', 'full', 'full'); D.open('chimney', 'crown', 'full', 'full')
D.start = {'room': 'room:mouth', 'at': [160, 0], 'facing': 'w'}
D.add('exits', id='exit:mouth', room='room:mouth', wall='east', size=[192, 256], surface=D.tex('rhdr1', [192, 256]), to='exit:pass')
D.ev('exit', 'exit', 'exit:mouth', title=T('Leave the stable', '离开马厩'))
D.add('exits', id='exit:crown', room='room:crown', wall='east', size=[160, 224], surface=D.tex('d2trpdor', [160, 224]), to='exit:mesa')
D.ev('exit_top', 'exit', 'exit:crown', title=T('A slab with daylight round its edges', '一块四周透着天光的石板'),
     effects=[{'qbit': 150108}, {'text': T('You put your shoulders to the slab and come up in the middle of a ring of old stones, with the sea on three sides. So the empty mountain was never empty. It was a roof.',
                                         '你们用肩膀顶开石板，从一圈古石中间冒了出来，三面都是海。原来这座空山从来就不空，它是一座屋顶。')}])
# ---- light: torches on the walls of the lived-in part, faint rock light below
D.light('mouth', 'mouth', [200, 0], 1200, (220, 215, 190)); D.light('muster', 'muster', [-1504, 0], 1300, (210, 160, 100))
for i, (rm, w, a) in enumerate([('muster', 'north', .12), ('muster', 'north', .88), ('muster', 'south', .12), ('muster', 'south', .88), ('bunks', 'east', .5), ('tack', 'west', .5),
                                ('tilt', 'north', .2), ('tilt', 'north', .5), ('tilt', 'north', .8), ('tilt', 'south', .93), ('armory', 'west', .5)]): D.torch('torch_%d' % i, rm, w, a)
D.light('bunks', 'bunks', [-1504, -1024], 700, (190, 140, 90)); D.light('tack', 'tack', [-1504, 928], 700, (200, 150, 95))
for i, x in enumerate((-2736, -3344, -3952)):
    D.torch('long_n%d' % i, 'long', 'north', round((-2112 - x) / 2528, 3)); D.light('long_%d' % i, 'long', [x, 0], 800, (150, 140, 120))
D.light('long_end', 'long', [-4480, 0], 600, (90, 110, 130))
D.light('tilt_a', 'tilt', [-1664, 1664], 1000, (210, 165, 105)); D.light('tilt_b', 'tilt', [-2624, 1664], 1000, (210, 165, 105)); D.light('armory', 'armory', [-3424, 1664], 600, (200, 160, 110))
D.light('slide', 'slide', [-4600, 1300], 700, (90, 100, 110)); D.light('lair_a', 'lair', [-5760, 1472], 1200, (120, 125, 120)); D.light('lair_b', 'lair', [-6880, 1216], 1100, (170, 110, 80))
D.light('chimney', 'chimney', [-6100, 3020], 800, (120, 130, 140)); D.light('crown', 'crown', [-4500, 3200], 1000, (225, 225, 205))
# ---- the muster hall: the living, their fire, their kit against the walls
D.deco('fire', 'muster', 'ckfyr00', [-1048, 400])
for i, (x, y) in enumerate([(-1152, 448), (-1000, 296), (-1136, 352)]): D.plat('log_%d' % i, 'muster', [x, y], [56, 40], 28, ('bmplnk', [256, 256]))
for i, (x, y, w, h) in enumerate([(-1984, 288, 144, 224), (-1984, -304, 144, 224), (-1040, -400, 160, 128)]): D.straw('straw_%d' % i, 'muster', [x, y], [w, h])
D.deco('keg', 'muster', 'smlbarel', [-1200, -592]); D.deco('barrel', 'muster', 'bigbarel', [-1104, -560])
D.deco('banner', 'muster', 'fla3__01', [-2032, 416])
D.mon('pike', 'muster', 586, [-1296, -160], 24, hostile=False, npc=7136, immobile=True, facing=20)
D.mon('trooper_a', 'muster', 586, [-1680, 176], 1, hostile=False); D.mon('trooper_b', 'muster', 586, [-1840, -240], 1, hostile=False)
D.plat('trough', 'muster', [-1776, -600], [128, 64], 40, ('D8wlC', [128, 256]))
D.ev('trough', 'script', 'plat:trough', title=T('The horse trough', '饮马槽'), condition={'not': {'stat': {'name': 'SpeedBonus', 'at_least': 10}}},
     else_effects=[{'text': T('Refreshing!', '真提神！')}],
     effects=[{'set': {'var': 'SpeedBonus', 'value': 10}}, {'text': T('Cold, and it tastes faintly of horse. +10 Speed temporary.', '冰凉，隐约有股马味。速度暂时 +10。')}])
# ---- the bunk room: the ones the cough took, and the roll
for i, (x, y) in enumerate([(-1744, -1280), (-1504, -1280), (-1264, -1280), (-1744, -832), (-1264, -832)]):
    D.plat('bunk_%d' % i, 'bunks', [x, y], [96, 160], 36, ('bedside', [64, 32]), top_surface=D.tex('bedtop', [64, 128]))
D.plat('desk', 'bunks', [-1264, -1056], [64, 96], 44, ('deskside', [64, 64]), top_surface=D.tex('desktop', [64, 64]))
D.ev('roll', 'script', 'plat:desk', title=T("The sergeant's desk", '军士的桌子'), condition={'not': {'map_var': 'roll_taken'}},
     else_effects=[{'text': T('An inkpot, long dry.', '一只早就干了的墨水瓶。')}],
     effects=[{'set': {'var': {'map_var': 'roll_taken'}, 'value': 1}}, {'give_item': 14118}, {'qbit': 150139},
              {'message': T('The muster roll of the Ironfist Dragoons. Forty riders. Seven horses: Ash, Bramble, Cinder, Dapple, Ember, Fool\'s Gold, Grey Lady. Beside every horse, in the same careful hand: absent, expected back.',
                            '艾恩法斯特龙骑士团的点名册。骑手四十名，战马七匹：灰烬、荆棘、煤渣、花斑、余火、愚人金、灰夫人。每匹马的名字旁边，都用同一种工整的笔迹写着：缺席，应会归队。')}])
for i, (x, y) in enumerate([(-1616, -1088), (-1408, -960), (-1504, -1152)]): D.mon('cough_%d' % i, 'bunks', 628, [x, y], 3, name='Dead Trooper')
# ---- the tack room
D.plat('rack', 'tack', [-1792, 928], [48, 320], 64, ('CedHWal1', [128, 128]))
D.read('rack', 'plat:rack', T('A saddle rack', '马鞍架'), T('Forty saddles, soaped and polished this week. Under them, in chalk: Mount first. Under that, in other chalk: mount WHAT.',
                                                       '四十副马鞍，这个星期刚擦过油。下面用粉笔写着：先上马。再下面是另一种笔迹：上什么马？'))
D.straw('hay_t', 'tack', [-1290, 1080], [176, 160]); D.chest('tack', 'tack', [-1248, 816], 3, 3, gold=200)
# ---- the long stable: the dead troopers on watch, eight stalls, seven names
NAMES = [('n1', 'Ash', '灰烬', 'He bit everyone but the farrier.', '除了蹄铁匠，他谁都咬。'),
         ('s1', 'Bramble', '荆棘', 'She could open any gate ever hung.', '没有哪道门是她弄不开的。'),
         ('n2', 'Cinder', '煤渣', 'He was afraid of geese.', '他怕鹅。'),
         ('s2', 'Dapple', '花斑', 'She carried two riders out of Varn, and one of them was the cook.', '她从瓦恩驮出来两个人，其中一个是厨子。'),
         ('n3', 'Ember', '余火', 'He would only go forward. It was a virtue until the cliff.', '他只肯往前走。在悬崖之前，这一直是优点。'),
         ('s3', "Fool's Gold", '愚人金', 'Bought as a mare.', '买的时候说是匹母马。'),
         ('s4', 'Grey Lady', '灰夫人', 'The captain still brushes this stall.', '队长至今还来刷洗这个马栏。'),
         ('n4', 'No name', '没有名字', '', '')]
for k, en, cn, l, lz in NAMES:
    x, s = [(a, b) for q, a, b in STALLS if q == k][0]
    D.straw('bed_' + k, 'st_' + k, [x - 24, s * 416], [256, 208])
    if k == 'n4': continue
    D.plat('m_' + k, 'st_' + k, [x + 136, s * 500], [64, 64], 48, ('CedHWal1', [128, 128]))
    D.read('m_' + k, 'plat:m_' + k, T('A manger: ' + en, '马槽：' + cn), T('Carved over the manger: %s. %s The oats are fresh.' % (en, l), '马槽上刻着：%s。%s燕麦是新添的。' % (cn, lz)))
D.door('loose', loose, ('CedVWal1', [128, 128]), 'slide_left', secret=True)
D.ev('loose', 'door', 'door:loose', title=T('Loose boards', '松动的木板'), action='open', condition={'qbit': 150105},
     locked_text=T('An eighth stall, and no name over it. The boards at the back sound hollow. How many horses were on the roll?', '第八个马栏，上面没有名字。后面的木板敲着是空的。点名册上到底有几匹马？'))
D.plat('post', 'long', [-2240, -128], [32, 32], 96, ('CedVWal1', [128, 128]))
D.ev('rollcall', 'script', 'plat:post', title=T('The duty post', '值勤柱'), condition={'all': [{'item': 14118}, {'not': {'qbit': 150105}}]},
     else_effects=[{'text': T('A post with forty nails in it, one for each man who has the watch. Someone ought to call the roll.', '一根柱子，上面钉着四十枚钉子，每枚代表一个值勤的人。该有人来点个名了。')}],
     effects=[{'qbit': 150105}, {'hide_actors': 2},
              {'message': T('You read the roll aloud, name by name. Down the stable, bone hands come up in salute. At the last name you find the words written for you at the foot of the page, and you say them: The watch is relieved. They fall out in good order, and are gone. The roll lists seven horses. You count eight stalls.',
                            '你们一个名字一个名字地念完点名册。马厩深处，一只只白骨的手举起来敬礼。念到最后，你们发现页脚早就替你们写好了一句话，于是照着念了出来：换岗，解散。他们列队退场，不见了。点名册上写着七匹马，你们数了数，马栏有八个。')}])
D.ev('rollcall_load', 'script', None, trigger='load', condition={'qbit': 150105}, effects=[{'hide_actors': 2}])
for i, (x, y) in enumerate([(-2720, 96), (-2720, -96), (-3344, 96), (-3344, -96), (-3968, 96), (-3968, -96)]):
    D.mon('watch_%d' % i, 'long', 629 if i % 2 else 628, [x, y], 2, facing=0, name='Dead Trooper')
D.torch('lantern', 'long', 'south', .97)
# ---- the tilting yard: four plates, a charge
PL = [('walk', 'Walk', '慢步', [-1504, 1824]), ('trot', 'Trot', '快步', [-2688, 1472]), ('canter', 'Canter', '跑步', [-1952, 1472]), ('charge', 'Charge', '冲锋', [-2816, 1856])]
for i, (k, en, cn, at) in enumerate(PL):
    D.plat('p_' + k, 'tilt', at, [128, 128], 8, ('D7flor1', [128, 128]))
    D.plat('t_' + k, 'tilt', [at[0] + 104, at[1] + 40], [24, 24], 72, ('CedVWal1', [128, 128]))
    D.read('t_' + k, 'plat:t_' + k, T('A post: ' + en, '木桩：' + cn), T('Burned into the post: %s.' % en.upper(), '木桩上烙着两个字：%s。' % cn))
    f = ['ride%d' % j for j in range(4)]
    if i == 0:
        D.ev('p_walk', 'script', 'plat:p_walk', trigger='step', condition={'not': {'map_var': 'ridden'}},
             effects=[{'set': {'var': {'map_var': f[0]}, 'value': 1}}] + [{'set': {'var': {'map_var': q}, 'value': 0}} for q in f[1:3]] + [{'text': T('The plate sinks a finger under your boot. Somewhere a chain takes up its slack.', '石板在脚下沉了一指。不知哪里，一条铁链绷紧了。')}])
    elif i < 3:
        D.ev('p_' + k, 'script', 'plat:p_' + k, trigger='step', condition={'all': [{'map_var': f[i - 1]}, {'not': {'map_var': f[i]}}, {'not': {'map_var': 'ridden'}}]},
             effects=[{'set': {'var': {'map_var': f[i]}, 'value': 1}}, {'text': T('The chain rattles on. Faster now.', '铁链哗啦啦又走了一截。更快了。')}])
    else:
        D.ev('p_charge', 'script', 'plat:p_charge', trigger='step', condition={'all': [{'map_var': f[2]}, {'not': {'map_var': 'ridden'}}]},
             else_effects=[{'set': {'var': {'map_var': q}, 'value': 0}} for q in f[:3]] + [{'text': T('The chain runs back. No horse charges from a standstill.', '铁链倒了回去。没有哪匹马能从原地直接冲锋。')}],
             opens=['door:arm'], effects=[{'set': {'var': {'map_var': 'ridden'}, 'value': 1}}, {'text': T('The gate in the west flies up. For a moment you could swear you heard hooves.', '西边的闸门猛地升起。有那么一瞬间，你们敢发誓听见了马蹄声。')}])
D.door('arm', arm, ('the__horsd', [160, 200]))
D.ev('arm', 'door', 'door:arm', title=T('A gate with a horse on it', '刻着马的闸门'), action='open', condition={'map_var': 'ridden'},
     locked_text=T('Painted across the gate: earn it. A horse walks before it trots.', '闸门上刷着：自己挣来的才算数。马得先慢步，再快步。'))
D.plat('quintain', 'tilt', [-2144, 1664], [48, 48], 144, ('CedVWal1', [128, 128]))
D.read('quintain', 'plat:quintain', T('The quintain', '枪靶'), T('A straw knight on a swinging arm. Someone has sewn a moustache on him. Riders of the Ironfist Dragoons practise here every morning, on foot, holding their own reins.',
                                                             '一个装在转臂上的草扎骑士，不知谁给他缝了一撇胡子。龙骑士团的骑手每天早上都在这儿操练，徒步，自己牵着自己的缰绳。'))
D.deco('hay_a', 'tilt', 'haybale2', [-2972, 1884])
D.chest('armory', 'armory', [-3632, 1664], 4, 4, gold=400, items=[14142])
D.deco('arm_barrel', 'armory', 'bigbarel', [-3664, 1840]); D.deco('arm_keg', 'armory', 'smlbarel', [-3560, 1840])
# ---- below: bats, the wyrm and what it kept
for i, (x, y) in enumerate([(-4256, 960), (-4640, 1344), (-5088, 1472)]): D.mon('bat_%d' % i, 'slide', 483, [x, y], 4, above_floor=96)
for i, (x, y) in enumerate([(-5696, 1024), (-5792, 1920)]): D.mon('young_%d' % i, 'lair', 496, [x, y], 5, name='Larder Cockatrice')
for i, (n, x, y) in enumerate([(621, -1500, 900), (621, -1700, 1040), (620, -1600, 800)]): D.mon('tackrat_%d' % i, 'tack', n, [x, y], 7)
for i, (n, x, y) in enumerate([(629, -2944, 1440), (628, -2900, 1690), (628, -1344, 1440), (629, -1344, 1900)]): D.mon('tilt_%d' % i, 'tilt', n, [x, y], 2, name='Dead Trooper')
for i, (n, x, y) in enumerate([(482, -4256, 768), (482, -4860, 1472)]): D.mon('bat2_%d' % i, 'slide', n, [x, y], 4, above_floor=96)
for i, (n, x, y) in enumerate([(496, -6400, 2100), (496, -6200, 800)]): D.mon('young2_%d' % i, 'lair', n, [x, y], 5, name='Larder Cockatrice')
for i, (n, x, y) in enumerate([(482, -6368, 2800), (482, -5600, 3200), (483, -6000, 3090)]): D.mon('chim_%d' % i, 'chimney', n, [x, y], 8, above_floor=96)
D.ev('pike_gone', 'script', None, trigger='load', condition={'qbit': 150103}, effects=[{'hide_actors': 24}])
D.boss('wyrm', 'lair', 20506, 424, [-6640, 1600], 6, name='Old Glutton')
T('Old Glutton', '老饕')
for i, (x, y, n) in enumerate([(-6080, 640, 'dec19'), (-5632, 1504, 'dec19'), (-6624, 2208, '7dec18'), (-5936, 2200, 'dec19'), (-6976, 1920, 'sklplrev')]): D.deco('bones_%d' % i, 'lair', n, [x, y])
D.ev('wyrm_dead', 'script', None, trigger='timer', every=2, condition={'all': [{'kills': {'group': 6}}, {'not': {'qbit': 150106}}]},
     effects=[{'lua': 'evt.PlaySound(43044)'}, {'qbit': 150106}, {'text': T('Something very old and very well fed stops moving. In its larder lie seven sets of horseshoes.', '一头很老、也吃得很好的东西不动了。它的食橱里，躺着七副马蹄铁。')}])
D.plat('hoard', 'lair', [-7024, 1376], [96, 64], 40, ('gset07', [256, 256]), )
D.ev('horn', 'script', 'plat:hoard', title=T('A heap of bridles', '一堆笼头'), condition={'all': [{'qbit': 150106}, {'not': {'map_var': 'horn_taken'}}]},
     else_effects=[{'text': T('Seven bridles, laid out with care. You leave them as they are.', '七副笼头，摆得整整齐齐。你们没有去动它们。')}],
     effects=[{'set': {'var': {'map_var': 'horn_taken'}, 'value': 1}}, {'give_item': 14119},
              {'message': T('Seven bridles, and among them the company horn, dented but whole. The wyrm ate the horses and kept everything that shone. Up the chimney path, daylight falls on the wall.',
                            '七副笼头，中间躺着骑兵团的号角，瘪了几处，但没有破。这条龙吃了马，把亮闪闪的东西都留了下来。顺着烟道小路往上，墙上落着一缕天光。')}])
D.swap('bridles', 'hoard', facing=0)
if D.PROPS:
    D.O['decorations'].append({**D.O['decorations'][-1], 'id': 'deco:hornlies', 'decoration': 'the_exiles_dullhorn'}); D.O['decorations'][-1].pop('inside', None) if False else None
    next(e for e in D.E if e['id'] == 'evt:horn')['effects'].insert(0, {'hide': 'deco:hornlies'})
    _h = next(e for e in D.E if e['id'] == 'evt:horn'); D.E.append({**_h, 'id': 'evt:horn_b', 'source': 'deco:hornlies'})   # a click on the horn itself does the same
    D.ev('hornlies_load', 'script', None, trigger='load', condition={'map_var': 'horn_taken'}, effects=[{'hide': 'deco:hornlies'}])
D.light('hoardglow', 'lair', [-6980, 1376], 260, (255, 170, 80))
D.chest('hoard', 'lair', [-7008, 1088], 4, 4, gold=500)
# ---- 0.6.0 ways round: the hay road from the armoury down into Ember's stall, and the gap Bramble made
D.path('loft', 'The hay road', [[-3648, 576, -64], [-3648, 960, -64], [-3520, 1180, -64], [-3520, 1408, -64]], 160, 200, 'stall')
D.open('armory', 'loft', 'full', 200)
hay = D.open('st_n3', 'loft', 'full', 200)
D.door('hay', hay, ('CedVWal1', [128, 128]))
D.ev('hay', 'door', 'door:hay', title=T('A hay gate', '草料闸门'), action='open', condition={'map_var': 'hay_up'}, locked_text=T('A gate of boards, wound shut from the other side. Hay dust sifts through the cracks.', '一道木板闸门，从另一头绞紧了。缝里漏出细细的草屑。'))
D.add('switches', id='sw:winch', room='room:armory', kind='lever', wall='south', along=.8)
D.ev('winch', 'script', 'sw:winch', title=T('A hay winch', '草料绞盘'), condition={'not': {'map_var': 'hay_up'}}, else_effects=[{'text': T('Wound tight. Somebody has scratched on the drum: feed them first.', '已经绞紧了。绞盘上刻着一行字：先喂马。')}],
     opens=['door:hay'], effects=[{'set': {'var': {'map_var': 'hay_up'}, 'value': 1}}, {'text': T('You lean on the handle. Far down the hay road a gate goes up, in the stall of the horse that would only go forward.', '你们压动把手。草料道的尽头，一道闸门升了起来，就在那匹只肯往前走的马的马栏里。')}])
D.light('loft', 'loft', [-3648, 900], 600, (170, 140, 95))
D.path('gap', 'The way Bramble took', [[-2432, -576, -64], [-2432, -1024, -64], [-1856, -1024, -64]], 128, 200, 'stall')
D.open('st_s1', 'gap', 'full', 200); D.open('gap', 'bunks', 'full', 200)
D.light('gap', 'gap', [-2400, -980], 500, (150, 125, 90))
for i, (x, y) in enumerate([(-2432, -900), (-2120, -1024)]): D.mon('gaprat_%d' % i, 'gap', 620, [x, y], 7)
# ---- something of each horse
D.plat('k_ash', 'st_n1', [-2592, 256], [24, 24], 80, ('CedVWal1', [128, 128]))
D.read('k_ash', 'plat:k_ash', T('A gnawed post', '啃过的木桩'), T('Tooth marks, in rows. Above them a list of names, each with a date and a finger. The farrier is not on it.', '一排排牙印。上面列着一串人名，每个名字后面写着日期和一根手指。蹄铁匠不在里头。'))
D.plat('k_bramble', 'st_s1', [-2584, -500], [48, 32], 40, ('CedHWal1', [128, 128]))
D.read('k_bramble', 'plat:k_bramble', T('Seven broken latches', '七只坏掉的门闩'), T('Seven latches, each stronger than the last. Behind them the boards have been pushed out, and the hole goes all the way to the bunk room. She used to come and steal the bread.', '七只门闩，一只比一只结实。后面的木板被顶开了，洞一直通到铺房。她从前常溜过去偷面包。'))
D.plat('k_goose', 'st_n2', [-3176, 280], [40, 40], 24, ('straw', [128, 128]))
D.read('k_goose', 'plat:k_goose', T('A goose made of straw', '一只草扎的鹅'), T('Flattened, with one hoofprint in the middle of it. Somebody wrote on the wall: he won, in the end.', '已经扁了，正中间有一只蹄印。墙上有人写着：到底还是他赢了。'))
D.plat('k_ladle', 'st_s2', [-3176, -280], [48, 32], 44, ('CedHWal1', [128, 128]))
D.read('k_ladle', 'plat:k_ladle', T('A soup ladle on a cushion', '垫子上的一把汤勺'), T('Kept polished. The label says: Presented by the cook, who was the second rider, and who would like it known that he was not screaming.', '擦得锃亮。标签上写着：厨子敬赠。他就是当年骑在后面的那位，并请各位知悉，当时他没有尖叫。'))
D.plat('k_gold', 'st_s3', [-3784, -280], [40, 32], 36, ('CedHWal1', [128, 128]))
D.read('k_gold', 'plat:k_gold', T('A lump of gold in the straw', '草堆里的一块金子'), T('You pick it up. It is heavy, bright, and pyrite. You put it back where you found it, for the next one.', '你们捡了起来。沉甸甸，亮闪闪，是黄铁矿。你们把它放回原处，留给下一位。'))
D.deco('k_bucket', 'st_s4', 'Bucket', [-4112, -292], floor_height=-20)   # on the bench, by the wet brush
D.deco('k_bucket2', 'tack', 'Bucket', [-1790, 1146])
D.plat('k_brush', 'st_s4', [-4112, -276], [64, 88], 44, ('CedHWal1', [128, 128]))
D.read('k_brush', 'plat:k_brush', T('A brush, still wet', '一把刷子，还是湿的'), T('Forty thousand strokes, says the tally on the wall, and no horse. The captain is one short of today.', '墙上记着数：四万下，一匹马也没有。今天的份，队长还差最后一下。'))
# ==== 0.7.0 the look. A cavalry house: tan ashlar over dark boards, timber overhead, crimson and brass; the stables cold and
# grey with their dead; and below, where the wyrm sleeps, rock with fire in its cracks.
EMB = ('d3dwal1', (256, 256))
D.look('muster tilt armory', ('tav128wl', (128, 256)), ('d8florc', (128, 128)), ('dkwbwl', (256, 256)), [(16, ('bemdk2', (128, 16))), (80, ('bemhwal1', (256, 64))), (92, ('bemh16c', (256, 12)))], reveal=('bmplnk', (256, 256)))
D.look('bunks', ('px1ctr', (128, 240)), ('t4f1', (128, 128)), ('bmplnk', (256, 256)), reveal=('bmplnk', (256, 256)))
D.look('tack', ('vh3ctr', (128, 256)), ('t4f1', (128, 128)), ('bmplnk', (256, 256)), reveal=('bmplnk', (256, 256)))
D.look('long', ('d8wldtrm', (256, 64)), ('d8florf', (128, 128)), ('dkwbwl', (256, 256)), [(224, ('d8wlc', (128, 224)))], reveal=('bmplnk', (256, 256)))
D.look(' '.join('st_' + k for k, _, _ in STALLS) + ' loft gap', ('dkwbwl', (192, 192)), ('straw', (256, 256)), ('bmplnk', (256, 256)), [(20, ('bemdk2', (128, 16))), (120, ('dkwbwl', (192, 192))), (132, ('bemh16c', (256, 12)))])
D.look('mouth way_in crown', ('gset07', (256, 256)), ('d8florf', (128, 128)), ('gset07', (256, 256)))
D.look('slide chimney', ('t3dwal1', (256, 256)), ('t3oor3', (128, 128)), ('d3ll6', (256, 256)))
D.look('lair', EMB, ('t3oor3', (128, 128)), ('d3ll6', (256, 256)))
D.rafters('muster', 'y', 256, 28, 28); D.rafters('tilt', 'y', 240, 28, 32); D.rafters('long', 'y', 304, 24, 24); D.rafters('bunks', 'x', 176, 20, 20); D.rafters('tack', 'x', 170, 20, 20); D.rafters('armory', 'y', 190, 20, 20)
# ---- what stands where a plain block stood
D.swap('saddlerack', 'rack', facing=270); D.swap('trough', 'trough'); D.swap('bunk', *['bunk_%d' % i for i in range(3)], facing=270); D.swap('bunk', 'bunk_3', 'bunk_4', facing=90)
D.swap('desk', 'desk', facing=180); D.swap('dutypost', 'post', facing=90); D.swap('quintain', 'quintain', facing=0)
for k, x, s in STALLS:
    if k != 'n4': D.swap('manger', 'm_' + k, facing=270 if s > 0 else 90)
D.swap('tiltpost', 't_walk', 't_trot', 't_canter', 't_charge', facing=0)
D.swap('stool', 'log_0', 'log_1', 'log_2'); D.posts('muster', ('tav128wl', (128, 256)))
# ---- on the walls and in the corners
for i, (rm, w, a, h) in enumerate([('muster', 'north', .3, 96), ('muster', 'north', .7, 96), ('muster', 'south', .3, 96), ('tilt', 'north', .35, 104), ('tilt', 'north', .65, 104), ('tilt', 'south', .5, 104)]): D.prop('ban%d' % i, rm, 'banner', wall=w, along=a, height=h)
for i, (rm, w, a) in enumerate([('armory', 'north', .28), ('armory', 'north', .74), ('tilt', 'south', .28), ('tilt', 'south', .66), ('muster', 'south', .78)]): D.prop('lan%d' % i, rm, 'lances', wall=w, along=a, height=0)
for i, (rm, w, a) in enumerate([('tack', 'south', .22), ('tack', 'south', .8), ('tack', 'north', .15), ('st_n1', 'west', .3), ('st_s4', 'west', .6)]): D.prop('tk%d' % i, rm, 'tack', wall=w, along=a, height=52)
D.prop('hay0', 'tilt', 'haypile', [-3000, 1420], 0, block=(110, 90, 50)); D.prop('hay1', 'st_n4', 'haypile', [-4150, 460], 90); D.prop('hay2', 'muster', 'haypile', [-1980, 300], 300, block=(110, 90, 50))
for i, (rm, x, y, z) in enumerate([('muster', -1504, -192, 250), ('muster', -1504, 192, 250), ('long', -2736, 0, 150), ('long', -3344, 0, 150), ('long', -3952, 0, 150), ('tack', -1504, 850, 126), ('bunks', -1504, -900, 110), ('armory', -3424, 1664, 90)]): D.prop('lamp%d' % i, rm, 'hanglamp', [x, y], 0, height=z, hangs=True)
# ---- the seven: seen only once the roll has been called
for k, x, s in STALLS:
    if k != 'n4': D.prop('gh_' + k, 'st_' + k, 'ghosthorse', [x - 30, s * 420], 270 if s > 0 else 90, hidden=True)
if D.PROPS:
    show = [{'show': 'deco:gh_' + k} for k, _, _ in STALLS if k != 'n4']
    for e in D.E:
        if e['id'] == 'evt:rollcall': e['effects'][1:1] = show
        if e['id'] == 'evt:rollcall_load': e['effects'] = show + e['effects']
for i, (x, y) in enumerate([(-5700, 800), (-6900, 700), (-6470, 2270)]): D.deco('stal%d' % i, 'lair', 'stlmite%d' % (i + 1), [x, y])
# ---- light: amber where people live, blue among the dead, fire below
for i, (x, y) in enumerate([(-4860, 3420), (-4560, 2980)]): D.prop('crg%d' % i, 'crown', 'glowcaps', [x, y], 40 + 130 * i)
D.prop('crc', 'crown', 'crystals', [-4560, 3420], 200)
LT = {'muster': (204, 138, 74), 'tilt_a': (230, 160, 92), 'tilt_b': (230, 160, 92), 'armory': (190, 134, 78), 'tack': (226, 158, 92), 'bunks': (150, 104, 60), 'long_0': (112, 136, 186), 'long_1': (96, 128, 196), 'long_2': (84, 120, 206), 'long_end': (80, 120, 220),
      'slide': (200, 92, 40), 'lair_a': (250, 120, 48), 'lair_b': (255, 96, 34), 'chimney': (190, 110, 70), 'crown': (190, 214, 236), 'mouth': (206, 216, 226)}
for l in D.O['lights']: l['color'] = list(LT.get(l['id'][6:], l['color']))
D.write()
