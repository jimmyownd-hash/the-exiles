#!/usr/bin/env python3
"""How each model of an outdoor map sits on the land: for every model, the land under its lowest faces' corners.
Reports gaps (model bottom over the land: a crack one sees through or catches on) and buried parts.
Usage: modelfit.py export.json"""
import json, sys
d = json.load(open(sys.argv[1]))['map']; t = d['terrain']; N = t['width']; H = t['height_map']; sc = t['height_scale']
def land(x, y):
    gx = x / 512 + 64; gy = 64 - y / 512
    i, j = int(gx), int(gy); fx, fy = gx - i, gy - j
    i = max(0, min(N - 2, i)); j = max(0, min(N - 2, j))
    h = lambda a, b: H[b * N + a] * sc
    return (h(i, j) * (1 - fx) * (1 - fy) + h(i + 1, j) * fx * (1 - fy) + h(i, j + 1) * (1 - fx) * fy + h(i + 1, j + 1) * fx * fy)
for m in d['bmodels']:
    v = m['vertices']; zmin = min(p[2] for p in v)
    low = [p for p in v if p[2] <= zmin + 40]
    diffs = [p[2] - land(p[0], p[1]) for p in low]
    gap = max(diffs); bur = min(diffs)
    flag = ''
    if gap > 40: flag += ' GAP'
    if bur < -120: flag += ' BURIED'
    print('%-28s bottom %5d  land-gap max %5d  min %5d%s' % (m['name'], zmin, gap, bur, flag))
