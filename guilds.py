# The three companies of the first winter (exec'd by port327.py before the final topic slots): the Shadow Guild (Tolly),
# the Dragoons (Captain Hale, Sergeant Pike), the Brotherhood of the Fold (Mother Hild, Wat) and the camp's clerk Ansel,
# who sends the party to them, settles the winter grain between them and writes the end of it. Aldous knows what became
# of them. Hand-in topics carry quest markers; everything else is scripted talk.
GQ = dict(u1=150067, u2=150068, u3=150069, u_led=150047, u_board=150057, u_j0=150122, u_j2=150124, u_j3=150125,
          d1=150101, d2=150102, d3=150103, d_j1=150104, d_roll=150105, d_wyrm=150106, d_horn=150107, d_top=150108, d_j2=150109, d_j3=150110,
          f1=150111, f2=150112, f3=150113, f_j1=150114, f_j2=150115, f_j3=150116, f_bells=150117, f_first=150118, f_take=150119, f_leave=150120, f_oak=150121,
          c_j=150126, c_done=150127, c_three=150128, c_fold=150129, c_end=150130, c_bell=150131)
ROLL, HORN, CHIMES, WOOL, CLOAK, CROOK = 14118, 14119, 14124, 14125, 14126, 14127
def say(t, title, title_zh, *st): scripted[t] = (zh(title, title_zh), list(st)); topics[t] = {'number': t, 'title': title, 'text': 0}
def turn(t, title, title_zh, req, done, setq, clear, text, wait, xp, gold=0, item=0, take=0):
    hand(t, title, title_zh, dict(forb=[done], item=item, gold=gold, xp=xp, set=[done] + setq, clear=clear, text=text, wait=wait), req, consume=take)

# ---- the Shadow Guild: the journal and the markers for Tolly's three steps
say(61295, 'Join the Guild of Shadows', '加入暗影会',
    S(forb=[GQ['u_led'], GQ['u1']], text=zh("Join? You have not even been introduced. There is a camp of ours just north of here, or it used to be ours, before the Guildmaster found out that people can be robbed as well as chests. Their ledger is on the table there. Read it, and then ask me again.",
        "加入？你们连门都还没认呢。往北几步有个我们的营地，或者说，曾经是我们的，后来头目发现人和箱子一样可以抢。他们的账本就放在那儿的桌上，读完它，再来问我。"), set=[GQ['u_j0']]),
    S(req=[GQ['u_led']], forb=[GQ['u1']], text=scripted[61295][1][0]['text'], xp=500, set=[GQ['u1'], GQ['u_j2']], clear=[GQ['u_j0']]),
    S(req=[GQ['u1']], text=zh("You are in already. There is no badge. If we had badges, we would have to know who took them.", "你们已经入会了。没有徽章。要是有徽章，我们还得查是谁把徽章偷了。")))
_two = scripted.pop(61296)[1][0]; _three = scripted.pop(61297)[1][0]
turn(61296, "The Guildmaster's key", '头目的钥匙', [GQ['u1']], GQ['u2'], [GQ['u_j3']], [GQ['u_j2']], _two['text'], _two['wait'], 3000, take=14114)
turn(61297, 'The first oath', '第一誓言', [GQ['u2'], GQ['u_board']], GQ['u3'], [], [GQ['u_j3']], _three['text'], _three['wait'], 5000)

# ---- the Dragoons
say(61301, 'Dragoons without horses', '没有马的龙骑士',
    S(text=zh("Captain Hale, Ironfist's Dragoons. We came through the gate at a gallop. The horses did not. One moment I had a grey mare under me, and the next I was sitting on a hillside holding the reins. Forty riders, forty saddles, no horses. My lord was kind about it. He told us to wait for them. So we wait.",
              "我是黑尔队长，艾恩法斯特麾下龙骑士团。我们是疾驰着冲过石门的，马却没有过来。前一刻我胯下还骑着一匹灰色母马，后一刻我就坐在山坡上，手里攥着缰绳。骑手四十名，马鞍四十副，马一匹也没有。领主很体谅，叫我们等着。所以我们就等着。")))
say(61302, 'Ride with the Dragoons', '加入龙骑士团',
    S(forb=[GQ['d_j1'], GQ['d1']], text=zh("You want to ride with us? So do we. Very well, a trial. Half the stable no longer answers to me. Men who died of the winter cough are still standing their watch in there, because nobody ever relieved them. First bring me the muster roll. It is on the sergeant's desk in the bunk room.",
        "想和我们一起骑马？我们也想。好吧，先试试你们。马厩里有一半地方已经不听我的了。得冬咳死掉的弟兄还站在里面值勤，因为从来没人去换他们的岗。先把点名册给我拿来，它在铺房里军士的桌上。"), set=[GQ['d_j1']]),
    S(req=[GQ['d_j1']], text=zh("The bunk room is off the muster hall, to the south. Mind the ones in the bunks. They were good lads.", "铺房在集合大厅的南边。当心铺上躺着的那几位，他们都是好小伙子。")),
    S(req=[GQ['d_j2']], text=zh("Read the roll aloud at the duty post, at the mouth of the long stable. Every name. They will know what it means.", "到长马厩入口的值勤柱那儿，把名册大声念一遍，一个名字也别漏。他们会明白的。")),
    S(req=[GQ['d_j3'], GQ['d_wyrm'], GQ['d_top']], forb=[GQ['d_horn']], text=zh("You are back, and you have the horn? Then do not blow it down here. Take it up to the ring of stones on top of the mountain. That is where they would hear it.",
        "你们回来了，号角也在？那别在下面吹。带到山顶那圈石头中间去，只有在那儿，它们才听得见。")),
    S(req=[GQ['d_j3']], text=zh("Behind the eighth stall. Something dragged our remounts down there in the first week. Kill it, and look for the company horn. Then sound it on the mountain, in the ring of stones.", "在第八个马栏后头。头一个星期，有东西把我们的备用马都拖了下去。宰了它，再找找团里的号角，然后到山顶的石圈里把它吹响。")),
    S(req=[GQ['d3']], text=zh("Dragoons of Ironfist, dismount! ...Force of habit.", "艾恩法斯特龙骑士团，下马！……习惯了。")))
turn(61303, 'The muster roll', '点名册', [GQ['d_j1'], 150139], GQ['d1'], [GQ['d_j2']], [GQ['d_j1']],
     zh("Seven horses, and every one of them expected back. That is my own hand. You are Grooms of the Dragoons from today; it is the lowest rank we have, and the busiest. Now take the roll back inside. Go to the duty post in the long stable and read it aloud. Those men have stood their watch long enough.",
        "七匹马，每一匹都写着“应会归队”。这是我自己的笔迹。从今天起，你们就是龙骑士团的“马夫”了，这是最低的衔，也是最忙的。现在把名册带回去，到长马厩的值勤柱前念一遍。那些弟兄站岗站得够久了。"),
     zh("No roll, no Dragoons. It is on the sergeant's desk, in the bunk room.", "没有名册，就没有龙骑士团。它在铺房里军士的桌上。"), 2000)
turn(61304, 'The watch is relieved', '换岗', [GQ['d_j2'], GQ['d_roll']], GQ['d2'], [GQ['d_j3']], [GQ['d_j2']],
     zh("They fell out? In good order? ...Thank you. I should have done it myself. I could not read past the second name. You are Troopers now. One thing more. There is an eighth stall. I never put it on the roll. Whatever came up through its back wall took our remounts, and the company horn with them.",
        "他们解散了？队列整齐吗？……谢谢你们。这事本该我自己去做，可我念到第二个名字就念不下去了。你们现在是“骑兵”了。还有一件事：马栏一共有八个，第八个我从没写进名册。从它后墙钻上来的那个东西，拖走了我们的备用马，连团里的号角也一起拖走了。"),
     zh("The dead are still on their feet in there. The duty post, the roll, every name.", "死去的弟兄还站在里面。值勤柱，点名册，一个名字也别漏。"), 3000)
turn(61305, 'The horn on the mountain', '山顶的号角', [GQ['d_j3'], GQ['d_horn']], GQ['d3'], [], [GQ['d_j3']],
     zh("I heard it. We all heard it. And something answered, did it not? From the gate, a long way behind it. One of them, whinnying. Pike says it was the wind. Pike was crying. You are Dragoons, all of you. Take this cloak; it is cut for riding, but you may walk in it. We shall wait here until they come. I give you my word that we shall not turn into anything else in the meantime.",
        "我听见了，我们都听见了。有什么东西应了一声，对不对？从石门那边，很远很远的地方，有匹马在嘶鸣。派克说那是风，说的时候他在哭。你们都是“龙骑士”了，每一位都是。收下这件斗篷，它是照骑马裁的，走路穿也行。我们会一直在这儿等它们来。我向你们保证，这段日子里，我们绝不会变成别的什么人。"),
     zh("Not yet. The wyrm, the horn, and then the ring of stones on top of the mountain.", "还没完。先是那条龙，再是号角，最后到山顶的石圈里去。"), 5000, item=CLOAK)
say(61306, 'The long stable', '长马厩',
    S(forb=[GQ['d_roll']], text=zh("Sergeant Pike. Do not go west without the roll. The lads on watch in there will let nobody by who is not on it, and they do not listen, on account of having no ears. The bunk room is south. The tilting yard is north: walk, trot, canter, charge, in that order. The armoury opens to anyone who can do it.",
        "派克军士。没有名册就别往西走。里面值勤的小伙子不认名册以外的人，也不听劝，因为他们没有耳朵了。铺房在南边。演武场在北边：慢步、快步、跑步、冲锋，按这个顺序来，谁做得到，军械库就对谁开。")),
    S(req=[GQ['d_roll']], text=zh("It is quiet in there now. I went in and sat with them a while. Seven horses on the roll, and eight stalls. I told the captain so on the first day, and she told me to count again.",
        "里面现在安静了，我进去陪他们坐了一会儿。名册上七匹马，马栏却有八个。头一天我就跟队长说过，她叫我重新数。")))
say(61307, 'When you are gone', '以后的事',
    S(req=[GQ['d3']], text=zh("What happens to a company that waits too long? It has to eat. First you sell the oats, and next you stop a cart on the road, only to ask for bread. I have seen it. If in fifty years someone tells you the Dragoons were bandits in a cave, tell them they polished the saddles every week.",
        "一支队伍等得太久会怎么样？总得吃饭。先是卖掉燕麦，再是在路上拦下一辆大车，只为讨块面包。我见过。要是五十年后有人告诉你们，龙骑士团不过是一窝山洞里的强盗，你们就跟他说，那些马鞍他们每个星期都擦。")))

# ---- the Brotherhood of the Fold
say(61311, 'The Brotherhood of the Fold', '羊倌兄弟会',
    S(text=zh("Hild. I keep the Fold. When the gate took us, forty sheep came along and nobody asked them. We dug this house the first winter, shepherds and sheep together, for the warmth. You are looking for the sheep. Everyone does. Do not ask me about the sheep.",
              "我叫希尔德，这座羊圈归我管。石门把我们卷过来的时候，四十只羊也跟了来，谁也没问过它们愿不愿意。头一个冬天，羊倌和羊一起挖了这座屋子，挤着取暖。你们在找羊吧？谁都找。别问我羊的事。")))
say(61312, 'Join the Fold', '加入羊倌兄弟会',
    S(forb=[GQ['f_j1'], GQ['f1']], text=zh("We take anyone who will count honestly. But some of mine have stopped counting. They call themselves the Listeners. They have shut themselves in with the grain, and they sit in the white hall and listen to a stone. Go in for me. First bring me the bale from the wool loft, so I know you can walk through my house without breaking it.",
        "肯老老实实数羊的人，我们都收。可我这儿有些人已经不数羊了。他们管自己叫“倾听者”，守着粮食把门一关，坐在那座白厅里听一块石头说话。替我进去一趟。先把羊毛阁里的那捆羊毛拿来，好让我知道你们能在我家里走一圈，不把它拆了。"), set=[GQ['f_j1']]),
    S(req=[GQ['f_j1']], text=zh("The wool loft is north of the shearing floor. Wat is by the door, he will tell you the rule about the keys.", "羊毛阁在剪毛场的北边。沃特就在门口，钥匙的规矩他会告诉你们。")),
    S(req=[GQ['f_j2']], text=zh("Four bells on the shearing floor. The song is on the blanket in the wool loft. Ring them as the song goes.", "剪毛场上有四只铃。歌谣织在羊毛阁那条毯子上，照着歌谣敲。")),
    S(req=[GQ['f_j3'], GQ['f_first']], forb=[GQ['f_take'], GQ['f_leave']], text=zh("The First Listener is dead? Then there are the chimes, by the star. We made them to count sheep by. You decide. I have decided enough things.", "第一位倾听者死了？那星石旁边还有乐钟。那是我们做来数羊的。你们来决定吧，我决定过的事已经够多了。")),
    S(req=[GQ['f_j3']], text=zh("Every key hangs behind another door: dogs, water, oats, star. Follow them, and you will come to the white hall.", "每把钥匙都挂在另一扇门后头：狗、水、燕麦、星星。顺着找，就能走到那座白厅。")),
    S(req=[GQ['f3']], text=zh("Count them for me on your way out, would you? None? Good. That is what I get as well.", "出去的时候替我数一数羊，好吗？一只也没有？那就对了，我数的也是这个数。")))
turn(61313, 'The bale of wool', '那捆羊毛', [GQ['f_j1']], GQ['f1'], [GQ['f_j2']], [GQ['f_j1']],
     zh("That is Button's fleece. The red thread is mine. She was the last. ...You are Lambs of the Fold now; mind the step. The Listeners think this house began with their star. It did not. Ring the four bells on the shearing floor the way the song goes, and you will find where it began. The song is on the blanket in the loft.",
        "这是“纽扣”的毛，红线是我穿的。她是最后一只。……你们现在是羊圈的“羊羔”了，当心台阶。那些倾听者以为这座屋子是从他们那颗星开始的，才不是。照着歌谣敲响剪毛场上的四只铃，你们就会找到它真正开始的地方。歌谣就织在阁楼的毯子上。"),
     zh("The bale is in the wool loft, north of the shearing floor. It has a red thread in it.", "那捆羊毛在剪毛场北边的羊毛阁里，里面穿着一根红线。"), 2000, take=WOOL)
turn(61314, 'The first winter', '第一个冬天', [GQ['f_j2'], GQ['f_bells']], GQ['f2'], [GQ['f_j3']], [GQ['f_j2']],
     zh("You read my book, then. Good. Somebody ought to have. Now you know what we ate, and you are still standing here, so you are Shearers. The bread came from the men in red, and the marble came after the bread, and now there is a stone in there telling people what to want. Finish it. Go to the white hall and make it quiet.",
        "这么说，你们读了我的本子。好，总该有人读一读。现在你们知道我们吃过什么了，却还站在这儿没走，那你们就是“剪毛人”了。面包是红袍人送来的，面包之后来了大理石，如今里头有块石头在教人该想要什么。了结它吧，到白厅去，让那儿安静下来。"),
     zh("Wolf, lamb, ram, ewe. Even I can still do it. Ring them, and go and look in the night fold.", "狼、羊羔、公羊、母羊，连我都还记得。敲响它们，再去夜圈里看看。"), 3000)
turn(61315, 'The white hall', '白厅', [GQ['f_j3'], GQ['f_first']], GQ['f3'], [], [GQ['f_j3']],
     zh("Quiet, is it? I can hear the hill settle. You are Shepherds, then, the same as me, and there is nobody above a shepherd except the weather. Here is a crook. It is good for wolves and better for people. I will keep the doors open now, all of them. Some of the young ones still go and sit by the stone. They say they are only resting. I pretend I cannot hear what they hum.",
        "安静了，是吧？我都能听见山在往下沉。那你们就是“牧羊人”了，跟我一样，牧羊人上头再没有别人，只有老天爷的脸色。拿着这根牧杖，对付狼好用，对付人更好用。从今往后，我让所有的门都开着。有几个年轻的还是会去石头旁边坐着，说只是歇歇脚。他们嘴里哼的什么，我装作听不见。"),
     zh("It is not quiet yet. Dogs, water, oats, star.", "还没安静下来。狗、水、燕麦、星星。"), 5000, item=CROOK)
say(61316, 'The keys', '钥匙',
    S(text=zh("I'm Wat. I look after the lambs. There aren't any, so I look after the door. The rule is, every key hangs behind another door. The dogs have the bathhouse key. The rest you find by the picture on the lock: paw, drop, oats, star. The Listeners don't like it when you go past the straw. They used to be nice.",
              "我叫沃特，我管小羊。小羊没有了，所以我管门。规矩是这样的：每把钥匙都挂在另一扇门后头。浴室的钥匙在狗那儿，剩下的看锁上画的画：爪印、水滴、燕麦、星星。你们一走过草堆，倾听者就要不高兴了。他们以前人很好的。")))
say(61317, 'The song', '那首歌谣',
    S(forb=[GQ['f_bells']], text=zh("Mother Hild sings it when she thinks I'm asleep. It has the wolf in it first. It's on the blanket too, in the loft, only nobody finished the blanket.", "希尔德大娘以为我睡着了的时候会唱。歌里头一个就是狼。阁楼那条毯子上也有，就是一直没人把它织完。")),
    S(req=[GQ['f_bells']], text=zh("You rang them right! I heard it. All the dogs sat down.", "你们敲对了！我听见了，所有的狗都坐下了。")))

# ---- the camp's clerk
say(61321, 'The three companies', '三支队伍',
    S(text=zh("Ansel, clerk to the camp. I write down who came through the gate, and three lots of them have walked out of my book. Start with the shepherds in the south downs; ask for Mother Hild. They are the gentlest of the three, or they were. Then the Dragoons, who dug a stable under the empty mountain in the south-east. Leave the men who swore to nobody for last. They live on the high ground east of the south road, behind Tolly and his cellar hatch, and they fight better than they talk. Winter is coming, and all three want grain. I would like somebody to tell me who they are.",
              "我叫安塞尔，营地的书记。谁从石门里出来，我都记在册上，可有三拨人从我的册子里走掉了。先去找南边丘陵里的羊倌吧，找希尔德大娘。三家里数他们最和气，至少从前是。再去东南那座空山，龙骑士团在底下挖了个马厩。那些谁也不肯效忠的人，留到最后。他们待在南路东边的高地上，守着地窖口的是托利，那帮人动起手来，可比动嘴厉害。冬天快到了，三家都来要粮食。我很想有人告诉我，他们到底是些什么人。"), set=[GQ['c_j']], clear=[150140]))
say(61322, 'The winter grain', '过冬的粮食',
    S(forb=[GQ['f1'], GQ['c_done']], text=zh("I will not share out grain between people I have only heard rumours of. Join them, all three if they will have you, and come back. The shepherds in the south downs first. Mind what you say about sheep.", "只听过传闻的人，我可不会给他们分粮食。去加入他们吧，三家要是都肯收，就三家都进，然后再回来。先去南边丘陵里的羊倌那儿。提到羊的时候小心点。")),
    S(forb=[GQ['d1'], GQ['c_done']], text=zh("The shepherds took you in? Good. What about the Dragoons under the empty mountain, in the south-east?", "羊倌收下你们了？好。空山底下的龙骑士团呢？在东南边。")),
    S(forb=[GQ['u1'], GQ['c_done']], text=zh("Two of the three. The Guild of Shadows is left. Ask for Tolly, and if you see a silver spoon, it is mine.", "三家去了两家，还剩暗影会。去找托利，要是看见一把银勺子，那是我的。")),
    S(req=[GQ['u1'], GQ['d1'], GQ['f1']], forb=[GQ['c_done']], text=zh("So you have eaten with all three. Then you decide, because I cannot. There are ninety sacks to spare. Thirty each, and everybody is a little hungry until spring. Or all ninety to the Fold, who have the children, so that nobody there has to take bread from strangers again; and then the other two must find their own.",
        "这么说，三家的饭你们都吃过了。那就由你们来定吧，我定不了。能匀出来的有九十袋。一家三十袋，大家都得饿着点熬到开春。要么九十袋全给羊倌，孩子都在他们那儿，好让他们再也不用吃陌生人给的面包；那样的话，另外两家就得自己想办法了。")),
    S(req=[GQ['c_three']], text=zh("Thirty, thirty and thirty. The thieves counted it twice and it was right both times. They were quite upset.", "三十、三十、三十。那帮贼数了两遍，两遍都对，他们很不高兴。")),
    S(req=[GQ['c_fold']], text=zh("Ninety to the Fold. Captain Hale said it was correct and went away without her dinner. Tolly said nothing at all, and I have counted the spoons.", "九十袋全给了羊圈。黑尔队长说应该这样，晚饭没吃就走了。托利什么也没说，我已经把勺子点了一遍。")))
_c = [GQ['u1'], GQ['d1'], GQ['f1']]
say(61323, 'Thirty sacks to each', '每家三十袋', S(req=_c, forb=[GQ['c_done']], xp=3000, set=[GQ['c_done'], GQ['c_three']],
    text=zh("Fair, then. I shall write it down as fair. In my experience, that is what people write when nobody is happy.", "那就是公平了，我会照“公平”记上去。依我的经验，凡是谁都不高兴的时候，人们就写这两个字。")))
say(61324, 'All of it to the Fold', '全给羊倌', S(req=_c, forb=[GQ['c_done']], xp=3000, set=[GQ['c_done'], GQ['c_fold']],
    text=zh("For the children. Yes. I shall send the wagon tonight, before I think about it any longer.", "为了孩子们，对。我今晚就派车去，免得再想下去。")))
turn(61325, 'The chronicle', '编年册', [GQ['c_done'], GQ['u3'], GQ['d3'], GQ['f3']], GQ['c_end'], [], [GQ['c_j']],
     zh("All three, and to the very top? Then I can finish the page. Here: In the first year three companies kept apart from the camp, and did it no harm. One would not swear, one would not leave, and one would not say what it had eaten. The vanguard belonged to all of them. ...I have left the rest of the page empty. Something always happens to people who are left out of the book.",
        "三家都进了，还都做到了头？那这一页我可以写完了。你们听：立营第一年，有三支队伍不与营地同住，也不曾为害营地。一支不肯起誓，一支不肯离开，一支不肯说自己吃过什么。先遣队的诸位，三家都算自己人。……这一页剩下的地方我空着。没写进册子里的人，总会出点什么事。"),
     zh("Not yet. Come back when each of the three has nothing left to teach you.", "还不行。等三家都没什么可教你们的了，再来。"), 6000, gold=1000)
# ---- the chimes go up in the camp; the quartermaster's bell
say(61326, 'The chimes', '乐钟', S(req=[GQ['f_take']], forb=[GQ['c_bell']], take=CHIMES, xp=1500, set=[GQ['c_bell']],
    text=zh("Bells? The watch has been banging on a pot. I will have them hung by the notice board tonight. If they ring by themselves, I do not want to hear about it.", "铃铛？巡夜的一直在敲锅。今晚我就叫人挂到布告板旁边。要是它们自己响了，可别来告诉我。")))
# ---- the present: what became of them
say(61327, 'The three companies', '三支队伍',
    S(req=[GQ['c_end'], GQ['c_three']], text=zh("I have asked the Seer. Fifty years is a long time to be hungry and polite. The Dragoons waited until the last of them who had ever ridden was dead, and the young ones kept the cave and the name, and stopped carts. The Guild of Shadows forgot why it would not swear, and remembered only the locks. And the Fold... they say it is a temple now, and that the priests there make a sound like sheep. You shared the grain, though. Each of them had three good winters. He says that is more than most of us are given.",
        "我问过先知了。又饿又要讲体面，五十年实在太长。龙骑士团一直等到最后一个骑过马的人也死了，年轻人守着那个山洞和那个名号，开始在路上拦车。暗影会忘了自己当初为什么不肯起誓，只记得怎么开锁。至于那座羊圈……听说如今是一座神庙，里面的祭司会发出羊一样的叫声。不过你们把粮食分了，三家各过了三个好冬天。先知说，这已经比大多数人得到的多了。")),
    S(req=[GQ['c_end'], GQ['c_fold']], text=zh("I have asked the Seer. The Fold ate well for three winters, and there were children in it who never took bread from the men in red. They are the ones who left. Those who stayed built the temple, and the priests there make a sound like sheep. The Dragoons found their own grain, on other people's carts. The Guild of Shadows forgot why it would not swear, and remembered only the locks. He says you did not do it. He says it would have happened to anyone.",
        "我问过先知了。羊圈的人吃饱了三个冬天，有些孩子从来没吃过红袍人的面包，后来离开的就是他们。留下来的盖起了神庙，那里的祭司会发出羊一样的叫声。龙骑士团自己找到了粮食，在别人的大车上。暗影会忘了自己当初为什么不肯起誓，只记得怎么开锁。先知说，这不怪你们。他说换了谁，都会是这样。")))
POINTERS.update({
    150140: zh("Ansel, the camp's clerk, is looking for you. He sits near the notice board on the south side of the camp and has a question about three companies that left his book.", "营地书记安塞尔在找你们。他就在营地南边的布告板附近，想问问那三支从他册子里走掉的队伍。"),
    GQ['u_j0']: zh("Tolly at the cellar hatch wants you to read the ledger in the black camp on the high ground south-east of the camp, then speak to him.", "地窖口的托利要你们先去读营地东南高地上那处黑色营地里的账本，再回去找他。"),
    GQ['u_j2']: zh("Take the Guildmaster's key from the guildmaster in the Shadow Guild's hideout and bring it to Tolly at the cellar hatch.", "从暗影会隐蔽所的头目身上取得钥匙，带给地窖口的托利。"),
    GQ['u_j3']: zh("Find the hall of the first oath under the hideout, name the thief, and return to Tolly.", "找到隐蔽所底下的第一誓言大厅，指认出小偷，然后回去找托利。"),
    GQ['d_j1']: zh("Bring Captain Hale the muster roll from the bunk room of the Dragoons' stable, under the empty mountain in the south-east.", "从东南空山底下龙骑士团马厩的铺房里取来点名册，交给黑尔队长。"),
    GQ['d_j2']: zh("Read the muster roll aloud at the duty post of the long stable, then report to Captain Hale.", "在长马厩的值勤柱前念完点名册，然后向黑尔队长报告。"),
    GQ['d_j3']: zh("Kill what lives behind the eighth stall, find the company horn and sound it in the ring of stones on top of the mountain. Then return to Captain Hale.", "除掉第八个马栏后面的东西，找到团里的号角，在山顶的石圈里吹响它，再回去见黑尔队长。"),
    GQ['f_j1']: zh("Bring Mother Hild the bale of wool from the wool loft of the Shepherds' Fold in the south downs.", "从南边丘陵里羊圈的羊毛阁中取来那捆羊毛，交给希尔德大娘。"),
    GQ['f_j2']: zh("Ring the four bells of the shearing floor in the order of the song, see what opens, and return to Mother Hild.", "按歌谣的顺序敲响剪毛场上的四只铃，看看打开了什么，再回去见希尔德大娘。"),
    GQ['f_j3']: zh("Follow the keys through the Fold to the white hall, silence the First Listener, decide about the chimes, and return to Mother Hild.", "顺着一把把钥匙走到白厅，让第一位倾听者安静下来，决定乐钟的去留，再回去见希尔德大娘。"),
    GQ['c_j']: zh("Ansel the clerk wants to know who the three companies outside the camp are: the shepherds of the Fold in the south downs, the Dragoons under the empty mountain in the south-east, and the Guild of Shadows behind Tolly's hatch in the east. The gentlest first. Join them, settle the winter grain with Ansel, and rise to the top of all three.", "书记安塞尔想弄清营地外的三支队伍是些什么人：南边丘陵里的羊倌兄弟会、东南空山底下的龙骑士团，还有东边高地上托利守着的暗影会。最好从和气的开始。加入他们，和安塞尔商定过冬的粮食，并在三家都升到最高。"),
})
for n_, nm_, nz_, pic_ in [(7135, 'Captain Hale', '黑尔队长', 152), (7136, 'Sergeant Pike', '派克军士', 287), (7137, 'Mother Hild', '希尔德大娘', 260), (7138, 'Wat', '沃特', 273), (7139, 'Ansel', '安塞尔', 351)]:
    npc_out.append(dict(number=n_, name=zh(nm_, nz_), portrait=pic_))
for r in npc_out:
    if r['number'] == 7134: r['portrait'] = 372
    if r['number'] == 7116: r['portrait'] = 397
dump('tables/npcs.yml', npc_out, "# The people of the camp and of the three companies. Aldous (7109), the Seer's apprentice, stands in the Seer's house (450).\n")
GSLOTS = {7134: [61294, 61295, 61296, 61297, 61298], 7135: [61301, 61302, 61303, 61304, 61305, 61307], 7136: [61306], 7137: [61311, 61312, 61313, 61314, 61315],
          7138: [61316, 61317], 7139: [61321, 61322, 61323, 61324, 61325, 61326]}
# ---- the scout tied up in the hideout's back room: a person now, not a thing to click
say(61331, 'Cut him free', '给他松绑',
    S(forb=[150050], set=[150047, 150048, 150050], xp=500, text=zh("Perrin, scout. Thank you. They wanted to know what the camp knows. I told them nothing, mostly because I know nothing. Listen, though: the sword in the stone on the stepped hill is no legend. It will not come out for a clerk, but I have seen what it does for a man who braces his boot. And tell Lord Kilburn that these people are not his enemies. They are his deserters, and they are ashamed. I will see myself out, once my legs remember how.",
        "我是佩林，斥候。多谢了。他们想知道营地都知道些什么，我什么也没说，主要是因为我什么也不知道。不过你们听着：阶梯小丘上那把石中剑不是传说。它不会为一个书记出鞘，可我亲眼见过，有人把靴子蹬稳了去拔，它就松动了。还有，告诉科尔本勋爵，这些人不是他的敌人，是他的逃兵，他们心里有愧。等我的腿想起来该怎么走路，我自己会出去的。")),
    S(req=[150050], text=zh("Still here. My left leg has remembered. We are waiting for the right one.", "我还在呢。左腿想起来了，正在等右腿。")))
npc_out.append(dict(number=7140, name=zh('Scout Perrin', '斥候佩林'), portrait=276))
dump('tables/npcs.yml', npc_out, "# The people of the camp and of the three companies. Aldous (7109), the Seer's apprentice, stands in the Seer's house (450).\n")
GSLOTS[7140] = [61331]

# ---- 0.6.0 the people the party helped go where they belong: the three retainers and the scout to the camp, Pike to the drill ground
HOME_PERRIN, HOME_PIKE = 150141, 150142
_t61331 = scripted[61331][1]; _t61331[1]['forb'] = [HOME_PERRIN]
for _s in scripted[61306][1]: _s['forb'] = list(_s['forb']) + [HOME_PIKE]
say(61332, 'How are the legs?', '腿怎么样了？',
    S(req=[HOME_PERRIN], text=zh("Both of them came along in the end. I report to the notice board now: it does not move, it does not tie people up, and it tells me more than I tell it. If you go back down there, give Bob my regards.",
        "两条腿最后都跟来了。我现在归布告板管：它不走动，不绑人，告诉我的事比我告诉它的还多。你们要是再下去，替我向鲍勃问个好。")))
say(61333, 'Back at the camp', '回营以后',
    S(req=[150002], text=zh("I lost the others in the dark and the cold, and now I cannot get away from them. Somebody snores. I lie there and listen to it, and I would not trade it for a palace.",
        "那时候又黑又冷，我和大家走散了。现在倒好，想躲都躲不开。有人打呼噜，我就躺在那儿听着，拿座宫殿来我也不换。")))
say(61334, 'Back at the camp', '回营以后',
    S(req=[150002], text=zh("They let me mind the cookfire. I told them I had practice. Four nights I kept one going with wet wood and no pot, and nobody has complained about my fires since. About the stew, yes.",
        "他们让我看着灶火。我说我有经验：四个晚上，只有湿柴，连口锅都没有，火一次也没灭过。从那以后没人嫌我生的火。嫌炖菜的倒是有。")))
say(61335, 'The leg', '你的腿',
    S(req=[150023], text=zh("It aches before rain. My wife says that makes me the most useful man in the camp, and she hangs out the washing by it. I was sure I would die in that ravine. I had chosen a stone and everything.",
        "一要下雨就疼。我老婆说，那我就是营地里最有用的人了，她晾衣服全看我这条腿。在山沟里那会儿，我真以为自己要死了，连用哪块石头都挑好了。")))
say(61336, 'The drill ground', '操练场',
    S(req=[HOME_PIKE], text=zh("The captain sent me up here to teach the lads to ride. We have no horses, so I teach them to fall off. It is the harder half. When the horses come back, we shall be ready.",
        "队长派我上来教小伙子们骑马。我们没有马，我就先教他们怎么从马上摔下来，这是比较难的那一半。等马回来，我们就都准备好了。")))
GSLOTS[7140] = [61331, 61332]; GSLOTS[7136] = [61306, 61336]
GSLOTS.setdefault(7131, []).append(61333); GSLOTS.setdefault(7132, []).append(61334); GSLOTS.setdefault(7133, []).append(61335)
