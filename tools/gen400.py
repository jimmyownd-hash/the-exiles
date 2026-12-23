"""After the build: the actor numbers of chapter 2's own kinds go into the map scripts. gen400.py <mod folder>"""
import re, sys, yaml
M = sys.argv[1].rstrip('/') + '/'
def actors(m):
    I = {}
    for a in yaml.safe_load(open(M + f'maps/{m}.scene.yml', encoding='utf-8'))['initial_state']['actors']: I.setdefault(a['monster_info_id'], a['actor_index'])
    return I
def put(script, a, b):
    t = open(M + 'scripts/' + script, encoding='utf-8').read(); assert t.count(a) == 1, (script, a); open(M + 'scripts/' + script, 'w', encoding='utf-8').write(t.replace(a, b))
g = actors('gateway'); r = actors('redgorge'); put('gate.lua', 'local KAREL, SUMP = 0, 0 -- actors', f'local KAREL, SUMP = {g[20530]}, {g[20542]}'); put('red.lua', 'local UDO = 0 -- actor', f'local UDO = {r[20539]}'); print('actors:', g[20530], g[20542], r[20539])
