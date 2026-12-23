# Turns the generated tables into the OpenYAMM 3.27 content mod (format 2, mod Lua API 1.0).
# Run by tools/make_mod.sh after every gen_*.py. What it changes and why:
# - An NPC has six topic places. Topics that are stages of one errand become one topic run by scripts/camp.lua.
# - The Seer (game NPC 794) has no free place under MAW, so his acolyte (7109, in the Seer's house 450) speaks for him.
# - Hirelings: npc.txt's join column is not a mod field; a mod NPC with a hirable profession and no topics is hired
#   in its house, so the tent retainers keep no topics.
# - No follower calls in the mod API: the peasant walks to the camp himself once he agrees (qbit 150098).
# - scripts/global.lua (draft) is replaced by scripts/camp.lua; the PO goes to languages/zh-cn/text/mod.po.
import yaml, re, os, json, shutil
M = 'out/mods/the_exiles/'
L = lambda p: yaml.safe_load(open(M + p, encoding='utf-8')) or []
topics = {r['number']: r for r in L('tables/npc_topics.yml')}
texts = {r['number']: r['text'] for r in L('tables/npc_texts.yml')}
hands = {r['topic']: r for r in L('tables/hand_ins.yml')}
npcs = L('tables/npcs.yml'); houses = L('tables/houses.yml')

po = open(M + 'languages/zh-cn/the_exiles.po', encoding='utf-8').read()
ZH = {}
for m in re.finditer(r'msgid "((?:[^"\\]|\\.)*)"\nmsgstr "((?:[^"\\]|\\.)*)"', po):
    if m.group(1): ZH[m.group(1)] = m.group(2)
unesc = lambda s: s.replace('\\"', '"').replace('\\n', '\n').replace('\\\\', '\\')
esc = lambda s: s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
ZH = {unesc(k): unesc(v) for k, v in ZH.items()}
def zh(en, cn): ZH[en] = cn; return en
def tx(n): return texts[n]

Q = dict(q1=150001, q1done=150002, q2=150003, q2done=150004, q3=150005, q3done=150006, q4=150007, q4done=150008,
         bar=150046, tav=150043, shr=150044, tow=150045, q5=150009, q5done=150010, lost1=150021, lost2=150022, lost3=150023, lost3dead=150024,
         p1=150031, p2=150032, p3=150033, letter=150034, spiders=150041, visited=150060,
         q0=150062, q0done=150063, banner=150080, banner_done=150081, innocent=150082, doubt=150083,
         sent=150075, oldletters=150096, r1=150091, r2=150092, r3=150093, r4=150094, read=150095,
         agreed=150098, told=150099)
IT = dict(timber=14113, ore=686, sulfur=212, token=14101, letter=14103, stake=14104, badge=14105, banner=14107)
ACOLYTE = 7109

# ------------------------------------------------------------------ stages
# A topic's stages run in order: the first whose QBits pass (and that has its item, if it takes one) runs. When none
# runs, the first whose QBits pass and that has a wait text says it. The topic shows while any stage's QBits pass.
def H(h):   # a hand-in record as a stage
    s = dict(req=h.get('requires_qbits', []), forb=h.get('forbids_qbits', []), take=h.get('consume_item', 0),
             gold=h.get('reward_gold', 0), xp=h.get('reward_experience', 0), item=h.get('reward_item', 0),
             set=h.get('set_qbits', []), clear=h.get('clear_qbits', []), text=h.get('text', ''),
             wait=h.get('not_ready_text', ''))
    return s
def S(req=(), forb=(), text='', **k):
    s = dict(req=list(req), forb=list(forb), take=0, gold=0, xp=0, item=0, set=[], clear=[], text=text, wait='')
    s.update(k); return s

scripted = {}   # topic -> (title, [stages])
def merge(first, *rest, title=None):
    st = [H(hands[first])] + [H(hands[n]) for n in rest]
    scripted[first] = (title or topics[first]['title'], st)
    for n in rest: topics.pop(n, None)
    for n in (first,) + rest: hands.pop(n, None)

for a, b in [(61216, 61217), (61222, 61223), (61245, 61246), (61243, 61244), (61257, 61258), (61259, 61260)]:
    merge(a, b)
# Every other hand-in also becomes a scripted topic: a hand-in topic shows only by its own rules, and these must hide.
for n in list(hands):
    scripted[n] = (topics[n]['title'], [H(hands.pop(n))])

# The acolyte, for the Seer.
t_days = zh("I am Aldous, the Seer's apprentice. I am learning from him how to read time, and since my master seldom "
            "speaks to visitors any more, I speak for him. The Seer speaks of places where time ties itself in a knot. He says roads are not the only thing that can "
            "be lost. Years can be lost as well. From this mountain he has seen a time that everyone has forgotten, when "
            "this kingdom did not yet exist and the house of Ironfist had only just come to Enroth. He has bound that knot "
            "to the rune stone beside this house. Touch it, and you will be there. But remember, nobody there knows you, "
            "and nobody there has heard of any king, so mind what you say.",
            "我叫奥尔达斯，是先知的学徒，跟着他学怎么看时间。师父如今很少和来客说话了，所以由我替他开口。"
            "先知说过，有些地方的时间是会打结的。他说迷失的不只是道路，有时候还有岁月。他在这座山上看见过一段被人遗忘的往事，"
            "那时这个王国还没有建立，艾恩法斯特家的人刚刚来到恩洛斯。他把那个结系在了屋旁的符文石上，只要碰一碰它，"
            "你们就到那边了。不过要记住，那边的人不认识你们，也不认识什么国王，说话最好小心一些。")
t_back = zh("Where you arrive, the air glimmers faintly. Touch that spot and you will be back at the Seer's door. If you "
            "cannot find it, I am afraid you will have to settle down over there.",
            "你们落脚的地方有一处微光，只要伸手碰一碰，就能回到先知的门前。要是找不到它，那你们就只好在那边安家落户了。")
t_van = zh("The Seer often sees things that everyone else has forgotten. In the year Lord Ironfist first came to this land, "
           "a vanguard did him a great service, yet nobody can tell you their names. It is a strange thing, but you are "
           "dressed exactly like the people he saw.",
           "先知常常能看见一些被人遗忘的事。艾恩法斯特领主刚来到这片土地的那一年，有一支先遣队帮了他很大的忙，"
           "可是谁也说不出他们的名字。说来也怪，你们的打扮倒和他看见的一模一样。")
scripted[61201] = ('Days gone by', [S(text=t_days, set=[Q['told']])])
topics.pop(61202, None)
scripted[61203] = ('The way back', [S(req=[Q['told']], text=t_back)])
scripted[61204] = ('The vanguard', [S(req=[Q['q5done']], text=t_van)])

# Lord Kilburn: the missing retainers, then the banner, under one topic.
missing_take = ("All was confusion when we came through the gate, and three of our people went astray. My men must "
    "guard the camp and cannot be spared, so I must ask you. Search the pass for them and bring me their tokens, so "
    "that I can mark them in the roll. One more thing. The third was wounded when we lost him. Look for him first, or "
    "you may be too late.")
dead = "Only two came back. The third... well. I will write to his family, if a letter can ever be sent. My lord told me to give you this reward. Please take it."
alive = "All three are safely back. That is good news indeed! I am in your debt. My lord told me to give you this reward. Please take it."
missing_wait = "Some of them are still missing. Please search the pass again."
need_lord = "My lord has not yet spoken for you. Present yourselves to him first."
req_title = zh('A request', '托付')
banner = scripted.pop(61252)[1] + scripted.pop(61253)[1]; topics.pop(61252); topics.pop(61253)
scripted[61215] = (req_title, [
    S(forb=[Q['q0done'], Q['q1'], Q['q1done']], text=need_lord),
    S(req=[Q['q0done']], forb=[Q['q1'], Q['q1done']], text=missing_take, set=[Q['q1']]),
    S(req=[Q['q1'], Q['lost1'], Q['lost2'], Q['lost3']], text=alive, gold=1000, xp=2000, takeall=IT['token'],
      set=[Q['q1done']], clear=[Q['q1']]),
    S(req=[Q['q1'], Q['lost1'], Q['lost2'], Q['lost3dead']], text=dead, gold=1000, xp=2000, takeall=IT['token'],
      set=[Q['q1done']], clear=[Q['q1']]),
    S(req=[Q['q1']], text=missing_wait)] + banner)
topics[61215]['title'] = req_title
# Guthbert: silent until the banner is back; then the rumors, and the choice (two topics) beside them.
guth = scripted.pop(61214)[1][0]; rum = scripted.pop(61254)[1][0]; topics.pop(61254)
scripted[61214] = ('Guthbert', [guth, rum])

# Lord Ironfist's orders: the pillars, the peasant he wants to see, the first hut, the agreement.
o = lambda n: n   # readability
pill_take = ("The pillars and the banner are ready, but my knights would rather hunt bears than carry timber. They say it "
    "is peasants' work. I had to give each of them a few jewels before they would lift a hand. What a pampered lot! Set "
    "up the pillars at the three boundary points in the pass and raise the banner, then give this letter to the "
    "messenger who waits by the gate. I will reward you well when it is done.")
pill_done = ("The pillars are up? And the banner is flying? Splendid! From this day the land belongs to King Ragnar. For "
    "the time being, of course, I shall look after it for him. Here is your reward. Please take it.")
pill_wait = "The pillars are not all standing yet, and they will not walk to the pass by themselves. Be off with you!"
hut_take = zh("A hut needs a foundation, and the site we chose is crawling with spiders. My knights say they came here to "
    "win new lands, not to move house for spiders. Clear the spiders away and bring me the first stake. I will reward "
    "you handsomely.",
    "要盖房子就得先打地基，可是选好的地基上偏偏爬满了蜘蛛。我的骑士们说，他们是来开疆拓土的，不是来给蜘蛛搬家的。"
    "你们去把那些蜘蛛清理干净，再把第一根木桩带回来给我。我会重重酬谢你们的。")
hut_wait = "No stake, no foundation. No foundation, no hut. And that peasant says that with no hut, no one will come. Be off with you."
hut_done = ("The first hut in the valley is finished at last! It is only straw and sticks, but it is a hut. Take this badge. "
    "Whoever sees it will know that you were my vanguard. As for the valley, I mean to name it after my cousin. The town "
    "had better carry our family name for now. If it comes to nothing, the King's name will not be shamed.")
peas_wait = zh("The huntsman tells me there is a peasant at the edge of the valley who talks a great deal. Find him and "
    "bring him to me.", "猎手说山谷边有个话很多的农夫。去找到他，叫他来见我。")
words = tx(61209); agree = tx(61211)
pill_wait2 = zh("The pillars stand? Good. But has the messenger at the gate got my letter? Give it to him first, and then come to me. Be off with you!",
    "界柱都立好了？不错。可是门口那个信使拿到我的信了吗？先把信交给他，再来见我。快去吧！")
pill_wait3 = zh("Are all three pillars standing in the pass, and has my letter reached the messenger by the gate? Until both are done, be off with you!",
    "三根界柱都立在山口了吗？我的信送到门口的信使手里了吗？两件事都办完以前，别来见我，快去吧！")
orders_title = zh('Your orders', '差遣')
scripted[61208] = (orders_title, [
    S(req=[Q['q2done']], forb=[Q['q3'], Q['q3done']], text=pill_take, item=IT['letter'], set=[Q['q3']]),
    S(req=[Q['q3'], Q['p1'], Q['p2'], Q['p3'], Q['letter']], text=pill_done, gold=2000, xp=2000,
      set=[Q['q3done']], clear=[Q['q3']], wait=pill_wait3),
    S(req=[Q['q3'], Q['p1'], Q['p2'], Q['p3']], text=pill_wait2),
    S(req=[Q['q3']], text=pill_wait),
    S(req=[Q['q4'], Q['agreed']], text=words, gold=1000, xp=2000, set=[Q['q4done']], clear=[Q['q4']]),
    S(req=[Q['q4']], text=peas_wait),
    S(req=[Q['q4done']], forb=[Q['q5'], Q['q5done']], text=hut_take, set=[Q['q5']]),
    S(req=[Q['q5'], Q['spiders']], take=IT['stake'], text=hut_done, gold=1000, xp=3000, item=IT['badge'],
      set=[Q['q5done']], clear=[Q['q5']], wait=hut_wait),
    S(req=[Q['q5']], text=hut_wait),
    S(req=[Q['q5done']], text=agree)])
topics[61208]['title'] = orders_title
for n in (61209, 61210, 61211): topics.pop(n, None)

let_ok = ("Is this my lord's letter to King Ragnar? Give it to me, and I will put it in the box on the pillar. I shall "
    "stay here on watch. The moment the gate opens, I will be the first one through with the letters.")
scripted[61218] = ('The letter', [S(req=[Q['q3']], forb=[Q['letter']], take=IT['letter'], text=let_ok, set=[Q['letter']],
                                    wait="I have no letter to carry yet. I can only wait.")])
peas_give = ("While I was scouting the valley I came upon a wandering peasant. He is the first stranger we have met since "
    "we came here. He has two good hands and will not work, but he has a great deal to say. I think my lord will want "
    "to see him. Go to the edge of the valley and bring him back to camp.")
scripted[61221] = ('The peasant', [S(req=[Q['q3done']], forb=[Q['q4'], Q['q4done']], text=peas_give, set=[Q['q4']]),
                                   S(req=[Q['q4done']], text="He has gone to the camp? Then this valley will soon be a busy place.")])
secret = zh("Your lord wishes to know how to bring in people who will serve him? That secret is not to be had for nothing. "
    "Very well, I will go to his tent myself. I mean to bargain with him face to face.",
    "你们的领主想知道怎样才能让人来替他干活吗？这个秘密可不能白白告诉他。算了，我自己去他的帐篷走一趟，价钱我要当面跟他谈。")
scripted[61224] = ('The secret', [S(req=[Q['q4']], forb=[Q['agreed']], text=secret, set=[Q['agreed']])])

# Lord Kilburn's two texts become one.
texts[61212] = zh(texts[61212] + '\n\n' + texts[61213], ZH[texts[61212]] + '\n\n' + ZH[texts[61213]])
topics.pop(61213); texts.pop(61213)

# ------------------------------------------------------------------ places
slots = {
    7101: [61205, 61206, 61207, 61242, 61208, 61243],
    7102: [61212, 61214, 61215, 61250, 61255, 61256],
    7103: [61216, 1557, 1559],
    7104: [61241, 61218, 61245, 1565],
    7105: [61219, 61249, 1515, 1529, 1533, 1521],
    7106: [61247, 61259, 61280],
    7107: [61220, 61222, 61221, 61248, 61257, 1523],
    7108: [61224, 61261, 61281],
    ACOLYTE: [61201, 61203, 61204, 61251, 61262],
    7134: [61294, 61295, 61296, 61297, 61298],
}

used = {t for v in slots.values() for t in v}
for n in list(topics):
    assert n in used, f'topic {n} has no place'
for n in used:
    assert n < 2000 or n in topics, f'topic {n} in a place but not a topic'
for n in scripted: topics[n]['text'] = 0
textrefs = {topics[n]['text'] for n in topics}
for n in list(texts):
    if n not in textrefs: texts.pop(n)

# NPCs: the acolyte; portraits as numbers; hirelings keep only their profession.
npc_out = []
for r in npcs:
    r = dict(r); r.pop('joins', None)
    if 'portrait' in r: r['portrait'] = int(r['portrait'])
    npc_out.append(r)
acol_name = zh('Aldous', '奥尔达斯'); acol_title = zh("The Seer's Apprentice", '先知的学徒')
npc_out.append(dict(number=ACOLYTE, name=acol_name, portrait=9879, house=450, title=acol_title))
# ---- the lost retainers are people now (0.2.4): talk to them, take the token; no more clicking ashes
LOSTS = [
    (7131, 61271, 'lost1', 'Retainer Brannock', '随从布兰诺克', 280,
     'You are from the camp? Thank the saints. I lost the others in the dark and the cold. Take my token, so the lord knows I lived. I can find the way back myself now.',
     '你们是营地来的？谢天谢地。我在黑夜和寒冷里和其他人走散了。拿着我的信物，好让领主知道我还活着。现在我自己能走回去了。'),
    (7132, 61272, 'lost2', 'Retainer Tavish', '随从塔维什', 274,
     'I kept the fire going and waited. I did not think anyone would come. Here is my token. Tell the lord that Tavish held his post, and I will follow you down.',
     '我一直守着火堆等着。没想到真的有人会来。这是我的信物。告诉领主，塔维什守住了岗位，我随后就下山。'),
    (7133, 61273, 'lost3', 'Wounded Retainer Hob', '受伤的随从霍布', 399,
     'My leg... do not stay for me. Take my token to the lord. Bind it up and I will limp back along the road, slowly.',
     '我的腿……别为我耽搁。把信物带给领主。包扎一下，我会沿着路一瘸一拐地走回去，慢一点。')]
LOSTQ = dict(lost1=Q['lost1'], lost2=Q['lost2'], lost3=Q['lost3'])
for npc, top, key, nm, nmzh, pic, en, cn in LOSTS:
    npc_out.append(dict(number=npc, name=zh(nm, nmzh), portrait=pic))
# The camp's own faces (tools/portraits.py writes assets/icons_x2/npc98xx.png): numbers no portrait of the game has.
FACE = {7101: 9871, 7102: 9872, 7103: 9873, 7104: 9874, 7105: 9875, 7106: 9876, 7107: 9877, 7108: 9878}
for r in npc_out:
    if r['number'] in FACE: r['portrait'] = FACE[r['number']]
# Retainers and the camp's other house keepers wear the game's own portraits (npc.txt Pic), so every house shows a face.
VANILLA = {7111: 9884, 7112: 9885, 7113: 9886, 7114: 9887, 7115: 427, 7116: 128}
for r in npc_out:
    if r['number'] in VANILLA: r['portrait'] = VANILLA[r['number']]
for n, nm, nmzh, pic, hs in [(7121, 'Farmer Dean', '农夫迪恩', 9880, 2103), (7122, 'Healer Wolf', '医师沃尔夫', 9881, 2104),
                             (7123, 'Drillmaster Cole', '教官科尔', 9882, 2105), (7124, 'Smith Tobin', '铁匠托宾', 9883, 2106)]:
    npc_out.append(dict(number=n, name=zh(nm, nmzh), portrait=pic, house=hs))
# The engine now wants a mod's icons named <mod>_..., and it looks an NPC's face up only as npc<number>, so a mod's own
# NPC faces cannot be found. Every NPC wears a portrait of the game itself (the own art stays in art/portraits).
OWN2GAME = {n: n - 2700 for n in range(9871, 9888)}   # own faces: npc7171..7187.png, inside the mod's idRanges npcs
for r in npc_out:
    if r.get('portrait') in OWN2GAME: r['portrait'] = OWN2GAME[r['portrait']]
# House pictures: MM6's own interiors (house_animations.txt video names).
VIDEO = {2101: 'throne01', 2102: 'genstpor', 2103: 'roompor1', 2104: 'temppoor', 2105: 'train5', 2106: 'blckspor'}
# Services reuse New Sorpigal's rows of house_rules.txt (temple 23, training 20, weapon shop 22); stock stays our own.
ROW = {'Temple': 23, 'Training': 20, 'Weapon Shop': 22}
for h in houses:
    h['type_index'] = ROW.get(h['type'], 0); h.pop('val', None); h.pop('a', None)
    # video is the house picture (house_data Picture column): MM6's circus tent (484) and hermit's hut (435).
    h['video'] = VIDEO.get(h['number'], 'roompor2')

def dump(path, rows, head=''):
    open(M + path, 'w', encoding='utf-8').write(head + yaml.safe_dump(rows, allow_unicode=True, sort_keys=False, width=1000))
# Shops, the hall and the temple show their keeper the MM6 way (portrait, "Name, Title", the menu at once): the keeper is
# written on the house, not an NPC standing in it (an NPC makes the house open on a talk with no topics).
KEEPER = {2104: (7122, 'Wolf', '沃尔夫', 'Healer', '医师'), 2105: (7123, 'Cole', '科尔', 'Drillmaster', '教官'),
          2106: (7124, 'Tobin', '托宾', 'Smith', '铁匠')}
for h in houses:
    if h['number'] in KEEPER:
        nn, nm, nmzh, tt, ttzh = KEEPER[h['number']]
        pic = [r['portrait'] for r in npc_out if r['number'] == nn][0]
        h['proprietor_name'] = zh(nm, nmzh); h['proprietor_title'] = zh(tt, ttzh); h['proprietor_picture'] = pic
npc_out[:] = [r for r in npc_out if r['number'] not in (7122, 7123, 7124)]
dump('tables/npcs.yml', npc_out, "# The camp's people on MM6 portraits; the six tent retainers are hired in their tents "
     "(a profession, no topics). Aldous (7109), the Seer's apprentice, stands in the Seer's house (450) and speaks for him.\n")
# The four ways in: a house each, so the door shows its picture first; "go inside" is the house's extra exit (to the
# map's start), closing the house is staying out.
import os
from PIL import Image
for n, key, nm, cn, mp in ((2107, 'fold', "The Shepherds' Fold", '羊倌圈', 9685), (2108, 'stable', "The Dragoons' Stable", '龙骑士团马厩', 9684),
                           (2109, 'hide', 'The Unsworn Hideout', '暗影会', 9683), (2110, 'cave', 'Foothill Cave', '山脚洞穴', 9681)):
    os.makedirs(M + 'assets/icons_x2', exist_ok=True)
    Image.open(f'art/entrance/{key}.jpg').convert('RGB').resize((920, 688), Image.LANCZOS).save(f'{M}assets/icons_x2/the_exiles_ent_{key}.png')
    houses.append({'number': n, 'type_index': 0, 'type': 'House', 'map': 9682, 'name': zh(nm, cn), 'exit_picture': 1, 'exit_map': mp,
                   'enter_text': zh('Go inside', '进去'), 'exit_restriction': -1, 'picture': f'the_exiles_ent_{key}'})
# Homes stay quiet (player feedback, 0.7.1): only the four ways into a dungeon have a sound of their own.
HS = {2107: 'faerie_ring', 2108: 'wagons', 2109: 'graveyard', 2110: 'demon_cave'}
for h in houses:
    if h['number'] in HS: h['enter_sound'] = 'the_exiles_fx_' + HS[h['number']]
dump('tables/houses.yml', houses)
dump('tables/npc_topics.yml', [topics[n] for n in sorted(topics)])
dump('tables/npc_texts.yml', [{'number': n, 'text': texts[n]} for n in sorted(texts)])
dump('tables/npc_topic_slots.yml', [{'target': f'engine:npc/{npc}', 'topics': t} for npc, v in slots.items() for t in v],
     "# Each NPC's topics, at most six. Topics 1515-1565 are the game's Expert teachers.\n")

# ------------------------------------------------------------------ guidance (0.2.0)
# Each step of the main line now says where to go next, and a journal line holds it until the next giver is met.
# The lord gives the spiders' task with the first hut's news, and the look beyond the forest with the badge.
P = dict(kil=150051, qm=150052, lord=150053, hunt=150054)
def stage(topic, pred):
    for s in scripted[topic][1]:
        if pred(s): return s
    raise SystemExit('guidance: no stage in %d' % topic)
def cat(a, en, cn):
    assert a in ZH, 'no zh for: ' + a[:60]
    return zh(a + ' ' + en, ZH[a] + cn)
s = stage(61242, lambda s: Q['q0done'] in s['set']); s['set'].append(P['kil'])
stage(61215, lambda s: Q['q1'] in s['set'])['clear'].append(P['kil'])
for s in scripted[61215][1]:
    if Q['q1done'] in s['set']:
        s['set'].append(P['qm'])
        s['text'] = cat(s['text'], "The Quartermaster in the supply tent on the west rise is worried sick about the grain. "
                        "Go and see him.", "西边高处补给帐篷里的补给官正为粮食急得要命，你们去看看他吧。")
stage(61216, lambda s: Q['q2'] in s['set'])['clear'].append(P['qm'])
s = stage(61216, lambda s: Q['q2done'] in s['set']); s['set'].append(P['lord'])
s['text'] = cat(s['text'], "My lord has been asking for you. Go up to his tent.", "领主一直在打听你们，去他的大帐一趟吧。")
stage(61208, lambda s: Q['q3'] in s['set'])['clear'].append(P['lord'])
s = stage(61208, lambda s: Q['q3done'] in s['set']); s['set'].append(P['hunt'])
s['text'] = cat(s['text'], "One more thing. My huntsman has come across someone in the valley. Ask him about it; you "
                "will find him by the tents on the south side of the camp.",
                "还有一件事。我的猎手在山谷里撞见了一个人，你们去问问他。他就在营地南边的帐篷旁。")
stage(61221, lambda s: Q['q4'] in s['set'])['clear'].append(P['hunt'])
s = stage(61208, lambda s: Q['q4done'] in s['set']); s['set'].append(Q['q5'])
s['text'] = cat(s['text'], hut_take, ZH[hut_take])
Q6 = 150064
west = stage(61243, lambda s: Q6 in s['set'])
s = stage(61208, lambda s: Q['q5done'] in s['set']); s['set'] += [Q6, 150140]
s['text'] = cat(s['text'], west['text'], ZH[west['text']])
POINTERS = {
    P['kil']: zh("Lord Ironfist told you to speak to Lord Kilburn, his captain, who is at the Lord's Tent.",
                 "艾恩法斯特领主让你们去找他的副手科尔本勋爵，勋爵就在主帐。"),
    P['qm']: zh("Lord Kilburn says the Quartermaster in the supply tent on the west rise of the camp is worried about the "
                "grain. Go and see him.", "科尔本勋爵说，营地西边高处补给帐篷里的补给官正为粮食发愁，去找他问问。"),
    P['lord']: zh("The Quartermaster says Lord Ironfist has new orders for you. See him in the Lord's Tent.",
                  "补给官说艾恩法斯特领主有新的差遣，去主帐见他。"),
    P['hunt']: zh("Lord Ironfist says his huntsman has found someone in the valley. Ask the huntsman by the tents on the "
                  "south side of the camp.", "艾恩法斯特领主说，他的猎手在山谷里发现了一个人。去营地南边帐篷旁问问猎手。"),
}

# ------------------------------------------------------------------ quest markers (0.2.2)
# The game draws a quest marker (a grey ?, gold when it can be handed in, also on the journal map) only for a topic
# that is a hand_ins record. So every step that ends a journal quest is a hand-in topic again; giving a quest, waits
# and talk stay scripted. Slots are re-laid so that no NPC has more than six topics.
def para(*parts):
    en = '\n\n'.join(parts); return zh(en, '\n\n'.join(ZH[x] for x in parts))
def flavor(n): return texts[n]
HANDS = []
def hand(topic, title_en, title_zh, st, requires, consume=0, count=1):
    zh(title_en, title_zh)
    r = {'topic': topic, 'requires_qbits': list(requires), 'forbids_qbits': [q for q in st['forb']],
         'consume_item': consume, 'consume_count': count, 'reward_item': st['item'], 'reward_gold': st['gold'],
         'reward_experience': st['xp'], 'set_qbits': list(st['set']), 'clear_qbits': list(st['clear']),
         'text': st['text'], 'show': 'quest_state'}
    if st.get('wait'): r['not_ready_text'] = st['wait']
    HANDS.append(r)
    topics[topic] = {'number': topic, 'title': title_en, 'text': 0}
def take_out(topic, pred):
    st = scripted[topic][1]
    for i, s in enumerate(st):
        if pred(s): return st.pop(i)
    raise SystemExit('markers: no stage in %d' % topic)

# Lord Ironfist: the gate (with this land and King Ragnar), serve, orders, pillars, the first hut, beyond the forest.
scripted[61207] = (topics[61207]['title'], [S(text=para(flavor(61207), flavor(61205), flavor(61206)))])
hand(61242, scripted[61242][0], ZH.get(scripted[61242][0], '我们来效力'), take_out(61242, lambda s: True), [Q['q0']])
scripted.pop(61242)
hand(61209, 'The pillars', '界柱', take_out(61208, lambda s: Q['q3done'] in s['set']),
     [Q['q3'], Q['p1'], Q['p2'], Q['p3'], Q['letter']])
# The peasant's news now ends at the peasant (he goes to the lord himself); the lord then gives the first hut.
q4done = take_out(61208, lambda s: Q['q4done'] in s['set'])
hut = take_out(61208, lambda s: Q['q5done'] in s['set'])
hand(61211, 'The first hut', '第一间茅屋', hut, [Q['q5']], consume=IT['stake'])
HANDS[-1]['forbids_qbits'] = []
west = take_out(61243, lambda s: 150065 in s['set'])
hand(61244, 'Beyond the forest', '森林那边', west, [150064, 150066])
scripted.pop(61243)
P5 = 150055
for s in scripted[61208][1]:
    if s['req'] == [Q['q4done']] and Q['q5'] in s['set']:
        s['text'] = q4done['text']; s['gold'] = 1000; s['clear'] = [P5]
# the peasant: the secret is the hand-in of "Find the peasant".
sec = take_out(61224, lambda s: True); scripted.pop(61224)
sec.update(set=[Q['agreed'], Q['q4done'], P5], clear=[Q['q4']], xp=2000, forb=[Q['agreed']])
sec['text'] = cat(sec['text'], "Tell your lord I am on my way.", "去告诉你们的领主，我这就动身。")
hand(61224, topics[61224]['title'], ZH.get(topics[61224]['title'], '秘密'), sec, [Q['q4']])
POINTERS[P5] = zh("The peasant is on his way to Lord Ironfist. Go to the Lord's Tent and hear what they agree.",
                  "农夫已经动身去见艾恩法斯特领主了。去主帐听听他们谈得怎么样。")

# Lord Kilburn: his introduction and his letter join "A request"; the retainers and the banner are hand-ins.
req = scripted[61215][1]
one = take_out(61215, lambda s: Q['q1done'] in s['set'] and Q['lost3'] in s['req'])
take_out(61215, lambda s: Q['q1done'] in s['set'])
one['text'] = cat(zh("All of them are accounted for now, one way or another. I have marked them in the roll. My lord "
                     "told me to give you this reward. Please take it.",
                     "总算都有了下落，不管是死是活。我已经把他们记进名册了。领主吩咐我把这份赏赐交给你们，请收下。"),
                  "The Quartermaster in the supply tent on the west rise is worried sick about the grain. Go and see him.",
                  "西边高处补给帐篷里的补给官正为粮食急得要命，你们去看看他吧。")
one['forb'] = []
hand(61263, 'The missing retainers', '失散的随从', one, [Q['q1']], consume=IT['token'], count=3)
ban = take_out(61215, lambda s: Q['banner_done'] in s['set'])
hand(61253, 'The White Wolf banner', '白狼旗', ban, [Q['banner']], consume=IT['banner'])
HANDS[-1]['forbids_qbits'] = []
letter_k = scripted.pop(61250)[1]
req[:] = [s for s in req if s['req'] or s['forb']]      # keep every stage that tests something
req[1:1] = letter_k
req.append(S(text=texts[61212]))
for s in req:
    if s['text'] == need_lord or s['text'] == ZH.get(need_lord): pass

# The Quartermaster: the grain's return is a hand-in.
g = take_out(61216, lambda s: Q['q2done'] in s['set'])
hand(61217, 'The grain sack', '粮袋', g, [Q['q2']], consume=14102)
HANDS[-1]['forbids_qbits'] = []

# The messenger: the letters' return.
l = take_out(61245, lambda s: 150075 in s['set'])
hand(61246, 'The letters', '家书', l, [150070, 150071, 150072, 150073, 150074])

# The huntsman: the valley and his letter join "The peasant"; the bounty and the trails are hand-ins.
hp = scripted[61221][1]
hp[0:0] = scripted.pop(61248)[1]
hp.append(S(text=texts[61220]))
b = take_out(61222, lambda s: 150012 in s['set'])
hand(61223, 'The great snake', '大蛇', b, [150011], consume=14106)
HANDS[-1]['forbids_qbits'] = []
tr_ = take_out(61257, lambda s: 150089 in s['set'])
hand(61258, 'The trails', '兽径', tr_, [150085, 150086, 150087, 150088])

# 0.4.2 building the camp: the Quartermaster, the retainer's wife and the huntsman take materials; a building stands.
zh('The Gilded Ring of Absolutely Nothing', '绝无用处的镀金戒指'); zh('Gold, gems, a fine engraving of the Unsworn eye. It does nothing whatsoever. Won in the deepest vault of the Unsworn hold.', '黄金、宝石、精细雕刻的暗影会之眼。它什么用也没有。得自暗影会地窖最深处的宝库。')
zh('The Cloak of Midnight and Moderate Drafts', '午夜与微风斗篷'); zh('Black velvet, silver thread, a collar that stands up by itself. It gives no protection at all, only presence. Won in the deepest vault of the Unsworn hold.', '黑天鹅绒，银线刺绣，领子自己就能立起来。毫无防护，只有气场。得自暗影会地窖最深处的宝库。')
zh('The Medallion of Having Done It', '“我办到了”勋章'); zh('A heavy gold medallion, engraved: I solved the Unsworn hold and all I got was this medallion. It is worth every step.', '一枚沉甸甸的金勋章，上面刻着：我破解了暗影会地窖，只得到了这枚勋章。每一步都值得。')
zh('Timber', '木材'); zh("Guildmaster's Key", '头目的钥匙'); zh('Quest Item: A black iron key with a lidless eye on the bow. It opens the strongroom of the Unsworn.', '任务物品：一把黑铁钥匙，柄上刻着一只没有眼睑的眼睛。能打开暗影会的保险室。'); zh("Quest Item: A trimmed log, good for the camp's frames and beams.", '任务物品：一根修整过的原木，可用来给营地做框架和横梁。')
def _build(topic, tq, key, en_t, zh_t, req, item, cnt, txt, wait):
    hand(topic, en_t, zh_t, dict(forb=[Q[key]], item=0, gold=0, xp=0, set=[Q[key]], clear=[], text=txt, wait=wait), req,
         consume=item, count=cnt)
_build(61290, 7103, 'tav', 'The tavern', '酒馆', [Q['q2done']], IT['timber'], 6,
       zh('Timber? Six good logs... yes. The men have wanted a roof over a bench since we came. Leave it with me; by tomorrow there will be a tavern on the south-east side of the commons.',
          '木材？六根好木头……行。自打来这儿，大伙就想要个能坐下喝一口的屋顶。交给我吧，明天东南边就会立起一间酒馆。'),
       zh('Bring me six logs and I will build the camp a tavern. The sawpit and the valley have fallen timber.',
          '给我带六根原木，我就给营地盖一间酒馆。锯木坑和山谷里有倒下的木头。'))
_build(61293, 7104, 'bar', 'The barracks', '兵营', [Q['q2done']], IT['timber'], 6,
       zh('Six logs, and the carpenters will have the long hall up by morning. The lord has asked for it since the first night: soldiers who sleep dry fight better. East of the drill ring, where the ground is level.',
          '六根原木，木匠们明早就能把长屋立起来。头一夜起勋爵就在要这个：睡得干燥的士兵打得更好。就在校场东边，那里地势平。'),
       zh('The lord wants barracks for his men: a long hall by the drill ring. Six logs will do it. Bring them and I will carry word to the carpenters.',
          '勋爵要给他的人盖一座兵营：在校场边上的长屋。六根原木就够了。带来，我去通知木匠。'))
_build(61291, 7103, 'tow', 'The watchtower', '瞭望塔', [Q['q2done']], IT['ore'], 4,
       zh('Four lumps of ore. With these the smith can cast the brackets and the stair. A tower on the north-west rise, and no more surprises from that side.',
          '四块矿石。有了它们，铁匠就能铸出托架和楼梯。西北高处立一座塔，那一边就不会再有意外了。'),
       zh('A watchtower needs iron: four lumps of ore. The rocks of the downs and the ridge are laced with it.',
          '瞭望塔要铁：四块矿石。丘陵和山脊的岩石里夹着矿。'))
_build(61292, 7106, 'shr', 'The shrine', '神龛', [Q['q2done']], IT['sulfur'], 2,
       zh('Sulfur... for the candles, and for the oil. A small shrine by the graves, so the dead have somewhere to be remembered. Thank you.',
          '硫磺……做蜡烛，也做灯油。在墓地旁立一座小神龛，让死去的人有个被记起的地方。谢谢你们。'),
       zh('We have buried too many without a word said. Bring me two measures of sulfur for the candles and I will make them a shrine.',
          '我们埋了太多人，连句话都没说。给我带两份硫磺做蜡烛，我就给他们立一座神龛。'))
for n in (61205, 61206, 61212, 61220, 61248, 61250, 61243): topics.pop(n, None)
exec(open('guilds.py', encoding='utf-8').read())
slots = {
    7101: [61207, 61242, 61208, 61209, 61211, 61244],
    7102: [61215, 61263, 61253, 61214, 61255, 61256],
    7103: [61216, 61217, 1557, 1559, 61290, 61291],
    7104: [61241, 61218, 61245, 61246, 1565, 61293],
    7105: [61219, 61249, 1515, 1529, 1533, 1521],
    7106: [61247, 61259, 61280, 61292],
    7107: [61221, 61222, 61223, 61257, 61258, 1523],
    7108: [61224, 61261, 61281],
    ACOLYTE: [61201, 61203, 61204, 61251, 61262, 61327],
    **GSLOTS,
}
for npc, top, key, nm, nmzh, pic, en, cn in LOSTS:
    topics[top] = {'number': top, 'title': zh('His token', '他的信物'), 'text': 0}
    HANDS.append({'topic': top, 'requires_qbits': [Q['q1']], 'forbids_qbits': [Q[key], Q['lost3dead']],
                  'consume_item': 0, 'consume_count': 1, 'reward_item': IT['token'], 'reward_gold': 0,
                  'reward_experience': 0, 'set_qbits': [Q[key]], 'clear_qbits': [], 'text': zh(en, cn),
                  'show': 'quest_state',
                  'not_ready_text': zh('Speak to Lord Kilburn first; he will tell you what the camp needs.', '先去和科尔本勋爵谈谈，他会告诉你营地需要什么。')})
    slots[npc] = [top] + GSLOTS.get(npc, [])
used = {t for v in slots.values() for t in v}
for n in scripted: assert n in used, 'scripted %d has no place' % n
for h_ in HANDS: assert h_['topic'] in used and h_['topic'] not in scripted, h_['topic']
for n in list(topics):
    if n not in used: topics.pop(n)
for n in used: assert n < 2000 or n in topics, n
for n in topics:
    if n in scripted or any(h_['topic'] == n for h_ in HANDS): topics[n]['text'] = 0
dump('tables/npc_topics.yml', [topics[n] for n in sorted(topics)])
textrefs = {topics[n]['text'] for n in topics}
dump('tables/npc_texts.yml', [{'number': n, 'text': texts[n]} for n in sorted(texts) if n in textrefs])
dump('tables/npc_topic_slots.yml', [{'target': f'engine:npc/{npc}', 'topics': t} for npc, v in slots.items() for t in v],
     "# Each NPC's topics, at most six. Topics 1515-1565 are the game's Expert teachers.\n")
# 0.4.2 balance: a full clear was level 16 with over 20000 gold; the aim is about level 12 and less money.
GOLD_CUT = {2000: 1500, 1000: 750, 500: 400, 200: 150}
for _h in (HANDS.values() if isinstance(HANDS, dict) else HANDS):
    if _h.get('reward_gold'): _h['reward_gold'] = GOLD_CUT.get(_h['reward_gold'], int(_h['reward_gold'] * 0.75))
    if _h.get('reward_experience'): _h['reward_experience'] = int(round(_h['reward_experience'] * 0.45 / 50.0) * 50)
dump('tables/hand_ins.yml', HANDS, "# Every step that ends a journal quest: the game shows its quest marker (grey ?, gold when ready).\n")

# ------------------------------------------------------------------ scripts/camp.lua
def ltr(t): return 'tr(' + lstr(t) + ')' if t else '""'
def lnum(v): return '{' + ', '.join(str(x) for x in v) + '}'
def lstr(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n') + '"'
lua = ["-- The camp's talk (generated by port327.py). Each topic is a list of stages; see run() below.",
       "local function on(q) return evt.HasQuestBit(q) end",
       "local function pass(s)",
       "    for _, q in ipairs(s.req) do if not on(q) then return false end end",
       "    for _, q in ipairs(s.forb) do if on(q) then return false end end",
       "    return true",
       "end",
       "local function has(s)",
       "    local item = s.take ~= 0 and s.take or s.takeall",
       "    return item == 0 or evt.HasItemAnywhere(item)",
       "end",
       "local function act(s)",
       "    if s.take ~= 0 then RemoveItem(s.take) end",
       "    if s.takeall ~= 0 then local n = 0; while evt.HasItemAnywhere(s.takeall) and n < 10 do RemoveItem(s.takeall); n = n + 1 end end",
       "    for _, q in ipairs(s.clear) do evt.ClearQuestBit(q) end",
       "    for _, q in ipairs(s.set) do evt.SetQuestBit(q) end",
       "    if s.xp > 0 then evt.ForPlayer(Players.All); AddValue(Experience, s.xp) end",
       "    if s.gold > 0 then evt.ForPlayer(Players.Current); AddValue(Gold, s.gold) end",
       "    if s.item ~= 0 then evt.GiveItem(s.item) end",
       "    if s.send then",
       "        evt.SimpleMessage(tr(\"Your heads spin. When you open your eyes again, you smell pine resin and campfires.\"))",
       "        evt.MoveToMap(0, 17920, 2880, 1536, 0, 0, 0, 0, \"pillarpass.odm\")",
       "    elseif s.text ~= \"\" then evt.SetMessage(s.text) end",
       "end",
       "local function topic(number, title, stages)",
       "    RegisterGlobalEvent(number, title, function()",
       "        for _, s in ipairs(stages) do if pass(s) and has(s) then act(s); return end end",
       "        for _, s in ipairs(stages) do if pass(s) and s.wait ~= \"\" then evt.SetMessage(s.wait); return end end",
       "    end)",
       "    RegisterCanShowTopic(number, function()",
       "        for _, s in ipairs(stages) do if pass(s) then return true end end",
       "        return false",
       "    end)",
       "end", ""]
for n in sorted(scripted):
    title, st = scripted[n]
    lua.append(f"topic({n}, {lstr(title)}, {{")
    for s in st:
        lua.append("    {req = %s, forb = %s, take = %d, takeall = %d, gold = %d, xp = %d, item = %d, set = %s, clear = %s,%s"
                   % (lnum(s['req']), lnum(s['forb']), s['take'], s.get('takeall', 0), s['gold'], s['xp'], s['item'],
                      lnum(s['set']), lnum(s['clear']), ' send = true,' if s.get('lua') == 'send' else ''))
        lua.append("     text = %s," % ltr(s['text']))
        lua.append("     wait = %s}," % ltr(s['wait']))
    lua.append("})")
os.makedirs(M + 'scripts', exist_ok=True)
open(M + 'scripts/camp.lua', 'w', encoding='utf-8').write('\n'.join(lua) + '\n')
for f in ('scripts/global.lua', 'scripts/greetings.md'):
    if os.path.exists(M + f): shutil.move(M + f, 'notes_' + os.path.basename(f))

# Journal lines the new flow changed.
qs = L('tables/quests.yml')
for r in qs:
    if r['number'] == Q['q4']:
        r['text'] = zh("Find the peasant at the edge of the valley, win him over, and report to Lord Ironfist in the Lord's Tent.",
                       "找到山谷边的农夫，说服他，然后到主帐向艾恩法斯特领主回报。")
    if r['number'] == Q['q5']:
        r['text'] = zh("Clear the spiders from the building site and bring the first stake to Lord Ironfist in the Lord's Tent.",
                       "清除地基上的蜘蛛，把第一根木桩带回主帐交给艾恩法斯特领主。")
GUIDE = {
    Q['q1']: ("Find the three missing retainers in Pillar Pass: one north of the tarn west of the camp, one on the tarn's south-west shore, and a wounded one in the ravine south-east of the camp. Talk to each for his token, then return to Lord Kilburn at the camp.",
              "在界柱山口找到三名失散的随从：一个在营地西边山湖的北岸，一个在山湖的西南岸，受伤的那个在营地东南的山沟里。和他们交谈取得信物，然后回营地向科尔本勋爵报告。"),
    Q['q2']: ("Go to the Foothill Cave in the south-east foothills, recover the sealed grain sack, and return it to the Quartermaster at the camp.",
              "前往营地东南山脚下的山脚洞穴，夺回贴有封条的粮袋，并把它交还给营地的补给官。"),
    Q['q3']: ("Set up the boundary pillars at the three points in Pillar Pass (the west crag, the east ridge and the lone oak hill in the far south), give Lord Ironfist's letter to the messenger by the gate in the north, and return to the Lord's Tent.",
              "在界柱山口的三处边界立起界柱（西边的山岩、东边的山脊、最南边孤橡树所在的小山丘），把艾恩法斯特领主的信交给北边城门口的信使，并返回主帐报告。"),
    Q['q4']: ("Find the peasant in the valley south of the camp, win him over, and report to Lord Ironfist in the Lord's Tent.",
              "找到营地南边山谷里的农夫，说服他，然后到主帐向艾恩法斯特领主回报。"),
    Q['q5']: ("Clear the spiders from the building site in the valley south of the camp and bring the first stake to Lord Ironfist in the Lord's Tent.",
              "清除营地南边山谷里地基上的蜘蛛，把第一根木桩带回主帐交给艾恩法斯特领主。"),
    150011: ("Kill the great snake that lurks among the rocks in the south-west of Pillar Pass and bring its fang to the Huntsman at the camp.",
             "除掉在界柱山口西南岩石地带出没的大蛇，并把它的毒牙带回营地交给探路的猎手。"),
}
for r in qs:
    if r['number'] in GUIDE: r['text'] = zh(*GUIDE[r['number']])
qs += [{'number': n, 'text': t} for n, t in POINTERS.items()]
dump('tables/quests.yml', qs)
# The Spider Mother's name while she lives (the cave's mon:mother); the build finds it in the staged mount.
dump('tables/placed_monster_names.yml', [{'number': 2101, 'name': zh('Spider Mother', '蛛母')},
    {'number': 2102, 'name': zh('Gruk Skullsplitter', '裂颅者格鲁克')}, {'number': 2103, 'name': zh('Ssarak the Nest Elder', '巢穴长老萨萨克')},
    {'number': 2104, 'name': zh('Black Wren', '黑鹪')}, {'number': 2105, 'name': zh('Kesh Bowtongue', '弓舌克什')},
    {'number': 2106, 'name': zh('Mad Orlo', '疯子奥洛')}]
    + [{'number': 2107 + i, 'name': zh(a, b)} for i, (a, b) in enumerate([('The Guildmaster', '头目'), ('Old Glutton', '老饕'), ('The First Listener', '第一位倾听者'), ('Listener', '倾听者'), ('Elder Listener', '年长的倾听者'), ('Giver', '施予者'), ('Larder Cockatrice', '食橱鸡蛇'), ('Dead Trooper', '亡故的骑兵')])])

# The way into the past: a rune stone beside the Seer's house on Castle Ironfist (outd3), as the glimmer stone in
# Pillar Pass leads back. A map addition, so it needs no script call from the dialogue.
hint = zh("A rune stone: the air around it glimmers faintly", "符文石：四周的空气微微发亮")
open(M + 'maps/outd3.yml', 'w', encoding='utf-8').write(
    "# Additions to Castle Ironfist (outd3.odm): the rune stone beside the Seer's house that leads to Pillar Pass.\n"
    + yaml.safe_dump([{'id': 'time_knot', 'add': 'entrance', 'decoration': 'rock65', 'at': [-4100, 19980],
                       'hint': hint, 'to': {'map': 'pillarpass.odm', 'at': [0, 17920, 2880], 'facing': 270}}],
                     allow_unicode=True, sort_keys=False))

# Music and small sounds: made for this mod by Tyrkys with ElevenLabs (art/audio, his README beside them); free to share.
os.makedirs(M + 'assets/music', exist_ok=True); os.makedirs(M + 'assets/audio', exist_ok=True)
MUSIC = (('knights', 'Pillar Pass'), ('cave', 'Foothill Cave'), ('fold', "The Shepherds' Fold"), ('hide', 'The Unsworn Hideout'), ('stable', "The Dragoons' Stable"), ('gateway', 'Gateway'), ('rosewood', 'The Rosewood'), ('whitereach', 'The White Reach'), ('redgorge', 'The Red Gorge'), ('cloister', 'The Sunken Cloister'), ('hoard', "The Dragons' Hoard"))
for f, _ in MUSIC: shutil.copy('art/audio/music/the_exiles_%s.mp3' % f, M + 'assets/music/')
dump('tables/music.yml', [{'number': 100101 + k, 'name': 'the_exiles_' + f, 'description': d} for k, (f, d) in enumerate(MUSIC)])
SND = {43007: 'demon_cave', 43015: 'nomads', 43021: 'obelisk', 43008: 'faerie_ring', 43009: 'gazebo', 43011: 'graveyard', 43013: 'map', 43014: 'statue', 43016: 'stones', 43017: 'wagons', 43020: 'buoy', 43022: 'dwelling', 43023: 'mine', 43024: 'spring', 43027: 'shrine', 43028: 'treasure', 43044: 'victory', 43047: 'tavern', 43048: 'alarm_bell', 43049: 'war_chant', 43050: 'fuse', 43051: 'rising'}
for v in SND.values(): shutil.copy(f'art/audio/sound_effects/the_exiles_fx_{v}.wav', M + 'assets/audio/')
dump('tables/sounds.yml', [{'number': k, 'name': 'the_exiles_fx_' + v} for k, v in sorted(SND.items())])
MUS = {'pillarpass.odm': 100101, 'foothillcave.blv': 100102, 'shepherds_fold.blv': 100103, 'unsworn_hideout.blv': 100104, 'dragoon_stable.blv': 100105}
ms = L('tables/maps.yml')
for r in ms:
    r['music_track'] = MUS[r['file']]
dump('tables/maps.yml', ms)
# 3.28: the square the party walks on the outdoor map (cells 512 units; the far chests and beaches reach ~23300 from the middle).
# where "go inside" puts the party: just within each door, every time (not where they last stood down there)
dump('tables/house_exits.yml', [{'map': m, 'x_1': x, 'y_1': y, 'z_1': 1} for m, x, y in
     (('shepherds_fold.blv', -2368, 0), ('dragoon_stable.blv', 160, 0), ('unsworn_hideout.blv', 0, -144), ('foothillcave.blv', 192, 0))])
dump('tables/map_navigation.yml', [{'map': 'pillarpass.odm', 'min_x': -25500, 'max_x': 25500, 'min_y': -25500, 'max_y': 25500}])

# ------------------------------------------------------------------ mod.yml
my = open(M + 'mod.yml', encoding='utf-8').read().replace("items: {begin: 14101, end: 14109}", "items: {begin: 14101, end: 14139}").replace('name: The Exiles\n', 'name: "流亡者 The Exiles"\n', 1).replace('version: "0.1.0"', 'version: "0.6.0"')
my = my.replace("  - {table: hand_ins, append: tables/hand_ins.yml}\n",
                "  - {table: hand_ins, append: tables/hand_ins.yml}\n  - {table: placed_monster_names, append: tables/placed_monster_names.yml}\n")
my = my.replace("  items: {begin: 14101, end: 14139}\n",
                "  items: {begin: 14101, end: 14139}\n  placed_monster_names: {begin: 2101, end: 2119}\n")
my = my.replace("  - {world: mm6, file: foothillcave.blv, kind: new}\n",
                "  - {world: mm6, file: foothillcave.blv, kind: new}\n"
                "  - {world: mm6, file: outd3.odm, kind: overlay, operations: maps/outd3.yml}\n")
my = my.replace("  placed_monster_names: {begin: 2101, end: 2119}\n", "  placed_monster_names: {begin: 2101, end: 2119}\n  music: {begin: 100101, end: 100119}\n")
my = my.replace("  - {table: placed_monster_names, append: tables/placed_monster_names.yml}\n", "  - {table: placed_monster_names, append: tables/placed_monster_names.yml}\n  - {table: music, append: tables/music.yml}\n  - {table: map_navigation, append: tables/map_navigation.yml}\n  - {table: house_exits, append: tables/house_exits.yml}\n  - {table: sounds, append: tables/sounds.yml}\n").replace("  music: {begin: 100101, end: 100119}\n", "  music: {begin: 100101, end: 100119}\n  sounds: {begin: 43001, end: 43060}\n")
my += ("# The camp's talk: every quest topic is a stage list in scripts/camp.lua (an NPC has six topic places).\n"
       "scripts:\n  - scripts/camp.lua\n"
       "bindings:\n  - {kind: sky, file: rendering/sky.yml}\n  - {kind: maw_balance, file: rulesets/maw/balance.yml}\n"
       "lua_api: {version: \"1.0\"}\n")
open(M + 'mod.yml', 'w', encoding='utf-8').write(my)
import os
os.makedirs(M + 'rulesets/maw', exist_ok=True)
open(M + 'rulesets/maw/balance.yml', 'w', encoding='utf-8').write(
    "# MAW level bands for the two new maps (low, mid, high): the first chapter, low level.\n"
    "maps:\n"
    "  pillarpass.odm: {band: [4, 5, 7], madness_level: 36}\n"
    "  foothillcave.blv: {band: [5, 6, 8], madness_level: 40}\n"
    "  unsworn_hideout.blv: {band: [8, 11, 14], madness_level: 48}\n"
    "  dragoon_stable.blv: {band: [8, 12, 16], madness_level: 50}\n"
    "  shepherds_fold.blv: {band: [6, 10, 15], madness_level: 50}\n")


# ------------------------------------------------------------------ the zh-cn catalogue
ZH.update({'Your orders': '差遣', 'A request': '托付'})
os.makedirs(M + 'languages/zh-cn/text', exist_ok=True)
head = po.split('\n\n', 1)[0] + '\n'
out = [head]
for en, cn in ZH.items():
    out.append(f'\nmsgid "{esc(en)}"\nmsgstr "{esc(cn)}"\n')
open(M + 'languages/zh-cn/text/mod.po', 'w', encoding='utf-8').write(''.join(out))
os.remove(M + 'languages/zh-cn/the_exiles.po')
json.dump(ZH, open('/tmp/exiles_zh.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('port327: %d scripted topics, %d topics, %d zh entries' % (len(scripted), len(topics), len(ZH)))

# the timber for the camp: a new item, art of the Log of Eldenbrie
open(M + 'tables/items.yml', 'a', encoding='utf-8').write("""- number: 14113
  picture: item324
  name: Timber
  value: 0
  equip_stat: N / A
  skill_group: Misc
  unidentified_name: Timber
  sprite: 80
  description: "Quest Item: A trimmed log, good for the camp's frames and beams."
  content_flags: QuestItem
""")

open(M + 'tables/items.yml', 'a', encoding='utf-8').write("""- number: 14114
  picture: item224
  name: Guildmaster's Key
  value: 0
  equip_stat: N / A
  skill_group: Misc
  unidentified_name: Guildmaster's Key
  sprite: 80
  description: "Quest Item: A black iron key with a lidless eye on the bow. It opens the strongroom of the Unsworn."
  content_flags: QuestItem
""")

open(M + 'tables/items.yml', 'a', encoding='utf-8').write("""- number: 14115
  picture: item145
  name: The Gilded Ring of Absolutely Nothing
  value: 1
  equip_stat: Ring
  skill_group: Misc
  mod1: 0
  mod2: 0
  identify_difficulty: 0
  unidentified_name: The Gilded Ring of Absolutely Nothing
  sprite: 32
  description: "Gold, gems, a fine engraving of the Unsworn eye. It does nothing whatsoever. Won in the deepest vault of the Unsworn hold."
- number: 14116
  picture: item124
  name: The Cloak of Midnight and Moderate Drafts
  value: 1
  equip_stat: Cloak
  skill_group: Misc
  mod1: 0
  mod2: 0
  identify_difficulty: 0
  unidentified_name: The Cloak of Midnight and Moderate Drafts
  sprite: 29
  description: "Black velvet, silver thread, a collar that stands up by itself. It gives no protection at all, only presence. Won in the deepest vault of the Unsworn hold."
- number: 14117
  picture: item150
  name: The Medallion of Having Done It
  value: 1
  equip_stat: Amulet
  skill_group: Misc
  mod1: 0
  mod2: 0
  identify_difficulty: 0
  unidentified_name: The Medallion of Having Done It
  sprite: 33
  description: "A heavy gold medallion, engraved: I solved the Unsworn hold and all I got was this medallion. It is worth every step."
""")

exec(open('guild_items.py', encoding='utf-8').read())

# 0.7.0 our own dungeon furniture: tools/props.py draws it, tools/cook_props.sh cooks it into art/props_cooked
HINT = {'bridles': ('A heap of bridles', '一堆笼头'), 'dullhorn': ('A heap of bridles', '一堆笼头'), 'manger': ('Manger', '马槽'), 'saddlerack': ('Saddle rack', '马鞍架'), 'trough': ('Trough', '水槽'), 'bunk': ('Bunk', '铺位'), 'desk': ('Desk', '书桌'), 'banner': ('Banner of the Dragoons', '龙骑士团的旗帜'), 'lances': ('Lances', '骑枪'), 'tack': ('Halters', '笼头'),
        'haypile': ('Hay', '干草'), 'quintain': ('Quintain', '枪靶'), 'dutypost': ('Duty post', '值勤柱'), 'tiltpost': ('Post', '木桩'), 'ghosthorse': ('A horse, almost', '一匹马，几乎是'), 'loom': ('Loom', '织机'), 'woolbale': ('Wool', '羊毛'), 'fleeces': ('Fleeces', '羊毛堆'),
        'crooks': ('Crooks', '牧羊杖'), 'pew': ('Pew', '长椅'), 'chimes': ('Chimes', '乐钟'), 'bellstand': ('Bell', '铃'), 'dicetable': ('Dice table', '骰子桌'), 'bar': ('Bar', '吧台'), 'shelf': ('Shelf', '架子'), 'counter': ('Counter', '柜台'), 'coinheap': ('Coins', '金币'),
        'webwall': ('Web', '蛛网'), 'webcorner': ('Web', '蛛网'), 'webveil': ('Web', '蛛网'), 'cocoon': ('Cocoon', '茧'), 'eggs': ('Eggs', '蛋'), 'crystals': ('Crystals', '水晶'), 'glowcaps': ('Glowing mushrooms', '发光的蘑菇'), 'grainheap': ('Grain', '粮食'), 'hanglamp': ('Hanging lamp', '吊灯'), 'roots': ('Roots', '树根'), 'smalltable': ('Table', '桌子'), 'stool': ('Stool', '凳子'),
        'oldpillar': ('A leaning pillar. Under the moss: claimed for Ragnar, by his loyal cousin', '一根歪斜的石柱。青苔底下刻着：归拉格纳王所有，他忠诚的表弟立'), 'emptystone': ('An empty stone. The plate reads: returned to the owner', '一块空石头。铜牌上写着：已归还原主'),
        'wolfstone': ('Kilburn, who kept the watch. The flowers are fresh', '科尔本，他守住了岗。花是新鲜的'), 'hitchrail': ('A rail and a full trough. Nobody in the village knows who fills it', '一根拴马杆，一槽满满的水。村里没人知道是谁添的'),
        'crookpost': ("A shepherd's crook, and forty white flowers in a ring", '一根牧羊杖，周围开着一圈四十朵白花')}
_idx = json.load(open('art/props/index.json')); _rows, _bind = [], []
WILD = re.findall(r"'(\w+)'", open('tools/props_wild.py', encoding='utf-8').read().split('WILD = ')[1])
HINT.update({k: v for k, v in zip(WILD, [('Sharpened logs', '削尖的木桩'), ('A hide tent', '兽皮帐篷'), ('A totem', '图腾'), ('A roast on a spit', '烤架'), ('A cage', '木笼'), ('A war banner', '战旗'), ('A nest', '巢'), ('A cast skin', '蜕下的皮'), ('A stone serpent', '石蛇像'), ('A lean-to', '斜棚'), ('Stolen goods', '赃物'), ('A lookout', '瞭望台'), ('Ship ribs', '船骸'), ('A hut on stilts', '高脚棚'), ('Drying fish', '晾着的鱼'), ('A book on a barrel', '桶上的书'), ('A parrot', '鹦鹉'), ('An old gun', '旧火炮'), ('A boat, upside down', '倒扣的小船'), ('Goblin ore pit', '哥布林矿坑'), ('An ore cart', '矿车'), ('Heaped ore', '堆起的矿石'), ('A saw on a log', '架着锯的原木'), ('A stack of logs', '一垛原木'), ('Planks', '木板'), ('Sulfur vent', '硫磺喷口'), ('Yellow crust', '黄色硫磺壳'), ('A woven fence', '篱笆'), ('A thorn fence', '荆棘围子'), ('A reed wall', '芦苇墙'), ('Ship planks', '船板墙'), ('A windbreak', '挡风帆布'), ("Somebody's bed", '铺盖卷'), ('Washing', '晾着的衣服'), ('Driftwood', '浮木'), ('Washed ashore', '潮水冲上来的东西')])})
_new = ['oldpillar', 'emptystone', 'wolfstone', 'hitchrail', 'crookpost', 'bridles', 'dullhorn'] + WILD   # added later: they keep the older ones' numbers
GATE = re.findall(r"'(\w+)'", open('tools/props_wild.py', encoding='utf-8').read().split('GATE = ')[1].split('\n')[0] + open('tools/props_ch2.py', encoding='utf-8').read().split('CH2 = ')[1].split('\n')[0])
for _k, _n in enumerate([n for n in sorted(_idx) if n not in _new and n not in GATE] + _new):
    _h, _z, _w = _idx[_n]; _light = {'glowcaps': (300, 60, 200, 170), 'crystals': (380, 120, 90, 230), 'hanglamp': (420, 240, 180, 100), 'ghosthorse': (260, 70, 110, 190)}.get(_n)
    _r = {'number': 5101 + _k, 'name': 'the_exiles_' + _n, 'hint': zh(*HINT[_n]), 'radius': 0, 'height': round(_h), 'flags': 'MoveThrough', 'sprite': 31001 + _k}
    if _light: _r.update(light_radius=_light[0], light_red=_light[1], light_green=_light[2], light_blue=_light[3])
    _rows.append(_r); _b = {'name': 'the_exiles_' + _n, 'model': f'assets/models/the_exiles_{_n}.glb', 'height': _h}
    if _w: _b['mount'] = 'wall'
    else: _b.update(yaw='facing', yaw_offset=-1.5708)   # facing: where its front looks
    if _z and _n not in WILD: _b['z_offset'] = _z
    _bind.append(_b)
dump('tables/decorations.yml', _rows); os.makedirs(M + 'models', exist_ok=True); dump('models/indoor_decorations.yml', {'decorations': _bind})
shutil.copytree('art/props_cooked/the_exiles/assets/models', M + 'assets/models', dirs_exist_ok=True)
if os.path.isdir('art/props_cooked/the_exiles/cooked'): shutil.copytree('art/props_cooked/the_exiles/cooked', M + 'cooked', dirs_exist_ok=True)
_m = open(M + 'mod.yml', encoding='utf-8').read()
_m = _m.replace('  sounds: {begin: 43001', '  decorations: {begin: 5101, end: 5160}\n  sprites: {begin: 31001, end: 31060}\n  sounds: {begin: 43001', 1).replace('  - {table: sounds, append: tables/sounds.yml}\n', '  - {table: sounds, append: tables/sounds.yml}\n  - {table: decorations, append: tables/decorations.yml}\n', 1)
assert 'bindings:' in _m; _m = _m.replace('bindings:\n', 'bindings:\n  - {kind: indoor_decoration_models, file: models/indoor_decorations.yml}\n', 1); open(M + 'mod.yml', 'w', encoding='utf-8').write(_m)


exec(open('port329.py', encoding='utf-8').read())   # 0.7.0: what OpenYAMM 3.29 opened
