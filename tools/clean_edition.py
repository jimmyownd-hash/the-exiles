#!/usr/bin/env python3
"""The edition for the public registry: clean_edition.py <mod folder> <version>. Takes the Heroes I music and sounds out of a
built copy of the mod: its maps play tracks of the game, its small sounds are made here from sine waves and noise, the
ending film is silent."""
import sys, os, re, glob, subprocess, wave, numpy as np
M, VER = sys.argv[1].rstrip('/') + '/', sys.argv[2]; SR = 22050
T = lambda s: np.arange(int(SR * s)) / SR
rng = np.random.default_rng(7)
def mix(n, *parts):
    o = np.zeros(int(SR * n))
    for at, x in parts: a = int(at * SR); x = x[:max(0, len(o) - a)]; o[a:a + len(x)] += x
    return o
def bell(f, s=2.5, v=1.0): t = T(s); return v * sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * d) for m, a, d in ((1, 1, 1.6), (2.01, .5, 2.4), (2.76, .35, 3.4), (5.4, .15, 6)))
def pluck(f, s=1.2, v=1.0): t = T(s); return v * sum(np.sin(2 * np.pi * f * k * t) / k ** 1.4 * np.exp(-t * (2.4 + k)) for k in range(1, 7))
def flute(f, s=.5, v=.6): t = T(s); e = np.minimum(1, np.minimum(t / .05, (s - t) / .08)); return v * e * (np.sin(2 * np.pi * f * t + .6 * np.sin(2 * np.pi * 5 * t)) + .2 * np.sin(4 * np.pi * f * t))
def low(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def wind(s, k=60, v=2.0): t = T(s); return v * low(rng.standard_normal(len(t)), k) * (.6 + .4 * np.sin(2 * np.pi * .35 * t)) * np.minimum(1, np.minimum(t / .5, (s - t) / .8))
def knock(f=140, s=.25, v=1.2): t = T(s); return v * (np.sin(2 * np.pi * f * t * np.exp(-t * 2)) * np.exp(-t * 18) + .4 * low(rng.standard_normal(len(t)), 6) * np.exp(-t * 40))
def clink(v=.5): return bell(1900, .5, v)
def water(s, v=1.0):
    o = low(rng.standard_normal(int(SR * s)), 9) * .35
    for _ in range(int(s * 14)): t = T(.09); f = rng.uniform(500, 1300); a = rng.integers(0, len(o) - len(t)); o[a:a + len(t)] += .5 * np.sin(2 * np.pi * (f + 2600 * t) * t) * np.exp(-t * 40)
    return v * o
def tune(notes, d, f): return [(k * d, f(n)) for k, n in enumerate(notes) if n]
C, D, E, F, G, A, B_, c, d_, e, g = 262, 294, 330, 349, 392, 440, 494, 523, 587, 659, 784
S = {'buoy': mix(4, (0, bell(620, 2, .8)), (1.4, bell(620, 2, .5)), (0, water(4, .5))), 'demon_cave': mix(4.4, (0, wind(4.4, 160, 5)), (.6, bell(98, 3.5, 1.0))), 'dwelling': mix(1.8, (0, knock()), (.28, knock()), (.7, knock(90, .5))),
     'faerie_ring': mix(4.6, *tune([e, g, 1047, g, e, d_, e, 1047], .28, lambda n: bell(n, 1.6, .5))), 'gazebo': mix(4, *tune([G, c, e, c, G, 0, E, G], .34, lambda n: pluck(n, 1.4, .7))), 'graveyard': mix(4.7, (0, wind(4.7, 110, 4)), (.4, bell(147, 4, .9)), (2.4, bell(139, 2.2, .7))),
     'map': mix(5, *tune([C, E, G, c, 0, G, c], .3, lambda n: pluck(n, 1.8, .8))), 'mine': mix(1.9, (0, clink(.9)), (.55, clink(.8)), (1.1, clink(.9)), (0, knock(80)), (.55, knock(80)), (1.1, knock(80))), 'nomads': mix(5, *tune([D, F, A, B_, A, F, E, D], .34, lambda n: flute(n, .32))),
     'obelisk': mix(2.5, (0, bell(196, 2.4, .8)), (.05, bell(294, 2.4, .5))), 'shrine': mix(4, (0, bell(392, 3, .6)), (.5, bell(494, 3, .5)), (1, bell(587, 3, .5))), 'spring': water(2), 'statue': mix(5, *tune([C, G, 0, c, 0, G], .5, lambda n: bell(n / 2, 2.6, .7))), 'stones': mix(2.3, (0, knock(60, .6, 1.4)), (.5, knock(52, .8, 1.4)), (0, wind(2.3, 40, 1.4))),
     'tavern': mix(6.4, *tune([G, c, c, e, d_, c, A, G, G, c, e, g, e, d_, c], .26, lambda n: pluck(n, 1.0, .8)), *[(k * .52, knock(100, .2, .6)) for k in range(8)]), 'treasure': mix(2.6, *[(k * .13, bell(1500 + 220 * (k * 7 % 5), .6, .35)) for k in range(11)], (1.5, bell(1047, 1.1, .6))),
     'victory': mix(5, *tune([G, G, G, c, 0, G, c, e, g], .24, lambda n: flute(n, .3, .7)), (2.2, flute(784, 1.6, .7)), (2.2, flute(523, 1.6, .5)), (2.2, flute(659, 1.6, .5))), 'wagons': mix(5, *[(k * .33, knock(75 + 12 * (k % 3), .22, .8)) for k in range(14)], (0, wind(5, 30, .8)))}
for f in glob.glob(M + 'assets/audio/the_exiles_h1_*.wav') + glob.glob(M + 'assets/music/*.mp3'): os.remove(f)
for n, x in S.items():
    x = x / np.abs(x).max() * .75; w = wave.open(M + f'assets/audio/the_exiles_fx_{n}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes()); w.close()
for n in ('knights', 'cave', 'fold', 'hide', 'stable'): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', M + 'assets/audio/the_exiles_fx_map.wav', '-ar', '44100', '-ac', '2', '-b:a', '128k', M + f'assets/music/the_exiles_{n}.mp3'], check=True)
def edit(p, *subs):
    s = open(M + p, encoding='utf-8').read()
    for a, b, k in subs: s, n = re.subn(a, b, s); assert n >= k, (p, a, n)
    open(M + p, 'w', encoding='utf-8').write(s)
edit('tables/sounds.yml', ('the_exiles_h1_', 'the_exiles_fx_', 18))
edit('tables/houses.yml', ('the_exiles_h1_', 'the_exiles_fx_', 1))
edit('tables/maps.yml', (r'music_track: 100101\b', 'music_track: 37', 1), (r'music_track: 100102\b', 'music_track: 43', 1), (r'music_track: 100103\b', 'music_track: 51', 1), (r'music_track: 100104\b', 'music_track: 44', 1), (r'music_track: 100105\b', 'music_track: 42', 1))
edit('tables/music.yml', ("description: 'Heroes I: .*", "description: 'A short chime (no map plays it; the number is kept for saves)'", 5)); edit('mod.yml', (r'(?m)^version: ".*"', f'version: "{VER}"', 1))
for v in glob.glob(M + 'assets/videos/*.ogv'): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-c', 'copy', '-an', '/tmp/silent.ogv'], check=True); os.replace('/tmp/silent.ogv', v)
import shutil
for f in glob.glob('/home/claude/exiles_build/listing_shots/*.png'): shutil.copy(f, M + 'listing/')
open(M + 'listing.yml', 'a', encoding='utf-8').write('gallery:\n' + ''.join(f'  - {{image: listing/{a}.png, caption: "{b}"}}\n' for a, b in (('camp', "The exiles' camp at the end of the first chapter"), ('goblins', 'A goblin chief keeps his distance behind a fence'), ('stable', "The Dragoons' stable, a guild hall in the hill"), ('town', 'Gateway, the town that keeps nobody\'s flag (chapter two)'), ('rosewood', 'The Rosewood'), ('reach', 'The White Reach, and a bell tower in the ice'), ('cloister', 'The Sunken Cloister, under the lake'), ('hoard', 'Three hundred years of wages'))))
left = [f for f in glob.glob(M + '**/*', recursive=True) if os.path.isfile(f) and re.search(r'(?i)h1_|heroes', os.path.basename(f))] ; txt = [f for f in glob.glob(M + '**/*.yml', recursive=True) + glob.glob(M + '**/*.lua', recursive=True) if re.search(r'h1_|10010[1-5]', open(f, encoding='utf-8').read())]
print('clean edition', VER, 'left:', left, txt)
