#!/bin/bash
# chk.sh <project>: write, format and validate one of the guild dungeons
cd /home/claude/exiles_build/studio/$1 && python3 gen.py || exit 1
cd /home/claude/oy327 && openyamm-studio/build/oymap fmt /home/claude/exiles_build/studio/$1 >/dev/null; openyamm-studio/build/oymap validate /home/claude/exiles_build/studio/$1 --assets assets_dev 2>&1 | head -${2:-30}
