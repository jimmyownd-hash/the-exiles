"""The Dragons' Hoard (map 9688): one long cave, three hundred years of wages on its floor, and somebody asleep on them. Gold
rings when it is stepped on (scripts/hoard.lua). Coordinates: x east, y north; the way in is in the east."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from dunlib import Dungeon
from archlib import *
D = Dungeon('rock', 9); T = D.T
D.theme('rock', ('d2ceil4', [256, 256]), ('D2flor5', [128, 128]), ('d2ceil4', [256, 256]))
D.poly('mouth', 'The mouth', [[1500, -220], [1900, -260], [2140, -60], [2120, 190], [1800, 280], [1500, 200]], 0, 300, ambient=26)
D.path('throat', 'The throat', [[860, 340, -96], [860, 0, -64], [1468, 0, 0]], 256, 256)
D.poly('boots', 'The boot room', [[728, 372], [992, 372], [1120, 560], [1060, 960], [760, 960], [480, 840], [480, 600]], -96, 208, ambient=10)
D.path('crawl', 'A crack for thin people', [[448, 720, -96], [240, 720, -64], [0, 900, -20], [-420, 940, 24], [-600, 720, 0], [-828, 720, 0]], 208, 248)
D.path('gullet', 'The gullet', [[128, 1640, -352], [560, 1640, -288], [910, 1400, -192], [910, 992, -96]], 288, 288)
D.poly('nest', 'The old nest', [[-540, 1380], [-200, 1300], [96, 1500], [96, 1800], [-160, 2000], [-560, 1960], [-700, 1810], [-700, 1510]], -352, 64, ambient=9)
D.path('fall', 'The slide of coins', [[-1360, 1300, -480], [-1360, 1480, -448], [-1080, 1660, -400], [-732, 1660, -352]], 256, 288)
D.poly('hoard', 'The hoard', [[-2700, -420], [-2200, -820], [-1500, -840], [-980, -500], [-860, 40], [-860, 900], [-1080, 1268], [-1640, 1268], [-1900, 1200], [-2500, 900], [-2860, 300]], -480, 640, ambient=14,
       levels=[{'id': 'level:bank', 'outline': [[-2560, -300], [-2100, -620], [-1720, -560], [-1700, -80], [-2080, 260], [-2500, 240]], 'floor': -440, 'surface': D.tex('D2flor5', [128, 128]), 'notes': 'Where she lies.'}])
def sec(a, b): o = D.open(a, b, shape='section'); D.opens[-1].pop('width'); D.opens[-1].pop('height'); return o
D.box('drop', 'A hole in the wall', -960, 560, -732, 860, 0, 200) if False else None
sec('mouth', 'throat'); sec('throat', 'boots'); sec('boots', 'crawl'); sec('boots', 'gullet'); sec('gullet', 'nest'); sec('nest', 'fall'); sec('fall', 'hoard')
sec('crawl', 'hoard')
D.start = {'room': 'room:mouth', 'at': [1960, 40], 'facing': 'w'}
D.add('exits', id='exit:out', room='room:mouth', wall=2, size=[160, 224], surface=D.tex('dkwdr', [160, 208]), to='exit:ledge'); D.ev('exit', 'exit', 'exit:out', title=T('Out on the ledge', '回到崖边'))
D.plat('sign', 'mouth', [1560, 150], [24, 96], 88, ('bmplnk', [256, 256])); D.read('sign', 'plat:sign', T('A board on a stake', '木桩上的牌子'), T('PAY DAY: last of the month. Leave gold HERE. Do not go in. If you go in: boots OFF. If you hear breathing, that is good. If you do not hear breathing, that is bad.', '发饷日：每月最后一天。金子放在这里。不要进去。非要进去，靴子脱了。听得见喘气声，是好事。听不见喘气声，是坏事。'))
D.plat('bootpile', 'boots', [980, 760], [160, 120], 40, ('leath' if False else 'bmplnk', [256, 256]))
D.ev('bootpile', 'script', 'plat:bootpile', title=T('Boots', '靴子'), effects=[{'lua': 'if hoard_boots then hoard_boots() end'}])
D.plat('stand', 'hoard', [-2620, 80], [72, 72], 64, ('CsTr128', [128, 128])); D.ev('contract', 'script', 'plat:stand', title=T('A sheet of paper under a gold cup', '压在金杯下的一张纸'), effects=[{'lua': 'if hoard_paper then hoard_paper() end'}])
D.mon('elder', 'hoard', 225 if False else 223, [-2140, -160], 1, hostile=False, npc=7149, immobile=True, facing=30)
for i, (rm, n, x, y, g) in enumerate((('crawl', 401 if False else 634, -20, 900, 2), ('crawl', 634, -380, 935, 2), ('crawl', 634, -200, 918, 2), ('throat', 482, 1100, 0, 3), ('gullet', 483, 900, 1380, 3), ('gullet', 482, 600, 1600, 3), ('nest', 638, -300, 1560, 4), ('nest', 637, -420, 1760, 4), ('nest', 639, -120, 1760, 4), ('nest', 638, -260, 1880, 4), ('nest', 639, -500, 1700, 4), ('gullet', 483, 760, 1510, 3), ('crawl', 635, 120, 810, 2))): D.mon('m%d' % i, rm, n, [x, y], g)
D.chest('nest', 'nest', [-560, 1860], 5, 3); D.chest('hoard', 'hoard', [-1060, -260], 5, 4, facing=77)
COINS = [(-1500, 960, 0), (-1240, 760, 40), (-1700, 700, 90), (-1420, 420, 10), (-1120, 300, 60), (-1900, 480, 30), (-1560, 120, 80), (-1300, -120, 20), (-2240, 620, 0), (-1500, -420, 50), (-2380, -520, 10), (-2600, 420, 70), (-1840, -700, 0)]
for i, (x, y, f) in enumerate(COINS): D.prop('coin%d' % i, 'hoard', ('goldchest', 'goldcups', 'goldarms', 'goldcups')[i % 4], [x, y], (270 + f * 3) % 360)
for i, (rm, x, y, f) in enumerate((('fall', -1050, 1660, 0), ('fall', -1350, 1450, 50), ('nest', -640, 1560, 0))): D.prop('coinf%d' % i, rm, 'goldcups', [x, y], f)
for i, (rm, n, x, y) in enumerate((('mouth', 'stlmite1', 1980, -120), ('nest', 'stlmite1', -170, 1450), ('hoard', 'stlmite2', -930, 100), ('hoard', 'stlmite3', -2040, 1020), ('hoard', 'stlmite1', -2760, 330), ('hoard', 'dec19', -1500, 1130))): D.deco('d%d' % i, rm, n, [x, y])
D.prop('nesteggs', 'nest', 'haypile', [-420, 1640], 0); D.prop('gc0', 'crawl', 'glowcaps', [-200, 925], 0); D.prop('gc1', 'boots', 'glowcaps', [560, 820], 40); D.prop('cr0', 'hoard', 'crystals', [-2660, -300], 0)
for i, (rm, x, y, r, c) in enumerate((('mouth', 1860, 20, 1000, (225, 220, 205)), ('throat', 1100, 0, 600, (110, 100, 90)), ('boots', 800, 660, 800, (170, 130, 80)), ('crawl', -200, 930, 600, (70, 130, 110)), ('gullet', 900, 1420, 700, (120, 90, 60)), ('nest', -280, 1650, 900, (170, 120, 70)), ('fall', -1080, 1660, 700, (190, 150, 70)), ('hoard', -1500, 500, 1500, (230, 180, 80)), ('hoard', -2200, -200, 1400, (220, 160, 70)), ('hoard', -1300, -400, 1000, (200, 150, 70)))): D.light('l%d' % i, rm, [x, y], r, tuple(int(v * (.8 if rm == 'mouth' else .55)) for v in c))
# ---- the look: warm bedded rock, trodden dirt, and coins where there should be a floor
K_, L_, Q_, O_ = ('the__cvrk', (640, 640)), ('the__cvdk', (640, 640)), ('the__cvfl', (256, 256)), ('the__coin', (192, 192))
D.look('mouth throat boots', L_, Q_, L_); D.look('crawl gullet nest', K_, Q_, L_); D.look('hoard', K_, Q_, K_); D.look('fall', K_, O_, K_)
cavern(D, 'mouth', 236, 420, 11, 200, k=1.2, wob=36); cavern(D, 'boots', -96 + 236, 330, 12, 200, k=1.2, wob=36); cavern(D, 'nest', -352 + 250, 230, 13, 220, k=1.3, wob=50); cavern(D, 'hoard', -480 + 300, 820, 14, 300, (220, 64), 1.5, 90, [(-860, 560, 640, 300)])
tunnel(D, 'throat', 160, 220, 36); tunnel(D, 'crawl', 150, 206, 30); tunnel(D, 'gullet', 180, 226, 40); tunnel(D, 'fall', 180, 232, 40)
H_ = D.R['hoard']; oc = lambda x, y, a, b, t=0: [[round(x + a * math.cos(q) * math.cos(t) - b * math.sin(q) * math.sin(t)), round(y + a * math.cos(q) * math.sin(t) + b * math.sin(q) * math.cos(t))] for q in [k * math.pi / 4 + .39 for k in range(8)]]
H_['levels'] = [{'id': 'level:bank', 'outline': [[-2400, -240], [-2080, -470], [-1820, -430], [-1800, -100], [-2060, 130], [-2370, 120]], 'floor': -424, 'bank': 90, 'surface': D.sf(O_), 'edge': D.sf(O_), 'notes': 'Where she lies.'}]
for i, (x, y, a, b, h, t) in enumerate(((-1330, 560, 90, 50, 52, .4), (-2290, 420, 120, 60, 60, -.3), (-1250, -420, 70, 80, 44, .2), (-1760, 1000, 110, 46, 46, .1))): H_['levels'].append({'id': 'level:dune%d' % i, 'outline': oc(x, y, a, b, t), 'floor': -480 + h, 'bank': 110, 'surface': D.sf(O_), 'edge': D.sf(O_)})
H_['pillars'] = [{'outline': [[-2000, 560], [-1880, 520], [-1800, 600], [-1830, 720], [-1950, 760], [-2030, 680]]}, {'outline': [[-1180, -90 + 0], [-1090, -110], [-1040, -20], [-1100, 60], [-1190, 40]]}] if False else []
if not H_['pillars']: H_.pop('pillars')
n_ = 0
for rm, away, want in (('hoard', [(-2140, -160, 430)], 13), ('nest', [], 4), ('mouth', [(1960, 40, 150)], 2)):   # dripstone hangs from the bends of the roof, where its height is known
    r = D.R[rm]; got = []; inner = [q for q in r['ceiling_points'] if q[:2] not in r['outline']]
    for x, y, z in sorted(inner, key=lambda q: (q[0] * 7 + q[1] * 13) % 101):
        if len(got) >= want or any(math.hypot(x - a, y - b) < c for a, b, c in away) or any(math.hypot(x - a, y - b) < 250 for a, b in got): continue
        big = z - r['floor'] - 420 > 420; L = 420 if big else 240
        if z - r['floor'] - L < 210: continue
        got.append((x, y)); D.prop('drip%d' % n_, rm, 'hangrock2' if big else 'hangrock', [x, y], (x * 7 + y) % 360, height=z - r['floor'] - L); n_ += 1
    print(rm, 'dripstone', len(got))
D.prop('oldribs', 'hoard', 'oldribs', [-2480, 690], 30); D.prop('cr1', 'hoard', 'crystals', [-2330, -650], 120); D.prop('cr2', 'hoard', 'crystals', [-2730, 180], 220); D.light('lcr', 'hoard', [-2560, -330], 900, (96, 80, 190)) if False else D.light('lcr', 'hoard', [-2560, -330], 900, (70, 60, 150))
D.swap('bootheap', 'bootpile', facing=270); D.swap('dutypost', 'sign', facing=0)
# ---- how they fight: a gang that has been stealing from a dragon for eleven years, one coin at a time
OWN = lambda own, base: own if D.PROPS else base
D.part('loose', 1, 'm3'); D.crew(1, 'throat', 3, [(482, 'loose', [1300, 0], [1180, 30], [860, 120]), (483, 'loose', [980, -20])])
D.crew(2, 'boots', 5, [(621, 'loose', [620, 700], [900, 860]), (620, 'loose', [700, 520], [560, 640], [840, 460], [1000, 620], [760, 900])])
D.ambush(5, [800, 640], 260, 'Some of the boots are lived in.', '有些靴子里是住了人家的。')
D.part('soldier', 3, 'm0', 'm1', 'm2', 'm12'); D.crew(3, 'crawl', 2, [(634, 'loose', [60, 860], [-100, 912], [-300, 930], [-560, 780]), (635, 'soldier', [-470, 900]), (636, 'captain', [-640, 720])])
D.part('loose', 4, 'm4', 'm5', 'm11'); D.crew(4, 'gullet', 6, [(43, 'captain', [420, 1640]), (43, 'shield', [700, 1560], [560, 1640])])
D.part('soldier', 5, 'm6', 'm7', 'm9', 'm10'); D.part('shield', 5, 'm8'); D.crew(5, 'nest', 4, [(OWN(20572, 639), 'meg', [-460, 1560]), (406, 'soldier', [-60, 1640], [-180, 1900]), (407, 'shield', [-300, 1740]), (406, 'lookout', [40, 1660]), (202, 'archer', [-600, 1700], [-440, 1890])])
D.plat('oddcoin', 'nest', [-620, 1840], [32, 32], 44, ('CsTr128', [128, 128])); D.ev('oddcoin', 'script', 'plat:oddcoin', title=T('One coin, by itself', '单独放着的一枚金币'), effects=[{'lua': 'if thread then thread(7) end'}])
D.host_done()
D.write()
