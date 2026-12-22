#!/usr/bin/env python3
"""The map scripts that need numbers of the built maps: gen329.py <mod folder>. Run after every copy of the maps."""
import json, re, sys, yaml
M = sys.argv[1].rstrip('/') + '/'; ZH = {}
def zh(e, z): ZH[e] = z; return json.dumps(e, ensure_ascii=False)
def ev(lua, i):
    m = re.search(r'^-- evt:%s\nRegisterEvent\((\d+), ' % re.escape(i), lua, re.M); return int(m.group(1)) if m else None
def body(lua, i):   # the plain effects of an event, without its condition
    m = re.search(r'^-- evt:%s\nRegisterEvent\(\d+, [^\n]*\n(.*?)^end' % re.escape(i), lua, re.M | re.S)
    if not m: return ''
    return ''.join(l + '\n' for l in m.group(1).split('\n') if re.match(r'    evt\.Set(Light|Sprite)\(', l))
MAPS = {
 'hideout': ('unsworn_hideout', 2107, 'guildmaster', 538, [
   (['sw_left', 'sw_right'], 'evt.HasQuestBit(150123)', "Hint: the oath stone in the den says it: left, right, left.", '提示：黑屋里的誓言石上写着：左，右，左。'),
   (['dice'], 'evt.HasQuestBit(150138)', "Hint: the dice always come up six and the house always wins. Do not bet. Turn the table over.", '提示：骰子永远是六点，庄家永远赢。别下注，掀桌子。'),
   (['board', 'vault'], 'evt.HasQuestBit(150057)', "Hint: exactly one portrait tells the truth. Try each name in turn and count the true sentences.", '提示：三幅画像里只有一个人说真话。把每个名字都当成贼试一遍，数数有几句是真的。'),
   (['chute'], 'mod_door', "Hint: this panel opens from the other end, at a crank with a coin on it.", '提示：这块板要从另一头打开，那边有个画着金币的摇柄。')]),
 'stable': ('dragoon_stable', 2108, 'old_glutton', None, [
   (['t_walk', 't_trot', 't_canter', 't_charge', 'arm'], 'mod_door', "Hint: step on the four plates in order, missing none: walk, trot, canter, charge.", '提示：按顺序踩四块踏板，一块也别漏：慢步、快步、跑步、冲锋。'),
   (['rollcall'], 'evt.HasQuestBit(150105)', "Hint: the muster roll is on the sergeant's desk in the bunk room, south of the muster hall. Bring it here.", '提示：点名册在军士的桌子上，就在集合厅南边的铺房里。拿来这里念。'),
   (['hay'], 'mod_door', "Hint: the winch for this gate is on the other side. There is another way up into the loft.", '提示：这扇门的绞盘在另一边，上草料阁楼还有别的路。')]),
 'fold': ('shepherds_fold', 2109, 'first_listener', 613, [
   (['b_wolf', 'b_lamb', 'b_ram', 'b_ewe', 'door_cot'], 'evt.HasQuestBit(150117)', "Hint: the song goes: wolf, lamb, ram, ewe.", '提示：歌谣的顺序是：狼、羊羔、公羊、母羊。'),
   (['door_b'], 'mod_door', "Hint: the bathhouse key hangs on a peg by the dogs, in the kennel.", '提示：浴室钥匙挂在狗窝边的木钉上。'),
   (['door_s'], 'mod_door', "Hint: the store key lies in the water of the bathhouse.", '提示：仓库钥匙沉在浴室的水里。'),
   (['door_t'], 'mod_door', "Hint: the counting room key is in the store, in a crate for the lambs.", '提示：账房钥匙在仓库里，藏在写着“给羊羔”的箱子中。'),
   (['door_c'], 'mod_door', "Hint: the key with the star is in the treasurer's desk in the counting room.", '提示：带星的钥匙在账房司库的桌子里。')]),
 'cave': ('foothillcave', 2101, 'spider_mother', 634, []),
 'pass': ('pillarpass', None, None, None, [
   (['thing:locked1'], 'mod_door', "Hint: Gruk Skullsplitter, chief of the goblins, carries this key.", '提示：这把钥匙在哥布林首领“裂颅者格鲁克”身上。'),
   (['thing:locked2'], 'mod_door', "Hint: Ssarak the Nest Elder carries this key.", '提示：这把钥匙在“巢穴长老萨萨克”身上。'),
   (['thing:locked3'], 'mod_door', "Hint: Black Wren, who leads the outlaws, carries this key.", '提示：这把钥匙在强盗头子“黑鹪”身上。'),
   (['thing:locked4'], 'mod_door', "Hint: Kesh Bowtongue, the lizardman archer, carries this key.", '提示：这把钥匙在蜥蜴人弓手“弓舌克什”身上。'),
   (['thing:locked5'], 'mod_door', "Hint: Mad Orlo, the pirate wizard, carries this key.", '提示：这把钥匙在海盗巫师“疯子奥洛”身上。'),
   (['thing:cairn_wrong_1', 'thing:cairn_wrong_2', 'thing:cairn_right'], 'mod_door', "Hint: read all three weathered steles first. Then look for the cairn where the first light falls: in the east.", '提示：先把三块风化的石碑都读一遍，再去找晨光最先照到的那堆石头：在东边。')]),
}
for name, (mp, uni, beh, helper, hints) in MAPS.items():
    lua = open(M + f'maps/{mp}.lua', encoding='utf-8').read()
    out = [f'-- Written by tools/gen329.py for {mp}: the boss\'s script and helpers, and the puzzle hints (mod.yml settings).']
    if uni:
        acts = yaml.safe_load(open(M + f'maps/{mp}.scene.yml', encoding='utf-8'))['initial_state']['actors']
        boss = [a['actor_index'] for a in acts if a.get('unique_name_index') == uni]; boss = boss or ([0] if '--draft' in sys.argv else []); assert len(boss) == 1, (mp, boss)
        out += [f'local Boss = {boss[0]}', 'RegisterMapOnLoadEvent(5201, nil, function()', f'    evt.SetActorBehavior(Boss, "the_exiles/{beh}")', 'end)']
        if helper: out += ['RegisterEvent(5202, nil, function()', '    local x, y, z = evt.GetMapActorPosition(Boss)', '    local count = mod.setting("guards")',
            '    if evt.RulesetInfo().id == "maw" then count = math.min(count, 1) end', '    if x ~= nil and count > 0 then',
            f'        evt.SummonMonstersById{{monster = {helper}, x = x, y = y, z = z, count = count, radius = 180, loot = false}}', '    end', 'end)']
    if name == 'hideout':
        out += ['RegisterEvent(5203, nil, function()', '    evt.SetQuestBit(150144)', body(lua, 'lamps_out').rstrip('\n'), 'end)',
                'RegisterEvent(5204, nil, function()', '    evt.ClearQuestBit(150144)', body(lua, 'lamps_on').rstrip('\n'), 'end)']
    if name == 'fold':   # the First Listener is dead: his people have nothing left to listen to
        calm = ['    for _, g in ipairs({2, 3, 4, 5, 8, 9, 11, 12}) do evt.SetMonGroupBit(g, MonsterBits.Hostile, 0) end']
        out += ['RegisterMapTimerEvent(5205, 60, function()', '    if not evt.HasQuestBit(150118) or mod.get("fold_calm", 0) == 1 then return end', '    mod.set("fold_calm", 1)', *calm,
                '    evt.StatusText(tr(%s), 7)' % zh('One by one the Listeners lower their staves, and look at their hands.', '倾听者一个接一个放下了手杖，低头看着自己的手。'), 'end)',
                'RegisterMapOnLoadEvent(5206, nil, function()', '    if evt.HasQuestBit(150118) then', '    ' + calm[0], '    end', 'end)']
    if name == 'pass':   # awards the companies and the lord give; companions on the road are not in the camp
        out += ['local award = {{150069, 42101, 150151}, {150103, 42102, 150152}, {150113, 42103, 150153}, {150065, 42104, 150154}, {150137, 42105, 150155}}',
                'local function follow()', '    for group, who in pairs({[101] = {7140, 150141}, [102] = {7136, 150142}}) do',
                '        if evt.HasQuestBit(who[2]) then evt.SetMonGroupBit(group, MonsterBits.Invisible, evt.HasFollower(who[1]) and 1 or 0) end', '    end', 'end',
                'RegisterMapOnLoadEvent(5211, nil, follow)', 'RegisterMapTimerEvent(5210, 60, function()', '    follow()', '    for _, a in ipairs(award) do',
                '        if evt.HasQuestBit(a[1]) and not evt.HasQuestBit(a[3]) then', '            evt.SetQuestBit(a[3]); evt.ForPlayer(Players.All); SetAward(a[2]); evt.ForPlayer(Players.Current)', '        end', '    end', 'end)']
    if name == 'pass':   # the five leaders' scripts and what they call for; Black Wren's surrender; the deer
        acts = yaml.safe_load(open(M + f'maps/{mp}.scene.yml', encoding='utf-8'))['initial_state']['actors']
        num = {a['unique_name_index']: a['actor_index'] for a in acts if a.get('unique_name_index')}
        if '--draft' in sys.argv: num = {n: num.get(n, 0) for n in range(2102, 2107)}
        out += ['local leaders = {' + ', '.join('[%d] = "%s"' % (num[n], b) for n, b in zip(range(2102, 2107), ('gruk', 'ssarak', 'wren', 'kesh', 'orlo'))) + '}',
                'local Wren = %d' % num[2104], 'RegisterMapOnLoadEvent(5212, nil, function()', '    for actor, script in pairs(leaders) do evt.SetActorBehavior(actor, "the_exiles/" .. script) end',
                '    if evt.HasQuestBit(150157) or evt.HasQuestBit(150158) then evt.SetMonGroupBit(73, MonsterBits.Invisible, 1) end', 'end)',
                'local function call(event, boss, monster)', '    RegisterEvent(event, nil, function()', '        local x, y, z = evt.GetMapActorPosition(boss)', '        local count = mod.setting("guards")',
                '        if evt.RulesetInfo().id == "maw" then count = math.min(count, 1) end',
                '        if x ~= nil and count > 0 then evt.SummonMonstersById{monster = monster, x = x, y = y, z = z, count = count, radius = 260, loot = false} end', '    end)', 'end',
                *['call(%d, %d, %d)' % (e, num[n], m) for e, n, m in ((5220, 2102, 550), (5221, 2103, 493), (5222, 2105, 571), (5226, 2106, 188))],
                '-- Black Wren gives up: her people with her, and the talk opens (NPC 7141).', 'RegisterEvent(5223, nil, function()', '    evt.SetQuestBit(150156)',
                '    evt.SetMonGroupBit(73, MonsterBits.Hostile, 0)', '    evt.SetMonsterBit(Wren, MonsterBits.Hostile, false)', '    evt.SpeakNPC(7141)', 'end)',
                'RegisterEvent(5224, nil, function() evt.SetMonGroupBit(73, MonsterBits.Hostile, 1) end)',
                'RegisterEvent(5225, nil, function() if not evt.HasQuestBit(150157) and not evt.HasQuestBit(150158) then evt.SetQuestBit(150159) end end)',
                'RegisterEvent(5227, nil, function() evt.SetMonGroupBit(73, MonsterBits.Invisible, 1) end)',
                '-- Let go, she pays in venison: once a week, when the party comes by the camp.', 'RegisterMapTimerEvent(5213, 60, function()', '    if not evt.HasQuestBit(150157) then return end',
                '    local now, last = evt.CurrentGameMinutes(), mod.get("deer", 0)', '    if last == 0 then mod.set("deer", now - 4 * 1440) return end', '    local x, y = evt.GetPartyPosition()',
                '    if now - last < 7 * 1440 or x < -4000 or x > 5600 or y < 1400 or y > 9000 then return end', '    mod.set("deer", now)', '    AddValue(Food, 3)',
                '    evt.StatusText(tr(%s), 7)' % zh('A deer lies at the edge of the camp, neatly dressed, and nobody near it. The cook asks no questions. +3 Food', '营地边上放着一头鹿，收拾得干干净净，四下里却没有人。厨娘什么也没问。食物+3'), 'end)']
    rows = []
    for ids, done, e, z in hints:
        for i in ids:
            n = ev(lua, i); assert n, (mp, i)
            d = done
            if done == 'mod_door':   # done when the map variable that the event itself asks for is set
                src = re.search(r'^-- evt:%s\nRegisterEvent.*?^end' % re.escape(i), lua, re.M | re.S).group(0)
                k = re.findall(r'IsAtLeast\(MapVar\((\d+)\), 1\)', src)
                if i.startswith('t_'): k = [re.findall(r'IsAtLeast\(MapVar\((\d+)\), 1\)', re.search(r'^-- evt:arm\n.*?^end', lua, re.M | re.S).group(0))[0]]
                if i.startswith('thing:cairn'): k = [re.findall(r'IsAtLeast\(MapVar\((\d+)\), 1\)', re.search(r'^-- evt:thing:cairn_right\n.*?^end', lua, re.M | re.S).group(0))[-1]]
                assert k, (mp, i); d = f'IsAtLeast(MapVar({k[-1]}), 1)'
            rows.append(f'    [{n}] = {{function() return {d} end, tr({zh(e, z)})}},')
    if rows: out += ['local hint = {', *rows, '}', f'mod.on("event_completed", {{map = "{mp}.{"odm" if name == "pass" else "blv"}", scope = "map"}}, function(e)',
        '    local h = hint[e.event]', '    if h and mod.setting("hints") == 1 and not h[1]() then evt.StatusText(h[2], 9) end', 'end)']
    open(M + f'scripts/{name}.lua', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
t = ['-- Written by tools/gen329.py: Castle Ironfist, back from the first year.', 'mod.on("map_enter", {cause = "travel"}, function()',
     '    if evt.HasQuestBit(150010) and mod.get("home_line", 0) == 0 then', '        mod.set("home_line", 1)',
     '        evt.StatusText(tr(%s), 8)' % zh('Fifty years in one step. The air still smells of pine resin. Somewhere on this land your pillars must be standing yet.', '一步跨过了五十年，空气里还留着松脂的味道。你们立的界柱，应该还在这片土地的什么地方。'), '    end', 'end)']
RELICS = [   # what is left of the first year says one thing more to those who were there, by what they did
 ('pillar', -4740, 19420, [('', 'Your boundary pillar. Two generations of boys have cut their names in it. Yours are at the bottom, under the moss, in a hand you do not remember.', '你们立的界柱。两代男孩在上面刻满了名字。你们的在最底下，盖着青苔，那笔迹你们自己都不记得了。')]),
 ('sword', 16400, 14950, [('150049', 'The stone you pulled the sword out of. It still looks relieved.', '你们拔出剑来的那块石头，看上去还是一副松了口气的样子。'), ('', 'The stone, and no sword in it. Somebody must have managed it after you gave up.', '石头还在，剑没了。看来你们放弃以后，还是有人拔出来了。')]),
 ('wolf', 17900, 14960, [('150081', "Kilburn's stone. The wolf on it has one ear. He could have had it carved whole.", '科尔本的墓碑。上面刻的狼只有一只耳朵。他本来可以让人刻全的。'), ('', "Kilburn's stone. There is a wolf on it, and room for a line that nobody wrote.", '科尔本的墓碑。上面刻着一只狼，还留了一行空，没有人写。')]),
 ('rail', 16080, -14830, [('150128', 'A hitching rail, forty rings, all worn bright. Three old grain sacks hang on it, washed and folded.', '一根拴马栏，四十个铁环，个个磨得发亮。栏杆上搭着三条旧粮袋，洗过，叠得整整齐齐。'),
                              ('150129', 'A hitching rail, forty rings, all worn bright. The cart tracks on the road stop here, all of them, and none goes on.', '一根拴马栏，四十个铁环，个个磨得发亮。路上的车轮印到这里就全停了，没有一道再往前走。'), ('', 'A hitching rail with forty rings. Nobody here owns a horse.', '一根拴马栏，四十个铁环。这里没有人养马。')]),
 ('crook', 4560, -8330, [('150119', "Mother Hild's crook. When the wind drops you can almost hear bells, a long way north.", '希尔德大娘的牧杖。风停的时候，几乎能听见北边很远的地方有铃声。'), ('150120', "Mother Hild's crook. Behind the hill somebody is singing without a tune, and does not stop for breath.", '希尔德大娘的牧杖。山后头有人在唱，不成调子，也不换气。'),
                            ('', "A shepherd's crook, taller than a shepherd. Forty flowers, and somebody has counted them.", '一根牧杖，比牧羊人还高。四十朵花，有人数过。')])]
t += ['-- One line at each thing the first year left here, once, by what the party did there.', 'local relics = {']
for _n, _x, _y, _ls in RELICS:
    t += ['    {key = "relic_%s", x = %d, y = %d, lines = {%s}},' % (_n, _x, _y, ', '.join('{%s, tr(%s)}' % (q or 0, zh(e, z)) for q, e, z in _ls))]
t += ['}', 'RegisterMapTimerEvent(5230, 60, function()', '    if not evt.HasQuestBit(150010) then return end', '    local x, y = evt.GetPartyPosition()', '    for _, r in ipairs(relics) do',
      '        if math.abs(x - r.x) < 500 and math.abs(y - r.y) < 500 and mod.get(r.key, 0) == 0 then', '            mod.set(r.key, 1)',
      '            for _, l in ipairs(r.lines) do', '                if l[1] == 0 or evt.HasQuestBit(l[1]) then evt.StatusText(l[2], 9) return end', '            end', '        end', '    end', 'end)']
open(M + 'scripts/today.lua', 'w', encoding='utf-8').write('\n'.join(t) + '\n')
json.dump(ZH, open('/tmp/gen329_zh.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('gen329: map scripts written')
