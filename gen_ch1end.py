# End of chapter 1 (run after gen.py): once the first hut stands, Lord Ironfist sends the vanguard west through the
# forest to see who else is on this island. The saddle on the map sets QBit 150066; the lord rewards it as MM6's
# Goblinwatch quest (2000 experience, 2000 gold) and the chapter ends looking toward Gateway.
M = 'out/mods/the_exiles/'
Q6, Q6D, SEEN, Q5D = 150064, 150065, 150066, 150010
T_GIVE, T_TURN = 61243, 61244
txt = {
 'west_t': ("Beyond the forest", "森林那边"),
 'west_x': ("The peasant says the island is larger than it looks, and that on still nights he smells smoke from the "
            "north-west. If there are others here, I want to know before they know of me. Go west past the tarn, over the "
            "saddle, and look. Do not let yourselves be seen.",
            "农夫说这座岛比看上去大，风平的夜里能闻到西北边飘来的烟味。要是这里还有别人，我得在他们发现我之前先知道。往西走，过了山湖，翻上山鞍去看看。别让人看见你们。"),
 'west_wait': ("Well? What lies beyond the forest?", "怎么样？森林那边有什么？"),
 'west_done': ("Banners, camps, and a walled town with a dragon over it. So we are not alone. Whoever holds that town will "
               "hold this island; that much is plain. We must grow stronger before they come looking for us. You have "
               "done well. Take this.",
               "旗帜、营地，还有一座头顶盘着龙的城镇。看来我们不是唯一的人。谁拿下那座镇子，谁就拿下这座岛，这一点很清楚。在他们找上门之前，我们得先壮大起来。你们干得好，拿着吧。"),
 'j6b': ("Go west past the tarn, climb to the saddle and see what lies beyond the forest. Then report to Lord Ironfist.",
         "往西过山湖，爬上山鞍，看看森林那边有什么，然后回去向艾恩法斯特领主报告。"),
}
E = lambda k: txt[k][0]
q = lambda s: '"' + s.replace('"', '\\"') + '"'
def add(path, s): open(M + path, 'a', encoding='utf-8').write(s)
add('tables/quests.yml', f"- number: {Q6}\n  text: {q(E('j6b'))}\n")
add('tables/npc_topics.yml', f"- number: {T_GIVE}\n  title: {q(E('west_t'))}\n  text: 0\n- number: {T_TURN}\n  title: {q(E('west_t'))}\n  text: 0\n")
add('tables/npc_topic_slots.yml', f"# End of chapter 1.\n- {{target: engine:npc/7101, topics: {T_GIVE}}}\n- {{target: engine:npc/7101, topics: {T_TURN}}}\n")
add('tables/hand_ins.yml', f"""
# End of chapter 1: the look beyond the forest, given once the first hut stands.
- topic: {T_GIVE}
  requires_qbits: [{Q5D}]
  forbids_qbits: [{Q6}, {Q6D}]
  set_qbits: [{Q6}]
  text: {q(E('west_x'))}
  show: quest_state

# Reporting back (= MM6 Goblinwatch code: 2000 experience, 2000 gold).
- topic: {T_TURN}
  requires_qbits: [{Q6}, {SEEN}]
  forbids_qbits: [{Q6D}]
  reward_gold: 2000
  reward_experience: 2000
  set_qbits: [{Q6D}]
  clear_qbits: [{Q6}]
  text: {q(E('west_done'))}
  not_ready_text: {q(E('west_wait'))}
""")
add('languages/zh-cn/the_exiles.po', '\n# ---- end of chapter 1\n' + ''.join(f'\n#. {k}\nmsgid {q(en)}\nmsgstr {q(zh)}\n' for k, (en, zh) in txt.items()))
print('chapter 1 ending added')
