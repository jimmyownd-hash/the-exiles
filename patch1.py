s=open('gen.py',encoding='utf-8').read()
def rep(a,b):
    global s
    assert a in s,(a[:70])
    s=s.replace(a,b,1)
rep('''t("tx_attack", """We had hardly left the pass when a pack of beasts fell on us. The beasts here are far bigger than those of Varn.
Or perhaps I was faint with hunger and my eyes deceived me.""",
  "我们刚过山口就碰上了一群野兽，这里的野兽可比维兰的大多了。不过也可能是我饿昏了头，看走了眼。")''',
'''t("tx_attack", """We had hardly left the pass when we stumbled on a nest of great snakes. The snakes here are far bigger than
those of Varn. Or perhaps I was faint with hunger and my eyes deceived me.""",
  "我们刚过山口就碰上了一窝大蛇，这里的蛇可比维兰的大多了。不过也可能是我饿昏了头，看走了眼。")''')
rep('''t("tx_bounty", """The beast that mauled our knight still prowls the pass, and the sentries dare not walk far at night. My lord has
promised a bounty to whoever kills it. If you are able, bring me its tusk as proof.""",
  "咬伤我们骑士的那头野兽还在山口一带转悠，夜里连哨兵都不敢走远。领主说了，谁能除掉它，就有赏金可拿。你们要是有这个本事，就把它的獠牙带回来给我看看。")''',
'''t("tx_bounty", """The snake that bit our knight still lurks in the pass, and the sentries dare not walk far at night. My lord has
promised a bounty to whoever kills it. If you are able, bring me its fang as proof.""",
  "咬伤我们骑士的那条大蛇还在山口一带出没，夜里连哨兵都不敢走远。领主说了，谁能除掉它，就有赏金可拿。你们要是有这个本事，就把它的毒牙带回来给我看看。")''')
rep('''t("tx_bounty_wait", "That beast is still alive. I heard it howl again last night.", "那头野兽还活着呢，昨天夜里我又听见它叫了。")''',
'''t("tx_bounty_wait", "That snake is still alive. I saw it again yesterday among the rocks.", "那条大蛇还活着呢，昨天我又在石头缝里看见它了。")''')
rep('''t("tx_bounty_done", """What a tusk! No wonder that knight said the beasts here are bigger than those of Varn. Here is the bounty my lord
promised. Please take it.""",
  "这么大的獠牙！怪不得那位骑士说这里的野兽比维兰的大。这是领主许下的赏金，请收下吧。")''',
'''t("tx_bounty_done", """What a fang! No wonder that knight said the snakes here are bigger than those of Varn. Here is the bounty my lord
promised. Please take it.""",
  "这么长的毒牙！怪不得那位骑士说这里的蛇比维兰的大。这是领主许下的赏金，请收下吧。")''')
rep('''t("j6", "Kill the beast that prowls Pillar Pass and bring its tusk to the Huntsman at the camp.",
  "除掉在界柱山口出没的野兽，并把它的獠牙带回营地交给探路的猎手。")''',
'''t("j6", "Kill the great snake that lurks in Pillar Pass and bring its fang to the Huntsman at the camp.",
  "除掉在界柱山口出没的大蛇，并把它的毒牙带回营地交给探路的猎手。")''')
rep('''t("a6", "Killed the beast of the pass", "除掉了山口的野兽")''','''t("a6", "Killed the great snake of the pass", "除掉了山口的大蛇")''')
rep('''t("i_tusk", "Beast's Tusk", "野兽的獠牙")
t("i_tusk_d", "Quest Item: A tusk longer than a man's hand.", "任务物件：一颗比手掌还长的獠牙。")''',
'''t("i_tusk", "Snake's Fang", "大蛇的毒牙")
t("i_tusk_d", "Quest Item: A fang longer than a man's hand.", "任务物件：一颗比手掌还长的毒牙。")''')
rep('''  reward_gold: 500
  reward_experience: 1500
  set_qbits: [{QB['q2done']}]''','''  reward_gold: 1000
  reward_experience: 3000   # = MM6 "Killed the Spider Queen" (3000 xp, 1000 gold)
  set_qbits: [{QB['q2done']}]''')
rep('''  reward_gold: 400
  reward_experience: 1000
  set_qbits: [{QB['bountydone']}]''','''  reward_gold: 500          # OpenYAMM bounties (Ogre Ears, Wyvern Horn) pay 500 gold and no experience
  set_qbits: [{QB['bountydone']}]''')
rep("# (scripts/global.lua). Gold and experience are placeholders until the mod can be played.",
    "# (scripts/global.lua). Rewards copy the nearest MM6 quest in OpenYAMM's own scripts (events/Global.lua).")
rep("ClearQBit(QBit(Q.q1)); SetQBit(QBit(Q.q1done)); reward(300, 1000)","ClearQBit(QBit(Q.q1)); SetQBit(QBit(Q.q1done)); reward(1000, 2000)   -- = Baa Candelabra")
rep("ClearQBit(QBit(Q.q3)); SetQBit(QBit(Q.q3done)); reward(600, 2000)","ClearQBit(QBit(Q.q3)); SetQBit(QBit(Q.q3done)); reward(2000, 2000)   -- = Goblinwatch Combination")
rep("reward(400, 1500); lord slot 3","reward(1000, 2000) (no early MM6 escort quest exists; the early tier is used); lord slot 3")
rep("RemoveItem(ITEM.stake); ClearQBit(QBit(Q.q5)); SetQBit(QBit(Q.q5done)); reward(1000, 3000)","RemoveItem(ITEM.stake); ClearQBit(QBit(Q.q5)); SetQBit(QBit(Q.q5done)); reward(1000, 3000)   -- = Spider Queen")
rep('local function reward(gold, xp) evt.ForPlayer(Players.All); AddValue(Gold, gold); AddValue(Experience, xp) end',
    '-- Same order as MM6 quests in Global.lua: experience to every member, gold once.\nlocal function reward(gold, xp) evt.ForPlayer(Players.All); AddValue(Experience, xp); evt.ForPlayer(Players.Current); AddValue(Gold, gold) end')
rep("-- 12 The beast of the pass: a named monster that drops the Beast's Tusk ({ITEM['tusk']}).",
    "-- 12 The great snake of the pass: one Cobra of the strongest kind (Cobra C, level 14); drops the Snake's Fang ({ITEM['tusk']}).\n-- Foothill Cave: the grain sacks other than the sealed one reuse MM6's own 'Flour Sack' events 1741/1742 (random food).")
rep("  - {{table: map_stats, append: tables/maps.yml}}\n","  - {{table: map_stats, append: tables/maps.yml}}\n  - {{table: bolster_maps, append: tables/bolster_maps.yml}}\n")
a=s.index('w("tables/maps.yml"'); b=s.index('# ---------- script draft')
s=s[:a]+open('maps_block.txt',encoding='utf-8').read()+s[b:]
open('gen.py','w',encoding='utf-8').write(s)
print("patched")
