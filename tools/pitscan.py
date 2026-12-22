#!/usr/bin/env python3
"""Scan an outdoor map (oymap export JSON) for places the party can fall into and not climb out of.
Rule from the game (OutdoorGeometryUtils.cpp): a terrain cell is too steep when its 4 corners differ by more than 512.
The party walks between level cells, and can drop or slide from a cell into a lower neighbour, never climb a steep one.
Usage: pitscan.py export.json start_gx start_gy [out.png]"""
import json, sys
from collections import deque
d = json.load(open(sys.argv[1]))['map']; t = d['terrain']
N = t['width']; H = t['height_map']; sc = t['height_scale']
tiles = t['tile_map']
sx, sy = int(sys.argv[2]), int(sys.argv[3])
def h(x, y): return H[y * N + x] * sc
C = N - 1
rng = [[0]*C for _ in range(C)]; mean = [[0]*C for _ in range(C)]
for y in range(C):
    for x in range(C):
        z = (h(x,y), h(x+1,y), h(x,y+1), h(x+1,y+1))
        rng[y][x] = max(z) - min(z); mean[y][x] = sum(z)/4
# water: tile ids of the water family (tile_map values >= 90 are set-local; the lowest lookup is water in MM6 maps)
water = set()
lookup = d.get('tile_set_lookup') or []
for y in range(C):
    for x in range(C):
        tv = tiles[y*N+x]
        if tv < 90 and tv >= 0 and False: pass
flat = lambda x,y: rng[y][x] <= 512
def nbrs(x,y):
    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
        a,b=x+dx,y+dy
        if 0<=a<C and 0<=b<C: yield a,b
def can(x,y,a,b):
    if flat(x,y) and flat(a,b): return True
    return mean[b][a] < mean[y][x] - 8   # drop or slide down
fwd=set([(sx,sy)]); q=deque([(sx,sy)])
while q:
    x,y=q.popleft()
    for a,b in nbrs(x,y):
        if (a,b) not in fwd and can(x,y,a,b): fwd.add((a,b)); q.append((a,b))
back=set([(sx,sy)]); q=deque([(sx,sy)])
while q:
    a,b=q.popleft()
    for x,y in nbrs(a,b):
        if (x,y) not in back and can(x,y,a,b): back.add((x,y)); q.append((x,y))
traps = fwd - back
# group traps
seen=set(); groups=[]
for c in sorted(traps):
    if c in seen: continue
    g=[]; q=deque([c]); seen.add(c)
    while q:
        p=q.popleft(); g.append(p)
        for n in nbrs(*p):
            if n in traps and n not in seen: seen.add(n); q.append(n)
    groups.append(g)
groups.sort(key=len, reverse=True)
print(f'reachable {len(fwd)} cells, can return from {len(fwd & back)}, trapped {len(traps)} in {len(groups)} places')
for g in groups[:40]:
    xs=[p[0] for p in g]; ys=[p[1] for p in g]
    cx,cy=sum(xs)/len(xs),sum(ys)/len(ys)
    print(f'  {len(g):4d} cells around cell ({cx:.0f},{cy:.0f}) world ({(cx-63.5)*512:.0f},{(63.5-cy)*512:.0f}) floor {min(mean[p[1]][p[0]] for p in g):.0f}')
if len(sys.argv)>4:
    from PIL import Image
    im=Image.new('RGB',(C,C))
    for y in range(C):
        for x in range(C):
            v=int(min(255,mean[y][x]/24))
            col=(v,v,v) if flat(x,y) else (v//2,v//2,v)
            if (x,y) in traps: col=(255,0,0)
            elif (x,y) not in fwd: col=(col[0]//3,col[1]//3,col[2]//3+40)
            im.putpixel((x,y),col)
    im.putpixel((sx,sy),(0,255,0))
    im.resize((C*5,C*5),Image.NEAREST).save(sys.argv[4])
