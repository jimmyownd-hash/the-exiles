# Generates the text tables of the mod "The Exiles" (回到过去：流亡者) and its zh-cn translation.
import os, sys, json
OUT = sys.argv[1]
T = {}   # key -> (english, chinese)
def t(key, en, zh):
    T[key] = (" ".join(en.split()), zh)
    return key

# ---------- names ----------
t("mod_name", "The Exiles", "流亡者")
t("n_lord", "Lord Ironfist", "艾恩法斯特领主")
t("n_kilburn", "Lord Kilburn", "科尔本勋爵")
t("n_quarter", "Quartermaster", "补给官")
t("n_messenger", "Messenger", "信使")
t("n_knight", "Sir Gallant", "加兰特爵士")
t("n_wife", "Retainer's Wife", "随从的妇人")
t("n_hunter", "Huntsman", "探路的猎手")
t("n_peasant", "Peasant", "农夫")
t("h_tent", "Lord's Tent", "主帐")
t("h_supply", "Supply Tent", "补给帐")
t("h_hut", "Peasant's Hut", "农夫的小屋")
t("m_pass", "Pillar Pass", "界柱山口")
t("m_cave", "Foothill Cave", "山脚洞穴")
t("m_hide", "The Unsworn Hideout", "暗影会隐蔽所")
t("m_stable", "The Dragoons' Stable", "龙骑士团马厩")
t("m_fold", "The Shepherds' Fold", "羊倌圈")

# ---------- the Seer (existing NPC at Castle Ironfist) ----------
t("tp_past", "Days gone by", "往昔")
t("tx_past", """You know, there are places where time ties itself in a knot. People say I help those who have lost their way,
but roads are not the only thing that can be lost. Years can be lost as well. From this mountain I have seen a time
that everyone has forgotten, when this kingdom did not yet exist and the house of Ironfist had only just come to
Enroth. If you wish to see it, I can send you there. But remember, nobody there knows you, and nobody there has
heard of any king, so mind what you say.""",
  "你们知道吗，有些地方的时间是会打结的。人们说我常帮迷路的人，其实迷失的不只是道路，有时候还有岁月。我在这座山上看见过一段被人遗忘的往事，那时这个王国还没有建立，艾恩法斯特家的人刚刚来到恩洛斯。你们要是想去看看，我可以送你们过去。不过要记住，那边的人不认识你们，也不认识什么国王，说话最好小心一些。")
t("tp_go", "Send us there", "出发")
t("tx_go", "Your heads spin. When you open your eyes again, you smell pine resin and campfires.",
  "你们只觉得一阵头晕目眩，再睁开眼睛时，已经闻到了松脂和营火的气味。")
t("tp_back", "The way back", "回来的路")
t("tx_back", """Where you arrive, the air glimmers faintly. Touch that spot and you will be back at my house on this mountain.
If you cannot find it, I am afraid you will have to settle down over there.""",
  "你们落脚的地方有一处微光，只要伸手碰一碰，就能回到我这座山上的屋子来。要是找不到它，那你们就只好在那边安家落户了。")
t("tp_vanguard", "The vanguard", "先遣队")
t("tx_vanguard", """I often see things that everyone else has forgotten. In the year Lord Ironfist first came to this land, a
vanguard did him a great service, yet nobody can tell you their names. It is a strange thing, but you are dressed
exactly like the people I saw.""",
  "我常常能看见一些被人遗忘的事。艾恩法斯特领主刚来到这片土地的那一年，有一支先遣队帮了他很大的忙，可是谁也说不出他们的名字。说来也怪，你们的打扮倒和我看见的一模一样。")

# ---------- Lord Ironfist ----------
t("g_lord", "Greetings, my vanguard. Have you any good news for me?", "你们好，先遣队。有什么好消息要告诉我吗？")
t("tp_land", "This land", "这片土地")
t("tx_land", """This land has no king, no lord, and not even a tax collector. Is that not strange? I have claimed it in the name
of my cousin, King Ragnar of Varn, and the boundary pillars and the banner are ready. When he hears of it, he will
surely be glad to have so loyal a cousin.""",
  "这片土地既没有国王，也没有领主，连收税的人都没有，你们说奇怪不奇怪？我已经以我堂兄瓦恩的拉格纳王的名义宣布占领了它，界柱和旗子也都备好了。等他知道了，一定会为有我这样忠心的堂弟而高兴的。")
t("tp_ragnar", "King Ragnar", "拉格纳王")
t("tx_ragnar", """My cousin King Ragnar is a great and munificent lord. As for the rumors at court that I paid the wizard Guthbert
to slay him, they are utter nonsense! That letter was forged, and that satchel of gold was planted. I had merely gone
out hunting.""",
  "我的堂兄拉格纳王是一位伟大而慷慨的君主。至于宫里流传的那些谣言，说什么我收买巫师古斯伯特去行刺他，纯属一派胡言！那封信是有人伪造的，那袋金币也是有人栽赃的。我当时只不过是出门打猎罢了。")
t("tp_gate", "The gate", "那道门")
t("tx_gate", """We were hunting in a pass in the Varnal Hills when a light swallowed us. When we turned around, the way we had
come was gone. There was only a wall that no one can see. We pushed it and we hacked at it, and it did not move. I
have set up a pillar beside the gate, and every letter to my cousin is placed there. Sooner or later someone will
come for them.""",
  "那天我们在瓦恩丘陵的山口打猎，突然被一道光罩住，等回过头来，来时的路已经不见了，只剩下一堵看不见的墙，推也推不动，砍也砍不开。我在门边立了一根柱子，每封给堂兄的信都放在那里，迟早会有人来取的。")
t("tp_q3", "Boundary pillars", "界柱")
t("tx_q3", """The pillars and the banner are ready, but my knights would rather hunt bears than carry timber. They say it is
peasants' work. I had to give each of them a few jewels before they would lift a hand. What a pampered lot! Set up
the pillars at the three boundary points in the pass and raise the banner, then give this letter to the messenger who
waits by the gate. I will reward you well when it is done.""",
  "界柱和旗子都已经准备好了，可我手下那些骑士宁可去打熊，也不愿意扛木头，说那是农夫干的活。我只好给他们每人发了些珠宝，他们才肯动手。唉，真是一群娇生惯养的家伙。你们替我把界柱立在山口的三处边界上，插好旗子，再把这封信交给守在门边的信使。事成之后，我会好好酬谢你们的。")
t("tx_q3_wait", "The pillars are not all standing yet, and they will not walk to the pass by themselves. Be off with you!",
  "界柱还没有立齐呢，它们可不会自己走到山口去。你们快去吧！")
t("tx_q3_done", """The pillars are up? And the banner is flying? Splendid! From this day the land belongs to King Ragnar. For the
time being, of course, I shall look after it for him. Here is your reward. Please take it.""",
  "界柱立起来了？旗子也插上了？太好了！从今天起，这片土地就归拉格纳王所有了，当然，暂时由我替他管着。这是你们的酬金，请收下吧。")
t("tp_saying", "The peasant's words", "农夫的话")
t("tx_saying", """That peasant told me that if I build it, they will come. At first I thought it a stupid saying. But we cannot go
back in any case, so we may as well do as he says. I have had my men choose a site in the valley, and we will build
one hut to begin with.""",
  "那个农夫对我说，只要盖了房子，人自然就会来。我起初觉得这话荒唐可笑，可仔细想想，反正我们也回不去了，不如就照他说的做。我已经叫人在山谷里选好了地基，先盖一座屋试试。")
t("tp_q5", "The first hut", "第一座屋")
t("tx_q5", """A hut needs a foundation, and the site we chose is crawling with spiders. My knights say they came here to win
new lands, not to move house for spiders. Clear the spiders away, see the peasant back to his hut, and bring me the
first stake. I will reward you handsomely.""",
  "要盖房子就得先打地基，可是选好的地基上偏偏爬满了蜘蛛。我的骑士们说，他们是来开疆拓土的，不是来给蜘蛛搬家的。你们去把那些蜘蛛清理干净，把农夫送回他的小屋，再把第一根木桩带回来给我。我会重重酬谢你们的。")
t("tx_q5_wait", """No stake, no foundation. No foundation, no hut. And that peasant says that with no hut, no one will come. Be off
with you.""",
  "没有木桩就没有地基，没有地基就盖不成房子。那个农夫说了，盖不成房子，人就不会来。你们快去吧。")
t("tx_q5_done", """The first hut in the valley is finished at last! It is only straw and sticks, but it is a hut. Take this badge.
Whoever sees it will know that you were my vanguard. As for the valley, I mean to name it after my cousin. The town
had better carry our family name for now. If it comes to nothing, the King's name will not be shamed.""",
  "山谷里的第一座屋终于盖好了！虽然只是用草和树枝搭起来的，可它毕竟是一座屋。这枚徽记送给你们，以后见到它的人都会知道你们是我的先遣队。至于这座山谷，我打算用堂兄的名字给它命名。将来的城镇嘛，还是先用我们家族的姓氏吧，万一它不成气候，也免得辱没了国王的名声。")
t("tp_pact", "The agreement", "契约")
t("tx_pact", """This morning a crowd of peasants stood outside my tent, begging to live in the new huts. I told them that whoever
lives in my huts and works my land must take me as liege lord. They are to till the ground, pay me a tithe, and send
their men to serve in time of war. In return I will protect them with my sword. They agreed gladly and made their
marks on a piece of parchment. That peasant was right after all.""",
  "今天一早，就有一群农夫等在我的帐外，求我让他们住进新盖的屋子。我告诉他们，住我的屋、种我的地，就得认我做领主：他们要耕种土地，向我交什一税，打仗的时候男人还要从军；作为回报，我会用我的剑保护他们。他们痛快地答应了，还在羊皮纸上画了押。那个农夫说得一点不错。")

# ---------- Lord Kilburn ----------
t("g_kilburn", "Good day. The camp is quiet enough today.", "你们好。营地今天还算太平。")
t("tp_kilburn", "Lord Kilburn", "科尔本勋爵")
t("tx_kilburn", """I am Kilburn, a knight in the service of Lord Ironfist, and I keep the watch over this camp. Neither your accents
nor your boots look like Varn to me. But my lord trusts you, so I trust you.""",
  "我是科尔本，艾恩法斯特领主手下的骑士，负责营地的守卫。你们的口音和靴子都不像是瓦恩人，不过既然领主信得过你们，我也就信得过你们。")
t("tp_shield", "This shield", "这面盾")
t("tx_shield", """This shield was made just before we set out. Look, I have carved my name on the bottom of it. If I should fall
somewhere one day, someone ought to know whose it was.""",
  "这面盾是我们出发前刚打好的。你们看，我在盾的底部刻上了自己的名字。万一哪天我倒在了什么地方，总得有人知道它的主人是谁。")
t("tp_guthbert", "Guthbert", "古斯伯特")
t("tx_guthbert", "That wizard? I will not speak of him. My lord says he was slandered, so he was slandered.",
  "那个巫师？我不想谈他。领主说那是诬陷，那就是诬陷。")
t("tp_q1", "The missing", "失散的人")
t("tx_q1", """All was confusion when we came through the gate, and three of our people went astray. My men must guard the camp
and cannot be spared, so I must ask you. Search the pass for them and bring me their tokens, so that I can mark them
in the roll. One more thing. The third was wounded when we lost him. Look for him first, or you may be too late.""",
  "我们穿过那道门的时候乱成一团，有三个人走散了。我的人要守营地，脱不开身，只好请你们帮忙。你们到山口一带去找找他们，找到了就把他们的信物带回来交给我，我好在名册上记一笔。还有，第三个人走的时候身上带着伤，你们最好先去找他，晚了恐怕就来不及了。")
t("tx_q1_wait", "Some of them are still missing. Please search the pass again.", "还有人没有回来，请你们再去山口一带找找。")
t("tx_q1_done_all", """All three are safely back. That is good news indeed! I am in your debt. My lord told me to give you this reward.
Please take it.""",
  "三个人都平安回来了，真是太好了！我欠你们一个人情。这是领主让我交给你们的酬金，请收下吧。")
t("tx_q1_done_two", """Only two came back. The third... well. I will write to his family, if a letter can ever be sent. My lord told me
to give you this reward. Please take it.""",
  "只回来了两个人。第三个……唉，我会写信告诉他的家人，如果信送得出去的话。这是领主让我交给你们的酬金，请收下吧。")
t("g_kilburn_cold", "Oh. It is you.", "是你们啊。")

# ---------- Quartermaster ----------
t("g_quarter", "Line up for rations. If you are here to help, you need not line up.", "要领口粮的请排队。要是来帮忙的，就不用排了。")
t("tp_q2", "The grain", "粮食")
t("tx_q2", """Last night something crawled out of the cave at the foot of the hill and dragged off more than half a wagon of
our grain. Every sack carries the seal of the supply tent. Go into the cave and bring back the sealed sack, and I
will send men for the rest. If you cannot find it, we shall all be drinking bark soup.""",
  "昨天夜里有东西从山脚的洞穴里爬出来，把我们的粮食拖走了大半车。粮袋上都贴着补给帐的封条，你们进洞去把贴封条的粮袋找回来，剩下的我再叫人去搬。要是找不回来，大家就只能喝树皮汤了。")
t("tx_q2_wait", "Without the grain I can only boil bark soup for everyone. Hurry to the cave at the foot of the hill.",
  "没有粮食，我只能给大家熬树皮汤了。你们快去山脚的洞穴吧。")
t("tx_q2_done", """Let me see the seal... yes, this is our grain! Well done. Here is your reward. Please take it. From today the
supply tent is open for business, so come and buy whatever you need. As for the prices, well, there is no other shop
here.""",
  "让我看看封条……没错，是我们的粮食！干得好，这是你们的酬金，请收下吧。从今天起补给帐正式开张，你们需要什么尽管来买。至于价钱嘛，反正这里也没有第二家店。")

# ---------- Messenger ----------
t("g_msg", "The gate is still shut. It is shut today as well.", "门还是关着的，今天也是关着的。")
t("tp_letter", "The letter", "信件")
t("tx_letter", """Is this my lord's letter to King Ragnar? Give it to me, and I will put it in the box on the pillar. I shall stay
here on watch. The moment the gate opens, I will be the first one through with the letters.""",
  "这是领主写给拉格纳王的信吗？请交给我吧，我会把它放进柱子上的匣子里。我会一直守在这里，门一打开，我就第一个过去送信。")
t("tx_letter_none", "I have no letter to carry yet. I can only wait.", "我手上还没有要送的信，只能等着。")
t("g_msg_after", "No one has come for the letters yet. Perhaps someone will come tomorrow.", "还没有人来取信。不过说不定明天就有人来了。")

# ---------- camp folk ----------
t("g_knight", "Do not worry, the wound is not deep. I just cannot walk for a while.", "别担心，我的伤不重，只是暂时走不了路。")
t("tp_attack", "The attack", "遇袭")
t("tx_attack", """We had hardly left the pass when we stumbled on a nest of great snakes. The snakes here are far bigger than
those of Varn. Or perhaps I was faint with hunger and my eyes deceived me.""",
  "我们刚过山口就碰上了一窝大蛇，这里的蛇可比瓦恩的大多了。不过也可能是我饿昏了头，看走了眼。")
t("g_knight_after", """Has that woman's child been found? Good. She will stop crying at night at last, and I shall get some sleep.""",
  "那位妇人的孩子找回来了吗？太好了，她夜里总算不用再哭了，我也能睡个安稳觉了。")
t("g_wife", "Have you seen a little boy? He is about this tall, and he wears a woolen cap.", "你们有没有见过一个小男孩？大概这么高，戴着一顶羊毛帽子。")
t("g_wife_after", """Thank you for finding my child! My husband says things fall more slowly here than at home. I did not believe
him, but I do now. Look, the boy's cap floated a long while before it reached the ground.""",
  "谢谢你们把我的孩子找回来！我丈夫说这里的东西掉得比家乡慢，我原先还不信，现在信了。你们看，孩子的帽子飘了好半天才落到地上。")
t("g_hunter", "You must be the vanguard my lord spoke of. I have just come back from scouting the valley.", "你们就是领主说的先遣队吧？我刚从山谷那边探路回来。")
t("tp_valley", "The valley", "山谷")
t("tx_valley", """It is a fair valley, full of game, great trees and running streams. Yet there is not a soul in it, and I cannot
say why.""",
  "这座山谷可是个好地方，有猎物，有大树，还有溪水，就是一个人影也没有，也不知道是为什么。")
t("tp_q4", "The peasant", "农夫")
t("tx_q4", """While I was scouting the valley I came upon a wandering peasant. He is the first stranger we have met since we
came here. He has two good hands and will not work, but he has a great deal to say. I think my lord will want to see
him. Go to the edge of the valley and bring him back to camp.""",
  "我在山谷里探路的时候，撞见一个四处游荡的农夫，这是我们来到这里以后见到的头一个外人。他有手有脚却不肯干活，说起话来倒是一套一套的。依我看，领主会想见见他。你们去山谷边把他带到营地来吧。")
t("tx_q4_after", "He has gone to the camp? Then this valley will soon be a busy place.", "他到营地去了？看来这座山谷就要热闹起来了。")
t("tp_bounty", "The bounty", "悬赏")
t("tx_bounty", """The snake that bit our knight still lurks in the pass, and the sentries dare not walk far at night. My lord has
promised a bounty to whoever kills it. If you are able, bring me its fang as proof.""",
  "咬伤我们骑士的那条大蛇还在山口一带出没，夜里连哨兵都不敢走远。领主说了，谁能除掉它，就有赏金可拿。你们要是有这个本事，就把它的毒牙带回来给我看看。")
t("tx_bounty_wait", "That snake is still alive. I saw it again yesterday among the rocks.", "那条大蛇还活着呢，昨天我又在石头缝里看见它了。")
t("tx_bounty_done", """What a fang! No wonder that knight said the snakes here are bigger than those of Varn. Here is the bounty my lord
promised. Please take it.""",
  "这么长的毒牙！怪不得那位骑士说这里的蛇比瓦恩的大。这是领主许下的赏金，请收下吧。")
t("g_peasant", "So you have come at last. A little later than I expected.", "你们总算来了，比我想的要晚一些。")
t("tp_secret", "The secret", "秘密")
t("tx_secret", """Your lord wishes to know how to bring in people who will serve him? That secret is not to be had for nothing.
Very well, I will come with you. I mean to bargain with him face to face.""",
  "你们的领主想知道怎样才能让人来替他干活吗？这个秘密可不能白白告诉他。算了，我还是跟你们走一趟吧，价钱我要当面跟他谈。")
t("g_peasant_after", "The hut is built. Wait and see. They will come. Peasants first, and then... other things.",
  "房子盖好了。你们就等着瞧吧，人会来的。先是农夫，然后是……别的什么东西。")

# ---------- journal ----------
t("j1", "Find the three missing retainers in Pillar Pass, collect their tokens, and return to Lord Kilburn at the camp.",
  "在界柱山口找到三名失散的随从，带回他们的信物，并返回营地向科尔本勋爵报告。")
t("j2", "Go to the Foothill Cave, recover the sealed grain sack, and return it to the Quartermaster at the camp.",
  "前往山脚洞穴，夺回贴有封条的粮袋，并把它交还给营地的补给官。")
t("j3", "Set up the boundary pillars at the three boundary points in Pillar Pass, give Lord Ironfist's letter to the messenger by the gate, and return to the Lord's Tent.",
  "在界柱山口的三处边界立起界柱，把艾恩法斯特领主的信交给门边的信使，并返回主帐报告。")
t("j4", "Find the peasant at the edge of the valley, hire him, and bring him to Lord Ironfist in the Lord's Tent.",
  "找到山谷边的农夫，雇他同行，并把他带回主帐去见艾恩法斯特领主。")
t("j5", "Clear the spiders from the building site, see the peasant back to his hut, and bring the first stake to Lord Ironfist in the Lord's Tent.",
  "清除地基上的蜘蛛，把农夫送回他的小屋，并把第一根木桩带回主帐交给艾恩法斯特领主。")
t("j6", "Kill the great snake that lurks in Pillar Pass and bring its fang to the Huntsman at the camp.",
  "除掉在界柱山口出没的大蛇，并把它的毒牙带回营地交给探路的猎手。")
# ---------- awards ----------
t("a1", "Found the missing retainers of the vanguard camp", "找回了先遣营地失散的随从")
t("a2", "Recovered the grain of the vanguard camp", "夺回了先遣营地的粮食")
t("a3", "Raised the boundary pillars in the pass", "在山口立起了界柱")
t("a4", "Brought the peasant to the camp", "把农夫请到了营地")
t("a5", "Built the first hut in the valley", "盖起了山谷里的第一座屋")
t("a6", "Killed the great snake of the pass", "除掉了山口的大蛇")
# ---------- items ----------
t("i_token", "Retainer's Token", "失散者的信物")
t("i_token_d", "Quest Item: A copper clasp. The name of a small village in Varn is carved on the back.", "任务物件：一枚铜扣，背面刻着瓦恩的一个小村名。")
t("i_seal", "Sealed Grain Sack", "贴封条的粮袋")
t("i_seal_d", "Quest Item: A sack of grain under the wax seal of the supply tent, stamped with the Ironfist arms.", "任务物件：一袋粮食，袋口压着补给帐的蜡封和艾恩法斯特的家徽。")
t("i_letter", "Lord Ironfist's Letter", "艾恩法斯特领主的信")
t("i_letter_d", "Quest Item: A sealed letter addressed \"To my great and munificent lord, King Ragnar of Varn\".", "任务物件：一封封好的信，收信人写着“瓦恩的拉格纳王，我伟大而慷慨的君主”。")
t("i_stake", "Foundation Stake", "地基的木桩")
t("i_stake_d", "Quest Item: A sharpened stake with spider silk still clinging to it.", "任务物件：一根削尖的木桩，上面还挂着蛛丝。")
t("i_badge", "Vanguard Badge", "先遣队徽记")
t("i_badge_d", "An old copper badge bearing the Ironfist arms. There is no name on the back.", "一枚旧铜徽记，刻着艾恩法斯特的家徽，背面没有名字。")
t("i_tusk", "Snake's Fang", "大蛇的毒牙")
t("i_tusk_d", "Quest Item: A fang longer than a man's hand.", "任务物件：一颗比手掌还长的毒牙。")
# ---------- map hints ----------
t("s_glimmer", "The air glimmers faintly here. Return to the present?", "空气在这里微微发亮。要回到现在吗？")
t("s_wall", "A wall that no one can see bars the way.", "一道看不见的墙挡住了去路。")
t("s_lost", "A worn-out retainer leans against a rock. He hands you his token and sets off for the camp.", "一个筋疲力尽的随从靠在石头上。他把信物交给你们，自己往营地走去。")
t("s_lost3_ok", "The wounded man is still breathing. You bind his wounds, and he says he can walk back to the camp by himself.", "伤者还有一口气。你们替他包扎好，他说能自己走回营地。")
t("s_lost3_late", "You have come too late. He is still clutching his token.", "你们来晚了。他手里还攥着信物。")
t("s_pillar", "The pillar is up, and the banner opens in the wind.", "界柱立起来了，旗子在风里展开。")
t("s_spring", "The water is cool and sweet. You feel full of strength.", "泉水清凉甘甜，你们觉得浑身是劲。")
t("s_notdone", "You have not completed the quest.", "你们还没有完成这个任务。")

E = lambda k: T[k][0]
def q(s): return json.dumps(s, ensure_ascii=False)
def w(path, text):
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write(text)

QB = dict(q1=150001,q1done=150002,q2=150003,q2done=150004,q3=150005,q3done=150006,q4=150007,q4done=150008,
          q5=150009,q5done=150010,bounty=150011,bountydone=150012,
          lost1=150021,lost2=150022,lost3=150023,lost3dead=150024,pillar1=150031,pillar2=150032,pillar3=150033,
          letter=150034,spiders=150041,peasant_home=150042,spring=150051,visited=150060)
NPC = dict(lord=7101,kilburn=7102,quarter=7103,messenger=7104,knight=7105,wife=7106,hunter=7107,peasant=7108)
HOUSE = dict(tent=2101,supply=2102,hut=2103)
ITEM = dict(token=14101,seal=14102,letter=14103,stake=14104,badge=14105,tusk=14106)
MAP = dict(pass_=9682, cave=9681, hide=9683)
SEER = 794

# topics: number -> (title key, text key or None)
TOP = {}
n = [61200]
def topic(name, title, text=None):
    n[0]+=1; TOP[name]=(n[0], title, text); return n[0]
for a in [("past","tp_past","tx_past"),("go","tp_go",None),("back","tp_back","tx_back"),("vanguard","tp_vanguard","tx_vanguard"),
          ("land","tp_land","tx_land"),("ragnar","tp_ragnar","tx_ragnar"),("gate","tp_gate","tx_gate"),
          ("q3","tp_q3",None),("saying","tp_saying","tx_saying"),("q5","tp_q5",None),("pact","tp_pact","tx_pact"),
          ("kilburn","tp_kilburn","tx_kilburn"),("shield","tp_shield","tx_shield"),("guthbert","tp_guthbert","tx_guthbert"),("q1","tp_q1",None),
          ("q2give","tp_q2",None),("q2turn","tp_q2",None),
          ("letter","tp_letter",None),
          ("attack","tp_attack","tx_attack"),
          ("valley","tp_valley","tx_valley"),("q4","tp_q4",None),("bountygive","tp_bounty",None),("bountyturn","tp_bounty",None),
          ("secret","tp_secret",None)]:
    topic(*a)

w("mod.yml", f"""format: 2
id: the_exiles
name: {E('mod_name')}
version: "0.1.0"
api: "1.0"
save_schema: 1
author: jimmy
description: >-
  A personal story mod for the Might and Magic VI world. The Seer near Castle Ironfist sends the party back to the
  first year after Lord Ironfist came to Enroth. As his vanguard they help the exiles settle in the valley: five
  quests in order and two optional ones. Based on the letters in the Heroes of Might and Magic manual. Not for the
  registry.
worlds: [mm6]
idRanges:
  maps: {{begin: 9681, end: 9689}}
  qbits: {{begin: 150001, end: 150199}}
  npcs: {{begin: 7101, end: 7199}}
  npc_topics: {{begin: 61201, end: 61399}}
  npc_texts: {{begin: 61201, end: 61399}}
  houses: {{begin: 2101, end: 2119}}
  items: {{begin: 14101, end: 14109}}
tables:
  # maps.yml is written by the Map Studio pack step once the two maps exist; until then it is a hand-made draft.
  - {{table: map_stats, append: tables/maps.yml}}
  - {{table: bolster_maps, append: tables/bolster_maps.yml}}
  - {{table: quests, append: tables/quests.yml}}
  - {{table: items, append: tables/items.yml}}
  - {{table: houses, append: tables/houses.yml}}
  - {{table: npcs, append: tables/npcs.yml}}
  - {{table: npcs, attach: tables/npc_topic_slots.yml}}
  - {{table: npc_texts, append: tables/npc_texts.yml}}
  - {{table: npc_topics, append: tables/npc_topics.yml}}
  - {{table: hand_ins, append: tables/hand_ins.yml}}
maps:
  - {{world: mm6, file: pillarpass.odm, kind: new}}
  - {{world: mm6, file: foothillcave.blv, kind: new}}
  - {{world: mm6, file: unsworn_hideout.blv, kind: new}}
  - {{world: mm6, file: dragoon_stable.blv, kind: new}}
  - {{world: mm6, file: shepherds_fold.blv, kind: new}}
""")

w("tables/quests.yml", "# Journal lines. Each shows while its QBit is set.\n" + "".join(
  f"- number: {QB[k]}\n  text: {q(E(j))}\n" for k,j in [("q1","j1"),("q2","j2"),("q3","j3"),("q4","j4"),("q5","j5"),("bounty","j6")]))

def item(num, name, desc, pic, sprite, like, quest=True):
    s = f"- number: {num}\n  picture: {pic}   # same art as MM6's {like}\n  name: {E(name)}\n  value: 0\n  equip_stat: N / A\n  skill_group: Misc\n  unidentified_name: {E(name)}\n  sprite: {sprite}\n  description: {q(E(desc))}\n"
    if quest: s += "  content_flags: QuestItem\n"
    return s
w("tables/items.yml", "# Six items on existing MM6 art (picture and ground sprite copied from the named MM6 item).\n" +
  item(ITEM['token'],"i_token","i_token_d","ring1",334,"Fine Ring")+item(ITEM['seal'],"i_seal","i_seal_d","pouch1",349,"Leather Pouch")+
  item(ITEM['letter'],"i_letter","i_letter_d","scroll5",337,"letters")+item(ITEM['stake'],"i_stake","i_stake_d","club1",318,"Root Club")+
  item(ITEM['badge'],"i_badge","i_badge_d","amulet4",335,"Ancient Amulet",quest=False)+item(ITEM['tusk'],"i_tusk","i_tusk_d","tooth",386,"Tooth"))

w("tables/houses.yml", "# Three houses on the Pillar Pass map. video names the existing house whose picture is reused:\n# 1596 = the MM6 circus Tent, 1451 = a poor hut. Chosen from the data tables, not yet checked by eye.\n" + "".join(
  f"- number: {HOUSE[k]}\n  type_index: {HOUSE[k]}\n  type: House\n  map: {MAP['pass_']}\n  video: {q(v)}\n  name: {E(nm)}\n" for k,nm,v in [("tent","h_tent","1596"),("supply","h_supply","1596"),("hut","h_hut","1451")]))

npcs = [("lord","n_lord","tent","g_lord"),("kilburn","n_kilburn","tent","g_kilburn"),("quarter","n_quarter","supply","g_quarter"),
        ("messenger","n_messenger",None,"g_msg"),("knight","n_knight",None,"g_knight"),("wife","n_wife",None,"g_wife"),
        ("hunter","n_hunter",None,"g_hunter"),("peasant","n_peasant",None,"g_peasant")]
PORT={'lord': '0033', 'kilburn': '0994', 'quarter': '0254', 'messenger': '0405', 'knight': '0429', 'wife': '0354', 'hunter': '0125', 'peasant': '0399'}
WHO={'lord': 'Osric Temper', 'kilburn': 'Sir William Tarquin', 'quarter': 'a quartermaster', 'messenger': 'a squire', 'knight': 'a guard', 'wife': 'a townswoman', 'hunter': 'a scout', 'peasant': 'a peasant'}
s = "# Eight people on existing MM6 portraits, chosen by the role of the MM6 NPC who has that face; not yet checked by eye. NPCs without a house stand on the map\n# (placed in Map Studio). Greetings are listed in scripts/greetings.md until the greeting table's format is known.\n"
for k,nm,h,g in npcs:
    s += f"- number: {NPC[k]}\n  name: {E(nm)}\n  portrait: {q(PORT[k])}   # the face of {WHO[k]} in MM6\n" + (f"  house: {HOUSE[h]}\n" if h else "")
w("tables/npcs.yml", s)

w("tables/npc_texts.yml", "".join(f"- number: {num}\n  text: {q(E(tx))}\n" for name,(num,ti,tx) in TOP.items() if tx))
w("tables/npc_topics.yml", "# A topic's number is also the event a click runs. text 0 = a hand-in or a script speaks.\n" + "".join(
  f"- number: {num}\n  title: {E(ti)}\n  text: {num if tx else 0}\n" for name,(num,ti,tx) in TOP.items()))

def slot(npc, name): return f"- {{target: engine:npc/{npc}, topics: {TOP[name][0]}}}\n"
w("tables/npc_topic_slots.yml",
 "# The Seer (existing NPC 794 at Castle Ironfist) gains topics; his own topics are not touched.\n" +
 slot(SEER,"past")+slot(SEER,"back")+
 "# 'Send us there' and 'The vanguard' are switched on by script (scripts/global.lua).\n" +
 "# Lord Ironfist: three fixed topics; the quest topics are swapped into slots 4 and 5 by script.\n" +
 slot(NPC['lord'],"land")+slot(NPC['lord'],"ragnar")+slot(NPC['lord'],"gate")+
 slot(NPC['kilburn'],"kilburn")+slot(NPC['kilburn'],"shield")+slot(NPC['kilburn'],"guthbert")+slot(NPC['kilburn'],"q1")+
 slot(NPC['quarter'],"q2give")+slot(NPC['quarter'],"q2turn")+
 slot(NPC['messenger'],"letter")+
 slot(NPC['knight'],"attack")+
 slot(NPC['hunter'],"valley")+slot(NPC['hunter'],"bountygive")+slot(NPC['hunter'],"bountyturn")+
 "# The Huntsman's 'The peasant' topic appears after quest 3 (script).\n" +
 slot(NPC['peasant'],"secret"))

w("tables/hand_ins.yml", f"""# Quests that need one item only are plain hand-ins. Quests 1, 3, 4 and 5 need several conditions and are scripted
# (scripts/global.lua). Rewards copy the nearest MM6 quest in OpenYAMM's own scripts (events/Global.lua).

# Quest 2, taking it (offered after quest 1 is done).
- topic: {TOP['q2give'][0]}
  requires_qbits: [{QB['q1done']}]
  forbids_qbits: [{QB['q2']}, {QB['q2done']}]
  set_qbits: [{QB['q2']}]
  text: {q(E('tx_q2'))}
  show: quest_state

# Quest 2, handing in the sealed sack.
- topic: {TOP['q2turn'][0]}
  requires_qbits: [{QB['q2']}]
  forbids_qbits: [{QB['q2done']}]
  consume_item: {ITEM['seal']}
  reward_gold: 1000
  reward_experience: 3000   # = MM6 "Killed the Spider Queen" (3000 xp, 1000 gold)
  set_qbits: [{QB['q2done']}]
  clear_qbits: [{QB['q2']}]
  text: {q(E('tx_q2_done'))}
  not_ready_text: {q(E('tx_q2_wait'))}
  show: quest_state

# The bounty, taking it.
- topic: {TOP['bountygive'][0]}
  forbids_qbits: [{QB['bounty']}, {QB['bountydone']}]
  set_qbits: [{QB['bounty']}]
  text: {q(E('tx_bounty'))}
  show: quest_state

# The bounty, handing in the tusk.
- topic: {TOP['bountyturn'][0]}
  requires_qbits: [{QB['bounty']}]
  forbids_qbits: [{QB['bountydone']}]
  consume_item: {ITEM['tusk']}
  reward_gold: 500          # OpenYAMM bounties (Ogre Ears, Wyvern Horn) pay 500 gold and no experience
  set_qbits: [{QB['bountydone']}]
  clear_qbits: [{QB['bounty']}]
  text: {q(E('tx_bounty_done'))}
  not_ready_text: {q(E('tx_bounty_wait'))}
  show: quest_state
""")

w("tables/maps.yml", f"""# DRAFT until the Map Studio pack step writes these rows. Tuned as a starting area: values are copied from
# OpenYAMM's own MM6 map_stats. Pillar Pass copies New Sorpigal (oute3), Foothill Cave copies the Abandoned Temple
# (6d02). New Sorpigal's goblins and apprentice mages are swapped for cobras and blood suckers at the same tier.
- number: {MAP['pass_']}
  world: mm6
  file: pillarpass.odm
  name: {E('m_pass')}
  refill_days: 168
  trap_dice: 1
  treasure_level: 6
  encounter_chance: 10
  encounter1_chance: 50
  encounter1_picture: Cobra
  encounter1_monster: Cobra
  encounter1_difficulty: 1
  encounter1_count: 2-3
  encounter2_chance: 50
  encounter2_picture: Bloodsucker
  encounter2_monster: Bloodsucker
  encounter2_difficulty: 1
  encounter2_count: 2-3
  music_track: 37
- number: {MAP['cave']}
  world: mm6
  file: foothillcave.blv
  name: {E('m_cave')}
  perception_difficulty: 3
  refill_days: 672
  lock_difficulty: 1
  trap_dice: 1
  treasure_level: 6
  encounter_chance: 10
  encounter1_chance: 30
  encounter1_picture: BBat
  encounter1_monster: BBat
  encounter1_difficulty: 1
  encounter1_count: 3-5
  encounter2_chance: 40
  encounter2_picture: Cobra
  encounter2_monster: Cobra
  encounter2_difficulty: 1
  encounter2_count: 3-5
  encounter3_chance: 30
  encounter3_picture: BSpider
  encounter3_monster: BSpider
  encounter3_difficulty: 1
  encounter3_count: 2-4
  music_track: 44
- number: {MAP['hide']}
  world: mm6
  file: unsworn_hideout.blv
  name: {E('m_hide')}
  perception_difficulty: 3
  refill_days: 672
  lock_difficulty: 1
  trap_dice: 1
  treasure_level: 6
  encounter_chance: 10
  encounter1_chance: 30
  encounter1_picture: BThief
  encounter1_monster: BThief
  encounter1_difficulty: 1
  encounter1_count: 3-5
  encounter2_chance: 40
  encounter2_picture: FighterLeath
  encounter2_monster: FighterLeath
  encounter2_difficulty: 1
  encounter2_count: 3-5
  encounter3_chance: 30
  encounter3_picture: BThief
  encounter3_monster: BThief
  encounter3_difficulty: 1
  encounter3_count: 2-4
  music_track: 44
""")
w("tables/bolster_maps.yml", f"""# Same as New Sorpigal (151) and the Abandoned Temple (153) in OpenYAMM's bolster_maps: continent 3 (Enroth).
- number: {MAP['pass_']}
  note: {E('m_pass')}
  continent: 3
  weather: x
  profs_max_rarity: 10
- number: {MAP['cave']}
  note: {E('m_cave')}
  continent: 3
  spells: x
  summons: x
- number: {MAP['hide']}
  note: {E('m_hide')}
  continent: 3
  spells: x
  summons: x
""")

# ---------- script draft ----------
def L(k): return q(E(k))
w("scripts/global.lua", f"""-- DRAFT, not runnable yet. Written against the event functions the game's own MM6 scripts use
-- (RegisterGlobalEvent, IsQBitSet, SetQBit, HasItem, RemoveItem, AddValue, evt.SetMessage, evt.SetNPCTopic,
-- evt.MoveToMap, evt.MoveNPC, evt.GiveItem). Where and how a mod loads its scripts is not public yet, so the
-- file layout and a few names will change when the modding release is out. Numbers match tables/*.yml.

local Q = {{
    q1 = {QB['q1']}, q1done = {QB['q1done']}, q2done = {QB['q2done']}, q3 = {QB['q3']}, q3done = {QB['q3done']},
    q4 = {QB['q4']}, q4done = {QB['q4done']}, q5 = {QB['q5']}, q5done = {QB['q5done']},
    lost1 = {QB['lost1']}, lost2 = {QB['lost2']}, lost3 = {QB['lost3']}, lost3dead = {QB['lost3dead']},
    pillar1 = {QB['pillar1']}, pillar2 = {QB['pillar2']}, pillar3 = {QB['pillar3']}, letter = {QB['letter']},
    spiders = {QB['spiders']}, peasantHome = {QB['peasant_home']}, visited = {QB['visited']},
}}
local NPC = {{ seer = {SEER}, lord = {NPC['lord']}, kilburn = {NPC['kilburn']}, hunter = {NPC['hunter']}, peasant = {NPC['peasant']} }}
local ITEM = {{ token = {ITEM['token']}, letter = {ITEM['letter']}, stake = {ITEM['stake']}, badge = {ITEM['badge']} }}
local HOUSE = {{ tent = {HOUSE['tent']}, hut = {HOUSE['hut']} }}
local function on(q) return IsQBitSet(QBit(q)) end
-- Same order as MM6 quests in Global.lua: experience to every member, gold once.
local function reward(gold, xp) evt.ForPlayer(Players.All); AddValue(Experience, xp); evt.ForPlayer(Players.Current); AddValue(Gold, gold) end

-- The Seer: "Days gone by" (table text) reveals "Send us there"; that topic moves the party to the past.
RegisterGlobalEvent({TOP['past'][0]}, {L('tp_past')}, function()
    evt.SetMessage({L('tx_past')})
    evt.SetNPCTopic(NPC.seer, 4, {TOP['go'][0]})        -- TODO: use the Seer's first free slot
end)
RegisterGlobalEvent({TOP['go'][0]}, {L('tp_go')}, function()
    SetQBit(QBit(Q.visited))
    evt.SimpleMessage({L('tx_go')})
    evt.MoveToMap(0, 17920, 2880, 1536, 0, 0, 0, 0, "pillarpass.odm")   -- entrance:glimmer (cell 64, 29), facing south
end)

-- Quest 1, Lord Kilburn: three points in the pass set lost1..lost3 (map script); the third may be too late.
RegisterGlobalEvent({TOP['q1'][0]}, {L('tp_q1')}, function()
    if on(Q.q1done) then return end
    if not on(Q.q1) then SetQBit(QBit(Q.q1)); evt.SetMessage({L('tx_q1')}); return end
    if on(Q.lost1) and on(Q.lost2) and (on(Q.lost3) or on(Q.lost3dead)) then
        while HasItem(ITEM.token) do RemoveItem(ITEM.token) end
        ClearQBit(QBit(Q.q1)); SetQBit(QBit(Q.q1done)); reward(1000, 2000)   -- = Baa Candelabra
        if on(Q.lost3dead) then evt.SetMessage({L('tx_q1_done_two')}) else evt.SetMessage({L('tx_q1_done_all')}) end
        -- Quest 2 (a plain hand-in) opens now; when it is done, Lord Ironfist's slot 4 gets "{E('tp_q3')}" ({TOP['q3'][0]}).
    else
        evt.SetMessage({L('tx_q1_wait')})
    end
end)
-- The wounded third retainer dies if the party finishes quest 2 before reaching him (checked in the map script).

-- Quest 3, Lord Ironfist: three pillars (map script sets pillar1..3) and the letter to the messenger.
RegisterGlobalEvent({TOP['q3'][0]}, {L('tp_q3')}, function()
    if not on(Q.q2done) or on(Q.q3done) then return end
    if not on(Q.q3) then SetQBit(QBit(Q.q3)); evt.GiveItem(1, 0, ITEM.letter); evt.SetMessage({L('tx_q3')}); return end
    if on(Q.pillar1) and on(Q.pillar2) and on(Q.pillar3) and on(Q.letter) then
        ClearQBit(QBit(Q.q3)); SetQBit(QBit(Q.q3done)); reward(2000, 2000)   -- = Goblinwatch Combination
        evt.SetMessage({L('tx_q3_done')})
        evt.SetNPCTopic(NPC.hunter, 3, {TOP['q4'][0]})
    else
        evt.SetMessage({L('tx_q3_wait')})
    end
end)
RegisterGlobalEvent({TOP['letter'][0]}, {L('tp_letter')}, function()
    if on(Q.q3) and HasItem(ITEM.letter) then
        RemoveItem(ITEM.letter); SetQBit(QBit(Q.letter)); evt.SetMessage({L('tx_letter')})
    else
        evt.SetMessage({L('tx_letter_none')})
    end
end)

-- Quest 4: the Huntsman gives it; the peasant joins as a follower; entering the Lord's Tent with him completes it.
RegisterGlobalEvent({TOP['q4'][0]}, {L('tp_q4')}, function()
    if on(Q.q4done) then evt.SetMessage({L('tx_q4_after')}); return end
    SetQBit(QBit(Q.q4)); evt.SetMessage({L('tx_q4')})
end)
RegisterGlobalEvent({TOP['secret'][0]}, {L('tp_secret')}, function()
    if not on(Q.q4) then return end
    evt.SetMessage({L('tx_secret')})
    -- TODO: hire him as a follower. The author confirmed hireable NPCs work as an event; the exact call is not
    -- public yet (the game's own scripts use HasFollowerProfession / RemoveFollowerNpc).
end)
-- On entering the Lord's Tent with the peasant: RemoveFollowerNpc(NPC.peasant); evt.MoveNPC(NPC.peasant, HOUSE.tent);
-- ClearQBit(Q.q4); SetQBit(Q.q4done); reward(1000, 2000) (no early MM6 escort quest exists; the early tier is used); lord slot 3 -> "{E('tp_saying')}" ({TOP['saying'][0]}),
-- slot 4 -> "{E('tp_q5')}" ({TOP['q5'][0]}).

-- Quest 5, Lord Ironfist: spiders cleared (map script), peasant back in his hut, the stake handed in.
RegisterGlobalEvent({TOP['q5'][0]}, {L('tp_q5')}, function()
    if not on(Q.q4done) or on(Q.q5done) then return end
    if not on(Q.q5) then SetQBit(QBit(Q.q5)); evt.SetMessage({L('tx_q5')}); return end
    if on(Q.spiders) and on(Q.peasantHome) and HasItem(ITEM.stake) then
        RemoveItem(ITEM.stake); ClearQBit(QBit(Q.q5)); SetQBit(QBit(Q.q5done)); reward(1000, 3000)   -- = Spider Queen
        evt.GiveItem(1, 0, ITEM.badge)
        evt.SetMessage({L('tx_q5_done')})
        evt.SetNPCTopic(NPC.lord, 4, {TOP['pact'][0]})
        evt.SetNPCTopic(NPC.seer, 5, {TOP['vanguard'][0]})   -- TODO: the Seer's next free slot
    else
        evt.SetMessage({L('tx_q5_wait')})
    end
end)
""")

w("scripts/pillarpass.lua", f"""-- DRAFT of the Pillar Pass map events. Event numbers and positions come from Map Studio later.
-- 1  Arrival glimmer: ask {L('s_glimmer')}; on yes evt.MoveToMap(..., "outd3.odm") to the Seer's door (Castle Ironfist).
-- 2  The narrow way: evt.StatusText({L('s_wall')})
-- 3,4  Lost retainers 1 and 2: if quest 1 is taken and the point is new -> give Retainer's Token ({ITEM['token']}),
--      set {QB['lost1']} / {QB['lost2']}, evt.SimpleMessage({L('s_lost')})
-- 5  Lost retainer 3: if quest 2 is NOT done -> token, set {QB['lost3']}, {L('s_lost3_ok')}
--                     if quest 2 is done     -> token, set {QB['lost3dead']}, {L('s_lost3_late')}
-- 6,7,8  Boundary points: if quest 3 is taken -> set {QB['pillar1']}..{QB['pillar3']}, show the pillar,
--        evt.StatusText({L('s_pillar')})
-- 9  Building site: when the last spider of the group dies -> set {QB['spiders']}; the stake ({ITEM['stake']}) lies there.
-- 10 Peasant's Hut door: with the peasant following during quest 5 -> he goes in, set {QB['peasant_home']}.
-- 11 Spring (once, {QB['spring']}): a small permanent bonus, evt.StatusText({L('s_spring')})
-- 12 The great snake of the pass: one King Cobra (Cobra B, level 10); drops the Snake's Fang ({ITEM['tusk']}).
-- Foothill Cave: the grain sacks other than the sealed one reuse MM6's own 'Flour Sack' events 1741/1742 (random food).
-- Placement (starting-area layout; counts are a design proposal, not measured from MM6 maps):
--   arrival point and camp: no monsters. Narrow way: 3 blood suckers. Each lost retainer: one small group
--   (bats 3-4, blood suckers 3, cobras 3 by the wounded one). Two of the three boundary points: 3 blood suckers each.
--   Valley edge: cobras 3-5. Rocky ground at the far end: the King Cobra alone. Building site: 4-6 spiders, placed
--   only once quest 5 is taken. About 30-35 monsters in all.
-- Foothill Cave: entrance bats 4-6; web corridor spiders 3-4 twice; grain store spiders 3; lair: the Spider Mother
--   (Huge Spider, level 12) with 2 Giant Spiders; secret passage cobras 3. About 25 monsters.
-- After quest 5: a few straw huts and peasants appear in the valley (map changes with quest state).
""")

g = "# Greetings (English). The greeting table's mod format is not public yet, so they are kept here.\n\n| NPC | When | Greeting |\n| --- | --- | --- |\n"
for who,when,k in [("n_lord","always","g_lord"),("n_kilburn","default","g_kilburn"),("n_kilburn","after quest 1, third retainer lost","g_kilburn_cold"),
    ("n_quarter","always","g_quarter"),("n_messenger","before the letter","g_msg"),("n_messenger","after the letter","g_msg_after"),
    ("n_knight","default","g_knight"),("n_knight","after quest 1","g_knight_after"),("n_wife","default","g_wife"),("n_wife","after quest 1","g_wife_after"),
    ("n_hunter","always","g_hunter"),("n_peasant","default","g_peasant"),("n_peasant","after quest 5, in his hut","g_peasant_after")]:
    g += f"| {E(who)} | {when} | {E(k)} |\n"
g += "\n# Awards (English)\n\n" + "".join(f"- {E(k)}\n" for k in ["a1","a2","a3","a4","a5","a6"])
w("scripts/greetings.md", g)

# ---------- zh-cn ----------
def po(s): return '"' + s.replace('\\','\\\\').replace('"','\\"') + '"'
out = 'msgid ""\nmsgstr ""\n"Project-Id-Version: The Exiles\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n"Language: zh-cn\\n"\n"Plural-Forms: nplurals=1; plural=0;\\n"\n\n'
seen = {}
for k,(en,zh) in T.items():
    if en in seen:
        assert seen[en]==zh, (k,en)
        continue
    seen[en]=zh
    out += f"#. {k}\nmsgid {po(en)}\nmsgstr {po(zh)}\n\n"
w("languages/zh-cn/the_exiles.po", out)
print(len(T), "strings;", len(seen), "po entries")
