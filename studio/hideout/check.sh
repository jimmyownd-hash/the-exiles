#!/usr/bin/env bash
cd /home/claude/oy327
./openyamm-studio/build/oymap fmt /home/claude/exiles_build/studio/hideout >/dev/null 2>&1
./openyamm-studio/build/oymap validate /home/claude/exiles_build/studio/hideout --assets assets_dev 2>&1 | python3 -c "
import sys,re,yaml
ids=[o['id'] for o in yaml.safe_load(open('/home/claude/exiles_build/studio/hideout/rooms.yml'))['openings']]
for l in sys.stdin:
    m=re.match(r'rooms.yml: openings\[(\d+)\]',l)
    print((ids[int(m.group(1))]+' ' if m else '')+l.strip()[:230])
"
