# 0.8.0 (exec'd at the end of port329.py): painted loading pictures, letters to keep, awards, companions, what is left
# of the first year at Castle Ironfist. Scripts with numbers: tools/gen329.py.
# ---- loading pictures (art/loading; tools/make_loading.py)
for _r2, _d2, _f2 in os.walk('art/loading/cooked/the_exiles'):
    for _n in _f2:
        if _n.endswith('.oytex'):
            _t = M + os.path.relpath(_r2, 'art/loading/cooked/the_exiles'); os.makedirs(_t, exist_ok=True); shutil.copy(os.path.join(_r2, _n), _t)
for _n in os.listdir('art/loading/icons'): shutil.copy('art/loading/icons/' + _n, M + 'assets/icons_x2/')
shutil.copy('art/loading/cooked/the_exiles/tables/loading_pictures.yml', M + 'tables/loading_pictures.yml')
# ---- letters
_items = yaml.safe_load(open(M + 'tables/items.yml', encoding='utf-8'))
_howto = zh("A letter to keep.  (To read it, pick it up and right-click on a character's portrait.)", '可以留着的信。（拿起它，在人物头像上点右键就能阅读。）'); _scr = []
for _n, _pic, _nm, _z, _tx, _zt in (
    (14136, 'item199', 'An Unsent Letter', '没有寄出的信', 'Kilburn. You were right to be angry and wrong about why. We did not run from the war. We ran from the oath. I have forty men here who would follow me anywhere, and I cannot think of anywhere.',
     '科尔本：你生气是对的，可是气错了地方。我们逃的不是战争，是誓言。我这里有四十个弟兄，我去哪儿他们都肯跟，可我想不出能去哪儿。'),
    (14137, 'item199', 'Letter to the Vanguard', '致先锋的信',
     "To my vanguard, wherever they have got to. The messenger tells me the gate may open in a year, or in fifty, and that he will wait either way. So I write this for whoever comes back up the mountain. The hut became a street. The street wants a wall, and the wall, my masons say, wants a castle. If you see it, tell me whether they built it straight. You never asked what you were owed. I noticed. I. of Ironfist.",
     '致我的先锋，不论你们此刻在哪里。信使说，石门也许一年后会开，也许要五十年，反正他都会等。所以这封信，我写给将来重新走上这座山的人。小屋已经连成了街，街说要有墙，石匠说有了墙就该有座城堡。你们要是见到了它，告诉我，他们砌得直不直。你们从来没问过我欠你们多少，我都看在眼里。艾恩法斯特'),
    (14138, 'item199', 'The Song from the Blanket', '毯子上的歌谣', 'First comes the wolf, whom nobody hears. Then the lamb, whom everybody hears. The ram comes third, too late as ever. And last the ewe, who knew it all along.',
     '最先来的是狼，谁也没听见。接着是羊羔，谁都听见了。第三个是公羊，照例来晚了。最后是母羊，她早就知道了。')):
    zh(_nm, _z); zh(_tx, _zt); _scr.append({'number': _n, 'text': _tx})
    _items.append({'number': _n, 'picture': _pic, 'name': _nm, 'value': 0, 'equip_stat': 'Mscroll', 'skill_group': 'Misc', 'unidentified_name': _nm, 'sprite': 77, 'description': _howto, 'content_flags': 'QuestItem'})
dump('tables/items.yml', _items); dump('tables/scrolls.yml', _scr)
_c = open(M + 'scripts/camp.lua', encoding='utf-8').read()
_o, _w = _line('Strange you should ask. Years ago', 'All but one. This one is addressed to you.', '只有一封不能留给我：信封上写的是你们的名字。'); assert _c.count(lstr(_o)) == 1
_c = _c.replace(lstr(_o), lstr(_w)); _i = _c.index(lstr(_w)); _j = _c.rindex('item = 0', 0, _i); _c = _c[:_j] + 'item = 14137' + _c[_j + 8:]
# ---- companions: Perrin the scout and Sergeant Pike, once they are home at the camp
_tp = yaml.safe_load(open(M + 'tables/npc_topics.yml', encoding='utf-8')); _sl = yaml.safe_load(open(M + 'tables/npc_topic_slots.yml', encoding='utf-8')); _lua = ['', '-- Two who will come along when asked (evt.AddFollower); scripts/pass.lua keeps them out of the camp meanwhile.',
    'local function companion(npc, home, ask, back, chat, join, full, bye, lines)',
    '    RegisterCanShowTopic(ask, function() return on(home) and not evt.HasFollower(npc) end)',
    '    RegisterCanShowTopic(back, function() return evt.HasFollower(npc) end)',
    '    RegisterCanShowTopic(chat, function() return evt.HasFollower(npc) end)',
    '    RegisterGlobalEvent(ask, "Come with us", function() if evt.AddFollower(npc) then evt.SetMessage(join) else evt.SetMessage(full) end end)',
    '    RegisterGlobalEvent(back, "Go back to the camp", function() evt.RemoveFollower(npc); evt.SetMessage(bye) end)',
    '    RegisterGlobalEvent(chat, "What do you think?", function()',
    '        for _, l in ipairs(lines) do if l[1] == 0 or on(l[1]) then evt.SetMessage(l[2]); return end end',
    '    end)', 'end']
for _t in ('Come with us', 'Go back to the camp', 'What do you think?'): zh(_t, {'Come with us': '跟我们走吧', 'Go back to the camp': '回营地去吧', 'What do you think?': '你怎么看？'}[_t])
def _comp(npc, home, base, *t):
    for k, title in enumerate(('Come with us', 'Go back to the camp', 'What do you think?')):
        _tp.append({'number': base + k, 'title': title, 'text': 0}); _sl.append({'target': f'engine:npc/{npc}', 'topics': base + k})
    s = [ltr(zh(*x)) for x in t[:3]]; _lua.append('companion(%d, %d, %d, %d, %d, %s, {' % (npc, home, base, base + 1, base + 2, ', '.join(s)))
    for q, e, z in t[3]: _lua.append('    {%d, %s},' % (q, ltr(zh(e, z))))
    _lua.append('})')
_comp(7140, 150141, 61341, ('Gladly. I am a scout. Sitting still is the thing I am worst at. I will walk behind and tell you what you have just stepped in.', '求之不得。我是个斥候，最不擅长的就是坐着不动。我走在后面，告诉你们刚才踩到了什么。'),
      ('You have company enough. A scout in a crowd is only a slow man with opinions.', '你们身边的人够多了。人堆里的斥候，不过是个走得慢、话又多的人。'), ('Back to the notice board, then. It will have missed me.', '那我回告示板那儿去。它该想我了。'),
      [(150010, 'I used to count tracks. Now I count roofs. There is one more every time we come back, and I have stopped writing it down.', '我以前数脚印，现在数屋顶。每回来一次就多一个，我已经懒得记了。'),
       (0, 'North is behind us, supper is in front of us, and nobody is following. As reports go, that is my best one yet.', '北边在身后，晚饭在前头，后面没人跟着。要说禀报，这是我最漂亮的一次。')])
_comp(7136, 150142, 61344, ('On foot, naturally. Column of two, no talking in the ranks. ...You may talk.', '当然是步行。两人一排，队列里不许说话。……你们可以说。'),
      ('Four is a full file. The regulations are quite clear about a fifth man: he carries the oats.', '四个人就是满编。关于第五个人，条例写得清清楚楚：他负责背燕麦。'), ('Back to the drill ground. The lads will have started standing on both legs.', '那我回校场去。小伙子们怕是又开始两条腿站着了。'),
      [(150107, 'I heard it, you know. When you blew the horn. I have been in the cavalry thirty years and I know a mare from the wind.', '你们吹号的时候，我听见了。我在骑兵团待了三十年，母马叫还是风叫，我分得出来。'),
       (0, 'You walk well. Heels down, eyes up. All you need is something under you.', '你们走得不错，脚跟压低，眼睛抬高。就差身子底下有点什么了。')])
dump('tables/npc_topics.yml', _tp); dump('tables/npc_topic_slots.yml', _sl, "# Each NPC's topics, at most six. Topics 1515-1565 are the game's Expert teachers.\n")
open(M + 'scripts/camp.lua', 'w', encoding='utf-8').write(_c + '\n'.join(_lua) + '\n')
# ---- awards
dump('tables/awards.yml', [{'number': 42101 + i, 'text': zh(*t), 'sort': 6} for i, t in enumerate((
    ('Masters of the Guild of Shadows', '暗影会的大师'), ('Dragoons of Ironfist', '艾恩法斯特的龙骑士'), ('Shepherds of the Fold', '羊倌兄弟会的牧羊人'),
    ("Lord Ironfist's Vanguard in the First Year", '第一年里艾恩法斯特领主的先锋'), ('Dug up the Ultimate Crown', '挖出了终极皇冠')))])
# ---- fifty years on: things of the mod's own on the game's map
_od = [('oldpillar', [-4740, 19420], 60), ('emptystone', [16400, 14950], 200), ('wolfstone', [17900, 14960], 250), ('hitchrail', [16080, -14830], 300), ('crookpost', [4560, -8330], 0)]
_ov = yaml.safe_load(open(M + 'maps/outd3.yml', encoding='utf-8'))
for _n, _at, _fa in _od: _ov.append({'id': 'first_year_' + _n, 'add': 'decoration', 'decoration': 'the_exiles_' + _n, 'at': _at, 'facing': _fa})
dump('maps/outd3.yml', _ov, "# Additions to Castle Ironfist (outd3.odm): the rune stone beside the Seer's house that leads to Pillar Pass, and what is\n# left there of the first year.\n")
_all = {b['name']: b for b in yaml.safe_load(open(M + 'models/indoor_decorations.yml', encoding='utf-8'))['decorations']}
dump('models/decorations.yml', {'decorations': [_all['the_exiles_' + n] for n, _, _ in _od]})
_dr = yaml.safe_load(open(M + 'tables/decorations.yml', encoding='utf-8'))
for _r in _dr:
    if _r['name'][11:] in dict((n, 1) for n, _, _ in _od): _r['flags'] = ''; _r['radius'] = 40; _r.pop('flags')
dump('tables/decorations.yml', _dr)
subprocess.run([sys.executable, 'tools/gen329.py', M, '--draft'], check=True)
for _e, _z in json.load(open('/tmp/gen329_zh.json', encoding='utf-8')).items(): zh(_e, _z)
_m = open(M + 'mod.yml', encoding='utf-8').read()
_rep('version: "0.7.1"', 'version: "0.8.0"')
_rep('  - {table: items, append: tables/items.yml}\n', '  - {table: items, append: tables/items.yml}\n  - {table: scrolls, append: tables/scrolls.yml}\n  - {table: awards, append: tables/awards.yml}\n  - {table: loading_pictures, append: tables/loading_pictures.yml}\n')
_rep('  monsters: {begin: 20503, end: 20514}\n', '  monsters: {begin: 20503, end: 20514}\n  awards: {begin: 42101, end: 42109}\n')
_rep('  - {kind: indoor_decoration_models, file: models/indoor_decorations.yml}\n', '  - {kind: indoor_decoration_models, file: models/indoor_decorations.yml}\n  - {kind: decoration_models, file: models/decorations.yml}\n')
_rep('  - {file: scripts/pass.lua, map: pillarpass.odm}\n', '  - {file: scripts/pass.lua, map: pillarpass.odm}\n  - {file: scripts/today.lua, map: outd3.odm}\n')
_rep('observers: 3, party: 1}', 'observers: 3, party: 1, followers: 1, map_timers: 1}')
open(M + 'mod.yml', 'w', encoding='utf-8').write(_m)
json.dump(ZH, open('/tmp/exiles_zh.json', 'w', encoding='utf-8'), ensure_ascii=False)
exec(open('port331.py', encoding='utf-8').read())   # 0.9.0
