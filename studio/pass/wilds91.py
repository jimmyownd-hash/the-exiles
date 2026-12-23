# 0.9.1 (exec'd at the end of build50.py): the five lairs, the three workings and the small camps, built instead of hinted at,
# and other company in each. Things w_<prop>_<n> are our own models (tools/props_wild.py): the first build knows only the
# game's decorations, so they start as a stone and tools/leaders.py gives them their name.
_cnt = {}
def _w(prop, at, look=270, **kw):
    """look: the way its front looks, degrees from east toward north"""
    _cnt[prop] = _cnt.get(prop, 0) + 1; t = -look % 360; _deco('w_%s_%d' % (prop, _cnt[prop]), at, 'rock12', turn=t - 360 if t > 180 else t, **kw)
def _say(key, title, text, qty=None): return dict(title=T('wt_' + key, title), effects=[{'text': T('ws_' + key, text)}])
def _mv(i, at): _BY_ = [x for x in S['structures'] if x['id'] == 'thing:' + i]; assert len(_BY_) == 1, i; _BY_[0]['at'] = list(at)
def _team(gid, key, at, parts):
    S['actors'][:] = [a for a in S['actors'] if not (a['id'].startswith('actor:%s_' % key) and a.get('group') == gid)]; _force(gid, key, at, parts)
for _pg, _h, _sl, _n in (([[41.4, 76], [46.8, 76], [46.8, 80.6], [41.4, 80.6]], 1152, 2, "Gruk's camp."), ([[81.9, 87.9], [86.2, 87.9], [86.2, 92.2], [81.9, 92.2]], 960, 2, 'The nest.'), ([[83.6, 48.4], [89, 48.4], [89, 53.4], [83.6, 53.4]], 2304, 2, "Black Wren's camp."),
                         ([[96.6, 91.2], [100, 91.2], [100, 97], [96.6, 97]], 176, 1, "The lizards' beach."), ([[59, 102.6], [65, 102.6], [65, 105.4], [59, 105.4]], 232, 1.5, "Orlo's beach."), ([[31.4, 80.4], [36.4, 80.4], [36.4, 84.8], [31.4, 84.8]], 608, 2, 'The ore pit.')):
    S['heights']['terraces'].append({'polygon': _pg, 'height': _h, 'slope': _sl, 'notes': _n})
for _pg in ([[42, 76], [46, 76], [47, 78], [46, 80], [42, 80]], [[83, 88], [86, 88], [86, 92], [82, 92]], [[84, 49], [88, 49], [89, 53], [85, 53]], [[32, 81], [36, 81], [36, 85], [32, 85]], [[57, 87], [61, 87], [62, 90], [58, 90]]):
    S['ground'].append({'material': 'dirt', 'polygon': _pg, 'notes': 'Trodden by whoever lives here.'})
# ---- Gruk: hides, bones and a gate of sharpened logs toward the valley
_w('totem', [43.9, 76.8], 0, **_say('totem', "The war band's totem", 'Three skulls on a pole, each bigger than the one above. Under the lowest somebody has scratched: ME NEXT. Gruk.'))
for _at, _l in (([42.4, 77.4], -20), ([42.3, 79.2], 10), ([43.9, 80.0], 70)): _w('hidetent', _at, _l)
_mv('hold_west_fire', [44.1, 78.5]); _w('spit', [44.1, 78.5], 0); _mv('hold_west_chest', [43.1, 78.3])
_w('bcage', [45.7, 76.7], 250, **_say('bcage', 'A cage', 'The last guest did not leave. He has left a note: do not try the stew.'))
for _at, _l in (([46.5, 76.9], 0), ([46.2, 79.4], 0)): _w('palis', _at, _l)
for _at in ([46.6, 77.5], [46.6, 78.9]): _w('warflag', _at, 0)
_team(71, 'war_band', [44, 78], [(550, 1.9, 0.0), (550, 1.7, 1.1), (550, 0.9, 1.5), (551, -0.6, 1.3), (551, -0.7, -0.6), (85, 1.4, -0.8), (85, 2.1, 0.7), (272, 0.5, -0.4, 14108), (550, -1.6, 1.9)])
# ---- Ssarak: a nest you can see over, a god of stone, a skin somebody has grown out of
_w('snest', [84.3, 90.5], 0, **_say('snest', 'The nest', 'Eggs the size of a helmet. One is broken from the inside, and it was not long ago.')); _w('snest', [82.8, 88.6], 0)
_w('serpidol', [85.4, 88.7], 220, **_say('serpidol', 'A coiled god', 'A serpent of green stone. The bowl at its foot holds small bones, sorted by size.'))
_w('shed', [83.9, 91.3], 0, **_say('shed', 'A cast skin', 'It is longer than your supply wagon, and it is the old size.'))
_mv('hold_east_chest', [85.5, 91.3]); _mv('hold_east_bones', [82.6, 90.0]); _w('bcage', [83.0, 90.2], 30)
_team(72, 'nest', [84, 90], [(493, -1.2, 1.1), (493, 1.0, 1.4), (494, -0.8, 0.0), (94, -0.6, -1.2), (94, 1.6, 0.2), (9, 0, 1.6), (9, -1.6, 0.4), (95, 0.6, -0.4, 14109), (94, 2.2, -1.0)])
# ---- Black Wren: four people who mean to leave quickly, and a post to see who is coming
_w('lookpost', [84.3, 49.4], 235, **_say('lookpost', "The outlaws' lookout", 'From up there you can count the tents of the camp. Somebody has: the number is cut into the rail, and corrected, and corrected again.'))
_w('leanto', [87.4, 49.3], 270); _w('leanto', [88.3, 51.9], 180)
_w('loot', [86.0, 49.2], 270, **_say('loot', 'Other people\'s things', 'Crates from the pack train, a helmet, a bag of silver buttons. Everything is packed for the road, and has been for months.'))
_deco('wren_fire', [86.3, 51.0], 'cmpfyr00'); _mv('hold_ridge_chest', [87.6, 52.8])
_team(73, 'outlaws', [86, 51], [(538, -1.4, 1.0), (538, 0.9, 1.5), (637, -0.8, -0.6), (202, -1.7, -0.6), (202, 1.6, -0.7), (603, 0.2, -0.8, 14110), (538, 2.0, 0.6)])
# ---- Kesh: the wreck, and huts on legs above the tide
_w('hullribs', [99.2, 95.9], 270); _w('reedhut', [97.6, 91.9], 300, **_say('reedhut', 'A hut on stilts', 'Reeds, tar and patience. The doorstep is worn by people with three toes.')); _w('reedhut', [98.9, 92.0], 260)
_w('fishrack', [97.2, 93.8], 0, **_say('fishrack', 'Drying fish', 'Nine fish, all looking the same way. So do the lizardmen.')); _deco('kesh_fire', [98.3, 93.4], 'cmpfyr00'); _mv('hold_beach_e_chest', [97.0, 92.9])
_team(74, 'lizards', [98.6, 94], [(571, -0.6, 1.0), (571, 0.6, 0.6), (571, 0.9, -0.8), (572, -0.9, -0.2), (573, 0.2, -0.9), (572, -0.1, 0.0, 14111), (571, -1.6, 0.4)])
# ---- Orlo: a wizard's study, the sea took the rest of it
_w('bookpost', [62.0, 103.4], 270, **_say('bookpost', "Orlo's study", 'The book is open at Fireball. The next page is burned. So is the one after it, and the table.'))
_w('perch', [62.7, 103.3], 270, **_say('perch', 'A parrot', 'It is not resting. It is not stunned. It has been nailed there.'))
_w('oldgun', [60.4, 104.9], 270, **_say('oldgun', 'A gun, sunk in the sand', 'Pointed at the sea, in case the sea comes back for the rest.')); _w('upboat', [64.2, 104.9], 200); _w('loot', [64.3, 103.2], 235)
_deco('orlo_flag', [61.0, 103.2], 'fla4__01'); _deco('orlo_fire', [61.4, 104.4], 'cmpfyr00'); _mv('hold_beach_s_chest', [63.3, 102.9])
for _k, _at in enumerate(([62.9, 104.6], [59.8, 103.6], [62.2, 105.2], [63.6, 104.2])): _deco('orlo_burn%d' % _k, _at, 'dec24x')
_team(75, 'pirates', [62, 104.2], [(181, -1.2, 0.6), (181, 1.3, 0.3), (182, 0.2, 0.9), (188, -0.9, -0.5), (188, 1.0, -0.8), (189, 0, -0.2, 14112), (182, -1.6, -0.6)])
# ---- the small camps: another face in each
_BYI = {x['id'][6:]: x for x in S['structures']}
_BYI['fill_wreck_w']['id'] = 'thing:w_hullribs_9'; _mv('w_hullribs_9', [40.4, 107.2]); _w('upboat', [38.8, 107.7], 30); _deco('west_fire', [39.4, 108.4], 'cmpfyr00')
_team(77, 'fill_w', [40, 108], [(181, -1.0, 0.7), (181, 1.0, 0.8), (188, -0.2, 0.9), (182, 0, -0.6)])
_w('reedhut', [30.2, 107.6], 300); _w('fishrack', [32.4, 108.8], 270); _w('totem', [31.6, 107.4], 270)
_team(78, 'fill_sw', [31.2, 108.6], [(604, -0.6, 0.6), (604, 0.8, 0.8), (605, 0.2, 0.2), (606, 0, -0.8), (605, 1.4, -0.4)])
_team(79, 'fill_se', [77.2, 107.6], [(226, -1.0, 0.2), (226, 0.9, 0.4), (227, 0, -0.4), (227, 0.5, 0.9), (228, -0.4, 0.8), (227, -1.2, 1.2)])
_team(80, 'fill_s', [82.0, 106.2], [(628, -0.8, 0.5), (628, 0.6, 0.6), (629, 0, -0.4), (628, 1.3, -0.5)])
_w('leanto', [98.4, 64.3], 300); _team(81, 'fill_ledge', [99.2, 65.2], [(202, -0.7, 0.4), (202, 0.8, 0.2), (85, 0.1, 0.9), (85, -0.6, 1.2), (85, 1.2, 1.0)])
_w('leanto', [50.6, 64.9], 270); _w('loot', [48.5, 64.8], 300)
_team(82, 'gorge', [50.6, 66.6], [(538, -0.8, 0.9), (538, 0.8, 1.0), (202, 0.2, -0.5), (611, -0.9, -0.3), (539, 0, 1.8)])
_w('hidetent', [75.6, 82.8], 200)
_w('loot', [88.9, 73.9], 230)
_team(94, 'hideout', [90.0, 73.0], [(637, -1.2, 1.0), (637, 1.2, 1.0), (538, -0.4, 1.5), (202, -1.4, -0.4), (611, 1.4, -0.4), (638, 0, -1.0), (539, 0.9, 0.4)])
# ---- the workings look like work
S['structures'][:] = [x for x in S['structures'] if x['id'] not in ('thing:ore_gear', 'thing:mine_sul_smoke')]
_deco('sul_smoke_a', [50.5, 106.0], 'smoke', **{'raise': 90}); _deco('sul_smoke_b', [51.7, 105.2], 'smoke')
_mv('mine_sul_site', [50.5, 106.0])
_w('orecart', [35.0, 83.4], 270); _w('oreheap', [35.0, 81.4], 200)
_w('logstack', [60.9, 88.6], 90); _w('plankpile', [58.0, 87.4], 270); _w('leanto', [60.4, 86.9], 270)
_w('crust', [51.7, 105.2], 0); _w('crust', [49.3, 105.4], 40); _w('crust', [51.4, 106.9], 200)
_team(91, 'mine_saw', [59.2, 89.8], [(538, -1.2, 0.8), (538, 1.2, 0.8), (202, 0.8, -1.4), (539, 0, 1.6)])
_team(93, 'mine_sul', [50.5, 107.0], [(227, -1.0, 0.2), (227, 1.1, 0.1), (228, 0, -1.6), (573, 1.4, -1.2), (227, 0.2, 1.4)])
# ---- nothing grows in the middle of a camp: the woods and boulders go round these
import math as _m
from shapely.geometry import Polygon as _P, box as _box
def _clear(x0, y0, x1, y1, ids=None):
    new = []
    for e in S['scatter']:
        p = _P(e['polygon']) if e.get('polygon') else None
        if p is None or not p.intersects(_box(x0, y0, x1, y1)) or 'Flower' in str(e.get('decoration') or e.get('kinds')): new.append(e); continue
        parts = [q for b in ((0, 0, 128, y0), (0, y1, 128, 128), (0, y0, x0, y1), (x1, y0, 128, y1)) for g in [p.intersection(_box(*b))] for q in (getattr(g, 'geoms', None) or [g]) if q.geom_type == 'Polygon' and q.area > .5]
        tot = p.area
        for k, q in enumerate(parts):
            n = int(e['count'] * q.area / tot + .5)
            if n: new.append(dict(e, id='%s_%d%s' % (e['id'], k, 'abcdef'[len([1 for z in new if z['id'].startswith(e['id'] + '_%d' % k)])]), count=n, polygon=[[round(a, 2), round(b, 2)] for a, b in list(q.exterior.coords)[:-1]]))
    S['scatter'] = new
for _r in ((41, 75, 48, 81), (81, 87, 87, 93), (83, 48, 89, 54), (58, 102, 65, 106), (57, 86, 62, 91), (32, 80, 37, 86)): _clear(*_r)
# the sand gives a fire's light back too strongly by day: the beach fires have burned down
for _i in ('kesh_fire', 'orlo_fire', 'west_fire'): next(x for x in S['structures'] if x['id'] == 'thing:' + _i)['decoration'] = 'dec24x'
