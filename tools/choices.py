#!/usr/bin/env python3
"""Turns typed questions marked with a first answer "@" into choice boxes (one button an answer), so that a player who
cannot type Chinese in the game only clicks. The right answer carries a leading *. Usage: choices.py <map.lua> ..."""
import re, sys
S = r'"((?:[^"\\]|\\.)*)"'
def fix(m):
    ev, nxt, ask, answers = m.group(1), m.group(2), m.group(3), re.findall(S, m.group(4))
    if answers[0] != '@': return m.group(0)
    bad = '1' if nxt != '1' else '3'
    st = ', '.join('{Answer = "%s", Step = %s}' % (a.lstrip('*'), nxt if a.startswith('*') else bad) for a in answers[1:])
    return 'evt.AskChoiceWithAnswerSteps(%s, 1, "%s", {%s})' % (ev, ask, st)
for f in sys.argv[1:]:
    t = open(f, encoding='utf-8').read()
    n, k = re.subn(r'evt\.AskQuestion\((\d+), 1, 0, (\d+), ' + S + r', \{(.*?)\}\)', fix, t)
    def keep(m):
        return m.group(0).replace('Answer = "Yes"', 'Answer = "Keep the gold"').replace('Answer = "No"', 'Answer = "Give it to the camp folk"')
    n = re.sub(r'evt\.AskChoiceWithAnswerSteps\([^\n]*give it to the camp folk[^\n]*', keep, n)
    # The game looks a button up in its own catalogue only; tr() hands it the mod's words.
    n = re.sub(r'Answer = (' + S + ')', lambda m: 'Answer = tr(%s)' % m.group(1), n)
    # A way in opens its picture house first (port327.py: houses 2107-2110) instead of going straight down.
    if f.endswith('pillarpass.lua'):
        for h, at, m in ((2107, '-2368, 0, 1', 'shepherds_fold'), (2108, '160, 0, 1', 'dragoon_stable'),
                         (2109, '0, -144, 1', 'unsworn_hideout'), (2110, '192, 0, 1', 'foothillcave')):
            n, c = re.subn(r'evt\.MoveToMap\(%s, [^\n]*"%s\.blv"\)' % (at, m), 'evt.EnterHouse(%d)' % h, n)
            assert c >= 1, m
    open(f, 'w', encoding='utf-8').write(n); print(f.split('/')[-1], 'questions:', k)
