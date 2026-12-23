# 1.1.0, chapter 2: how its monsters fight together (exec'd by port400.py). Who has which part: studio/*/host.py and the
# two dungeons' gen.py; the numbers of the actors go into the map scripts by tools/gen400.py.
_st = yaml.safe_load(open(M + 'tables/monster_stats.yml', encoding='utf-8')); _de = yaml.safe_load(open(M + 'tables/monster_descriptors.yml', encoding='utf-8')); _ac = yaml.safe_load(open(M + 'models/actors.yml', encoding='utf-8'))['actors']
_loot = lambda n: {'treasure': n}
_kinds(((20545, 630, 'The Foreman', '夜班工头', 220, 1.18, dict(level=15, attack1_damage='3D4+8', experience=1100, **_loot('10D60+L4'))),
        (20548, 636, 'Old Aunt Eight', '八脚婆婆', 180, 1.7, dict(level=15, attack1_damage='3D4+6', experience=1100, **_loot('10D60+L4'))),
        (20551, 542, 'Number Nine', '九号', 240, 1.2, dict(level=17, experience=1400, **_loot('10D80+L4'))),
        (20554, 558, 'Mother Screech', '尖嗓妈妈', 210, 1.25, dict(level=16, experience=1200, **_loot('10D60+L4'))),
        (20557, 540, 'Vance the Tollman', '收费员万斯', 230, 1.08, dict(level=17, experience=1300, **_loot('10D90+L4'))),
        (20563, 549, 'The Choirmaster', '领唱修士', 220, 1.12, dict(level=17, experience=1400, **_loot('10D60+L4'))),
        (20566, 550, 'Goblin with a Barrel', '抱桶地精', 20, 1.0, dict(level=6, experience=130)),
        (20569, 592, 'Ogre at a Run', '冲锋食人魔', 84, 1.05, dict(level=16, experience=450)),
        (20572, 639, 'Quiet Meg', '轻手梅格', 200, 1.05, dict(level=16, experience=1300, **_loot('10D90+L4')))))
dump('tables/monster_stats.yml', _st); dump('tables/monster_descriptors.yml', _de); dump('models/actors.yml', {'actors': _ac})
open(M + 'models/modifiers.yml', 'w', encoding='utf-8').write('''# Two goblins' ideas of a weapon: step away from the one that hisses, step aside from the one that stamps.
schema: openyamm.monsterModifiers.v1
monsters:
  20566: [{detonate: {windup_seconds: 2.6, radius: 620, trigger_distance: 380, damage: 24, damage_type: fire, cooldown_seconds: 25, hits_monsters: true, sound: the_exiles_fx_fuse}}]
  20569: [{charge: {trigger_min_distance: 420, trigger_max_distance: 1400, windup_seconds: 0.9, damage: 26, knockback: 300, cooldown_seconds: 9, stumble_seconds: 1.8}}]
''')
_COMMON = '''local function tell(self, s, k) if s.camp then self:runEvent(5400 + s.camp * 10 + k) end end
local function rise(self, s) if not s.up then s.up = true @LEASH0@ tell(self, s, 5) end end
'''
_TRIG = '''    onTrigger = function(self, s, m)
        local camp = m:match("^camp (%d+)")
        if camp then s.camp = tonumber(camp)
        elseif m:sub(1, 5) == "alarm" then
            s.up = true @LEASH0@
            local x, y, z = m:match("^alarm (-?%d+) (-?%d+) (-?%d+)")
            if x then self:moveTo(tonumber(x), tonumber(y), tonumber(z)) end
        elseif m == "song" then @SONG@
        elseif m == "hush" then @HUSH@
        elseif m == "rally" then self:setSpeed(1.25) self:startTimer("rally", 10)
        elseif m == "rout" then @ROUT@
        elseif m == "grief" then self:setSpeed(1.3) self:setNoFlee(true) self:startTimer("rally", 8)
        end
    end,
'''
_SONG = 'self:setInvulnerable(true) self:addWard{id = "song", radius = 90, seconds = 4, visual = {color = {190, 215, 255}}} self:startTimer("song", 4)'
_HUSH = 'self:setInvulnerable(false) self:removeWard("song")'
_ROUT = 'if self:hpFraction() < 0.95 or self:random() < 0.5 then self:setAiType("wimp") self:startTimer("rout", 7) end'
def _role(name, note, start='', think='', dam='', below='', timers='', dead='', leash=1900, song=True, rout=True, says={}):
    """a behaviour: what all of a camp do, and this one's own part"""
    l0 = 'self:setLeash(0)' if leash else ''; c = (_COMMON + '''return Behavior.define{
    onStart = function(self, s) %(b)s end,
    onLoad = function(self, s) %(b)s end,
''' % dict(b=('if not s.up then self:setLeash(%d) end ' % leash if leash else '') + 'self:setInvulnerable(false) ' + start) + _TRIG).replace('@LEASH0@', l0).replace('@SONG@', _SONG if song else 's.heard = true').replace('@HUSH@', _HUSH if song else 's.heard = false').replace('@ROUT@', _ROUT if rout else 's.alone = true')
    c += '    onDamaged = function(self, s, amount) rise(self, s) %s end,\n' % dam
    if think: c += '    onThink = function(self, s) %s end,\n' % think
    if below: c += '    onHealthBelow = {\n%s    },\n' % below
    c += '''    onTimer = {
        song = function(self, s) self:setInvulnerable(false) end,
        rally = function(self, s) self:setSpeed(1) self:setNoFlee(false) end,
        rout = function(self, s) self:setAiType() end,
%s    },
''' % timers
    if dead: c += '    onDeath = function(self, s) %s end,\n' % dead
    _beh(name, '-- %s (written by host_talk.py)\n' % note + c + '}\n', says); _BN.append(name)
_BN = []
_role('soldier', 'One of a band: he keeps his ground until the alarm')
_role('loose', 'Belongs to nobody, waits for nothing', leash=0, rout=False)
_role('shield', 'He holds the front; his back is another matter', 'self:setArmoredFront(60, 0.5)')
_role('archer', 'He keeps his distance', 'self:setRangedBand(650, 1500)')
_role('caster', 'He keeps his distance, a little less well', 'self:setRangedBand(500, 1300)')
_role('lookout', 'He sees the party, reaches for the bell, and has four seconds to live or to ring',
      think='if not s.rang and not s.reach and self:isHostile() and self:distanceToParty() < 1900 then s.reach = true self:say($A$) self:startTimer("ring", 4.5) end',
      timers='        ring = function(self, s) s.rang = true self:say($B$) tell(self, s, 0) end,\n', rout=False,
      says={'A The lookout has seen you. He is reaching for the bell!': '哨兵看见你们了，正伸手去敲铃！', 'B The bell rings. The whole camp is awake, and it has friends.': '铃响了。整个营地都醒了，还叫来了帮手。'})
_CH = 'if self:isHostile() and self:distanceToParty() < 1900 and not self:hasTimer("rest") then if not s.told then s.told = true self:say($A$) end self:effect("openyamm:fx/arcane_pulse") tell(self, s, 1) self:startTimer("rest", 11) end'
_CS = {'A Somebody at the back has begun to sing, and the ones in front have stopped minding your swords. Silence the singer.': '后头有个家伙唱了起来，前头那几个就不怕刀剑了。先让唱歌的闭嘴。'}
_role('chanter', 'While he sings, nothing hurts his friends for a while; nothing protects him', 'self:setRangedBand(600, 1500)', think=_CH, timers='        rest = function(self, s) end,\n', dead='tell(self, s, 2)', song=False, rout=False, says=_CS)
_role('captain', 'He gives the orders; without him nobody remembers them', below='        [0.55] = function(self, s) self:say($A$) tell(self, s, 3) end,\n', dead='self:say($B$) tell(self, s, 4)', rout=False,
      says={'A The leader roars an order. The rest close up and come on faster.': '领头的吼了一声，其余的靠拢过来，脚步更快了。', 'B The leader is down. Nobody else remembers the plan.': '领头的倒了。别人谁也不记得原来的计划。'})
_role('pack', 'Kill one, and the others take it personally', leash=0, dead='tell(self, s, 4 + 2)')
_role('packlead', 'The pack is brave while she stands', leash=0, dead='tell(self, s, 4)', rout=False)
_role('ooze', 'Cut in two, it is two', leash=0, rout=False, below='        [0.5] = function(self, s) self:summon(589, 2, 180) self:say($A$) end,\n', says={'A You have cut it in two. That was the wrong number.': '你们把它劈成了两半。这下可好，变多了。'})
for _n, _to, _e, _z in (('wererat', 40, "'Lovely evening,' says the traveller, and drops on all fours.", '“今晚天气真好。”那位旅人说着，趴到了地上。'), ('wolfman', 643, 'The traveller looks up at the sky. His coat does not fit him any more.', '旅人抬头看了看天。他那件外套穿不下了。')):
    _role(_n, 'Not what he seems: at two thirds of his health he is somebody else', rout=False, leash=1500, below='        [0.67] = function(self, s) self:say($A$) if self:summon(%d, 1, 60) then self:leave() end end,\n' % _to, says={'A ' + _e: _z})
# ---- seven leaders
def _bl(f, body): return '        [%s] = function(self, s) %s end,\n' % (f, body)
_role('foreman', 'The Foreman (the gold mine): the night shift never clocked off', below=_bl('0.66', 'self:say($A$) self:summon(628, 3, 340)') + _bl('0.33', 'self:say($B$) self:setNoFlee(true) self:setSpeed(1.25) tell(self, s, 3)'), dead='self:say($C$) tell(self, s, 4)', rout=False,
      says={'A The Foreman blows a whistle that has no breath in it. The next shift gets up.': '工头吹响了哨子，可他早就没气可吹了。下一班的人爬了起来。', 'B "Overtime!" says the Foreman.': '“加班！”工头说。', 'C The whistle rolls away. Somewhere below, for the first time in years, the picks stop.': '哨子滚到了一边。多少年来头一回，底下的镐头声停了。'})
_role('aunt', 'Old Aunt Eight (the gully)', below=_bl('0.7', 'self:say($A$) self:summon(634, 4, 320)') + _bl('0.35', 'self:say($B$) self:summon(635, 2, 320) self:setNoFlee(true) self:setSpeed(1.3)'), dead='self:say($C$)', rout=False,
      says={'A Old Aunt Eight calls the children to dinner.': '八脚婆婆喊孩子们吃饭了。', 'B Old Aunt Eight has eight legs and has decided to use all of them.': '八脚婆婆有八条腿，她决定这回全用上。', 'C Old Aunt Eight folds up. There will be a great many cousins at the funeral.': '八脚婆婆缩成了一团。来送葬的子孙想必少不了。'})
_role('nine', 'Number Nine (the glacier): there are eight plinths on the avenue. There were nine', song=False, rout=False, below=''.join(_bl(f, 'self:say($%s$) self:setInvulnerable(true) self:addWard{id = "stone", radius = 110, seconds = 5, visual = {color = {170, 170, 180}}} self:startTimer("stone", 5)%s' % (k, x)) for f, k, x in (('0.75', 'A', ''), ('0.5', 'B', ' self:summon(541, 1, 300)'), ('0.25', 'A', ' self:setNoFlee(true)'))),
      timers='        stone = function(self, s) self:setInvulnerable(false) self:setSpeed(1.2) end,\n', dead='self:say($C$)',
      says={'A Number Nine holds quite still, and pretends to be a statue. It is very good at it.': '九号一动不动，假装自己是座雕像。它装得可真像。', 'B Number Nine whistles for a colleague.': '九号打了个呼哨，叫来一位同事。', 'C On the avenue of the black tower eight statues look at the gap in their row, and move up.': '黑塔大道上，八座雕像看了看队伍里的空当，往前挪了挪，补上了。'})
_role('screech', 'Mother Screech (the nest on the rim)', leash=0, below=_bl('0.6', 'self:say($A$) tell(self, s, 3)') + _bl('0.3', 'self:say($B$) self:blink() self:summon(556, 2, 300) self:setNoFlee(true)'), dead='tell(self, s, 4)', rout=False,
      says={'A Mother Screech screams. Down in the gorge a goblin drops his lunch.': '尖嗓妈妈一声尖叫。底下峡谷里有个地精吓得午饭都掉了。', 'B "GIRLS!" screams Mother Screech.': '“姑娘们！”尖嗓妈妈尖叫道。'})
_role('toll', 'Vance the Tollman (the south rim)', below=_bl('0.7', 'self:say($A$) self:blink()') + _bl('0.4', 'self:say($B$) self:setArmoredFront(70, 0.3) self:setNoFlee(true) tell(self, s, 3)'), dead='self:say($C$) tell(self, s, 4)', rout=False,
      says={'A "There is a charge for that," says Vance, from behind you.': '“这一下，另收费。”万斯的声音从你们背后传来。', 'B "And a charge for THAT," says Vance, and gets behind his toll board.': '“这一下也收费！”万斯说着，躲到了收费牌后头。', 'C "Keep the change," says Vance the Tollman.': '“不用找了。”收费员万斯说。'})
_role('choir', 'The Choirmaster (the chapter house)', 'self:setRangedBand(450, 1200)', think=_CH, below=_bl('0.5', 'self:say($B$) self:summon(547, 2, 260)'), timers='        rest = function(self, s) end,\n', dead='self:say($C$) tell(self, s, 2) tell(self, s, 4)', song=False, rout=False,
      says={**_CS, 'B The Choirmaster taps on the stand. The second voices come in.': '领唱修士敲了敲谱架，第二声部跟着唱了起来。', 'C The last note stays under the vault for a while, and then that is allowed to go, too.': '最后一个音在穹顶底下停了一会儿，然后也散了。'})
_role('meg', 'Quiet Meg (the old nest): eleven years, one coin at a time', below=_bl('0.75', 'self:say($A$) self:blink()') + _bl('0.45', 'self:say($B$) self:blink() self:summon(637, 2, 260)') + _bl('0.2', 'self:blink() self:setNoFlee(true) self:setSpeed(1.3)'), dead='self:say($C$) tell(self, s, 4)', rout=False,
      says={'A "Shh," says Quiet Meg, from another corner. "You will wake her."': '“嘘。”轻手梅格换了个角落说，“别把她吵醒了。”', 'B Quiet Meg whistles, very quietly. Two shadows let go of the wall.': '轻手梅格吹了声口哨，轻得几乎听不见。墙上有两个影子动了。', 'C A single gold coin rolls out of her sleeve, and rings.': '她袖子里滚出一枚金币，叮的一声。'})
_b = open(M + 'models/behaviors.yml', encoding='utf-8').read(); open(M + 'models/behaviors.yml', 'w', encoding='utf-8').write(_b + ''.join(f'  the_exiles/{b}: assets/behaviors/{b}.lua\n' for b in _BN))
# ---- the camps in the maps' scripts
_HOSTS = {'pass': None, 'hideout': None, 'stable': None, 'fold': None, 'gate': 'gate', 'rose': 'rose', 'white': 'white', 'red': 'red', 'cloister': 'cloister', 'hoard': 'hoard'}
for _s, _d in _HOSTS.items():
    _h = json.load(open(f'studio/{_d}/host.json')) if _d else {'ambush': []}; _z = json.load(open(f'studio/{_d}/zh.json', encoding='utf-8')) if _d else {};   # chapter 1: the parts by kind (tools/gen400.py)
    _amb = ''.join('{%d, %d, %d, %d, %s}, ' % (*a[:4], _tr(a[4], _z[a[4]])) for a in _h['ambush'])
    _blk = '''-- ---- who fights with whom (host_talk.py): {actor, part, camp}; one camp hears one alarm. Then: who waits under something.
local HOST = {} -- host
local waits = {%s}
local sung = {}
local word = {"alarm", "song", "hush", "rally", "rout", "alarm", "grief"}
for camp = 1, 20 do
    for k = 0, 6 do
        RegisterEvent(5400 + camp * 10 + k, nil, function()
            local m = word[k + 1]
            if k == 0 then
                for _, h in ipairs(HOST) do
                    if h[3] == camp and h[2] == "lookout" then
                        local x, y, z = evt.GetMapActorPosition(h[1])
                        if x then
                            m = string.format("alarm %%d %%d %%d", math.floor(x), math.floor(y), math.floor(z)); evt.PlaySound(43048)
                            evt.SummonMonstersById{monster = h[4], x = x, y = y, z = z, count = 2, radius = 380, hostile = true, loot = false}
                        end
                    end
                end
            end
            if k == 1 and not sung[camp] then sung[camp] = true; evt.PlaySound(43049) end
            for _, h in ipairs(HOST) do if h[3] == camp then evt.TriggerActor(h[1], m) end end
        end)
    end
end
RegisterMapOnLoadEvent(5398, nil, function()
    for _, h in ipairs(HOST) do evt.SetActorBehavior(h[1], "the_exiles/" .. h[2]) end
    for _, a in ipairs(waits) do evt.SetMonGroupBit(a[1], MonsterBits.Invisible, mod.get("wait_%s" .. a[1], 0) == 1 and 0 or 1) end
end)
RegisterMapTimerEvent(5396, 30, function() if mod.get("fell", 0) == 0 then mod.set("fell", %d) end end)
local told = 0   -- everybody hears which camp is his, forty a second (a handler may send sixty-four messages)
RegisterMapTimerEvent(5397, 30, function()
    if told >= #HOST then return end
    for k = told + 1, math.min(told + 40, #HOST) do evt.TriggerActor(HOST[k][1], "camp " .. HOST[k][3]) end
    told = told + 40
end)
if #waits > 0 then
    RegisterMapTimerEvent(5399, 15, function()
        local x, y = evt.GetPartyPosition()
        for _, a in ipairs(waits) do
            if mod.get("wait_%s" .. a[1], 0) == 0 and (x - a[2]) * (x - a[2]) + (y - a[3]) * (y - a[3]) < a[4] * a[4] then
                mod.set("wait_%s" .. a[1], 1); evt.PlaySound(43051); evt.SetMonGroupBit(a[1], MonsterBits.Invisible, 0); evt.StatusText(a[5], 7)
            end
        end
    end)
end
''' % (_amb, _s, 2 if _d else 1, _s, _s)
    open(M + f'scripts/{_s}.lua', 'a', encoding='utf-8').write(_blk) if _d else open(f'/tmp/host_{_s}.lua', 'w', encoding='utf-8').write(_blk)   # chapter 1's scripts are written by gen329.py after this
# ---- the thread nobody mentions: seven small things in chapter 2 that do not fit. Nobody asks for them, no journal line; whoever
# has seen all seven has QBit 150260, and chapter 3 remembers it. (Who is lying, and about what: studio/ch3_design.md)
_TH = (("A folded letter, addressed to you, in your own handwriting.\n\n'Do not wait on the pier. Count the people on the ship, and count them again at night. And when he tells you why he left home, ask him who paid.'\n\nThe ink is still wet. The date at the top is ten years from now.", '一封折好的信，是写给你们的，用的是你们自己的笔迹。\n\n“别在码头上等。船上有几个人，数一遍，到了夜里再数一遍。等他说起自己为什么离开家乡，就问他，是谁付的钱。”\n\n墨还没干。上头写的日期，是十年以后。'),
       ("My lord's letters to King Ragnar wait here for the courier, each with its seal. On the oldest the wax has been lifted and put back, with great patience, by somebody whose hands shake.\n\nYou can read one line through the paper: '...and if anybody says that I sent the man, cousin, they are lying.'\n\nNobody has asked him about a man.", '领主写给拉格纳王的信都放在这儿等信使，一封封盖着火漆。最早的那封，火漆给人揭开过，又重新粘了回去，粘得很有耐心，只是那人的手在发抖。\n\n隔着信纸能认出一行字：“……要是有人说那人是我派去的，堂兄，那是他们撒谎。”\n\n可从来没有谁问过他什么人。'),
       ("The mirror is late, or early. It shows a harbour you do not know: stairs hung on a cliff, an inn with its door open and nobody inside, a ship tied up with too much rope. One of you is standing on the pier. He looks older. He sees you, and shakes his head, slowly, twice.\n\nThen it is only a mirror.", '这面镜子不是慢了，就是快了。里面是一座你们没见过的港口：石阶挂在悬崖上，酒馆的门敞着，一个人也没有，有条船拴在岸边，绳子绕得也太多了。码头上站着一个人，是你们当中的一个，看着老了不少。他瞧见了你们，慢慢地摇了两下头。\n\n然后它又只是一面镜子了。'),
       ("Eleven names in the captain's square hand, each with a mark for the bread ration. Under them, squeezed in at the bottom, is a twelfth, and it is only a letter: G.\n\nYou ask Captain Hark. He counts on his fingers. 'I never had a twelfth,' he says. He looks at the bread marks for some time. 'He has been eating, though.'", '名单上有十一个名字，是船长方方正正的字，每个名字后面都画着领面包的记号。最底下还挤进去了第十二个，只写了一个字母：G。\n\n你们去问哈克船长。他扳着手指头数了数。“我从来就没有第十二个船员。”他说。他盯着那些面包记号看了好一会儿。“可他一直在吃。”'),
       ("Vance wrote everything down. 'Baker, two silver. Knight, one horse, imaginary, charged for it.' Near the end the hand is less steady:\n\n'A man asked me which road the lord's letters take. Polite. He has no nails on either hand. He said a king had them. I charged him nothing. I do not know why I charged him nothing.'", '万斯什么都记账。“面包师，两银币。骑士，马一匹，想象出来的，照收。”快到末尾的时候，字迹没那么稳了：\n\n“有个人问我，领主的信走哪条路。挺客气。他两只手上一片指甲都没有，说是叫一位国王拿走了。我没收他的钱。我也不知道为什么没收他的钱。”'),
       ("Three hundred years of guests, in chalk. The last line is fresh, and it is not a monk's hand: 'One traveller. Sleeps badly. Says the same thing every night: He told me it would be quick. He told me nobody would ever know it was him.'\n\nUnder it, in the same chalk: 'He left before light. He asked the way to the sea.'", '三百年的住客，都用粉笔记在上头。最后一行是新写的，不是修士的字：“旅客一名。睡不安稳，夜夜说同一句梦话：他跟我说很快就完事，他跟我说谁也不会知道是他。”\n\n底下还有一行，同一支粉笔写的：“天没亮就走了。他打听去海边怎么走。”'),
       ("Three centuries of wages lie in the next cave, and this one coin has been put here, apart. King Ragnar's head is on it, but older, and thinner, and somebody has scratched out the eyes. The year on the rim is one that has not come yet.\n\nThere is a note under it, in a claw the size of a door: NOT OURS. WHO PAID THIS?", '三百年的工钱都堆在隔壁洞里，偏偏这一枚单独搁在这儿。上头是拉格纳王的头像，可是老了些，也瘦了些，眼睛给人刮掉了。边上刻的年份还没到呢。\n\n底下压着张条子，那字是用门板那么大的爪子写的：不是我们的。这是谁付的？'))
_thr = """-- ---- the thread nobody mentions
local tale = {%s}
function thread(k)
    evt.SimpleMessage(tale[k])
    if mod.get("thread" .. k, 0) == 1 then return end
    mod.set("thread" .. k, 1); evt.ForPlayer(Players.All); AddValue(Experience, 300); evt.ForPlayer(Players.Current)
    local n = 0; for i = 1, 7 do n = n + mod.get("thread" .. i, 0) end
    if n == 7 then evt.SetQuestBit(150260); evt.StatusText(%s, 9) end
end
"""
_THM = {'gate': (1, 2), 'rose': (3,), 'white': (4,), 'red': (5,), 'cloister': (6,), 'hoard': (7,)}
_thd = _tr('Seven things that do not fit. You look at each other, and nobody says it aloud.', '七件对不上的事。你们互相看了看，谁也没把话说出口。')
for _s, _ks in _THM.items(): open(M + f'scripts/{_s}.lua', 'a', encoding='utf-8').write(_thr % (', '.join('[%d] = %s' % (k, _tr(*_TH[k - 1])) for k in _ks), _thd))
# ---- a defeat wakes the party on Enroth's own death map (New Sorpigal's gate; the game has no way to name another, asked
# for 2026-12-23). Whoever fell in our time is carried on from there, back to a bed of ours, before he has looked round.
open(M + 'scripts/camp.lua', 'a', encoding='utf-8').write("""
-- ---- beaten in our time, woken in our time (host_talk.py)
mod.on("map_enter", {}, function() mod.set("fell_before", mod.get("fell", 0)); mod.set("fell", 0) end)   -- our maps' own timers set it (5396)
""")
open(M + 'scripts/wake.lua', 'w', encoding='utf-8').write("""-- New Sorpigal, where Enroth wakes the beaten: whoever fell in our time is carried back to a bed there (host_talk.py).
RegisterMapTimerEvent(59501, 30, function()
    local fell = mod.get("fell_before", 0)
    if fell == 0 then return end
    mod.set("fell_before", 0)
    local x, y = evt.GetPartyPosition()
    if math.abs(x + 9728) > 160 or math.abs(y + 11319) > 160 then return end
    if fell == 2 and evt.HasQuestBit(150172) then evt.StatusText(%s, 9) evt.MoveToMap(-1024, 2150, 620, 512, 0, 0, 0, 0, "gateway.odm")
    else evt.StatusText(%s, 9) evt.MoveToMap(-3550, 2450, 1000, 512, 0, 0, 0, 0, "pillarpass.odm") end
end)
""" % (_tr('You wake on a bench in Gateway. Somebody has put a coat over you, and gone through its pockets first.', '你们在门户镇的长凳上醒了过来。有人给你们盖了件大衣，盖之前先把兜掏了一遍。'), _tr("You wake in the healer's tent. 'Again?' says the healer, not unkindly.", '你们在医师的帐篷里醒了过来。“又来了？”医师说，语气倒还算和气。')))
_m = open(M + 'mod.yml', encoding='utf-8').read()
def _rp(a, b):
    global _m
    assert _m.count(a) == 1, a; _m = _m.replace(a, b)
_rp('  - {kind: behaviors, file: models/behaviors.yml}\n', '  - {kind: behaviors, file: models/behaviors.yml}\n  - {kind: modifiers, file: models/modifiers.yml}\n'); _m = re.sub(r'(  monsters: \{begin: 20503, end: )\d+', r'\g<1>20579', _m)
_rp('  shepherds_fold.blv: 3\n', '  shepherds_fold.blv: 3\n' + ''.join('  %s: 2\n' % f for f in ('gateway.odm', 'rosewood.odm', 'whitereach.odm', 'redgorge.odm', 'sunken_cloister.blv', 'dragon_hoard.blv'))); _rp('  pillarpass.odm: 3\n', '  pillarpass.odm: 4\n'); _rp('  - {file: scripts/hoard.lua, map: dragon_hoard.blv}\n', '  - {file: scripts/hoard.lua, map: dragon_hoard.blv}\n  - {file: scripts/wake.lua, map: oute3.odm}\n'); _rp('version: "1.0.0"', 'version: "1.1.0"')
open(M + 'mod.yml', 'w', encoding='utf-8').write(_m)
open(M + 'rulesets/maw/balance.yml', 'a', encoding='utf-8').write('  20545: 4\n  20548: 4\n  20551: 4\n  20554: 4\n  20557: 4\n  20563: 4\n  20572: 4\n')
