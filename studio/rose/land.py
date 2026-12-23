"""The Rosewood (chapter 2, Lady Lamanda's country). After the Tularean Forest (MM7): ways sunk between wooded banks, a city
round one tree, a long white bridge over a lake. In the north-west a warm spring comes down the hill in white basins,
one below the other, and feeds the lake; in the south-west somebody has been cutting wood."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ch2lib'))
from landlib import *
TREE = (54, 55); LAKE = 224; ISLE = (93, 35)
POOLS = [((29.5, 30), 2.6, 2.0, 2016), ((33.8, 34.4), 2.7, 2.0, 1728), ((38.4, 32.0), 2.4, 2.1, 1440), ((42.0, 37.2), 2.7, 1.9, 1152), ((47.4, 35.2), 2.5, 2.1, 864), ((52.4, 32.2), 2.7, 2.1, 608)]   # centre, half width, half depth, height
def oval(c, a, b, n=12, w=.0, s=0): return [(c[0] + a * (1 + w * math.sin(3 * t + s)) * math.cos(t), c[1] + b * (1 + w * math.cos(2 * t + s)) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
SHORE = curve([(70, 26), (78, 21.5), (90, 21), (101, 24), (106, 34), (104, 46), (98, 53), (88, 54), (79, 50), (71, 43), (67.6, 34)], 5, True)
PONDS = {'lake': whole(Polygon(SHORE).difference(Polygon(oval(ISLE, 6.4, 5.4, 16, .12))).difference(LineString([(ISLE[0] + 4, ISLE[1]), (112, 38)]).buffer(1.2)).exterior.coords)}
PONDS.update({'pool%d' % k: whole(oval(c, a, b)) for k, (c, a, b, h) in enumerate(POOLS, 1)}); LEVEL = {'lake': LAKE}; LEVEL.update({'pool%d' % k: h for k, (_, _, _, h) in enumerate(POOLS, 1)})
GLADE = (60, 83)
# the ways through the wood: sunken, winding, and each with a bank on both sides
LANES = [([(62, 114), (62, 106), (58.5, 101), (60, 95), (64, 91), (62, 87), GLADE], [1250, 1248, 1120, 960, 800, 672, 640]),
         ([GLADE, (54, 81), (48.5, 83), (45, 78), (48, 72.6), (52, 69), (53.6, 63)], [640, 640, 672, 736, 736, 704, 672]),
         ([GLADE, (66, 82), (72, 85.6), (78, 83), (81, 77), (77.6, 71.4), (80, 65), (79, 59), (75, 53.6)], [640, 672, 800, 900, 832, 704, 560, 400, 320]),
         ([(48.5, 83), (42, 86.6), (37, 84), (32, 86)], [672, 768, 832, 864]), ([(45, 78), (38, 75.4), (35, 69), (30.6, 66), (28, 60), (31, 54), (37, 52.6), (44, 54.6)], [736, 800, 832, 864, 896, 832, 736, 672]),
         ([(63.6, 56), (69, 57.4), (75, 53.6)], [672, 480, 320]), ([(56, 45.4), (59, 40), (64, 37.6), (66.6, 32), (68.6, 26), (74, 20.6)], [672, 520, 352, 304, 304, 304]),
         ([(48.4, 46.4), (43.6, 43), (37, 41.4), (31, 39.6), (25.6, 35.6), (24.6, 29), (29, 24.6)], [672, 960, 1376, 1696, 1984, 2144, 2208]),
         ([(78, 83), (86, 86), (92, 82), (96, 76), (94, 68), (97, 60)], [900, 1000, 1056, 1056, 960, 860])]
def build():
    H = 1180 + 300 * noise(22, 5) + 760 * ss(.0, .85, ridged(13, 7)) + 150 * noise(6, 8)            # wooded banks
    H += 900 * ss(50, 26, (xx + yy) * .5) + 500 * ss(80, 104, xx) * ss(60, 80, yy)          # the hill of the spring; the south-east heights
    sh = Polygon(SHORE); m = np.zeros((N, N), np.uint8); cv2.fillPoly(m, [np.round(np.array(SHORE)).astype(np.int32)], 1); d = cv2.distanceTransform(1 - m, cv2.DIST_L2, 5)
    H = mix(H, 288 + 40 * noise(6, 11), ss(5.2, 1.6, d + 1.2 * noise(8, 12)) * (1 - .85 * ss(98, 104, xx) * ss(44, 30, yy)))
    H = ring(H, height=1900, seed=23)
    for line, hs in LANES: path(H, curve(line, 5), np.interp(np.linspace(0, 1, 5 * (len(line) - 1) + 1), np.linspace(0, 1, len(hs)), hs), 1.25, 2.3)
    spot(H, *TREE, 9.6, 672, 3.2, 1.6, 30); e = np.hypot(xx - TREE[0], yy - TREE[1]); H += 128 * ss(5.4, 1.6, e)          # the city and the mound of the tree
    spot(H, *GLADE, 3.2, 640, 2.2); spot(H, 30.5, 88.5, 7.6, 864, 3.0, 1.2, 31); spot(H, 28.4, 60, 3.2, 896, 2.0, .6, 32); spot(H, 75, 20.6, 2.2, 304, 2); spot(H, 96, 76, 4.2, 1056, 2.6, .8, 33); spot(H, 97, 60, 3.0, 860, 2.4, .6, 34); spot(H, 29, 24.6, 2.8, 2208, 2)
    H = mix(H, 480 + 60 * noise(5, 35), ss(6.6, 4.4, np.hypot(xx - ISLE[0], (yy - ISLE[1]) * 1.15)))                # the island
    spot(H, *ISLE, 3.4, 576, 1.6)
    # the white basins: each a floor with a lip; between them the hill falls away
    for (c, a, b, h) in POOLS:
        q = np.hypot((xx - c[0]) / (a + 1.9), (yy - c[1]) / (b + 1.9)); H = mix(H, h + 64, 1 - ss(.86, 1.3, q))
    brook = curve([(54.6, 32.4), (58, 30.6), (62, 32.6), (66.6, 32)], 4); path(H, brook, np.linspace(544, 256, len(brook)), .7, 1.6)
    path(H, curve([(75.4, 50.4), (73, 46), (69.4, 42.6), (66, 38)], 4), [300] * 13, .9, 1.2)
    for k, (_, _, _, h) in enumerate(POOLS, 1): flood(H, {'p': PONDS['pool%d' % k]}, {'p': h}, 64, (.2, .9))
    level(H, ((101.0, 95.0, 1.4), (101.4, 98.2, .8), (72.4, 93.4, .7)))
    flood(H, {'lake': PONDS['lake']}, LEVEL); return done(H)
MARKS = [('tree', *TREE), ('glade', *GLADE), ('isle', *ISLE), ('sawmill', 30.5, 88.5), ('spiders', 28, 60), ('start', 62, 106), ('heights', 96, 76)]
if __name__ == '__main__': show(build(), PONDS, '/tmp/rose.png', np.dstack([np.full((N, N), c) for c in (.66, .34, .22)]), MARKS)
