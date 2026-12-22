#!/usr/bin/env bash
# cooks art/props/*.glb into art/props_cooked/the_exiles/{assets,cooked} (run after tools/props.py)
set -e; cd "$(dirname "$0")/.."; m=$PWD/art/props_cooked/the_exiles; mkdir -p $m
printf 'format: 2\nid: the_exiles\nname: x\nversion: "0.1.0"\napi: "1.0"\nsave_schema: 1\nauthor: jimmy\ndescription: x\nworlds: [mm6]\n' > $m/mod.yml
cd /home/claude/oy327
for f in ${@:-/home/claude/exiles_build/art/props/*.glb}; do python3 tools/install_model.py --mod $m $f --decoration --cooker build-game/game/openyamm_model_texture_cook > /tmp/ck.log 2>&1 || { echo "FAIL $f"; tail -4 /tmp/ck.log; }; done
