#!/usr/bin/env python3
"""Draws the mod's own face textures (signs, painted doors, portraits, carvings) as x4 PNG masters.
A picture in art/textures/<name>.png (the user's own art) is used instead of the drawn one. Usage: make_textures.py <out dir>"""
import cairocffi as C, numpy as np, cv2, sys, os, math
from PIL import Image
OUT = sys.argv[1]; HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.makedirs(OUT, exist_ok=True)
PRE = 'the__'
def noise(w, h, sx, sy, seed):
    r = np.random.default_rng(seed); n = r.random((max(2, h // sy), max(2, w // sx))).astype(np.float32)
    return cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC)
def grain(w, h, seed): return .5 * noise(w, h, 4, 120, seed) + .3 * noise(w, h, 2, 40, seed + 1) + .2 * noise(w, h, 24, 24, seed + 2)
def planks(w, h, seed, base, n, iron=False):
    g = grain(w, h, seed)[..., None]; img = np.array(base, np.float32) * (.55 + .75 * g)
    pw = w // n; r = np.random.default_rng(seed)
    for i in range(n):
        img[:, i * pw:(i + 1) * pw] *= .88 + .24 * r.random()
        img[:, i * pw:i * pw + 5] *= .3; img[:, i * pw + 5:i * pw + 9] *= 1.25
    if iron:
        for y in (int(h * .1), int(h * .84)):
            b = max(20, h // 18); m = noise(w, b, 9, 9, seed + y)[..., None]
            img[y:y + b] = np.array((58, 58, 64), np.float32) * (.6 + .7 * m); img[y:y + 3] = 100; img[y + b:y + b + 8] *= .45
            for x in range(pw // 2, w, pw): cv2.circle(img, (x, y + b // 2), max(6, b // 5), (125, 125, 132), -1, cv2.LINE_AA); cv2.circle(img, (x + 2, y + b // 2 + 2), max(4, b // 7), (62, 62, 68), -1, cv2.LINE_AA)
    return img
def stone(w, h, seed, base):
    n = .4 * noise(w, h, 3, 3, seed) + .35 * noise(w, h, 18, 18, seed + 1) + .25 * noise(w, h, 90, 90, seed + 2)
    return np.array(base, np.float32) * (.6 + .75 * n[..., None])
def frame(img, t, col, seed):
    h, w = img.shape[:2]; g = grain(w, h, seed)[..., None]; f = np.array(col, np.float32) * (.6 + .7 * g)
    m = np.ones((h, w), bool); m[t:h - t, t:w - t] = False; img[m] = f[m]
    cv2.rectangle(img, (t, t), (w - t, h - t), (18, 14, 10), 6); cv2.rectangle(img, (2, 2), (w - 3, h - 3), (20, 15, 10), 5); return img
class Pen:
    """draws in a 100 x 100 box; layers of flat colour"""
    def __init__(s, w, h, cx, cy, size, sx=1.0):   # sx: narrower here, right again once the face stretches it
        s.w, s.h = w, h; s.f = C.ImageSurface(C.FORMAT_ARGB32, w, h); s.c = C.Context(s.f)
        s.c.translate(cx - size * sx / 2, cy - size / 2); s.c.scale(size * sx / 100, size / 100); s.c.set_line_join(C.LINE_JOIN_ROUND); s.c.set_line_cap(C.LINE_CAP_ROUND)
    def col(s, k): s.c.set_source_rgb(*[v / 255 for v in k])
    def fill(s, k): s.col(k); s.c.fill()
    def path(s, p, close=True):
        c = s.c; c.new_path(); c.move_to(*p[0])
        for q in p[1:]: c.curve_to(*q) if len(q) == 6 else c.line_to(*q)
        if close: c.close_path()
    def shape(s, p, k): s.path(p); s.fill(k)
    def mirror(s, p, k):
        s.shape(p, k); s.shape([tuple(100 - v if i % 2 == 0 else v for i, v in enumerate(q)) for q in p], k)
    def line(s, p, k, w): s.path(p, False); s.col(k); s.c.set_line_width(w); s.c.stroke()
    def oval(s, x, y, a, b, k, rot=0):
        c = s.c; c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(a, b); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); s.fill(k)
    def layer(s):
        s.f.flush(); a = np.frombuffer(bytes(s.f.get_data()), np.uint8).reshape(s.h, s.w, 4).astype(np.float32); al = a[..., 3:] / 255
        return a[..., 2::-1] / np.maximum(al, 1e-3), al
def paint(img, pen, seed, wear=.45):
    rgb, al = pen.layer(); h, w = img.shape[:2]; n = .5 * noise(w, h, 5, 30, seed) + .5 * noise(w, h, 14, 14, seed + 1)
    al = al * np.clip((n[..., None] - wear + .32) * 6, .12, .95); light = np.clip(img.mean(2, keepdims=True) / img.mean(), .55, 1.3)
    return img * (1 - al) + rgb * light * al
def carve(img, pen, depth=.5, gold=None):
    rgb, al = pen.layer(); a = cv2.GaussianBlur(al[..., 0], (0, 0), 2.5); dx = np.roll(a, 4, 1) - np.roll(a, -4, 1); dy = np.roll(a, 4, 0) - np.roll(a, -4, 0)
    lum = rgb.mean(2, keepdims=True) / 255; out = img * (1 - al * (1 - lum) * depth) * (1 + (.8 * (dx + dy))[..., None]); 
    if gold is not None: out = out * (1 - al * .7) + np.array(gold, np.float32) * (.5 + .7 * lum) * al * .7
    return out
def save(name, img):
    assert len(PRE + name) <= 10, name
    own = f'{HERE}/art/textures/{name}.png'
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    if os.path.exists(own): im = Image.open(own).convert('RGB').resize(im.size, Image.LANCZOS)
    im.save(f'{OUT}/{PRE}{name}.png')
CREAM, RED, BLACK, GOLD = (226, 210, 172), (168, 44, 34), (24, 20, 20), (214, 166, 62)
# ---- the pictures
def paw(p, k=CREAM):
    p.oval(50, 66, 21, 17, k)
    for x, y, r in ((22, 44, -25), (40, 27, -8), (60, 27, 8), (78, 44, 25)): p.oval(x, y, 8.5, 12, k, r)
def drop(p, k=(120, 178, 214)): p.shape([(50, 10), (54, 30, 80, 48, 80, 66), (80, 100, 20, 100, 20, 66), (20, 48, 46, 30, 50, 10)], k); p.line([(34, 66), (34, 76, 42, 82, 50, 82)], (222, 238, 246), 4)
def oats(p, k=(222, 178, 82)):
    p.line([(50, 96), (50, 60, 48, 40, 52, 14)], k, 3.5)
    for i, y in enumerate((22, 36, 50, 64)): p.oval(38 - i, y, 5.5, 11, k, -32); p.oval(64 + i, y + 5, 5.5, 11, k, 32)
    p.oval(52, 10, 5, 10, k)
def star(p, k=GOLD):
    q = [(50 + (46 if i % 2 == 0 else 14) * math.sin(i * math.pi / 8), 50 - (46 if i % 4 == 0 else 34 if i % 2 == 0 else 14) * math.cos(i * math.pi / 8)) for i in range(16)]
    p.shape(q, k); p.oval(50, 50, 9, 9, (255, 246, 214))
def dice(p, k=CREAM):
    for x, y, r, pips in ((34, 60, -14, ((-9, -9), (9, 9), (9, -9), (-9, 9), (-9, 0), (9, 0))), (68, 38, 16, ((-9, -9), (9, 9), (9, -9), (-9, 9), (-9, 0), (9, 0)))):
        c = p.c; c.save(); c.translate(x, y); c.rotate(math.radians(r)); c.rectangle(-18, -18, 36, 36); p.fill(k)
        for a, b in pips: c.new_path(); c.arc(a, b, 3.4, 0, 7); p.fill(BLACK)
        c.restore()
def scales(p, k=GOLD):
    p.line([(50, 12), (50, 88)], k, 5); p.line([(30, 90), (70, 90)], k, 6); p.line([(16, 34), (84, 22)], k, 4.5); p.oval(50, 12, 5, 5, k)
    for x, y in ((16, 34), (84, 22)): p.line([(x, y), (x - 12, y + 30)], k, 1.8); p.line([(x, y), (x + 12, y + 30)], k, 1.8); p.shape([(x - 15, y + 30), (x - 10, y + 44, x + 10, y + 44, x + 15, y + 30)], k)
def ear(p, k=(216, 172, 138)):
    p.shape([(38, 88), (30, 72, 22, 58, 24, 40), (26, 10, 76, 4, 78, 38), (79, 58, 62, 62, 60, 76), (58, 94, 44, 98, 38, 88)], k)
    p.line([(36, 44), (36, 20, 66, 20, 66, 40), (66, 52, 52, 52, 52, 64)], (118, 66, 48), 5); p.line([(46, 44), (46, 34, 56, 34, 56, 42)], (118, 66, 48), 4)
def eye(p, k=CREAM):
    p.shape([(4, 50), (28, 16, 72, 16, 96, 50), (72, 84, 28, 84, 4, 50)], k); p.oval(50, 50, 19, 19, RED); p.oval(50, 50, 8.5, 17, BLACK); p.oval(45, 41, 3, 4, (240, 230, 210))
    for a in (-50, -25, 0, 25, 50): p.line([(50 + 42 * math.sin(math.radians(a)), 50 + 34 * math.cos(math.radians(a))), (50 + 52 * math.sin(math.radians(a)), 50 + 44 * math.cos(math.radians(a)))], k, 3)
def horse(p, k=CREAM, m=RED):
    p.shape([(30, 97), (34, 76, 48, 66, 46, 54), (38, 60, 28, 66, 20, 64), (10, 62, 8, 54, 12, 48), (24, 38, 32, 22, 46, 15), (50, 9), (54, 4), (57, 13), (76, 20, 88, 52, 86, 97)], k)
    p.shape([(56, 11), (80, 14, 98, 48, 94, 97), (84, 97), (84, 74), (78, 72), (80, 56), (73, 54), (72, 38), (64, 36), (60, 22), (56, 11)], m)
    p.oval(38, 34, 2.8, 2.4, BLACK, -30); p.oval(15, 55, 1.8, 2.4, BLACK, 20); p.line([(14, 62), (22, 60)], BLACK, 1.6)
    p.line([(26, 38), (32, 56)], m, 2.6); p.line([(40, 20), (52, 48)], m, 2.6); p.line([(29, 47), (47, 38)], m, 2.6)
def wolf(p, k=(150, 152, 158)):
    p.mirror([(50, 26), (34, 24), (18, 2), (14, 34), (4, 52), (14, 54), (10, 68), (24, 68), (34, 82), (50, 97)], k)
    p.mirror([(24, 13), (32, 27), (20, 32)], (86, 60, 58)); p.mirror([(50, 48), (40, 58), (30, 66), (38, 80), (50, 90)], (222, 222, 224))
    p.mirror([(24, 42), (38, 50), (30, 53)], (232, 178, 52)); p.oval(50, 70, 7, 5, BLACK); p.line([(38, 82), (50, 78), (62, 82)], BLACK, 2)
    p.mirror([(40, 83), (44, 81), (42, 89)], (250, 250, 246)); p.mirror([(50, 30), (46, 34), (50, 46)], (92, 92, 100))
def sheep(p, kind):
    wool, face, dark = (236, 230, 214), {'lamb': (236, 214, 196), 'ram': (92, 80, 74), 'ewe': (66, 58, 56)}[kind], BLACK
    s = .82 if kind == 'lamb' else 1
    c = p.c; c.save(); c.translate(50 - 50 * s, 50 - 50 * s + (8 if kind == 'lamb' else 0)); c.scale(s, s)
    if kind == 'ewe':
        for a in range(0, 360, 30): p.oval(50 + 34 * math.cos(math.radians(a)), 46 + 32 * math.sin(math.radians(a)), 12, 12, wool)
        p.oval(50, 46, 36, 34, wool)
    p.oval(20, 46, 15, 6.5, face, 24); p.oval(80, 46, 15, 6.5, face, -24)
    p.shape([(30, 32), (28, 62, 38, 92, 50, 92), (62, 92, 72, 62, 70, 32), (64, 18, 36, 18, 30, 32)], face)
    for x, y, r in ((36, 24, 9), (50, 19, 11), (64, 24, 9), (43, 30, 8), (57, 30, 8)): p.oval(x, y, r, r, wool)
    if kind == 'ram':
        for sx in (1, -1):
            pts = [];
            for i in range(60): t = i / 59; a = -1.9 + t * 7.6; r = 25 * (1 - .74 * t); pts.append((50 + sx * (33 + r * math.cos(a)), 38 + r * math.sin(a)))
            for i in range(59): p.line([pts[i], pts[i + 1]], (120, 84, 44), 12 * (1 - .75 * i / 59) + 2.5)
            for i in range(59): p.line([pts[i], pts[i + 1]], (206, 164, 98) if i % 5 else (150, 108, 60), 12 * (1 - .75 * i / 59))
    p.oval(39, 48, 4, 5, (236, 196, 88) if kind == 'ram' else (250, 248, 240)); p.oval(61, 48, 4, 5, (236, 196, 88) if kind == 'ram' else (250, 248, 240)); p.oval(39, 49, 2.2, 3, dark); p.oval(61, 49, 2.2, 3, dark)
    nk = (190, 110, 104) if kind == 'lamb' else (24, 20, 20) if kind == 'ram' else (168, 140, 132)
    p.shape([(44, 74), (56, 74), (50, 81)], nk); p.line([(50, 81), (50, 85)], nk, 2); p.line([(43, 86), (46, 89, 54, 89, 57, 86)], nk, 2)
    c.restore()
def bell(p, k=GOLD):
    p.line([(36, 14), (36, 2, 64, 2, 64, 14)], (120, 84, 44), 6)
    p.shape([(38, 14), (62, 14), (72, 20, 74, 60, 86, 78), (14, 78), (26, 60, 28, 20, 38, 14)], k); p.oval(50, 78, 36, 7, (150, 108, 34)); p.oval(50, 86, 8, 9, (96, 66, 24)); p.line([(36, 26), (32, 44, 32, 52, 28, 64)], (250, 224, 146), 4)
def faces(p):
    for x, y, f in ((22, 50, 0), (78, 50, 0), (50, 50, 1)):
        p.oval(x, y, 12, 17, CREAM if not f else (150, 134, 110))
        if f: p.line([(x - 9, y - 6), (x - 3, y - 6)], BLACK, 2); p.line([(x + 3, y - 6), (x + 9, y - 6)], BLACK, 2); p.line([(x - 5, y + 9), (x, y + 6), (x + 5, y + 9)], BLACK, 1.8)
        else: p.oval(x - 5, y - 4, 2.4, 3, BLACK); p.oval(x + 5, y - 4, 2.4, 3, BLACK); p.line([(x - 5, y + 7), (x + 5, y + 7)], BLACK, 1.8)
def ring(p):
    p.c.new_path(); p.c.arc(50, 60, 26, 0, 7); p.col((190, 190, 190)); p.c.set_line_width(9); p.c.stroke(); p.shape([(38, 26), (50, 12), (62, 26), (56, 38), (44, 38)], (60, 60, 60)); p.line([(50, 12), (50, 38)], (200, 200, 200), 1.5)
def cloak(p):
    p.shape([(38, 14), (46, 20, 54, 20, 62, 14), (76, 26, 84, 60, 90, 92), (76, 86, 66, 98, 50, 88), (34, 98, 24, 86, 10, 92), (16, 60, 24, 26, 38, 14)], (90, 90, 90))
    for x in (30, 42, 58, 70): p.line([(50 + (x - 50) * .5, 30), (x, 84)], (210, 210, 210), 2.4)
    p.oval(50, 20, 6, 6, (230, 230, 230))
def medal(p):
    p.shape([(30, 6), (44, 6), (56, 42), (42, 44)], (110, 110, 110)); p.shape([(70, 6), (56, 6), (44, 42), (58, 44)], (70, 70, 70)); p.oval(50, 66, 26, 26, (150, 150, 150)); p.oval(50, 66, 20, 20, (60, 60, 60)); p.line([(39, 66), (47, 75), (62, 56)], (240, 240, 240), 5)
# portraits: painted by thieves, on boards, from memory
def head(p, skin, sh, w=19, h=24, y=42):
    p.shape([(42, 58), (42, 80), (58, 80), (58, 58)], sh); p.oval(50, y, w, h, skin)
    p.shape([(50, y - h), (50 + w * 1.33, y - h, 50 + w * 1.33, y + h, 50, y + h), (50 + w * .5, y + h * .5, 50 + w * .5, y - h * .5, 50, y - h)], sh)
def eyes(p, y, d, look, lid, iris, brow):
    for sx in (-1, 1):
        x = 50 + sx * d; p.oval(x, y, 4.6, 2.9, (244, 238, 224)); p.oval(x + look, y, 2.2, 2.5, iris); p.oval(x + look, y, 1, 1.2, BLACK)
        p.shape([(x - 5.4, y - .4), (x - 4, y - 5, x + 4, y - 5, x + 5.4, y - .4), (x + 3, y - lid, x - 3, y - lid, x - 5.4, y - .4)], brow)
def nose(p, y, k): p.line([(51, y), (54, y + 9), (49, y + 10)], k, 1.6)
def tolly(p):
    p.shape([(4, 101), (8, 76, 30, 72, 42, 70), (58, 70), (70, 72, 92, 76, 96, 101)], (64, 78, 52)); head(p, (222, 176, 138), (190, 138, 104))
    p.shape([(28, 34), (22, 12, 40, 6, 52, 8), (72, 6, 78, 22, 72, 34), (64, 24, 44, 26, 28, 34)], (54, 74, 48)); p.shape([(60, 12), (78, 2, 92, 4, 98, 10), (84, 12, 74, 18, 66, 22)], (196, 58, 40))
    eyes(p, 40, 8.5, 2.2, 1.5, (78, 110, 60), (92, 56, 32)); nose(p, 42, (150, 96, 70)); p.line([(42, 57), (48, 60, 56, 58, 61, 52)], (120, 52, 44), 2); p.line([(37, 33), (46, 34)], (92, 56, 32), 2.4); p.line([(54, 31), (64, 29)], (92, 56, 32), 2.4)
    p.shape([(38, 60), (44, 66, 56, 66, 62, 60), (60, 72, 40, 72, 38, 60)], (150, 96, 54))
def bram(p):
    p.shape([(2, 101), (4, 74, 28, 70, 40, 68), (60, 68), (72, 70, 96, 74, 98, 101)], (70, 62, 74)); head(p, (206, 164, 132), (166, 120, 96), 20, 25)
    p.shape([(29, 44), (24, 14, 40, 12, 50, 13), (62, 12, 76, 14, 71, 44), (68, 28, 60, 26, 50, 27), (40, 26, 32, 28, 29, 44)], (44, 34, 32))
    eyes(p, 41, 8.5, -2.6, -.6, (70, 60, 50), (44, 34, 32)); nose(p, 43, (136, 92, 72)); p.shape([(36, 54), (44, 48, 56, 48, 64, 54), (60, 57, 40, 57, 36, 54)], (44, 34, 32)); p.line([(45, 60), (55, 60)], (110, 56, 48), 1.8)
    p.shape([(8, 92), (30, 82, 60, 84, 78, 90), (76, 98), (50, 94, 28, 96, 12, 101)], (92, 82, 98)); p.shape([(92, 90), (70, 80, 44, 84, 24, 92), (28, 100), (50, 94, 74, 94, 90, 101)], (82, 72, 88)); p.oval(26, 95, 6, 4, (206, 164, 132)); p.oval(76, 93, 6, 4, (206, 164, 132))
def wen(p):
    p.shape([(10, 101), (12, 40, 26, 6, 50, 5), (74, 6, 88, 40, 90, 101)], (40, 40, 52)); p.shape([(26, 80), (26, 20, 40, 14, 50, 14), (60, 14, 74, 20, 74, 80), (62, 90, 38, 90, 26, 80)], (232, 228, 216)); head(p, (232, 192, 164), (200, 152, 126), 17, 22, 44)
    eyes(p, 42, 7.5, 0, .4, (74, 92, 126), (110, 82, 66)); nose(p, 44, (160, 108, 88)); p.line([(43, 59), (50, 57, 50, 57, 57, 59)], (140, 66, 62), 2.2); p.line([(37, 36), (47, 38)], (110, 82, 66), 2.2); p.line([(53, 38), (63, 36)], (110, 82, 66), 2.2)
    p.line([(50, 78), (50, 96)], GOLD, 2.4); p.line([(43, 84), (57, 84)], GOLD, 2.4)
# ---- doors (128 x 192 on the wall)
for i, (n, f, base) in enumerate((('paw', paw, (104, 72, 46)), ('drop', drop, (104, 72, 46)), ('oats', oats, (104, 72, 46)), ('dice', dice, (74, 52, 40)), ('scale', scales, (74, 52, 40)), ('ear', ear, (74, 52, 40)), ('horsd', horse, (110, 60, 40)), ('faces', faces, (70, 60, 56)))):
    w, h = 512, 1024; img = planks(w, h, 10 + i, base, 5, True); p = Pen(w, h, w / 2, h * .42, 720 if n == 'faces' else 540, .625); f(p); save(n, paint(img, p, 60 + i, .36))
img = stone(512, 1024, 30, (226, 220, 208)); img = frame(img, 34, (196, 160, 84), 31); img[:, 252:260] *= .35; p = Pen(512, 1024, 256, 460, 640, .483); star(p); save('star', carve(img, p, .1, GOLD))
# ---- bells: a painted board on the post (square)
for i, (n, f) in enumerate((('wolf', wolf), ('lamb', lambda p: sheep(p, 'lamb')), ('ram', lambda p: sheep(p, 'ram')), ('ewe', lambda p: sheep(p, 'ewe')))):
    img = frame(planks(512, 512, 40 + i, (96, 76, 56), 4), 30, (124, 78, 40), 44 + i); p = Pen(512, 512, 256, 256, 380); f(p); save(n, paint(img, p, 80 + i, .3))
# ---- the three companies' signs
for i, (n, f, base) in enumerate((('eye', eye, (46, 42, 48)), ('horse', horse, (92, 40, 32)), ('bell', bell, (96, 104, 74)))):
    img = frame(planks(512, 512, 50 + i, base, 4), 30, (128, 100, 58), 54 + i); p = Pen(512, 512, 256, 256, 370); f(p); save(n, paint(img, p, 90 + i, .3))
# ---- what each tent of the camp sells
def anvil(p, k=CREAM):
    p.shape([(8, 34), (30, 32), (30, 26), (92, 26), (92, 40), (80, 46, 68, 50, 64, 58), (64, 66), (76, 74), (76, 82), (30, 82), (30, 74), (42, 66), (42, 58), (34, 48, 16, 46, 8, 34)], k)
def herb(p, k=(226, 214, 180)):
    p.shape([(40, 14), (60, 14), (60, 40), (86, 40), (86, 60), (60, 60), (60, 86), (40, 86), (40, 60), (14, 60), (14, 40), (40, 40)], (176, 48, 38)); p.oval(50, 50, 8, 8, k)
def swords(p, k=CREAM):
    for m in (0, 1):
        f = lambda x: 100 - x if m else x
        p.line([(f(20), 14), (f(70), 72)], k, 7); p.line([(f(58), 78), (f(76), 62)], GOLD, 6); p.line([(f(70), 72), (f(82), 87)], (120, 84, 44), 7)
def store(p, k=(206, 178, 122)):
    p.shape([(38, 26), (62, 26), (92, 40, 90, 88, 76, 90), (24, 90), (10, 88, 8, 40, 38, 26)], k); p.shape([(34, 10), (66, 10), (60, 26), (40, 26)], k); p.line([(36, 26), (64, 26)], RED, 5); p.oval(50, 60, 14, 14, (120, 84, 44)); p.oval(50, 60, 8, 8, k)
for i, (n, f, base) in enumerate((('anvil', anvil, (60, 58, 62)), ('herb', herb, (196, 184, 156)), ('drill', swords, (112, 48, 40)), ('store', store, (70, 86, 74)))):
    img = frame(planks(512, 512, 150 + i, base, 4), 30, (124, 78, 40), 154 + i); p = Pen(512, 512, 256, 256, 360); f(p); save(n, paint(img, p, 190 + i, .3))
# ---- portraits
for i, (n, f, bg) in enumerate((('tolly', tolly, (92, 84, 52)), ('bram', bram, (92, 50, 44)), ('wen', wen, (66, 82, 98)))):
    img = np.full((512, 512, 3), bg, np.float32) * (.55 + .8 * (.5 * noise(512, 512, 60, 60, 100 + i) + .5 * noise(512, 512, 10, 26, 110 + i)))[..., None]
    p = Pen(512, 512, 256, 262, 430); f(p); rgb, al = p.layer(); img = img * (1 - al) + rgb * al
    img = cv2.bilateralFilter(img.astype(np.float32), 9, 40, 9); n1 = noise(512, 512, 3, 9, 120 + i)[..., None]; img = img * (.8 + .4 * n1) * np.array((1.02, .97, .86), np.float32)
    save(n, frame(img, 40, (150, 108, 48), 130 + i))
# ---- carved pedestals
for i, (n, f) in enumerate((('ring', ring), ('cloak', cloak), ('medal', medal))):
    img = stone(512, 512, 140 + i, (190, 184, 172)); cv2.rectangle(img, (26, 26), (486, 486), (90, 86, 80), 6, cv2.LINE_AA); cv2.rectangle(img, (32, 32), (492, 492), (232, 228, 218), 3, cv2.LINE_AA)
    p = Pen(512, 512, 256, 256, 340); f(p); save(n, carve(img, p, .6, GOLD))
print('textures:', len(os.listdir(OUT)))

# ---- the four ways in: cut from the user's own entrance pictures (art/entrance)
def cut(src, quad, w, h):
    im = np.array(Image.open(f'{HERE}/art/entrance/{src}.jpg').convert('RGB'))
    q = np.array(quad, np.float32) if isinstance(quad[0], tuple) else None
    if q is None: x0, y0, x1, y1 = quad; q = np.array([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], np.float32)
    M = cv2.getPerspectiveTransform(q, np.array([(0, 0), (w, 0), (w, h), (0, h)], np.float32))
    return cv2.warpPerspective(im, M, (w, h), flags=cv2.INTER_CUBIC).astype(np.float32)
save('fdoor', cut('fold', (474, 428, 678, 650), 512, 512))        # the green door with its tallies
save('sleaf', cut('stabl' 'e', (349, 572, 441, 776), 256, 512))   # the door with the horse head
save('sopen', cut('stable', (483, 506, 590, 746), 256, 512))      # lantern light and a hand that salutes
save('heye', cut('hide', [(388, 390), (500, 367), (512, 428), (398, 450)], 256, 128))
save('hlid', cut('hide', [(569, 326), (726, 325), (702, 478), (547, 478)], 256, 256))
save('hpit', cut('hide', (547, 500, 674, 616), 256, 256))
save('hbox', cut('hide', [(377, 653), (439, 669), (439, 743), (381, 718)], 256, 256))
save('cdeep', cut('cave', (420, 440, 730, 730), 512, 512))        # the blue light far down
save('cwolf', cut('cave', [(912, 668), (996, 650), (1012, 770), (925, 790)], 256, 256))
g = stone(256, 256, 41, (150, 142, 128)); save('block', frame(g, 7, (118, 108, 96), 42))
b = stone(128, 128, 43, (196, 156, 70)); b *= (.6 + .8 * np.sin(np.linspace(0, math.pi, 128))[None, :, None]); save('brass', b)
def flat(name, col, seed, size=128, k=.5): save(name, stone(size, size, seed, col) * (1 - k) + np.array(col, np.float32) * k)
flat('iron', (62, 60, 66), 51); flat('mitt', (170, 40, 36), 52); flat('glow', (232, 240, 255), 53, k=.9); flat('leath', (112, 62, 34), 54, k=.4)
flat('silv', (196, 202, 210), 55, k=.7); flat('web', (168, 172, 180), 56, k=.8); flat('sack', (168, 138, 90), 57, k=.45)
save('plank', planks(512, 512, 61, (104, 78, 52), 6)); save('redbd', planks(512, 512, 62, (112, 34, 28), 6))
# ---- whole-wall patterns (0.7.0): the night over the Listeners' hall, the guild's violet hangings with their eye
def stars(n=512, seed=71):
    im = np.zeros((n, n, 3), np.float32); neb = noise(n, n, 4, 4, seed); neb2 = noise(n, n, 9, 9, seed + 1); im[:] = (9, 12, 34); im += (neb[..., None] ** 2) * np.array((46, 34, 92)) + (neb2[..., None] ** 3) * np.array((20, 60, 96))
    g = __import__('random').Random(seed); a = im.copy()
    for i in range(330):
        x, y, r = g.randrange(n), g.randrange(n), g.choice((1, 1, 1, 1, 2)); k = g.uniform(.4, 1); cv2.circle(a, (x, y), r, tuple(float(v * k) for v in g.choice(((255, 240, 205), (200, 222, 255), (255, 214, 150)))), -1, cv2.LINE_AA)
    for x, y, s in ((92, 118, 26), (358, 70, 17), (410, 330, 30), (180, 392, 20)):
        for t in range(8):
            q = t * math.pi / 4; l = s if t % 2 == 0 else s * .45; cv2.line(a, (x, y), (int(x + l * math.cos(q)), int(y + l * math.sin(q))), (236, 196, 104), 2, cv2.LINE_AA)
        cv2.circle(a, (x, y), 4, (255, 246, 214), -1, cv2.LINE_AA)
    for l in (((92, 118), (180, 392)), ((358, 70), (410, 330)), ((92, 118), (358, 70))): cv2.line(a, l[0], l[1], (72, 74, 120), 1, cv2.LINE_AA)
    return a
save('stars', stars())
def damask(base, ink, gold, seed=81, n=512, motif='eye'):
    im = np.array(base, np.float32) * (.75 + .45 * noise(n, n, 60, 60, seed))[..., None]; im = np.broadcast_to(im, (n, n, 3)).copy()
    for cx, cy in ((128, 128), (384, 384), (384, 128), (128, 384)):
        eye_ = (cx < 256) == (cy < 256); p = Pen(n, n, cx, cy, 236)
        if eye_ and motif == 'star':
            p.shape([(50 + (46 if t % 2 == 0 else 19) * math.sin(t * math.pi / 8), 50 - (46 if t % 2 == 0 else 19) * math.cos(t * math.pi / 8)) for t in range(16)], ink); p.oval(50, 50, 9, 9, gold)
        elif eye_:
            p.shape([(4, 50), (24, 22, 76, 22, 96, 50), (76, 78, 24, 78, 4, 50)], ink); p.oval(50, 50, 19, 19, gold); p.oval(50, 50, 7, 17, base)
            for k in (-1, 0, 1): p.line([(50 + k * 22, 17 + abs(k) * 6), (50 + k * 30, 4 + abs(k) * 8)], gold, 3)
        else:
            p.mirror([(50, 6), (66, 26, 82, 26, 78, 46), (70, 40, 62, 42, 50, 58)], ink); p.mirror([(50, 58), (70, 58, 84, 66, 80, 86), (68, 74, 60, 76, 50, 94)], ink); p.oval(50, 50, 6, 6, gold)
        im = paint(im, p, seed + cx + cy, .12)
    return im
save('vdam', damask((58, 34, 78), (98, 62, 124), (206, 162, 78))); save('gdam', damask((38, 58, 44), (62, 92, 66), (206, 162, 78), 91, motif='star'))

