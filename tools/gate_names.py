"""The second build of Gateway: our own models get their names (they stood in as rock12). gate_names.py <sketch.yml>"""
import re, sys
f = sys.argv[1]; s = open(f, encoding='utf-8').read()
s, k = re.subn(r"(?m)^(- id: thing:w_(\w+?)_\d+\n(?:  .*\n)*?  decoration: )rock12$", lambda m: m[1] + 'the_exiles_' + m[2], s); assert k > 10, k
OUT = {'floursac': 'sack', 'Bucket': 'bucket', 'bucket': 'bucket', 'bag_A': 'bag', 'bag01': 'pouch', 'cauld00': 'stewpot', 'trasheap': 'rubbish'}
s, j = re.subn(r"decoration: '?(%s)'?(?=[,}\n])" % '|'.join(OUT), lambda m: 'decoration: the_exiles_' + OUT[m[1]], s)
open(f, 'w', encoding='utf-8').write(s); print('own models', k, j)
