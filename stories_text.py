# Texts of the camp's people and the time rifts, shared by gen_stories.py and the map (studio/pass/extras.py).
T = {}
def t(k, en, zh): T[k] = (" ".join(en.split()), zh); return k
E = lambda k: T[k][0]
q = lambda s: '"' + s.replace('"', '\\"') + '"'

# ---------------------------------------------------------------- titles and texts
t('ti_letters', "Letters home", "家书")
t('x_letters', """Half the camp wants to write home. They bring their letters to me and I put them in the box on the pillar,
  and there they stay, because the gate will not open. Still, a letter not written is worse than a letter not sent. Some
  are too shy to come to me. Would you ask the retainer's wife, the huntsman, Sir Gallant and Lord Kilburn for theirs?""",
  "营地里一半的人都想往家里写信。他们把信交给我，我放进柱子上的信匣，然后信就一直在那儿，因为门打不开。可不写，总比写了寄不出去更难受。有几个人不好意思来找我。你们能不能去找随从的妻子、猎手、加兰特爵士和科尔本勋爵，把他们的信收来？")
t('x_letters_wait', "Have you gathered them all? The box has room.", "都收齐了吗？匣子里还有地方。")
t('x_letters_done', """Four more. I will put them with the others. Perhaps one day the gate opens and I ride home with a full bag.
  Perhaps not. Here, the lord pays me for carrying letters I cannot carry; you have earned this more than I have.""",
  "又多了四封。我把它们和别的放在一起。也许哪天门开了，我背着满满一袋信骑回去。也许永远不会。领主给我送信的工钱，可我一封也送不出去，这份你们比我更该拿。")
t('ti_myletter', "A letter home", "一封家书")
t('x_l_wife', """To my mother in Tarn's Ford. I wrote that we are well and that the land is green. I did not write that I
  dream of the gate every night. Mothers should not have to read such things.""",
  "写给塔恩渡口的母亲。我写了我们都好，这里的土地很绿。我没写我每晚都梦见那道门。做母亲的不该读到这种话。")
t('x_l_hunter', """For my two boys. I drew them the snakes here, as long as a cart. They will think their father has gone mad.
  Good. Let them laugh.""", "给我那两个小子的。我给他们画了这里的蛇，有一辆车那么长。他们准以为他们爹疯了。好啊，让他们笑去吧。")
t('x_l_knight', """To my lord's steward, about my pay. Do not look at me like that. A man must keep his accounts, even at the
  end of the world.""", "写给我原来那位主人的管家，问我的薪饷。别这么看我。就算到了世界尽头，账也得算清楚。")
t('x_l_kilburn', """To my sister, at White Wolf. I told her I serve a good lord in a good cause. I would like that to stay
  true. Take it before I change my mind and write more.""", "写给白狼堡的妹妹。我告诉她，我在为一位好领主、一桩正事效力。我希望这话一直是真的。拿去吧，趁我还没改主意多写几句。")
t('ti_oldletters', "Old letters", "旧信")
t('x_oldletters', """Strange you should ask. Years ago, on this very mountain, the rain washed a box out of the slope: an old
  letter box, iron-bound, full of letters no one ever collected. To mothers, to sons, to a steward about some pay. I kept
  them; I could not say why. Now perhaps I can. Take this for your trouble, and leave the letters with me. They have
  waited long enough to be read.""",
  "你们问得真巧。好些年前，一场雨从这座山坡上冲出一只铁箍的旧信匣，里面装满了从没人取走的信。写给母亲的，写给儿子的，还有一封写给管家讨薪饷的。我一直留着，自己也说不上为什么。现在也许知道了。拿着这个，算是辛苦钱。信就留在我这儿吧，它们等人读，已经等得够久了。")

t('ti_banner', "The White Wolf banner", "白狼旗")
t('x_banner', """When the gate took us, my banner went with the pack train, and the pack train went down in the pass. The
  White Wolf of my house, the one my father carried. Something dragged it off; we found the pole broken by the cave in the
  foothills. If you go in there again, look for it. I would rather not stand at the lord's side without it.""",
  "穿过那道门的时候，我的旗子跟着驮队走，驮队在山口出了事。那是我家的白狼旗，我父亲举过的那面。有东西把它拖走了，我们在山脚洞口找到了折断的旗杆。你们要是再进那个洞，帮我找找。站在领主身边却没有它，我心里不踏实。")
t('x_banner_wait', "No sign of it? Look where the spiders keep what they take.", "还没找到？去蜘蛛藏东西的地方看看。")
t('x_banner_done', """That is it. Torn, and the wolf has lost an ear, but that is it. My thanks. Here, and do not argue: a
  knight pays his debts.""", "就是它。破了，狼还少了一只耳朵，可就是它。谢谢你们。拿着，别推辞，骑士欠的债要还。")
t('ti_rumors', "The rumors", "那些传言")
t('x_rumors', """You have been at the lord's side long enough now, so I will ask you what I cannot ask him. At court they said
  he paid the wizard Guthbert to kill the king. He says the letter was forged. I carried his banner for ten years. What do
  you think?""", "你们在领主身边待得够久了，我就问一件我不能问他的事。宫里有人说，他出钱让巫师古斯伯特去杀国王。他说那封信是伪造的。我替他扛了十年旗。你们怎么看？")
t('ti_innocent', "We believe him", "我们相信他")
t('x_innocent', """So do I. Or I want to, which is nearly the same. Let us not speak of it again.""",
  "我也信。或者说，我想信，差不多是一回事。这事我们别再提了。")
t('ti_doubt', "We are not sure", "我们说不准")
t('x_doubt', """Honest, at least. Neither am I. Keep it to yourselves; I will keep my eyes open. A man can serve a lord and
  still watch him.""", "至少你们说实话。我也说不准。这话别往外说，我会留个心眼。一个人可以替领主效力，同时也看着他。")

t('ti_trails', "Game trails", "兽道")
t('x_trails', """You killed the great snake; now I owe you more than a fang's worth. Help me learn this land. There are three
  places the beasts go that I have not seen myself: the hollow behind the long rise, the rock on the west downs, and the
  crest of the east ridge. Find the tracks and tell me where they lead.""",
  "你们杀了那条大蛇，我欠你们的不止一颗毒牙。帮我摸清这片地吧。野兽常去的地方有三处我还没亲眼见过：长坡后面的山洼、西边丘陵上的那块大石头，还有东岭的山脊。去找找兽迹，告诉我它们通到哪儿。")
t('x_trails_wait', "Three places. The hollow, the rock, the ridge.", "三个地方：山洼、大石头、山脊。")
t('x_trails_done', """Deer in the hollow, goats on the ridge, and something with claws on the rock. Now I know where to hunt and
  where not to. That will feed the camp through the winter. Take this, and my thanks.""",
  "山洼里是鹿，山脊上是野山羊，大石头那儿是带爪子的东西。这下我知道哪儿能打猎、哪儿不能去了。够营地过冬了。拿着，多谢。")
t('ti_tracks', "Tracks", "兽迹")
t('s_track1', "Deer tracks, many of them, going down into the hollow.", "很多鹿的脚印，一路往山洼里去。")
t('s_track2', "Claw marks on the rock, and old bones beneath it.", "石头上有爪痕，下面是一堆旧骨头。")
t('s_track3', "Goat droppings and a narrow trail along the crest.", "山羊的粪便，还有一条沿着山脊的窄道。")
t('s_track_idle', "Tracks of some animal.", "某种野兽的脚印。")

t('ti_husband', "My husband", "我丈夫")
t('x_husband_alive', """You found him. He says you bound his leg with your own hands. I have nothing to give you but this, and
  the words of a wife who did not become a widow. Thank you.""",
  "是你们找到了他。他说你们亲手给他包扎了腿。我没什么能给你们的，只有这个，还有一个没当成寡妇的妻子的一句谢谢。")
t('x_husband_dead', """You were the ones who found him. They told me he still held his token. I am glad he was not alone at the
  end, even if it was strangers who came. No, keep your words. Just sit with me a while.""",
  "是你们找到他的。他们说他手里还攥着信物。最后那会儿他不是一个人，就算来的是陌生人，我也高兴。别说了，就陪我坐一会儿吧。")

t('ti_past', "Where you came from", "你从哪儿来")
t('x_past', """From the west, beyond the forest. There was a lord there too, with a tall tower and a short temper. He took
  half of every harvest and then the other half. One night I saw your fires from a hill and thought: a new lord cannot be
  worse. I am still deciding whether I was right.""",
  "从西边，森林那头来的。那边也有个领主，塔修得高，脾气却短。每季收成他拿走一半，然后再拿走另一半。有天夜里，我在山头上看见你们的营火，心想：新来的领主总不会更糟吧。我到现在还没想好，当初是不是想对了。")

t('ti_visions', "Visions", "幻象")
t('x_visions', """Four knots in time, and you touched every one. A ruined gate, a town of stone, two brothers under one banner,
  and fire from the sky. You have seen the road this land will walk, all the way to my own door. Few have. Take this, and
  remember: what you saw is coming, but not yet.""",
  "四个时间的结，你们每一个都碰过了。倒塌的石门，石头的城镇，同一面旗下的两兄弟，还有从天而降的火。你们看见了这片土地要走的路，一直走到我家门口。很少有人见过。拿着这个，记住：你们看到的终会到来，只是还没到。")

t('n_rift', "A stone hanging in the air", "悬在空中的石头")
t('s_rift_near', "The air trembles here, and even the wind has stopped.", "这里的空气在发颤，连风都停了。")
t('v_rift1', """You touch the stone and the pass is gone. You stand at the gate, but it is old: moss covers the lintel, one
  upright has fallen, and young trees grow where the road was. No one has come through here in a very long time. Then the
  stone drops at your feet and it is today again.""",
  "你一碰那块石头，山口就不见了。你还站在石门前，可它老了：门楣上长满青苔，一根立柱倒在地上，原来的路上长出了小树。很久很久没人从这里走过了。然后石头落在你脚边，又回到了今天。")
t('v_rift2', """The tents are gone. Where they stood there are houses of stone, a market, a well with a roof over it.
  Children run past who have never heard of Varn. Over the gate of the town hangs a banner with a closed fist. Then the
  stone falls, and you smell the cookfire again.""",
  "帐篷不见了。原来扎帐篷的地方立着石头房子，有集市，有一口带顶棚的井。跑过去的孩子从没听说过瓦恩。镇门上挂着一面画着握拳的旗帜。然后石头落下，你又闻到了营火的味道。")
t('v_rift3', """Two young men face each other across a field, alike as brothers. Both carry the banner of the fist; behind
  one the sky is bright, behind the other it is dark. Neither will give way. Then the stone falls into the shallows, and
  the lake is quiet.""",
  "两个年轻人隔着一片原野对峙，长得像亲兄弟。两人都举着握拳的旗帜，一个身后天色明亮，一个身后一片阴暗。谁也不肯让步。然后石头落进浅水里，湖面又平静了。")
t('v_rift4', """Time moves again. In the instant before it does, you see a star fall burning into a far land, and things that
  are not men climbing out of the fire. Then the spiders around you finish their leap.""",
  "时间重新动了起来。就在那一刹那之前，你看见一颗星星燃烧着坠落在遥远的土地上，有不是人的东西从火里爬了出来。然后你身边的蜘蛛扑完了那一跃。")
t('n_banner_rag', "A torn banner caught on the rocks", "挂在石头上的破旗")
t('s_banner_rag', "A white wolf on a torn banner. You roll it up and take it.", "破旗上绣着一头白狼。你们把它卷起来带走了。")
t('s_banner_none', "Torn cloth caught on the rocks.", "挂在石头上的破布。")
t('n_rift_room', "The air where time stands still", "时间静止的地方")


t('ti_gossip', "How the camp is doing", "营地近况")
t('x_g_wife', """The grain is in, and I have not seen the children laugh like this since before the gate. We sleep in rows, but we
  sleep. My husband says it is a camp now, not a refuge. I told him a camp is what a refuge calls itself when it
  has stopped being afraid.""",
  "粮食运回来了，自从那道门出现，我就没见过孩子们这样笑。我们还是一排排地睡，可毕竟睡得着了。我丈夫说这里现在是个营地，不再是个避难所。我对他说，营地不过是避难所不再害怕之后换的名字。")
t('x_g_hunter', """Quiet at night, now. The hunting is better with the spiders gone from the site, and the nest east of the
  downs has gone strange: I see smoke over it, and my traps there come back empty. Someone lives in those holds, and
  they do not like us walking through.""",
  "夜里安静了。工地的蜘蛛清掉后，打猎好做了，可东边丘陵上的巢穴变得古怪：我看见那上面冒烟，我在那边下的套也总是空的。那些据点里有人住着，不喜欢我们从旁边走过。")
t('x_g_knight', """The men drill in the ring every morning now, and nobody has to be told. When the lord first raised the banner
  I thought it was for show. Now I see the lads glance at it before they swing. That is worth more than any wall.""",
  "如今每天清晨士兵们自己到校场操练，没人再催。勋爵刚升起军旗时，我以为不过是做做样子。现在我看到小伙子们挥剑之前都会瞥它一眼。这比任何城墙都管用。")
