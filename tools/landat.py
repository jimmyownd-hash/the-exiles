#!/usr/bin/env python3
"""landat.py export.json x,y [x,y ...]: land height and the rise across a cell round each point (cells)."""
import json, sys
d = json.load(open(sys.argv[1]))['map']; t = d['terrain']; N = 128; H = t['height_map']
def land(gx, gy):
    i, j = int(gx), int(gy); fx, fy = gx - i, gy - j; h = lambda a, b: H[b * N + a] * 32
    return h(i, j) * (1 - fx) * (1 - fy) + h(i + 1, j) * fx * (1 - fy) + h(i, j + 1) * (1 - fx) * fy + h(i + 1, j + 1) * fx * fy
for a in sys.argv[2:]:
    x, y = map(float, a.split(','))
    zs = [land(x + dx, y + dy) for dx in (-0.6, 0, 0.6) for dy in (-0.6, 0, 0.6)]
    print('%s land %d rise %d' % (a, land(x, y), max(zs) - min(zs)))
