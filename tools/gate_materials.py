#!/usr/bin/env python3
"""Gateway's ground, painted: gate_materials.py <materials dir> <sketch.yml>. Runs after the game's own tool has written
gateway.yml, its road weights and its shore: seven layers of our choice instead of the world's five (the game's tool knows
one grass, one dirt and one swamp a map; four countries need more)."""
import sys, os, yaml, numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE + '/studio/gate'); import land
D, SK = sys.argv[1].rstrip('/') + '/', sys.argv[2]; S = 2048; cfg = yaml.safe_load(open(D + 'gateway.yml'))
names = [l['name'] for l in cfg['layers']]; ch = np.concatenate([np.asarray(Image.open(D + f).convert('RGBA'), np.float32) / 255 for f in cfg['weights']], 2)
road = ch[..., names.index('road')]; H = land.build().astype(np.float32); up = lambda a, i=cv2.INTER_CUBIC: cv2.resize(a.astype(np.float32), (S, S), interpolation=i)
def n(cell, seed): return up(land.noise(cell, seed, 5))
def fine(px, seed): g = np.random.default_rng(seed).random((S // px + 2, S // px + 2), np.float32); return cv2.resize(g, (S, S), interpolation=cv2.INTER_CUBIC) * 2 - 1
f = .5 * fine(28, 1) + .3 * fine(11, 2) + .2 * fine(5, 3); Q = {k: np.clip(up(v) + .28 * f, 0, 1) for k, v in land.quarter().items()}; hh = up(H, cv2.INTER_LINEAR)
gy, gx = np.gradient(H, 512); slope = up(np.hypot(gx, gy)); shore = np.asarray(Image.open(D + cfg['shore']['file']).convert('L').resize((S, S)), np.float32) - 128   # 127 = 1024 units
ss = land.ss; r = up(np.hypot(land.xx - 60, land.yy - 60)); isle = 1 - ss(11.0, 12.6, r + .5 * f)
W = {}
W['grass'] = Q['se'] * (1 - isle) + isle; W['autumn'] = Q['ne'] * (1 - isle); W['snow'] = Q['nw'] * (1 - isle); W['waste'] = Q['sw'] * (1 - isle)
caps = ss(2250, 2900, hh + 420 * f + 260 * n(7, 5)) * (1 - .55 * Q['sw'])   # snow on every high top
for k in ('grass', 'autumn', 'waste'): W[k] *= 1 - caps
W['snow'] = np.maximum(W['snow'], caps)
crag = up(((land.xx < 47.5) & (land.xx > 29) & (np.abs(land.yy - 60) < 12) & (H > 420)).astype(np.float32)); crag = ss(.35, .65, crag + .12 * f)
# bare earth: patches, trodden grounds from the sketch, and thin snow along paths
soil = np.clip(ss(.28, .52, n(6, 21) + .35 * f), 0, 1) * .75 * (1 - W['snow']) * (1 - W['waste'])
tr = np.zeros((S, S), np.uint8)
for g in yaml.safe_load(open(SK, encoding='utf-8'))['ground']:
    if g.get('notes', '').startswith('Trodden'): cv2.fillPoly(tr, [np.round(np.array(g['polygon'], np.float32) * 16 * 16).astype(np.int32)], 255, shift=4)
sq = np.zeros((S, S), np.uint8); _a = np.linspace(0, 6.2832, 40)[:-1]; cv2.fillPoly(sq, [np.round((60 + np.stack([np.cos(_a), np.sin(_a)], 1) * (2.7 + .22 * np.sin(_a * 7))[:, None]) * 256).astype(np.int32)], 255, shift=4); road = np.maximum(road, cv2.GaussianBlur(sq, (0, 0), 2.5).astype(np.float32) / 255)
tr = cv2.GaussianBlur(tr, (0, 0), 9).astype(np.float32) / 255; soil = np.maximum(soil, ss(.35, .75, tr + .3 * f)); rd = cv2.GaussianBlur(road, (0, 0), 14); soil = np.maximum(soil, ss(.10, .34, rd + .1 * f) * .9)
soil = np.maximum(soil, crag)
mud = ss(-10, 26, 60 - shore + 34 * f + 30 * n(9, 31)) * (1 - ss(70, 110, np.abs(shore))) * (1 - .8 * Q['nw']); mud = np.maximum(mud, (shore < -4) * 1.0)
W['soil'] = soil; W['mud'] = mud
for k in ('grass', 'autumn', 'snow', 'waste'): W[k] = W[k] * (1 - soil) * (1 - mud)
W['soil'] = soil * (1 - mud); W['road'] = road
for k in W:
    if k != 'road': W[k] = W[k] * (1 - road)
order = ['grass', 'autumn', 'snow', 'waste', 'soil', 'mud', 'road']; A = np.stack([np.clip(W[k], 0, 1) for k in order], 2); A /= np.maximum(A.sum(2, keepdims=True), 1e-4)
B = np.round(A * 255).astype(np.int32); B[..., 0] += 255 - B.sum(2); m = B[..., 0] < 0; B[m, 4] += B[m, 0]; B[m, 0] = 0; B = np.clip(B, 0, 255).astype(np.uint8)
Image.fromarray(B[..., :4], 'RGBA').save(D + 'gateway_weights0.png'); Image.fromarray(np.dstack([B[..., 4:7], np.zeros((S, S), np.uint8)]), 'RGBA').save(D + 'gateway_weights1.png')
L = lambda name, lib, tint, rep, hc=.45, ns=1.2, cav=.4, mb=.15, mt=(1, 1, 1), cl=(.62, .84, 1.12), **k: dict(name=name, library=lib, tint=list(tint), repeat=rep, height_contrast=hc, normal_strength=ns, cavity=cav, macro_brightness=mb, macro_tint=list(mt), fringe=1.0, cliff_tint=list(cl), **k)
cfg['layers'] = [
    L('grass', 'grass_meadow', (.62, .86, .66), 360, ns=1.0, cav=.3, mt=(1.1, 1.05, .85), meadow=1.0),
    L('autumn', 'grass_patchy', (.86, .47, .25), 520, ns=1.0, cav=.35, mb=.22, mt=(1.15, .85, .8), cl=(.78, .86, .98)),
    L('snow', 'snow', (.93, .95, .97), 640, hc=.3, ns=1.3, cav=.15, mb=.06, mt=(.96, .98, 1.04), cl=(.62, .88, 1.28)),
    L('waste', 'dirt_cracked', (1.62, 1.22, .92), 820, hc=.4, ns=2.0, cav=.85, mb=.2, mt=(1.1, .9, .8), cl=(1.35, 1.12, 1.0)),
    L('soil', 'soil_stony', (.78, .72, .66), 620, ns=1.5, cav=.6, cl=(.52, .74, 1.05)),
    L('mud', 'swamp', (.86, .84, .66), 900, hc=.5, ns=1.2, cav=.3, mt=(.9, 1.0, .9), pools=True),
    dict(L('road', 'road_flagstone', (.95, .97, 1.0), 640, hc=.6, ns=2.0, cav=1.0, mb=.12), fringe=.15),
    {k: v for k, v in L('cliff', 'rock_cliff', (.62, .84, 1.12), 900, hc=.5, ns=1.6, cav=.6, mb=.22).items() if k != 'cliff_tint'}]
cfg['weighted_layers'] = 7; cfg['weights'] = ['gateway_weights0.png', 'gateway_weights1.png']; cfg['slope'] = {'layer': 7, 'start': .20, 'end': .38}; cfg['shore']['layer'] = 5; cfg['shore']['beach_slope'] = .25
open(D + 'gateway.yml', 'w').write('# Painted by tools/gate_materials.py (seven layers; weights and shore as in the game\'s own files).\n' + yaml.safe_dump(cfg, sort_keys=False, default_flow_style=None, width=140))
# the journal's map: the same paint, shaded
C = np.array([(96, 128, 58), (168, 92, 46), (222, 230, 238), (176, 122, 84), (120, 104, 84), (84, 86, 62), (140, 132, 120)], np.float32); rgb = (B.astype(np.float32) / 255) @ C
st = ss(.46, .75, slope)[..., None]; rgb = rgb * (1 - st) + np.array((128, 128, 130)) * st; shade = np.clip(1 - (up(gx) * .75 + up(gy) * .75) * .62, .45, 1.35); rgb *= shade[..., None]
sea = shore < 0; rgb[sea] = np.array((58, 92, 116)); out = sys.argv[3]; Image.fromarray(np.clip(cv2.resize(rgb, (1024, 1024), interpolation=cv2.INTER_AREA), 0, 255).astype(np.uint8)).save(out); print('gateway painted')
