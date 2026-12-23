# The outdoor map's minimap and journal map picture, drawn from the built map: the terrain material weights for
# colour, the shore distance for water, the heights for hill shading. Usage: minimap.py <export.json> <materials dir> <out.png>
import json, sys
import numpy as np
from PIL import Image
exp, mats, out = sys.argv[1:4]; stem = out.rsplit('the_exiles_', 1)[1][:-4]
t = json.load(open(exp))['map']['terrain']
H = np.array(t['height_map'], dtype=float).reshape(128, 128) * t['height_scale']
N = 1024
Hs = np.asarray(Image.fromarray(H.astype(np.float32), mode='F').resize((N, N), Image.BICUBIC))
gy, gx = np.gradient(Hs, 512 * 128 / N)
az, alt = np.radians(315), np.radians(40)
slope = np.pi / 2 - np.arctan(np.hypot(gx, gy) * 1.6); aspect = np.arctan2(-gx, gy)
shade = np.clip(0.55 + 0.6 * (np.sin(alt) * np.sin(slope) + np.cos(alt) * np.cos(slope) * np.cos(az - aspect)), 0.35, 1.25)
w = np.stack([np.asarray(c.resize((N, N), Image.BILINEAR), dtype=float) for c in Image.open(f'{mats}/{stem}_weights0.png').convert('RGBA').split()], axis=2) / 255  # per channel: RGBA resize premultiplies alpha
cols = np.array([[86, 118, 50], [118, 88, 60], [160, 128, 84], [186, 166, 118]], dtype=float)  # grass dirt desert sand
tot = w.sum(axis=2, keepdims=True); tot[tot == 0] = 1
rgb = (w @ cols) / tot
rgb = rgb * shade[..., None]
shore = np.asarray(Image.open(f'{mats}/{stem}_shore.png').convert('L').resize((N, N), Image.BILINEAR), dtype=float)
water = shore < 128
depth = np.clip((128 - shore) / 40, 0, 1)[..., None]
sea = np.array([52, 92, 140]) * (1 - 0.35 * depth) + np.array([20, 40, 80]) * 0.35 * depth
rgb = np.where(water[..., None], sea, rgb)
Image.fromarray(np.clip(np.nan_to_num(rgb), 0, 255).astype(np.uint8)).save(out)
print('wrote', out)
