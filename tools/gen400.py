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
import json
for f, m in (('gate', 'gateway'), ('rose', 'rosewood'), ('white', 'whitereach'), ('red', 'redgorge'), ('cloister', 'sunken_cloister'), ('hoard', 'dragon_hoard')):
    h = json.load(open('studio/%s/host.json' % f)); a = yaml.safe_load(open(M + f'maps/{m}.scene.yml', encoding='utf-8'))['initial_state']['actors']; assert len(a) == h['count'], (m, len(a), h['count'])
    rows = []
    for k, mon, role, camp in h['roles']:
        assert str(a[k]['monster_info_id']) == str(mon) and a[k]['actor_index'] == k, (m, k, mon, a[k]['monster_info_id'])
        rows.append('{%d, "%s", %d%s}' % (k, role, camp, ', %d' % a[k]['monster_info_id'] if role == 'lookout' else ''))
    put(f + '.lua', 'local HOST = {} -- host', 'local HOST = {' + ', '.join(rows) + '}'); print(m, len(a), 'actors,', len(rows), 'with a part')
# ---- chapter 1: its bands keep their numbers and learn to fight together, by what they are; one singer and one leader a band
PART = {551: 'chanter', 606: 'chanter', 189: 'chanter', 612: 'chanter', 490: 'chanter', 552: 'captain', 573: 'captain', 630: 'captain', 638: 'soldier', 202: 'archer', 571: 'archer', 572: 'archer', 85: 'pack', 538: 'soldier', 637: 'soldier', 407: 'soldier',
        550: 'soldier', 539: 'shield', 629: 'shield', 188: 'caster', 611: 'caster', 614: 'caster', 182: 'shield', 181: 'soldier', 604: 'soldier', 605: 'soldier', 628: 'soldier', 613: 'soldier', 94: 'soldier'}
for f, m, bells in (('pass', 'pillarpass', (94, 82, 91)), ('hideout', 'unsworn_hideout', ()), ('stable', 'dragoon_stable', ()), ('fold', 'shepherds_fold', ())):
    a = yaml.safe_load(open(M + f'maps/{m}.scene.yml', encoding='utf-8'))['initial_state']['actors']; rows, had, camps = [], set(), {}
    for x in a:
        role = PART.get(x['monster_info_id']); g = x['group']
        if not role or not x['attributes'] & 524288: continue
        if g in bells and role == 'soldier' and (g, 'bell') not in had: role = 'lookout'; had.add((g, 'bell'))
        if role in ('chanter', 'captain'):
            if (g, role) in had: role = {'chanter': 'caster', 'captain': 'soldier'}[role]
            had.add((g, role))
        c = camps.setdefault(g, len(camps) + 1); assert c <= 20, (m, c); rows.append('{%d, "%s", %d%s}' % (x['actor_index'], role, c, ', %d' % x['monster_info_id'] if role == 'lookout' else ''))
    open(M + 'scripts/' + f + '.lua', 'a', encoding='utf-8').write('\n' + open('/tmp/host_%s.lua' % f, encoding='utf-8').read())
    put(f + '.lua', 'local HOST = {} -- host', 'local HOST = {' + ', '.join(rows) + '}'); print(m, len(a), 'actors,', len(rows), 'with a part')
open(M + 'scripts/cave.lua', 'a', encoding='utf-8').write('\nRegisterMapTimerEvent(5396, 30, function() if mod.get("fell", 0) == 0 then mod.set("fell", 1) end end)\n')
