#!/usr/bin/env python3
"""The edition for the public registry: clean_edition.py <mod folder> <version>. Since 1.1.0 the mod's music and sounds are free
to share (art/audio), so this only adds the pictures of the listing and checks that nothing of Heroes I is left."""
import sys, os, re, glob, shutil
M, VER = sys.argv[1].rstrip('/') + '/', sys.argv[2]
assert f'version: "{VER}"' in open(M + 'mod.yml', encoding='utf-8').read(), 'version'
for f in glob.glob('/home/claude/exiles_build/listing_shots/*.png'): shutil.copy(f, M + 'listing/')
open(M + 'listing.yml', 'a', encoding='utf-8').write('gallery:\n' + ''.join(f'  - {{image: listing/{a}.png, caption: "{b}"}}\n' for a, b in (('camp', "The exiles' camp at the end of the first chapter"), ('goblins', 'A goblin chief keeps his distance behind a fence'), ('stable', "The Dragoons' stable, a guild hall in the hill"), ('town', 'Gateway, the town that keeps nobody\'s flag (chapter two)'), ('rosewood', 'The Rosewood'), ('reach', 'The White Reach, and a bell tower in the ice'), ('cloister', 'The Sunken Cloister, under the lake'), ('hoard', 'Three hundred years of wages'))))
left = [f for f in glob.glob(M + '**/*', recursive=True) if os.path.isfile(f) and re.search(r'(?i)h1_|heroes_?1', os.path.basename(f))]; txt = [f for f in glob.glob(M + '**/*.yml', recursive=True) + glob.glob(M + '**/*.lua', recursive=True) if re.search(r'exiles_h1_|Heroes I:', open(f, encoding='utf-8').read())]
assert not left and not txt, (left, txt); print('clean edition', VER)
