#!/usr/bin/env python3
"""The game as the baker calls it, with one change to an exported indoor scene: every light is moved clear of the walls,
beams and ceilings it was set against (CLEAR units), for the bake only. The game's own lights pass through geometry, a
baked one does not: a torch 12 units from its wall or a lamp in a beam would bake dark and speckled."""
import json, os, subprocess, sys
CLEAR = 44
rc = subprocess.call(['/home/claude/oy327/build-game/game/openyamm'] + sys.argv[1:])
if rc or '--headless-export-indoor-bake-scene' not in sys.argv: sys.exit(rc)
import bpy  # noqa: F401  (mathutils comes with it)
from mathutils import Vector
from mathutils.bvhtree import BVHTree
d = json.load(open(sys.argv[-1])); v, q, fs = [], [], [f for f in d['faces'] if f['visible']]
for f in fs: q.append(list(range(len(v), len(v) + len(f['points'])))); v += [Vector(p) for p in f['points']]
tree = BVHTree.FromPolygons(v, q); moved = 0
own = json.loads(os.environ.get('BAKE_MOVE', '{}'))     # the profile's move_lights
for i, l in enumerate(d['lights']):
    if str(i) in own: l['position'] = own[str(i)]
    p = o = Vector(l['position'])
    for _ in range(3):                                 # in the rock or in a beam: out through the nearest face
        co, n, i, dist = tree.find_nearest(p); pn = fs[i]['plane_normal']; n = Vector(pn).normalized() if pn else n
        if (p - co).dot(n) >= 1: break
        p = co + n * CLEAR
    for _ in range(12):
        push = Vector((0, 0, 0))
        for co, n, i, dist in tree.find_nearest_range(p, CLEAR - .5):
            pn = fs[i]['plane_normal']; n = Vector(pn).normalized() if pn else n
            side = (p - co).dot(n)
            if side < -2: continue                     # the back of a face: another room's
            away = (p - co).normalized() if dist > 1 else n
            push += away * (CLEAR - dist)
        if push.length < 1: break
        p = p + push * .5
    if (p - o).length > 1: l['position'] = [round(c, 2) for c in p]; moved += 1
json.dump(d, open(sys.argv[-1], 'w')); print('lights moved clear of walls:', moved, 'of', len(d['lights']), file=sys.stderr)
