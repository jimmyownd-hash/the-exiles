# The three companies' things (exec'd at the end of port327.py).
def _it(n, pic, name, zhn, desc, zhd, sprite, stat='N / A', group='Misc', value=0, quest=True, mods=None, equip=None):
    zh(name, zhn); zh(desc, zhd)
    r = dict(number=n, picture=pic, name=name, value=value, equip_stat=stat, skill_group=group)
    if mods: r.update(mod1=mods[0], mod2=mods[1], identify_difficulty=0)
    r.update(unidentified_name=name, sprite=sprite)
    if equip: r.update(equip_x=equip[0], equip_y=equip[1])
    r['description'] = desc
    if quest: r['content_flags'] = 'QuestItem'
    open(M + 'tables/items.yml', 'a', encoding='utf-8').write(yaml.safe_dump([r], allow_unicode=True, sort_keys=False, width=1000))
_it(14118, 'scroll5', 'Muster Roll', '点名册', 'Quest Item: The muster roll of the Ironfist Dragoons. Forty riders, seven horses, all expected back.', '任务物品：艾恩法斯特龙骑士团的点名册。四十名骑手，七匹战马，全都写着“应会归队”。', 337)
_it(14119, 'horn', 'Company Horn', '骑兵团号角', 'Quest Item: The horn of the Ironfist Dragoons, dented but whole. It wants a high place and a clear wind.', '任务物品：艾恩法斯特龙骑士团的号角，瘪了几处，但没有破。要在高处、顺风时吹。', 353)
_it(14120, 'keys1', 'Bathhouse Key', '浴室钥匙', 'Quest Item: A key chewed at one end. A paw print is cut into the bow.', '任务物品：一头被啃过的钥匙，柄上刻着爪印。', 347)
_it(14121, 'keys2', 'Store Key', '仓库钥匙', 'Quest Item: A wet key. A drop of water is cut into the bow.', '任务物品：一把湿漉漉的钥匙，柄上刻着水滴。', 347)
_it(14122, 'keys3', 'Counting Room Key', '账房钥匙', 'Quest Item: A small key. An ear of oats is cut into the bow.', '任务物品：一把小钥匙，柄上刻着一穗燕麦。', 347)
_it(14123, 'keys4', 'White Hall Key', '白厅钥匙', 'Quest Item: A silver key with a star on the bow. It is warm.', '任务物品：一把柄上带星的银钥匙，摸着是温的。', 347)
_it(14124, 'chime', 'Chimes of Harmony', '和声乐钟', 'Quest Item: Silver bells on an oak frame, made to count sheep by.', '任务物品：橡木架上的一排银铃，本来是用来数羊的。', 385)
_it(14125, 'item123', 'Bale of Wool', '一捆羊毛', 'Quest Item: One white fleece with a red thread through it.', '任务物品：一张穿着红线的白羊毛。', 29)
_it(14126, 'item122', "Dragoon's Riding Cloak", '龙骑士的骑行斗篷', 'Cut long at the back, to lie over a horse. Captain Hale sewed the hem herself. The pocket holds one lump of sugar.', '后摆裁得很长，好盖在马背上。下摆是黑尔队长亲手缝的。口袋里有一块方糖。', 29, 'Cloak', 'Misc', 600, False, (1, 6))
_it(14127, 'item079', "Shepherd's Crook", '牧羊人的牧杖', 'Oak, worn smooth at the height of a tired hand. Good for wolves, better for people. Forty notches run down it, and none of them is crossed out.', '橡木的，在疲惫的手会握住的高度磨得发亮。对付狼好用，对付人更好用。杖身上刻着四十道痕，一道也没有划掉。', 17, 'Weapon2', 'Staff', 600, False, ('2d4', 5), (10, 63))
# written again: the names above were added after the catalogue was first saved
_it(14128, 'item258', 'The Ultimate Crown', '终极皇冠', 'Four lords dug up a continent for it. The gold has worn off, and so has the plus twelve. It still fits.', '四位领主为它翻遍了整块大陆。金子磨没了，那个“全属性加十二”也磨没了。戴着倒还合适。', 27, 'Helm', 'Misc', 1500, False, (1, 9), (0, 0))
json.dump(ZH, open('/tmp/exiles_zh.json', 'w', encoding='utf-8'), ensure_ascii=False)
