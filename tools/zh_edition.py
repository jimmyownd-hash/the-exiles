#!/usr/bin/env python3
"""The Chinese edition: zh_edition.py <mods folder> <out folder>. OpenYAMM 3.29 looks some of a mod's words up only in the
game's own catalogue, never in the mod's (names over monsters, hints of decorations), so there they
stay English whatever mod.po says. The edition writes those words in Chinese into the tables themselves. Same mod, same
version, same numbers: a save goes on in either."""
import re, shutil, sys
from pathlib import Path
import yaml
src, out = map(Path, sys.argv[1:3]); shutil.rmtree(out, ignore_errors=True); shutil.copytree(src, out, symlinks=True)
M = out / 'the_exiles'; po = (M / 'languages/zh-cn/text/mod.po').read_text(encoding='utf-8')
un = lambda s: s.replace('\\"', '"').replace('\\n', '\n').replace('\\\\', '\\')
ZH = {un(a): un(b) for a, b in re.findall(r'^msgid "(.*)"\nmsgstr "(.*)"$', po, re.M) if a}
n = 0
def tab(name, *fields):
    global n
    f = M / name; rows = yaml.safe_load(f.read_text(encoding='utf-8')); lst = rows
    for r in lst:
        for k in fields:
            if r.get(k): r[k] = ZH[r[k]]; n += 1
    f.write_text(yaml.safe_dump(rows, allow_unicode=True, sort_keys=False, width=1000), encoding='utf-8')
tab('tables/placed_monster_names.yml', 'name'); tab('tables/monster_stats.yml', 'name'); tab('tables/decorations.yml', 'hint'); tab('maps/outd3.yml', 'hint')
print('Chinese edition:', n, 'words written into tables')
