# 1.0.0, chapter 2: Gateway (exec'd at the end of port332.py). Design: studio/ch2_design.md.
# QBits 150170-150239: 170 sent west, 171 at the picket, 172 the mayor's three gifts, 173/174/175 gift of Slayer/Lamanda/Alamar settled,
# 176 the contract wanted, 177 read, 178 the Elder Dragon has spoken, 179 the banner is ready, 180 the night has begun, 181 won, 182 dawn, 183 reported.
# 185 games on, 186 stone, 187 run, 188 ring, 189 Bruna a friend, 190 Bruna shamed; 191 the hunt is on, 192 seven found, 193 sent home, 194 stay;
# 195 asked into the cloister, 196 the words known, 197 told to Corvin, 198 said good night ourselves; 199 the run is on.
# 200 obelisks, 202/203 gazebos, 204 toll paid, 205 the troll is angry, 206/207 Nan's eels, 208/209 the Fizbin taken/sold, 210 the gold mine is quiet.
G2 = dict(folk=201, gargoyles=202, feast=203, guards=204, slayers=207, bruna_home=208, statues=209)
_it = yaml.safe_load(open(M + 'tables/items.yml', encoding='utf-8'))
for _n, _pic, _sp, _v, _en, _z, _d, _dz, _q in (
    (14153, 'scroll5', 337, 0, "The Dragons' Contract", '龙的契约', 'Quest Item: One sheet, very old, two signatures. One of them is a claw mark.', '任务物品：一张很旧的纸，两个签名，其中一个是爪印。', 1),
    (14154, 'scroll5', 337, 0, "Lord Ironfist's Banner", '艾恩法斯特的旗帜', 'Quest Item: Blue and gold, folded in eight. Sir Gallant has ironed it.', '任务物品：蓝底金纹，叠成了八折。加兰特爵士还特意烫过。', 1),
    (14155, 'amulet4', 335, 0, 'Fizbin of Misfortune', '倒霉徽章', 'Morale goes down when you look at it. It lay on an open table, unguarded, and now you know why.', '看它一眼，士气就往下掉。它明晃晃地摆在石台上，没人看守。现在你知道为什么了。', 0),
    (14156, 'bottle30', 346, 60, 'Eel Broth', '鳝鱼汤', 'Nan says it cures everything. It has certainly cured her of customers.', '鳝婆婆说包治百病。反正她的客人是全给治没了。', 0)):
    _r = {'number': _n, 'picture': _pic, 'name': zh(_en, _z), 'value': _v, 'equip_stat': 'N / A', 'skill_group': 'Misc', 'unidentified_name': _en, 'sprite': _sp, 'description': zh(_d, _dz)}
    if _q: _r['content_flags'] = 'QuestItem'
    _it.append(_r)
dump('tables/items.yml', _it)
# ---- the map's rows
_ms = yaml.safe_load(open(M + 'tables/maps.yml', encoding='utf-8')); _r0 = dict(next(r for r in _ms if r['number'] == 9682))
_r0.update(number=9686, file='gateway.odm', name=zh('Gateway', '门户镇'), trap_dice=2, encounter1_picture='Dragonfly', encounter1_monster='Dragonfly', encounter2_picture='BSpider', encounter2_monster='BSpider', music_track=100106); _ms.append(_r0)
for _i, _f, _e, _z, _a, _b in ((9689, 'rosewood', 'The Rosewood', '红林', 'BSpider', 'Dragonfly'), (9690, 'whitereach', 'The White Reach', '雪原', 'Dragonfly', 'BSpider'), (9691, 'redgorge', 'The Red Gorge', '赤峡', 'BSpider', 'Dragonfly')): _ms.append(dict(_r0, number=_i, file=_f + '.odm', name=zh(_e, _z), music_track=100107 + _i - 9689, encounter1_picture=_a, encounter1_monster=_a, encounter2_picture=_b, encounter2_monster=_b))
_ri = dict(next(r for r in _ms if r['number'] == 9685))
for _i, _f, _e, _z, _t in ((9687, 'sunken_cloister', 'The Sunken Cloister', '沉没的回廊', 100110), (9688, 'dragon_hoard', "The Dragons' Hoard", '龙巢', 100111)): _ms.append(dict(_ri, number=_i, file=_f + '.blv', name=zh(_e, _z), music_track=_t))
dump('tables/maps.yml', _ms)
_bm = yaml.safe_load(open(M + 'tables/bolster_maps.yml', encoding='utf-8')); _bm.append(dict(next(r for r in _bm if r['number'] == 9682), number=9686, note='Gateway', custom_sky='6sky10'))
for _i, _e, _k in ((9689, 'Rosewood', '6sky01'), (9690, 'White Reach', '6sky10'), (9691, 'Red Gorge', '6sky10')): _bm.append(dict(_bm[-1], number=_i, note=_e, custom_sky=_k))
for _i, _e in ((9687, 'Sunken Cloister'), (9688, "Dragons' Hoard")): _bm.append(dict(next(r for r in _bm if r['number'] == 9685), number=_i, note=_e))
dump('tables/bolster_maps.yml', _bm)
_X = lambda x: round((x - 64) * 512); _Y = lambda y: round((64 - y) * 512)
_E = {'min_x': -23143, 'max_x': 23143, 'min_y': -23143, 'max_y': 23143}
dump('tables/map_navigation.yml', [
    {'map': 'pillarpass.odm', 'min_x': -25500, 'max_x': 25500, 'min_y': -25500, 'max_y': 25500, 'west_map': 'gateway.odm', 'west_days': 1, 'west_heading': 180, 'west_x': _X(106), 'west_y': _Y(92.5), 'west_z': 1420},
    dict({'map': 'gateway.odm'}, **_E, east_map='pillarpass.odm', east_days=1, east_heading=1, east_x=_X(23), east_y=_Y(47.5), east_z=2300, north_map='rosewood.odm', north_days=1, north_heading=90, north_x=_X(62), north_y=_Y(106), north_z=1300,
         west_map='whitereach.odm', west_days=1, west_heading=180, west_x=_X(106), west_y=_Y(58), west_z=780, south_map='redgorge.odm', south_days=1, south_heading=270, south_x=_X(58), south_y=_Y(21.5), south_z=2160),
    dict({'map': 'rosewood.odm'}, **_E, south_map='gateway.odm', south_days=1, south_heading=270, south_x=_X(104), south_y=_Y(24), south_z=1480), dict({'map': 'whitereach.odm'}, **_E, east_map='gateway.odm', east_days=1, east_heading=1, east_x=_X(24), east_y=_Y(23.5), east_z=1760), dict({'map': 'redgorge.odm'}, **_E, north_map='gateway.odm', north_days=1, north_heading=90, north_x=_X(24), north_y=_Y(104), north_z=1330)])
_h = yaml.safe_load(open(M + 'tables/houses.yml', encoding='utf-8'))
for _n, _ty, _idx, _vid, _en, _z, _pn, _pz, _ti, _tz, _pic, _pm in (
    (2121, 'House', 0, 'cityrich', 'Town Hall', '镇公所', None, None, None, None, None, None),
    (2122, 'Tavern', 14, 'tavgob', 'The Four Flags', '四旗酒馆', 'Tobit', '托比特', 'Innkeeper', '店主', 440, 10),
    (2123, 'Weapon Shop', 23, 'blcksmid', 'The Lava Smith', '熔岩铁匠铺', 'Ember', '安贝尔', 'Smith', '铁匠', 452, 2),
    (2124, 'Armor Shop', 28, 'armmid', 'Second-Hand Armor', '二手盔甲店', 'Moss', '莫斯', 'Armorer', '甲匠', 436, 2),
    (2125, 'Magic Shop', 23, 'magicpor', 'Magic Shop', '魔法商店', 'Quill', '奎尔', 'Alchemist', '炼金师', 376, 2),
    (2126, 'Temple', 28, 'tempmid', 'Temple of the Mound', '土丘神殿', 'Brother Ansgar', '安斯加修士', 'Healer', '医师', 294, 20),
    (2127, 'Training', 24, 'train3', 'Training Hall', '训练大厅', 'Hesta', '赫斯塔', 'Trainer', '教官', 1008, 20)):
    _r = {'number': _n, 'type_index': _idx, 'type': _ty, 'map': 9686, 'video': _vid, 'name': zh(_en, _z)}
    if _pn: _r.update(proprietor_name=zh(_pn, _pz), proprietor_title=zh(_ti, _tz), proprietor_picture=_pic, price_multiplier=_pm, skill_price_multiplier=1)
    _h.append(_r)
dump('tables/houses.yml', _h)
_np = yaml.safe_load(open(M + 'tables/npcs.yml', encoding='utf-8'))
for _n, _en, _z, _p in ((7144, 'Mayor Maud Hazard', '莫德·哈泽德镇长', 331), (7145, 'Sir Gallant', '加兰特爵士', 7175), (7146, 'Rowan', '罗恩', 1574), (7147, 'Corvin', '科文', 386), (7148, 'Captain Bruna', '布鲁娜队长', 7024), (7149, 'The Elder Dragon', '老龙', 1010),
                        (7150, 'Eel Nan', '鳝婆婆', 346), (7151, 'Thistle', '蓟花', 4008), (7153, 'Grumm', '格鲁姆', 1019)): _np.append({'number': _n, 'name': zh(_en, _z), 'portrait': _p})
dump('tables/npcs.yml', _np)
_m = open(M + 'mod.yml', encoding='utf-8').read()
_rep('version: "0.9.1"', 'version: "1.0.0"'); _rep('  qbits: {begin: 150001, end: 150199}', '  qbits: {begin: 150001, end: 150299}'); _rep('  npc_topics: {begin: 61201, end: 61399}', '  npc_topics: {begin: 61201, end: 61499}'); _rep('  npc_texts: {begin: 61201, end: 61399}', '  npc_texts: {begin: 61201, end: 61499}')
_rep('  decorations: {begin: 5101, end: 5199}', '  decorations: {begin: 5101, end: 5299}'); _rep('  sprites: {begin: 31001, end: 31199}', '  sprites: {begin: 31001, end: 31299}'); _rep('  houses: {begin: 2101, end: 2119}', '  houses: {begin: 2101, end: 2139}'); _rep('  monsters: {begin: 20503, end: 20529}', '  monsters: {begin: 20503, end: 20559}')
_rep('  - {world: mm6, file: shepherds_fold.blv, kind: new}\n', '  - {world: mm6, file: shepherds_fold.blv, kind: new}\n' + ''.join('  - {world: mm6, file: %s.odm, kind: new}\n' % f for f in ('gateway', 'rosewood', 'whitereach', 'redgorge')) + '  - {world: mm6, file: sunken_cloister.blv, kind: new}\n  - {world: mm6, file: dragon_hoard.blv, kind: new}\n')
_rep('  - {file: scripts/fold.lua, map: shepherds_fold.blv}\n', '  - {file: scripts/fold.lua, map: shepherds_fold.blv}\n  - {file: scripts/gate.lua, map: gateway.odm}\n  - {file: scripts/rose.lua, map: rosewood.odm}\n  - {file: scripts/white.lua, map: whitereach.odm}\n  - {file: scripts/red.lua, map: redgorge.odm}\n  - {file: scripts/cloister.lua, map: sunken_cloister.blv}\n  - {file: scripts/hoard.lua, map: dragon_hoard.blv}\n'); _rep('  maps: {begin: 9681, end: 9689}', '  maps: {begin: 9681, end: 9699}')
assert _m.count('    video: true\n') == 1
_m = _m.replace('    video: true\n', '    video: true\n  - id: gateway\n    headline: %s\n    text: %s\n    video: true\n' % (json.dumps(zh('The Town of Four Flags', '四旗之镇')), json.dumps(zh('A flag flew over Gateway from one dusk to the next, and nobody took it down. Two dragons went home. The roof, the clerk notes, still leaks.', '门户镇的上空，一面旗从黄昏挂到了下一个黄昏，没有人把它降下来。两条龙回家了。书记补了一笔：屋顶还在漏。'))))
open(M + 'mod.yml', 'w', encoding='utf-8').write(_m)
exec(open('gate_talk.py', encoding='utf-8').read())   # who says what, and what the map does
json.dump(ZH, open('/tmp/exiles_zh.json', 'w', encoding='utf-8'), ensure_ascii=False)
_b = open(M + 'rulesets/maw/balance.yml', encoding='utf-8').read(); _k = '  shepherds_fold.blv: {band: [6, 10, 15], madness_level: 50}\n'; assert _k in _b
open(M + 'rulesets/maw/balance.yml', 'w', encoding='utf-8').write(_b.replace(_k, _k + '  gateway.odm: {band: [9, 11, 14], madness_level: 54}\n  rosewood.odm: {band: [9, 11, 14], madness_level: 54}\n  whitereach.odm: {band: [10, 12, 15], madness_level: 55}\n  redgorge.odm: {band: [10, 12, 15], madness_level: 55}\n  sunken_cloister.blv: {band: [10, 12, 15], madness_level: 55}\n  dragon_hoard.blv: {band: [10, 12, 15], madness_level: 55}\n').rstrip('\n') + '\n  20530: 4.5\n  20539: 3.5\n  20542: 4\n')
# ---- chapter 2's own models
_dr = yaml.safe_load(open(M + 'tables/decorations.yml', encoding='utf-8')); _db = yaml.safe_load(open(M + 'models/decorations.yml', encoding='utf-8')); _idx = json.load(open('art/props/index.json'))
_GH = {'snowpine': ('A snowy pine', '雪松'), 'snowfir': ('A tall snowy fir', '高大的雪杉'), 'snowsap': ('A young pine', '小松树'),
       'dragonmouth': ('A cave mouth', '洞口'), 'lavapool': ('Lava', '岩浆'), 'windmill': ('A windmill', '风车'), 'wheatbed': ('Wheat', '麦田'), 'cabbagebed': ('Cabbages', '卷心菜'), 'scarecrow': ('A scarecrow', '稻草人'), 'darkpine': ('A dark pine', '黑松'), 'greattree': ('The great tree', '参天大树'), 'mushhouse': ('A house in a mushroom', '蘑菇屋'), 'giantcap': ('A giant toadstool', '巨大的毒蘑菇'), 'palecap': ('A pale mushroom', '白蘑菇'), 'stump': ('A stump', '树桩'), 'sawmill': ('A sawmill', '锯木厂'), 'whitetower': ('A white tower', '白塔'),
       'spire': ('The top of a bell tower', '钟楼的尖顶'), 'blacktower': ('The black tower', '黑塔'), 'iceknight': ('Somebody in a block of ice', '冰块里的人'), 'icefangs': ('Ice', '冰锥'), 'snowman': ('A snowman', '雪人'), 'icehulk': ('A ship, frozen in', '冻住的船'), 'skyglass': ('A long brass eye', '黄铜长筒镜'),
       'rockarch': ('A stone arch', '天然石拱'), 'hoodoo': ('A balanced rock', '顶着石头的石柱'), 'hoodoo2': ('A balanced rock', '顶着石头的石柱'), 'beastskull': ('A very large skull', '巨大的头骨'), 'ribcage': ('Ribs', '一副肋骨'), 'ogrehall': ('A hall of whole trunks', '原木大屋'), 'fumarole': ('A smoking hole', '冒烟的石洞'), 'bookcase': ('Books', '书'), 'hangrock': ('Dripstone', '钟乳石'), 'hangrock2': ('Dripstone', '钟乳石'), 'icicles': ('Icicles', '冰凌'), 'icefount': ('A fountain, stopped', '停住的喷泉'), 'goldchest': ('Wages, uncounted', '没点过数的工钱'), 'goldarms': ('Somebody who kept his boots on', '没脱靴子的那一位'), 'goldcups': ('The good service', '待客用的好餐具'), 'oldribs': ('Whoever slept here before', '从前睡在这里的那一位'), 'longtable': ('A long table', '长桌'), 'abbotchair': ("The abbot's chair", '院长的椅子'), 'bootheap': ('Boots', '靴子'), 'goldmound': ('Three hundred years of wages', '三百年的工钱')}
_no = max(r['number'] for r in _dr); _sp = max(r['sprite'] for r in _dr)
for _k, _n in enumerate(GATE, 1):
    _dr.append({'number': _no + _k, 'name': 'the_exiles_' + _n, 'hint': zh(*_GH[_n]), **({'radius': 24} if _n in ('snowpine', 'snowfir', 'snowsap', 'darkpine') else {'radius': 0, 'flags': 'MoveThrough'}), 'height': round(_idx[_n][0]), 'sprite': _sp + _k}); _db['decorations'].append({'name': 'the_exiles_' + _n, 'model': f'assets/models/the_exiles_{_n}.glb', 'height': _idx[_n][0], **({'yaw': 'random'} if _n in ('snowpine', 'snowfir', 'snowsap', 'darkpine') else {'yaw': 'facing', 'yaw_offset': -1.5708, **({'collision': 'mesh'} if _n not in ('wheatbed', 'cabbagebed') else {})})})
_in = {b['name'][11:]: b for b in yaml.safe_load(open(M + 'models/indoor_decorations.yml', encoding='utf-8'))['decorations']}; _had = {b['name'][11:] for b in _db['decorations']}
for _n in sorted(set(re.findall(r"(?:lay|w)\('(\w+)'", ''.join(open('studio/' + f + '.py', encoding='utf-8').read() for f in ('gate/yards', 'gate/camps', 'gate/marsh', 'gate/town', 'rose/gen_sketch', 'white/gen_sketch', 'red/gen_sketch', 'rose/host', 'white/host', 'red/host', 'gate/host'))))):   # furniture carried out of doors
    if _n in _in and _n not in _had: _db['decorations'].append({k: v for k, v in _in[_n].items() if k != 'z_offset'} | ({'collision': 'mesh'} if _n in ('counter', 'desk', 'dicetable', 'quintain', 'trough') else {}))
dump('tables/decorations.yml', _dr); dump('models/decorations.yml', _db)
_ib = yaml.safe_load(open(M + 'models/indoor_decorations.yml', encoding='utf-8')); _ib['decorations'] += [{'name': 'the_exiles_' + n, 'model': f'assets/models/the_exiles_{n}.glb', 'height': _idx[n][0], 'yaw': 'facing', 'yaw_offset': -1.5708, 'z_offset': _idx[n][1]} for n in ('goldmound', 'bootheap', 'longtable', 'abbotchair', 'icefangs', 'bookcase', 'hangrock', 'hangrock2', 'icicles', 'icefount', 'goldchest', 'goldarms', 'goldcups', 'oldribs')]; dump('models/indoor_decorations.yml', _ib)
_np = yaml.safe_load(open(M + 'tables/npcs.yml', encoding='utf-8')); _faces = {7144: 7101, 7146: 7102, 7147: 7103, 7148: 7104, 7154: 7105, 7153: 7106, 7150: 7107, 7151: 7108, 7149: 7109, 7152: 7110, 7162: 7117, 7155: 7118, 7156: 7119, 7157: 7120, 7158: 7121, 7159: 7122, 7160: 7123, 7161: 7124}   # tools/portraits.py, chapter 2
for _r in _np: _r['portrait'] = _faces.get(_r['number'], _r['portrait'])
dump('tables/npcs.yml', _np); _hs = yaml.safe_load(open(M + 'tables/houses.yml', encoding='utf-8')); _keep = {'Tobit': 7111, 'Ember': 7112, 'Moss': 7113, 'Quill': 7114, 'Brother Ansgar': 7115, 'Hesta': 7116}
for _r in _hs: _r.update({'proprietor_picture': _keep[_r['proprietor_name']]} if _r.get('proprietor_name') in _keep else {})
dump('tables/houses.yml', _hs)
exec(open('host_talk.py', encoding='utf-8').read())   # 1.1.0: how the monsters of chapter 2 fight
json.dump(ZH, open('/tmp/exiles_zh.json', 'w', encoding='utf-8'), ensure_ascii=False)
