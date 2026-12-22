# The people of the camp (run after gen.py): letters home that cannot be sent, Lord Kilburn's banner and his doubts,
# the huntsman's game trails, the wife of the wounded retainer, the peasant's past, and the four time rifts that the
# Seer reads in the present. All rewards copy MM6 quests of the same weight in OpenYAMM's Global.lua.
M = 'out/mods/the_exiles/'
Q = dict(q0done=150063, q1done=150002, q3done=150006, q4done=150008, bountydone=150012,
         lost3=150023, lost3dead=150024,
         letters=150070, l_wife=150071, l_hunter=150072, l_knight=150073, l_kilburn=150074, sent=150075,
         banner=150080, banner_done=150081, innocent=150082, doubt=150083,
         trails=150085, t1=150086, t2=150087, t3=150088, trails_done=150089,
         wife=150090, r1=150091, r2=150092, r3=150093, r4=150094, read=150095, oldletters=150096)
NPC = dict(lord=7101, kilburn=7102, messenger=7104, knight=7105, wife=7106, hunter=7107, peasant=7108, seer=794)
BANNER = 14107
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stories_text import T, E
q = lambda s: '"' + s.replace('"', '\\"') + '"'

# ---------------------------------------------------------------- tables
topics = []   # (number, title key)
hand = []     # hand-in entries
slots = []    # (npc, topic)
n = [61244]
def topic(title, npc, **h):
    n[0] += 1; topics.append((n[0], title)); slots.append((npc, n[0]))
    h['topic'] = n[0]; hand.append(h); return n[0]

def qb(*names): return [Q[x] for x in names]
# Letters home
topic('ti_letters', NPC['messenger'], requires_qbits=qb('q0done'), forbids_qbits=qb('letters', 'sent'),
      set_qbits=qb('letters'), text=E('x_letters'), show='quest_state')
topic('ti_letters', NPC['messenger'], requires_qbits=qb('letters', 'l_wife', 'l_hunter', 'l_knight', 'l_kilburn'),
      forbids_qbits=qb('sent'), set_qbits=qb('sent'), clear_qbits=qb('letters'), reward_gold=1000,
      reward_experience=1000, text=E('x_letters_done'), not_ready_text=E('x_letters_wait'),
      note='= MM6 Sulman\'s letter (1000 gold) with 1000 experience')
for who, bit, txt in [('wife', 'l_wife', 'x_l_wife'), ('hunter', 'l_hunter', 'x_l_hunter'),
                      ('knight', 'l_knight', 'x_l_knight'), ('kilburn', 'l_kilburn', 'x_l_kilburn')]:
    topic('ti_myletter', NPC[who], requires_qbits=qb('letters'), forbids_qbits=qb(bit, 'sent'), set_qbits=qb(bit),
          text=E(txt))
topic('ti_oldletters', NPC['seer'], requires_qbits=qb('sent'), forbids_qbits=qb('oldletters'), set_qbits=qb('oldletters'),
      reward_experience=1500, text=E('x_oldletters'), note='In the present, at Castle Ironfist.')
# Kilburn
topic('ti_banner', NPC['kilburn'], requires_qbits=qb('q1done'), forbids_qbits=qb('banner', 'banner_done'),
      set_qbits=qb('banner'), text=E('x_banner'), show='quest_state')
topic('ti_banner', NPC['kilburn'], requires_qbits=qb('banner'), forbids_qbits=qb('banner_done'), consume_item=BANNER,
      set_qbits=qb('banner_done'), clear_qbits=qb('banner'), reward_gold=500, reward_experience=1500,
      text=E('x_banner_done'), not_ready_text=E('x_banner_wait'))
topic('ti_rumors', NPC['kilburn'], requires_qbits=qb('q3done', 'banner_done'), forbids_qbits=qb('innocent', 'doubt'),
      text=E('x_rumors'))
topic('ti_innocent', NPC['kilburn'], requires_qbits=qb('q3done', 'banner_done'), forbids_qbits=qb('innocent', 'doubt'),
      set_qbits=qb('innocent'), text=E('x_innocent'), note='Remembered for later chapters.')
topic('ti_doubt', NPC['kilburn'], requires_qbits=qb('q3done', 'banner_done'), forbids_qbits=qb('innocent', 'doubt'),
      set_qbits=qb('doubt'), text=E('x_doubt'), note='Remembered for later chapters.')
# Huntsman
topic('ti_trails', NPC['hunter'], requires_qbits=qb('bountydone'), forbids_qbits=qb('trails', 'trails_done'),
      set_qbits=qb('trails'), text=E('x_trails'), show='quest_state')
topic('ti_trails', NPC['hunter'], requires_qbits=qb('trails', 't1', 't2', 't3'), forbids_qbits=qb('trails_done'),
      set_qbits=qb('trails_done'), clear_qbits=qb('trails'), reward_gold=500, reward_experience=1500,
      text=E('x_trails_done'), not_ready_text=E('x_trails_wait'))
# The wife of the third retainer
topic('ti_husband', NPC['wife'], requires_qbits=qb('q1done', 'lost3'), forbids_qbits=qb('wife'), set_qbits=qb('wife'),
      reward_gold=200, reward_experience=500, text=E('x_husband_alive'))
topic('ti_husband', NPC['wife'], requires_qbits=qb('q1done', 'lost3dead'), forbids_qbits=qb('wife'), set_qbits=qb('wife'),
      reward_experience=500, text=E('x_husband_dead'))
# The peasant's past (talk only)
topic('ti_past', NPC['peasant'], requires_qbits=qb('q4done'), text=E('x_past'))
# Guthbert: Kilburn will not speak of him until the banner is back; then the rumors take its place (topic 61214 of gen.py).
hand.append({'topic': 61214, 'forbids_qbits': qb('banner_done'),
             'text': "That wizard? I will not speak of him. My lord says he was slandered, so he was slandered.",
             'note': 'Hides the Guthbert topic once Kilburn opens up (The rumors).'})
# The Seer reads the four rifts, in the present
topic('ti_visions', NPC['seer'], requires_qbits=qb('r1', 'r2', 'r3', 'r4'), forbids_qbits=qb('read'),
      set_qbits=qb('read'), reward_experience=2000, text=E('x_visions'))

def add(path, s): open(M + path, 'a', encoding='utf-8').write(s)
add('tables/quests.yml', ''.join(f"- number: {Q[k]}\n  text: {q(E(j))}\n" for k, j in [
    ('letters', 'j_letters'), ('banner', 'j_banner'), ('trails', 'j_trails')]) if False else '')
journal = {'letters': ("Collect letters home from the retainer's wife, the huntsman, Sir Gallant and Lord Kilburn, and bring them to the messenger by the gate.",
                       "向随从的妻子、猎手、加兰特爵士和科尔本勋爵收集家书，交给石门边的信使。"),
           'banner': ("Find Lord Kilburn's White Wolf banner, dragged into the Foothill Cave, and bring it back to him.",
                      "找回被拖进山脚洞穴的科尔本勋爵的白狼旗，交还给他。"),
           'trails': ("Find the three game trails and click each: the hidden dell far south-east of the camp near the cave, the rock on the west downs south-west of the camp, and the crest of the east ridge east of the camp. Each is marked by a stump with a faint glimmer and a pile of bones beside it; click the stump or the bones. Then report to the huntsman.",
                      "找到三处兽道，每处都要点一下：营地东南、靠近山洞的隐蔽山洼；营地西南、西边丘陵上的大石头；营地东边的东岭山脊。每处都有一截泛着微光的树桩，旁边堆着白骨，点树桩或白骨都行。然后回报猎手。")}
add('tables/quests.yml', ''.join(f"- number: {Q[k]}\n  text: {q(v[0])}\n" for k, v in journal.items()))
add('tables/items.yml', f"""- number: {BANNER}
  picture: scroll5   # a rolled cloth: same art as the letter (MM6 scroll), to check by eye
  name: White Wolf Banner
  value: 0
  equip_stat: N / A
  skill_group: Misc
  unidentified_name: White Wolf Banner
  sprite: 337
  description: "Quest Item: Lord Kilburn's banner. A white wolf on blue, torn, one ear missing."
  content_flags: QuestItem
""")
add('tables/items.yml', '''- number: 14108
  picture: item224
  name: Goblin Chief's Key
  value: 0
  equip_stat: N / A
  skill_group: Misc
  unidentified_name: Goblin Chief's Key
  sprite: 80
  description: "Quest Item: A heavy iron key from the goblin chief. A tarn and a crag are scratched into the bow."
  content_flags: QuestItem
- number: 14109
  picture: item224
  name: Serpent Elder's Key
  value: 0
  equip_stat: N / A
  skill_group: Misc
  unidentified_name: Serpent Elder's Key
  sprite: 80
  description: "Quest Item: A key of bone-white bronze from the serpent elder. A cave mouth and an arrow pointing east are cut into the bow."
  content_flags: QuestItem
- number: 14110
  picture: item224
  name: Outlaw's Key
  value: 0
  equip_stat: N / A
  skill_group: Misc
  unidentified_name: Outlaw's Key
  sprite: 80
  description: "Quest Item: A worn brass key from the outlaw leader. A sun above a ridge is cut into the bow."
  content_flags: QuestItem
- number: 14111
  picture: item224
  name: Lizard Archer's Key
  value: 0
  equip_stat: N / A
  skill_group: Misc
  unidentified_name: Lizard Archer's Key
  sprite: 80
  description: "Quest Item: A key rough with salt from the lizardman archer. A tree and a setting sun are cut into the bow."
  content_flags: QuestItem
- number: 14112
  picture: item224
  name: Pirate Wizard's Key
  value: 0
  equip_stat: N / A
  skill_group: Misc
  unidentified_name: Pirate Wizard's Key
  sprite: 80
  description: "Quest Item: A small silver key from the pirate wizard. A gate is cut into the bow, and a lock on the far side of it."
  content_flags: QuestItem
''')
KEYPO = '''
msgid "Goblin Chief's Key"
msgstr "哥布林头目的钥匙"

msgid "Quest Item: A heavy iron key from the goblin chief. A tarn and a crag are scratched into the bow."
msgstr "任务物品：哥布林头目身上的沉重铁钥匙。钥匙柄上刻着一个山湖和一块崖石。"

msgid "Serpent Elder's Key"
msgstr "蛇人长老的钥匙"

msgid "Quest Item: A key of bone-white bronze from the serpent elder. A cave mouth and an arrow pointing east are cut into the bow."
msgstr "任务物品：蛇人长老身上的骨白色铜钥匙。钥匙柄上刻着一个洞口和一支朝东的箭头。"

msgid "Outlaw's Key"
msgstr "匪徒的钥匙"

msgid "Quest Item: A worn brass key from the outlaw leader. A sun above a ridge is cut into the bow."
msgstr "任务物品：匪徒头子身上磨旧了的黄铜钥匙。钥匙柄上刻着山脊上方的一轮太阳。"

msgid "Lizard Archer's Key"
msgstr "蜥蜴弓手的钥匙"

msgid "Quest Item: A key rough with salt from the lizardman archer. A tree and a setting sun are cut into the bow."
msgstr "任务物品：蜥蜴人弓手身上结着盐渍的钥匙。钥匙柄上刻着一棵树和落下的太阳。"

msgid "Pirate Wizard's Key"
msgstr "海盗法师的钥匙"

msgid "Quest Item: A small silver key from the pirate wizard. A gate is cut into the bow, and a lock on the far side of it."
msgstr "任务物品：海盗法师身上的小银钥匙。钥匙柄上刻着一道门，门的背面有一把锁。"
'''
n[0] = 61279   # 61263-61278 belong to port327.py
# 0.3.2: talk that changes as the camp grows (appended last so the numbers before it stay put)
topic('ti_gossip', NPC['wife'], requires_qbits=qb('q3done'), text=E('x_g_wife'))
topic('ti_gossip', NPC['peasant'], requires_qbits=qb('q4done'), text=E('x_g_hunter'))
add('tables/npc_topics.yml', ''.join(f"- number: {nn}\n  title: {q(E(k))}\n  text: 0\n" for nn, k in topics))
add('tables/npc_topic_slots.yml', "# The people of the camp (gen_stories.py).\n" +
    ''.join(f"- {{target: engine:npc/{npc}, topics: {tp}}}\n" for npc, tp in slots))
out = "\n# ---- The people of the camp (gen_stories.py)\n"
for h in hand:
    note = h.pop('note', None)
    if note: out += f"# {note}\n"
    out += f"- topic: {h.pop('topic')}\n"
    for k in ('requires_qbits', 'forbids_qbits', 'consume_item', 'reward_gold', 'reward_experience', 'set_qbits',
              'clear_qbits', 'text', 'not_ready_text', 'show'):
        if k in h:
            v = h[k]
            out += f"  {k}: {q(v) if k in ('text', 'not_ready_text') else v}\n"
    out += "\n"
add('tables/hand_ins.yml', out)
po = '\n# ---- the people of the camp\n' + ''.join(f'\n#. {k}\nmsgid {q(en)}\nmsgstr {q(zh)}\n' for k, (en, zh) in T.items())
po += ''.join(f'\nmsgid {q(v[0])}\nmsgstr {q(v[1])}\n' for v in journal.values())
po += '\nmsgid "White Wolf Banner"\nmsgstr "白狼旗"\n\nmsgid "Quest Item: Lord Kilburn\'s banner. A white wolf on blue, torn, one ear missing."\nmsgstr "任务物品：科尔本勋爵的旗子。蓝底白狼，破了，少了一只耳朵。"\n'
po += KEYPO
add('languages/zh-cn/the_exiles.po', po)
import json
json.dump({k: v[0] for k, v in T.items()}, open('/tmp/stories_en.json', 'w'))
print('stories added:', len(topics), 'topics')
