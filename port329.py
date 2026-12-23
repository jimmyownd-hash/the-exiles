import subprocess, sys
# What OpenYAMM 3.29 gave us (exec'd at the end of port327.py): company gear and its sets, boss behaviours, puzzle
# hints and the boss guard option, the ending. Map scripts with event and actor numbers: tools/gen329.py.
def _line(old_start, add, zadd):   # a sentence more in somebody's speech
    old = next(k for k in ZH if k.startswith(old_start)); new = old + ' ' + add; zh(new, ZH[old] + zadd); return old, new
def _gear(n, pic, name, zhn, desc, zhd, sprite, stat, sid, group='Misc', mods=(1, 0), equip=None, value=300):
    _it(n, pic, name, zhn, desc, zhd, sprite, stat, group, value, False, mods, equip); SETS[n] = sid
SETS = {14126: 'dragoon', 14127: 'fold'}
_gear(14129, '6boots2', "Dragoon's Spurred Boots", '龙骑士的马刺靴', 'The spurs are polished every Sunday. There is nothing to spur.', '马刺每个礼拜天都擦得锃亮，可惜没有马可刺。', 333, 'Boots', 'dragoon', mods=(1, 6), equip=(540, 289), value=400)
_gear(14130, 'cutlass2', "Dragoon's Sabre", '龙骑士的马刀', 'Balanced for a rider leaning out of the saddle. On foot you learn to lean out of nothing.', '重心是照着骑手探身劈砍配的。没有马，只好凭空探身。', 306, 'Weapon', 'dragoon', group='Sword', mods=('2d4', 6), equip=(19, 153), value=700)
_gear(14131, 'gontlet1', 'Gloves of the Left Hand', '左手的手套', 'Two gloves, both for the left hand. The Guild ordered them that way.', '两只手套，都是左手的。暗影会订货时特意这么要的。', 332, 'Gauntlets', 'shadow', mods=(1, 4), value=250)
_gear(14132, 'belt3a', 'Belt of Other Pockets', '别人口袋的腰带', 'It has nine pockets, all of them cut from other coats.', '上面缝着九个口袋，每一个都是从别人外套上裁下来的。', 330, 'Belt', 'shadow', mods=(0, 0), equip=(545, 187), value=350)
_gear(14133, 'ldagger2', "Nobody's Knife", '无主之刃', 'Somebody has scratched out the name on the blade, and then the name under that one.', '刀身上的名字被人刮掉了，刮掉的名字底下，还有一个被刮掉的名字。', 308, 'Weapon', 'shadow', group='Dagger', mods=('2d3', 6), equip=(18, 119), value=700)
_gear(14134, '6hat1', 'Knitted Cap', '毛线帽', 'It has two holes at the top. They are not for your ears.', '帽顶留了两个洞，不是给你的耳朵留的。', 328, 'Helm', 'fold', mods=(1, 3), equip=(542, 40), value=250)
_gear(14135, 'belt1a', 'Belt of Forty Knots', '四十结腰带', 'One knot for each sheep. It is a long belt, and a short story.', '一只羊打一个结。腰带很长，故事很短。', 330, 'Belt', 'fold', mods=(0, 0), equip=(545, 181), value=350)
_items = yaml.safe_load(open(M + 'tables/items.yml', encoding='utf-8'))
for _r in _items:
    if _r['number'] in SETS: _r['set_id'] = SETS[_r['number']]
dump('tables/items.yml', _items)
dump('tables/item_sets.yml', [
    {'set_id': 'dragoon', 'required_piece_count': 2, 'speed': 5, 'melee_attack': 3},
    {'set_id': 'dragoon', 'required_piece_count': 3, 'melee_damage_pct': 10, 'max_health': 10},
    {'set_id': 'shadow', 'required_piece_count': 2, 'luck': 5, 'skill_bonuses': 'DisarmTraps:2|Perception:2'},
    {'set_id': 'shadow', 'required_piece_count': 3, 'accuracy': 5, 'armor_class': 6},
    {'set_id': 'fold', 'required_piece_count': 2, 'max_health': 10, 'body_resistance': 10},
    {'set_id': 'fold', 'required_piece_count': 3, 'max_sp': 10, 'all_resistances': 5}])
# One piece of each grows with its owner.
dump('tables/item_effects.yml', [
    {'item_id': 14130, 'formula_stat': 'might', 'formula_source': 'Sword', 'formula_scale': 1, 'formula_divisor': 2, 'formula_cap': 8},
    {'item_id': 14133, 'formula_stat': 'speed', 'formula_source': 'Dagger', 'formula_scale': 1, 'formula_divisor': 2, 'formula_cap': 8},
    {'item_id': 14127, 'formula_stat': 'endurance', 'formula_source': 'level', 'formula_scale': 1, 'formula_divisor': 3, 'formula_cap': 8}])
# Who hands it over: every step up in a company.
_h = yaml.safe_load(open(M + 'tables/hand_ins.yml', encoding='utf-8')); _swap = {}
for _t, _n, _s, _a, _za in [
        (61303, 14129, 'Seven horses, and every', 'And take these boots. You will do the same walking as the rest of us.', '还有，这双靴子拿去，往后你们跟我们一样，全靠走。'),
        (61304, 14130, 'They fell out?', 'This sabre was the second name. He would want it used.', '这把马刀，就是第二个名字的。他会愿意有人用它。'),
        (61296, 14132, "The Guildmaster's key! Black", 'Take the belt. Do not ask whose pockets those are.', '腰带你们拿去，别问那些口袋是谁的。'),
        (61297, 14133, 'You found the hall of the first', 'The knife belongs to nobody, so it may as well be you.', '这把刀不属于任何人，那就不妨属于你们。'),
        (61313, 14134, 'That is Button', 'Here is a cap. I knitted it for somebody with ears.', '这顶帽子给你们，本来是给一位长耳朵的织的。'),
        (61314, 14135, 'You read my book, then', 'Wear this belt. Forty knots. Do not undo any.', '把这条腰带系上。四十个结，一个也别解开。')]:
    _o, _w = _line(_s, _a, _za); _r = next(r for r in _h if r['topic'] == _t); assert _r['text'] == _o and not _r['reward_item'], _t
    _r['text'] = _w; _r['reward_item'] = _n; _swap[_o] = _w
dump('tables/hand_ins.yml', _h, '# Every step that ends a journal quest: the game shows its quest marker (grey ?, gold when ready).\n')
_c = open(M + 'scripts/camp.lua', encoding='utf-8').read()
_o, _w = _line('You went down and came back up', 'Here, gloves. They are both left ones.', '给，手套，两只都是左手的。'); assert _c.count(lstr(_o)) == 1
_c = _c.replace(lstr(_o), lstr(_w)); _i = _c.index(lstr(_w)); _j = _c.rindex('item = 0', 0, _i); _c = _c[:_j] + 'item = 14131' + _c[_j + 8:]
# The end of chapter one: Lord Ironfist has no order left.
_end = zh("Orders? None. For once I have none. Sit down.\n\nA year ago we fell out of a gate with forty riders, no horses and one wagon of wet grain. Now there are pillars at the borders, a banner on the tower, and a hut that has become a street. My clerk has written it all down, and he asks whose name goes at the top. Mine, of course. But he has left a line under it, and I told him to leave it empty. You will know what belongs there.",
          "命令？没有了，难得我也有没命令的时候。坐吧。\n\n一年前，我们从石门里跌出来：四十个骑兵，没有一匹马，还有一车淋湿的粮食。如今边界上立起了界柱，塔楼上飘着旗，当初那间小屋已经连成了一条街。书记官把这些都写了下来，问我最上面该写谁的名字。当然是我的。不过他在下面留了一行，我叫他空着。那一行该写什么，你们心里有数。")
_c = _c.replace('    elseif s.text ~= "" then evt.SetMessage(s.text) end\nend', '    elseif s.text ~= "" then evt.SetMessage(s.text) end\n    if s.ending then mod.ending(s.ending) end\nend', 1); assert 's.ending' in _c
_k = 'topic(61208, "Your orders", {\n'; assert _k in _c
_c = _c.replace(_k, _k + '    {req = {150065}, forb = {}, take = 0, takeall = 0, gold = 0, xp = 0, item = 0, set = {}, clear = {}, ending = "first_year",\n     text = tr(%s),\n     wait = ""},\n' % lstr(_end))
open(M + 'scripts/camp.lua', 'w', encoding='utf-8').write(_c)
# ---- the bosses
os.makedirs(M + 'assets/behaviors', exist_ok=True)
def _beh(name, code, says):
    for e, z in says.items(): code = code.replace('$' + e.split()[0] + '$', lstr(zh(*(e.split(None, 1)[1], z))))
    assert '$' not in code, (name, code); open(M + f'assets/behaviors/{name}.lua', 'w', encoding='utf-8').write(code)
_beh('guildmaster', '''-- The Guildmaster (Unsworn hideout). At half health he snuffs the lamps, slips away and calls his men; events of
-- scripts/hideout.lua do what a behaviour cannot.
local LampsOut, Guards, LampsOn = 5203, 5202, 5204
return Behavior.define{
    onHealthBelow = {
        [0.5] = function(self, s)
            self:say($a$)
            self:runEvent(LampsOut)
            self:blink()
            self:runEvent(Guards)
            self:startTimer("back", 6)
        end,
        [0.2] = function(self, s)
            self:say($b$)
            self:blink()
            self:setSpeed(1.3)
            self:setNoFlee(true)
        end,
    },
    onTimer = {
        back = function(self, s)
            self:say($c$)
            self:setSpeed(1.15)
        end,
    },
    onDeath = function(self, s) self:runEvent(LampsOn) end,
}
''', {'a The Guildmaster pinches out the lamp. The dark has more people in it than the light had.': '头目捏灭了灯。黑暗里的人，比灯下的多。',
      'b "The left hand!" shouts the Guildmaster, and is somewhere else.': '“左手！”头目一声大喊，人已经到了别处。',
      'c Your eyes get used to the dark. His were used to it already.': '你们的眼睛慢慢适应了黑暗，他的眼睛早就适应了。'})
_beh('spider_mother', '''-- The Spider Mother (Foothill Cave): two broods hatch while she lives.
local Brood = 5202
return Behavior.define{
    onHealthBelow = {
        [0.6] = function(self, s)
            self:say($a$)
            self:runEvent(Brood)
        end,
        [0.3] = function(self, s)
            self:say($b$)
            self:runEvent(Brood)
            self:setNoFlee(true)
            self:setSpeed(1.25)
        end,
    },
}
''', {'a The white bundles on the walls begin to move.': '墙上那些白色的茧动了起来。', 'b The Spider Mother is out of patience. She still has eggs.': '蛛母没有耐心了，蛋倒是还有。'})
_beh('old_glutton', '''-- Old Glutton (the larder behind the eighth stall): slow and fat until it is hurt; then it curls up behind its scales.
return Behavior.define{
    onHealthBelow = {
        [0.5] = function(self, s)
            self:say($a$)
            self:setNoFlee(true)
            self:setSpeed(1.35)
        end,
        [0.25] = function(self, s)
            self:say($b$)
            self:setSpeed(1)
            self:setArmoredFront(60, 0.4)
        end,
    },
}
''', {'a Old Glutton stops chewing. It has not had to run for its dinner in a year.': '老饕停下了咀嚼。它已经一年没为一顿饭跑过了。',
      'b Old Glutton tucks its head behind its scales. Its back is another matter.': '老饕把头缩到了鳞甲后面。后背嘛，就另说了。'})
_beh('first_listener', '''-- The First Listener (the white hall): the star hums and nothing thrown reaches him; when it stops, he is only a man.
local Choir = 5202
return Behavior.define{
    onHealthBelow = {
        [0.65] = function(self, s)
            self:say($a$)
            self:addWard{id = "hum", radius = 240, seconds = 10, visual = {color = {150, 190, 255}}}
            self:runEvent(Choir)
        end,
        [0.3] = function(self, s)
            self:say($b$)
            self:addWard{id = "hum", radius = 240, seconds = 6, visual = {color = {255, 220, 140}}}
            self:setSpeed(1.2)
        end,
    },
    onWardExpired = function(self, s) self:say($c$) end,
}
''', {'a The star begins to hum. Arrows and spells slow down to listen. Walk up to him.': '星石嗡嗡作响，箭矢和法术都慢下来听它。走到他跟前去。',
      'b "It says... it says..." The First Listener has stopped listening.': '“它说……它说……”第一位倾听者已经不听了。',
      'c The humming stops.': '嗡鸣声停了。'})
open(M + 'models/behaviors.yml', 'w', encoding='utf-8').write('# The bosses\' own scripts; tools/gen329.py gives each its actor (evt.SetActorBehavior).\nschema: openyamm.actorBehaviors.v1\nbehaviors:\n'
    + ''.join(f'  the_exiles/{b}: assets/behaviors/{b}.lua\n' for b in ('guildmaster', 'spider_mother', 'old_glutton', 'first_listener')))
# ---- the bosses' own kinds: a placed monster's `hp` is not what the game plays, so each boss is a row of its own
import csv
_A = '../oy327/assets_dev/engine/data_tables/'
_cells = lambda f, n: next(r for r in csv.reader(open(_A + f, encoding='latin1'), delimiter='\t') if r and r[0] == str(n))
_actors = {}
for _w in ('mm8', 'mm7', 'mm6'): _actors.update({a['descriptor']: a for a in yaml.safe_load(open('../oy327/assets_dev/worlds/%s/models/actors.yml' % _w, encoding='utf-8'))['actors']})
_st, _de, _ac = [], [], []
_v = lambda x: int(x) if re.fullmatch(r'-?\d+', x.strip()) else x.strip()
def _kinds(rows):
  for _num, _base, _nm, _z, _hp, _big, _more in rows:
      c = _cells('monster_data.txt', _base); d = _cells('monster_descriptors.txt', _base); pic = 'Exiles %s A' % _nm.split()[-1]
      s = {'number': _num, 'name': zh(_nm, _z), 'picture': pic}
      for k, i in dict(level=3, ac=5, experience=6, treasure=7, fly=9, move=10, ai_type=11, hostility=12, speed=13, recovery=14, preference=15, special_attack=16, attack1_type=17, attack1_damage=18, attack1_missile=19,
                       attack2_chance=20, attack2_type=21, attack2_damage=22, attack2_missile=23, spell1_chance=24, spell1=25, spell2_chance=26, spell2=27, fire_resistance=28, air_resistance=29, water_resistance=30,
                       earth_resistance=31, mind_resistance=32, spirit_resistance=33, body_resistance=34, light_resistance=35, dark_resistance=36, physical_resistance=37, special=38).items(): s[k] = _v(c[i])
      for _k in ('attack1_missile', 'attack2_missile'):
          if s[_k] == 'Dagger': s[_k] = 'MM9Knife'   # the thrown knife a mod may name
      s.update(dict(dict(hp=_hp, experience=s['experience'] * 3, hostility=4), **_more)); s['ai_type'] = {'Suicidal': 'Suicide', 'Aggressive': 'Aggress'}.get(s['ai_type'], s['ai_type']); _st.append(s)
      _de.append({'number': _num, 'internal_name': pic, 'height': round(int(d[2]) * _big), 'radius': round(int(d[3]) * min(_big, 1.15)), 'movement_speed': _v(d[4]), 'attack_sound': _v(d[7]), 'death_sound': _v(d[8]), 'wince_sound': _v(d[9]), 'aware_sound': _v(d[10]),
                  **dict(zip(('sprite_standing', 'sprite_walking', 'sprite_attack_melee', 'sprite_attack_ranged', 'sprite_hit', 'sprite_dying', 'sprite_dead', 'sprite_bored'), d[11:19])), 'inspect_y_offset': _v(d[19]), 'inspect_attack_chance': _v(d[20]), 'hit_material': d[22]})
      a = dict(_actors[c[2]]); a.pop('scale_reference', None); a['descriptor'] = pic; a['scale'] = round(a['scale'] * _big, 2); _ac.append(a)
      for _k, _t in ((1, 'B'), (2, 'C')):   # the game wants families of three: the other two are the same, and never placed
          _st.append(dict(s, number=_num + _k, picture=pic[:-1] + _t)); _de.append(dict(_de[-_k], number=_num + _k, internal_name=pic[:-1] + _t)); _ac.append(dict(a, descriptor=pic[:-1] + _t))
_kinds(((20503, 639, 'The Guildmaster', '头目', 300, 1.08, {}), (20506, 424, 'Old Glutton', '老饕', 260, 1.35, {'fly': 'N', 'level': 16}),
                                       (20509, 491, 'The First Listener', '第一位倾听者', 240, 1.12, {}), (20512, 635, 'Spider Mother', '蛛母', 110, 1.6, {})))
dump('tables/monster_stats.yml', _st); dump('tables/monster_descriptors.yml', _de); dump('models/actors.yml', {'actors': _ac})
# ---- worn together
_say = {'dragoon': ('Boots, sabre, cloak. All you lack is the horse.', '靴子、马刀、斗篷都齐了，就差一匹马。'),
        'shadow': ('Gloves, belt, knife. The shadows make a little room for you.', '手套、腰带、刀都齐了，影子给你们挪出了一点地方。'),
        'fold': ('Cap, belt, crook. Somewhere, somebody counts one more.', '帽子、腰带、牧杖都齐了。不知在哪儿，有人又多数了一只。')}
open(M + 'scripts/company.lua', 'w', encoding='utf-8').write('-- A line when a member first wears a whole company set (the bonuses are tables/item_sets.yml).\nlocal say = {\n'
    + ''.join('    %s = tr(%s),\n' % (k, lstr(zh(*v))) for k, v in _say.items()) + '''}
mod.on("equipment_changed", {}, function(change)
    for set, line in pairs(say) do
        local key = "worn_" .. set .. "_" .. change.member
        local pieces = mod.equippedSetCount(change.member, set)
        if pieces >= 3 and mod.get(key, 0) < 3 then evt.StatusText(line, 5) end
        mod.set(key, pieces)
    end
end)
''')
subprocess.run([sys.executable, 'tools/gen329.py', M, '--draft'], check=True)
for _e, _z in json.load(open('/tmp/gen329_zh.json', encoding='utf-8')).items(): zh(_e, _z)
# ---- mod.yml
_m = open(M + 'mod.yml', encoding='utf-8').read()
def _rep(a, b):
    global _m
    assert _m.count(a) == 1, a; _m = _m.replace(a, b)
_rep('version: "0.6.0"', 'version: "0.7.1"'); _rep('api: "1.0"', 'api: "1.1"')
# Saves of 0.5.0 go on (tests/upgrade.py): numbers keep their meaning; each map is rebuilt once. Raise a map's number
# when its layout, its map variables or its placements change again.
_rep('save_schema: 1\n', 'save_schema: 1\ncompatible_from: "0.5.0"\nmap_state_revisions:\n' + ''.join('  %s: 2\n' % x for x in ('outd3.odm', 'pillarpass.odm', 'foothillcave.blv', 'unsworn_hideout.blv', 'dragoon_stable.blv', 'shepherds_fold.blv')))
_rep('  - {table: items, append: tables/items.yml}\n', '  - {table: items, append: tables/items.yml}\n  - {table: item_effects, append: tables/item_effects.yml}\n  - {table: item_sets, append: tables/item_sets.yml}\n')
_rep('  - {kind: sky, file: rendering/sky.yml}\n', '  - {kind: sky, file: rendering/sky.yml}\n  - {kind: behaviors, file: models/behaviors.yml}\n')
_rep('  - scripts/camp.lua\n', '  - scripts/camp.lua\n  - scripts/company.lua\n' + ''.join('  - {file: scripts/%s.lua, map: %s}\n' % x for x in
     (('pass', 'pillarpass.odm'), ('cave', 'foothillcave.blv'), ('hideout', 'unsworn_hideout.blv'), ('stable', 'dragoon_stable.blv'), ('fold', 'shepherds_fold.blv'))))
_rep('  placed_monster_names: {begin: 2101, end: 2119}\n', '  placed_monster_names: {begin: 2101, end: 2119}\n  monsters: {begin: 20503, end: 20514}\n')
_rep('  - {table: item_sets, append: tables/item_sets.yml}\n', '  - {table: item_sets, append: tables/item_sets.yml}\n  - {table: monster_stats, append: tables/monster_stats.yml}\n  - {table: monster_descriptors, append: tables/monster_descriptors.yml}\n')
_rep('  - {kind: behaviors, file: models/behaviors.yml}\n', '  - {kind: behaviors, file: models/behaviors.yml}\n  - {kind: actor_models, file: models/actors.yml}\n')
_rep('lua_api: {version: "1.0"}\n', '''settings:
  - {id: hints, name: %s, type: toggle, default: 0}
  - {id: guards, name: %s, type: integer, max: 4, default: 2}
endings:
  - id: first_year
    headline: %s
    text: %s
    video: true
lua_api:
  version: "1.1"
  features: {behaviors: 1, map_objects: 3, summons: 1, settings: 1, endings: 1, equipment: 1, observers: 3, party: 1}
''' % tuple(json.dumps(zh(*x)) for x in (('The Exiles: puzzle hints', '流亡者：谜题提示'), ('The Exiles: helpers a boss calls', '流亡者：头目召来的帮手'),
      ('The First Year', '第一年'), ('In the first year after the gate, Lord Morglin Ironfist held a valley, a tower and a promise. The clerk left one line empty, for the vanguard.', '石门之后的第一年，莫格林·艾恩法斯特守住了一座山谷、一座塔楼和一个诺言。书记官空出了一行，留给他的先锋。'))))
open(M + 'mod.yml', 'w', encoding='utf-8').write(_m)
for _d in ('endings', 'videos'):
    if os.path.isdir('art/ending/' + _d): shutil.copytree('art/ending/' + _d, M + 'assets/' + _d, dirs_exist_ok=True)
json.dump(ZH, open('/tmp/exiles_zh.json', 'w', encoding='utf-8'), ensure_ascii=False)
exec(open('port330.py', encoding='utf-8').read())   # 0.8.0
