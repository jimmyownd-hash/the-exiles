"""The Shepherds' Fold (map 9685): the winter house of the Brotherhood of the Fold, dug into the south downs. Earth and
timber where the shepherds built; white marble where the Givers paid. Four pens round a shearing floor, and the rule of
the house: every door's key is kept behind another door. Coordinates: x east, y north; the way in is in the west."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from dunlib import Dungeon, choices
D = Dungeon('earth'); T = D.T
D.theme('earth', ('d6wlactr', [128, 256]), ('d6flora', [128, 128]), ('d6roofa', [128, 128]))
D.theme('marble', ('t1w11a', [128, 256]), ('OFlr1', [128, 128]), ('t1c2', [64, 64]))
D.theme('chapel', ('T1wl9ctS', [128, 256]), ('t1f3', [128, 128]), ('OCeil', [128, 128]))
D.theme('hole', ('d2ceil4', [256, 256]), ('D2flor5', [128, 128]), ('d2ceil4', [256, 256]))
KB, KS, KT, KC, CHIMES, WOOL = 14120, 14121, 14122, 14123, 14124, 14125
sq = lambda x, y, r=28: {'outline': [[x - r, y - r], [x + r, y - r], [x + r, y + r], [x - r, y + r]]}
# ---- rooms
D.box('porch', 'The lambing porch', -2496, -192, -2080, 192, 0, 224, 'earth', ambient=20)
D.path('lane', 'The sheep run', [[-2048, 0, 0], [-752, 0, -96]], 256, 208, 'earth')
D.oct('hub', 'The shearing floor', 0, 0, 720, 720, -96, 256, 'earth', ambient=16, pillars=[sq(-352, -352), sq(352, -352), sq(352, 352), sq(-352, 352)],
      levels=[{'id': 'level:floor', 'outline': [[-192, -192], [192, -192], [192, 192], [-192, 192]], 'floor': -72, 'surface': D.tex('T3OOR1', [128, 128]), 'notes': 'The boards where the sheep were shorn.'}])
D.box('n_run', 'The north run', -112, 752, 112, 928, -96, 128, 'earth'); D.box('s_run', 'The south run', -112, -928, 112, -752, -96, 128, 'earth')
D.oct('loom', 'The wool loft', 0, 1520, 560, 560, -96, 256, 'earth', pillars=[sq(-240, 1520), sq(240, 1520)])
D.oct('fold', 'The night fold', 0, -1520, 560, 560, -96, 256, 'earth', pillars=[sq(-240, -1520), sq(240, -1520)])
D.box('bath', 'The bathhouse', -1568, 1136, -592, 1904, -96, 288, 'marble', ambient=8, pillars=[sq(-1392, 1312), sq(-768, 1312), sq(-1392, 1728), sq(-768, 1728)],
      levels=[{'id': 'level:pool', 'outline': [[-1296, 1376], [-864, 1376], [-864, 1664], [-1296, 1664]], 'floor': -136, 'surface': D.tex('orWtr64', [64, 64]), 'notes': 'The warm pool.'}])
D.box('store', 'The winter store', 592, -1904, 1488, -1136, -96, 192, 'earth', store=True, pillars=[sq(1040, -1520)])
D.box('treasury', 'The counting room', 592, 1264, 1232, 1776, -96, 192, 'marble')
D.box('nave', 'The Hall of Listening', 752, -512, 2432, 512, -96, 416, 'chapel', ambient=8, pillars=[sq(x, y, 36) for x in (1120, 1536, 1952) for y in (-288, 288)])
D.poly('apse', 'The star', [[2464, -384], [2784, -384], [3040, -160], [3040, 160], [2784, 384], [2464, 384]], -96, 416, 'chapel', ambient=7,
       levels=[{'id': 'level:dais', 'outline': [[2656, -192], [2912, -192], [2912, 192], [2656, 192]], 'floor': -64, 'surface': D.tex('OFlr1', [128, 128])}])
D.box('cot', 'The first winter', -1376, -1840, -592, -1200, -96, 128, 'hole', ambient=12)
D.path('root_way', 'The way under the roots', [[-1408, -1520, -96], [-1888, -1520, -32], [-2208, -1840, 48], [-2208, -2208, 128]], 192, 208, 'hole')
D.box('roots', 'Under the oak', -2432, -2624, -1984, -2240, 128, 352, 'hole', ambient=24)
# ---- openings
D.open('porch', 'lane'); D.open('lane', 'hub', 'full', 208)
D.open('hub', 'n_run', 'full', 224); D.open('n_run', 'loom', 'full', 224); D.open('hub', 's_run', 'full', 224); D.open('s_run', 'fold', 'full', 224)
db = D.open('loom', 'bath', 160, 200); dt = D.open('loom', 'treasury', 160, 200); ds = D.open('fold', 'store', 160, 200)
dc = D.open('hub', 'nave', 224, 216); D.open('nave', 'apse', 'full', 'full'); sw = D.open('fold', 'cot', 160, 200)
D.open('cot', 'root_way', 'full', 'full'); D.open('root_way', 'roots', 'full', 'full')
D.start = {'room': 'room:porch', 'at': [-2368, 0], 'facing': 'e'}
D.add('exits', id='exit:porch', room='room:porch', wall='west', size=[128, 208], surface=D.tex('rokdr', [128, 208]), to='exit:pass')
D.ev('exit', 'exit', 'exit:porch', title=T('Leave the fold', '离开羊圈'))
D.add('exits', id='exit:roots', room='room:roots', wall='south', size=[160, 208], surface=D.tex('dkwdr', [160, 208]), to='exit:oak')
D.ev('exit_oak', 'exit', 'exit:roots', title=T('Roots, and light between them', '树根，缝隙里透着光'),
     effects=[{'qbit': 150121}, {'text': T('You push up through turf and roots, and there is the lone oak over you. All this time, somebody was living under it.', '你们顶开草皮和树根钻了出来，头顶正是那棵孤橡树。原来这么久以来，树底下一直有人住着。')}])
# ---- light
D.light('porch', 'porch', [-2400, 0], 900, (225, 215, 190)); D.light('lane', 'lane', [-1400, 0], 700, (170, 130, 90))
for i, (rm, w, a) in enumerate([('hub', 1, .5), ('hub', 3, .5), ('hub', 5, .5), ('hub', 7, .5), ('loom', 1, .5), ('loom', 3, .5), ('fold', 3, .5), ('fold', 5, .5), ('store', 'north', .5), ('store', 'south', .5),
                                ('treasury', 'north', .5), ('cot', 'north', .4)]): D.torch('t%d' % i, rm, w, a, 128)
D.light('hub', 'hub', [0, 0], 1300, (215, 165, 105)); D.light('loom', 'loom', [0, 1520], 1000, (215, 170, 110)); D.light('fold', 'fold', [0, -1520], 1000, (190, 145, 95))
D.light('store', 'store', [1040, -1360], 900, (190, 150, 100)); D.light('treasury', 'treasury', [912, 1520], 650, (126, 112, 78)); D.light('cot', 'cot', [-960, -1520], 700, (160, 125, 90))
for i, (x, y) in enumerate([(-1200, 1190), (-960, 1850)]): D.deco('bz%d' % i, 'bath', 'flamb00', [x, y])
D.light('bath', 'bath', [-1080, 1520], 900, (70, 92, 104)); D.light('roots', 'roots', [-2208, -2500], 800, (225, 230, 205)); D.light('root_way', 'root_way', [-2000, -1640], 600, (120, 120, 100))
for i, (x, y) in enumerate([(1120, -448), (1120, 448), (1952, -448), (1952, 448)]): D.deco('fl%d' % i, 'nave', 'flamb00', [x, y])
D.light('nave_a', 'nave', [1150, 0], 950, (104, 96, 112)); D.light('nave_b', 'nave', [1900, 0], 950, (92, 84, 122)); D.light('star', 'apse', [2784, 0], 1200, (170, 84, 46))
# ---- the porch
D.straw('p_straw', 'porch', [-2288, 128], [256, 112]); D.plat('hooks', 'porch', [-2192, -160], [160, 24], 112, ('CedHWal1', [128, 128]))
D.read('hooks', 'plat:hooks', T('The rule of the house', '本圈规矩'), T('Burned into the board: Wipe your feet. Count your sheep. Every key hangs behind another door, so that no man may shut a door alone. Below, newer and carved with a much better knife: Listen.',
                                                                '木板上烙着：进门蹭脚。数好你的羊。每把钥匙都挂在另一扇门后头，这样谁也不能一个人关上门。下面有一行新刻的字，刀工好得多：倾听。'))
NAMES = {613: 'Listener', 614: 'Elder Listener', 490: 'Giver'}   # nobody here has heard of Baa yet: that name is fifty years off
_mon = D.mon
def _named(i, room, num, *a, **kw):
    if num in NAMES: kw.setdefault('name', NAMES[num])
    return _mon(i, room, num, *a, **kw)
D.mon = _named
D.plat('sigil', 'porch', [-2290, 180], [96, 24], 96, ('the__bell', [96, 96]), base=72)
D.read('sigil', 'plat:sigil', T('The bell of the Fold', '羊圈的铃'), T('A bell on green boards. Every shepherd who came through the gate has scratched one line under it. There are eleven, and one very short one, low down.', '绿木板上画着一只铃。每个穿过石门的羊倌都在下面划了一道，一共十一道，还有很短的一道，位置特别低。'))
D.mon('wat', 'porch', 607, [-2240, -48], 1, hostile=False, npc=7138, immobile=True, facing=180)
# ---- the shearing floor: four bells and the first of the Listeners
BELLS = [('wolf', 'The bell with a wolf on it', '画着狼的铃', [-560, 0]), ('lamb', 'The bell with a lamb on it', '画着羊羔的铃', [0, 560]),
         ('ram', 'The bell with a ram on it', '画着公羊的铃', [0, -560]), ('ewe', 'The bell with a ewe on it', '画着母羊的铃', [560, -160])]
BELLS[0][3][1] = 176; BELLS[1][3][0] = 176; BELLS[2][3][0] = -176
f = ['bell1', 'bell2', 'bell3']
clear = [{'set': {'var': {'map_var': q}, 'value': 0}} for q in f]
off = T('The note goes flat, and the others stop humming. Wrong bell.', '铃声走了调，其他几只铃也不再共鸣。敲错了。')
for i, (k, en, cn, at) in enumerate(BELLS):
    D.plat('b_' + k, 'hub', at, [64, 64], 72, ('the__' + k, [64, 72]), top_surface=D.tex('D7flor1', [128, 128]))
    kw = dict(title=T(en, cn))
    done = {'not': {'qbit': 150117}}
    if i == 0: kw.update(condition=done, effects=clear[1:] + [{'set': {'var': {'map_var': f[0]}, 'value': 1}}, {'text': T('A low note, like something breathing outside the fence.', '一声低沉的铃响，像有什么东西在栅栏外头喘气。')}])
    elif i < 3: kw.update(condition={'all': [done, {'map_var': f[i - 1]}, {'not': {'map_var': f[i]}}]}, else_effects=clear + [{'text': off}],
                          effects=[{'set': {'var': {'map_var': f[i]}, 'value': 1}}, {'text': T('The new note joins the last one. Both go on humming.', '新的铃声和上一声合在一起，嗡嗡地响着不停。')}])
    else: kw.update(condition={'all': [done, {'map_var': f[2]}]}, else_effects=clear + [{'text': off}], opens=['door:cot'],
                    effects=[{'qbit': 150117}, {'text': T('Four notes make one chord. To the south, in the night fold, a stone rolls aside.', '四声合成一个和弦。南边的夜圈里，一块石头滚开了。')}])
    D.ev('b_' + k, 'script', 'plat:b_' + k, **kw)
D.straw('h_straw1', 'hub', [-416, -480], [192, 160]); D.straw('h_straw2', 'hub', [448, 416], [192, 160])
D.mon('hub_a', 'hub', 613, [320, 128], 2); D.mon('hub_b', 'hub', 613, [320, -96], 2); D.mon('hub_c', 'hub', 614, [480, 0], 2)
# ---- the wool loft: the song, the first fleece
D.plat('loom', 'loom', [0, 2032], [256, 48], 136, ('CedVWal1', [128, 128]))
D.keep('song', 'plat:loom', 14138, T('A half-woven blanket', '织了一半的毯子'), T('A verse runs round the hem in red wool: First comes the wolf, whom nobody hears. Then the lamb, whom everybody hears. The ram comes third, too late as ever. And last the ewe, who knew it all along.',
                                                                   '毯子边上用红羊毛织着一段歌谣：最先来的是狼，谁也没听见。接着是羊羔，谁都听见了。第三个是公羊，照例来晚了。最后是母羊，她早就知道了。'))
for i, (x, y) in enumerate([(-448, 1664), (-432, 1424), (416, 1360), (272, 1888)]): D.straw('fleece_%d' % i, 'loom', [x, y], [160, 128])
D.plat('wool', 'loom', [-240, 1920], [96, 64], 40, ('CedHWal1', [128, 128]))
D.ev('wool', 'script', 'plat:wool', title=T('A bale of wool', '一捆羊毛'), condition={'not': {'map_var': 'wool_taken'}},
     else_effects=[{'text': T('Loose wool, and a comb.', '零散的羊毛，和一把梳子。')}],
     effects=[{'set': {'var': {'map_var': 'wool_taken'}, 'value': 1}}, {'give_item': WOOL}, {'text': T('A white fleece with a red thread through it. There is not one sheep in the whole house. You check twice.', '一张穿着红线的白羊毛。整座羊圈里一只羊也没有。你们数了两遍。')}])
D.mon('loom_a', 'loom', 613, [128, 1648], 3); D.mon('loom_b', 'loom', 614, [-96, 1760], 3)
# ---- the night fold: dogs, straw, the bathhouse key
for i, (x, y) in enumerate([(-400, -1360), (400, -1680), (-300, -1780), (256, -1232)]): D.straw('n_straw_%d' % i, 'fold', [x, y], [208, 160])
D.deco('n_hay', 'fold', 'haybale2', [-120, -1944])
for i, (x, y) in enumerate([(-64, -1392), (96, -1600)]): D.mon('dog_%d' % i, 'fold', 469 + i, [x, y], 7, hostile=False)
D.plat('peg', 'fold', [240, -1968], [96, 32], 96, ('CedVWal1', [128, 128]))
D.ev('peg', 'script', 'plat:peg', title=T('A peg by the dogs', '狗窝边的木钉'), condition={'not': {'map_var': 'kb'}}, else_effects=[{'text': T('A bare peg. The dogs watch you with professional interest.', '空木钉。狗用很专业的眼神看着你们。')}],
     effects=[{'set': {'var': {'map_var': 'kb'}, 'value': 1}}, {'give_item': KB}, {'text': T('The bathhouse key, chewed at one end. The dogs count you, and seem satisfied with the number.', '浴室的钥匙，一头被啃过。狗把你们数了一遍，看样子对数目很满意。')}])
D.mon('fold_a', 'fold', 613, [-256, -1712], 4)
# ---- the bathhouse: the Givers' marble, the store key in the pool
D.door('bath', db, ('the__paw', [160, 200])); D.ev('door_b', 'door', 'door:bath', title=T('The bathhouse door', '浴室的门'), action='open', condition={'any': [{'item': KB}, {'map_var': 'ob'}]}, effects=[{'take_item': KB}, {'set': {'var': {'map_var': 'ob'}, 'value': 1}}],
                          locked_text=T('Locked. A paw print is painted by the keyhole. The key hangs behind another door.', '锁着。锁孔边画着一只爪印。钥匙挂在另一扇门后头。'))
D.deco('steam1', 'bath', 'smoke', [-1200, 1520]); D.deco('steam2', 'bath', 'smoke', [-960, 1560])
D.plat('stone', 'bath', [-1080, 1472], [48, 32], 24, ('t1w11a', [128, 256]))
D.ev('poolkey', 'script', 'plat:stone', title=T('Something under the water', '水底的东西'), condition={'not': {'map_var': 'ks'}}, else_effects=[{'text': T('Warm water, over white stone.', '温热的水，底下是白石头。')}],
     effects=[{'set': {'var': {'map_var': 'ks'}, 'value': 1}}, {'give_item': KS}, {'text': T('You fish out the store key. The water is warm, in a hill with no fire under it.', '你们捞出了仓库钥匙。水是温的，可这山底下并没有火。')}])
D.plat('plaque', 'bath', [-1536, 1520], [32, 192], 120, ('T1trimA', [32, 32]))
D.read('plaque', 'plat:plaque', T('A marble plaque', '大理石牌'), T('The gift of the Givers, in the first winter. In return they ask for nothing. They ask only to be listened to.', '施予者于第一个冬天所赠。他们不求任何回报，只求有人倾听。'))
D.mon('bath_a', 'bath', 490, [-1360, 1520], 5); D.mon('bath_b', 'bath', 614, [-1080, 1776], 5)
# ---- the winter store: grain, and a tin with the treasury key
D.door('store', ds, ('the__drop', [160, 200])); D.ev('door_s', 'door', 'door:store', title=T('The store door', '仓库的门'), action='open', condition={'any': [{'item': KS}, {'map_var': 'os'}]}, effects=[{'take_item': KS}, {'set': {'var': {'map_var': 'os'}, 'value': 1}}],
                           locked_text=T('Locked. A drop of water is painted by the keyhole.', '锁着。锁孔边画着一滴水。'))
for i, (x, y, n) in enumerate([(1424, -1216, 'floursac'), (1424, -1328, 'floursac'), (1424, -1440, 'floursac'), (1328, -1200, 'floursac'), (1424, -1680, 'bigbarel'), (1424, -1776, 'bigbarel'), (1424, -1856, 'smlbarel'),
                               (720, -1856, 'bigbarel'), (816, -1856, 'bigbarel'), (1216, -1200, 'bag_A')]): D.deco('s%d' % i, 'store', n, [x, y])
D.plat('tin', 'store', [1040, -1856], [96, 64], 64)
D.ev('tin', 'script', 'plat:tin', title=T('A crate stencilled FOR THE LAMBS', '印着“给羊羔”的木箱'), condition={'not': {'map_var': 'kt'}}, else_effects=[{'text': T('Oats, and a child\'s mitten.', '燕麦，和一只小孩的手套。')}],
     effects=[{'set': {'var': {'map_var': 'kt'}, 'value': 1}}, {'give_item': KT}, {'message': T('A key in a tin, and a tally on the lid. There is grain here for three hundred, more than the camp has seen since the gate. Every sack is marked with the same star. By the last line someone has written: We have not said thank you. They do not seem to mind. That is what worries me.',
                                                                                                  '罐子里有一把钥匙，盖子上记着账。这里的粮食够三百人吃，比营地自从出了石门以后见过的还多。每只袋子上都印着同一颗星。最后一行有人写道：我们还没道过谢，他们好像也不在意。让我不安的正是这个。')}])
D.mon('store_a', 'store', 490, [912, -1408], 8); D.mon('store_b', 'store', 613, [1200, -1600], 8); D.mon('store_c', 'store', 613, [1200, -1408], 8)
# ---- the counting room
D.door('treas', dt, ('the__oats', [160, 200])); D.ev('door_t', 'door', 'door:treas', title=T('The counting room door', '账房的门'), action='open', condition={'any': [{'item': KT}, {'map_var': 'ot'}]}, effects=[{'take_item': KT}, {'set': {'var': {'map_var': 'ot'}, 'value': 1}}],
                           locked_text=T('Locked. An ear of oats is painted by the keyhole.', '锁着。锁孔边画着一穗燕麦。'))
D.plat('c_desk', 'treasury', [912, 1520], [128, 64], 48, ('deskside', [64, 64]), top_surface=D.tex('desktop', [64, 64]))
D.ev('c_desk', 'script', 'plat:c_desk', title=T("The treasurer's desk", '司库的桌子'), condition={'not': {'map_var': 'kc'}}, else_effects=[{'text': T('Sums. They come out right every time, which no honest book does.', '满纸的账。每一笔都对得上，老实账本可做不到这样。')}],
     effects=[{'set': {'var': {'map_var': 'kc'}, 'value': 1}}, {'give_item': KC}, {'text': T('Under the blotter lies a key with a star on it. It is warm.', '吸墨纸底下压着一把带星的钥匙，摸着是温的。')}])
D.chest('coffer', 'treasury', [1184, 1392], 2, 4, gold=300, items=[14141]); D.chest('alms', 'treasury', [1184, 1648], 2, 3, gold=100, trap_level=1)
# ---- the hall of listening and the star
D.door('hall', dc, ('the__star', [224, 216])); D.ev('door_c', 'door', 'door:hall', title=T('White doors with a star', '刻着星星的白门'), action='open', condition={'any': [{'item': KC}, {'map_var': 'oc'}]}, effects=[{'take_item': KC}, {'set': {'var': {'map_var': 'oc'}, 'value': 1}}],
                          locked_text=T('Locked. You put an ear to the door. Somebody on the other side is doing the same.', '锁着。你们把耳朵贴到门上，门那边也有人正把耳朵贴着。'))
for i, y in enumerate((-160, 160)):
    for j, x in enumerate((1280, 1440, 1600, 1760)): D.plat('pew_%d%d' % (i, j), 'nave', [x, y], [48, 192], 28, ('CedHWal1', [128, 128]))
D.mon('list_a', 'nave', 614, [1376, 384], 9); D.mon('list_b', 'nave', 614, [1376, -384], 9); D.mon('list_c', 'nave', 490, [1888, 128], 9); D.mon('list_d', 'nave', 490, [1888, -128], 9)
for i, (n, x, y) in enumerate([(613, -430, 280), (613, 64, 480), (614, 160, -480)]): D.mon('hub2_%d' % i, 'hub', n, [x, y], 2)
for i, (n, x, y) in enumerate([(613, -320, 1680), (613, 320, 1400)]): D.mon('loom2_%d' % i, 'loom', n, [x, y], 3)
for i, (n, x, y) in enumerate([(613, 80, -1790), (614, 320, -1680)]): D.mon('fold2_%d' % i, 'fold', n, [x, y], 4)
for i, (n, x, y) in enumerate([(613, -900, 1300), (490, -1080, 1300)]): D.mon('bath2_%d' % i, 'bath', n, [x, y], 5)
for i, (n, x, y) in enumerate([(613, 1090, -1290), (614, 912, -1712)]): D.mon('store2_%d' % i, 'store', n, [x, y], 8)
for i, (n, x, y) in enumerate([(490, 800, 1408), (614, 800, 1632)]): D.mon('count_%d' % i, 'treasury', n, [x, y], 11)
for i, (n, x, y) in enumerate([(613, 1376, 0), (613, 1700, 400), (613, 1700, -400), (614, 2176, 320), (614, 2176, -320)]): D.mon('nave2_%d' % i, 'nave', n, [x, y], 9)
for i, (n, x, y) in enumerate([(490, 2560, -250), (490, 2560, 250)]): D.mon('apse2_%d' % i, 'apse', n, [x, y], 12)
D.boss('first', 'apse', 20509, 491, [2560, 0], 10, name='The First Listener')
T('The First Listener', '第一位倾听者')
D.deco('star', 'apse', 'Brnrock0', [2784, 0])
D.plat('altar', 'apse', [2784, -128], [64, 64], 80, ('T1trimA', [32, 32]))
D.plat('starstone', 'apse', [2784, 144], [48, 48], 72, ('T1trimA', [32, 32]))
D.read('starstone', 'plat:starstone', T('The words before the star', '星石前的话'), T('It fell in the first winter and burned a tree. We asked it for bread, and bread came. We ask it now what it wants. It has begun to answer. The last word is one syllable long, and sounds very like a sheep.',
                                                                           '它在第一个冬天坠落，烧掉了一棵树。我们向它要面包，面包就来了。如今我们问它想要什么，它开始回答了。最后那个词只有一个音节，听着很像羊叫。'))
D.ev('first_dead', 'script', None, trigger='timer', every=2, condition={'all': [{'kills': {'group': 10}}, {'not': {'qbit': 150118}}]},
     effects=[{'lua': 'evt.PlaySound(43044)'}, {'qbit': 150118}, {'text': T('The hall is quiet. For the first time since the winter, nobody in it is listening.', '大厅安静了。自从那个冬天以来，头一回没有人在里面倾听。')}])
D.ev('chimes', 'script', 'plat:altar', title=T('The Chimes of Harmony', '和声乐钟'), condition={'all': [{'qbit': 150118}, {'not': {'qbit': 150119}}, {'not': {'qbit': 150120}}]},
     else_effects=[{'text': T('A rack of silver bells. They ring very softly by themselves, as if to somebody.', '一架银铃。它们自己轻轻地响着，像是响给谁听的。')}],
     question=choices(T('What do you do with the chimes?', '你们打算怎么处置乐钟？'), [T("*Take them to the camp", '把乐钟带回营地').replace('*Take', '*Take'), T('Leave them to the Fold', '把乐钟留给羊倌们')],
                      T('You still the bells with your hand and leave them hanging. They belong to the shepherds, who made them to count sheep by.', '你们用手按住银铃，让它们留在原处。这是羊倌们的东西，他们当初做它，只是为了数羊。'),
                      T('Silver bells on an oak frame. The shepherds made them to count sheep by; the Listeners found another use. The camp has no alarm bell. The Fold has nothing else of its own left.',
                        '橡木架上挂着一排银铃。羊倌们做它是为了数羊，倾听者给它派了别的用场。营地正缺一口警钟。而羊倌们自己的东西，只剩下这一件了。')),
     effects=[{'qbit': 150119}, {'give_item': CHIMES}, {'text': T('You lift the chimes down. Out of the hall, they sound like any bells.', '你们把乐钟取了下来。离开这座大厅，它们听着就和普通的铃铛一样。')}])
D.E[-1]['question']['wrong_effects'] = [{'qbit': 150120}]
D.zh.pop('*Take them to the camp', None); T('Take them to the camp', '把乐钟带回营地')
# ---- the first winter: behind the night fold, opened by the bells
D.door('cot', sw, ('d6wlactr', [128, 256]), 'slide_left', secret=True)
D.ev('door_cot', 'door', 'door:cot', title=T('A stone in the wall', '墙里的一块石头'), action='open', condition={'qbit': 150117}, locked_text=T('A stone set into the wall, worn smooth by wool. It does not move. Four animals are scratched on it.', '嵌在墙里的石头，被羊毛磨得发亮。推不动。上面刻着四只动物。'))
for i, (x, y) in enumerate([(-1296, -1760), (-1104, -1760), (-912, -1760), (-1296, -1280)]): D.straw('cb_%d' % i, 'cot', [x, y], [144, 112])
D.deco('c_fire', 'cot', 'dec24x', [-980, -1310]); D.deco('c_pot', 'cot', 'cauld00', [-1130, -1280])
D.plat('diary', 'cot', [-736, -1264], [64, 48], 40, ('CedHWal1', [128, 128]))
D.read('diary', 'plat:diary', T('A book in lambskin', '羊皮封面的本子'), T('Hild, the first winter. Eleven of us in this hole, and forty sheep. By midwinter, eleven of us and no sheep. We did not speak of it. Then the star came down, and in the morning there were men in red at the door with bread. They would not say who sent them. I ate it. God help me, I would eat it again.',
                                                              '希尔德，第一个冬天。我们十一个人挤在这个洞里，还有四十只羊。到了隆冬，还是十一个人，羊没有了。这事我们从来不提。后来那颗星掉了下来，第二天早上，门口站着几个穿红袍的人，手里拿着面包。他们不肯说是谁派来的。我吃了。老天保佑，换作现在，我还是会吃。'))
D.chest('cot', 'cot', [-760, -1776], 3, 3, gold=200)
# ---- 0.6.0 ways round: the water carriers' path from the bath to the porch, and the alms way from the hall to the coffers
D.path('water', "The water carriers' path", [[-2160, 224, 0], [-2160, 1216, -96], [-1600, 1216, -96]], 128, 200, 'earth')
D.open('porch', 'water', 'full', 200); owt = D.open('bath', 'water', 'full', 200)
D.door('water', owt, ('t1w11a', [128, 256]))
D.ev('water', 'door', 'door:water', title=T('A white slab', '一块白石板'), action='open', condition={'map_var': 'water'}, locked_text=T('White stone, and warm to the hand. Water runs on the other side, and so does the bolt.', '白石头，摸着是温的。那一边有流水声，门闩也在那一边。'))
D.plat('yoke', 'bath', [-1558, 1744], [12, 112], 10, ('CedHWal1', [128, 128]), base=60)
D.deco('pail_a', 'bath', 'Bucket', [-1530, 1716]); D.deco('pail_b', 'bath', 'Bucket', [-1530, 1772])
D.ev('yoke', 'script', 'plat:yoke', title=T('A yoke and two pails', '一根扁担和两只桶'), condition={'not': {'map_var': 'water'}}, else_effects=[{'text': T('Two pails, still warm. The path to the porch is open.', '两只水桶，还是温的。通往门厅的路已经开了。')}],
     opens=['door:water'], effects=[{'set': {'var': {'map_var': 'water'}, 'value': 1}}, {'text': T('You draw the bolt behind the pails. Wipe your feet, says the board in the porch; here is where the warm water for it came from.', '你们抽开水桶后面的门闩。门厅的牌子上写着进门蹭脚，原来洗脚的热水是从这儿挑过去的。')}])
D.light('water', 'water', [-2160, 800], 700, (150, 140, 115))
D.path('alms', 'The alms way', [[912, 1232, -96], [912, 544, -96]], 128, 200, 'marble')
D.open('treasury', 'alms', 'full', 200); oal = D.open('nave', 'alms', 'full', 200)
D.door('alms', oal, ('T1wl9ctS', [128, 256]), secret=True)
D.ev('alms', 'door', 'door:alms', title=T('The end of the alms way', '奉献道的尽头'), action='open', condition={'map_var': 'alms'}, locked_text=T('A slope worn smooth by coins. They only ever rolled one way: out of the hall, into the books.', '一条被金币磨光的坡道。钱从来只往一个方向滚：从大厅滚进账房。'))
D.plat('almsbox', 'nave', [1030, 484], [64, 48], 60, ('T1trimA', [32, 32]))
D.ev('almsbox', 'script', 'plat:almsbox', title=T('An alms box without a bottom', '没有底的奉献箱'), condition={'not': {'map_var': 'alms'}}, else_effects=[{'text': T('You drop in a button. It rolls for a long time.', '你们往里丢了一颗扣子。它滚了很久。')}],
     opens=['door:alms'], effects=[{'set': {'var': {'map_var': 'alms'}, 'value': 1}}, {'text': T('The box has no bottom. You reach down, find a catch, and the wall beside it opens on the way every coin has gone.', '箱子没有底。你们伸手摸到一个机关，旁边的墙开了，露出每一枚金币走过的路。')}])
D.light('alms', 'alms', [912, 880], 500, (120, 106, 74))
D.mon('almsman', 'alms', 613, [912, 900], 11)
# ==== 0.7.0 the look. A shepherds' house first: clay plaster, wicker, wool, a warm lamp. Then what the Givers paid for: blue tile
# and marble. Then the hall, which has a night sky where the roof should be, and stars that are not ours.
CL = [(16, ('bemdk2', (128, 16))), (96, ('cbb', (256, 80))), (108, ('bemh16c', (256, 12))), (212, ('vh4trimc', (128, 128))), (224, ('bemh16c', (256, 12)))]
D.look('porch hub loom store', ('thawcd', (128, 128)), ('crdflr4', (128, 128)), ('t4c1', (128, 128)), CL, reveal=('bmplnk', (256, 256)))
D.look('fold n_run s_run', ('thawcd', (128, 128)), ('t4c2', (128, 128)), ('t4c1', (128, 128)), CL, reveal=('bmplnk', (256, 256)))
D.look('lane water', ('t4ws1', (128, 256)), ('crdflr4', (128, 128)), ('t4c4', (128, 128)))
D.look('bath', ('oflr1', (128, 128)), ('t1f4', (128, 128)), ('t1c1', (128, 128)), [(16, ('oflr1d64', (64, 64))), (144, ('t1wl8cta', (256, 256))), (176, ('t1trm1', (64, 32)))], reveal=('t1trima', (64, 64)))
D.look('treasury alms', ('the__gdam', (128, 128)), ('t1f2', (128, 128)), ('ctceil3', (128, 128)), [(64, ('bd1rail', (128, 64))), (72, ('bemh16c', (256, 12)))], reveal=('t1trima', (64, 64)))
D.look('nave', ('the__stars', (512, 512)), ('t1f1', (128, 128)), ('the__stars', (512, 512)), [(256, ('t1wl9ctl', (256, 256))), (288, ('t1trm1', (64, 32)))], reveal=('t1trima', (64, 64)))
D.look('apse', ('the__stars', (512, 512)), ('t1f5', (128, 128)), ('the__stars', (512, 512)), [(256, ('t1wl7cta', (256, 256))), (288, ('t1trm1', (64, 32)))])
D.look('cot root_way', ('t4ws1', (128, 256)), ('d6flora', (128, 128)), ('t4c4', (128, 128)))
D.look('roots', ('t4ws1', (128, 256)), ('d6florb', (128, 128)), ('t4c5', (128, 128)))
D.rafters('porch', 'y', 140, 20, 20); D.rafters('hub', 'x', 240, 26, 28); D.rafters('loom', 'x', 224, 24, 24); D.rafters('fold', 'x', 224, 24, 24); D.rafters('store', 'x', 256, 24, 24); D.rafters('treasury', 'x', 170, 20, 20)
D.posts('hub loom fold store', ('bmplnk', (256, 256))); D.posts('nave', ('t1wl9ctl', (256, 256))); D.posts('bath', ('t1wl8cta', (256, 256)))
D.swap('loom', 'loom'); D.swap('woolbale', 'wool'); D.swap('desk', 'c_desk'); D.swap('smalltable', 'diary'); D.swap('chimes', 'altar', facing=180)
for i in range(2):
    for j in range(4): D.swap('pew', 'pew_%d%d' % (i, j), facing=0)
for i, (x, y) in enumerate([(-448, 1664), (416, 1360), (272, 1888)]): D.prop('fl%d_' % i, 'loom', 'fleeces', [x, y], 60 * i)
D.prop('flh', 'hub', 'fleeces', [448, 416], 30); D.prop('flh2', 'hub', 'woolbale', [-430, -460], 20, block=(92, 60, 56)); D.prop('flf', 'fold', 'haypile', [360, -1700], 200)
for i, (rm, w, a) in enumerate([('porch', 'south', .25), ('loom', 7, .5), ('fold', 1, .5), ('store', 'east', .82)]): D.prop('ck%d' % i, rm, 'crooks', wall=w, along=a, height=0)
for i, (rm, x, y, z) in enumerate([('porch', -2288, 0, 112), ('hub', 0, 0, 230), ('loom', 0, 1520, 232), ('fold', 0, -1520, 232), ('store', 1040, -1330, 172), ('treasury', 912, 1430, 172)]): D.prop('lamp%d' % i, rm, 'hanglamp', [x, y], 0, height=z, hangs=True)
D.prop('gr0', 'store', 'grainheap', [720, -1230], 40, block=(150, 120, 40)); D.prop('coin', 'treasury', 'coinheap', [1150, 1520], 0)
for i, (rm, x, y, z) in enumerate([('roots', -2300, -2500, 60), ('roots', -2100, -2380, 60), ('cot', -1250, -1500, 60), ('cot', -820, -1650, 60)]): D.prop('rt%d' % i, rm, 'roots', [x, y], 70 * i, height=z, hangs=True)
LT = {'hub': (196, 132, 66), 'loom': (200, 140, 74), 'fold': (120, 130, 176), 'store': (180, 124, 64), 'bath': (26, 62, 78), 'nave_a': (120, 116, 176), 'nave_b': (112, 90, 170), 'star': (230, 84, 44), 'roots': (170, 214, 140), 'cot': (200, 140, 86)}
for l in D.O['lights']: l['color'] = list(LT.get(l['id'][6:], l['color']))
D.write()
