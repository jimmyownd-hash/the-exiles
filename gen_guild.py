# The Unsworn guild (run after gen_stories): Tolly, who keeps the cellar hatch, takes the party in and raises them in three ranks.
M = 'out/mods/the_exiles/'
q = lambda s: '"' + s.replace('"', '\\"') + '"'
NPC_T = 7134
U1, U2, U3 = 150067, 150068, 150069       # member, journeyman, master of the Unsworn
LEDGER, BOARD, KEY = 150047, 150057, 14114
T = {}
def t(k, en, zh): T[k] = (en, zh); return k
t('n_tolly', 'Tolly', '托利')
t('ti_u_who', 'The man at the hatch', '地窖口的人')
t('x_u_who', "I am Tolly. I sit by the hatch and watch the road, and if you ask who pays me, nobody does. I am not one of them, mind. Not exactly. A man has to sit somewhere.", "我是托利。我坐在地窖口看路，你要问谁给我发钱，没人发。别误会，我不算他们的人。不算严格意义上的。人总得有个地方坐着。")
t('ti_u_join', 'Join the Unsworn', '加入暗影会')
t('x_u_join', "You went down and came back up, and you did not take the strongroom for yourselves. That is rarer than you think. Fine. Rule one: we swore to no lord, so do not ask us to. Rule two: the left hand opens what the right hand shuts. Rule three: there is no rule three, we lost it. You are Hangers-on of the Unsworn now.", "你们下去了，又上来了，还没把保险室据为己有。这比你想的要少见。行吧。第一条：我们不向任何领主起誓，所以别要求我们起誓。第二条：左手开的，右手来关。第三条：没有第三条，丢了。从现在起，你们是暗影会的“食客”。")
t('ti_u_two', 'Prove yourselves', '证明你们自己')
t('x_u_two', "The Guildmaster's key! Black iron, the old eye on the bow. He wore it round his neck for years and slept with one hand on it. Good. The strongroom is ours to guard now, and you are Journeymen of the Unsworn. The key stays with me. Do not look at me like that.", "头目的钥匙！黑铁的，柄上刻着那只老眼睛。他戴在脖子上好几年，睡觉都用一只手按着。好。保险室现在归我们看管，你们是暗影会的“帮手”了。钥匙留在我这儿，别那样看我。")
t('w_u_two', "Bring me the Guildmaster's key. He carries it himself. I am sure he will be happy to hand it over.", "把头目的钥匙带来。他随身带着。我相信他会很乐意交出来的。")
t('ti_u_three', 'The first oath', '第一誓言')
t('x_u_three', "You found the hall of the first oath? And the board? Then you know Bram stole it, and you know that Bram was one of us, and that we put his face on the wall anyway. That is the whole guild in one picture. Masters of the Unsworn, then. When the Guild is a rumour, someone will say it was always just thieves. Let them. You know better.", "你们找到了第一誓言大厅？还有指认板？那你们就知道是布拉姆偷的，也知道布拉姆是我们自己人，而我们还是把他的脸画在了墙上。整个公会就在这一幅画里了。那么，你们是暗影会的“大师”。等公会变成一个传闻，会有人说我们从来只是贼。随他们说去，你们知道真相。")
t('w_u_three', "Not yet. Go down below the hall of the cellars, through the stone that asks a question. Come back when the thief has been named.", "还不行。去地窖大厅的下面，穿过那块会提问的石头。等小偷被指认出来再回来。")
t('ti_u_talk', 'Of Bob and other things', '关于鲍勃和别的事')
t('x_u_talk', "Bob never read the stone. We told him. Everyone was told. He walked into the stair on the first night, said a very short word, and has been lying there since. We left him the cloak. It seemed the least we could do.", "鲍勃没读那块石头。我们告诉过他，大家都告诉过他。第一天晚上他一头撞进楼梯，说了一个很短的词，从此就躺在那儿了。我们把斗篷留给了他，这是我们至少能做的。")

topics = [(61294, 'ti_u_who', None), (61295, 'ti_u_join', 'req'), (61296, 'ti_u_two', 'req'), (61297, 'ti_u_three', 'req'), (61298, 'ti_u_talk', 'req')]
add = lambda p, s: open(M + p, 'a', encoding='utf-8').write(s)
add('tables/npcs.yml', f"\n- number: {NPC_T}\n  name: {q(T['n_tolly'][0])}\n  portrait: \"0126\"\n")
add('tables/npc_topics.yml', ''.join(f"- number: {n}\n  title: {q(T[k][0])}\n  text: 0\n" for n, k, _ in topics))
add('tables/npc_topic_slots.yml', ''.join(f"- {{target: engine:npc/{NPC_T}, topics: {n}}}\n" for n, _, _ in topics))
H = [dict(topic=61294, text='x_u_who'),
     dict(topic=61295, req=[LEDGER], forbid=[U1], setq=[U1], xp=1000, text='x_u_join'),
     dict(topic=61296, req=[U1], forbid=[U2], setq=[U2], xp=3000, item=KEY, text='x_u_two', wait='w_u_two'),
     dict(topic=61297, req=[U2, BOARD], forbid=[U3], setq=[U3], xp=5000, text='x_u_three', wait='w_u_three'),
     dict(topic=61298, req=[U3], text='x_u_talk')]
out = "\n# ---- The Unsworn guild (gen_guild.py)\n"
for h in H:
    out += f"- topic: {h['topic']}\n"
    if 'req' in h: out += f"  requires_qbits: {h['req']}\n"
    if 'forbid' in h: out += f"  forbids_qbits: {h['forbid']}\n"
    if 'item' in h: out += f"  consume_item: {h['item']}\n"
    if 'xp' in h: out += f"  reward_experience: {h['xp']}\n"
    if 'setq' in h: out += f"  set_qbits: {h['setq']}\n"
    out += f"  text: {q(T[h['text']][0])}\n"
    if 'wait' in h: out += f"  not_ready_text: {q(T[h['wait']][0])}\n"
    out += "\n"
add('tables/hand_ins.yml', out)
add('languages/zh-cn/the_exiles.po', '\n# ---- the Unsworn guild\n' + ''.join(f'\nmsgid {q(en)}\nmsgstr {q(zh)}\n' for en, zh in T.values()))

# ---- the two new maps' rows (map card, bolster), after the Abandoned Temple's like the hideout's
import yaml
rows = yaml.safe_load(open(M + 'tables/maps.yml', encoding='utf-8')); base = [r for r in rows if r['number'] == 9683][0]
for num, f, en, zh, enc in [(9684, 'dragoon_stable.blv', "The Dragoons' Stable", '龙骑士团马厩', ['Skeleton', 'BBat', 'Skeleton']),
                            (9685, 'shepherds_fold.blv', "The Shepherds' Fold", '羊倌圈', ['PeasantM3', 'Cleric', 'PeasantM3'])]:
    r = dict(base, number=num, file=f, name=en)
    for i, m in enumerate(enc, 1): r['encounter%d_picture' % i] = r['encounter%d_monster' % i] = m
    rows.append(r)
    add('tables/bolster_maps.yml', "- number: %d\n  note: %s\n  continent: 3\n  spells: x\n  summons: x\n" % (num, q(en)))
open(M + 'tables/maps.yml', 'w', encoding='utf-8').write(yaml.safe_dump(rows, allow_unicode=True, sort_keys=False))
