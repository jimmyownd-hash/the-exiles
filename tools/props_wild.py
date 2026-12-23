# The wilds' own things (exec'd by props.py): the five lairs and the three workings. A looker stands at -y. COL: boxes the
# party bumps into (outdoors the binding says collision: mesh).
def hide(): n = noise(256, 256, 34, 26, 71); m = noise(256, 256, 5, 9, 72); return np.array((150, 112, 72), np.float32) * (.45 + .55 * n + .35 * m)[..., None] + np.array((40, 24, 10), np.float32) * (n < .42)[..., None]
T.update({'hide': hide, 'bark': lambda: lin(256, 256, (92, 68, 46), 73, 5, 70, .9), 'cut': lambda: stone(128, 128, 74, (206, 164, 106)), 'sulf': lambda: np.array((226, 200, 62), np.float32) * (.55 + .7 * noise(256, 256, 9, 9, 75))[..., None],
          'ember': lambda: np.array((255, 120, 30), np.float32) * (.35 + .9 * noise(128, 128, 8, 8, 76))[..., None], 'rust': lambda: stone(256, 256, 77, (122, 74, 48)), 'tar': lambda: planks(256, 256, 78, (66, 52, 42), 4), 'sail': lambda: cloth((198, 186, 158), 79), 'snake': lambda: stone(256, 256, 80, (92, 116, 78)),
          'ore': lambda: stone(256, 256, 81, (120, 76, 60)), 'green': lambda: cloth((46, 120, 60), 82), 'reed': lambda: lin(256, 256, (150, 146, 84), 83, 3, 60, .8), 'skin': lambda: stone(256, 256, 85, (172, 160, 122)), 'fish': lambda: stone(64, 64, 84, (150, 164, 172)), 'pitch': lambda: np.full((32, 32, 3), (10, 8, 8), np.float32)})
EMIT['ember'] = (1.0, .42, .1); COL = {}
def skull(x, y, z, s=1.0, k=1):
    lump('bone', x, y, z, 11 * s, 12 * s, 16 * s, 300 + k, 8, 40); B('bone', x - 6 * s, x + 6 * s, y - 12 * s, y - 2 * s, z - 6 * s, z + 3 * s, 40)
    for q in (-1, 1): B('black', x + q * 5 * s - 2.6 * s, x + q * 5 * s + 2.6 * s, y - 13.4 * s, y - 9 * s, z + 5 * s, z + 10 * s, 40)
def horn(x, y, z, q, s=1.0):
    p = [V(x + q * s * u, y, z + s * v) for u, v in ((8, 10), (22, 13), (32, 22), (35, 36))]
    for i in range(3): beamx('bone', p[i], p[i + 1], (4.4 - 1.3 * i) * s, 40)
def pole(a, b, r=5, m='bark'): beamx(m, a, b, r, 90)
@prop()
def palis():
    g = random.Random(1)
    for i in range(7):
        x = -108 + 36 * i; h = 168 + g.uniform(-22, 24); t = g.uniform(-6, 6); drum('m', 'bark', x, 0, -110, [(0, 17), (h + 80, 15), (h + 118, 2)], n=7, tile=110)
    for z in (60, 128): beamx('wood', (-124, -17, z), (124, -17, z + 6), 5)
    COL['palis'] = [(-124, 124, -18, 18, -110, 175)]
@prop()
def hidetent():
    n = 9; R, H = 138, 236
    for i in range(n):
        a, b = 2 * math.pi * i / n - math.pi / 2 + .35, 2 * math.pi * (i + 1) / n - math.pi / 2 + .35; p = lambda t, r, z: V(r * math.cos(t), r * math.sin(t), z)
        if i != n - 1:
            for z0, z1 in ((0, .45), (.45, .92)): face('m', 'hide', [p(a, R * (1 - z0), H * z0 - 12), p(b, R * (1 - z0), H * z0 - 12), p(b, R * (1 - z1), H * z1), p(a, R * (1 - z1), H * z1)], p((a + b) / 2, 1, .5), None, 130)
        else: face('m', 'pitch', [p(a, R * .93, -8), p(b, R * .93, -8), p(b, R * .1, H * .9), p(a, R * .1, H * .9)], p((a + b) / 2, 1, .5), None, 60)
        pole(p(a, R + 2, -14), p(a + math.pi, 26, H + 46), 3.6)
    skull(0, -20, H - 12, 1.25); horn(0, -20, H - 12, 1, 1.2); horn(0, -20, H - 12, -1, 1.2)
    for x in (-96, 92): beamx('red', (x, -104, 60), (x + 3, -108, 14), 2.4)
    COL['hidetent'] = [(-84, 84, -78, 84, -20, 150)]
@prop()
def totem():
    drum('m', 'bark', 0, 0, -30, [(0, 15), (300, 11), (330, 3)], n=8, tile=120)
    for k, z in enumerate((92, 156, 222)): skull(0, -13, z, 1.5 - .2 * k, k); 
    for q in (-1, 1): horn(0, -8, 230, q, 1.7); beamx('red', (q * 10, -10, 210), (q * 26, -14, 120), 3); beamx('red', (q * 12, -8, 150), (q * 20, -10, 84), 2.4)
    beamx('wood', (-62, 0, 262), (62, 0, 268), 5)
    for q in (-54, -30, 32, 56): beamx('bone', (q, -2, 260), (q + 2, -2, 222 + abs(q) % 9), 2.2)
    lump('grey_stone', 0, 0, -8, 40, 36, 24, 311, 8); COL['totem'] = [(-20, 20, -20, 20, -30, 300)]
@prop()
def spit():
    for x in (-52, 52): pole((x, 0, -10), (x, 0, 74), 4.4); pole((x, 0, 72), (x - 9, 0, 90), 3); pole((x, 0, 72), (x + 9, 0, 90), 3)
    pole((-70, 0, 78), (70, 0, 78), 2.6, 'iron'); drum('m', 'leather', 0, 0, 58, [(0, 10), (10, 19), (26, 18), (38, 7)], n=8); beamx('bone', (18, 0, 78), (38, 0, 80), 3.4)
@prop()
def bcage():
    for z in (6, 118): B('wood', -58, 58, -44, 44, z, z + 8)
    for x in range(-54, 60, 18):
        for y in (-41, 41): beamx('bark', (x, y, 10), (x, y, 120), 3)
    for y in range(-24, 40, 16):
        for x in (-55, 55): beamx('bark', (x, y, 10), (x, y, 120), 3)
    lump('bone', 8, 6, 12, 26, 18, 8, 340, 9, 40); skull(-16, -8, 20, 1.0, 9); beamx('bone', (0, 10, 18), (34, 20, 20), 2.6); COL['bcage'] = [(-58, 58, -44, 44, 0, 126)]
@prop()
def warflag():
    pole((0, 0, -30), (0, 0, 286), 5); beamx('wood', (-44, -3, 262), (44, -3, 262), 3.6)
    for i in range(5): x = -40 + 20 * i - 0; h = (92, 124, 104, 132, 86)[i]; B('red', x - 9.5, x + 9.5, -7, -5, 262 - h, 262, 80)
    skull(0, -10, 200, 1.5, 12); skull(0, -2, 284, .9, 13); COL['warflag'] = [(-7, 7, -7, 7, -30, 280)]
@prop()
def snest():
    g = random.Random(5); R = 128
    for i in range(110):
        a = g.uniform(0, 6.28); r = R + g.uniform(-26, 22); z = g.uniform(-6, 44) * (1 - abs(r - R) / 46); d = g.uniform(-.35, .35); L = g.uniform(34, 62)
        t = V(-math.sin(a + d), math.cos(a + d), g.uniform(-.22, .22)); c = V(r * math.cos(a), r * math.sin(a), z); beamx(('bark', 'dark', 'wood')[i % 3], c - t * L, c + t * L, g.uniform(2.4, 5))
    lump('straw', 0, 0, -10, 112, 108, 18, 351, 12, 90)
    for i, (x, y, s) in enumerate(((-30, 6, 1), (18, -26, 1.1), (34, 30, .9), (-6, 48, 1), (-58, -34, .8), (66, -14, .8))): lump('egg', x, y, 2, 19 * s, 17 * s, 36 * s, 352 + i, 9, 50)
    lump('egg', 74, 52, 2, 18, 16, 14, 360, 8, 50); lump('pitch', 74, 52, 8, 12, 10, 8, 361, 7)
@prop()
def shed():   # a cast skin, longer than a cart
    p = [V(-190 + 38 * k, 46 * math.sin(k * .9), 5 + 6 * math.sin(k * 1.7) ** 2) for k in range(11)]
    for k in range(10): beamx('skin', p[k], p[k + 1], 4 + 9 * math.sin(math.pi * (k + .8) / 11.5), 60)
@prop()
def serpidol():
    B('grey_stone', -64, 64, -64, 64, -30, 26, 110); B('grey_stone', -50, 50, -50, 50, 26, 44, 110); p = []
    for k in range(26): a = k * .62 - 1.6; r = 40 - k * .9; p.append(V(r * math.cos(a), r * math.sin(a), 54 + k * 4.4))
    p += [V(6, 6, 186), V(2, -4, 214), V(0, -22, 232), V(0, -44, 230)]
    for k, (a, b) in enumerate(zip(p, p[1:])): beamx('snake', a, b, 17 - k * .22 if k < 26 else 13, 70)
    for q in (-1, 1): hexa('m', 'snake', [(q * 8, -8, 178), (q * 40, -2, 190), (q * 40, 6, 190), (q * 8, 6, 178), (q * 8, -14, 226), (q * 36, -8, 222), (q * 36, 0, 222), (q * 8, -2, 226)] if q > 0 else [(-40, -2, 190), (-8, -8, 178), (-8, 6, 178), (-40, 6, 190), (-36, -8, 222), (-8, -14, 226), (-8, -2, 226), (-36, 0, 222)], 70); lump('ember', q * 8, -42, 236, 4, 4, 5, 370 + q, 6, 20)
    beamx('red', (0, -52, 226), (0, -70, 220), 1.8); drum('m', 'brass', 0, -78, 26, [(0, 12), (6, 22), (14, 26)], n=10); lump('bone', 0, -78, 36, 14, 14, 9, 374, 7, 30)
    COL['serpidol'] = [(-64, 64, -64, 64, -30, 44), (-42, 42, -42, 42, 44, 200)]
@prop()
def leanto():
    for x in (-128, 0, 128): pole((x, -76, -20), (x, -76, 150), 5); pole((x, -84, 150), (x, 96, 12), 4)
    beamx('bark', (-142, -76, 150), (142, -76, 150), 5)
    hexa('m', 'hide', [(-138, -92, 146), (138, -92, 146), (138, 108, 2), (-138, 108, 2), (-138, -90, 152), (138, -90, 152), (138, 110, 8), (-138, 110, 8)], 120)
    for x, m in ((-74, 'red'), (12, 'blue')): B('leather', x - 26, x + 26, -52, 62, 0, 7); B(m, x - 24, x + 24, -20, 60, 7, 11); lump('linen', x, -38, 7, 18, 11, 9, 380, 8)
    B('dark', 66, 112, -10, 26, 0, 26); mug(82, 4, 26); candle(100, 12, 26, 9); COL['leanto'] = [(-138, 138, 60, 108, -10, 50), (-134, -122, -82, -70, -20, 150), (122, 134, -82, -70, -20, 150)]
@prop()
def loot():
    for x, y, z, s, m in ((-46, 14, 0, 30, 'wood'), (14, 22, 0, 32, 'grey'), (-18, 16, 60, 26, 'dark')):
        B(m, x - s, x + s, y - s, y + s, z, z + 2 * s - 2); 
        for q in (-1, 1): B('dark', x - s - 1, x + s + 1, y + q * (s - 4) - 3, y + q * (s - 4) + 3, z + 2 * s - 3, z + 2 * s + 1)
    lump('linen', 70, 4, -2, 26, 22, 44, 390, 9); lump('hide', 58, -34, -2, 22, 18, 34, 391, 9); lump('coins', -6, -40, -2, 24, 16, 9, 392, 9, 40); drum('m', 'silver', 22, -40, 0, [(0, 6), (3, 2), (10, 2), (14, 8), (22, 9)], n=8); beamx('blue', (-70, -20, 4), (-34, -44, 5), 8)
    COL['loot'] = [(-78, 48, -14, 56, 0, 100), (44, 98, -50, 28, 0, 40)]
@prop()
def lookpost():
    for x in (-60, 60):
        for y in (-60, 60): pole((x * 1.16, y * 1.16, -40), (x, y, 300), 7)
    for q in (-1, 1): beamx('wood', (q * 66, -66, 30), (q * 62, 62, 170), 4); beamx('wood', (-66, q * 66, 30), (62, q * 62, 170), 4)
    B('wood', -78, 78, -78, 78, 196, 204); 
    for y in (-74, 74): beamx('wood', (-74, y, 250), (74, y, 250), 4)
    for x in (-74, 74): beamx('wood', (x, -74, 250), (x, 74, 250), 4)
    hexa('m', 'green', [(-88, -88, 300), (88, -88, 300), (88, 88, 300), (-88, 88, 300), (-10, -10, 356), (10, -10, 356), (10, 10, 356), (-10, 10, 356)], 100)
    for x in (-16, 16): beamx('wood', (x, -98, -20), (x, -80, 204), 3.4)
    for k in range(9): beamx('bark', (-16, -97 + 1.9 * k, 6 + 22 * k), (16, -97 + 1.9 * k, 6 + 22 * k), 2.6)
    COL['lookpost'] = [(x * 64 - 10, x * 64 + 10, y * 64 - 10, y * 64 + 10, -40, 200) for x in (-1, 1) for y in (-1, 1)] + [(-20, 20, -102, -78, -20, 190)]
@prop()
def hullribs():   # half a ship, the sand has the rest
    beamx('tar', (-300, 0, 4), (300, 0, 22), 13, 120); g = random.Random(9); COL['hullribs'] = [(-300, 300, -14, 14, -20, 34)]
    for i in range(11):
        x = -270 + 54 * i; w = 150 * math.sin(math.pi * (i + 1.6) / 13.5) ** .6; h = 190 * (1 if i % 4 else .62) * (.8 + .03 * i)
        for q in (-1, 1):
            if (i, q) in ((3, 1), (6, -1), (7, -1)): h2 = h * .4
            else: h2 = h
            p = [V(x, q * w * (1 - (1 - t) ** 2.2), 8 + h2 * t ** 1.9) for t in (0, .25, .5, .75, 1)]
            for a, b in zip(p, p[1:]): beamx('tar', a, b, 8, 100)
            COL['hullribs'].append((x - 9, x + 9, *sorted((q * w * .8, q * w * 1.05)), -10, max(60, 8 + h2)))
    for q, x0, x1, z in ((1, -270, 60, 40), (1, -216, -20, 66), (-1, -150, 270, 36), (-1, 60, 270, 64), (-1, 108, 270, 92)):
        k0, k1 = (x0 + 270) / 54, (x1 + 270) / 54; f = lambda k: q * (150 * math.sin(math.pi * (k + 1.6) / 13.5) ** .6) * (.72 + z / 420)
        for k in range(int(k0), int(k1)): beamx('grey', (-270 + 54 * k, f(k) + q * 6, z), (-216 + 54 * k, f(k + 1) + q * 6, z), 8, 110)
    beamx('tar', (70, 20, 10), (128, 74, 330), 11, 120); beamx('tar', (20, 60, 262), (206, 70, 236), 6)
    hexa('m', 'sail', [(38, 62, 150), (150, 68, 176), (150, 71, 176), (38, 65, 150), (28, 60, 258), (196, 68, 238), (196, 71, 238), (28, 63, 258)], 130); beamx('sail', (180, 70, 238), (190, 74, 120), 5)
@prop()
def reedhut():
    for i in range(6): a = i * math.pi / 3; pole((96 * math.cos(a), 96 * math.sin(a), -40), (92 * math.cos(a), 92 * math.sin(a), 74), 6)
    drum('m', 'wood', 0, 0, 62, [(0, 118), (9, 118)], n=12, cap='wood')
    drum('m', 'reed', 0, 0, 71, [(0, 92), (84, 96)], n=12, tile=110); drum('m', 'straw', 0, 0, 146, [(0, 136), (44, 88), (92, 34), (124, 4)], n=12, tile=110)
    face('m', 'pitch', [(-26, -93, 72), (26, -93, 72), (24, -96.5, 142), (-24, -96.5, 142)], (0, -1, 0), None, 60)
    for x in (-22, 22): beamx('bark', (x, -164, -10), (x, -112, 70), 3.6)
    for k in range(5): beamx('bark', (-22, -160 + 10 * k, 2 + 15 * k), (22, -160 + 10 * k, 2 + 15 * k), 2.6)
    for a in (2.2, 4.0): skull(94 * math.cos(a), 94 * math.sin(a) - 4, 104, .8, 20)
    COL['reedhut'] = [(-96, 96, -96, 96, -20, 230)]
@prop()
def fishrack():
    for x in (-74, 74): pole((x, -26, -14), (x, 6, 122), 4); pole((x, 30, -14), (x, -4, 122), 4)
    for z in (74, 114): beamx('bark', (-90, 0, z), (90, 0, z), 3)
    for i in range(9): x = -62 + 15.5 * i; z = 114 if i % 2 else 74; lump('fish', x, 0, z - 32, 5, 3, 24, 400 + i, 6, 20); beamx('fish', (x - 6, 0, z - 36), (x + 6, 0, z - 34), 2)
    COL['fishrack'] = [(-82, 82, -14, 14, -10, 118)]
@prop()
def bookpost():   # Orlo's study: a barrel, a book, candles, a perch
    drum('m', 'wood', 0, 0, -4, [(0, 26), (30, 31), (62, 26)], n=11, cap='wood')
    for z in (10, 46): drum('m', 'iron', 0, 0, z, [(0, 30.5), (5, 30.8)], n=11)
    hexa('m', 'leather', [(-28, -20, 60), (28, -20, 60), (28, 18, 66), (-28, 18, 66), (-28, -20, 64), (28, -20, 64), (28, 18, 70), (-28, 18, 70)], 60)
    for q in (-1, 1): hexa('m', 'paper', [(min(0, q * 25), -18, 64), (max(0, q * 25), -18, 64), (max(0, q * 25), 16, 70), (min(0, q * 25), 16, 70), (min(0, q * 25), -18, 68), (max(0, q * 25), -18, 68), (max(0, q * 25), 16, 74), (min(0, q * 25), 16, 74)], 60)
    candle(-22, 22, 58, 20); candle(24, 24, 58, 12); skull(46, -10, 0, 1.0, 30); candle(46, -8, 16, 8); COL['bookpost'] = [(-30, 30, -30, 30, 0, 70)]
@prop()
def perch():
    pole((0, 0, -20), (0, 0, 118), 4, 'wood'); beamx('wood', (-30, 0, 116), (30, 0, 116), 3)
    lump('green', 8, 0, 84, 8, 7, 24, 410, 8, 30); lump('red', 8, 0, 70, 6, 6, 14, 411, 7, 30); beamx('brass', (8, -6, 74), (8, -11, 70), 1.8)   # upside down, and has been since Tuesday
    beamx('blue', (3, 3, 104), (-2, 4, 84), 3); beamx('blue', (13, 3, 104), (18, 4, 84), 3); beamx('brass', (5, 0, 108), (5, 0, 117), 1); beamx('brass', (11, 0, 108), (11, 0, 117), 1)
    for i in range(4): beamx('green', (-20 + 14 * i, -16 + 9 * (i % 2), 0), (-10 + 14 * i, -10, 1), 1.2)
    COL['perch'] = [(-5, 5, -5, 5, 0, 116)]
@prop()
def oldgun():
    beamx('rust', (0, 60, 4), (0, -54, 44), 15, 60); beamx('rust', (0, -44, 40), (0, -60, 46), 18, 60); beamx('pitch', (0, -60.5, 46), (0, -62, 46.6), 9, 60); lump('grey_stone', -30, 34, -8, 34, 28, 26, 420, 8); lump('grey_stone', 32, 30, -8, 26, 26, 20, 421, 8)
    for x, y, z in ((44, -30, 0), (58, -22, 0), (50, -26, 14)): lump('rust', x, y, z, 8, 8, 15, 422, 8, 20)
    COL['oldgun'] = [(-34, 34, -56, 60, 0, 50)]
@prop()
def upboat():
    for k in range(8):
        for q in (-1, 1):
            f = lambda i: 46 * math.sin(math.pi * (i + .35) / 8.7); x0, x1 = -120 + 30 * k, -90 + 30 * k; a, b = f(k), f(k + 1)
            for (u0, z0), (u1, z1) in (((1, 0), (.82, 24)), ((.82, 24), (.42, 42)), ((.42, 42), (0, 50))): face('m', 'red' if z0 == 24 else 'grey', [(x0, q * a * u0, z0), (x1, q * b * u0, z0), (x1, q * b * u1, z1), (x0, q * a * u1, z1)], (0, q, .7), None, 90)
    beamx('dark', (-124, 0, 48), (124, 0, 48), 5); beamx('wood', (-70, -64, 4), (96, -84, 6), 3); B('wood', 88, 124, -92, -78, 3, 6); COL['upboat'] = [(-118, 118, -44, 44, -4, 50)]
@prop()
def pithead():   # winding gear on four legs over a black hole
    drum('m', 'grey_stone', 0, 0, -20, [(0, 98), (26, 92), (34, 78)], n=12, tile=90); drum('m', 'pitch', 0, 0, 10, [(0, 77), (4.5, 77)], n=12, cap='pitch')
    for x in (-84, 84):
        for y in (-70, 70): pole((x, y, -30), (x * .24, y * .42, 262), 8, 'wood')
        beamx('wood', (x * .8, -58, 60), (x * .8, 58, 60), 5)
    B('dark', -30, 30, -40, 40, 258, 270)
    for a in range(12): u, v = a * math.pi / 6, (a + 1) * math.pi / 6; beamx('iron', (0, 34 * math.cos(u), 236 + 34 * math.sin(u)), (0, 34 * math.cos(v), 236 + 34 * math.sin(v)), 3.4)
    for a in range(3): u = a * math.pi / 3; beamx('wood', (0, 32 * math.cos(u), 236 + 32 * math.sin(u)), (0, -32 * math.cos(u), 236 - 32 * math.sin(u)), 2.2)
    beamx('linen', (0, 34, 236), (0, 0, 74), 1.8); drum('m', 'wood', 0, 0, 40, [(0, 15), (32, 19)], n=9); beamx('linen', (0, -34, 236), (118, -60, 34), 1.6)
    drum('m', 'wood', 118, -60, 0, [(0, 12), (40, 12)], n=8, cap='wood'); lump('ore', -118, -40, -4, 34, 28, 30, 430, 9); COL['pithead'] = [(-94, 94, -88, 88, -20, 150)]
@prop()
def orecart():
    for y in (-26, 26): beamx('iron', (-210, y, 3), (210, y, 3), 3)
    for x in range(-200, 210, 44): B('dark', x - 7, x + 7, -42, 42, -3, 2)
    hexa('m', 'wood', [(-46, -28, 24), (46, -28, 24), (46, 28, 24), (-46, 28, 24), (-60, -38, 74), (60, -38, 74), (60, 38, 74), (-60, 38, 74)], 90); B('iron', -62, 62, -40, 40, 68, 76, 60); lump('ore', 0, 0, 70, 52, 32, 30, 440, 10, 60)
    for x in (-28, 28):
        for y in (-30, 30): p = [V(x + 13 * math.cos(t), y, 16 + 13 * math.sin(t)) for t in [k * math.pi / 4 for k in range(9)]]; [beamx('iron', a, b, 3) for a, b in zip(p, p[1:])]; beamx('iron', (x - 11, y, 16), (x + 11, y, 16), 2)
    COL['orecart'] = [(-60, 60, -40, 40, 0, 96)]
@prop()
def oreheap(): lump('ore', 0, 0, -10, 70, 56, 52, 450, 11, 70); lump('ore', 54, -30, -8, 36, 30, 28, 451, 9, 70); lump('coins', -20, -34, 6, 10, 8, 8, 452, 7); lump('ore', -58, 24, -8, 32, 30, 26, 453, 9, 70); beamx('wood', (30, 20, 20), (62, 54, 112), 2.4); beamx('iron', (22, 6, 22), (40, 32, 20), 3); COL['oreheap'] = [(-52, 52, -40, 40, 0, 44)]
@prop()
def sawbuck():
    for x in (-54, 54): pole((x, -40, -8), (x, 30, 86), 5, 'wood'); pole((x, 40, -8), (x, -30, 86), 5, 'wood')
    beamx('wood', (-54, 0, 34), (54, 0, 34), 4); drum_x = lambda x0, x1, y, z, r, m: [face('m', m, [(x0, y + r * math.cos(a), z + r * math.sin(a)), (x1, y + r * math.cos(a), z + r * math.sin(a)), (x1, y + r * math.cos(b), z + r * math.sin(b)), (x0, y + r * math.cos(b), z + r * math.sin(b))], (0, math.cos(a), math.sin(a)), None, 100) for a, b in [(k * math.pi / 5, (k + 1) * math.pi / 5) for k in range(10)]] + [face('m', 'cut', [(x, y + r * math.cos(k * math.pi / 5), z + r * math.sin(k * math.pi / 5)) for k in range(10)], (q, 0, 0), None, 50) for x, q in ((x0, -1), (x1, 1))]
    drum_x(-116, 110, 0, 84, 21, 'bark'); hexa('m', 'silver', [(16, -92, 82), (18, -92, 82), (18, 92, 82), (16, 92, 82), (16, -92, 100), (18, -92, 100), (18, 92, 112), (16, 92, 112)], 60)
    for y in (-94, 94): beamx('wood', (17, y, 78), (17, y, 124), 3.4)
    lump('cut', 17, 0, -6, 58, 40, 16, 460, 10, 60); globals()['drum_x'] = drum_x; COL['sawbuck'] = [(-116, 110, -34, 34, 0, 106)]
@prop()
def logstack():
    for r, (n, z) in enumerate(((4, 22), (3, 58), (2, 94))):
        for i in range(n): drum_x(-128 + 7 * ((i + r) % 3), 122 - 9 * ((i * 2 + r) % 3), (i - (n - 1) / 2) * 43, z, 21, 'bark')
    for x in (-84, 84):
        for q in (-1, 1): pole((x, q * 92, -16), (x, q * 88, 78), 5)
    COL['logstack'] = [(-128, 122, -88, 88, 0, 114)]
@prop()
def plankpile():
    for k in range(5):
        for i in range(4): B(('cut', 'wood')[(k + i) % 2], -100 + 5 * ((k * 3 + i) % 4), 96 + 4 * ((k + i) % 3), -44 + 23 * i, -23 + 23 * i, k * 13, k * 13 + 7, 90)
        for x in (-70, 0, 70): B('dark', x - 4, x + 4, -46, 46, k * 13 + 7, k * 13 + 13)
    lump('cut', 126, 6, -6, 36, 30, 34, 470, 9, 60); beamx('wood', (118, -10, 10), (140, -30, 100), 2.2); COL['plankpile'] = [(-100, 104, -46, 48, 0, 68)]
@prop()
def ventcone():
    drum('m', 'sulf', 0, 0, -20, [(0, 104), (30, 86), (62, 52), (96, 27), (112, 24)], n=11, tile=80); drum('m', 'ember', 0, 0, 84, [(0, 23), (9, 23)], n=11, cap='ember'); lump('sulf', 96, -34, -8, 46, 38, 30, 480, 9); lump('sulf', -92, 30, -8, 40, 42, 38, 481, 9)
    for a in (0.4, 2.5, 4.4): beamx('ember', (26 * math.cos(a), 26 * math.sin(a), 88), (70 * math.cos(a + .25), 70 * math.sin(a + .25), 22), 3.6)
    COL['ventcone'] = [(-60, 60, -60, 60, -10, 90)]
@prop()
def crust(): lump('sulf', 0, 0, -8, 46, 38, 26, 490, 10, 60); lump('sulf', 40, -26, -6, 24, 20, 18, 491, 8, 60); lump('sulf', -34, 24, -6, 22, 24, 15, 492, 8, 60)
# ---- what people put round the place they sleep in (0.9.1): each 240 wide, a wall of it is a row of them
@prop()
def wattle():   # stakes with willow woven between
    g = random.Random(21)
    for i in range(7): pole((-114 + 38 * i, 0, -90), (-114 + 38 * i + g.uniform(-3, 3), 0, 92 + g.uniform(-8, 10)), 4.6)
    for k in range(9):
        for i in range(6):
            q = 6 if (i + k) % 2 else -6; z = 4 + 9.4 * k; beamx(('bark', 'wood', 'dark')[(k * 2 + i) % 3], (-116 + 38 * i, -q, z + g.uniform(-1.5, 1.5)), (-112 + 38 * (i + 1), q, z + g.uniform(-1.5, 1.5)), 4.3)
    COL['wattle'] = [(-120, 120, -10, 10, -90, 92)]
@prop()
def thorn():   # cut brush, points outward
    g = random.Random(22)
    for i in range(120):
        x = g.uniform(-112, 112); y = g.uniform(-26, 26); z = g.uniform(-20, 40); a = g.uniform(-1.1, 1.1); L = g.uniform(36, 78)
        d = V(math.sin(a), g.uniform(-.75, .35), g.uniform(.25, .95)); c = V(x, y, z); beamx(('bark', 'dark', 'bark', 'wood')[i % 4], c, c + d * L, g.uniform(1.6, 3.6))
    for x in (-84, -8, 76): pole((x, 26, -90), (x + 12, -52, 96), 5)
    pole((-122, 4, 30), (122, -4, 38), 6); COL['thorn'] = [(-116, 116, -26, 26, -60, 84)]
@prop()
def reedwall():
    g = random.Random(23)
    for i in range(20): x = -114 + 12 * i; h = 138 + g.uniform(-16, 20); drum('m', 'reed', x, g.uniform(-3, 3), -80, [(0, 7.4), (h + 60, 7), (h + 84, 1.5)], n=6, tile=60)
    for z in (34, 96):
        beamx('bark', (-122, -10, z), (122, -10, z + 3), 3.6)
        for x in (-90, -30, 30, 90): B('straw', x - 4, x + 4, -15, 10, z - 6, z + 8, 40)
    COL['reedwall'] = [(-120, 120, -12, 12, -80, 140)]
@prop()
def wreckwall():   # a ship's side, in the wrong order
    g = random.Random(24)
    for x in (-104, 0, 104): pole((x, 12, -90), (x + 4, 12, 134), 7)
    z = -30
    for k in range(7):
        h = 19 + g.uniform(-3, 3); a = -122 + g.uniform(-4, 10); b = 122 - g.uniform(-4, 10); t = g.uniform(-5, 5)
        if k == 4: hexa('m', 'tar', [(a, -8, z), (-34, -8, z), (-34, 4, z), (a, 4, z), (a, -8, z + h), (-34, -8, z + h), (-34, 4, z + h), (a, 4, z + h)], 90); a = 22
        hexa('m', ('tar', 'wood', 'grey', 'tar', 'tar', 'red', 'wood')[k], [(a, -8, z), (b, -8, z + t), (b, 4, z + t), (a, 4, z), (a, -8, z + h), (b, -8, z + h + t), (b, 4, z + h + t), (a, 4, z + h)], 90); z += h + 1.5
    B('dark', -40, 28, -14, -8, 44, 50); B('dark', -40, 28, -14, -8, 70, 76)
    COL['wreckwall'] = [(-122, 122, -10, 14, -40, 108)]
@prop()
def screen():   # sailcloth between poles, against the wind
    for x in (-112, 0, 112): pole((x, 0, -80), (x, 0, 142), 4.6)
    for q, m in ((-1, 'sail'), (1, 'linen')):
        n = 6
        for i in range(n):
            u0, u1 = i / n, (i + 1) / n; f = lambda u: 14 * math.sin(math.pi * u); a, b = q * 112 * u0, q * 112 * u1
            if a > b: a, b, u0, u1 = b, a, u1, u0
            hexa('m', m, [(a, f(u0) - 1, 14), (b, f(u1) - 1, 14), (b, f(u1) + 1, 14), (a, f(u0) + 1, 14), (a, .5 * f(u0) - 1, 136), (b, .5 * f(u1) - 1, 136), (b, .5 * f(u1) + 1, 136), (a, .5 * f(u0) + 1, 136)], 120)
    B('red', 40, 72, 3, 5, 60, 94, 60)
    for x in (-112, 112): beamx('straw', (x, 0, 134), (x + (18 if x > 0 else -18), 84, -20), 1.4)
    COL['screen'] = [(-114, 114, -4, 16, -80, 138)]
@prop()
def bedroll():
    B('leather', -34, 34, -92, 78, 0, 6, 90); B('blue', -31, 31, -88, 24, 6, 12, 90); hexa('m', 'linen', [(-31, 14, 12), (31, 20, 12), (31, 34, 12), (-31, 30, 12), (-31, 16, 16), (31, 22, 16), (31, 34, 15), (-31, 30, 15)], 60)
    lump('linen', 0, 54, 5, 25, 14, 11, 501, 9); lump('leather', 58, 40, -2, 20, 16, 30, 502, 9); beamx('straw', (44, 34, 30), (70, 46, 30), 1.8)
    for x in (44, 60): B('dark', x, x + 9, -64, -40, 0, 6); B('dark', x, x + 9, -50, -40, 6, 22)
@prop()
def washline():
    for x in (-110, 110): pole((x, 0, -40), (x * 1.02, 0, 158), 4.4); pole((x - 14, 0, 150), (x + 14, 0, 156), 3)
    p = [V(-110 + 22 * k, 0, 150 - 14 * math.sin(math.pi * k / 10)) for k in range(11)]
    for k in range(10): beamx('straw', p[k], p[k + 1], 1.3)
    def shirt(x, z, m, w=19, h=52, y=0):
        hexa('m', m, [(x - w, y - 2, z - h), (x + w, y - 6, z - h), (x + w, y - 3, z - h), (x - w, y + 1, z - h), (x - w, -1, z), (x + w, -1, z), (x + w, 1, z), (x - w, 1, z)], 60)
        for q in (-1, 1): a, b = sorted((x + q * w, x + q * (w + 17))); hexa('m', m, [(a, -2, z - 24), (b, -2, z - 24), (b, 1, z - 24), (a, 1, z - 24), (a, -1, z), (b, -1, z), (b, 1, z), (a, 1, z)], 60)
    shirt(-66, 139, 'linen'); shirt(66, 139, 'red', 21, 66); shirt(0, 135, 'sail', 17, 44)
    COL['washline'] = [(-114, -106, -5, 5, -40, 150), (106, 114, -5, 5, -40, 150)]
@prop()
def drift():
    p = [V(-128, 6, 6), V(-60, -4, 12), V(10, 4, 10), V(84, -6, 16), V(132, -2, 30)]
    for k in range(4): beamx('grey', p[k], p[k + 1], 14 - 2.6 * k, 110)
    beamx('grey', (-40, 0, 14), (-66, -44, 44), 5); beamx('grey', (20, 2, 14), (48, 40, 46), 4.4); beamx('grey', (48, 40, 46), (44, 62, 62), 2.6)
    lump('green', -84, -14, -5, 34, 18, 14, 510, 9, 40); lump('bone', 60, -26, 0, 7, 6, 5, 511, 6, 20)
@prop()
def wrack():   # the tide line
    g = random.Random(25)
    for i in range(9): lump(('green', 'bark', 'green')[i % 3], -118 + 29 * i + g.uniform(-9, 9), g.uniform(-20, 20) + 14 * math.sin(i * .8), -6, g.uniform(16, 32), g.uniform(9, 18), g.uniform(9, 14), 520 + i, 8, 40)
    for i in range(12): lump(('bone', 'linen', 'straw')[i % 3], g.uniform(-120, 120), g.uniform(-40, 30), -1, g.uniform(4, 8), g.uniform(3, 7), g.uniform(3, 6), 540 + i, 6, 20)
    beamx('grey', (-70, -24, 3), (-14, -36, 5), 3); beamx('grey', (40, 22, 3), (96, 10, 6), 3.4)
# ---- chapter 2 (port400.py gives them their rows, after everybody else's numbers)
T.update({'needle': lambda: lin(256, 256, (38, 62, 50), 91, 40, 5, .9), 'snowy': lambda: stone(256, 256, 92, (226, 234, 242))})
def _pine(seed, H, R, tiers, bare=0):
    g = random.Random(seed); drum('m', 'bark', 0, 0, -40, [(0, 15), (H * .5 + 40, 9), (H + 34, 2)], n=7, tile=110)
    for k in range(tiers):
        u = k / (tiers - 1); z = H * (.16 + .74 * u); r = R * (1 - u) ** .85 + 16; h = H * .24 * (1 - .45 * u); n = 11; ph = g.uniform(0, 6)
        tip = V(g.uniform(-3, 3), g.uniform(-3, 3), z + h)
        rim = [V(r * (1.0 if q % 2 else .70) * g.uniform(.9, 1.1) * math.cos(ph + math.pi * q / n), r * (1.0 if q % 2 else .70) * g.uniform(.9, 1.1) * math.sin(ph + math.pi * q / n), z - (r * .30 if q % 2 else r * .12)) for q in range(2 * n)]
        for q in range(2 * n):
            a, b = rim[q], rim[(q + 1) % (2 * n)]; m = (a + b) / 2; out = V(m[0], m[1], r * .5); s0 = g.uniform(.35, .62)
            a2, b2 = tip + (a - tip) * s0, tip + (b - tip) * s0
            face('m', 'snowy', [tip, a2, b2], out, None, 80); face('m', 'needle', [a2, a, b, b2], out, None, 80); face('m', 'needle', [tip - V(0, 0, h * .5), b, a], V(m[0], m[1], -r), None, 80)
            if q % 2 and not bare: lump('snowy', a[0] * .8, a[1] * .8, a[2] + r * .10, r * .15, r * .15, r * .07, 600 + seed * 40 + k * 23 + q, 6, 60)
@prop()
def snowpine(): _pine(1, 620, 190, 6); COL['snowpine'] = [(-14, 14, -14, 14, -40, 500)]
@prop()
def snowfir(): _pine(2, 860, 175, 8); COL['snowfir'] = [(-15, 15, -15, 15, -40, 700)]
@prop()
def snowsap(): _pine(3, 300, 105, 4); COL['snowsap'] = [(-9, 9, -9, 9, -40, 240)]
COL.update(counter=[(-164, 164, -34, 34, 0, 88)], desk=[(-50, 50, -32, 32, 0, 60)], dicetable=[(-108, 108, -60, 60, 0, 64)], quintain=[(-14, 14, -14, 14, 0, 150)], trough=[(-62, 62, -30, 30, 0, 40)])
exec(open(HERE + '/tools/props_ch2.py', encoding='utf-8').read())
GATE = ('snowpine', 'snowfir', 'snowsap') + CH2
WILD = ['palis', 'hidetent', 'totem', 'spit', 'bcage', 'warflag', 'snest', 'shed', 'serpidol', 'leanto', 'loot', 'lookpost', 'hullribs', 'reedhut', 'fishrack', 'bookpost', 'perch', 'oldgun', 'upboat', 'pithead', 'orecart', 'oreheap', 'sawbuck', 'logstack', 'plankpile', 'ventcone', 'crust', 'wattle', 'thorn', 'reedwall', 'wreckwall', 'screen', 'bedroll', 'washline', 'drift', 'wrack']
