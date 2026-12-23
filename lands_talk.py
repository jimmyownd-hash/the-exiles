# Chapter 2, exec'd by gate_talk.py: the people and the scripts of the Red Gorge, the Rosewood and the White Reach.
_it = yaml.safe_load(open(M + 'tables/items.yml', encoding='utf-8'))
for _n, _pic, _sp, _e, _z, _d, _dz in ((14157, 'gem5', 341, 'Ember Stone', '余火石', "Quest Item: Out of Old Grumbler's mouth. It does not cool down, and it does not hurry either.", '任务物品：从老咕噜嘴里拿出来的。它不会凉，也不着急。'),
                                       (14158, 'bell', 333, 'Bell Clapper', '钟舌', 'Quest Item: Iron, as long as an arm. It served eleven winters as an anchor weight and would like to be music again.', '任务物品：铁的，有一条胳膊长。它给船锚当了十一年配重，很想再当一回音乐。')):
    _it.append({'number': _n, 'picture': _pic, 'name': zh(_e, _z), 'value': 0, 'equip_stat': 'N / A', 'skill_group': 'Misc', 'unidentified_name': _e, 'sprite': _sp, 'description': zh(_d, _dz), 'content_flags': 'QuestItem'})
dump('tables/items.yml', _it)
_np = yaml.safe_load(open(M + 'tables/npcs.yml', encoding='utf-8'))
for _n, _e, _z, _p in ((7155, 'Mogga', '莫佳', 7019), (7156, 'King Snik the First', '斯尼克一世', 4030), (7157, 'Foreman Grist', '工头格里斯特', 1504), (7158, 'Bess', '贝丝', 5117), (7159, 'Zodi', '佐迪', 5103), (7160, 'Captain Hark', '哈克船长', 1576), (7161, 'Sir Osric', '奥斯里克爵士', 4027)): _np.append({'number': _n, 'name': zh(_e, _z), 'portrait': _p})
dump('tables/npcs.yml', _np)
_tp = yaml.safe_load(open(M + 'tables/npc_topics.yml', encoding='utf-8')); _sl = yaml.safe_load(open(M + 'tables/npc_topic_slots.yml', encoding='utf-8')); _lua = open(M + 'scripts/camp.lua', encoding='utf-8').read()
def _act(npc, n, title, ztitle, can, body):   # a topic that does something: can and body are Lua
    global _lua
    _tp.append({'number': n, 'title': zh(title, ztitle), 'text': 0}); _sl.append({'target': f'engine:npc/{npc}', 'topics': n})
    _lua += 'RegisterCanShowTopic(%d, function() return %s end)\nRegisterGlobalEvent(%d, "%s", function()\n    %s\nend)\n' % (n, can, n, title, body)
_xp = lambda v: 'evt.ForPlayer(Players.All); AddValue(Experience, %d); evt.ForPlayer(Players.Current)' % v
# ================================================================ the Red Gorge
_topic(7154, 61402, 'The games', '比试', [
    ([150173], [], "Bruna is home. She says you were good guests. That is the biggest word she has.", '布鲁娜回来了。她说你们是好客人。她嘴里最好的话就是这句。'),
    ([150185], [], "Three games. The stone, there. The ring, here. The run, down. Two out of three, and Bruna comes home, and somebody else can cook.", '三样比试。石头，在那儿。场子，在这儿。跑圈，往下头去。三样赢两样，布鲁娜就回家，做饭也好换个人来。'),
    ([], [150185], "Games are for guests. Nobody said you are guests. Ask Bruna, in the soft town. If she is still eating, say Udo says: leave some.", '比试是给客人的。没人说过你们是客人。去那个软绵绵的镇子问布鲁娜。她要是还在吃，就说乌多讲的：留点儿。')])
_topic(7155, 61403, 'What is cooking?', '锅里煮的什么？', [
    ([150216], [], "Taste. ...Good, hm? Now everybody is quiet for once. That is how you know.", '尝尝。……不错吧？难得大家都不出声了。菜好不好，就看这个。'),
    ([], [150214], "Everything. That is the trouble. Eleven days in the pot, and it only looks at me. Wood fire is no good; wood fire is for people with small dinners. It wants a stone out of Old Grumbler's mouth, the black mountain in the south-east. We sent Udo. Udo ate his lunch up there, saw the view, and forgot. You have small heads. Small heads remember.",
     '什么都有，毛病就出在这儿。煮了十一天，它就光盯着我。烧柴火不行，柴火是给小锅小灶用的。得从老咕噜嘴里掏一块石头来，就是东南边那座黑山。我们派过乌多，乌多在上头吃了顿午饭，看了会儿风景，把正事忘了。你们脑袋小，脑袋小的记得住事。', dict(set=[150214])),
    ([150214], [150216], "The stone. From the crater. The way up is in the north-west side, where the mountain once was sick.", '石头，火山口里的。上山的路在西北边，就是那座山从前吐过的地方。')])
_act(7155, 61404, 'A stone from Old Grumbler', '老咕噜嘴里的石头', 'on(150214) and not on(150216) and evt.HasItemAnywhere(14157)',
     'RemoveItem(14157); evt.SetQuestBit(150216); evt.ForPlayer(Players.All); AddValue(Experience, 2000); AddValue(BaseMight, 2); evt.ForPlayer(Players.Current)\n    evt.SetMessage(%s)' % _tr("In it goes. Stand back. ...There! Now it is looking at the ceiling. Sit. First bowl is for whoever carried the stone; that is the law, and I made it. Do not ask what is in it. Ask for more. (+2 Might to everybody)", '丢进去。往后站。……好嘞！这回它不盯我了，改看天了。坐下。头一碗归搬石头的人，这是规矩，规矩是我定的。别问里头有什么，就问还有没有。（全队力量 +2）'))
_topic(7156, 61405, 'Your Majesty?', '陛下？', [
    ([150212], [], "Our allies! Kneel. No? Then sit. No? Then stand, but in a respectful way.", '我们的盟友！跪下。不跪？那就坐下。不坐？那就站着，站得恭敬一点。'),
    ([], [150212], "At last. Somebody has noticed. Four lords fell out of the sky, and everybody runs about counting: one, two, three, four. We are the FIFTH. We have a throne, a treasure and a border. The border is where Gruk is standing. Two of our patrols do not know yet that we are friendly. We have not decided yet that we are. That depends. Seven hundred gold, and this whole kingdom marches with you. It is a very good kingdom. It has almost no holes in it.",
     '总算有人看见了。天上掉下来四位领主，大家就跑来跑去地数：一、二、三、四。我们是第五个！我们有王座，有宝库，还有国境线。格鲁克站在哪儿，国境线就在哪儿。我们有两支巡逻队还不知道我们很友好，我们自己也还没想好友不友好。这得看情况。七百金币，整个王国就跟你们走。这个王国非常好，几乎没什么洞。')])
_act(7156, 61406, 'Seven hundred gold for a kingdom', '七百金币，买一个王国', 'not on(150212) and not on(150213)',
     'if evt.GetGold() < 700 then evt.SetMessage(%s) return end\n    SubtractValue(Gold, 700); evt.SetQuestBit(150212); %s\n    evt.SetMessage(%s)' % (
     _tr("That is not seven hundred. The royal treasurer has counted it. He got to four, and then he looked worried.", '这不够七百。王室司库数过了，他数到四，脸色就不对了。'), _xp(1000),
     _tr("Sold! We mean: granted. The patrols will salute you now; if one of them bites, that is the salute. And when you have a war, send word. We will come at once, or after breakfast. Whichever is later.", '成交！不对，是：恩准。巡逻队以后见了你们都会敬礼。要是有谁咬你们，那就是敬礼。你们要打仗了，捎个信来，我们马上到，要不就吃完早饭到。哪个晚算哪个。')))
_act(7156, 61407, 'There are only four lords', '领主只有四位', 'not on(150212) and not on(150213)', 'evt.SetQuestBit(150213)\n    evt.SetMessage(%s)' % _tr("Treason! TREASON! Gruk! The border is HERE now!", '叛国！叛国！格鲁克！国境线现在挪到这儿来！'))
_cheer = (("One! Down at the water. A lizard looks up from its fish, and moves its fish.", '一！到河边了。有只蜥蜴人从鱼上抬起头来，把鱼往旁边挪了挪。'), ("Two! The river has got lower, or the walls have got higher.", '二！不是河变低了，就是崖变高了。'), ("Three! The red stair. Your legs are talking to each other.", '三！红石坡。两条腿已经开始互相埋怨了。'),
          ("Four! The mesa. You can see the smoke of Stonefoot. You can smell it, too.", '四！平顶山。看得见石脚寨的炊烟了，也闻得见。'), ("Udo looks at the bone. There is one bite left on it. 'Hm,' he says, and gives it to you. You have won the run.", '乌多看了看骨头，还剩一口肉。“嗯。”他说着，把骨头递给了你们。跑圈，你们赢了。'))
_red = '''-- The Red Gorge (written by lands_talk.py): the three games, the pot, the goblin king, the mountain and the pyramid.
local on, set = evt.HasQuestBit, evt.SetQuestBit
local UDO = 0 -- actor
local function show(group, yes) evt.SetMonGroupBit(group, MonsterBits.Invisible, yes and 0 or 1) end
local function hostile(group, yes) evt.SetMonGroupBit(group, MonsterBits.Hostile, yes and 1 or 0) end
local function all(xp) evt.ForPlayer(Players.All); AddValue(Experience, xp); evt.ForPlayer(Players.Current) end
local function near(x, y, r) local px, py = evt.GetPartyPosition(); return (px - x) * (px - x) + (py - y) * (py - y) < r * r end
local function dead(group) return evt.CheckMonstersKilled(ActorKillCheck.Group, group, 0, false) end
local looks = {%(look1)s, %(look2)s}
function red_look(k) evt.StatusText(looks[k], 7) end
function red_pot() evt.StatusText(on(150216) and %(pot2)s or %(pot1)s, 6) end
function red_stone()
    if on(150186) then evt.StatusText(%(stone_done)s, 6) return end
    if not on(150185) then evt.StatusText(%(stone_no)s, 6) return end
    local best = 0
    for slot = 0, evt.GetPartyMemberCount() - 1 do best = math.max(best, evt.GetPlayerStat(slot, "might", "actual")) end
    local n = mod.get("stone", 0) + 1; mod.set("stone", n)
    if best >= 30 then evt.StatusText(%(stone_up)s, 8)
    elseif n >= 3 then evt.StatusText(%(stone_dig)s, 9)
    else evt.StatusText(n == 1 and %(stone1)s or %(stone2)s, 6) return end
    set(150186); all(600)
end
function red_ember()
    if evt.HasItemAnywhere(14157) then evt.StatusText(%(ember2)s, 6) return end
    if on(150216) and on(150237) then evt.StatusText(%(ember3)s, 6) return end
    evt.GiveItem(14157); set(150215); evt.StatusText(%(ember1)s, 8)
end
function red_pyramid()
    if on(150217) then evt.StatusText(%(pyr2)s, 6) return end
    if not dead(219) then evt.StatusText(%(pyr0)s, 7) return end
    set(150217); evt.ForPlayer(Players.All); AddValue(Experience, 2500); AddValue(BaseLuck, 2); evt.ForPlayer(Players.Current); evt.SimpleMessage(%(pyr1)s)
end
-- ---- the run: five skulls on poles
local posts = {{61.6, 71.0}, {35.0, 92.4}, {33.0, 104.0}, {28.2, 74.4}, {57.6, 60.6}}
local cheer = {%(cheer)s}
local Limit = 80
local function run()
    local left = Limit - (evt.CurrentGameMinutes() - mod.get("run_at", 0))
    if left <= 0 then evt.ClearQuestBit(150199); evt.StatusText(%(late)s, 7) return end
    local leg = mod.get("run_leg", 0) + 1; local p = posts[leg]
    if near((p[1] - 64) * 512, (64 - p[2]) * 512, 700) then
        mod.set("run_leg", leg); evt.StatusText(cheer[leg], 4)
        if leg == 5 then evt.ClearQuestBit(150199); set(150187); all(800) end
    end
end
RegisterEvent(5310, nil, function() set(150188); all(700); hostile(202, false) end)
local function people()
    show(204, on(150173) and not on(150190))
    hostile(220, on(150213)); for _, g in ipairs({213, 223}) do hostile(g, not on(150212)) end
end
RegisterMapOnLoadEvent(5300, nil, function()
    evt.SetActorBehavior(UDO, "the_exiles/udo"); if on(150188) then hostile(202, false) end
    people()
end)
local last = -1
RegisterMapTimerEvent(5301, 30, function()
    if on(150199) then run() end
    if mod.get("duel", 0) == 1 then mod.set("duel", 2); hostile(202, true) end
    local state = 0
    for i, q in ipairs({150173, 150185, 150186, 150187, 150188, 150190, 150212, 150213}) do if on(q) then state = state + 2 ^ i end end
    if state ~= last then last = state; people(); gate_journal() end
end)
''' % dict(look1=_tr("Wind and water made it, and neither will take the blame. On the inside, at the height of a goblin, is scratched: KING SNIK WAS HERE FIRST.", '风和水一起造的，出了事谁也不认。内侧离地一个地精高的地方刻着：斯尼克王先来的。'),
    look2=_tr("Snoring comes out of the hall, slow and deep, like furniture being moved. 'Lord Slayer is thinking,' says the ogre at the door. 'Do not wake him.'", '大屋里传出鼾声，又慢又沉，像有人在搬家具。“斯雷尔领主在思考。”门口的食人魔说，“别吵醒他。”'),
    pot1=_tr("Something in the pot turns over in its sleep.", '锅里有个什么东西，睡着觉翻了个身。'), pot2=_tr("It bubbles. It smells wonderful. It winks.", '咕嘟咕嘟冒着泡，香得很。它冲你们眨了眨眼。'),
    stone_done=_tr("The stone lies where it fell. A small ogre is standing in front of it with his sleeves rolled up.", '石头还躺在落下来的地方。有个小食人魔站在它跟前，袖子都卷好了。'), stone_no=_tr("A round stone, polished by many arms. The ogres watch you with interest.", '一块圆石头，被无数条胳膊磨得锃亮。食人魔们饶有兴致地看着你们。'),
    stone_up=_tr("Knees, back, breath, and up it goes, over the head. One of the ogres begins to clap and is told to stop.", '屈膝，挺背，吸气，起！石头举过了头顶。有个食人魔鼓起掌来，被旁边的叫停了。'),
    stone_dig=_tr("You stop trying to lift the stone and begin to lower the ground. In an hour there is a hole, you are standing in it, and the stone is over your heads. The ogres discuss this for a long time. It counts.", '你们不举石头了，改成把地往下挖。一个钟头以后，地上多了个坑，你们站在坑里，石头就在你们头顶上。食人魔们商量了半天，最后说：算数。'),
    stone1=_tr("It does not move. It wants Might 30. An ogre says that the first time does not count.", '纹丝不动。得有三十点力量。有个食人魔说，第一次不算。'), stone2=_tr("Still nothing. But the ground round it is quite soft, you notice.", '还是不动。不过你们发现，石头周围的土倒是挺松的。'),
    ember1=_tr("You hook a stone out of the edge of the fire and roll it into a wet cloth. The cloth stops being wet. Behind you the mountain says something long and low, which might be 'you are welcome'.", '你们从火边勾出一块石头，用湿布裹了起来。布马上就不湿了。身后的山低低地念叨了一长串，大概是“不客气”。'), ember2=_tr("One is enough. Your pack is already asking questions.", '一块就够了，背包已经有意见了。'), ember3=_tr("They lie there glowing, in no hurry at all.", '它们躺在那儿发着光，一点也不着急。'),
    pyr0=_tr("Two heaps of rock at the foot of the pyramid have just turned round to look at you. They were here first, by about a thousand years.", '金字塔脚下有两堆石头刚刚转过身来看着你们。它们比你们先来，早了大概一千年。'), pyr2=_tr("The table is empty. A pyramid gives once. You remember that somebody told you so, long ago, in another country.", '石台空了。金字塔只给一回。你们想起来，很久以前，在另一个地方，有人跟你们说过。'),
    pyr1=_tr("On the table lies a shallow bowl, and in the bowl a question, written round and round the rim until it meets its own beginning: WHAT HAS IT GOT IN ITS HAND?\n\nYou open your hands. There is nothing in them; there has not been for some time. The bowl seems satisfied. It is the first honest answer in a thousand years.\n\n(+2 Luck to everybody)", '石台上放着一只浅碗，碗沿上写着一句问话，绕着圈写，一直写到跟开头接上：它手里拿着什么？\n\n你们摊开手，手里什么都没有，早就什么都没有了。碗看上去很满意。一千年了，这还是头一句老实话。\n\n（全队幸运 +2）'),
    cheer=', '.join(_tr(a, b) for a, b in _cheer), late=_tr("Far off, a clean bone lands on a heap of clean bones. You are too late. Ask Udo for another try.", '远处，一根啃得干干净净的骨头落在了一堆干干净净的骨头上。你们来晚了。去找乌多，再跑一回吧。'))
open(M + 'scripts/red.lua', 'w', encoding='utf-8').write(_red)
# ================================================================ the Rosewood
_topic(7146, 61408, 'Do you hear a saw?', '你听见锯子声了吗？', [
    ([150241], [], "Quiet. You cannot think how loud a wood is when it is only a wood again. Sixteen stumps. We have planted sixteen acorns, and we shall know them all by name.", '安静了。一片林子重新只是一片林子的时候有多热闹，你们想象不到。十六个树桩。我们种下了十六颗橡果，往后每一棵我们都叫得出名字。'),
    ([150219], [150241], "It has stopped. In the middle of a tree, I think; it will have to be told that it may stand up again. This is from the wood. It fell off by itself. Nobody cut it.", '停了。大概是锯到一半停的，得有人去告诉那棵树，可以站直了。这是林子给你们的。是它自己掉下来的，没人砍。', dict(gold=1500, xp=2500, set=[150241])),
    ([], [150218], "Day and night. In the south-west, past the turning glade. Trees two hundred years old, and he makes them into planks. We asked him to stop, and he asked us whether we had an appointment. I am a druid; if I lose my temper, things grow where they should not. Would you speak to him? You have boots. People who cut trees respect boots.",
     '白天黑夜都在响。在西南边，过了会转弯的林间空地就是。两百年的树，他拿来锯成木板。我们请他停手，他反问我们预约了没有。我是个德鲁伊，我一发脾气，不该长东西的地方就要长东西。你们去跟他说说好吗？你们穿着靴子。砍树的人看重靴子。', dict(set=[150218])),
    ([150218], [150219], "Still sawing. I have a headache in two hundred and four rings.", '还在锯呢。我的头疼得一圈一圈的，有两百零四圈。')])
_topic(7157, 61409, 'What are you doing here?', '你们在这儿干什么？', [
    ([], [150219], "Two loads of wood a day, to whoever holds the mill; that is how a mill works. First order on the books: planks and nails for one house with a flat roof, in the town down the road, name of Karel. Paid in advance. That was my grandfather's grandfather. He never came for them. So we keep cutting. You cannot just stop cutting, there is a contract.",
     '一天两车木头，谁占着锯木厂就归谁，锯木厂就是这么个规矩。账本上头一单：木板和钉子，盖一栋平顶房用，送到下头那个镇子，订货人卡雷尔，钱都预付了。那是我祖父的祖父手里的事。后来人一直没来提货，我们就一直锯。总不能说不锯就不锯，有合同的。')])
_act(7157, 61410, 'Eight hundred gold, and the contract is closed', '八百金币，合同就此了结', 'on(150218) and not on(150219) and mod.get("grist", 0) == 0',
     'if evt.GetGold() < 800 then evt.SetMessage(%s) return end\n    SubtractValue(Gold, 800); evt.SetQuestBit(150219); mod.set("grist", 2); %s\n    evt.SetMessage(%s)' % (
     _tr("That is not eight hundred. I can count. I count planks.", '这不够八百。我会数数，我天天数木板。'), _xp(1500), _tr("Received with thanks. Order cancelled. ...Do you know, that is the first time anybody has closed a book in this family. Boys! Hats on! We are going to see the sea. They say there is nothing to cut there at all.", '钱收到了，谢谢惠顾。订单作废。……你们知道吗，我们家的账本，这还是头一回合上。伙计们！戴帽子！咱们去看海。听说那儿一棵能砍的都没有。')))
_act(7157, 61411, 'Put the saw down', '把锯子放下', 'on(150218) and not on(150219) and mod.get("grist", 0) == 0', 'mod.set("grist", 1)\n    evt.SetMessage(%s)' % _tr("Without an appointment? Boys! These people are standing on company property!", '没预约？伙计们！这几个人踩在公司的地皮上！'))
_rose = '''-- The Rosewood (written by lands_talk.py): the glade that turns, the tree, the saw, the basins and the white tower.
local on, set = evt.HasQuestBit, evt.SetQuestBit
local function show(group, yes) evt.SetMonGroupBit(group, MonsterBits.Invisible, yes and 0 or 1) end
local function hostile(group, yes) evt.SetMonGroupBit(group, MonsterBits.Hostile, yes and 1 or 0) end
local function all(xp) evt.ForPlayer(Players.All); AddValue(Experience, xp); evt.ForPlayer(Players.Current) end
local function cell() local x, y = evt.GetPartyPosition(); return x / 512 + 64, 64 - y / 512 end
local function dead(group) return evt.CheckMonstersKilled(ActorKillCheck.Group, group, 0, false) end
function rose_look(k)
    if k == 1 then evt.StatusText(on(150229) and %(l1b)s or %(l1)s, 7)
    elseif k == 2 then evt.StatusText(%(l2)s, 7)
    elseif k == 3 then
        if on(150230) then evt.StatusText(%(l3b)s, 6) else set(150230); all(1200); evt.SimpleMessage(%(l3)s) end
    elseif k == 4 then evt.StatusText(on(150219) and %(l4b)s or %(l4)s, 7)
    elseif k == 5 then
        if on(150203) then evt.StatusText(%(gaz2)s, 6) else set(150203); all(1000); evt.StatusText(%(gaz_b)s, 9) end
    end
end
function rose_ring() evt.StatusText(on(150193) and %(ring2)s or %(ring1)s, 6) end
function rose_pool()
    local day = math.floor(evt.CurrentGameMinutes() / 1440)
    if mod.get("pool", -1) == day then evt.StatusText(%(pool2)s, 5) return end
    mod.set("pool", day); evt.ForPlayer(Players.All); AddValue(CurrentHealth, 60); AddValue(CurrentSpellPoints, 20); evt.ForPlayer(Players.Current); evt.StatusText(%(pool1)s, 7)
end
-- ---- the glade: four stones, the smallest first; until then the wood turns round and gives the party back
local step = 0
function rose_stone(k)
    if on(150229) then evt.StatusText(%(st_done)s, 5) return end
    if k == step + 1 then
        step = k
        if k == 4 then set(150229); all(800); evt.StatusText(%(st_ok)s, 9) else evt.StatusText(({%(st1)s, %(st2)s, %(st3)s})[k], 5) end
    else step = 0; evt.StatusText(%(st_no)s, 6) end
end
local function glade()
    local x, y = cell()
    if y > 78.6 and y < 88 and (x < 55.2 or x > 65.6) and x > 50 and x < 70 then
        evt.MoveToMap(-1024, -15360, 960, 512)
        evt.StatusText(%(turn)s, 7)
    end
end
local function people()
    show(238, on(150193)); show(224, not (on(150219) and mod.get("grist", 0) == 2)); hostile(224, mod.get("grist", 0) == 1)
end
RegisterMapOnLoadEvent(5300, nil, people)
local last = -1
RegisterMapTimerEvent(5301, 30, function()
    if not on(150229) then glade() end
    if mod.get("grist", 0) == 1 and not on(150219) and dead(224) then set(150219); all(1500); evt.StatusText(%(saw)s, 8) end
    local state = mod.get("grist", 0)
    for i, q in ipairs({150191, 150192, 150193, 150194, 150218, 150219, 150241}) do if on(q) then state = state + 2 ^ (i + 2) end end
    if state ~= last then last = state; people(); gate_journal() end
end)
''' % dict(l1=_tr("Under the red cap somebody has carved: WHO STARTS WITH THE BIGGEST ENDS WHERE HE BEGAN.", '红伞盖底下刻着一行字：先挑最大的，哪儿来的回哪儿去。'), l1b=_tr("Under the red cap somebody has carved: THERE YOU ARE, THEN.", '红伞盖底下刻着一行字：这不就到了嘛。'),
    l2=_tr("The door in the root is no higher than your knee. Beside it is a bell-pull, a boot scraper for very small boots, and a list of eleven hundred names.", '树根上的门还没你们膝盖高。门边有一根拉铃的绳子，一块给小靴子蹭泥的铁片，还有一份名单，上面有一千一百个名字。'),
    l3=_tr("The door of the white tower opens before you knock. There is one round room, one chair, and one tall mirror, and in the mirror somebody is brushing her hair who is not in the room.\n\n'You are not on my list,' says Lady Lamanda, without turning round. 'So you are either thieves or a surprise. Thieves would have come by the window. Very well: surprise me.'\n\nYou tell her about a town where no two houses are alike. She listens to the end. She has stopped brushing.\n\n'I had wondered where the laughing was coming from,' she says. 'Do not tell my druids that I know. They do so enjoy keeping it from me.' And then the mirror shows only you, and all of you look a little better than you did this morning.", '你们还没敲，白塔的门就开了。里面一间圆屋子，一把椅子，一面高高的镜子。镜子里有个人在梳头，屋子里却没有这个人。\n\n“你们不在我的名单上。”拉曼达女士头也不回地说，“那就要么是贼，要么是惊喜。贼会走窗户。好吧，给我一点惊喜。”\n\n你们就跟她讲，有座镇子，房子没有两栋是一样的。她一直听到最后，梳子也停下了。\n\n“我还在想，那些笑声是从哪儿来的呢。”她说，“别告诉我的德鲁伊们我知道了。他们瞒着我瞒得那么开心。”然后镜子里就只剩下你们自己，每个人看上去都比早上精神了一点。'),
    l3b=_tr("The mirror shows you. It has been told to be kind.", '镜子照着你们。看来有人吩咐过它，要说好话。'), l4=_tr("The saw screams through a trunk as thick as a cart. Dust lies on everything, and on the dust somebody has kept the count, in fives.", '锯子尖叫着啃过一根马车那么粗的树干。到处都是锯末，有人在锯末上记着数，五根一画。'), l4b=_tr("The wheel stands still, and a robin is measuring it for a nest.", '锯轮停了，有只知更鸟正在上面量尺寸，准备筑巢。'),
    gaz_b=_tr("The bench is empty, but the lesson is carved into it: NEVER ATTACK ON THE SEVENTH DAY. YOU WILL WANT THE EIGHTH. +1000 experience", '长凳空着，不过道理都刻在上头了：别在第七天开战，你会想要第八天的。经验 +1000'), gaz2=_tr("A gazebo teaches a man once. After that it is a place to sit.", '一座凉亭只教人一回，往后就只是个歇脚的地方。'),
    ring1=_tr("Eleven mushrooms in a ring. If you count them twice you get twelve.", '十一朵蘑菇围成一圈。再数一遍，就成了十二朵。'), ring2=_tr("Somebody has drawn a face on every mushroom. They all look like you.", '每朵蘑菇上都画了张脸，画的全是你们。'),
    pool1=_tr("Warm as a hand, and it smells of pennies. Your bruises forget where they were. +60 hit points, +20 spell points", '水温刚好，像有人握着你们的手，还有股铜钱味。身上的淤青都忘了自己长在哪儿了。生命 +60，魔法值 +20'), pool2=_tr("Once a day. The water is clean, and it would like to stay so.", '一天一回。这水很干净，它想一直这么干净。'),
    st_done=_tr("The stone hums, contented.", '石头嗡嗡地哼着，挺满足。'), st_ok=_tr("The four stones hum one chord, and the wood breathes out. The lanes stop sliding about. They lead where they lead. +800 experience", '四块石头哼成了一个和音，整片林子呼出一口气。小路不再溜来溜去了，该通哪儿就通哪儿。经验 +800'),
    st1=_tr("The smallest stone hums, high and thin.", '最小的石头哼了起来，又尖又细。'), st2=_tr("The second joins in, a little lower.", '第二块跟着哼，低一点。'), st3=_tr("The third. The leaves have stopped moving, to listen.", '第三块。叶子都不动了，在听。'), st_no=_tr("A wrong note. All the stones fall silent, and somewhere a leaf laughs.", '跑调了。石头全都不出声了，不知哪儿有片叶子笑了一声。'),
    turn=_tr("The lane bends, and bends again, and lets you out where you came in. The wood turns.", '小路拐了个弯，又拐了个弯，把你们送回了进来的地方。林子转弯了。'), saw=_tr("The saw runs down, turn by turn, and stops. It is so quiet that you can hear the leaves being pleased. +1500 experience", '锯子一圈比一圈慢，终于停了。周围静得能听见叶子在高兴。经验 +1500'))
open(M + 'scripts/rose.lua', 'w', encoding='utf-8').write(_rose)
# ================================================================ the White Reach
_topic(7158, 61416, 'A room for the night?', '还有房间吗？', [
    ([150234], [150235], "Did you hear it? Of course you heard it. Clear as water. Sixty winters we have sat here with our coats on, waiting for the bell to say that the day is over; you cannot go to bed before the bell, it is not decent. ...They have all gone up. I am only putting out the candle. Here, this is for the room. Nobody slept in it, but you did ask so politely. Good night, my dears.",
     '你们听见了吗？当然听见了，清亮得跟水一样。六十个冬天了，我们穿着大衣坐在这儿，等那口钟说一声今天过完了。钟没响就上床，那可不像话。……他们都上楼去了。我把蜡烛吹了就来。拿着，这是房钱。虽说没人住过，可你们问得多有礼貌啊。晚安，亲爱的。', dict(gold=2000, xp=3000, set=[150235])),
    ([], [150232], "Plenty of rooms, my dears, and every bed made. Only we cannot let them just yet. House rule: nobody goes up before the bell. The monks ring it, over on the lake, when the last of them is home, and then the whole valley blows out its candles. ...It is late tonight. It has been late for rather a long time. You came over the ice; you did not see what is keeping them?",
     '房间多得很，亲爱的，床都铺好了。就是现在还不能住。店里的规矩：钟没响，谁也不许上楼。钟在湖那边，是修士们敲的，等最后一个人到了家就敲，然后整个山谷都把蜡烛吹灭。……今晚有点晚。晚了好一阵子了。你们是从冰上过来的吧，没瞧见他们让什么事给耽误了？', dict(set=[150232])),
    ([150232], [150234], "Any news of the bell? No, no, we are not tired. We only have our coats on because we have our coats on.", '钟有消息了吗？没有没有，我们不困。穿着大衣，就是因为穿着大衣。')])
_topic(7160, 61417, 'Are you stuck?', '船卡住了？', [
    ([150233], [], "Not stuck. At anchor. Without an anchor, now. It makes surprisingly little difference.", '不是卡住，是抛锚。现在连锚都没有了，奇怪，好像也没什么两样。'),
    ([], [150233], "Stuck? We are at ANCHOR. We came up the river from the sea, eleven days, following a light on the chart. 'Lighthouse', it says, plain as day. Nobody had lit it, so we waited for somebody to light it. Then it was winter. That was eleven winters ago. Look at that anchor! Not dragged an inch. I put a bell clapper on it for weight; it was lying about on the ice, doing nothing.\n\nMoney? What would I buy? What I dream about is eel broth. My mother made it. It was terrible.",
     '卡住？我们这是抛锚！我们从海上来，顺着河走了十一天，跟着海图上的一点灯光。图上写得明明白白：灯塔。可没人点灯，我们就等着有人来点。然后就入冬了。那是十一个冬天以前的事了。瞧瞧这锚！一寸都没走过。我给它拴了个钟舌压着，就在冰上捡的，反正它闲着。\n\n钱？我拿钱买什么？我做梦都想喝一碗鳝鱼汤，我妈做的那种。难喝极了。')])
_act(7160, 61418, 'A bottle of eel broth', '一瓶鳝鱼汤', 'not on(150233) and evt.HasItemAnywhere(14156)', 'RemoveItem(14156); evt.SetQuestBit(150233); evt.GiveItem(14158); %s\n    evt.SetMessage(%s)' % (_xp(800),
     _tr("Is that...? Give it here. ...Oh, that is dreadful. That is exactly it. I am seven years old and it is raining. Take the clapper! Take it, take it. If the ship drifts, she drifts. She has earned a little drifting.", '这是……？快给我。……啊，真难喝，就是这个味儿。我七岁了，外头在下雨。钟舌拿走！拿走拿走。船要漂就让它漂吧，它也该漂一漂了。')))
_act(7150, 61420, 'Another bottle of broth, sixty gold', '再买一瓶鳝鱼汤，六十金币', 'on(150207) and not evt.HasItemAnywhere(14156)', 'if evt.GetGold() < 60 then evt.SetMessage(%s) return end\n    SubtractValue(Gold, 60); evt.GiveItem(14156); evt.SetMessage(%s)' % (
     _tr("Sixty. It says so on the eel.", '六十。鳝鱼身上写着呢。'), _tr("You came back for more? You? ...Give me a moment. There is something in my eye. It is broth.", '你们还来买？你们？……让我缓缓，眼睛里进了东西。是汤。')))
_act(7150, 61419, 'A bottle of broth for a captain', '给一位船长捎瓶汤', 'not on(150207) and not evt.HasItemAnywhere(14156) and mod.get("nan_broth", 0) == 0', 'if evt.GetGold() < 60 then evt.SetMessage(%s) return end\n    SubtractValue(Gold, 60); mod.set("nan_broth", 1); evt.GiveItem(14156); evt.SetMessage(%s)' % (_tr("Sixty. It says so on the eel.", '六十。鳝鱼身上写着呢。'), _tr("A captain? A real one, with a boat? Tell him it is my mother's recipe. Tell him I am sorry.", '船长？真有船的那种？跟他说，这是我妈的方子。跟他说声对不起。')))
_topic(7162, 61422, 'Every night. Right over the table.', '天天夜里都漏，正好漏在桌子上。', [([], [], "Lord Karel lowers his sword. His men look at him, and then at their boots. 'I knew it,' he says. 'They never could manage without me.' He reaches into his armour and takes out a small paper bag, very old, and puts it into your hand. It is full of nails.\n\n'Whoever has the flag has the roof,' he says. 'See to it.' And he turns round, and they walk out by the gate he built, in step, and at the bend of the road there is nobody there.\n\nThe flag is still up. Now it only has to be morning.", '卡雷尔领主放下了剑。他的老兵看看他，又看看自己的靴子。“我就知道。”他说，“没了我，他们就是不行。”他伸手到盔甲里，掏出一个小小的纸包，很旧很旧了，放到你们手里。里面满满的都是钉子。\n\n“谁升的旗，谁就得管屋顶。”他说，“记着修。”说完转过身去，他们从他亲手盖的那道门走了出去，步子整整齐齐。走到路口拐弯的地方，就没有人了。\n\n旗还在上头。现在就等天亮了。')])
_topic(7161, 61421, 'Never what?', '千万别怎么样？', [([], [], "...LET MY LORD GO BACK THERE AT NIGHT! That was it. That was the whole sentence. How long have I...? Oh.\n\nLord Karel. He built the first house in that town, and he went out one evening to buy nails, because the roof leaked. We walked with him. We walked rather a long way. There was a hole in the air, and then another. Every time a flag goes up there, he remembers, and turns round, and wants to go home. You cannot fight him out of it; he has died of that three times already.\n\nHe will ask you whether the roof still leaks. He always asks. Everybody tells him that it was mended long ago. Do not. Tell him it leaks. He only ever wanted to be needed.",
    '……让我家大人夜里回那儿去！就是这句，一整句就是这个。我这是冻了多久……？哦。\n\n卡雷尔领主。那镇上头一栋房子是他盖的。有天天快黑了，他出门去买钉子，因为屋顶漏雨。我们跟着他走，走了好远好远。天上有个洞，后来又有一个。那边每回一升旗，他就想起来了，转过身就要回家。跟他打是没用的，他已经这么死过三回了。\n\n他会问你们，屋顶还漏不漏雨。他每回都问。人家总跟他说，早就修好了。千万别这么说。跟他说还漏。他这辈子就想有人用得着他。', dict(set=[150238]))])
_topic(7159, 61412, 'Which week is it?', '这是什么周？', [([], [], "That depends on me, and it is a great responsibility. Somebody has to proclaim it. If nobody did, it would simply be Tuesday, over and over. I look through the glass, I see what is up there, and I say its name in a loud voice; and there is more of it. I have made mistakes. I am sorry about the rats.\n\nThis week is still free, as it happens. You may choose. Only one, and only for a week, and please think of the farmers.",
    '这得看我，责任重大啊。总得有个人来宣布。要是没人宣布，就只有星期二，一个接着一个的星期二。我从镜筒里往上看，看见什么，就大声把它的名字喊出来，然后它就变多了。我也出过错。老鼠那回，真对不起。\n\n正巧这一周还空着，你们可以挑一个。只能挑一个，只管一周，挑的时候请替农民想想。')])
_free = 'mod.get("week", -99) + 7 <= math.floor(evt.CurrentGameMinutes() / 1440)'
for _n, _t, _z, _do, _e, _zz in (
    (61413, 'The Week of the Owl', '猫头鹰周', 'AddValue(CurrentSpellPoints, 60)', "'The astrologers proclaim the WEEK OF THE OWL!' It echoes for some time. Far off something says: who? (+60 spell points)", '“星相家宣布：本周是猫头鹰周！”回声响了好一阵。远处有个什么东西问：谁？（魔法值 +60）'),
    (61414, 'The Week of the Ox', '公牛周', 'AddValue(CurrentHealth, 120)', "'The astrologers proclaim the WEEK OF THE OX!' You feel broad, patient, and slightly inclined to lean on things. (+120 hit points)", '“星相家宣布：本周是公牛周！”你们觉得自己又宽厚又有耐心，还有点想找个东西靠一靠。（生命 +120）'),
    (61415, 'The Week of the Magpie', '喜鹊周', 'AddValue(Gold, 90)', "'The astrologers proclaim the WEEK OF THE MAGPIE!' Something shiny falls out of the sky, and then something shiny falls out of the sky again. (Gold for everybody)", '“星相家宣布：本周是喜鹊周！”天上掉下来个亮闪闪的东西，接着又掉下来一个。（人人有金币）')):
    _act(7159, _n, _t, _z, _free, 'mod.set("week", math.floor(evt.CurrentGameMinutes() / 1440)); evt.SetQuestBit(150236); evt.ForPlayer(Players.All); %s; evt.ForPlayer(Players.Current)\n    evt.SetMessage(%s)' % (_do, _tr(_e, _zz)))
_white = '''-- The White Reach (written by lands_talk.py): the bell, the ship, the lodgers, the knight in the ice and the tower.
local on, set = evt.HasQuestBit, evt.SetQuestBit
local function show(group, yes) evt.SetMonGroupBit(group, MonsterBits.Invisible, yes and 0 or 1) end
local function all(xp) evt.ForPlayer(Players.All); AddValue(Experience, xp); evt.ForPlayer(Players.Current) end
function white_look(k)
    if k == 1 then evt.StatusText(on(150233) and %(ship2)s or %(ship1)s, 7)
    elseif k == 2 then evt.StatusText(%(tower)s, 7)
    elseif k == 3 then evt.StatusText(on(150235) and %(inn2)s or %(inn1)s, 7)
    elseif k == 4 then evt.StatusText(%(glass)s, 8) end
end
function white_spring()
    local day = math.floor(evt.CurrentGameMinutes() / 1440)
    if mod.get("spring", -1) == day then evt.StatusText(%(spring2)s, 6) return end
    mod.set("spring", day); evt.ForPlayer(Players.All); AddValue(CurrentHealth, 50); evt.ForPlayer(Players.Current); evt.StatusText(%(spring1)s, 7)
end
function white_bell()
    if on(150234) then evt.StatusText(%(bell3)s, 6)
    elseif evt.HasItemAnywhere(14158) then RemoveItem(14158); set(150234); all(1500); evt.SimpleMessage(%(bell2)s)
    else evt.StatusText(%(bell1)s, 7) end
end
function white_down() %(down)s end
function white_knight()
    if on(150237) then evt.StatusText(%(kn3)s, 5)
    elseif evt.HasItemAnywhere(14157) then RemoveItem(14157); set(150237); all(1000); evt.SimpleMessage(%(kn2)s)
    else evt.StatusText(%(kn1)s, 8) end
end
local function people()
    show(208, not on(150234)); show(207, not on(150235)); show(210, on(150237)); show(209, not on(150197))
end
RegisterMapOnLoadEvent(5300, nil, people)
local last = -1
RegisterMapTimerEvent(5301, 30, function()
    local state = 0
    for i, q in ipairs({150195, 150196, 150197, 150198, 150232, 150233, 150234, 150235, 150237}) do if on(q) then state = state + 2 ^ i end end
    if state ~= last then last = state; people(); gate_journal() end
end)
''' % dict(ship1=_tr("She is called PATIENCE. Somebody has added, below the name: OF THE CREW.", '船名叫“耐心”。下面有人添了几个字：是船员的。'), ship2=_tr("She has moved. A hand's breadth, by the ice. The captain has cut a notch and written the date.", '船动了，照冰上的印子看，动了一巴掌宽。船长刻了道印，还写上了日期。'),
    tower=_tr("Seven storeys, and three stones still on their way up. 'They come when they are called,' says a plate by the door, 'and they go when they are ready.'", '七层，还有三块石头正在往上走的路上。门边的牌子写着：“石头召之即来，想走的时候才走。”'),
    inn1=_tr("Through the window: six chairs, six coats, six candles. All the candles burn. Nobody has a shadow.", '窗户里头：六把椅子，六件大衣，六支蜡烛。蜡烛全点着，可谁都没有影子。'), inn2=_tr("Dark, and the door on the latch. Somebody is snoring, very happily, sixty years away.", '黑着灯，门虚掩着。有人在打呼噜，睡得香极了，远在六十年以外。'),
    glass=_tr("You look through the brass eye. It shows you a gate in the air, a green valley, and a very small lord looking up at you, shading his eyes. He seems to be asking which month it is.", '你们凑到镜筒上往里看。里面是天上的一道门，一片绿色的山谷，还有一位小小的领主正抬头望着你们，手搭在眼睛上。看样子，他是在问今天是几月。'),
    spring1=_tr("BATHING PERMITTED. BEARS HAVE PRIORITY. There is no bear today. +50 hit points", '准许下水。熊优先。今天没有熊。生命 +50'), spring2=_tr("BATHING PERMITTED. BEARS HAVE PRIORITY. There is a bear.", '准许下水。熊优先。熊来了。'),
    bell1=_tr("The bell hangs just inside the window, green with age. You push it. It swings, and says nothing at all. Somebody has taken out the clapper.", '钟就挂在窗户里头，锈得发绿。你们推了一把，它晃了起来，一点声音都没有。有人把钟舌拿走了。'),
    bell2=_tr("You hang the clapper in the bell, and pull.\n\nIt is not a loud bell. It was never meant for more than one valley. But the ice takes the note and carries it out to the shore, and the snow lets it lie there, and for a while the whole white bowl hums like a glass.\n\nIn the south, one after another, in a village of which you can see only the chimneys, lights go out.", '你们把钟舌挂好，拉动了绳子。\n\n这钟声音不大，本来也只是给一个山谷敲的。可冰面接住了那个音，把它送到岸边，雪又让它停在那儿。有好一会儿，整个雪白的盆地都在嗡嗡地响，像一只玻璃杯。\n\n南边有个村子，你们只看得见烟囱。那儿的灯，一盏接一盏地灭了。'),
    bell3=_tr("It rings, softly. It has nothing urgent to say any more.", '钟轻轻响了一声。它已经没有什么要紧话要说了。'),
    kn1=_tr("His mouth is open; the ice caught him in the middle of a sentence. On the outside somebody has scratched what he was saying, for the record: '...AND WHATEVER YOU DO, NEVER...' It would take more than a campfire to hear the end of it.", '他张着嘴，话说到一半就冻住了。有人在冰外头把他说的话刻了下来，留个记录：“……还有，千万千万别……”想听后半句，一堆营火可不够。'),
    kn2=_tr("You lay the ember stone at the foot of the ice. It does not hurry. By and by there is a drip, and then a great many, and then a crack like a door. A knight in very old armour takes one step forward, lifts one finger, and draws the breath he has been saving for sixty years.", '你们把余火石放在冰块脚下。它一点也不着急。慢慢地，滴下来一滴水，接着是好多滴，然后啪的一声，像一扇门开了。一位穿着老旧盔甲的骑士往前迈了一步，竖起一根手指，吸足了那口攒了六十年的气。'), kn3=_tr("A puddle, and two dry footprints in the middle of it.", '一摊水，中间有两个干脚印。'),
    down='evt.MoveToMap(0, 1840, 0, 0, 0, 0, 0, 1, "sunken_cloister.blv")')
open(M + 'scripts/white.lua', 'w', encoding='utf-8').write(_white)
# ---------------------------------------------------------------- the journal
_k = '{150226, 150179, 150182}, {150227, 150206, 150207}'; assert _lua.count(_k) == 1; _lua = _lua.replace(_k, _k + ', {150242, 150214, 150216}, {150243, 150218, 150241}, {150244, 150232, 150235}')
dump('tables/npc_topics.yml', _tp); dump('tables/npc_topic_slots.yml', _sl); open(M + 'scripts/camp.lua', 'w', encoding='utf-8').write(_lua)
_q = yaml.safe_load(open(M + 'tables/quests.yml', encoding='utf-8'))
for _n, _e, _z in ((150242, "Fetch Mogga, the cook of Stonefoot, a glowing stone out of the crater of Old Grumbler, the black mountain in the south-east of the Red Gorge.", '给石脚寨的厨子莫佳取一块发光的石头，就在赤峡东南那座黑山老咕噜的火山口里。'),
                   (150243, "Rowan cannot bear the sawmill in the south-west of the Rosewood. Make Foreman Grist stop, one way or another, and tell her.", '罗恩受不了红林西南边的锯木厂。想办法让工头格里斯特停工，然后告诉她。'),
                   (150244, "The lodgers of the Last Candle, in the drowned village of the White Reach, cannot go to bed before the bell rings on the lake. The bell has lost its clapper. Ring it, and tell Bess.", '雪原那个埋在雪里的村子有家店，叫最后一支蜡烛。湖上的钟没响，住客们就不能上床睡觉，可那口钟丢了钟舌。把钟敲响，再告诉贝丝。')): _q.append({'number': _n, 'text': zh(_e, _z)})
dump('tables/quests.yml', _q)

# ================================================================ the Sunken Cloister
_clo = '''-- The Sunken Cloister (written by lands_talk.py): three things to read, and watchmen who put to bed whoever stands still.
local on, set = evt.HasQuestBit, evt.SetQuestBit
local function all(xp) evt.ForPlayer(Players.All); AddValue(Experience, xp); evt.ForPlayer(Players.Current) end
local texts = {%(t1)s, %(t2)s, %(t3)s}
function clo_read(k)
    evt.SimpleMessage(texts[k])
    if mod.get("word" .. k, 0) == 0 then mod.set("word" .. k, 1); all(400) end
    if not on(150196) and mod.get("word1", 0) + mod.get("word2", 0) + mod.get("word3", 0) == 3 then set(150196); all(1500); evt.StatusText(%(word)s, 9) end
end
local lx, ly, still = 0, 0, 0
RegisterMapTimerEvent(5301, 30, function()
    if on(150196) and on(150175) then return end
    local x, y, z = evt.GetPartyPosition()
    if x == lx and y == ly and math.abs(x) < 740 and math.abs(y) < 740 and z < -560 then still = still + 1 else still = 0 end
    lx, ly = x, y
    if still == 5 then evt.StatusText(%(w1)s, 4)
    elseif still == 9 then evt.StatusText(%(w2)s, 4)
    elseif still >= 13 then
        still = 0; if not on(150245) then all(500) end
        set(150245); evt.ForPlayer(Players.All); AddValue(CurrentHealth, 40); evt.ForPlayer(Players.Current)
        evt.MoveToMap(1310, 130, -640, 1024); evt.StatusText(%(bed)s, 10)
    end
end)
''' % dict(t1=_tr("'...at dusk the watchmen count us in at the door, as I taught them, so that nobody is left out in the snow. They are good stone and they take it very seriously. If a brother stands about in the walks after dark they think he is lost, and carry him to bed; twice this week they have carried me.\\n\\nWhen the count is full I tell them so. Then I say the other thing, and they sleep. They cannot sleep before I say it. I must remember to teach it to somebody else, in case...'\\n\\nThe rest of the page is about cabbages.", '“……天黑的时候，守夜人在门口数我们进来，是我教它们的，免得有谁给关在雪地里。它们是好石头，干活认真得很。哪位兄弟天黑以后还在回廊里站着，它们就当他迷路了，抱起来送上床。这个礼拜，光我就给抱回去两次。\\n\\n人数齐了，我就告诉它们一声，再说另外那一句，它们就睡了。我不说，它们睡不着。得记着把这话教给别人，万一……”\\n\\n这一页剩下的都在讲卷心菜。'),
    t2=_tr("Along the back of the chair, where the abbot's head would rub it, runs a line of brass letters, bright in the middle and green at the ends. It is what he said every evening before anybody might leave the table:\\n\\nALL ARE IN.", '椅背上有一行铜字，正好在院长后脑勺蹭得到的地方，中间磨得发亮，两头长满了绿锈。每天晚上，他说了这句话，大家才能离开饭桌：\\n\\n人都齐了。'),
    t3=_tr("The blanket is folded back, and nobody has ever got in. A small dent in the pillow, not the shape of a head: the shape of a cat.\\n\\nOver the bed, low down, where a tall man had to stoop to write it, are two words. The other three hundred and twelve beds have the same two words, in the same hand:\\n\\nGOOD NIGHT.", '被子掀开着，从来没人躺进去过。枕头上有个小小的坑，不是人脑袋的形状，是猫的形状。\\n\\n床头低低地写着两个字，高个子的人得弯下腰才写得到。另外三百一十二张床上，也有同一个人写的同样两个字：\\n\\n晚安。'),
    word=_tr("All are in. Good night. So that is the whole of it: not a spell, only manners. Tell Corvin, or say it to the watchmen yourselves.", '人都齐了，晚安。原来就这么一句，不是什么咒语，只是礼貌。去告诉科文，或者自己去跟守夜人说。'),
    w1=_tr("Somewhere behind you, stone turns on stone. 'Three hundred and eleven,' says a voice like a cellar door.", '身后不知哪儿，石头磨着石头响。“三百一十一。”一个像地窖门似的声音说。'), w2=_tr("'Three hundred and twelve.' It is much nearer. You have stopped walking.", '“三百一十二。”近多了。你们站着没动。'),
    bed=_tr("You are lifted, quite gently, under the arms. A door, a dark room, a blanket up to the chin. Something the weight of a horse goes away on tiptoe. You have been put to bed.", '有人轻轻托着你们的胳肢窝，把你们抱了起来。一扇门，一间黑屋子，被子一直盖到下巴。一个跟马一样重的东西轻手轻脚地走开了。有人送你们上床睡觉了。'))
open(M + 'scripts/cloister.lua', 'w', encoding='utf-8').write(_clo)
# ================================================================ the Dragons' Hoard
_hoa = '''-- The Dragons' Hoard (written by lands_talk.py): gold rings when it is stepped on, and somebody is a light sleeper.
local on, set = evt.HasQuestBit, evt.SetQuestBit
local function show(group, yes) evt.SetMonGroupBit(group, MonsterBits.Invisible, yes and 0 or 1) end
local function all(xp) evt.ForPlayer(Players.All); AddValue(Experience, xp); evt.ForPlayer(Players.Current) end
local coins = {%(coins)s}
local noise, inside, quiet = 0, {}, 0
function hoard_boots()
    if mod.get("boots", 0) == 0 then mod.set("boots", 1); evt.SimpleMessage(%(boots1)s) else evt.StatusText(%(boots2)s, 6) end
end
function hoard_paper()
    if evt.HasItemAnywhere(14153) or on(150177) then evt.StatusText(%(paper2)s, 6) return end
    evt.GiveItem(14153); set(150247); all(1000); evt.SimpleMessage(%(paper1)s)
end
RegisterMapOnLoadEvent(5300, nil, function() show(1, not on(150182)) end)
RegisterMapTimerEvent(5301, 15, function()
    if on(150247) or on(150182) then return end
    local x, y = evt.GetPartyPosition(); local r = mod.get("boots", 0) == 1 and 105 or 170; local rang = false
    for i, c in ipairs(coins) do
        local d = (x - c[1]) * (x - c[1]) + (y - c[2]) * (y - c[2]) < r * r
        if d and not inside[i] then noise = noise + (mod.get("boots", 0) == 1 and 1 or 2); rang = true end
        inside[i] = d
    end
    if rang then
        quiet = 0
        if noise >= 6 then
            noise = 0; inside = {}; evt.MoveToMap(-9300, 2048, 910, 0, 0, 0, 0, 0, "gateway.odm"); evt.StatusText(%(out)s, 10)
        elseif noise >= 4 then evt.StatusText(%(n2)s, 5) else evt.StatusText(%(n1)s, 4) end
    else
        quiet = quiet + 1; if quiet >= 24 and noise > 0 then quiet = 0; noise = noise - 1 end
    end
end)
''' % dict(coins=', '.join('{%d, %d}' % c[:2] for c in ((-1500, 960), (-1240, 760), (-1700, 700), (-1420, 420), (-1120, 300), (-1900, 480), (-1560, 120), (-1300, -120), (-2240, 620), (-1500, -420), (-2380, -520), (-2600, 420), (-1840, -700), (-1050, 1660), (-1350, 1450))),
    boots1=_tr("Forty armies have been here, and every one of them read the board. Boots of leather, boots of iron, boots with spurs, one pair of slippers. They stand in rows, by lords. None of them were ever fetched again; it is hard to be proud in your socks.\\n\\nYou take yours off and put them at the end of a row. (Your steps are quieter now.)", '四十支军队来过这儿，每一支都读过那块牌子。皮靴，铁靴，带马刺的靴子，还有一双拖鞋，按领主一排排摆得整整齐齐。没有一双有人回来取过。穿着袜子，是很难神气起来的。\\n\\n你们把自己的也脱了，摆在一排的末尾。（现在脚步声轻多了。）'), boots2=_tr("Forty rows, and yours.", '四十排，外加你们的。'),
    paper1=_tr("The cup is heavy; you lift it with two hands and set it down without a sound. The paper comes free.\\n\\nIt is then that you notice there is no breathing any more. An eye the size of a cartwheel is open, quite near, and has been for some time.\\n\\n'You took your boots off,' says the dragon, very quietly. 'Nobody ever does. Do not wake him; he worked late.' She looks at the paper in your hand as one looks at an old picture of a bad summer. 'Can you READ?'", '金杯很沉，你们用两只手捧起来，一点声音都没出，放到了一边。纸抽出来了。\\n\\n这时候你们才发觉，喘气声没了。很近的地方睁着一只眼睛，有车轮那么大，已经看了你们好一会儿。\\n\\n“你们脱了靴子。”那条龙压低了声音说，“从来没人脱过。别吵醒他，他干活干到很晚。”她看着你们手里的纸，就像看着某个糟糕夏天留下来的旧东西。“你们识字吗？”'), paper2=_tr("A gold cup, and a clean square in the dust under it.", '一只金杯，底下的灰里有一块干干净净的方印子。'),
    n1=_tr("Clink. A coin rolls, thinks about it, and lies down.", '叮。一枚金币滚了滚，想了想，躺下了。'), n2=_tr("CLINK. The breathing stops. You stop. By and by the breathing goes on. One more like that will not be forgiven.", '叮当！喘气声停了。你们也停了。过了好一会儿，喘气声又响了起来。再来一下，可就不客气了。'),
    out=_tr("There is a warm wind, and then you are outside on the ledge. You do not remember the part in between. You have no eyebrows. In the cave, somebody turns over.", '一阵热风吹来，等回过神，你们已经站在外头的崖边了。中间的事一点也想不起来。你们的眉毛都没了。洞里头，有谁翻了个身。'))
open(M + 'scripts/hoard.lua', 'w', encoding='utf-8').write(_hoa)
_lua = open(M + 'scripts/camp.lua', encoding='utf-8').read(); _lua = _lua.replace('topic(61396, "The contract", {\n', 'topic(61396, "The contract", {\n' + _stage([], [150247], 'Put it back, please. The cup, too. It rings.', '请放回去。杯子也放回去，它会响。')); open(M + 'scripts/camp.lua', 'w', encoding='utf-8').write(_lua)
_g = open(M + 'scripts/gate.lua', encoding='utf-8').read() + """function gate_cave()
    if not on(150176) and not on(150182) then evt.StatusText(%s, 7) return end
    evt.MoveToMap(1960, 40, 0, 1024, 0, 0, 0, 1, "dragon_hoard.blv")
end
""" % _tr("Warm air comes out of the dark, and stops, and goes in again. Perhaps it would be wise to ask the mayor first.", '黑暗里吹出一股热气，停一停，又吸了回去。也许还是先去问问镇长比较好。'); open(M + 'scripts/gate.lua', 'w', encoding='utf-8').write(_g)
