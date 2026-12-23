"""The Red Gorge (chapter 2, Lord Slayer's country). After Alvar's river gorge (MM8), Bracada's winding ridges (MM7) and
Kriegspire's crater (MM6): a river has sawn an S through red table land, in two steps; on the inner bend stands the ogres'
town; in the south-east a black cone smokes; the west is a warren of ridges. The ways in lie high, the river runs low."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ch2lib'))
from landlib import *
RIVER = curve([(101, 14), (95, 25), (82, 31), (69, 37), (66, 47), (74, 55), (87, 59), (90, 69), (81, 77), (66, 75), (52, 72), (42, 79), (39, 92), (45, 104), (44, 118)])
RIM, SHELF, FLOOR, WATER = 2112, 1088, 320, 224
CONE = (94, 94); CRATER = 2368
PONDS = {'river': ribbon(RIVER, 1.25)}
LEVEL = {'river': WATER}
TOWN = (56, 57)
def cone_r(): return np.hypot(xx - CONE[0], (yy - CONE[1]) * 1.05) + 1.1 * noise(9, 70)
def build():
    d, t = seg(RIVER); d = d + 1.0 * noise(10, 21)
    # table land, its top cut in low steps, with long swells
    top = RIM + 420 * noise(26, 3) + 260 * ridged(17, 5); top = mix(top, terrace(top, 320, .62, .3, 6), .75)
    wide = 6.2 + 1.8 * noise(20, 31)       # half the width of the gorge floor
    bench = wide + 4.6 + 1.6 * noise(16, 32)
    shelf = SHELF + 110 * noise(12, 33)
    H = mix(np.full((N, N), FLOOR, np.float32) + 34 * noise(6, 34), shelf, ss(wide - 1.6, wide, d)); H = mix(H, top, ss(bench - 1.2, bench + .8, d))
    # the warrens: winding ridges with lanes between them, west of the town
    w = ss(50, 43, xx) * ss(26, 32, yy) * ss(72, 64, yy + 3 * noise(9, 40)) * ss(bench.mean() - 1, bench.mean() + 2, d); r = ridged(9.5, 41); H = mix(H, 1500 + 760 * ss(.15, .75, r), w)
    # mesas standing on the table land
    for cx, cy, a, b, h in ((29, 86, 5.0, 4.2, 900), (27, 101, 3.6, 5.0, 700), (100, 44, 4.6, 5.4, 800), (90, 42, 2.2, 3.0, 520), (47, 27, 2.6, 2.2, 480), (84, 21, 3.2, 2.0, 520)):
        q = np.hypot((xx - cx) / a, (yy - cy) / b) + .16 * noise(5, int(cx)); H = np.maximum(H, mix(H, RIM + h, 1 - ss(.92, 1.22, q)))
    # the cone: a broad black foot, a gully on the north-west side where the crater once ran out
    c = cone_r(); foot = 1500; cone = foot + 1900 * (1 - ss(3.4, 17.5, c)) ** 1.15 + 160 * ridged(6, 72) * ss(5, 9, c) * ss(19, 12, c); H = mix(H, cone, ss(20, 15.5, c)); H = mix(H, CRATER, ss(5.2, 4.1, c))
    ang = np.arctan2(yy - CONE[1], xx - CONE[0]); gully = np.exp(-((((ang + 2.35 + np.pi) % (2 * np.pi)) - np.pi) / .16) ** 2) * ss(3.6, 5, c) * ss(20, 15, c); H -= gully * 420
    # the town's shelf, the ring and the landing below it
    spot(H, *TOWN, 9.2, SHELF, 2.0, .8, 50)
    H = ring(H, height=2100, seed=61)
    # ---- ways
    path(H, [(58, 14), (58, 21), (55, 27), (52.5, 34), (50, 41), (47.8, 47), (48.6, 52)], [2112, 2112, 2080, 1984, 1760, 1376, 1088], 1.6, 2.4)             # from the north down to the town
    path(H, [(63.6, 61), (66.8, 63.6), (68.4, 67.2), (66.6, 70.4), (63.0, 71.2)], [1088, 896, 640, 448, 336], 1.1, 1.3)                                       # from the town down to the river
    path(H, [(52.5, 34), (60, 34), (66, 32.4), (74, 27), (80, 24.5), (88, 24), (98, 32), (103, 38), (104, 50), (100, 58), (99, 66), (97, 74), (92, 80)], [1984, 2080, 2112, 2112, 2112, 2112, 2112, 2112, 2048, 1888, 1728, 1600, 1504], 1.3, 2.2)   # round the east on the rim
    path(H, [(92, 80), (87.6, 84), (86.4, 88), (88.4, 90.8), (90.4, 91.4)], [1504, 1760, 2048, 2304, 2432], 1.1, 1.5)                                          # up the gully into the crater
    path(H, [(48, 58), (44, 60), (40, 58), (36, 60), (31, 66), (27, 73), (27, 80)], [1088, 1280, 1504, 1504, 1568, 1824, 2016], 1.2, 1.8); path(H, [(27, 80), (25.6, 84), (27.4, 88), (30.6, 87.4), (29.6, 85)], [2016, 2336, 2656, 2880, 3008], 1.0, 1.2)
    path(H, [(27, 73), (33, 78), (35, 88), (33, 97), (34, 104), (38, 108)], [1824, 1920, 1984, 1920, 1600, 1344], 1.2, 2.0); path(H, [(38, 108), (39.8, 104.4), (39.2, 99.6), (36.4, 95), (36, 91)], [1344, 1056, 704, 384, 336], 1.0, 1.4)     # south-west, and down into the lower gorge
    path(H, [(92, 80), (84, 86), (74, 88), (64, 86), (56, 90), (51, 98), (54, 106)], [1504, 1600, 1760, 1888, 1920, 1856, 1792], 1.2, 2.2)                      # along the south rim
    path(H, [(74, 27), (76, 31.6), (80, 34.6), (77.6, 37.2), (73.4, 38.4)], [2112, 1600, 1024, 640, 336], 1.0, 1.3)                                            # the north stair down to the river
    for x, y, rad, h in ((56, 100, 3.4, 1824), (101, 57, 2.6, 1920), (66, 86.6, 3.0, 1888), (36, 40, 3.2, 1504), (31, 52, 3.0, 1504), (41, 35, 2.2, 1536), (89, 23.6, 2.6, 2112), (76, 66.4, 2.4, 1088), (47.6, 88, 2.4, 1088), (80, 45.4, 2.6, 1088)): spot(H, x, y, rad, h, 2.0, .5, int(x))
    path(H, [(76, 66.4), (79.4, 68.6), (82, 71)], [1088, 700, 336], 1.0, 1.2); path(H, [(80, 45.4), (77, 47.6), (76, 51)], [1088, 700, 336], 1.0, 1.2); path(H, [(47.6, 88), (45.4, 85), (43.4, 83)], [1088, 700, 336], 1.0, 1.2); path(H, [(40, 58), (38, 50), (36, 40)], [1504, 1504, 1504], 1.0, 1.4); path(H, [(36, 60), (31, 52), (34, 46), (41, 35), (45, 30), (52, 29)], [1504, 1504, 1504, 1536, 1800, 2064], 1.0, 1.4)
    level(H, ((82.0, 70.0, .9), (81.4, 95.6, .8), (73.0, 23.4, .8), (59.4, 99.2, .7)))
    flood(H, PONDS, LEVEL); return done(H)
MARKS = [('town', *TOWN), ('cone', *CONE), ('start', 58, 21), ('pyramid', 29, 86), ('warrens', 36, 48)]
if __name__ == '__main__': H = build(); show(H, PONDS, '/tmp/red.png', np.dstack([np.full((N, N), c) for c in (.78, .42, .26)]) * (1 - .6 * ss(19, 14, cone_r()))[..., None], MARKS)
