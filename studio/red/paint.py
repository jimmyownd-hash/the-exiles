band = hh + 120 * n(14, 5) + 70 * f; d_, _t = land.seg(land.RIVER); dist = up(d_, cv2.INTER_LINEAR); c_ = up(land.cone_r(), cv2.INTER_LINEAR)
black = 1 - ss(15.5, 19, c_ + 1.2 * f + 1.6 * n(6, 8)); hot = (1 - ss(5.0, 6.4, c_ + .6 * f)) + .8 * ss(.45, .8, n(3, 77) + .3 * f) * (1 - ss(9, 14, c_))
W = {'red': np.ones((S, S), np.float32),
     'pale': ss(.12, .5, n(8, 21) + .3 * f) * .85 * ss(1500, 1900, hh),
     'green': ss(-10, 24, 70 - shore + 40 * f + 34 * n(5, 31)) * (hh < 700) * 1.0,
     'soil': np.maximum(tr, verge * .85), 'black': black, 'slag': np.clip(hot, 0, 1), 'road': road * (1 - .5 * black)}
LAYERS = [L('red', 'dirt_cracked', (1.62, 1.02, .78), 900, hc=.45, ns=1.6, cav=.6, mb=.2, mt=(1.1, .92, .84), cl=(1.75, .96, .66)), L('pale', 'sand_ripples', (1.2, .86, .62), 700, ns=1.2, cav=.3, cl=(1.75, .96, .66)),
          L('green', 'grass_patchy', (.72, .84, .46), 520, ns=1.0, cl=(1.2, .9, .74)), L('soil', 'dirt_cracked', (1.35, 1.02, .8), 760, ns=1.8, cav=.7, cl=(1.75, .96, .66)), L('black', 'gravel_volcanic', (.42, .40, .42), 640, ns=1.7, cav=.7, cl=(.36, .36, .42)),
          L('slag', 'hh_ember_crust', (1.0, .9, .85), 700, ns=1.6, cav=.6, cl=(.36, .36, .42)), dict(L('road', 'road_pebbles', (1.1, .88, .74), 600, hc=.6, ns=1.8, cav=.9), fringe=.4), L('cliff', 'rock_layered', (1.75, .96, .66), 1100, hc=.5, ns=1.8, cav=.7, mb=.2)]
SLOPE = (.24, .46); SHORE = 'green'; MAPC = [(176, 104, 70), (206, 150, 104), (110, 120, 66), (150, 98, 70), (62, 58, 60), (210, 84, 40), (190, 150, 120)]; CLIFFC = (138, 78, 56)
def EXTRA(rgb): rgb[c_ < 2.9] = (250, 110, 30)
