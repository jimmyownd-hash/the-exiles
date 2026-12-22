# The opening (run after gen.py): the messenger at the gate sends the party to the Lord's Tent; Lord Ironfist takes
# them on as his vanguard and gives an Amber (item 180, worth 1000: the game's own gem). Lord Kilburn's first quest and
# the Huntsman's bounty wait for that. QBits 150062 (sent to the lord) and 150063 (enlisted).
M = 'out/mods/the_exiles/'
Q0, Q0D = 150062, 150063
T_CAMP, T_SERVE = 61241, 61242
txt = {
 'camp_t': ("The camp", "营地"),
 'camp_x': ("You came through the gate as well? Then you are one of us, though I do not know your faces. The camp is down "
            "the road, on the plateau below. Go up to the big tent in the middle and present yourselves to Lord Ironfist. Tell him "
            "the messenger sent you.",
            "你们也是从那道门里过来的？那就是自己人了，虽说我不认得你们。营地就在山路下面的台地上。到台地最高处那顶大帐去，向艾恩法斯特领主报到，就说是信使让你们来的。"),
 'serve_t': ("We have come to serve", "我们来效力"),
 'serve_x': ("The messenger sent you? Good. I have more mouths than hands, and this land is wider than I thought. From today "
             "you are my vanguard: you go where my knights cannot be spared. Here, take this stone for your trouble. Then "
             "speak to Lord Kilburn. He will have work for you.",
             "信使让你们来的？好。我这里吃饭的嘴比干活的手多，这片地也比我想的大。从今天起你们就是我的先遣队，我的骑士抽不开身的地方，就由你们去。这块石头拿着，算是辛苦钱。然后去找科尔本勋爵，他会有活给你们。"),
 'j0': ("Go down to the camp and present yourselves to Lord Ironfist in the Lord's Tent.",
        "下山到营地，去主帐向艾恩法斯特领主报到。"),
 'first_x': ("My lord has not yet spoken for you. Present yourselves to him first.", "领主还没收下你们。先去向他报到。"),
}
E = lambda k: txt[k][0]
q = lambda s: '"' + s.replace('"', '\\"') + '"'
def add(path, s): open(M + path, 'a', encoding='utf-8').write(s)
add('tables/quests.yml', f"- number: {Q0}\n  text: {q(E('j0'))}\n")
add('tables/npc_topics.yml', f"- number: {T_CAMP}\n  title: {q(E('camp_t'))}\n  text: 0\n- number: {T_SERVE}\n  title: {q(E('serve_t'))}\n  text: 0\n")
add('tables/npc_topic_slots.yml', f"# The opening.\n- {{target: engine:npc/7104, topics: {T_CAMP}}}\n- {{target: engine:npc/7101, topics: {T_SERVE}}}\n")
add('tables/hand_ins.yml', f"""
# The opening: the messenger sends the party to the lord.
- topic: {T_CAMP}
  forbids_qbits: [{Q0D}]
  set_qbits: [{Q0}]
  text: {q(E('camp_x'))}
  show: quest_state

# The opening: Lord Ironfist enlists the party (an Amber, 1000 gold in value; no experience, as New Sorpigal's opening).
- topic: {T_SERVE}
  requires_qbits: [{Q0}]
  forbids_qbits: [{Q0D}]
  reward_item: 180
  set_qbits: [{Q0D}]
  clear_qbits: [{Q0}]
  text: {q(E('serve_x'))}
""")
# Kilburn's first quest and the bounty open only once the party is enlisted.
p = M + 'tables/hand_ins.yml'; h = open(p, encoding='utf-8').read()
old = "- topic: 61222\n  forbids_qbits: [150011, 150012]\n"
assert old in h; h = h.replace(old, f"- topic: 61222\n  requires_qbits: [{Q0D}]\n  forbids_qbits: [150011, 150012]\n")
open(p, 'w', encoding='utf-8').write(h)
p = M + 'scripts/global.lua'; g = open(p, encoding='utf-8').read()
old = "    if on(Q.q1done) then return end\n"
assert old in g
g = g.replace(old, old + f"    if not on({Q0D}) then evt.SetMessage({q(E('first_x'))}); return end\n", 1)
open(p, 'w', encoding='utf-8').write(g)
po = M + 'languages/zh-cn/the_exiles.po'
add('languages/zh-cn/the_exiles.po', '\n# ---- the opening\n' + ''.join(f'\n#. {k}\nmsgid {q(en)}\nmsgstr {q(zh)}\n' for k, (en, zh) in txt.items()))
print('opening added')
