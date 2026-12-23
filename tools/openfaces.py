#!/usr/bin/env python3
"""openfaces.py export.json: borrowed houses that lack a wall. An upright opening is an edge with one face only, away from
the model's foot; and two bodies that stand in each other. Prints name, middle (cells), the length of open edge."""
import json, sys, math
from collections import Counter
d = json.load(open(sys.argv[1]))['map']; B = []
for b in d['bmodels']:
    V = [tuple(v.values()) if isinstance(v, dict) else tuple(v) for v in b['vertices']]; zl = min(v[2] for v in V) if V else 0; zh = max(v[2] for v in V) if V else 0
    P = [tuple(round(c / 4) for c in v[:3]) for v in V]; E = Counter(); seg = {}
    for f in b['faces']:
        ids = f.get('vertex_indices') or f.get('vertices') or f.get('vertex_ids'); ids = [i for i in ids]; n = f.get('vertex_count', len(ids)); ids = ids[:n]
        for a, c in zip(ids, ids[1:] + ids[:1]):
            if P[a] != P[c]: E[frozenset((P[a], P[c]))] += 1
    op = 0
    for e, n in E.items():
        if n == 1:
            a, c = e; z = min(a[2], c[2]) * 4
            if z > zl + 40: op += math.dist(a, c) * 4
    lo, hi = [min(v[k] for v in V) for k in range(3)], [max(v[k] for v in V) for k in range(3)]; B.append((b['name'], lo, hi, op, len(b['faces'])))
for n, lo, hi, op, k in sorted(B, key=lambda q: -q[3]):
    if k > 12 and op > 300: print('open %-18s (%.1f, %.1f) %5d of %d faces' % (n, ((lo[0] + hi[0]) / 2) / 512 + 64, 64 - ((lo[1] + hi[1]) / 2) / 512, op, k))
for i, a in enumerate(B):
    for b in B[i + 1:]:
        o = [min(a[2][k], b[2][k]) - max(a[1][k], b[1][k]) for k in range(3)]
        if min(o) > 60 and (a[4] > 12 or b[4] > 12): print('into', a[0], 'and', b[0], [round(v) for v in o], '(%.1f, %.1f)' % (a[1][0] / 512 + 64, 64 - a[1][1] / 512))
