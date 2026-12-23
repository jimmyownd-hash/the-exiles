"""The White Reach (chapter 2, Lord Alamar's country). After the Frozen Highlands (MM6), the Land of the Giants and Tatalia's
high basin (MM7) and Winterkill with its frozen lake (Xeen): a dark warm valley in the east, a crack of blue ice up through
the wall, and on top a great bowl of snow with a frozen lake in it, out of which the tip of a drowned bell tower sticks."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ch2lib'))
from landlib import *
ICE = 1856; LAKEC = (56, 60); SPIRE = (57.5, 57); TOWER = (28.4, 47)
SPRINGS = {'spring1': [[98, 70], [101, 69], [103, 71], [102, 74], [99, 74], [97, 72]], 'spring2': [[103, 78], [105, 78], [106, 80], [104, 82], [102, 80]]}
PONDS = dict(SPRINGS); LEVEL = {'spring1': 576, 'spring2': 640}
def shore(a): return 14.6 + 1.9 * math.sin(math.radians(a * 2 + 30)) + 1.1 * math.sin(math.radians(a * 5 + 70)) + .6 * math.sin(math.radians(a * 9))
def lakeout():   # cells beyond the lake's shore, less than nothing on the ice
    a = np.degrees(np.arctan2(yy - LAKEC[1], xx - LAKEC[0])); r = np.hypot(xx - LAKEC[0], (yy - LAKEC[1]) * 1.12); return r - np.vectorize(shore)(a).astype(np.float32)
def build():
    o = lakeout(); rim = ss(2, 26, o)
    H = ICE + 90 + 1650 * rim + 520 * ridged(18, 5) * ss(6, 16, o) + 200 * noise(8, 6) * ss(4, 10, o); H = mix(H, terrace(H, 420, .55, .25, 7), .6)
    # the wall in the east, and the valley at its foot
    line = 82.5 + 3.4 * noise(17, 9)[:, :] + 5 * ss(80, 104, yy); east = ss(line - 1.4, line + 2.6, xx); val = 720 + 90 * noise(9, 10) + 900 * ss(101, 112, xx) + 800 * ss(38, 24, yy) + 700 * ss(92, 108, yy); wall = 2750 + 420 * noise(12, 15)
    H = mix(H, np.maximum(H, wall), ss(line - 9, line - 2.4, xx)); H = mix(H, val, east)
    H = ring(H, height=2300, seed=27)
    # the glacier: a tongue of ice from the north, cracked across; the cracks can be walked
    g, t = seg(curve([(66, 14), (64, 22), (60, 30), (58, 40), (56, 47)])); w = 7.2 - 1.6 * t; gl = ss(w + 1.4, w - .4, g); ice = 3100 - 1080 * t + 60 * noise(5, 28); H = mix(H, ice, gl * ss(1.01, .93, t))
    for line, hs, r in (([(50.6, 38), (55, 36.6), (59, 38), (64, 36.4), (67.6, 34)], [1990, 1990, 2010, 2060, 2120], .75), ([(59, 38), (58.6, 33.4), (61.6, 30.6), (60.6, 27.2)], [2010, 2060, 2110, 2140], .7), ([(61.6, 30.6), (65.6, 29.4), (69, 30)], [2110, 2160, 2200], .7), ([(58.6, 33.4), (54.4, 32), (52.8, 28.4)], [2060, 2110, 2160], .7)): path(H, curve(line, 4), np.interp(np.linspace(0, 1, 4 * (len(line) - 1) + 1), np.linspace(0, 1, len(hs)), hs), r, .9)
    spot(H, 60.6, 26, 1.8, 2140, 1.1)
    # the crag of the black tower, and the avenue that climbs to it
    q = np.hypot(xx - TOWER[0], yy - TOWER[1]) + 1.2 * noise(7, 40); H = mix(H, np.maximum(H, 3136), ss(9.0, 5.0, q)); spot(H, *TOWER, 4.2, 3136, 1.4)
    path(H, [(42.6, 57), (39.6, 55.4), (37, 56.4), (34.4, 57.6), (31.4, 57.4), (28.6, 55.6), (28.4, 52), (28.4, 49)], [1904, 2048, 2240, 2464, 2688, 2912, 3072, 3136], 1.35, 1.6)
    # the drowned village: a hollow filled with snow, only roofs above it
    spot(H, 37.5, 87, 7.4, 1984, 3.0, 1.4, 42); path(H, curve([(48.6, 74.6), (45, 78), (41, 82)], 4), np.linspace(1888, 1984, 9), 1.3, 2.0)
    # the astrologer's peak, a hill one may climb by a long spiral
    c = (78.6, 92); q = np.hypot(xx - c[0], yy - c[1]) + .9 * noise(8, 43); H = mix(H, np.maximum(H, 1984 + 1500 * ss(11, 1.8, q)), ss(12, 8, q)); spot(H, *c, 2.2, 3456, 1.2)
    sp = [(c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a))) for a, r in ((205, 12.4), (225, 10.4), (260, 8.8), (300, 7.8), (340, 6.8), (20, 6.0), (60, 5.2), (105, 4.4), (150, 3.6), (200, 2.6), (250, 1.6))]
    path(H, [(64, 75), (66.2, 81)] + sp, list(np.linspace(1888, 3456, len(sp) + 2)), 1.05, 1.0)
    # the ship: she ran in when there was still a way to the sea
    spot(H, 71.6, 66.5, 2.8, ICE + 32, 2)
    # from the valley, up through the blue crack
    path(H, [(114, 58), (106, 58), (101, 60.6), (96, 58), (91.6, 59.4)], [760, 736, 720, 736, 800], 1.8, 3.2)
    path(H, curve([(91.6, 59.4), (87.8, 57.2), (85.4, 60), (81.6, 58.6), (79.6, 61.8), (75.6, 60.6), (72.4, 61.6)], 4), np.interp(np.linspace(0, 1, 25), np.linspace(0, 1, 7), [800, 992, 1184, 1376, 1568, 1760, 1872]), .95, 1.0)
    path(H, curve([(101, 60.6), (101.4, 66), (96.4, 69), (95, 75), (98.6, 78.6), (100, 84), (97, 90), (92, 93)], 4), np.linspace(720, 832, 29), 1.2, 2.4); path(H, curve([(96, 58), (95, 51), (98.4, 45), (95, 39), (92, 34)], 4), np.linspace(736, 928, 17), 1.2, 2.2)
    spot(H, 92, 33, 2.8, 928, 2); spot(H, 92, 93.4, 2.8, 832, 2)
    H = mix(H, ICE, ss(.4, -.6, o)); ph = 96 * ss(.80, 1.0, ridged(11, 50)) * ss(-1.6, -3.4, o) * ss(3.0, 5, np.hypot(xx - SPIRE[0], yy - SPIRE[1])); H += ph          # pressure ridges on the ice
    H = mix(H, ICE, 1 - ss(2.2, 3.4, np.hypot(xx - SPIRE[0], yy - SPIRE[1])))
    ringw = [(LAKEC[0] + (shore(a) + 1.8) * math.cos(math.radians(a)), LAKEC[1] + (shore(a) + 1.8) / 1.12 * math.sin(math.radians(a))) for a in range(0, 361, 8)]; path(H, ringw, [ICE + 48] * len(ringw), 1.0, 1.4)
    level(H, ((86.8, 60.6, .7), (54.4, 31.0, .7), (78.2, 92.8, 1.1), (34.0, 68.6, .8)))
    flood(H, PONDS, LEVEL, 64, (.6, 1.6)); return done(H)
MARKS = [('spire', *SPIRE), ('tower', *TOWER), ('village', 37.5, 87), ('week', 78.6, 92), ('ship', 71.6, 66.5), ('start', 106, 58), ('glacier', 60, 28)]
if __name__ == '__main__':
    H = build(); o = lakeout(); g, t = seg(curve([(66, 14), (64, 22), (60, 30), (58, 40), (56, 47)])); p = np.dstack([np.full((N, N), c) for c in (.92, .94, .97)]); p = mix(p, np.array((.55, .72, .82)), np.maximum(ss(.3, -.3, o), ss(8, 6, g) * ss(1, .95, t))[..., None]); p = mix(p, np.array((.35, .42, .34)), (ss(1500, 1100, H))[..., None]); show(H, PONDS, '/tmp/white.png', p, MARKS)
