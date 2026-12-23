#!/usr/bin/env python3
"""The ground of the three countries, painted: paint_land.py <key> <map id> <materials dir> <minimap.png>. As
gate_materials.py does for Gateway; what goes where stands in studio/<key>/paint.py (weights W, layers, map colours)."""
import sys, os, yaml, numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); KEY, ID, D, OUT = sys.argv[1], sys.argv[2], sys.argv[3].rstrip('/') + '/', sys.argv[4]; DIR = f'{HERE}/studio/{KEY}'; sys.path.insert(0, DIR); import land
S = 2048; cfg = yaml.safe_load(open(D + ID + '.yml')); names = [l['name'] for l in cfg['layers']]; ch = np.concatenate([np.asarray(Image.open(D + f).convert('RGBA'), np.float32) / 255 for f in cfg['weights']], 2)
road = ch[..., names.index('road')] if 'road' in names else np.zeros((S, S), np.float32); H = land.build().astype(np.float32); up = lambda a, i=cv2.INTER_CUBIC: cv2.resize(np.asarray(a, np.float32), (S, S), interpolation=i)
def n(cell, seed): return up(land.noise(cell, seed, 5))
def fine(px, seed): g = np.random.default_rng(seed).random((S // px + 2, S // px + 2), np.float32); return cv2.resize(g, (S, S), interpolation=cv2.INTER_CUBIC) * 2 - 1
f = .5 * fine(28, 1) + .3 * fine(11, 2) + .2 * fine(5, 3); hh = up(H, cv2.INTER_LINEAR); gy, gx = np.gradient(H, 512); slope = up(np.hypot(gx, gy)); ss = land.ss
shore = np.asarray(Image.open(D + cfg['shore']['file']).convert('L').resize((S, S)), np.float32) - 128 if 'shore' in cfg else np.full((S, S), 127, np.float32)
tk = np.zeros((S, S), np.uint8)   # tracks without tiles of their own: a trodden band along the line
for r_ in yaml.safe_load(open(DIR + '/sketch.yml', encoding='utf-8'))['roads']:
    if r_.get('surface') != 'cobbles': cv2.polylines(tk, [np.round(np.array(land.curve(r_['line'], 4), np.float32) * 256).astype(np.int32)], False, 255, 9, cv2.LINE_AA, 4)
road = np.maximum(road, ss(.42, .62, cv2.GaussianBlur(tk, (0, 0), 3).astype(np.float32) / 255 * (1 + .35 * f) + .10 * f))
tr = np.zeros((S, S), np.uint8)
for g in yaml.safe_load(open(DIR + '/sketch.yml', encoding='utf-8'))['ground']:
    if g.get('notes', '').startswith('Trodden'): cv2.fillPoly(tr, [np.round(np.array(g['polygon'], np.float32) * 256).astype(np.int32)], 255, shift=4)
tr = ss(.35, .75, cv2.GaussianBlur(tr, (0, 0), 9).astype(np.float32) / 255 + .3 * f); rd = cv2.GaussianBlur(road, (0, 0), 14); verge = ss(.10, .34, rd + .1 * f)
def disc(x, y, r, soft=1.0): return 1 - ss(r - soft / 2, r + soft / 2, up(np.hypot(land.xx - x, land.yy - y), cv2.INTER_LINEAR) + .6 * f)
L = lambda name, lib, tint, rep, hc=.45, ns=1.2, cav=.4, mb=.15, mt=(1, 1, 1), cl=(.62, .84, 1.12), **k: dict(name=name, library=lib, tint=list(tint), repeat=rep, height_contrast=hc, normal_strength=ns, cavity=cav, macro_brightness=mb, macro_tint=list(mt), fringe=1.0, cliff_tint=list(cl), **k)
exec(open(DIR + '/paint.py', encoding='utf-8').read())   # W: ordered {name: 0..1}, later ones lie over earlier; LAYERS (same order, then cliff); MAPC; SLOPE; SHORE layer name or None
over = 1.0; A = {}
for k in reversed(list(W)): w_ = np.clip(W[k], 0, 1) * over; A[k] = w_; over = over - w_
A = np.stack([A[k] for k in W], 2); A[..., 0] += over; A /= np.maximum(A.sum(2, keepdims=True), 1e-4); m_ = len(W); assert m_ <= 7
B = np.round(A * 255).astype(np.int32); q = np.argmax(B, 2)[..., None]; np.put_along_axis(B, q, np.take_along_axis(B, q, 2) + 255 - B.sum(2, keepdims=True), 2); B = np.clip(B, 0, 255).astype(np.uint8); B8 = np.dstack([B, np.zeros((S, S, 8 - m_), np.uint8)])
Image.fromarray(B8[..., :4], 'RGBA').save(D + ID + '_weights0.png'); Image.fromarray(B8[..., 4:], 'RGBA').save(D + ID + '_weights1.png')
cfg['layers'] = LAYERS; cfg['layers'][-1].pop('cliff_tint', None); cfg['weighted_layers'] = m_; cfg['weights'] = [ID + '_weights0.png', ID + '_weights1.png']; cfg['slope'] = {'layer': m_, 'start': SLOPE[0], 'end': SLOPE[1]}
if 'shore' in cfg: cfg['shore']['layer'] = list(W).index(SHORE); cfg['shore']['beach_slope'] = .25
assert [l['name'] for l in LAYERS] == list(W) + ['cliff']
open(D + ID + '.yml', 'w').write("# Painted by tools/paint_land.py (weights and shore as in the game's own files).\n" + yaml.safe_dump(cfg, sort_keys=False, default_flow_style=None, width=140))
rgb = (B.astype(np.float32) / 255) @ np.array(MAPC, np.float32); st = ss(SLOPE[0] + .15, SLOPE[1] + .2, slope)[..., None]; rgb = rgb * (1 - st) + np.array(CLIFFC, np.float32) * st; rgb *= np.clip(1 - (up(gx) * .75 + up(gy) * .75) * .62, .45, 1.35)[..., None]; rgb[shore < 0] = np.array((58, 92, 116))
if 'EXTRA' in globals(): EXTRA(rgb)
Image.fromarray(np.clip(cv2.resize(rgb, (1024, 1024), interpolation=cv2.INTER_AREA), 0, 255).astype(np.uint8)).save(OUT); print(ID, 'painted')
