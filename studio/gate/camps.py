# The four lords' people, one host in each pass.
# ---- south-east: Ironfist's picket. His men have begun a wall, as they always do
for k, (n, at, want) in enumerate((('Tent1S', [96.4, 89.6], 'W'), ('Tent3S', [98.6, 89.4], 'S'), ('Tent2N', [99.6, 94.6], 'N')), 1): model('picket_tent_%d' % k, n, at, want, title=T('A knights\' tent', '骑士的帐篷'))
deco('picket_fire', [97.4, 92.0], 'cmpfyr00'); deco('picket_flag', [95.2, 91.2], 'fla1__01', title=T("King Ragnar's banner", '拉格纳国王的旗帜')); deco('picket_wood', [98.3, 92.5], '7dec16')
wall('picket_wall', [[94.0, 88.2], [93.6, 89.4], [93.6, 90.6]], ('rblst', 'RblBW'), 128, 60, **call('A dry-stone wall', '干砌石墙', 'if gate_look then gate_look(5) end'))
wall('picket_wall2', [[93.8, 93.4], [94.4, 94.8], [95.4, 95.4]], ('rblst', 'RblBW'), 96, 60, title=T('A dry-stone wall', '干砌石墙'))
st('picket_rail', 'fence', line=[[100.8, 90.2], [102.4, 90.2]], post=18, rails=1, every=384, textures=FENCE, **say('A hitching rail', '拴马杆', 'No horses. The knights have put up the rail all the same. It is a matter of principle.', '一匹马都没有，骑士们还是把拴马杆立起来了。这是原则问题。'))
actor('gallant', 586, [96.6, 91.4], group=G['guards'], npc=7145, hostile=False)
for k, (m, at) in enumerate(((553, [94.4, 91.6]), (553, [94.4, 92.6]), (586, [98.4, 90.4]), (607, [99.0, 93.2]), (586, [97.2, 93.4])), 1): actor('picket_%d' % k, m, at, group=G['guards'], hostile=False)
sign('sign_se', [79.0, 76.4], [('Gateway', '门户镇', 'w'), ("Ironfist's picket", '艾恩法斯特的哨营', 'e'), ('The lake road', '环湖路', 'n')])
# ---- the three other roads: a lord's people at each, and what lies behind them begins to show
_bw = [{'id': 'hut', 'shape': 'round', 'at': [320, 320], 'radius': 232, 'sides': 9, 'wall_height': 176, 'roof': 'cone', 'roof_height': 304, 'eaves': 56}]
st('bower_1', 'building', at=[97.4, 26.2], size=[1.25, 1.25], facing='s', textures=STC, windows='alternate', parts=_bw, **say('A round bower', '圆顶草屋', 'Willow, reed and moonlight, and no nails. It took a morning to build. They will take it down again when they go, and you will not find the place.', '柳条、芦苇和月光，没用一颗钉子，一上午就搭成了。他们走的时候会把它拆掉，拆完你连地方都认不出来。'))
w('palecap', [100.6, 24.4], 200); w('palecap', [102.8, 28.4], 120); w('giantcap', [105.4, 25.4], 180); w('palecap', [93.2, 28.2], 60); w('screen', [96.6, 28.6], 230); fire('grove_fire', [98.8, 28.8])
actor('elf_1', 247, [100.2, 27.4], group=G['grove'], hostile=False); actor('elf_2', 247, [97.8, 29.6], group=G['grove'], hostile=False); actor('unicorn', 109, [94.6, 30.6], group=G['grove'], hostile=False)
sign('sign_ne_top', [101.6, 25.4], [('The Rosewood', '红林', 'n'), ('Gateway', '门户镇', 'w')])
for k, (x, y) in enumerate(([25.2, 26.6], [27.6, 23.4], [30.6, 31.4], [33.2, 28.4]), 1):
    st('plinth_%d' % k, 'platform', at=[x, y], size=[112, 112], height=72, textures={'wall': 'CsBr128', 'top': 'CsTr128'}, title=T('A plinth', '石座')); actor('statue_%d' % k, 541, [x, y], group=G['statues'], hostile=False)
w('icefangs', [22.8, 27.4], 0); w('icefangs', [29.4, 21.8], 60); w('snowman', [33.0, 31.6], 300, **say('A snowman', '雪人', 'He faces west and does not look happy about it.', '他面朝西边，看样子不太情愿。')); w('iceknight', [35.8, 30.2], 330, **say('Somebody in a block of ice', '冰块里的人', "A courier. The letter in his hand is addressed to Lord Alamar and marked URGENT.", '一个信使。手里的信写着阿拉马领主亲启，还标着：加急。'))
sign('sign_nw_top', [26.8, 26.0], [('The White Reach', '雪原', 'w'), ('Gateway', '门户镇', 'e')])
w('warflag', [27.0, 99.4], 60); w('warflag', [24.4, 104.2], 20); w('hidetent', [30.0, 98.0], 230); w('spit', [28.4, 99.2], 0); fire('slayer_fire', [28.4, 99.2]); w('ribcage', [31.6, 101.8], 40, **say('Ribs', '一副肋骨', 'Somebody has hung out washing on them.', '有人在上头晾过衣服。')); w('hoodoo', [22.4, 100.6], 0); w('hoodoo2', [28.8, 104.8], 90); w('bcage', [31.2, 97.4], 200)
actor('slayer_1', 592, [27.2, 100.6], group=G['slayers'], hostile=False); actor('slayer_2', 550, [29.2, 100.4], group=G['slayers'], hostile=False); actor('slayer_3', 592, [26.0, 103.0], group=G['slayers'], hostile=False)
sign('sign_sw_top', [27.8, 101.8], [('The Red Gorge', '赤峡', 's'), ('Gateway', '门户镇', 'e')])
sign('sign_ne', [79.2, 43.6], [('Gateway', '门户镇', 's'), ('The Rosewood', '红林', 'e'), ('The lake road', '环湖路', 'w')])
sign('sign_nw', [42.6, 44.0], [('Gateway', '门户镇', 's'), ('The White Reach', '雪原', 'n'), ('The lake road', '环湖路', 'e')])
sign('sign_sw', [44.0, 78.4], [('Gateway', '门户镇', 'n'), ('The Red Gorge', '赤峡', 'w'), ('The lake road', '环湖路', 'e')])
# ---- the knight's side: fields in steps, an orchard, a mill that turns when it feels like it
w('windmill', [102.6, 95.6], 200, **call('A windmill', '风车', 'if gate_look then gate_look(8) end'))
FARM = ((95.2, 84.4), (92.4, 83.0), (98.6, 97.2), (87.4, 93.6))
for k, (x, y) in enumerate(FARM):
    for i in range(3):
        for j in range(2):
            p = [x + (i - 1) * .52, y + (j - .5) * .6]
            if max(hz(p[0] + a * .2, p[1] + b * .2) for a in (-1, 1) for b in (-1, 1)) - min(hz(p[0] + a * .2, p[1] + b * .2) for a in (-1, 1) for b in (-1, 1)) < 60: w(('wheatbed', 'cabbagebed')[k % 2], p, 90)
w('scarecrow', [94.4, 85.4], 200, **say('A scarecrow', '稻草人', "He wears the hat of the second lord. The crows are said to have voted for him.", '戴着第二位领主的帽子。据说乌鸦还投过他的票。'))
model('farm', '2 Poor houseN', [97.5, 95.2], 'S', title=T('A farm', '农舍'), effects=[{'text': T("The farmer has painted out three names over the door and left the brush in the pot.", '农夫把门上的三个名字都刷掉了，刷子还泡在漆桶里。')}])
actor('farmer', 607, [97.0, 96.6], group=201, hostile=False); actor('farmer_2', 596, [91.8, 84.6], group=201, hostile=False)
