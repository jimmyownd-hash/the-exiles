# 0.9.0 (exec'd at the end of port330.py): the five leaders in the wilds are bosses, Black Wren can be spared, and what
# the party chose is remembered: by the camp, by the three companies, on Castle Ironfist's own map and by the Seer.
# QBits: 150156 Wren has yielded, 150157 let go, 150158 at the camp, 150159 fell; 150160/150161 the clerk's spoon.
# ---- the leaders' own kinds and scripts (placed by tools/leaders.py, bound by tools/gen329.py)
_kinds(((20515, 272, 'Gruk Skullsplitter', '裂颅者格鲁克', 110, 1.18, {'level': 8, 'attack1_damage': '2D6+2'}),
        (20518, 95, 'Ssarak the Nest Elder', '巢穴长老萨萨克', 120, 1.15, {'level': 8}),
        (20521, 256, 'Black Wren', '黑鹪', 110, 1.0, {'level': 8, 'special_attack': 'Weak', 'attack1_damage': '2D4+6'}),
        (20524, 572, 'Kesh Bowtongue', '弓舌克什', 100, 1.12, {'level': 8}),
        (20527, 189, 'Mad Orlo', '疯子奥洛', 80, 1.05, {'level': 7})))
for _r in _st:
    if _r['number'] in range(20524, 20527): _r['attack2_chance'] = 35
dump('tables/monster_stats.yml', _st); dump('tables/monster_descriptors.yml', _de); dump('models/actors.yml', {'actors': _ac})
_beh('gruk', '''-- Gruk Skullsplitter (the west downs): noise first, temper later.
local Band = 5220
return Behavior.define{
    onHealthBelow = {
        [0.66] = function(self, s)
            self:say($a$)
            self:runEvent(Band)
            self:setSpeed(1.1)
        end,
        [0.33] = function(self, s)
            self:say($b$)
            self:setNoFlee(true)
            self:setSpeed(1.4)
        end,
    },
}
''', {'a Gruk Skullsplitter beats his club on a rock. Goblins always come to a noise.': '裂颅者格鲁克拿棒子猛敲石头。哥布林一听见响动，准会过来。',
      'b Gruk Skullsplitter has lost his helmet and his temper.': '裂颅者格鲁克的头盔掉了，脾气也上来了。'})
_beh('ssarak', '''-- Ssarak the Nest Elder (the east downs): a new skin in front, an old back behind.
local Nest = 5221
return Behavior.define{
    onHealthBelow = {
        [0.6] = function(self, s)
            self:say($a$)
            self:setArmoredFront(70, 0.35)
        end,
        [0.3] = function(self, s)
            self:say($b$)
            self:runEvent(Nest)
            self:setNoFlee(true)
        end,
    },
}
''', {'a Ssarak sheds his skin. The new scales are hard in front. The back is still soft.': '萨萨克褪下一层皮。新鳞片正面很硬，后背还是软的。',
      'b Ssarak hisses, and the grass hisses back.': '萨萨克嘶嘶地叫，草丛里也有东西嘶嘶地应。'})
_beh('kesh', '''-- Kesh Bowtongue (the east beach): he keeps his distance; when that fails, nothing thrown crosses his sand.
local Reeds = 5222
return Behavior.define{
    onHealthBelow = {
        [0.7] = function(self, s)
            self:say($a$)
            self:setRangedBand(700, 1500)
        end,
        [0.4] = function(self, s)
            self:say($b$)
            self:addWard{id = "sand", radius = 220, seconds = 9, visual = {color = {230, 200, 120}}}
            self:runEvent(Reeds)
            self:setRangedBand()
        end,
    },
    onWardExpired = function(self, s) self:say($c$) end,
}
''', {'a Kesh Bowtongue steps back, and back again. He likes a long view.': '弓舌克什往后退，又往后退。他喜欢离远些看。',
      'b Kesh spits three times into the sand. No arrow will cross it for a while. Boots will.': '克什朝沙地上吐了三口唾沫。箭一时半会儿飞不过去，靴子可以。',
      'c The sand is only sand again.': '沙子又只是沙子了。'})
_beh('orlo', '''-- Mad Orlo (the south beach): he knows a great many spells, and is not sure which.
local Pupils = 5226
return Behavior.define{
    onHealthBelow = {
        [0.8] = function(self, s)
            self:say($a$)
            self:castNext{spell = "Poison Spray", skill = 4, mastery = "normal"}
        end,
        [0.5] = function(self, s)
            self:say($b$)
            self:blink()
            self:castNext{spell = "Lightning Bolt", skill = 3, mastery = "normal"}
        end,
        [0.25] = function(self, s)
            self:say($c$)
            self:runEvent(Pupils)
            self:blink()
            self:setNoFlee(true)
        end,
    },
}
''', {'a "Fireball!" cries Mad Orlo. It is not a fireball.': '“火球术！”疯子奥洛大喊一声。放出来的不是火球。',
      'b Mad Orlo asks his parrot what comes next. The parrot has been dead since Tuesday.': '疯子奥洛问他的鹦鹉下一句是什么。那只鹦鹉礼拜二就死了。',
      'c Two of Orlo\'s pupils wake up. He had forgotten that he had pupils.': '奥洛的两个徒弟醒了。他早忘了自己还有徒弟。'})
_beh('wren', '''-- Black Wren (the east ridge): beaten, she gives up, and the party decides (NPC 7141, scripts/camp.lua). Until it has,
-- nothing hurts her; she asks again if they only walk off a little way.
local Yield, Again, Fallen, Gone = 5223, 5224, 5225, 5227
local LetGo, AtCamp, Refused = 150157, 150158, 150159
return Behavior.define{
    onHealthBelow = {
        [0.65] = function(self, s)
            self:say($a$)
            self:blink()
            self:setSpeed(1.2)
        end,
        [0.35] = function(self, s)
            s.asked = 0
            self:setInvulnerable(true)
            self:setAiType("wimp")
            self:say($b$)
            self:runEvent(Yield)
            self:startTimer("wait", 1)
        end,
    },
    onLoad = function(self, s)
        if s.asked and not s.over then self:setInvulnerable(true) self:startTimer("wait", 1) end
    end,
    onTimer = {
        wait = function(self, s)
            if self:qbit(LetGo) or self:qbit(AtCamp) then
                s.over = true
                self:runEvent(Gone)
                self:leave()
            elseif self:qbit(Refused) then
                s.over = true
                self:setInvulnerable(false)
                self:setAiType()
                self:setNoFlee(true)
                self:setSpeed(1.35)
                self:runEvent(Again)
            else
                s.asked = s.asked + 1
                if s.asked % 15 == 0 and self:distanceToParty() < 700 then self:runEvent(Yield) end
                self:startTimer("wait", 1)
            end
        end,
    },
    onDeath = function(self, s) self:runEvent(Fallen) end,
}
''', {'a "Not bad," says Black Wren, from somewhere else.': '“不赖。”黑鹪说，声音已经换了个地方。',
      'b Black Wren lets her knife fall. "Enough. I have been hungry longer than you have been angry."': '黑鹪松手扔下刀。“够了。你们才气了这一会儿，我可饿了好些年。”'})
_b = open(M + 'models/behaviors.yml', encoding='utf-8').read()
open(M + 'models/behaviors.yml', 'w', encoding='utf-8').write(_b + ''.join(f'  the_exiles/{b}: assets/behaviors/{b}.lua\n' for b in ('gruk', 'ssarak', 'wren', 'kesh', 'orlo')))
_b = open(M + 'rulesets/maw/balance.yml', encoding='utf-8').read(); assert 'bosses:' not in _b   # MAW takes health from the level
open(M + 'rulesets/maw/balance.yml', 'w', encoding='utf-8').write(_b.rstrip('\n') + '\nbosses:\n' + ''.join('  %d: %g\n' % x for x in
    ((20503, 5), (20506, 4), (20509, 4), (20512, 4), (20515, 3.5), (20518, 3.5), (20521, 3.5), (20524, 3), (20527, 3))))
# ---- people
_np = yaml.safe_load(open(M + 'tables/npcs.yml', encoding='utf-8'))
for _r in _np:   # three tent folk had the names of people in the companies
    _w = {7112: ('Edith', '伊迪丝'), 7113: ('Godwin', '戈德温'), 7115: ('Rolf', '罗尔夫')}.get(_r['number'])
    if _w: _r['name'] = zh(*_w)
_np += [{'number': 7141, 'name': 'Black Wren', 'portrait': 196}, {'number': 7142, 'name': zh('Wren', '小鹪'), 'portrait': 196}]
dump('tables/npcs.yml', _np, "# The people of the camp and of the three companies. Aldous (7109), the Seer's apprentice, stands in the Seer's house (450).\n")
_tp = yaml.safe_load(open(M + 'tables/npc_topics.yml', encoding='utf-8')); _sl = yaml.safe_load(open(M + 'tables/npc_topic_slots.yml', encoding='utf-8'))
_it = yaml.safe_load(open(M + 'tables/items.yml', encoding='utf-8'))
_it.append({'number': 14139, 'picture': 'the_exiles_spoon', 'name': zh("The Clerk's Silver Spoon", '书记的银勺'), 'value': 0, 'equip_stat': 'Misc', 'skill_group': 'Misc', 'unidentified_name': "The Clerk's Silver Spoon", 'sprite': 77,
            'description': zh('Quest Item: A silver spoon. Somebody has polished it.', '任务物品：一把银勺子，被人擦得锃亮。'), 'content_flags': 'QuestItem'})
dump('tables/items.yml', _it); shutil.copy('art/items/the_exiles_spoon.png', M + 'assets/icons_x2/')
_lua = open(M + 'scripts/camp.lua', encoding='utf-8').read()
def _topic(npc, n, title, ztitle, stages):
    global _lua
    _tp.append({'number': n, 'title': zh(title, ztitle), 'text': 0}); _sl.append({'target': f'engine:npc/{npc}', 'topics': n})
    _lua += 'topic(%d, "%s", {\n' % (n, title) + ''.join(_stage(*s[:4], **(s[4] if len(s) > 4 else {})) for s in stages) + '})\n'
def _stage(req, forb, en, z, **k):
    g = dict(take=0, takeall=0, gold=0, xp=0, item=0, set=[], clear=[]); more = k.pop('more', ''); g.update(k); zh(en, z)
    return '    {req = %s, forb = %s, take = %d, takeall = %d, gold = %d, xp = %d, item = %d, set = %s, clear = %s,%s\n     text = %s,\n     wait = ""},\n' % (
        lnum(req), lnum(forb), g['take'], g['takeall'], g['gold'], g['xp'], g['item'], lnum(g['set']), lnum(g['clear']), more, ltr(en))
def _first(n, title, stages):   # new stages in front of a topic's own
    global _lua
    k = 'topic(%d, "%s", {\n' % (n, title); assert _lua.count(k) == 1, k
    _lua = _lua.replace(k, k + ''.join(_stage(*s[:4], **(s[4] if len(s) > 4 else {})) for s in stages))
# Wren, beaten: three answers. scripts/pass.lua opens the talk, her behaviour reads the answer.
_topic(7141, 61351, 'Who are you?', '你是谁？', [([150156], [], "I kept the deer for Lady Lamanda, west of here, where the trees listen. One winter a deer went missing. It was a small village and a large deer, so I know what became of it. After that I went missing too. The others came along one by one. I never asked them to. Somebody had to be the one who knew the way.",
    '我原先替拉曼达女士看鹿，在西边，那儿的树都长着耳朵。有一年冬天，鹿少了一头。村子小，鹿大，它去了哪儿，我心里有数。后来我也跟着不见了。这几个人是一个一个跟上来的，我从没叫过他们。总得有个认路的人吧。')])
_lua += '''-- What becomes of Black Wren. Letting her live is worth what killing her is; either way the key is the party's.
local function wren(number, title, set, text, alive)
    RegisterCanShowTopic(number, function() return on(150156) and not on(150157) and not on(150158) and not on(150159) end)
    RegisterGlobalEvent(number, title, function()
        evt.SetQuestBit(set)
        if alive then
            evt.ForPlayer(Players.All); AddValue(Experience, 150); evt.ForPlayer(Players.Current)
            evt.GiveItem(14110)
        end
        if set == 150158 then evt.MoveNPC(7142, 2112) end
        evt.SetMessage(text)
    end)
end
'''
for _n, _t, _z, _q, _e, _ze, _al in (
    (61352, 'There is work at the camp', '营地里有活干', 150158, "Work. With a roof? ...Do not say it like that, you will make me believe it. Here is the key we took from the pack train; I never found out what it was for. I will come in by the back of the camp, so that nobody has to decide whether to wave.",
     '干活？还有屋顶？……别用这种口气说，我会当真的。这把钥匙是从驮队那儿拿的，我一直没弄明白它是开什么的，你们拿去。我从营地后头进去，省得有人为难，不知道该不该跟我招手。', 'true'),
    (61353, 'Go, and rob nobody again', '走吧，别再抢人了', 150157, "Just like that? No rope, and no speech? Then take the key; it opens something, and I would only have opened it badly. You will not see me again. If there is ever a deer on your doorstep, do not ask whose it was.",
     '就这样？不捆我，也不训话？那钥匙你们拿去，它总能开点什么，留在我手里也开不出好事来。你们不会再见到我了。哪天家门口要是多了一头鹿，别问是谁家的。', 'true'),
    (61354, 'Pick up your knife', '把刀捡起来', 150159, "I thought so. Mind the left hand, then. Everyone forgets the left hand.", '我猜也是。那就留神左手吧，人人都忘了左手。', 'false')):
    _tp.append({'number': _n, 'title': zh(_t, _z), 'text': 0}); _sl.append({'target': 'engine:npc/7141', 'topics': _n})
    _lua += 'wren(%d, "%s", %d, %s, %s)\n' % (_n, _t, _q, ltr(zh(_e, _ze)), _al)
_topic(7142, 61355, 'A roof', '屋顶', [
    ([150010], [], "The huntsman took me up on the ridge and asked me where the deer go at noon. No man has ever asked me that who did not mean to hang me for the answer. I told him. We go out on Thursdays now.",
     '猎手带我上了山脊，问我中午鹿都往哪儿去。以前问我这话的人，等我一答，就要把我吊死。我告诉他了。现在我们每个礼拜四一起出去。'),
    ([], [], "It has a roof, and a cook who talks in her sleep. She counts spoons. I have told her I did not take them. This time it is even true.",
     '有屋顶，还有个说梦话的厨娘。她在梦里数勺子。我跟她说了，不是我拿的。这一回居然还是真话。')])
_topic(7142, 61359, 'The others on the ridge', '山脊上的其他人', [([], [], "Two of them went home. One asked your drillmaster for a spear. One is still up there, because I taught him never to come when he is called, and I taught him well.",
     '有两个回家去了。有一个找你们的教官要了杆长矛。还有一个留在上头没下来，因为我教过他，谁叫都别应，他学得很好。')])
_mark = len(_lua)
def _comp3(npc, home, base, house, *t):   # a companion who lives in a house: out of it while she follows
    global _lua
    for k, title in enumerate(('Come with us', 'Go back to the camp', 'What do you think?')):
        _tp.append({'number': base + k, 'title': title, 'text': 0}); _sl.append({'target': f'engine:npc/{npc}', 'topics': base + k})
    s = [ltr(zh(*x)) for x in t[:3]]
    _lua += 'companion(%d, %d, %d, %d, %d, %s, {\n' % (npc, home, base, base + 1, base + 2, ', '.join(s)) + ''.join('    {%d, %s},\n' % (q, ltr(zh(e, z))) for q, e, z in t[3]) + '}, %d)\n' % house
_o = 'local function companion(npc, home, ask, back, chat, join, full, bye, lines)\n'; assert _lua.count(_o) == 1
_lua = _lua.replace(_o, _o.replace('lines)', 'lines, house)'))
_o = 'if evt.AddFollower(npc) then evt.SetMessage(join) else'; assert _lua.count(_o) == 1; _lua = _lua.replace(_o, 'if evt.AddFollower(npc) then if house then evt.MoveNPC(npc, 0) end; evt.SetMessage(join) else')
_o = 'evt.RemoveFollower(npc); evt.SetMessage(bye)'; assert _lua.count(_o) == 1; _lua = _lua.replace(_o, 'evt.RemoveFollower(npc); if house then evt.MoveNPC(npc, house) end; evt.SetMessage(bye)')
_comp3(7142, 150158, 61356, 2112, ('Out there? With you, and nobody chasing us? ...I will get my knife. I want to see what that is like.', '到外头去？跟着你们，后面还没人追？……我去拿刀。我倒想看看，那是个什么滋味。'),
       ('Too many backs. I have only two eyes to watch them with.', '背影太多了，我只有两只眼睛，看不过来。'), ('Good. The cook will want somebody to blame for the spoons.', '也好，厨娘丢了勺子，总得有个人可怪。'),
       [(150113, 'That long house in the south downs. I walked round it once, at night. Nobody was talking, and I could hear all of them.', '南边丘陵上那座长屋，有天夜里我绕着它走过一圈。没有一个人说话，可是我听见了他们每一个人。'),
        (0, 'You are loud, all of you. It does not matter. I can be quiet enough for five.', '你们几个都挺吵。不要紧，我一个人能把五个人的安静都做了。')])
# ---- the winter grain, as each of the three got it
_first(61302, 'Ride with the Dragoons', [
    ([150103, 150128], [], "Thirty sacks. We ate standing up, as one should. Afterwards somebody said grace, and somebody else said \"Whoa\". Force of habit.", '三十袋。我们是站着吃的，规矩如此。吃完有人念了祷词，还有人喊了一声“吁”。习惯了。'),
    ([150103, 150129], [], "Ninety to the shepherds. It is correct. Children first, then horses, then riders. We have no children, and we have no horses. ...One of the lads asked me yesterday how far it is to the road. I told him I did not know.",
     '九十袋全给了牧羊人。应当的，先孩子，再马，最后才是骑手。我们没有孩子，也没有马。……昨天有个小伙子问我，从这儿到大路有多远。我说我不知道。')])
_first(61312, 'Join the Fold', [
    ([150113, 150128], [], "Thirty sacks from the camp, and not one red robe on the wagon. I counted them. It is good to have something to count.", '营地送来三十袋，车上一件红袍子也没有。我数过了。有东西可数，真好。'),
    ([150113, 150129], [], "Ninety sacks. The little ones have built a house out of them and will not come out for supper, which is the house. You did that. Whatever comes after, you did that first.",
     '九十袋。小家伙们拿粮袋搭了座房子，叫他们出来吃晚饭也不肯，可晚饭就是那座房子。这是你们做的。往后不管怎样，你们先做了这一件。')])
_first(61295, 'Join the Guild of Shadows', [
    ([150067, 150127], [150160], "Before you say anything: this is the clerk's spoon. No, we did not steal it. We stole it back. Three of ours had been passing it round since the spring, and it was starting to feel like responsibility. Take it to him, and do not say where you got it. He knows.",
     '先别开口。这是书记的勺子。不，不是我们偷的，是我们偷回来的。从春天起，它就在我们三个人手里转来转去，再转下去都快有责任感了。拿去还他，别说是哪儿来的。他知道。', {'item': 14139, 'set': [150160]}),
    ([150067, 150128], [], "Thirty sacks, by the front door, with a receipt. Do you know what it does to a guild, to be handed a thing? Two of them cried. One put his sack back, out of pride, and then came down at night and stole it.",
     '三十袋，走的正门，还有收条。你们知道白白递东西给我们这种人，是什么后果吗？有两个哭了。有一个要面子，把自己那袋还了回去，夜里又下来把它偷走了。'),
    ([150067, 150129], [], "None for us. No, no, quite right. We shall manage. We have always managed. Do tell the clerk to count his spoons.", '我们一袋也没有。不不，应该的。我们有办法，我们一向有办法。记得跟书记说一声，让他数数勺子。')])
_k = 'topic(61322, "'; assert _lua.count(_k) == 1; _t22 = _lua[_lua.index(_k) + len(_k):].split('"', 1)[0]
_first(61322, _t22, [([150160], [150161], "My spoon! ...It has been polished. Nobody polishes a spoon he means to keep. Eleven and one, twelve. Twelve! Do you know, I have not been able to close that page since the gate. I shall enter it under miracles, small.",
     '我的勺子！……还擦过了。真打算留着的东西，谁会去擦它。十一加一，十二。十二把！从石门那天起，这一页我就一直合不上账。就记在“奇迹（小）”那一栏吧。', {'take': 14139, 'xp': 800, 'set': [150161]})])
# ---- Kilburn, a year later
_first(61214, 'Guthbert', [
    ([150065, 150082], [], "I asked him. Not in so many words. I said, my lord, do you miss the king? He was quiet for as long as it takes to saddle a horse. Then he said: I miss having a cousin. I believe him. I find I can carry a banner for that.",
     '我问过他了，没直说。我说，领主，您想念国王吗？他沉默了好一会儿，够给一匹马备好鞍了。然后他说：我想念的是有个堂兄。我信他。为了这句话，我可以替他扛旗。'),
    ([150065, 150083], [], "I have watched him for a year. He shares his bread, he cannot lie to save his life, and every night he writes to the man he is supposed to have murdered. Either he is innocent, or he is very sorry. I have decided that I can serve both.",
     '我看了他一年。他肯跟人分面包，撒个谎能要他的命，还天天夜里给那个据说被他害死的人写信。他要么是清白的，要么是真心后悔。我想好了，这两种人，我都可以替他效命。')])
# ---- the Seer looks again: what became of it all, a page at a time
_pages = [
    ([], [], "The Seer often sees things that everyone else has forgotten. In the year Lord Ironfist first came to this land, a vanguard did him a great service, yet nobody can tell you their names. It is a strange thing, but you are dressed exactly like the people he saw. ...He has looked again since you came back, and I have written it all down. Ask me again, and I will read you the next page.",
     '先知常能看见别人都忘了的事。艾恩法斯特领主初到此地的那一年，有一支先锋替他立下大功，可是谁也说不出他们的名字。说来奇怪，你们的穿戴，跟他看见的那些人一模一样。……你们回来以后，他又看了一次，我全都记下来了。你们再问我一遍，我就给你们念下一页。'),
    ([150002, 150023], [], "The man with the bad leg lived to be seventy. Every winter he told his grandchildren who had bound it, and every winter the strangers in the story were a little taller. By the end you were giants, and one of you could fly.",
     '那个伤了腿的人活到了七十岁。每年冬天，他都给孙儿们讲，是谁替他包扎的，每讲一回，故事里的陌生人就高一点。讲到最后，你们全成了巨人，其中一个还会飞。'),
    ([150002, 150024], [], "The man you found in the ravine has a stone on the slope below the camp. His name is on no map of this kingdom, but somebody still clears the snow from it. My master does not know who. He says he looked away, out of politeness.",
     '你们在山沟里找到的那个人，坟就在营地下面的山坡上。王国的地图上没有他的名字，可是每逢下雪，总有人去把那块石头扫干净。我师父不知道是谁。他说他把眼睛转开了，这是礼貌。'),
    ([150082], [], "Lord Kilburn served his lord to the end, and never asked that question again. But he had something carved over the guardroom door: a wolf with one ear, listening.",
     '科尔本勋爵效忠到了最后，再也没有问过那个问题。不过他让人在卫兵室的门上刻了点东西：一只耳朵的狼，正在听。'),
    ([150083], [], "Lord Kilburn kept his eyes open, as he said he would. When they cleared out his desk they found one sheet of paper with four words on it: Ask me about Guthbert. Nobody ever had.",
     '科尔本勋爵说到做到，一直睁着眼睛。后来人们清理他的书桌，找到一张纸，上面只有一句话：“问我古斯伯特的事。”从来没有人问过。'),
    ([150158], [], "The woman from the ridge taught the first archers of this castle. Their sergeant still tells every recruit to mind the left hand. He believes it is an old proverb.",
     '山脊上的那个女人，教出了这座城堡的第一批弓箭手。直到今天，教官还对每个新兵说：留神左手。他以为那是句老话。'),
    ([150157], [], "Lady Lamanda's foresters looked for a certain deer thief for eleven years. My master saw her once more, an old woman on a hill in the west, counting a herd. She had not taken one of them. She only wanted to know that they were all there.",
     '拉曼达女士的林务官找一个偷鹿贼，找了十一年。我师父后来又看见过她一次：西边的山坡上，一个老太太在数鹿群。她一头也没拿，只是想知道它们都在。'),
    ([150159], [], "On the east ridge there is a cairn with a knife under it. The shepherds say the wind up there calls people by the wrong name. My master says it is only the wind. He did not say it very quickly.",
     '东边山脊上有一堆石头，底下压着一把刀。牧羊人说，那儿的风会叫错人的名字。我师父说那只是风。不过这话，他隔了一会儿才说。'),
    ([150131], [], "The chimes you brought to the camp hang in the chapel tower now. They have been recast twice. On some nights they still ring by themselves, very softly, and the sexton goes up, counts something, and comes down again.",
     '你们带回营地的那串铃，如今挂在礼拜堂的钟楼上，重铸过两回了。有些夜里，它们还是会自己响，声音很轻。守钟人就上去，数一数什么，再下来。'),
    ([150120], [], "You broke the chimes, and for a while the hill was quiet. They built a temple there all the same, and had to make its music with their own throats. It is not good music.",
     '你们砸了那串铃，那座山是清静了一阵子。可他们还是在那儿盖起了神殿，没有铃，只好拿自己的嗓子当乐器。很难听。'),
    ([150043, 150044, 150045, 150046], [], "Of the four things you built, the watchtower fell down, the barracks burned, and the shrine was moved twice. The tavern still stands. Whatever else happened in this land, nobody ever let anything happen to the tavern.",
     '你们建的四样东西，瞭望塔塌了，营房烧了，神龛搬了两回家。酒馆还在。这片土地上什么事都出过，唯独没人肯让酒馆出事。'),
    ([150137], [], "And the crown. My master laughed until he had to sit down. He says to keep it on a shelf, where the light falls on it, and to tell anyone who asks that you found it on the last day of the last month. They will know what you mean.",
     '还有那顶皇冠。我师父笑得不得不坐下来。他说，把它摆在架子上，摆在亮堂的地方；有人问起，就说是最后一个月的最后一天挖到的。懂的人自然懂。'),
    ([], [], "That is the last page. The rest, my master says, is yours to do, and it is time you were about it. There is a king missing, and there are devils in the west. Fifty years ago it was only spiders.",
     '这是最后一页了。我师父说，剩下的该你们自己去写，也该动身了。如今国王下落不明，西边还闹着魔鬼。想想五十年前，不过是几只蜘蛛。')]
_a = _lua.index('topic(61204, "The vanguard", {\n'); _b2 = _lua.index('})\n', _a) + 3; _old = _lua[_a:_b2]
_lua = _lua[:_a] + _lua[_b2:]
_lua += '''-- The vanguard: after the last order Aldous reads what became of everybody, one page each time he is asked.
local pages = {
''' + ''.join('    {req = %s, forb = {}, text = %s},\n' % (lnum(r), ltr(zh(e, z))) for r, _, e, z in _pages) + '''}
RegisterCanShowTopic(61204, function() return on(150010) end)
RegisterGlobalEvent(61204, "The vanguard", function()
    if not on(150065) then evt.SetMessage(%s) return end
    local list = {}
    for _, p in ipairs(pages) do if pass(p) then list[#list + 1] = p.text end end
    local n = mod.get("vanguard_page", 0) %% #list + 1
    mod.set("vanguard_page", n)
    evt.SetMessage(list[n])
end)
''' % re.search(r'text = (tr\(".*?"\)),\n', _old).group(1)
open(M + 'scripts/camp.lua', 'w', encoding='utf-8').write(_lua)
dump('tables/npc_topics.yml', _tp); dump('tables/npc_topic_slots.yml', _sl, "# Each NPC's topics, at most six. Topics 1515-1565 are the game's Expert teachers.\n")
_cnt = {}
for _r in _sl: _cnt[_r['target']] = _cnt.get(_r['target'], 0) + 1
assert max(_cnt.values()) <= 6, _cnt
# ---- the errands that paid no experience
_h = yaml.safe_load(open(M + 'tables/hand_ins.yml', encoding='utf-8'))
for _r in _h:
    _x = {61223: 450, 61290: 250, 61291: 250, 61292: 250, 61293: 250}.get(_r['topic'])
    if _x: assert not _r['reward_experience']; _r['reward_experience'] = _x
dump('tables/hand_ins.yml', _h, '# Every step that ends a journal quest: the game shows its quest marker (grey ?, gold when ready).\n')
subprocess.run([sys.executable, 'tools/gen329.py', M, '--draft'], check=True)
for _e, _z in json.load(open('/tmp/gen329_zh.json', encoding='utf-8')).items(): zh(_e, _z)
# ---- player feedback on 0.7.0
# Where worn things sit on each body: the game keeps that by item number, so ours take the rows of the item they look like.
_base = [r for r in csv.reader(open(_A + 'items.txt', encoding='latin1'), delimiter='\t') if len(r) > 10 and r[0].isdigit()]
_twin = {}
for _r in _it:
    if _r.get('equip_stat') in ('Cloak', 'Belt', 'Boots', 'Helm', 'Gauntlets', 'Armor'):
        _twin[_r['number']] = next((int(b[0]) for b in _base if b[1].lower() == _r['picture'].lower()), None); assert _twin[_r['number']], _r
_cp = {r[1]: r for r in csv.reader(open(_A + 'complex_item_pictures.txt', encoding='latin1'), delimiter='\t') if len(r) > 2 and r[1].isdigit()}
_rows = []
for _n, _b0 in _twin.items():
    _c0 = _cp.get(str(_b0))
    if not _c0: print('no worn place for', _n, 'like', _b0); continue
    _v0 = [int(float(x)) if x.strip() else 0 for x in (_c0[4:16] + [''] * 12)[:12]] ; _d0 = {'item': _n}
    for _k in range(6): _d0['x_%d' % _k] = _v0[2 * _k]; _d0['y_%d' % _k] = _v0[2 * _k + 1]
    _rows.append(_d0)
dump('tables/complex_item_pictures.yml', _rows)
_of = [r for r in csv.reader(open(_A + 'complex_item_picture_offsets.txt', encoding='latin1'), delimiter='\t') if len(r) > 3 and r[0].isdigit()]
# Prices as New Sorpigal's: without a multiplier everything cost one gold.
_hs = yaml.safe_load(open(M + 'tables/houses.yml', encoding='utf-8'))
for _r in _hs:
    if _r['number'] in (2104, 2105, 2106): _r['price_multiplier'], _r['skill_price_multiplier'] = {2104: (10, 2), 2105: (10, 1), 2106: (2, 1)}[_r['number']]
    if _r.get('enter_text'): _r['enter_text'] = 'Enter'   # shown from the game's own catalogue, which has this word
dump('tables/houses.yml', _hs)
# Kilburn stands before the tent; he is not in it as well.
_np = yaml.safe_load(open(M + 'tables/npcs.yml', encoding='utf-8'))
for _r in _np:
    if _r['number'] == 7102: _r.pop('house', None)
dump('tables/npcs.yml', _np, "# The people of the camp and of the three companies. Aldous (7109), the Seer's apprentice, stands in the Seer's house (450).\n")
_h = yaml.safe_load(open(M + 'tables/hand_ins.yml', encoding='utf-8'))
next(r for r in _h if r['topic'] == 61263)['not_ready_text'] = zh('Not all three yet. One was seen north of the tarn, one on its south-west shore. The wounded one went into the ravine to the south-east. Bring me a token from each.',
    '三个人还没找齐。有人在山湖北岸见过一个，西南岸见过一个，受伤的那个进了东南边的山沟。每人的信物都要带回来。')
dump('tables/hand_ins.yml', _h, '# Every step that ends a journal quest: the game shows its quest marker (grey ?, gold when ready).\n')
print('hand-ins that say nothing when not ready:', [r['topic'] for r in _h if (r.get('consume_item') or len(r['requires_qbits']) > 1) and not r.get('not_ready_text')])
_q = yaml.safe_load(open(M + 'tables/quests.yml', encoding='utf-8'))
for _r in _q:
    if _r['number'] == 150051: _r['text'] = zh("Lord Ironfist told you to speak to Lord Kilburn, his captain. He keeps the watch in front of the Lord's Tent.", '艾恩法斯特领主让你们去找他的副手科尔本勋爵，勋爵就守在主帐外面。')
dump('tables/quests.yml', _q)
# A set's name is its id, looked up only in the game's own catalogue: so ids whose words that catalogue has.
_ids = {'dragoon': 'dragoons', 'shadow': 'shadow_guild', 'fold': 'missing_sheep'}
for _f in ('tables/items.yml', 'tables/item_sets.yml'):
    _y = yaml.safe_load(open(M + _f, encoding='utf-8'))
    for _r in _y:
        if _r.get('set_id') in _ids: _r['set_id'] = _ids[_r['set_id']]
    dump(_f, _y)
_c1 = open(M + 'scripts/company.lua', encoding='utf-8').read()
for _a, _b in _ids.items(): assert _c1.count('    %s = tr(' % _a) == 1; _c1 = _c1.replace('    %s = tr(' % _a, '    %s = tr(' % _b)
open(M + 'scripts/company.lua', 'w', encoding='utf-8').write(_c1)
# ---- mod.yml
_m = open(M + 'mod.yml', encoding='utf-8').read()
_rep('version: "0.8.0"', 'version: "0.9.0"')
_rep('  monsters: {begin: 20503, end: 20514}\n', '  monsters: {begin: 20503, end: 20529}\n')
_rep('  - {table: item_sets, append: tables/item_sets.yml}\n', '  - {table: item_sets, append: tables/item_sets.yml}\n  - {table: complex_item_pictures, append: tables/complex_item_pictures.yml}\n')
_rep('followers: 1, map_timers: 1}', 'followers: 1, map_timers: 1, npc_dialogue: 1}')
_m = re.sub(r'description: >-\n(?:  .*\n)+', '''description: >-
  A story mod for the Might and Magic VI world. The Seer near Castle Ironfist sends the party back to the first year
  after Lord Ironfist came to Enroth. As his vanguard they help the exiles settle in the valley, join three companies
  and see what became of them. Based on the letters in the Heroes of Might and Magic manual. Not for the registry.
''', _m, count=1)
open(M + 'mod.yml', 'w', encoding='utf-8').write(_m)
json.dump(ZH, open('/tmp/exiles_zh.json', 'w', encoding='utf-8'), ensure_ascii=False)
exec(open('port332.py', encoding='utf-8').read())   # 0.9.1
