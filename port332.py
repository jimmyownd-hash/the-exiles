# 0.9.1 (exec'd at the end of port331.py): player feedback on the chests, the sets, the shops and the old soldier.
# ---- a fourth piece of each set, in the company's own strongroom: nobody has to carry the weapon to wear three
_it = yaml.safe_load(open(M + 'tables/items.yml', encoding='utf-8'))
for _n, _pic, _st1, _sp, _m2, _v, _set1, _en, _z, _d, _dz in (
    (14140, 'ring9', 'Ring', 334, 0, 400, 'shadow_guild', 'A Ring Somebody Misses', '有人在找的戒指', 'There is a pale band inside it, the width of a finger that is not yours.', '戒指内圈磨出了一道白印，跟你的手指对不上。'),
    (14141, 'amulet1', 'Amulet', 335, 0, 400, 'missing_sheep', 'The Forty-First Bell', '第四十一只铃铛', 'The flock had forty. This one was made in case.', '羊群一共四十只。这一只是预备着的，万一呢。'),
    (14142, 'gontlet2', 'Gauntlets', 332, 4, 400, 'dragoons', "Dragoon's Rein Gloves", '龙骑士的缰绳手套', 'The palms are worn through where the reins ran. They still close on nothing, out of habit.', '掌心被缰绳磨穿了。手一空下来，还是习惯性地虚握着。')):
    _r = {'number': _n, 'picture': _pic, 'name': zh(_en, _z), 'value': _v, 'equip_stat': _st1, 'skill_group': 'Misc', 'mod1': 1 if _m2 else 0, 'mod2': _m2, 'identify_difficulty': 0, 'unidentified_name': _en, 'sprite': _sp, 'description': zh(_d, _dz), 'set_id': _set1}
    _it.append(_r)
_what = {'dragoons': ('Any 2: +5 Speed, +3 melee attack. Any 3: +10% melee damage, +10 HP.', '任意两件：速度 +5，近战命中 +3。任意三件：近战伤害 +10%，生命值 +10。'),
         'shadow_guild': ('Any 2: +5 Luck, +2 Disarm Trap and Perception. Any 3: +5 Accuracy, +6 AC.', '任意两件：幸运 +5，解除陷阱和感知各 +2。任意三件：准确 +5，护甲 +6。'),
         'missing_sheep': ('Any 2: +10 HP, +10 Body resistance. Any 3: +10 SP, +5 all resistances.', '任意两件：生命值 +10，肉体抗性 +10。任意三件：魔法值 +10，所有抗性 +5。')}
for _r in _it:
    if _r.get('set_id'): _e, _z = _what[_r['set_id']]; _o = _r['description']; _cut = ' Forty notches run down it, and none of them is crossed out.'; _r['description'] = zh((_o if len(_o + _e) < 200 else _o.replace(_cut, '')) + ' ' + _e, ZH[_o] + _z); assert len(_r['description']) <= 200, _r['name']
# ---- small finds of the shores and heights (studio/pass/plots91.py lays them out): to sell, to read, or for a child
for _n, _pic, _sp, _v, _en, _z, _d, _dz in (
    (14143, '7item279', 265, 15, 'Striped Shell', '条纹贝壳', 'Hold it to your ear and you can hear the sea. Hold it longer and you can hear Orlo.', '贴在耳边，能听见大海。听久一点，还能听见奥洛在骂人。'),
    (14144, 'wytprl', 367, 180, 'River Pearl', '河珠', 'Somebody in this pass is an oyster with ambitions.', '这山口里有只小贝，志气可不小。'),
    (14145, 'quill', 379, 40, 'Harpy Feather', '鹰身女妖的羽毛', 'They strike, and they are back where they started before you can answer. This one left in a hurry.', '她们打完就飞回原地，从来不等你还手。这一位走得急，落了点东西。'),
    (14146, 'clover', 387, 75, 'Four Leaf Clover', '四叶草', 'Commanders carry one for luck in battle. The other side also carries one.', '带兵的都爱揣一片，图打仗时运气好。对面也揣着一片。'),
    (14147, 'item316', 119, 10, 'Dried Fish', '鱼干', 'It has been in the sun since before you came. It is still the best cook on this coast.', '你们来之前它就在这儿晒着了。这一带海边，就数它手艺最好。'),
    (14148, 'bottle30', 346, 5, 'Letter in a Bottle', '瓶中信', "'To whoever finds this: send a boat. We have a boat. It has a hole. Send the rest of a boat. Orlo.'", '“谁捡到这封信，请派条船来。船我们有，破了个洞。请把船剩下的部分派来。奥洛。”'),
    (14149, 'bottle30', 346, 5, 'Letter in a Bottle', '瓶中信', "'Day 7. We have sailed all week and moved four squares. The captain says it is the ship. The crew says it is Monday again.'", '“第七天。开了整整一个礼拜，才挪了四格。船长说怪船慢，船员说：别急，明天又是礼拜一了。”'),
    (14150, 'bottle30', 346, 5, 'Letter in a Bottle', '瓶中信', "'The grail is buried exactly where the' - the rest is wet. On the back: 'P.S. Bring a shovel.'", '“神器就埋在”——后面全泡花了。背面还有一行：“又及：记得带铲子。”'),
    (14151, '7item288', 280, 600, 'A Town in a Bottle', '瓶中城', 'A whole town, towers and all, in a wine bottle. The label says: built one house a day. It took him a year, and he forgot the tavern.', '一整座城，连塔楼都有，全塞在酒瓶里。标签上写着：一天只能盖一栋。他盖了一年，最后发现忘了盖酒馆。')):
    assert max(len(_d), len(_dz)) <= 200; _it.append({'number': _n, 'picture': _pic, 'name': zh(_en, _z), 'value': _v, 'equip_stat': 'N / A', 'skill_group': 'Misc', 'identify_difficulty': 0, 'unidentified_name': _en, 'sprite': _sp, 'description': zh(_d, _dz)})
_it.append({'number': 14152, 'picture': 'amulet3', 'name': zh('Shell Necklace', '贝壳项链'), 'value': 250, 'equip_stat': 'Amulet', 'skill_group': 'Misc', 'mod1': 1, 'mod2': 5, 'identify_difficulty': 0, 'unidentified_name': 'Shell Necklace', 'sprite': 335,
            'description': zh('Strung by a girl of six, who swears by it: nobody who wore one has ever drowned in the mountains.', '一个六岁小姑娘穿的。她拍着胸脯担保：戴上它的人，没有一个在山里淹死过。')})
dump('tables/items.yml', _it)
_c1 = open(M + 'scripts/company.lua', encoding='utf-8').read()
for _a, _b, _z in (('Boots, sabre, cloak. All you lack is the horse.', 'Three pieces of the Dragoons. All you lack is the horse.', '龙骑士的行头凑齐三件了，就差一匹马。'), ('Gloves, belt, knife. The shadows make a little room for you.', 'Three pieces of the Guild. The shadows make a little room for you.', '暗影会的东西凑齐三件了。影子往旁边让了让，给你腾出一点地方。'),
                   ('Cap, belt, crook. Somewhere, somebody counts one more.', 'Three pieces of the Fold. Somewhere, somebody counts one more.', '羊倌的行头凑齐三件了。不知在哪儿，有人又多数了一只。')):
    assert _c1.count(_a) == 1, _a; _c1 = _c1.replace(_a, zh(_b, _z))
open(M + 'scripts/company.lua', 'w', encoding='utf-8').write(_c1)
# ---- the old soldier in the gazebo talks for himself
_np = yaml.safe_load(open(M + 'tables/npcs.yml', encoding='utf-8')); _np.append({'number': 7143, 'name': zh('Old Soldier', '老兵'), 'portrait': 324})
for _r in _np: _r['portrait'] = {7136: 7188, 7141: 7189, 7115: 7190, 7116: 7191, 7134: 7192, 7131: 7193, 7132: 7194, 7135: 7195, 7138: 7196, 7139: 7197, 7140: 7198, 7142: 7199, 7143: 7170, 7133: 7168, 7137: 7169}.get(_r['number'], _r['portrait'])   # tools/portraits.py NEW
dump('tables/npcs.yml', _np, "# The people of the camp and of the three companies. Aldous (7109), the Seer's apprentice, stands in the Seer's house (450).\n")
_tp = yaml.safe_load(open(M + 'tables/npc_topics.yml', encoding='utf-8')); _sl = yaml.safe_load(open(M + 'tables/npc_topic_slots.yml', encoding='utf-8'))
_lua = open(M + 'scripts/camp.lua', encoding='utf-8').read()
_topic(7143, 61361, 'A story', '讲个故事', [
    ([], [150136], "Slayer once spent a whole month collecting wood. Only wood. On the thirtieth day he stood before the enemy gate with eighty loads of timber and nine peasants. I was one of the peasants. Learn from other people's wars. They are cheaper.",
     '斯莱耶有一回整整一个月只采木头，别的什么都不采。第三十天，他站在敌人城门前，手里有八十车木料和九个农民。我就是那九个里头的一个。多学学别人打的仗吧，那样便宜。', dict(xp=250, set=[150136])),
    ([], [], "The timber? We are sitting under it. Somebody had to do something with eighty loads.", '那些木料？你们头顶上就是。八十车呢，总得派上点用场。')])
# ---- five striped shells for the retainer's daughter
_tp.append({'number': 61362, 'title': zh('Shells', '贝壳'), 'text': 0}); _sl.append({'target': 'engine:npc/7106', 'topics': 61362})
def _tr(e, z): zh(e, z); return ltr(e)
_lua += """RegisterGlobalEvent(61362, "Shells", function()
    if on(150162) then evt.SetMessage(%s) return end
    local n, before = mod.get("shells", 0), mod.get("shells", 0)
    while n < 5 and evt.HasItemAnywhere(14143) do RemoveItem(14143); n = n + 1 end
    mod.set("shells", n)
    if n >= 5 then
        evt.SetQuestBit(150162)
        evt.ForPlayer(Players.All); AddValue(Experience, 200); evt.ForPlayer(Players.Current)
        evt.GiveItem(14152)
        evt.SetMessage(%s)
    elseif n > before then evt.SetMessage(%s)
    elseif n > 0 then evt.SetMessage(%s)
    else evt.SetMessage(%s) end
end)
""" % (_tr("She has told the other children that it comes from a king's treasury. By this morning there were two kings in the story, and a dragon.", '她跟别的孩子说，那是国王宝库里的东西。到今天早上，故事里已经有两个国王和一条龙了。'),
       _tr("Five! She has counted them three times. Here, this is for you: she strung it herself. She kept two shells back for the sea, so that it knows where to come when it misses us.", '五个！她数了三遍。这个给你们，是她自己穿的。她留了两个，说要还给大海：万一哪天它想我们了，好知道上哪儿来找。'),
       _tr("She has put them in a row by size and says it is not five yet. She is right. She can only count to five, but she is very sure of it.", '她按大小排成了一排，说还不到五个。她说得对。她只会数到五，可这五个数，她一个都不含糊。'),
       _tr("Not five yet. She asks me every evening, and she looks behind me when I answer.", '还没到五个呢。她天天晚上问我，我一答话，她就往我身后瞧。'),
       _tr("My girl was born by the sea, at Varn, and she wants to know where we have put it. I said it is behind the hills. Now she wants five striped shells to prove it. If your road goes along the shore, bring them, and you will have done a kindness to my ears.", '我女儿是在瓦恩的海边生的，她老问我，咱们把海放哪儿去了。我说在山后头呢。这下可好，她非要五个条纹贝壳当证据。你们要是走到海边，就顺手捡几个回来吧，也算救救我的耳朵。'))
dump('tables/npc_topics.yml', _tp); dump('tables/npc_topic_slots.yml', _sl); open(M + 'scripts/camp.lua', 'w', encoding='utf-8').write(_lua)
# ---- the horn: say where it lies
_q = yaml.safe_load(open(M + 'tables/quests.yml', encoding='utf-8')); _k = 'find the company horn and sound it'; _hit = [r for r in _q if _k in r['text']]; assert len(_hit) == 1
_hit[0]['text'] = zh("Kill what lives behind the eighth stall of the stable: down through the loose boards, all the way to the bottom. The company horn lies in a heap of bridles beside its lair. Sound it in the ring of stones on top of the mountain, then return to Captain Hale.",
    '除掉第八个马栏后面的东西：从松动的木板钻进去，一直往下走到底。团里的号角就在它窝边的一堆笼头里，不在箱子里。拿到以后，去山顶的石圈里吹响它，再回来见黑尔队长。')
dump('tables/quests.yml', _q)
_bm = yaml.safe_load(open(M + 'tables/bolster_maps.yml', encoding='utf-8')); next(r for r in _bm if r['number'] == 9682)['custom_sky'] = '6sky01'   # a clear blue sky
dump('tables/bolster_maps.yml', _bm)
_m = open(M + 'mod.yml', encoding='utf-8').read()
_rep('version: "0.9.0"', 'version: "0.9.1"'); _rep('  decorations: {begin: 5101, end: 5160}\n', '  decorations: {begin: 5101, end: 5199}\n'); _rep('  sprites: {begin: 31001, end: 31060}\n', '  sprites: {begin: 31001, end: 31199}\n')
_rep('  items: {begin: 14101, end: 14139}\n', '  items: {begin: 14101, end: 14159}\n')
for _x in ('pillarpass.odm', 'unsworn_hideout.blv', 'dragoon_stable.blv', 'shepherds_fold.blv'): _rep('  %s: 2\n' % _x, '  %s: 3\n' % _x)
open(M + 'mod.yml', 'w', encoding='utf-8').write(_m)
json.dump(ZH, open('/tmp/exiles_zh.json', 'w', encoding='utf-8'), ensure_ascii=False)
# ---- sacks, buckets and pots out of doors: the game has models of them for its dungeons only, so in the open they were not
# drawn at all. Own rows with an outdoor binding (tools/leaders.py puts them in the sketch), and a crust for the sulfur vent.
_dr = yaml.safe_load(open(M + 'tables/decorations.yml', encoding='utf-8')); _db = yaml.safe_load(open(M + 'models/decorations.yml', encoding='utf-8'))
# the wilds' own models stand out of doors, and what is solid is bumped into
_in = yaml.safe_load(open(M + 'models/indoor_decorations.yml', encoding='utf-8')); _solid = {}
exec(open('tools/wild_col.py').read())
for _b in [b for b in _in['decorations'] if b['name'][11:] in WILD]:
    _in['decorations'].remove(_b); _db['decorations'].append(dict(_b, **({'collision': 'mesh'} if _b['name'][11:] in SOLID else {})))
dump('models/indoor_decorations.yml', _in)
for _r in _dr:
    if _r['name'][11:] in SOLID: _r['radius'] = 40; _r.pop('flags', None)
_no = max(r['number'] for r in _dr); _sp = max(r['sprite'] for r in _dr)
for _k, (_n, _hint, _mod, _h, _rad) in enumerate((('sack', ('Sack', '粮袋'), 'floursac', 72, 20), ('bucket', ('Bucket', '水桶'), 'bucket', 56, 16), ('bag', ('Bag', '袋子'), 'bag_a', 44, 16),
                                                   ('pouch', ('Bag', '袋子'), 'bag01', 60, 16), ('stewpot', ('Cauldron', '大锅'), 'cauldron_pot', 64, 28), ('rubbish', ('Rubbish', '垃圾堆'), 'trasheap', 90, 40)), 1):
    _dr.append({'number': _no + _k, 'name': 'the_exiles_' + _n, 'hint': zh(*_hint), 'radius': _rad, 'height': _h, 'sprite': _sp + _k})
    _db['decorations'].append({'name': 'the_exiles_' + _n, 'model': 'engine/models/mm6_deco_%s.glb' % _mod, 'height': _h})
dump('tables/decorations.yml', _dr); dump('models/decorations.yml', _db)
json.dump(ZH, open('/tmp/exiles_zh.json', 'w', encoding='utf-8'), ensure_ascii=False)
exec(open('port400.py', encoding='utf-8').read())   # 1.0.0, chapter 2
