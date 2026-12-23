# Chapter 2, exec'd by port400.py: the people of Gateway (topics in scripts/camp.lua) and the map's own script (scripts/gate.lua).
_tp = yaml.safe_load(open(M + 'tables/npc_topics.yml', encoding='utf-8')); _sl = yaml.safe_load(open(M + 'tables/npc_topic_slots.yml', encoding='utf-8')); _lua = open(M + 'scripts/camp.lua', encoding='utf-8').read()
def _tr(e, z): zh(e, z); return ltr(e)
# ---------------------------------------------------------------- Lord Ironfist sends them, and hears of it
# the end of chapter one is told once (150228); after that his orders are chapter two's
_k = 'req = {150065}, forb = {}, take = 0, takeall = 0, gold = 0, xp = 0, item = 0, set = {}, clear = {}, ending = "first_year"'; assert _lua.count(_k) == 1
_lua = _lua.replace(_k, _k.replace('forb = {}', 'forb = {150228}').replace('set = {}', 'set = {150228}'))
_first(61208, 'Your orders', [
    ([150183], [], "The town is ours, and it is still laughing at us. I can live with that. My clerk says the other three have gone to the coast, and that there are islands. I had hoped for a quiet year.",
     '镇子归我们了，镇上的人还在笑话我们，这我受得了。书记说，那三家都往海边去了，还说外头有的是岛。我本来指望今年能清静清静。'),
    ([150182], [150183], "Without a siege? Without losing a single man? The knights are bitterly disappointed. ...And a dragon said thank you. To you. I shall not put that in the letter to my cousin; he would only want one. Sit, all of you. Gateway flies my banner because you asked it nicely, and that is not a sentence I expected to dictate. Here. You have earned it, and I have a wall to pay for.",
     '没围城？一个人都没折？骑士们可失望坏了。……还有条龙跟你们道了谢。这事我可不能写进给表兄的信里，他听了准会也想要一条。都坐下。门户镇挂上了我的旗，是因为你们好好地跟人家商量了一回，这种话我还真没想到会从自己嘴里说出来。拿着，这是你们应得的。我还得留点钱付那道墙的工钱。',
     dict(gold=4000, xp=4000, set=[150183], clear=[150170], more=' ending = "gateway",')),
    ([150170], [150182], "Well? Whose flag is it? ...Nobody's? Then why are you standing here? West, over the saddle. Sir Gallant is on the road down to the town. You will know him by the wall.",
     '怎么样，挂的是谁的旗？……谁的都不是？那你们站这儿干什么。往西，翻过山鞍。加兰特爵士就守在下山进镇的路上，看见墙就看见他了。'),
    ([150228], [150170, 150182], "You told me of a town with a wall round it and a dragon over it, in the middle of the island. It flies no flag. A town without a flag is an untidy thing. Go west over the saddle; it is a day's walk. Sir Gallant has gone ahead with six men, and I am told he has already begun a wall. Do not take the town. Look at it. Then tell me how one might take it politely.",
     '你们说过，岛中间有座带城墙的镇子，上头还盘着龙，一面旗都没挂。镇子不挂旗，看着就不像话。你们往西翻过山鞍，走一天就到。加兰特爵士带了六个人先过去了，听说墙都已经砌上了。别去打那座镇子，先看看。看完再告诉我，要怎么拿下它才算体面。', dict(set=[150170]))])
# ---------------------------------------------------------------- Sir Gallant at the picket
_topic(7145, 61371, 'The lie of the land', '这一带的形势', [
    ([150182], [], "They came out of the gate and shook my hand. A baker shook my hand. I had drawn up four plans for the assault, with coloured inks.", '他们从镇门里出来跟我握手，有个面包师也跟我握了手。我可是画了四套攻城方案，还上了颜色的。'),
    ([150170], [150171], "There you are. Four roads come down to that town, and at the end of every one of them sits a lord. We are this one. Lord Slayer has the gorges in the south: you can smell him. Lady Lamanda has the red woods in the north, and Lord Alamar the snow in the west, and he is welcome to it. Nobody moves, because of what sleeps on the crag behind the town. Go in as travellers. Helmets off. Ask for the mayor; she stands by the flagpole and she misses nothing.",
     '你们可算来了。下山进镇的路有四条，每条路的尽头都坐着一位领主。这一条是我们的。南边的峡谷归斯雷尔领主，闻着味儿就能找到。北边的红林归拉曼达女士，西边的雪原归阿拉马领主，那地方谁爱要谁要。谁也不敢动，因为镇子后头那座崖上睡着东西。你们扮成过路的进去，头盔摘了。去找镇长，她就守在旗杆边上，什么都瞒不过她。', dict(set=[150171])),
    ([], [150170], "My lord has not sent you yet? Then you have not seen me. I have not seen this wall, either.", '领主大人还没派你们来？那你们就当没见过我。这墙我也没见过。'),
    ([150171], [], "The mayor stands by the flagpole, in the middle of the town. Down the road and through the gate. And if anyone asks: we are here for the air.", '镇长就在镇子中间的旗杆边上，顺着路下去，进了镇门就是。有人问起来，就说我们是来换换空气的。')])
_topic(7145, 61372, 'The other three', '另外三家', [([150171], [150182], "Slayer's people came to dinner and stayed. Lamanda's people sing at night, and in the morning one's boots are gone. Alamar's people do not come out at all. They have built seven storeys of a tower without anybody touching a stone. I have asked my men to build faster. They said something about hands.",
    '斯雷尔的人去镇上赴宴，然后就没走。拉曼达的人夜里唱歌，天一亮靴子就不见了。阿拉马的人干脆不露面，塔倒是起了七层，石头还没人碰过。我叫手下的人也砌快点，他们回了我一句，大意是手只有两只。')])
_topic(7145, 61378, 'The banner', '那面旗', [([150178, 150179], [150181], "It goes up by hand, from the pole, after dark. That was the mayor's condition. And stand by it, whatever comes. I will hold the road here, so that nobody takes you from behind.", '天黑以后，在旗杆那儿亲手升上去，这是镇长的条件。升完就守在边上，不管来的是谁。我在这儿把路口守住，没人能从背后摸上来。'),
    ([150178], [150179], "The mayor will let us raise it? Ours? ...Forgive me, there is something in my eye. Here. Blue and gold, ironed this morning, and yesterday morning, and every morning since we came. Raise it at the pole when it is dark, and not before: the other three watch the town by day.", '镇长肯让我们升旗？升我们的？……失礼了，眼睛里进了东西。给，蓝底金纹，今天早上刚烫过，昨天早上也烫过，来了以后我天天早上都烫。天黑了再去旗杆那儿升，别提前。白天那三家都盯着镇子呢。', dict(item=14154, set=[150179]))])
# ---------------------------------------------------------------- the mayor
_topic(7144, 61373, 'The town', '这座镇子', [
    ([150182], [], "Under Lord Ironfist. I have had the sign painted. The painter asked whether he should leave room underneath. I said a little.", '归艾恩法斯特领主。牌子已经叫人漆好了。漆匠问我下面要不要留点空，我说留一点吧。'),
    ([150171], [150172], "Welcome to Gateway. Whose people are you? ...No, do not tell me. If you tell me, I have to write it down. Every lord who falls out of a hole in the air comes here sooner or later. He builds one house, he raises one flag, and he is gone by winter. You may have noticed the houses. Nobody can say what kind of town we are. The scribes have a word for it. In their books we are down as RANDOM.\n\nThis season there are four of you at once, and three have sent us gifts. Lord Slayer sent dinner guests. Lady Lamanda sent sprites. Lord Alamar sent stone watchmen. That was nineteen days ago. The guests will not go home, nothing stays where we put it, and last night the watchmen counted us. Twice. Rid me of the three gifts without starting a war, and we can talk about the flag.",
     '欢迎来到门户镇。你们是谁家的人？……算了，别告诉我，你们一说，我就得登记。凡是从天上那个洞里掉出来的领主，早晚都要到这儿来，盖一栋房子，升一面旗，不到冬天就没影了。那些房子你们大概也看见了。我们这儿到底算哪一族的城，谁也说不清。抄写员倒是有个说法，册子上写的是：随机。\n\n这一季一下子来了四家，有三家给我们送了礼。斯雷尔领主送来一桌客人，拉曼达女士送来一群小精灵，阿拉马领主送来几个石头守夜人。这都是十九天前的事了。客人不肯走，东西放哪儿丢哪儿，昨天夜里守夜人还把我们全镇点了一遍名，点了两遍。你们要是能把这三份礼打发走，又不惹出仗来，旗的事就好商量。', dict(set=[150172])),
    ([], [150171], "Travellers? Mind the ogres. If you have business with me, somebody on one of the four roads will have told you what it is.", '过路的？当心那几个食人魔。要是找我有正事，那四条路上总该有人跟你们交代过。'),
    ([], [], "Nobody has ever taken this town. A good many have been lent it.", '从来没人打下过这座镇子。借去用的倒是不少。')])
_topic(7144, 61374, 'The three gifts', '三份礼物', [
    ([150173, 150174, 150175], [], "The benches are empty, my spoons are back in the drawer, and I slept the whole night without being counted. I had forgotten how loud it is when it is quiet.", '长凳空出来了，勺子都回到了抽屉里，昨天一整夜也没人来点我的名。安静下来原来是这么个动静，我都忘了。'),
    ([150172], [150173], "The guests are at the long tables, there by the well. Their captain is called Bruna. She has explained to me that they leave when somebody beats them. We are bakers.", '客人就坐在井边那几张长桌上，领头的叫布鲁娜。她跟我讲过，谁赢了她们，她们就走。可我们都是烤面包的。'),
    ([150172], [150174], "Four spoons, a door handle, the left half of a ladder. Ask the druids in the Rosewood, a day up the north road. Lady Lamanda's woman there is called Rowan. You will find her under the tree. You will know which tree.", '四把勺子，一个门把手，半架梯子，左边那半。去红林问问德鲁伊吧，顺着北路走一天。拉曼达女士的人在那儿，叫罗恩，就在树底下。是哪棵树，到了你们就知道了。'),
    ([150172], [150175], "They stand on our wall all day like honest stone. At night they come down and count. The apprentice who brought them sits at the foot of his master's tower, out in the White Reach, a day up the west road. He is called Corvin, and he has stopped answering my letters.", '它们白天老老实实站在墙头，跟石头没两样，一到夜里就下来点名。送它们来的那个学徒在雪原上，守着他师父的塔，顺着西路走一天就到，叫科文。我写信给他，他已经不回了。')])
_topic(7144, 61375, 'The dragons', '那两条龙', [
    ([150182], [], "There was one egg-shaped dent left in the gold, and a note. It says: MIND THE FLAG.", '金子堆里只剩下一个蛋形的坑，还有一张纸条，上面写着：看好你们的旗。'),
    ([150177], [], "It says that? Three hundred years we have paid them to stay, and every time a flag went up we took it down again in the night, for fear they would leave. And they were only waiting for one to stay up? ...Go and see your lord's man about a banner. I would like to be there when I explain this to the council.", '上头真是这么写的？三百年了，我们年年掏钱留着它们。每回有人升了旗，我们都趁夜给降下来，就怕它们走。闹了半天，它们一直在等一面不会降下来的旗？……去找你们领主的人要旗吧。等我跟议事会说这事的时候，我倒真想看看他们的脸色。'),
    ([150173, 150174, 150175], [150176], "They are why nobody attacks us. There is a contract, three hundred years old. Our copy was eaten by goats, and nobody alive has read it. We know only this much: on the last day of every month we carry gold up the path, and no army has ever got past the marsh. If we are to raise a flag and leave it up, I must know what the paper says. Theirs is in the cave, at the very back, on the gold. They sleep. Do not fight them. I mean that kindly. Take your boots off.",
     '没人敢来打我们，就是因为它们。我们跟它们有份契约，三百年了。我们那份给山羊吃了，如今活着的人谁也没读过。只知道每月最后一天，得把金子抬到山路上去，这么多年，也没有一支军队过得了沼泽。真要把旗升上去，再不降下来，我得先弄清楚那张纸上写了什么。它们那份在洞里，最里头，金子堆上。它们在睡觉。千万别跟它们打，我这是为你们好。进去把靴子脱了。', dict(set=[150176])),
    ([150176], [150177], "The path starts outside the west gate and goes round the south side of the crag. Take your boots off. And whatever you step on, do not let it be gold.", '出西门就是山路，从崖南边绕上去。靴子脱了。还有，踩什么都行，千万别踩着金子。'),
    ([], [], "They are asleep. They have been asleep all my life. We are rather proud of them.", '在睡觉呢。我活了大半辈子，它们就睡了大半辈子。我们还挺为它们骄傲的。')])
_topic(7144, 61376, 'The flag', '升旗的事', [
    ([150182], [], "It is still up. I look every morning. I cannot help it.", '还挂着呢。我每天早上都要看一眼，改不了了。'),
    ([150181], [150182], "Listen. ...No, that is all. Nothing. Wait for the light.", '你们听。……没了，就是没动静了。等天亮吧。'),
    ([150178], [150181], "One flag, and it stays. Whoever raises it stands by it until morning, because the others will come. They always come, on the first night. I will have the children in the lighthouse. It was bound to be useful for something.", '升一面旗，升上去就不许降下来。谁升的，谁就得在边上守到天亮，因为别人会来。头一天夜里，他们总是要来的。孩子们我都送到灯塔里去，那塔总算派上用场了。'),
    ([150172], [150178], "First the gifts. Then the dragons. Then we will see.", '先说礼物，再说龙，然后再看。')])
_topic(7144, 61377, 'The houses', '那些房子', [([], [], "A desert lord, a volcano lord, one who had never seen the sun, and two sisters from a swamp. The round house came on wheels. My grandmother remembered a gentleman who built nothing at all and stood in the square asking everybody which month it was. When she told him, he said: that is a pity, and rode off.",
    '有从沙漠来的，有从火山来的，有一位一辈子没见过太阳，还有一对沼泽来的姐妹。圆屋子是装着轮子拉来的。我祖母还记得有位先生，什么都没盖，就站在广场上见人便问今天是几月。我祖母告诉了他，他说：“那可惜了。”骑上马就走了。')])
# ---------------------------------------------------------------- Bruna, Lord Slayer's captain
_topic(7148, 61380, 'The feast', '这桌酒席', [
    ([150189], [], "You came to see us off? No. You came to eat. Sit. There is a leg left on this one.", '来送我们的？不对，是来蹭饭的。坐吧，这只还剩一条腿。'),
    ([150190], [], "We are gone. You said so yourselves, in front of everybody.", '我们走了呀。这话是你们自己当着大伙儿的面说的。'),
    ([150172], [150185], "They invited us to dinner. It is still dinner. Where I come from, a guest stays until somebody at the table beats him; anything else is an insult to the cook. Nineteen days, and these people have not so much as wrestled us. ...You? Good. Three games: the stone, the run and the ring. Win two, and I will take my people home and say thank you. The stone, the run and the ring are at home, in Stonefoot, a day down the south road. Udo keeps the games. He has eaten.",
     '他们请我们吃晚饭，这不还没吃完嘛。在我们那儿，做客的得等席上有人赢了他才能走，不然就是瞧不起厨子。都十九天了，这帮人连个跟我们摔跤的都没有。……你们？好啊。比三样：举石头、跑一圈、下场子打。赢两样，我就带人回去，还跟他们道声谢。这三样都在我们老家石脚寨，顺着南路走一天。比试归乌多管，他吃过饭了。', dict(set=[150185])),
    ([], [150172], "Eat or fight. Those are the two kinds of people. Come back when you know which.", '要么吃，要么打，世上就这两种人。想好了自己是哪种再来。'),
    ([150185], [150173], "Two out of three. At Stonefoot, in the Red Gorge, down the south road. Udo keeps the games.", '三样赢两样。去赤峡的石脚寨，顺着南路下去。比试归乌多管。')])
_lua += """RegisterGlobalEvent(61379, "The run", function()
    if on(150187) then evt.SetMessage(%s) return end
    evt.SetQuestBit(150199)
    mod.set("run_at", evt.CurrentGameMinutes()); mod.set("run_leg", 0)
    evt.SetMessage(%s)
end)
RegisterCanShowTopic(61379, function() return on(150185) and not on(150173) end)
""" % (_tr("You ran it. Udo saw. Do not run it again, the others get ideas.", '你们跑过了，乌多看见了。别再跑了，别人看了也会想跑的。'),
       _tr("Down to the river. Down the river. Up the red stair and home along the top. There is a skull on a pole at every corner, five of them; touch them all, and the last one is here. Udo eats while you run. When the bone is clean, you are late. RUN!", '先下到河边，顺着河往下跑，再从红石坡爬上来，沿崖顶跑回家。每个拐角都插着一根骷髅杆，一共五根，全摸到，最后一根就在这儿。你们跑，乌多啃骨头。骨头啃干净了还没回来，就算迟到。跑！'))
_tp.append({'number': 61379, 'title': zh('The run', '跑一圈'), 'text': 0}); _sl.append({'target': 'engine:npc/7154', 'topics': 61379})
_lua += """local function won() return (on(150186) and 1 or 0) + (on(150187) and 1 or 0) + (on(150188) and 1 or 0) end
local function bruna(number, title, set, text, xp, gold)
    RegisterCanShowTopic(number, function() return on(150185) and not on(150173) and won() >= 2 end)
    RegisterGlobalEvent(number, title, function()
        evt.SetQuestBit(set); evt.SetQuestBit(150173); evt.ForPlayer(Players.All); AddValue(Experience, xp); evt.ForPlayer(Players.Current)
        if gold > 0 then AddValue(Gold, gold) end
        evt.SetMessage(text)
    end)
end
bruna(61382, "We call it a draw", 150189, %s, 1500, 0)
bruna(61383, "You lost. Now get out", 150190, %s, 1500, 1200)
""" % (_tr("A draw. ...You won two, and everybody saw it, and you say a draw. Lord Slayer has never once said a draw. He laughs, and then he sits on the loser. Up! Up, all of you, and carry your own plates in. Listen: one night somebody will want that flagpole very badly. If it comes to that, blow a horn, or shout, or drop something heavy. I will hear it.", '平手。……你们赢了两样，谁都看见了，你们却说是平手。斯雷尔领主这辈子没说过一回平手，他只会哈哈大笑，然后一屁股坐在输的人身上。起来！都起来，自己的盘子自己端进去。听着，早晚有一天夜里，会有人眼红那根旗杆。真到了那时候，你们吹个号，喊一嗓子，砸个重东西也行，我听得见。'),
       _tr("Out. In front of my own people. Fair enough, you won. ...Take the purse; that was the stake, and I pay. But I have a long memory and a short road back.", '出去？当着我这么多弟兄的面。行，你们赢了。……钱袋拿着，那是赌注，我说话算话。不过我记性好得很，回来的路也近得很。'))
for _n, _t, _z in ((61382, 'We call it a draw', '就算平手吧'), (61383, 'You lost. Now get out', '你们输了，出去')): _tp.append({'number': _n, 'title': zh(_t, _z), 'text': 0}); _sl.append({'target': 'engine:npc/7148', 'topics': _n})
# ---------------------------------------------------------------- Rowan, of Lady Lamanda's people
_topic(7146, 61384, 'Your gift to the town', '送给镇上的礼物', [
    ([150193], [], "All seven, asleep in a heap. One of them is holding a door handle. I have not the heart.", '七个都在，睡成了一堆。有一个还抱着门把手，我不忍心拿开。'),
    ([150194], [], "They write to us. That is, they send leaves with teeth marks. The marks look happy.", '它们会给我们写信。其实就是寄些咬过的叶子来。看那牙印，过得挺高兴。'),
    ([150172], [150191], "A gift? We sent the town no gift. We lost seven sprites! They followed the brook out of the wood, they saw a town where every house is a different shape, and they never came home. The Lady knows nothing of it. If she hears that seven of hers are living in a well... Find them for us. They hide where there is a joke in it; they cannot help themselves. Catch one laughing and it will come out.",
     '礼物？我们没给镇上送过礼物，我们是丢了七个小精灵！它们顺着小溪溜出了林子，看见那座镇子，房子没有两栋是一样的，就再也没回来。这事女士还不知道。要是让她听说自家有七个住在井里……帮我们找找吧。它们专爱躲在好笑的地方，这毛病改不了。你们只要逮着它在笑，它就会出来。', dict(set=[150191])),
    ([], [150172], "Walk softly here. Some of the mushrooms are counting.", '在这儿走路轻一点。有几个蘑菇正在数数。'),
    ([150191], [150192], "Not all of them yet. I can feel it. My shoelaces are still tied together.", '还没找齐，我感觉得到。我的鞋带到现在还系在一起呢。')])
_rid = [("One is where four ropes go down to the same water.", '有一个，躲在四根绳子下同一口井的地方。'), ("One is where a lamp waits for a ship that will never come.", '有一个，躲在一盏灯等着一条永远不会来的船的地方。'),
        ("One is where the price is wrong and the spelling is worse.", '有一个，躲在价钱离谱、错字更离谱的地方。'), ("One hangs with nine fish and is the only one laughing.", '有一个跟九条鱼挂在一起，就它在笑。'),
        ("One is in a wall that nobody asked for.", '有一个，躲在没人叫人砌的墙里。'), ("One has the best view in the island, and a cushion.", '有一个占着全岛风景最好的位子，还带坐垫。'), ("One stands between two stones that say the same thing about each other.", '有一个，夹在两块互相说同一句话的石头中间。')]
_lua += """local riddle = {%s}
RegisterCanShowTopic(61385, function() return on(150191) and not on(150192) end)
RegisterGlobalEvent(61385, "Where do they hide?", function()
    local list = {}
    for k = 1, 7 do if mod.get("sprite" .. k, 0) == 0 then list[#list + 1] = riddle[k] end end
    if #list == 0 then evt.SetQuestBit(150192) return end
    local n = mod.get("riddle", 0) %% #list + 1
    mod.set("riddle", n)
    evt.SetMessage(list[n])
end)
local function rowan(number, title, set, text, xp, item)
    RegisterCanShowTopic(number, function() return on(150192) and not on(150174) end)
    RegisterGlobalEvent(number, title, function()
        evt.SetQuestBit(set); evt.SetQuestBit(150174); evt.ForPlayer(Players.All); AddValue(Experience, xp); evt.ForPlayer(Players.Current)
        if item > 0 then evt.GiveItem(item) end
        evt.SetMessage(text)
    end)
end
rowan(61386, "They are ready to go home", 150193, %s, 1500, 0)
rowan(61387, "They want to stay in the town", 150194, %s, 1500, 14146)
""" % (', '.join(_tr(a, b) for a, b in _rid),
       _tr("Six, seven. Seven! And every one of them sticky. Thank you. The Lady will never know, and I shall remember it, which is worth more: the Lady forgets kindnesses, she has so many done to her. If you are ever in trouble at night, look for a light that is the wrong colour.", '六个，七个。七个！个个身上都黏糊糊的。谢谢你们。女士永远不会知道这事，我会记着，这可比她记着管用。对她好的人太多，她转头就忘。你们哪天夜里要是遇上麻烦，就找找看，哪儿有一点颜色不对的光。'),
       _tr("Stay? There? ...They asked for that themselves? And the children leave milk out? Hm. I cannot tell the Lady that seven of hers have moved into a town, so I shall have to tell her that they were stolen, and she will send somebody. I am sorry. Take this. It was in the pocket of the smallest one, and she says it is for you.", '留下？留在那儿？……是它们自己要求的？孩子们还给它们留牛奶？嗯。我总不能跟女士说，她家有七个搬到镇上去住了，只好说是叫人偷走了。到时候她会派人来的，对不住了。这个你们拿着，是从最小的那个口袋里找出来的，她说送给你们。'))
for _n, _t, _z in ((61385, 'Where do they hide?', '它们会躲在哪儿？'), (61386, 'They are ready to go home', '它们可以回家了'), (61387, 'They want to stay in the town', '它们想留在镇上')): _tp.append({'number': _n, 'title': zh(_t, _z), 'text': 0}); _sl.append({'target': 'engine:npc/7146', 'topics': _n})
# ---------------------------------------------------------------- Corvin, Lord Alamar's apprentice
_topic(7147, 61388, 'The stone watchmen', '石头守夜人', [
    ([150197], [], "They sleep. Real sleep. One of them snores, which I would have said was impossible for basalt.", '它们睡了，真睡着了。有一个还打呼噜。玄武岩会打呼噜，换作从前我是不信的。'),
    ([150198], [], "You said it to them yourselves? Just like that? My master wants to know who was behind it. I told him: manners.", '是你们自己跟它们说的？就那么说了？师父问我背后是谁指使的，我说是礼貌。'),
    ([150172], [150195], "I did not make them! I wish people would stop thanking me. My master said: send the town something impressive. There is an old cloister under the lake, the whole of it, and they were standing in it. I said walk, and they walked. I said guard the town, and they guard it. And at night they count. I never told them to count! Somebody told them that a very long time ago, and I cannot find the word that stops it. It must be written down in there. I would go myself, but they have started counting me.",
     '不是我造的！大家能不能别再谢我了。师父说，给镇上送点气派的东西。湖底下有座老回廊，整座都在冰底下，它们就站在里头。我说走，它们就走。我说守镇子，它们就守镇子。可一到夜里它们就点名。我可从来没叫它们点过名！这是很久很久以前别人吩咐的，怎么才能让它们停下来，我找不到那句话。肯定写在回廊里什么地方。我倒是想自己去，可它们已经开始点我的名了。', dict(set=[150195])),
    ([], [150172], "Please do not stand there. That one has not decided about you yet.", '请别站那儿。那一位还没想好该拿你们怎么办。'),
    ([150195], [150196], "The cloister is under the ice. The top of its bell tower sticks out in the middle of the lake; climb in at the window and go down. Look for whatever the monks used to say to them. And do not stand still in there. They think it means you are one of them.", '回廊就在冰底下。湖中间露着它钟楼的尖顶，从窗户钻进去，往下走。找找看，修士们当年都跟它们说什么。还有，在里头千万别站着不动，它们会当你是自己人。')])
_lua += """local function corvin(number, title, set, text, xp, gold)
    RegisterCanShowTopic(number, function() return on(150196) and not on(150175) end)
    RegisterGlobalEvent(number, title, function()
        evt.SetQuestBit(set); evt.SetQuestBit(150175); evt.ForPlayer(Players.All); AddValue(Experience, xp); evt.ForPlayer(Players.Current)
        if gold > 0 then AddValue(Gold, gold) end
        evt.SetMessage(text)
    end)
end
corvin(61389, "All are in. Good night.", 150197, %s, 2000, 0)
RegisterCanShowTopic(61390, function() return evt.HasItemAnywhere(14155) end)
RegisterGlobalEvent(61390, "A badge nobody guarded", function()
    RemoveItem(14155); evt.SetQuestBit(150209); AddValue(Gold, 1500)
    evt.SetMessage(%s)
end)
""" % (_tr("That is all? They were not guarding anything. They were putting people to bed. Every night they counted the monks in, and when the last one was home the abbot said good night, and they could rest. And then one night there was nobody left to say it. ...Three hundred years on duty because nobody said good night. I am going to tell them now, all of them, and I am going to say it properly. My master wants an army. He may have some nice clean statues. And if you should need a watchman once more: I think they would get up again, for you.", '就这样？它们不是在看守什么，是在哄人睡觉。每天夜里，它们数着修士一个个回来，等最后一个到了家，院长说一声晚安，它们就能歇了。后来有一天夜里，再也没人说这句话了。……就因为没人道一声晚安，它们站了三百年的岗。我这就去跟它们说，一个一个好好地说。师父想要一支军队，就给他几尊干干净净的石像吧。以后你们要是还用得着守夜的，我想，冲着你们，它们愿意再起来一回。'),
       _tr("Is that a real Fizbin? Unlucky from the first day to the last? Do you know how hard it is to test a lucky charm without one? Fifteen hundred. Please put it down over there. Further. Thank you.", '这是真的倒霉徽章？从头倒霉到尾的那种？没有它，好运符根本没法测试，你们知道有多难找吗？一千五。请放到那边去。再远一点。谢谢。'))
for _n, _t, _z in ((61389, 'All are in. Good night.', '人都齐了，晚安。'), (61390, 'A badge nobody guarded', '一枚没人看守的徽章')): _tp.append({'number': _n, 'title': zh(_t, _z), 'text': 0}); _sl.append({'target': 'engine:npc/7147', 'topics': _n})
# ---------------------------------------------------------------- Eel Nan, the troll, the Elder Dragon
_topic(7150, 61391, 'Eels', '鳝鱼', [
    ([150207], [], "Best catch since the flood. Here, no, have it. It is only soup, and it has only moved once.", '发大水以后就数这回逮得多。来，别客气，拿着。就是碗汤，才动过一回。'),
    ([150206, 150239], [150207], "Gone? All three? I heard it from here. It sounded like a bath being pulled out. Sit down, there is broth. There is always broth.", '没了？三个都没了？我在这儿就听见了，跟拔了澡盆塞子似的。坐，有汤。我这儿什么时候都有汤。', dict(xp=900, item=14156, set=[150207])),
    ([], [150206], "You are standing on my dinner. ...There, it has gone. Never mind. Three lumps of jelly have moved into the east water, and they eat eels. MY eels. They do not even chew. You have swords. I have a net and a bad knee.", '你们踩着我的晚饭了。……得，跑了，算了。东边水里新搬来三团烂泥怪，专吃鳝鱼，吃的还是我的鳝鱼！嚼都不嚼。你们有剑，我就一张网，外加一条坏腿。', dict(set=[150206])),
    ([150206], [150207], "The east water, below the road. They are green, and they are full.", '东边那片水，大路底下。绿的，撑得滚圆的就是。')])
_topic(7153, 61392, 'The toll', '过桥费', [
    ([150204], [], "You paid. Grumm remembers. Grumm remembers one thing at a time, and today it is you.", '你们付过了，格鲁姆记着呢。格鲁姆一次只能记一件事，今天记的就是你们。'),
    ([], [150204], "TOLL! This is a bridge, and Grumm is a troll. It is a good system. There was a goat here before you. The goat said, wait for my brother, he is fatter. Grumm waited three weeks. Now Grumm takes cash.", '过桥费！这是桥，格鲁姆是巨魔，规矩就是这样。你们前头来过一只山羊。山羊说，等我哥哥来吧，他比我肥。格鲁姆等了三个礼拜。现在格鲁姆只收现钱。')])
_lua += """RegisterCanShowTopic(61393, function() return not on(150204) end)
RegisterGlobalEvent(61393, "Pay fifty gold", function()
    if evt.GetGold() < 50 then evt.SetMessage(%s) return end
    SubtractValue(Gold, 50); evt.SetQuestBit(150204); evt.SetMessage(%s)
end)
RegisterCanShowTopic(61394, function() return not on(150204) end)
RegisterGlobalEvent(61394, "We are goats", function()
    local n = mod.get("goats", 0) + 1; mod.set("goats", n)
    if n == 1 then evt.SetMessage(%s) return end
    if evt.GetGold() < 4 then evt.SetMessage(%s) return end
    SubtractValue(Gold, 4); evt.SetQuestBit(150204); evt.ForPlayer(Players.All); AddValue(Experience, 200); evt.ForPlayer(Players.Current); evt.SetMessage(%s)
end)
""" % (_tr("That is not fifty. Grumm counted on both hands, and there were fingers left over.", '这不够五十。格鲁姆两只手都数了，手指头还有富余。'), _tr("Fifty! Heroes always pay fifty. Then they come back and pay fifty again, because they forget which side they left their horse on.", '五十！鹰雄都付五十。然后他们又回来付五十，因为忘了马拴在哪一头。'),
       _tr("Goats? Goats have beards. ...One of you has a beard. Say something in goat.", '山羊？山羊有胡子。……你们里头是有一个有胡子的。说句山羊话听听。'), _tr("Even goats must pay. One gold each.", '山羊也得付钱，一只一个金币。'),
       _tr("Baa. ...That was very good goat. One gold each. And tell your brother that Grumm is still waiting.", '咩。……这山羊话说得真地道。一只一个金币。跟你哥哥说一声，格鲁姆还等着呢。'))
for _n, _t, _z in ((61393, 'Pay fifty gold', '付五十金币'), (61394, 'We are goats', '我们是山羊')): _tp.append({'number': _n, 'title': zh(_t, _z), 'text': 0}); _sl.append({'target': 'engine:npc/7153', 'topics': _n})
_topic(7149, 61396, 'The contract', '契约', [([], [], "Read it aloud. I want to hear it once more in a voice that is not mine. ...'We, the undersigned dragons, shall guard this town and suffer no army to come near it, for the usual fee, until such day as a banner has flown over it from one dusk to the next.' You see? Until. It was to be for a summer. My mate had plans for the autumn. That was three hundred years ago.",
    '念出来，我想听别人的声音再念一遍。……“立约之龙自今日起守护此镇，不容任何军队靠近，酬劳照旧，至此镇之旗自一日黄昏飘扬至次日黄昏为止。”看见了吗？为止。本来说好只干一个夏天，我老伴秋天还有安排呢。那是三百年前的事了。', dict(set=[150177]))])
_topic(7149, 61397, 'Why did you never leave?', '你们怎么一直没走？', [([150177], [], "A dragon signs once. We watched them raise a flag, forty times. And every time, in the night, some fool crept out with a ladder and took it down again, and in the morning they brought us gold, and thanked us for staying. We are not allowed to talk to them; it is clause nine. You have come in here without shouting and without a sword in your hand. You may be the first people in this town who can read. Go and put a flag up. And for pity's sake, leave it up.",
    '龙签字只签一回。我们眼看着他们升旗，升了四十回。每回一到夜里，总有个傻瓜扛着梯子溜出来，把旗又降了下去。第二天早上他们就给我们送金子，感谢我们肯留下。我们又不能跟他们说话，第九条写着的。你们进来，没有大喊大叫，手里也没提着剑，大概是这镇上头一拨识字的人。去把旗升上去吧。求求你们，升上去就别再降下来了。', dict(set=[150178]))])
_topic(7149, 61398, 'And the gold?', '那这些金子呢？', [([150177], [], "Three hundred years of wages. Do you know what a dragon can buy in a town of bakers? We have had a great many rolls.", '三百年的工钱。你们知道一条龙在一镇子的面包师这儿能买什么吗？我们吃过很多很多面包卷。')])
_topic(7151, 61395, 'Thistle', '蓟花', [([], [], "We are not hiding. We are standing very still on purpose. You are It.", '我们没在躲，我们是故意站着不动的。该你们捉了。')])
dump('tables/npc_topics.yml', _tp); dump('tables/npc_topic_slots.yml', _sl); open(M + 'scripts/camp.lua', 'w', encoding='utf-8').write(_lua)
# ---------------------------------------------------------------- the journal
_q = yaml.safe_load(open(M + 'tables/quests.yml', encoding='utf-8'))
for _n, _e, _z in (
    (150170, "Lord Ironfist wants to know how to take the town in the middle of the island, politely. Go west over the saddle beyond the tarn, off the edge of the map, and find Sir Gallant on the road down to Gateway. When a flag flies there, tell Lord Ironfist.", '艾恩法斯特领主想知道，怎么才能体面地拿下岛中间那座镇子。翻过山湖西边的山鞍，一直往西走出地图，在通往门户镇的路上找加兰特爵士。等镇上升起了旗，再回来告诉艾恩法斯特领主。'),
    (150172, "Mayor Hazard of Gateway wants three gifts taken off her hands without a war: Lord Slayer's dinner guests in the square (Captain Bruna), Lady Lamanda's sprites (ask Rowan in the Rosewood, off the north edge of the valley) and Lord Alamar's stone watchmen (ask Corvin in the White Reach, off the west edge).", '门户镇的哈泽德镇长想打发掉三份礼物，又不想惹出仗来：斯雷尔领主的客人在广场上（找布鲁娜队长），拉曼达女士的小精灵（从山谷北边出去，到红林问罗恩），阿拉马领主的石头守夜人（从山谷西边出去，到雪原问科文）。'),
    (150185, "Beat Captain Bruna in two of three games. Udo keeps the games in Stonefoot, in the Red Gorge, a day down the south road: the stone, the ring and the run (five skulls on poles: the river, down the river, the red stair, the mesa, and home).", '跟布鲁娜队长比三样，赢两样。比试归乌多管，他在赤峡的石脚寨，顺着南路走一天。三样是举石头、下场子打、跑一圈（依次摸五根骷髅杆：河边、下游、红石坡、平顶山、寨子）。'),
    (150191, "Find the seven sprites that ran away from the Rosewood. They hide in the valley of Gateway where there is a joke in it. Rowan gives a riddle for each. Then return to her.", '找到从红林跑掉的七个小精灵。它们躲在门户谷里好笑的地方，罗恩会给每个都出一句谜语。找齐以后回去找她。'),
    (150195, "Go down through the bell tower in the frozen lake of the White Reach into the Sunken Cloister, and find the words the monks used to say to the stone watchmen. Then tell Corvin by the tower, or say them to the watchmen in the town yourselves.", '去雪原的冰湖，从钟楼钻进沉没的回廊，找到修士们当年对石头守夜人说的话。然后告诉塔边的科文，或者自己去镇上对守夜人说。'),
    (150176, "Creep into the dragons' cave on the crag behind Gateway without waking them, and read the contract that lies on the gold at the very back. Then tell the mayor.", '溜进门户镇背后崖上的龙巢，别吵醒它们，读一读最里头金子堆上的那份契约，然后告诉镇长。'),
    (150179, "Raise Lord Ironfist's banner on the flagpole of Gateway after dark, and hold the square until morning.", '天黑以后，在门户镇的旗杆上升起艾恩法斯特领主的旗，守住广场，直到天亮。'),
    (150206, "Rid Eel Nan of the three oozes in the east water of the marsh.", '替鳝婆婆除掉沼泽东边水里的三团烂泥怪。')): _q.append({'number': _n, 'text': zh(_e, _z)})
dump('tables/quests.yml', _q)
# ---------------------------------------------------------------- the watchman that speaks, and Udo in the ring
_np = yaml.safe_load(open(M + 'tables/npcs.yml', encoding='utf-8')); _np += [{'number': 7152, 'name': zh('A Stone Watchman', '石头守夜人'), 'portrait': 4014}, {'number': 7154, 'name': zh('Udo Twice-Fed', '双份乌多'), 'portrait': 1031}, {'number': 7162, 'name': zh('Lord Karel', '卡雷尔领主'), 'portrait': 4027}]; dump('tables/npcs.yml', _np)
_tp = yaml.safe_load(open(M + 'tables/npc_topics.yml', encoding='utf-8')); _sl = yaml.safe_load(open(M + 'tables/npc_topic_slots.yml', encoding='utf-8')); _lua = open(M + 'scripts/camp.lua', encoding='utf-8').read()
_topic(7152, 61399, 'You count', '你在点名', [
    ([150198], [], "...", '……'),
    ([], [150198], "Three hundred and eleven. Three hundred and twelve. Three hundred and thirteen. Not all are in. The door stays shut until all are in. Three hundred and eleven...", '三百一十一。三百一十二。三百一十三。人没齐。人没齐，门就不开。三百一十一……')])
_lua += """RegisterCanShowTopic(61400, function() return on(150196) and not on(150175) end)
RegisterGlobalEvent(61400, "All are in. Good night.", function()
    evt.SetQuestBit(150198); evt.SetQuestBit(150175); evt.ForPlayer(Players.All); AddValue(Experience, 2000); evt.ForPlayer(Players.Current)
    evt.SetMessage(%s)
end)
RegisterCanShowTopic(61401, function() return on(150185) and not on(150188) and not on(150173) end)
RegisterGlobalEvent(61401, "Step into the ring", function() mod.set("duel", 1); evt.SetMessage(%s) end)
-- the journal of chapter two follows the state of things: a page is open while its business is
local pages2 = {{150220, 150170, 150183}, {150222, 150185, 150173}, {150223, 150191, 150174}, {150224, 150195, 150175}, {150225, 150176, 150178}, {150226, 150179, 150182}, {150227, 150206, 150207}}
function gate_journal()
    for _, p in ipairs(pages2) do
        local open = on(p[2]) and not on(p[3])
        if open and not on(p[1]) then evt.SetQuestBit(p[1]) elseif not open and on(p[1]) then evt.ClearQuestBit(p[1]) end
    end
    local gifts = on(150172) and not (on(150173) and on(150174) and on(150175))
    if gifts and not on(150221) then evt.SetQuestBit(150221) elseif not gifts and on(150221) then evt.ClearQuestBit(150221) end
end
mod.on("dialogue_topic", {}, function() if on(150170) then gate_journal() end end)
mod.on("map_enter", {}, function() if on(150170) then gate_journal() end end)
""" % (_tr("The stone head turns, slowly, with a sound like a cellar door. It looks at the four gates, and at the lamps, and at you. 'All are in,' it says. It is not a question any more. Along the wall, one after another, seven pairs of eyes go out like candles.", '石头脑袋缓缓转过来，那声音像在开一扇地窖门。它看看四面的镇门，看看灯火，又看看你们。“人都齐了。”它说。这一回不是在问了。墙头上，七双眼睛一双接一双地暗了下去，像吹熄了七根蜡烛。'),
       _tr("Udo ate twice today, so it will be fair. Rules: no biting Udo. When Udo sits down, it is over. HIT ME.", '乌多今天吃了两顿，这样才公平。规矩：不许咬乌多。乌多一坐下，就算打完。来，打我！'))
for _p, _n, _t, _z in ((7152, 61400, 'All are in. Good night.', '人都齐了，晚安。'), (7154, 61401, 'Step into the ring', '下场')): _tp.append({'number': _n, 'title': zh(_t, _z), 'text': 0}); _sl.append({'target': f'engine:npc/{_p}', 'topics': _n})
dump('tables/npc_topics.yml', _tp); dump('tables/npc_topic_slots.yml', _sl)
_lua = _lua.replace('set = {150170}, clear', 'set = {150170, 150220}, clear'); open(M + 'scripts/camp.lua', 'w', encoding='utf-8').write(_lua)
_q = yaml.safe_load(open(M + 'tables/quests.yml', encoding='utf-8')); _mv = {150170: 150220, 150172: 150221, 150185: 150222, 150191: 150223, 150195: 150224, 150176: 150225, 150179: 150226, 150206: 150227}
for _r in _q: _r['number'] = _mv.get(_r['number'], _r['number'])
dump('tables/quests.yml', _q)
# ---------------------------------------------------------------- own kinds
_v = lambda x: int(x) if re.fullmatch(r'-?\d+', x.strip()) else x.strip()
_st = yaml.safe_load(open(M + 'tables/monster_stats.yml', encoding='utf-8')); _de = yaml.safe_load(open(M + 'tables/monster_descriptors.yml', encoding='utf-8')); _ac = yaml.safe_load(open(M + 'models/actors.yml', encoding='utf-8'))['actors']
_kinds(((20530, 588, 'Karel the Returned', '归来的卡雷尔', 210, 1.08, {'level': 14, 'attack1_damage': '3D6+4', 'experience': 900}),
        (20533, 587, "Karel's Veteran", '卡雷尔的老兵', 44, 1.0, {'level': 10, 'attack1_damage': '2D5+3', 'experience': 150}),
        (20536, 475, "Karel's Bowman", '卡雷尔的弓手', 32, 1.0, {'level': 9, 'experience': 120}),
        (20539, 593, 'Udo Twice-Fed', '双份乌多', 150, 1.12, {'level': 11, 'attack1_damage': '2D6+4', 'experience': 400}),
        (20542, 591, 'Grandmother Sump', '沼泽老祖母', 190, 1.6, {'level': 13, 'experience': 800})))
dump('tables/monster_stats.yml', _st); dump('tables/monster_descriptors.yml', _de); dump('models/actors.yml', {'actors': _ac})
_beh('udo', '''-- Udo Twice-Fed: a game, not a war. When he sits down it is over.
return Behavior.define{
    onHealthBelow = {
        [0.6] = function(self, s) self:say($A$) self:setSpeed(1.2) end,
        [0.25] = function(self, s)
            self:setInvulnerable(true)
            self:setAiType("wimp")
            self:say($B$)
            self:runEvent(5310)
        end,
    },
}
''', {'A "GOOD!" says Udo. "Again!"': '“好！”乌多说，“再来！”', 'B Udo sits down. The ground notices. "Lunch," he says.': '乌多一屁股坐了下来，地都颤了颤。“该吃午饭了。”他说。'})
_beh('karel', '''-- Karel the Returned (the night of four flags): the first lord of Gateway wants his house back.
return Behavior.define{
    onHealthBelow = {
        [0.7] = function(self, s) self:say($A$) self:runEvent(5311) end,
        [0.35] = function(self, s) self:say($B$) self:setSpeed(1.25) self:setNoFlee(true) self:runEvent(5313) end,
    },
    onDeath = function(self, s) self:say($C$) end,
}
''', {'A "I built the first house in this town!" shouts Karel. "To me!"': '“这镇上头一栋房子是我盖的！”卡雷尔吼道，“都给我上！”', 'B "Does the roof still leak?" asks Karel, and means it.': '“屋顶还漏雨吗？”卡雷尔问，他是真想知道。', 'C Karel looks at the desert house for a while, and then at nothing.': '卡雷尔望着那栋泥砖房，望了一会儿，然后就什么也不望了。'})
_beh('sump', '''-- Grandmother Sump (the hollow): what is cut off her crawls on.
return Behavior.define{
    onHealthBelow = {
        [0.66] = function(self, s) self:say($A$) self:runEvent(5312) end,
        [0.33] = function(self, s) self:say($A$) self:runEvent(5312) end,
    },
}
''', {'A A piece of Grandmother Sump falls off and does not mind.': '沼泽老祖母掉下来一大块，它自己倒是不在乎。'})
_b = open(M + 'models/behaviors.yml', encoding='utf-8').read(); open(M + 'models/behaviors.yml', 'w', encoding='utf-8').write(_b + ''.join(f'  the_exiles/{b}: assets/behaviors/{b}.lua\n' for b in ('udo', 'karel', 'sump')))
# ---------------------------------------------------------------- the map's own script (actor numbers: tools/gen400.py)
_look = [   # what the seven places say by themselves, and what comes out of them
    ("Four buckets on four ropes, in four colours. They all go down the same hole.", '四根绳子吊着四只桶，漆成四种颜色。下去的都是同一口井。', "You pull up the red bucket. It is full of spoons, and something behind the spoons is trying very hard not to laugh.", '你们拉起红桶，里头全是勺子。勺子后面有个什么东西，正拼命忍着笑。'),
    ("Eleven days from the sea. The lord who ordered it was asked why. He said: you never know.", '离海边足足十一天的路。当年有人问那位领主，盖它干什么。他说：万一呢。', "Up in the lamp a small voice says: 'Ship ahoy!' There is no ship. There is a sprite, and half a ladder, the left half.", '灯里传来一个细细的声音：“有船！”哪有什么船，只有一个小精灵，还有半架梯子，左边那半。'),
    ("TOLL. Goats: 1 gold. People: 5 gold. Heros: 50 gold. People who corect spelling: 100 gold.", '收过桥费。山羊：一金币。人：五金币。鹰雄：五十金币。挑错别字的人：一百金币。', "You reach out to correct the spelling. The board giggles, bites your finger, and falls off its own post.", '你们伸手想把错字改过来。牌子咯咯一笑，咬了你们的手指头一口，从自己的柱子上掉了下来。'),
    ("Nine eels, hung by the tail. Nan has given each of them a name, so as not to mix them up.", '九条鳝鱼，倒挂成一排。鳝婆婆给每条都起了名字，省得弄混。', "Nine eels, and a tenth with elbows. It holds its breath. It goes blue. It gives up.", '九条鳝鱼，外加一条长胳膊肘的。它屏着气，屏得脸都蓝了，终于忍不住了。'),
    ("Three days old and already knee-high. Nobody ordered it. Ironfist's men stop somewhere, and a wall begins.", '才三天，已经砌到膝盖高了。没人下过令。艾恩法斯特的人只要一停脚，脚边就开始长墙。', "One of the stones is wearing a helmet. It says, in a very deep voice: 'I am a wall.' You wait. 'Moo,' it adds, to be on the safe side.", '有块石头戴着头盔，粗声粗气地说：“我是墙。”你们等着。它想了想，保险起见又补了一句：“哞。”'),
    ("From here you can see a red wood, a white plain, a town, a lake and two dragons. It is a very good place from which to do nothing at all. Somebody has left a cushion.", '从这儿看得见红林、雪原、镇子、湖，还有两条龙。拿来发呆再合适不过了，还有人在这儿留了个坐垫。', "The cushion is snoring. When you sit on it, it says a word that sprites are not supposed to know.", '坐垫在打呼噜。你们往上一坐，它骂了一句小精灵不该会的话。'),
    ("", "", "Between the two stones stands a third, very small one, with feet. On it is written, in chalk: THEY ARE BOTH LYING.", '两块石碑中间还立着第三块，小小的，长着脚，上头用粉笔写着：它俩都在说谎。'),
    ("The sails go round against the wind. The miller says it saves an argument.", '风车逆着风转。磨坊主说，这样省得吵架。', "", '')]
_board = [("LOST: one goat, one contract. If you find the goat, do not bother about the contract.", '寻物：山羊一只，契约一份。找到山羊的话，契约就不用找了。'),
          ("PEASANTS! Do you wish to join a lord? See the lord's man at the gate. Do you wish to go home again? See your mother.", '各位农民！想投奔领主的，请到镇门口找领主的人。想回家的，请找你妈。'),
          ("The astrologers proclaim this the Week of the Spoon. Spoon population minus four.", '星相家宣布：本周是勺子周。勺子数量减少四把。'),
          ("BUILDING NOTICE. One house a day, no more, by order of the council. Lords in a hurry are asked to come back tomorrow.", '建房须知。奉议事会令：每天只许盖一栋，多了不行。赶时间的领主请明日再来。'),
          ("FOR SALE: a lighthouse. Quiet neighbourhood.", '出售：灯塔一座，周边清静。')]
_gate = '''-- Gateway (written by gate_talk.py): what the map does. KAREL, SUMP: actor numbers, filled in after the build.
local on, set = evt.HasQuestBit, evt.SetQuestBit
local KAREL, SUMP = 0, 0 -- actors
local function show(group, yes) evt.SetMonGroupBit(group, MonsterBits.Invisible, yes and 0 or 1) end
local function all(xp) evt.ForPlayer(Players.All); AddValue(Experience, xp); evt.ForPlayer(Players.Current) end
local function near(x, y, r) local px, py = evt.GetPartyPosition(); return (px - x) * (px - x) + (py - y) * (py - y) < r * r end
local function hour() return math.floor(evt.CurrentGameMinutes() / 60) %% 24 end
local function dead(group) return evt.CheckMonstersKilled(ActorKillCheck.Group, group, 0, false) end
-- ---- the seven sprites
local plain = {%(plain)s}
local found = {%(found)s}
function gate_look(k)
    if k <= 7 and on(150191) and not on(150192) and mod.get("sprite" .. k, 0) == 0 then
        mod.set("sprite" .. k, 1); show(230 + k, true); all(250)
        local n = 0; for i = 1, 7 do n = n + mod.get("sprite" .. i, 0) end
        evt.StatusText(found[k] .. " " .. tr("Sprites found:") .. " " .. n .. "/7", 8)
        if n >= 7 then set(150192) end
        return true
    end
    if plain[k] ~= "" then evt.StatusText(plain[k], 6) end
    return false
end
function gate_ring() evt.StatusText(on(150193) and %(ring2)s or %(ring1)s, 6) end
-- ---- the two obelisks
function gate_obelisk(k)
    if gate_look(7) then return end
    evt.StatusText(%(obel)s, 6)
    if mod.get("obelisk" .. k, 0) == 0 then mod.set("obelisk" .. k, 1) end
    if mod.get("obelisk1", 0) + mod.get("obelisk2", 0) == 2 and not on(150200) then set(150200); all(400); evt.StatusText(%(obel2)s, 9) end
end
-- ---- the square
local boards = {%(boards)s}
function gate_board() local n = mod.get("board", 0) %% #boards + 1; mod.set("board", n); evt.StatusText(boards[n], 8) end
-- ---- the shrine, the gazebos, the table nobody guards
function gate_shrine()
    local day = math.floor(evt.CurrentGameMinutes() / 1440)
    if mod.get("shrine", -1) == day then evt.StatusText(%(shrine2)s, 5) return end
    mod.set("shrine", day); evt.ForPlayer(Players.All); AddValue(CurrentSpellPoints, 25); evt.ForPlayer(Players.Current); evt.StatusText(%(shrine1)s, 6)
end
function gate_gazebo(k)
    local q = 150201 + k
    if on(q) then evt.StatusText(%(gaz2)s, 6) return end
    set(q); all(1000); evt.StatusText(k == 1 and %(gaz_a)s or %(gaz_b)s, 9)
end
function gate_altar()
    if on(150208) then evt.StatusText(%(altar2)s, 5) return end
    set(150208); evt.GiveItem(14155); evt.StatusText(%(altar1)s, 8)
end
-- ---- the flagpole and the night of four flags
local foes, friends = {241, 242, 243, 244, 245}, {251, 252, 253, 254}
function gate_pole()
    if on(150182) then evt.StatusText(%(pole_up)s, 6)
    elseif on(150180) then evt.StatusText(%(pole_hold)s, 5)
    elseif on(150179) and evt.HasItemAnywhere(14154) then
        local h = hour()
        if h >= 6 and h < 20 then evt.StatusText(%(pole_day)s, 6) return end
        RemoveItem(14154); set(150180); mod.set("wave", 0); mod.set("wait", 4); evt.StatusText(%(pole_go)s, 9)
    else evt.StatusText(%(pole)s, 6) end
end
local function sides()
    for _, a in ipairs(friends) do for _, b in ipairs(foes) do evt.SetMonsterRelation({group = a}, {group = b}, 4); evt.SetMonsterRelation({group = b}, {group = a}, 4) end end
    for _, a in ipairs(foes) do for _, b in ipairs(foes) do if a ~= b then evt.SetMonsterRelation({group = a}, {group = b}, 0) end end end
end
local rivals = {{150189, 251, 242, %(ally1)s, %(foe1)s}, {150193, 252, 243, %(ally2)s, %(foe2)s}, {150197, 253, 244, %(ally3)s, %(foe3)s}}
local function night()
    local wait = mod.get("wait", 0)
    if wait > 0 then mod.set("wait", wait - 1) return end
    local w = mod.get("wave", 0)
    if w == 0 then show(241, true); evt.StatusText(%(wave1)s, 8); mod.set("wave", 1)
    elseif w == 1 then if dead(241) then mod.set("wave", 2); mod.set("rival", 0); mod.set("wait", 3) end
    elseif w == 2 then
        local r = mod.get("rival", 0) + 1; mod.set("rival", r)
        if r > 3 then
            mod.set("wave", 3)
            if on(150212) then show(254, true); evt.StatusText(%(gobs)s, 8); mod.set("wait", 4) end
            return
        end
        local v = rivals[r]
        if on(v[1]) then show(v[2], true); evt.StatusText(v[4], 7) else show(v[3], true); evt.StatusText(v[5], 7) end
        mod.set("wait", 5)
    elseif w == 3 then
        for _, v in ipairs(rivals) do if not on(v[1]) and not dead(v[3]) then return end end
        show(245, true); evt.StatusText(%(wave3)s, 9); mod.set("wave", 4)
    elseif w == 4 and dead(245) then
        set(150181); mod.set("wave", 5); all(3000); evt.StatusText(%(won)s, 9)
    end
end
RegisterEvent(5311, nil, function()
    local x, y, z = evt.GetMapActorPosition(KAREL)
    if x then evt.SummonMonstersById{monster = 20533, x = x, y = y, z = z, count = 2, radius = 300, group = 245, hostile = true, loot = false} end
end)
RegisterEvent(5313, nil, function() -- "Does the roof still leak?"
    if not on(150238) or mod.get("wave", 0) ~= 4 then return end
    show(245, false); show(241, false); set(150181); set(150240); mod.set("wave", 5); all(4000); evt.SpeakNPC(7162)
end)
RegisterEvent(5312, nil, function()
    local x, y, z = evt.GetMapActorPosition(SUMP)
    if x then evt.SummonMonstersById{monster = 590, x = x, y = y, z = z, count = 1, radius = 260, hostile = true, loot = false} end
end)
-- ---- who is where: once a second, and on the way in
local function people()
    local s, l, a, n = on(150173), on(150174), on(150175), on(150180) and not on(150181)
    show(203, not s and not n); show(207, not on(150190))
    show(239, on(150194) and not n)
    if on(150174) then for k = 1, 7 do show(230 + k, false) end end
    show(202, not on(150197)); show(209, not on(150197))
    show(201, not n); show(205, not n); show(206, not on(150182))
    if on(150181) then for _, g in ipairs(friends) do show(g, false) end end
end
RegisterMapOnLoadEvent(5300, nil, function()
    evt.SetActorBehavior(KAREL, "the_exiles/karel"); evt.SetActorBehavior(SUMP, "the_exiles/sump")
    sides(); people()
end)
local last = -1
RegisterMapTimerEvent(5301, 30, function()
    if on(150180) and not on(150181) then night() end
    if on(150181) and not on(150182) then
        local h = hour()
        if h >= 5 and h < 20 then set(150182); evt.SimpleMessage(%(dawn)s); gate_journal() end
    end
    if on(150206) and not on(150239) and dead(211) then set(150239); evt.StatusText(%(eels)s, 6) end
    if not on(150210) and dead(215) then set(150210); all(500); evt.StatusText(%(mine)s, 8) end
    local state = 0
    for i, q in ipairs({150173, 150174, 150175, 150180, 150181, 150182, 150189, 150190, 150193, 150194, 150197}) do if on(q) then state = state + 2 ^ i end end
    if state ~= last then last = state; people(); gate_journal() end
end)
''' % dict(
    plain=', '.join(_tr(a, b) if a else '""' for a, b, _, _ in _look), found=', '.join(_tr(c, d) for _, _, c, d in _look if c), boards=', '.join(_tr(a, b) for a, b in _board),
    ring1=_tr("Eleven mushrooms in a ring. If you count them twice you get twelve.", '十一朵蘑菇围成一圈。再数一遍，就成了十二朵。'), ring2=_tr("Somebody has drawn a face on every mushroom. They all look like you.", '每朵蘑菇上都画了张脸，画的全是你们。'),
    obel=_tr("Smooth stone, one line of writing: THE OTHER ONE IS LYING.", '光滑的石头，只刻着一行字：另一块在说谎。'), obel2=_tr("Both stones say the same, so both cannot be true, and both cannot be false. You look at the ground between them instead. Somebody has dug here before.", '两块碑说的是同一句话，不可能都真，也不可能都假。你们不看碑了，低头去看两块碑中间的地。这儿的土有人翻过。'),
    shrine1=_tr("A candle that nobody lit. You feel your spells come back to you, like cats. +25 spell points", '一支没人点过的蜡烛，自己亮着。法力一点点回来了，像猫一样。魔法值 +25'), shrine2=_tr("The candle is burning. Once a day is enough, it seems to say.", '蜡烛还亮着，好像在说：一天一次就够了。'),
    gaz_a=_tr("An old soldier rises from the bench. 'You are the first who did not ask me for directions,' he says, and tells you everything he knows about ditches. +1000 experience", '长凳上站起来一位老兵。“你们是头一拨没跟我问路的。”他说完，把自己知道的关于挖沟的事全讲给你们听了。经验 +1000'),
    gaz_b=_tr("The bench is empty, but the lesson is carved into it: NEVER ATTACK ON THE SEVENTH DAY. YOU WILL WANT THE EIGHTH. +1000 experience", '长凳空着，不过道理都刻在上头了：别在第七天开战，你会想要第八天的。经验 +1000'), gaz2=_tr("A gazebo teaches a man once. After that it is a place to sit.", '一座凉亭只教人一回，往后就只是个歇脚的地方。'),
    altar1=_tr("A badge lies on the bare stone, in the open, with no guard, no lock and no curse on the door. You take it. Somewhere a cloud goes in front of the sun.", '光秃秃的石台上摆着一枚徽章，没人看守，没有锁，连句诅咒都没写。你们拿了起来。不知哪儿飘来一片云，把太阳遮住了。'), altar2=_tr("An empty table. You feel a little better standing next to it than you did with the badge.", '空空的石台。站在它旁边，比揣着那枚徽章的时候舒服多了。'),
    pole=_tr("An oak pole, polished by hands. No flag. In the wood are the nails of forty flags, in forty sizes.", '一根橡木旗杆，被手磨得光溜溜的，上面没有旗。木头里还留着四十面旗的钉子，大大小小四十种。'), pole_up=_tr("Blue and gold. It has been up all night, and all day, and it is still up.", '蓝底金纹。挂了一整夜，又挂了一整天，现在还挂着。'),
    pole_hold=_tr("The banner snaps in the dark over your heads. Stay with it.", '旗子在头顶的黑暗里猎猎作响。守住它。'), pole_day=_tr("Not by daylight. Three camps are watching this pole. Come back after eight in the evening.", '白天不行，三座营地都盯着这根旗杆呢。晚上八点以后再来。'),
    pole_go=_tr("Hand over hand, the banner goes up. Shutters close all round the square. In the lighthouse, for the first time in anybody's memory, somebody lights the lamp.", '一把一把地拉，旗子升上去了。广场四周的窗板一扇接一扇地关上。灯塔里有人点亮了灯，在所有人的记忆里，这还是头一回。'),
    wave1=_tr("Torches at the south-east gate. 'That is MY pole!' somebody shouts. 'I put it there!'", '东南门外亮起了火把。有人大喊：“那是我的旗杆！是我竖的！”'), wave3=_tr("Horses, though nobody has any. A man in very old armour steps into the light: Lord Karel, the first lord of Gateway. 'I only went out to buy nails,' he says.", '响起了马蹄声，可谁也没有马。一个穿着老旧盔甲的人走进火光里：卡雷尔领主，门户镇的头一位领主。“我只是出去买趟钉子。”他说。'),
    gobs=_tr("'WE ARE HERE!' says a small voice at the back. King Snik has brought an army of four. 'Is there food?'", '“我们来啦！”后头有个细小的声音喊道。斯尼克王带来了一支四个人的大军。“有吃的吗？”'),
    won=_tr("It is quiet. The flag is still up. Now it only has to be morning: rest, or wait, but stay in the valley.", '安静下来了。旗还在上头。现在就等天亮了：歇一歇，等一等，别离开这片山谷。'),
    ally1=_tr("Something heavy comes over the west wall, laughing. 'You dropped something!' roars Bruna.", '有个沉甸甸的东西大笑着翻过了西墙。“你们掉东西啦！”布鲁娜吼道。'), foe1=_tr("The west gate comes off its hinges. Bruna has a long memory and a short road.", '西门连着门轴一起倒了。布鲁娜记性好得很，路也近得很。'),
    ally2=_tr("A light of the wrong colour comes over the marsh, and seven small voices, all giving orders.", '沼泽上飘来一点颜色不对的光，还有七个细细的声音，个个都在发号施令。'), foe2=_tr("Arrows from the north-east, with white feathers. The Lady has sent for her stolen sprites.", '东北边射来了箭，箭羽是白的。拉曼达女士派人来找她被偷走的小精灵了。'),
    ally3=_tr("Stone feet on the wall. 'Not all are in,' says a voice like a cellar door, and it is not talking about you.", '墙头响起石头的脚步声。“人没齐。”一个像地窖门似的声音说，说的不是你们。'), foe3=_tr("Wings of stone from the north-west. Lord Alamar would like his property back.", '西北边传来石头翅膀的声音。阿拉马领主想要回他的东西。'),
    dawn=_tr("First light. The banner has hung there from one dusk to the morning, and nobody has touched the rope.\n\nOn the crag something moves that you had taken for the crag. Two shapes, very large, climb into the grey sky. They fly once round the town, slowly, the way one walks through a house before handing back the key. Over the square the larger one dips her head. Then they are over the south mountains, and then over the sea, and then there is only the sea.\n\nIn the silence a door opens, and a woman's voice says, 'Well, I never. They've gone,' and all over Gateway people come out in their nightshirts to look at an empty rock and a full flagpole.\n\nLord Ironfist will want to hear of this.", '天亮了。那面旗从黄昏挂到了早晨，谁也没去碰那根绳子。\n\n崖上有什么动了动，你们一直以为那就是崖。两个巨大的影子升上灰蒙蒙的天空，绕着镇子慢慢飞了一圈，就像退房交钥匙之前，在屋里最后走一遍。飞过广场的时候，大的那条低了低头。然后它们越过了南边的山，到了海上，再后来，就只剩下海了。\n\n一片寂静里，有扇门开了，一个女人的声音说：“哎哟，还真走了。”于是满镇的人都穿着睡衣跑了出来，看看空荡荡的山崖，又看看不再空着的旗杆。\n\n艾恩法斯特领主该想听听这件事。'),
    eels=_tr("The last of the oozes goes flat. In the east water, something long and dark swims past, unhurried.", '最后一团烂泥怪塌了下去。东边的水里，有个又长又黑的东西不慌不忙地游了过去。'), mine=_tr("The picks stop. For the first time since that night, the mine is only a hole. The foreman's purse is still on its nail. +500 gold", '镐头声停了。自从那天夜里以来，矿洞头一回只是个洞。工头的钱袋还挂在钉子上。金币 +500'))
_gate = _gate.replace('all(500); evt.StatusText', 'all(500); AddValue(Gold, 500); evt.StatusText'); _tr('Sprites found:', '已找到的小精灵：')
open(M + 'scripts/gate.lua', 'w', encoding='utf-8').write(_gate)
exec(open('lands_talk.py', encoding='utf-8').read())   # the three countries round it
