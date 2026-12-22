#!/bin/bash
cd /home/claude/exiles_build/studio/$1 && { [ -f gen_sketch.py ] && python3 gen_sketch.py sketch.yml; [ -f gen_cave.py ] && python3 gen_cave.py; true; } && cd /home/claude/pjasicek/openyamm && openyamm-studio/build/oymap validate /home/claude/exiles_build/studio/$1 --assets assets_dev ${2:+--mount $2} 2>&1 | grep -v "tier x4" | cut -c1-${W:-600} | head -${N:-40}
