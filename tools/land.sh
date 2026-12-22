#!/bin/bash
# land.sh <project dir> <out dir> [views...]: build, render plan, export, 3D views
set -e
OYR=/home/claude/pjasicek/openyamm; OY=$OYR/openyamm-studio/build/oymap
P=$1; O=$2; shift 2; mkdir -p $O
cd $OYR
$OY validate $P --assets assets_dev 2>&1 | grep -v "tier x4" | tail -${TAILN:-12}
$OY build $P --assets assets_dev --out $O/build 2>&1 | grep -v "tier x4\|not built yet" | tail -${TAILN:-12}
STEM=$(sed -n 's/^id:[[:space:]]*//p' $P/project.yml | head -1)
$OY render $P --assets assets_dev --out $O/plan.png --view plan --size 768 2>&1 | grep -v 'tier x4' | tail -1
$OY export $O/build/$STEM.odm --world mm6 --assets assets_dev --out $O/export.json | tail -1
python3 /home/claude/exiles_build/tools/view.py $O/export.json $O/plan.png $O/view.png "$@"
