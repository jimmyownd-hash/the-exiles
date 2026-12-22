#!/usr/bin/env python3
"""Copies studio/*/bake/ into the mod's maps/, each only when it was baked from the very map the mod ships.

A bake of other geometry is left out (the game would refuse an outdoor map with one), so the map plays with live light
until tools/bake.py runs again. python3 tools/put_bakes.py <mod>"""
import shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]; CORE = Path('/home/claude/oy327'); sys.path.insert(0, str(CORE / 'tools'))
from package_runtime_assets import lighting_dependencies
sys.path.insert(0, str(CORE / 'tools/lighting'))
from stale_bakes import source_hash
maps = Path(sys.argv[1]) / 'maps'; bad = 0
for light in sorted(HERE.glob('studio/*/bake/*.lighting')):
    deps = {Path(n).name: h for n, h in lighting_dependencies(light)}; stem = light.stem
    geo = next(n for n in deps if n in (stem + '.blv', stem + '.odm'))
    if source_hash(maps / geo, {}) != deps[geo]:
        print('!!! STALE BAKE', stem, '- run tools/bake.py stage; tools/bake.py', light.parent.parent.name); bad += 1; continue
    if source_hash(maps / (stem + '.scene.yml'), {}) != deps[stem + '.scene.yml']: print('note: the scene of', stem, 'changed since its bake')
    for f in light.parent.iterdir():
        if f.suffix in ('.lighting', '.lamps', '.landshade'):   # the recipe (.bake.json) stays here: no file type of a mod
            shutil.copyfile(f, maps / f.name)
    print('light:', stem)
sys.exit(0)
