#!/usr/bin/env python3
"""Where is the island empty? Reads the sketch (cells) and the exported map; lists the largest stretches of walkable
land with no content (monster, chest, sign, tent, talking object, entrance) within R cells, and the share of the
playable land that lies farther than R from anything.
Usage: audit.py sketch.yml export.json [R]"""
import sys, json, math, yaml
sk = yaml.safe_load(open(sys.argv[1])); R = float(sys.argv[3]) if len(sys.argv) > 3 else 9
d = json.load(open(sys.argv[2]))['map']['terrain']; N = d['width']; H = d['height_map']; sc = d['height_scale']
pts = []
def add(at):
    if at and len(at) >= 2: pts.append((float(at[0]), float(at[1])))
for s in sk.get('structures', []):
    k = s.get('kind')
    if s.get('hidden'): continue
    if k in ('chest', 'sign', 'tent', 'building', 'platform', 'trilithon') or s.get('effects') or s.get('title'):
        add(s.get('at'))
for a in sk.get('actors', []): add(a.get('at'))
for a in sk.get('areas', []):
    if a.get('kind') == 'encounter' and a.get('circle'): add(a['circle']['at'])
for p in sk.get('points', []): add(p.get('at'))
print('content points:', len(pts))
def h(x, y): return H[int(y) * N + int(x)] * sc
play = []
for y in range(20, 112):
    for x in range(20, 108):
        z = h(x, y)
        if 25 < z < 3000: play.append((x, y))
far = []
for (x, y) in play:
    dm = min(math.hypot(x - px, y - py) for px, py in pts)
    if dm > R: far.append((dm, x, y))
print('playable cells %d, farther than %g cells from anything: %d (%.0f%%)' % (len(play), R, len(far), 100.0 * len(far) / len(play)))
far.sort(reverse=True); chosen = []
for dm, x, y in far:
    if all(math.hypot(x - a, y - b) > R * 0.9 for _, a, b in chosen):
        chosen.append((dm, x, y))
    if len(chosen) >= 12: break
for dm, x, y in chosen:
    print('  empty %4.1f cells around (%d,%d) height %d' % (dm, x, y, h(x, y)))

# ---- hard checks: these stop the build
from collections import deque
C = N - 1
hh = lambda x, y: H[y * N + x] * sc
rng = [[0]*C for _ in range(C)]; mean = [[0]*C for _ in range(C)]
for y in range(C):
    for x in range(C):
        z = (hh(x, y), hh(x+1, y), hh(x, y+1), hh(x+1, y+1)); rng[y][x] = max(z)-min(z); mean[y][x] = sum(z)/4
can = lambda x, y, a, b: (rng[y][x] <= 512 and rng[b][a] <= 512) or mean[b][a] < mean[y][x] - 8
fwd = {(64, 29)}; q = deque([(64, 29)])
while q:
    x, y = q.popleft()
    for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
        a, b = x+dx, y+dy
        if 0 <= a < C and 0 <= b < C and (a, b) not in fwd and can(x, y, a, b): fwd.add((a, b)); q.append((a, b))
bad = 0
for s in sk.get('structures', []):
    if s.get('kind') == 'chest':
        x, y = int(s['at'][0]), int(s['at'][1])
        if not any((x+i, y+j) in fwd for i in (-1,0,1) for j in (-1,0,1)):
            print('AUDIT PROBLEM: chest not reachable:', s.get('id'), s['at']); bad += 1
carried = {a.get('carries') for a in sk.get('actors', []) if a.get('carries') and 14108 <= int(a['carries']) <= 14119}
need = {int(c['condition']['any'][0]['item']) for c in sk.get('structures', []) if c.get('id', '').startswith('thing:locked') and c.get('condition')}
for k in sorted(need - carried): print('AUDIT PROBLEM: no one carries key', k); bad += 1
for k in sorted(carried - need): print('AUDIT PROBLEM: key', k, 'opens nothing'); bad += 1
for a in sk.get('actors', []):
    x, y = int(a['at'][0]), int(a['at'][1])
    if a.get('hostile') and not a.get('hidden') and (x, y) not in fwd and not any((x+i, y+j) in fwd for i in (-1,0,1) for j in (-1,0,1)):
        print('AUDIT PROBLEM: monster on unreachable ground:', a.get('id'), a['at']); bad += 1
print('audit:', 'clean' if not bad else '%d problems' % bad)
sys.exit(1 if bad else 0)
