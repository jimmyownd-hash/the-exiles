"""The Shadow Guild's hideout (map 9683), drawn anew for 0.5.0: a cellar that is only a cellar, a barrel with no dust on
it, a den, a gambling room, a fence's shop, a gallery where thieves practise walking quietly, the guildmaster's hall, a
strongroom full of promises, and under it all the first hall. x east, y north; the way in is the hatch in the south."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from dunlib import Dungeon, choices
D = Dungeon('brick'); T = D.T
D.theme('brick', ('d1wcntr', [128, 256]), ('d5flora', [128, 128]), ('bmplnk', [256, 256]))
D.theme('den', ('d2wlbctr', [128, 256]), ('t4f1', [128, 128]), ('bmplnk', [256, 256]))
D.theme('rich', ('d1wctra', [128, 256]), ('t4f1', [128, 128]), ('d2flor2', [128, 128]))
D.theme('tunnel', ('d2ceil4', [256, 256]), ('D2flor5', [128, 128]), ('d2ceil4', [256, 256]))
D.theme('old', ('tews', [128, 256]), ('D8florF', [128, 128]), ('tewd', [256, 256]))
KEY = {} if os.environ.get('HIDE_NOKEY') else {'carries': 14114}
sq = lambda x, y, r=28: {'outline': [[x - r, y - r], [x + r, y - r], [x + r, y + r], [x - r, y + r]]}
# ---- rooms
D.box('foot', 'The cellar', -288, -256, 288, 256, 0, 224, 'brick', ambient=18, store=True)
D.path('sneak', 'The low way', [[0, 288, 0], [0, 560, -48], [-160, 720, -96], [-160, 960, -96]], 160, 208, 'tunnel')
D.oct('cross', 'The den', -160, 1408, 432, 416, -96, 192, 'den', pillars=[sq(-352, 1216), sq(32, 1216), sq(32, 1600), sq(-352, 1600)])
D.box('dice', 'The gaming room', -1504, 1088, -624, 1728, -96, 160, 'den')
D.box('fence', "The fence's shop", 304, 1088, 1184, 1728, -96, 160, 'den', store=True)
D.box('cells', 'The back room', 528, 1760, 1040, 2208, -96, 128, 'brick')
D.box('gallery', 'The quiet gallery', -352, 1856, 32, 2944, -96, 192, 'brick')
D.box('alcove', 'The listening post', -704, 2304, -384, 2560, -96, 128, 'brick')
D.oct('hall', "The guildmaster's hall", -160, 3520, 640, 544, -96, 320, 'rich', ambient=16, pillars=[sq(-480, 3264), sq(160, 3264), sq(160, 3776), sq(-480, 3776)],
      levels=[{'id': 'level:dais', 'outline': [[-352, 3808], [32, 3808], [32, 4000], [-352, 4000]], 'floor': -64, 'surface': D.tex('t4f1', [128, 128])}])
D.box('strong', 'The strongroom', -1536, 3264, -832, 3776, -96, 128, 'brick')
D.path('stair', 'The oath stair', [[-1184, 3808, -96], [-1184, 4640, -416], [-1648, 4640, -480]], 192, 224, 'tunnel')
D.oct('oath', 'The hall of the first oath', -2208, 4640, 528, 528, -480, -96, 'old', ambient=14, pillars=[sq(-2448, 4400, 36), sq(-1968, 4400, 36), sq(-1968, 4880, 36), sq(-2448, 4880, 36)],
      levels=[{'id': 'level:well', 'outline': [[-2304, 4544], [-2112, 4544], [-2112, 4736], [-2304, 4736]], 'floor': -512, 'surface': D.tex('mystrya', [128, 128])}])
D.box('port', 'The portrait room', -2528, 5200, -1888, 5680, -480, -224, 'old', ambient=16)
D.box('trophy', 'The trophy room', -3296, 4384, -2768, 4896, -480, -224, 'rich', ambient=20)
# ---- openings and doors
bar = D.open('foot', 'sneak', 'full', 200); D.open('sneak', 'cross', 'full', 200)
ow = D.open('dice', 'cross', 160, 200); oe = D.open('cross', 'fence', 160, 200); on = D.open('cross', 'gallery', 160, 200); D.open('fence', 'cells', 160, 200)
D.open('gallery', 'alcove', 192, 200); D.open('gallery', 'hall', 224, 160, shape='arch', apex=236); ob = D.open('strong', 'hall', 160, 200); osl = D.open('strong', 'stair', 160, 200)
D.open('stair', 'oath', 'full', 224); D.open('oath', 'port', 192, 152, shape='arch', apex=224); ov = D.open('trophy', 'oath', 160, 200)
WOODEN = ('tdoora', [128, 256]) if False else ('BeemDorC', [128, 128])
D.door('barrel', bar, ('d1wcntr', [128, 256]), 'slide_left', secret=True)
D.door('w', ow, ('the__dice', [160, 200])); D.door('e', oe, ('the__scale', [160, 200])); D.door('n', on, ('the__ear', [160, 200])); D.door('box', ob, WOODEN, 'slide_left'); D.door('slab', osl, ('d1wcntr', [128, 256]), 'slide_up', secret=True); D.door('vault', ov, ('the__faces', [160, 200]))
D.start = {'room': 'room:foot', 'at': [0, -144], 'facing': 'n'}
D.add('exits', id='exit:mouth', room='room:foot', wall='south', size=[128, 208], surface=D.tex('gstrdr', [128, 208]), to='exit:pass')
D.ev('exit', 'exit', 'exit:mouth', title=T('Up the ladder and out', '爬上梯子，出去'))
D.add('exits', id='exit:hill', room='room:trophy', wall='north', size=[160, 208], surface=D.tex('d2trpdor', [160, 208]), to='exit:hill')
D.ev('exit_hill', 'exit', 'exit:hill', title=T('Climb out', '爬出去'), effects=[{'qbit': 150123}, {'text': T('You climb out into daylight, beside a lone stone in the grass. The sword stuck in it stands right there. So this is where the Unsworn went to ground.',
     '你爬出来，外面是阳光，草地里立着一块孤石，石头上插着的那柄剑就在眼前。原来暗影会就躲在这底下。')}])
# ---- light
def torches(rm, spots, h=130):
    for i, (w, a) in enumerate(spots): D.torch('t_%s%d' % (rm, i), rm, w, a, h)
torches('foot', [('west', .5)]); torches('dice', [('west', .3), ('north', .5), ('south', .5)]); torches('fence', [('north', .29), ('south', .5), ('east', .5)]); torches('gallery', [('west', .12), ('east', .5), ('west', .9)])
torches('hall', [(1, .5), (3, .5), (5, .5), (7, .5)]); torches('strong', [('west', .5)]); torches('oath', [(1, .5), (3, .5), (5, .5), (7, .5)]); torches('port', [('west', .5), ('east', .5)]); torches('trophy', [('west', .25), ('west', .75)]); torches('cells', [('east', .5)]); torches('cross', [(1, .5), (3, .5), (5, .5), (7, .5)])
W = (215, 165, 105)
for i, (rm, at, r, c) in enumerate([('foot', [0, 0], 700, W), ('sneak', [0, 500], 500, (130, 110, 90)), ('cross', [-160, 1408], 900, W), ('dice', [-1064, 1408], 1000, (220, 150, 95)), ('fence', [744, 1408], 1000, W), ('cells', [784, 1984], 500, (150, 130, 110)),
     ('gallery', [-160, 2080], 700, (170, 150, 120)), ('gallery', [-160, 2720], 700, (170, 150, 120)), ('hall', [-160, 3520], 1300, (225, 175, 110)), ('strong', [-1184, 3520], 700, W), ('stair', [-1184, 4200], 600, (110, 110, 130)),
     ('oath', [-2208, 4640], 1100, (140, 150, 190)), ('port', [-2208, 5440], 800, (170, 160, 170)), ('trophy', [-3032, 4640], 900, (235, 200, 130))]): D.light('l%d' % i, rm, at, r, c)
# ---- the cellar that is only a cellar
for i, (x, y, n) in enumerate([(-224, 80, 'bigbarel'), (-224, -40, 'bigbarel'), (-224, -176, 'floursac'), (224, 80, 'bigbarel'), (224, -20, 'smlbarel')]): D.deco('c%d' % i, 'foot', n, [x, y])
D.plat('dustless', 'foot', [176, -176], [64, 64], 72, ('cr64', [64, 64]))
D.ev('dustless', 'door', 'plat:dustless', door='door:barrel', title=T('A crate with no dust on it', '一只没有灰尘的木箱'), action='open') if False else D.ev('dustless', 'script', 'plat:dustless', title=T('A crate with no dust on it', '一只没有灰尘的木箱'),
     opens=['door:barrel'], effects=[{'text': T('It is nailed to the floor, and it turns. The north wall slides aside without a sound. Somebody oils it every week.', '箱子钉死在地上，却能转动。北墙无声无息地滑开了，看样子有人每个星期都给它上油。')}])
D.plat('sign', 'foot', [-120, 244], [128, 16], 120, ('sign11', [64, 32]))
D.read('sign', 'plat:sign', T('A notice', '告示'), T('This is an ordinary cellar. There is nothing behind the wall. Please do not dust the crates; we have a system.', '这是一间普通的地窖，墙后面什么也没有。请勿打扫木箱，我们自有安排。'))
D.ev('barrel', 'door', 'door:barrel', title=T('A cellar wall', '地窖的墙'), action='open', condition={'qbit': 150123}, locked_text=T('A wall. It is trying very hard to look like a wall.', '一堵墙。它正非常努力地装成一堵墙。'))
# ---- the den: three levers, the stone with the rule
D.plat('oath', 'cross', [-160, 1408], [144, 48], 72, ('tews', [128, 256]))
D.read('oath', 'plat:oath', T('The oath stone', '誓言石'), T("Cut deep in the stone, in the deserters' crooked hand: WE SWORE TO NO LORD. THE LEFT HAND OPENS WHAT THE RIGHT HAND SHUTS. Beneath it, scratched later by someone else: left, right, left. And in a third hand: bob was here.",
       '石头上深深刻着叛逃者歪歪扭扭的字：我们不向任何领主起誓。左手开的，右手来关。下面是后来有人划上去的：左，右，左。第三种笔迹写着：鲍勃到此一游。'))
grind = T('Behind the panelling something heavy changes its mind.', '护墙板后面，有个沉重的东西改了主意。')
for i, (k, along, tg, en, cn) in enumerate([('left', .18, ['w', 'e'], 'The left lever', '左边的拉杆'), ('right', .82, ['e', 'n'], 'The right lever', '右边的拉杆')]):
    D.add('switches', id='sw:' + k, room='room:cross', kind='lever', wall='south', along=along)
    D.ev('sw_' + k, 'switch', 'sw:' + k, title=T(en, cn), toggles=['door:' + t for t in tg], text=grind)
for k, en, cn in (('w', 'A door with dice on it', '画着骰子的门'), ('e', 'A door with scales on it', '画着天平的门'), ('n', 'A door with an ear on it', '画着耳朵的门')):
    D.ev('door_' + k, 'door', 'door:' + k, title=T(en, cn), action='open', condition={'qbit': 150123}, locked_text=T('No handle and no keyhole. It listens to the levers, and to nobody else.', '没有把手，也没有锁孔。它只听拉杆的，别人的一概不听。'))
for i, (x, y) in enumerate([(-448, 1408), (128, 1408)]): D.plat('tab%d' % i, 'cross', [x, y], [56, 104], 44, ('CedHWal1', [128, 128]))
D.mon('den_a', 'cross', 407, [-320, 1504], 10); D.mon('den_b', 'cross', 638, [0, 1504], 10); D.mon('den_c', 'cross', 638, [-160, 1664], 10)
# ---- the gaming room
D.plat('dice', 'dice', [-1064, 1408], [224, 128], 44, ('deskside', [64, 64]), top_surface=D.tex('d6uniqa', [256, 256]))
D.ev('dice', 'script', 'plat:dice', title=T('The dice table', '骰子桌'), condition={'not': {'qbit': 150138}}, else_effects=[{'text': T('The table lies on its side. The dice are still rolling, and still coming up six.', '桌子侧翻在地。骰子还在滚，而且还是六点。')}],
     question=choices(T('Your bet?', '押哪边？'), [T('High', '大'), T('Low', '小'), '*' + T('Turn the table over', '把桌子掀了')], T('Six. It is always six. Whichever you called, it was the other one.', '六点，永远是六点。不管你押哪边，开的都是另一边。'),
              T('Two dice, a cup, and a chalked line: high or low. The house has not lost since the camp was founded.', '两颗骰子，一只杯子，桌上粉笔画着一条线：押大押小。自从营地建起来，庄家还没有输过。')),
     effects=[{'qbit': 150138}, {'gold': 350}, {'text': T('Under the table: 350 gold, a spare pair of loaded dice, and the camp clerk\'s missing spoon.', '桌子底下：350 枚金币，一对备用的灌铅骰子，还有营地书记丢的那把勺子。')}])
for i, (x, y) in enumerate([(-1216, 1408), (-912, 1408)]): D.plat('stool%d' % i, 'dice', [x, y], [40, 40], 26, ('bmplnk', [256, 256]))
D.plat('bar', 'dice', [-1456, 1408], [56, 320], 64, ('dkwsde', [128, 256])); D.deco('bar_keg', 'dice', 'bigbarel', [-880, 1140]); D.deco('bar_keg2', 'dice', 'smlbarel', [-1440, 1152])
D.mon('dice_a', 'dice', 539, [-1248, 1568], 11); D.mon('dice_b', 'dice', 407, [-880, 1568], 11); D.mon('dice_c', 'dice', 638, [-1064, 1216], 11)
D.chest('dice', 'dice', [-704, 1664], 3, 3, gold=200)
# ---- the fence's shop
for i, x in enumerate((400, 1088)): D.plat('shelf%d' % i, 'fence', [x, 1700], [160, 40], 168, ('bookcas1', [256, 256]))
D.read('shelf', 'plat:shelf0', T('A shelf of other people', "别人的东西"), T('Every thing on the shelf has a label: found. The writing is the same, and so are the things: silver clasps with the crest of Varn. The camp has been buying its own buttons back.', '架子上每件东西都贴着标签：捡到的。字迹都一样，东西也都一样：带瓦恩纹章的银扣子。营地一直在花钱买回自己的扣子。'))
D.plat('counter', 'fence', [744, 1296], [320, 64], 48, ('deskside', [64, 64]), top_surface=D.tex('CedHWal1', [128, 128]))
for i, (x, y, n) in enumerate([(1120, 1152, 'bigbarel'), (1024, 1152, 'bigbarel'), (1120, 1264, 'floursac'), (1120, 1632, 'floursac')]): D.deco('f%d' % i, 'fence', n, [x, y])
D.mon('fence_a', 'fence', 539, [744, 1440], 12); D.mon('fence_b', 'fence', 612, [960, 1552], 12); D.mon('fence_c', 'fence', 638, [528, 1552], 12)
D.chest('fence', 'fence', [1120, 1456], 3, 4, trap_level=2, gold=150)
# ---- the back room: a scout who talked to nobody
D.plat('post', 'cells', [784, 2160], [24, 48], 112, ('bmplnk', [256, 256]))
D.mon('scout', 'cells', 608, [784, 2080], 24, hostile=False, npc=7140, immobile=True, facing=270)
D.straw('cstraw', 'cells', [640, 2112], [160, 128]); D.deco('cbucket', 'cells', 'Bucket', [960, 2144]); D.mon('cell_a', 'cells', 539, [896, 1888], 13)
# ---- the quiet gallery: worn boards are quiet, tiles ring
D.plat('gsign', 'gallery', [-320, 1904], [24, 96], 112, ('sign11', [64, 32]))
D.read('gsign', 'plat:gsign', T('A lesson, nailed up', '钉在墙上的一课'), T('Lesson one: walk where others have walked. The boards are worn and the tiles are polished. The tiles are polished because nobody who steps on them comes back. Lesson two is at the other end.', '第一课：走别人走过的地方。木板是磨旧的，瓷砖是锃亮的。瓷砖之所以锃亮，是因为踩过它的人都没再回来踩第二次。第二课在另一头。'))
ring = []
for i, (x, y, w, h) in enumerate([(-240, 2064, 192, 128), (-80, 2224, 192, 128), (-240, 2384, 192, 128), (-80, 2544, 192, 128), (-240, 2704, 192, 128)]):
    D.plat('bell%d' % i, 'gallery', [x, y], [w, h], 4, ('t1f3', [128, 128])); ring.append('plat:bell%d' % i)
D.ev('ring', 'script', ring[0], sources=ring[1:], trigger='step', condition={'not': {'map_var': 'rung'}}, effects=[{'set': {'var': {'map_var': 'rung'}, 'value': 1}}, {'lua': 'evt.WakeGroup(14)'},
     {'text': T('A bell rings under your boot. In the alcove, chairs scrape.', '脚下响起一声铃。壁龛里传来拖椅子的声音。')}])
D.mon('ear_a', 'alcove', 539, [-544, 2368], 14, dormant=True); D.mon('ear_b', 'alcove', 407, [-608, 2496], 14, dormant=True); D.mon('ear_c', 'alcove', 638, [-480, 2496], 14, dormant=True)
D.plat('gsign2', 'gallery', [0, 2880], [24, 96], 112, ('sign11', [64, 32]))
D.read('gsign2', 'plat:gsign2', T('Lesson two', '第二课'), T('Lesson two: if you are reading this, you did not need lesson one. If you rang the bell, turn round.', '第二课：读到这里的人，本来就用不着第一课。要是你踩响了铃，回头看看。'))
# ---- the guildmaster
D.R['hall'].setdefault('platforms', []).append({'id': 'plat:carpet', 'at': [-160, 3488], 'size': [512, 256], 'rise': 2, 'solid': False, 'surface': D.tex('carpt01', [512, 256])})
D.plat('desk', 'hall', [-160, 3856], [192, 64], 48, ('deskside', [64, 64]), top_surface=D.tex('desktop', [128, 64]), base=0) if False else D.plat('desk', 'hall', [-160, 3744], [192, 64], 48, ('deskside', [64, 64]), top_surface=D.tex('desktop', [128, 64]))
D.keep('desk', 'plat:desk', 14136, T("The guildmaster's desk", '头目的桌子'), T('A letter, not sent: Kilburn. You were right to be angry and wrong about why. We did not run from the war. We ran from the oath. I have forty men here who would follow me anywhere, and I cannot think of anywhere.', '一封没有寄出的信：科尔本。你生气是对的，可是气错了地方。我们逃的不是战争，是誓言。我这里有四十个弟兄，我去哪儿他们都肯跟，可我想不出能去哪儿。'))
for i, x in enumerate((-544, 224)): D.plat('case%d' % i, 'hall', [x, 3520], [40, 192], 168, ('bookcas2', [256, 256]))
for i, (n, x, y) in enumerate([(620, -96, 120), (621, 96, -120)]): D.mon('ratc_%d' % i, 'foot', n, [x, y], 18)
for i, (n, x, y) in enumerate([(638, -1320, 1270), (407, -752, 1216)]): D.mon('dice2_%d' % i, 'dice', n, [x, y], 11)
for i, (n, x, y) in enumerate([(407, 432, 1216)]): D.mon('fence2_%d' % i, 'fence', n, [x, y], 12)
for i, (n, x, y) in enumerate([(407, -256, 2816), (638, -64, 2816)]): D.mon('gal_%d' % i, 'gallery', n, [x, y], 19)
for i, (n, x, y) in enumerate([(638, -416, 3392), (407, 96, 3392)]): D.mon('hall2_%d' % i, 'hall', n, [x, y], 16)
for i, (n, x, y) in enumerate([(539, -960, 3424), (539, -960, 3648)]): D.mon('strong_%d' % i, 'strong', n, [x, y], 20)
for i, (n, x, y) in enumerate([(628, -2560, 4736), (628, -1840, 4736), (628, -2208, 4400)]): D.mon('first2_%d' % i, 'oath', n, [x, y], 17)
for i, (n, x, y) in enumerate([(629, -2416, 5296), (629, -2000, 5296)]): D.mon('port_%d' % i, 'port', n, [x, y], 21)
D.plat('sigil', 'hall', [-160, 4052], [112, 24], 112, ('the__eye', [112, 112]), base=88)
D.read('sigil', 'plat:sigil', T('The eye of the Guild', '暗影会之眼'), T('An eye with no lid. Under it, in small letters: It is not watching you. It is watching the one behind you.', '一只没有眼皮的眼睛，下面有一行小字：它没在看你，它在看你背后那个人。'))
D.ev('scout_gone', 'script', None, trigger='load', condition={'qbit': 150141}, effects=[{'hide_actors': 24}])
D.boss('boss', 'hall', 20503, 639, [-160, 3904], 15, name='The Guildmaster', facing=270, **KEY); T('The Guildmaster', '头目')
D.mon('boss_g1', 'hall', 539, [-384, 3616], 16); D.mon('boss_g2', 'hall', 539, [64, 3616], 16); D.mon('boss_g3', 'hall', 612, [-160, 3328], 16)
# ---- the strongroom
D.ev('box_door', 'door', 'door:box', title=T('A strongroom door', '一扇保险室的门'), action='open', condition={'any': [{'item': 14114}, {'qbit': 150068}, {'map_var': 'box'}]}, effects=[{'lua': 'evt.PlaySound(43044)'}, {'set': {'var': {'map_var': 'box'}, 'value': 1}}],
     locked_text=T("The lock bears the Unsworn eye. It wants the guildmaster's key.", '锁上刻着暗影会的眼睛。要行会头目的钥匙才开得了。'))
D.chest('strong_a', 'strong', [-1480, 3472], 4, 4, gold=500, items=[14140]); D.chest('strong_b', 'strong', [-1472, 3648], 4, 3, gold=300, trap_level=2)
D.plat('iou', 'strong', [-1184, 3312], [192, 56], 48, ('cr64', [64, 64]))
D.read('iou', 'plat:iou', T('A box of papers', '一箱纸'), T('Forty slips, one from each man: I owe the Guild one good deed. None of them has been collected.', '四十张字条，每人一张：我欠公会一件好事。一张也没有兑现过。'))
D.ev('slab', 'door', 'door:slab', title=T('A blank slab', '一块空白的石板'), action='open',
     question=choices(T('Who do the Unsworn serve?', '暗影会效忠于谁？'), [T('The Guildmaster', '头目'), T('Lord Ironfist', '艾恩法斯特领主'), '*' + T('No one', '谁也不效忠'), T('Whoever pays', '谁给钱就效忠谁')],
                      T('The slab stays shut. In the den, a stone has the answer carved in it.', '石板纹丝不动。外面大厅里有一块石头，答案就刻在上头。'), T('Cut into the slab, small and neat: WHO DO THE UNSWORN SERVE?', '石板上刻着一行小而整齐的字：暗影会效忠于谁？')))
# ---- under it all: the first hall
D.plat('bob', 'oath', [-1808, 4480], [104, 56], 14, ('d6wlactr', [128, 256])); D.deco('bobbones', 'oath', 'Corpse16', [-1808, 4544])
D.read('bob', 'plat:bob', T('A bundle of old clothes', '一堆旧衣服'), T("A skeleton in a thief's cloak, a note pinned to its chest: I followed the arrows. I did not read the stone. Bob. A second hand has added: He was told. Everyone was told.", '一具穿着盗贼斗篷的骸骨，胸口别着一张字条：我跟着箭头走，没有读那块石头。鲍勃。另一种笔迹添了一句：有人告诉过他。大家都被告诉过。'))
D.plat('names', 'oath', [-2208, 4192], [256, 32], 136, ('tews', [128, 256]))
D.read('names', 'plat:names', T('The first oath', '第一誓言'), T('Eleven names, and one line under them: We will not say yes because we are afraid. It is the only oath the Guild ever took. Somebody has tried to chisel it off, and given up, and signed.', '十一个名字，下面一行字：我们绝不因为害怕而说“是”。公会一辈子只起过这一个誓。有人想把它凿掉，凿到一半又算了，还签了名。'))
for i, (x, y) in enumerate([(-2400, 4640), (-2208, 4880), (-2016, 4640)]): D.mon('first_%d' % i, 'oath', 630 if i == 1 else 629, [x, y], 17)
# ---- the portraits
PO = [('a', 'Tolly', '托利', 'the__tolly', 'Tolly, painted with a sly eye. Under it: It was Bram. I saw him.', '托利，画中眼神狡黠。画下写着：是布拉姆干的，我亲眼看见。'),
      ('b', 'Bram', '布拉姆', 'the__bram', 'Bram the Quiet, painted with folded arms. Under it: It was not me.', '沉默的布拉姆，画中抱着双臂。画下写着：不是我。'),
      ('c', 'Wen', '温', 'the__wen', 'Sister Wen, painted with a stern mouth. Under it: It was not Bram.', '温姐妹，画中嘴角严厉。画下写着：不是布拉姆。')]
for i, (k, en, cn, tx, e, z) in enumerate(PO):
    D.plat('p' + k, 'port', [-2400 + 192 * i, 5664], [128, 24], 128, (tx, [128, 128]), base=56)
    D.read('port_' + k, 'plat:p' + k, T('A portrait: ' + en, '画像：' + cn), T(e, z))
D.plat('board', 'port', [-2208, 5472], [160, 40], 48, ('bmplnk', [256, 256]))
D.ev('board', 'script', 'plat:board', title=T('The accusation board', '指认板'), condition={'not': {'qbit': 150057}}, else_effects=[{'text': T('One name is scratched deeper than the others: Bram.', '有个名字刻得比别的都深：布拉姆。')}],
     question=choices(T('Who was the thief?', '小偷是谁？'), [T('Tolly', '托利'), '*' + T('Bram', '布拉姆'), T('Wen', '温')], T('The board is silent. Look again: if Bram were innocent, two of them would be telling the truth.', '板子没有反应。再想想：要是布拉姆是无辜的，就会有两个人说真话了。'),
                      T('Scratched on the board: ONE OF THE THREE STOLE THE FIRST GOLD, AND EXACTLY ONE OF THEM TELLS THE TRUTH. NAME THE THIEF.', '板上划着：三人中有一人偷了第一笔金子，而且三人里恰好只有一个人说了真话。指出小偷。')),
     opens=['door:vault'], effects=[{'qbit': 150057}, {'text': T('A latch clicks. Somewhere to the west, a gate rises. Painted Bram looks, very slightly, ashamed.', '一声轻响，西边的闸门升了起来。画上的布拉姆，似乎有一点点惭愧。')}])
D.ev('vault', 'door', 'door:vault', title=T('A gate with three faces on it', '刻着三张脸的闸门'), action='open', condition={'qbit': 150057}, locked_text=T('Three faces are cut into the gate. One of them will not look at you.', '闸门上刻着三张脸，其中一张不肯看你。'))
# ---- the trophies: take one
TR = [(14115, 'a', 'The Gilded Ring of Absolutely Nothing', '绝无用处的镀金戒指', 'You take the ring. It fits as if cut for your finger. It is, you are certain, the finest piece of nothing you have ever worn.', '你拿起戒指，它戴在指头上正合适。你敢肯定，这是你戴过的最气派的一件废物。'),
      (14116, 'b', 'The Cloak of Midnight and Moderate Drafts', '午夜与微风斗篷', 'You swing the cloak round your shoulders. Nothing about the room changes, but you feel several levels more dramatic.', '你把斗篷往肩上一甩。房间没有任何变化，但你觉得自己的戏剧感提高了好几级。'),
      (14117, 'c', 'The Medallion of Having Done It', '“我办到了”勋章', 'You pin the medallion on. It does not do anything. It does not need to. You did it, and now everyone will know.', '你把勋章别上胸口。它什么也不做，也不需要做。你办到了，而且很快大家都会知道。')]
for i, (n, k, en, cn, e, z) in enumerate(TR):
    D.plat('tr_' + k, 'trophy', [-3192 + 160 * i, 4488], [72, 72], 56, ('the__' + {'a': 'ring', 'b': 'cloak', 'c': 'medal'}[k], [72, 56]), top_surface=D.tex('t1w11a', [128, 128]))
    D.deco('orb_' + k, 'trophy', 'mcryst01', [-3192 + 160 * i, 4488], facing=90)
    D.ev('tr_' + k, 'script', 'plat:tr_' + k, title=T('Pedestal: ' + en, '底座：' + cn), condition={'not': {'qbit': 150056}},
         else_effects=[{'text': T('The pedestal is bare. Greed is for amateurs, and you took what you chose. (The other two were glass.)', '底座空了。贪心是业余的，你拿了你选的那件。（另外两件是玻璃做的。）')}],
         effects=[{'lua': 'evt.PlaySound(43028)'}, {'qbit': 150056}, {'hide': 'deco:orb_a'}, {'hide': 'deco:orb_b'}, {'hide': 'deco:orb_c'}, {'give_item': n}, {'text': T(e, z)}])
_hall = {'hall': ['deco:t_hall%d' % i for i in range(4)]}
D.ev('lamps_out', 'script', None, trigger='load', condition={'qbit': 150144}, effects=[{'hide': d} for d in _hall['hall']] + [{'lights_off': 'light:l8'}])
D.ev('lamps_on', 'script', None, trigger='load', condition={'qbit': 150145}, effects=[{'show': d} for d in _hall['hall']] + [{'lights_on': 'light:l8'}])
D.ev('orbs_load', 'script', None, trigger='load', condition={'qbit': 150056}, effects=[{'hide': 'deco:orb_' + k} for k in 'abc'])
D.deco('tstat1', 'trophy', 'flamb00', [-3240, 4640]); D.deco('tstat2', 'trophy', 'flamb00', [-3248, 4832])
# ---- 0.6.0 ways round: the house's share slides from the gaming table to the strongroom; the guildmaster has a back door
D.path('chute', "The house's share", [[-1240, 1760, -96], [-1240, 2600, -96], [-1400, 2800, -96], [-1400, 3232, -96]], 128, 200, 'tunnel')
och = D.open('dice', 'chute', 'full', 200); D.open('chute', 'strong', 'full', 200)
D.door('chute', och, ('d2wlbctr', [128, 256]), 'slide_up', secret=True)
D.ev('chute', 'door', 'door:chute', title=T('Panelling', '护墙板'), action='open', condition={'map_var': 'chute'}, locked_text=T('Panelling. Now and then a coin rolls away behind it.', '一块护墙板。后面时不时传来金币滚远的声音。'))
D.add('switches', id='sw:crank', room='room:strong', kind='lever', wall='south', along=.8)
D.ev('crank', 'script', 'sw:crank', title=T('A crank with a coin painted on it', '画着金币的摇把'), condition={'not': {'map_var': 'chute'}}, else_effects=[{'text': T('The way to the tables stands open. The house always wins; now you know how it carries.', '通往赌桌的路已经开了。庄家总是赢，现在你们知道赢来的钱是怎么搬的了。')}],
     opens=['door:chute'], effects=[{'set': {'var': {'map_var': 'chute'}, 'value': 1}}, {'text': T('Down the slope a panel slides up, right behind the dice table. So that is where the bets went.', '坡道下头，一块护墙板升了起来，正好在骰子桌背后。原来押的钱都从这儿走了。')}])
D.light('chute', 'chute', [-1240, 2400], 700, (140, 120, 90))
for i, (n, x, y) in enumerate([(621, -1240, 2300), (620, -1400, 3000)]): D.mon('chrat_%d' % i, 'chute', n, [x, y], 18)
D.path('back', "The guildmaster's back door", [[640, 2240, -96], [640, 3000, -96], [900, 3200, -96], [900, 3520, -96], [512, 3520, -96]], 128, 200, 'tunnel')
D.open('cells', 'back', 'full', 200); obk = D.open('hall', 'back', 'full', 200)
D.door('book', obk, ('bookcas2', [128, 200]))
D.ev('book', 'door', 'door:book', title=T('A bookcase', '一个书架'), action='open', condition={'map_var': 'book'}, locked_text=T('The back of a bookcase. It has no handle on this side, and a note: if you can read this, you have already left.', '书架的背面。这一头没有把手，只贴着一张字条：能看到这行字，说明你已经走了。'))
D.ev('case', 'script', 'plat:case1', title=T("The guildmaster's books", '头目的藏书'), condition={'not': {'map_var': 'book'}}, else_effects=[{'text': T('Forty volumes on loyalty, uncut, and one much thumbed book on doors.', '四十卷讲忠诚的书，页边都没裁开。还有一本讲门的，快翻烂了。')}],
     opens=['door:book'], effects=[{'set': {'var': {'map_var': 'book'}, 'value': 1}}, {'text': T('One spine will not come out. You pull harder, and the bookcase on the east wall slides aside. No leader of deserters sits in a room with one door.', '有一本书抽不出来。你们使劲一拽，东墙的书架滑开了。带着一帮逃兵的头目，绝不会坐在只有一扇门的屋子里。')}])
D.light('back', 'back', [640, 2700], 600, (120, 110, 100)); D.light('back_b', 'back', [860, 3480], 500, (130, 110, 85))
for i, (n, x, y) in enumerate([(407, 640, 2700)]): D.mon('back_%d' % i, 'back', n, [x, y], 13)
# ==== 0.7.0 the look. An honest cellar; behind it, everything honest people think thieves have: dark panelling, damask, brass;
# an iron strongroom; under it, bones; and at the very end more gold than taste.
D.look('cross', ('d2wlbmed', (256, 256)), ('t4f1', (128, 128)), ('d2ceil1', (256, 256)), [(16, ('bemdk2', (128, 16))), (112, ('mnwl1', (256, 96))), (124, ('bemh16c', (256, 12)))], reveal=('bmplnk', (256, 256)))
D.look('dice', ('the__vdam', (128, 128)), ('egyceila', (128, 128)), ('ctceil2', (128, 128)), [(64, ('bd1rail', (128, 64))), (72, ('bemh16c', (256, 12)))], reveal=('bmplnk', (256, 256)))
D.look('fence', ('mnwl1', (256, 256)), ('t4f1', (128, 128)), ('d2ceil1', (256, 256)), [(16, ('bemdk2', (128, 16)))], reveal=('bmplnk', (256, 256)))
D.look('gallery alcove', ('d1wlbctr', (256, 256)), ('d5flora', (128, 128)), ('d2ceil1', (256, 256)), [(96, ('d1medbw', (256, 96))), (112, ('d5trima', (64, 16)))])
D.look('hall', ('the__vdam', (128, 128)), ('cekr4', (128, 128)), ('ctceil2', (128, 128)), [(64, ('bd1rail', (128, 64))), (72, ('bemh16c', (256, 12)))], reveal=('bmplnk', (256, 256)))
D.look('strong', ('d8dore', (128, 128)), ('graysq', (128, 128)), ('d2ceil1', (256, 256)), reveal=('d8dore', (128, 128)))
D.look('oath', ('d2skulbs', (128, 128)), ('d8florf', (128, 128)), ('tewd', (256, 256)), [(256, ('d2niche2', (256, 256)))], reveal=('tewd', (256, 256)))
D.look('port', ('d2wlbmed', (256, 256)), ('d8florf', (128, 128)), ('tewd', (256, 256)), [(192, ('d2wlbmed', (256, 256)))])
D.look('trophy', ('cedvwal1', (128, 128)), ('ctflor2', (128, 128)), ('ctceil1', (128, 128)), [(64, ('bd1rail', (128, 64))), (128, ('bd1rail', (128, 64)))], reveal=('cedvwal1', (128, 128)))
D.rafters('cross', 'x', 200, 28, 24); D.rafters('fence', 'y', 220, 22, 22); D.rafters('gallery', 'x', 272, 22, 22); D.rafters('hall', 'x', 272, 28, 32); D.rafters('dice', 'y', 220, 20, 20)
D.swap('dicetable', 'dice'); D.swap('bar', 'bar', facing=0); D.swap('counter', 'counter', facing=270); D.swap('desk', 'desk', facing=90); D.swap('shelf', 'shelf0', 'shelf1', facing=270)
D.swap('smalltable', 'tab0', 'tab1', facing=270); D.swap('stool', 'stool0', 'stool1'); D.posts('hall cross', ('bmplnk', (256, 256)))
D.prop('coin0', 'strong', 'coinheap', [-1400, 3310], 0); D.prop('coin1', 'strong', 'coinheap', [-1470, 3560], 90); D.prop('coin2', 'trophy', 'coinheap', [-2840, 4840], 0)
for i, (rm, x, y, z) in enumerate([('cross', -160, 1290, 186), ('dice', -1064, 1408, 144), ('fence', 744, 1296, 140), ('gallery', -160, 2100, 176), ('gallery', -160, 2700, 176)]): D.prop('lamp%d' % i, rm, 'hanglamp', [x, y], 0, height=z, hangs=True)
D.deco('cand0', 'hall', 'chndlir0', [-160, 3392], height=230, hangs=True) if False else None
for i, (rm, w, a) in enumerate([('foot', 'west', .12), ('oath', 0, .5), ('port', 'north', .06), ('port', 'south', .92)]): D.prop('wb%d' % i, rm, 'webcorner', wall=w, along=a, height=84 if rm == 'foot' else 110)
LT = {'l2': (232, 150, 78), 'l3': (240, 120, 72), 'l4': (226, 156, 86), 'l5': (170, 130, 90), 'l6': (150, 150, 132), 'l7': (150, 150, 132), 'l8': (214, 140, 190), 'l9': (120, 150, 190), 'l11': (96, 190, 128), 'l12': (130, 200, 150), 'l13': (176, 128, 62)}
for l in D.O['lights']: l['color'] = list(LT.get(l['id'][6:], l['color']))
D.write()
import shutil; shutil.copy('zh.json', 'hideout_zh.json')
