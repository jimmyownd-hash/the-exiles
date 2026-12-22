#!/usr/bin/env python3
"""The five leaders of Pillar Pass become the mod's own kinds: leaders.py <sketch.yml>. Run after the mod's monster rows are
staged (the first build knows only the game's kinds). Each is found by the key it carries."""
import re, sys
KIND = {14108: (272, 20515), 14109: (95, 20518), 14110: (603, 20521), 14111: (572, 20524), 14112: (189, 20527)}
f = sys.argv[1]; s = open(f, encoding='utf-8').read(); n = 0
blocks = re.split(r'(?m)^(?=- id: )', s)
for i, b in enumerate(blocks):
    m = re.search(r'(?m)^  carries: (\d+)$', b)
    if m and int(m[1]) in KIND and b.startswith('- id: actor:'):
        old, new = KIND[int(m[1])]
        if re.search(r"(?m)^  monster: '?%d'?$" % new, b): n += 1; continue
        b, k = re.subn(r"(?m)^  monster: '?%d'?$" % old, "  monster: '%d'" % new, b); assert k == 1, b; blocks[i] = b; n += 1
assert n == 5, n
s = ''.join(blocks)
row = 'relations:\n- {of: [%s], toward: party, relation: hostile}\n' % ', '.join(str(k) for _, k in KIND.values() if k != 20521)   # Black Wren can give up: her own flag decides
if 'relations:' not in s: s = s.rstrip('\n') + '\n' + row
# things the game draws only indoors: our own rows of them (port332.py)
OUT = {'floursac': 'sack', 'Bucket': 'bucket', 'bucket': 'bucket', 'bag_A': 'bag', 'bag01': 'pouch', 'cauld00': 'stewpot', 'trasheap': 'rubbish'}
s, k = re.subn(r"decoration: '?(%s)'?(?=[,}\n])" % '|'.join(OUT), lambda m: 'decoration: the_exiles_' + OUT[m[1]], s); print('outdoor sacks and buckets:', k)
# our own models of the wilds (wilds91.py)
s, k = re.subn(r"(?m)^(- id: thing:w_(\w+?)_\d+\n(?:  .*\n)*?  decoration: )rock12$", lambda m: m[1] + 'the_exiles_' + m[2], s); print('wild things:', k)
s, k2 = re.subn(r"(?m)^(- id: thing:w_hullribs_9\n(?:  .*\n)*?  decoration: )\S+$", r"\1the_exiles_hullribs", s); assert k2 == 1
for a, b in (('mine_ore_site', 'pithead'), ('mine_saw_site', 'sawbuck'), ('mine_sul_site', 'ventcone')) + tuple(('mine_sul_p%d' % i, 'crust') for i in range(1, 5)):
    s, k3 = re.subn(r"(?m)^(- id: thing:%s\n(?:  .*\n)*?  decoration: )\S+$" % a, r"\1the_exiles_" + b, s); assert k3 == 1, a
s, k4 = re.subn(r"(?m)^(- (?=(?:.*\n)(?:  .*\n)*?  notes: '?becomes (\d+))id: item:\w+\n(?:  .*\n)*?  item: )1437$", lambda m: m[1] + m[2], s); print('small finds:', k4); assert k4 > 20, k4
open(f, 'w', encoding='utf-8').write(s); print('leaders:', n)
