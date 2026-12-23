#!/usr/bin/env bash
# Builds the whole mod into out/mods/the_exiles (OpenYAMM 3.27 content mod, format 2):
# 1. tables (gen*.py, then port327.py), 2. the mod's records staged into a mount (oymap mod stage), 3. the two maps
# built by Map Studio against that mount (the Spider Mother's name), 4. the zh-cn catalogue from `oymap mod pot`.
# Run: bash tools/make_mod.sh
set -euo pipefail
cd "$(dirname "$0")/.."
core=/home/claude/oy327; oy=$core/openyamm-studio/build/oymap; mod=out/mods/the_exiles; here=$PWD
stash=/tmp/exiles_tex; if [ -d $mod/cooked ]; then rm -rf $stash; mkdir -p $stash; cp -rp $mod/assets/textures_x4 $stash/; cp -rp $mod/cooked $stash/; fi
rm -rf $mod; python3 gen.py $mod >/dev/null; python3 gen_camp.py; python3 gen_opening.py; python3 gen_ch1end.py; python3 gen_stories.py; python3 gen_guild.py
mkdir -p $mod/maps $mod/rendering
printf '# The sky theme of the mod'"'"'s outdoor map (format of Bloodmoon Isle'"'"'s rendering/sky.yml).\nversion: 1\nmaps:\n  pillarpass.odm: tropical\n  gateway.odm: misty\n  rosewood.odm: lush\n  whitereach.odm: frozen\n  redgorge.odm: arid\n' > $mod/rendering/sky.yml
rm -f $mod/scripts/pillarpass.lua
printf "format: 1\nenabled: [the_exiles]\n" > out/mods/enabled.yml
# The mod's own face textures (signs, painted doors, portraits): drawn or taken from art/textures, cooked for desktop and
# mobile, and seen by the Studio through a mount that only names the mod.
mkdir -p $mod/assets; [ -d /tmp/exiles_tex ] && cp -rp /tmp/exiles_tex/textures_x4 $mod/assets/ && cp -rp /tmp/exiles_tex/cooked $mod/
rm -rf $mod/cooked/android/assets/icons_x2   # the loading pictures come back with port330.py
python3 tools/make_textures.py $mod/assets/textures_x4
(cd $core && python3 tools/cook_mod.py $here/$mod --cooker build-game/game/openyamm_model_texture_cook | tail -1)
rm -rf /tmp/exiles_texmount; mkdir -p /tmp/exiles_texmount; t=/tmp/exiles_texmod/the_exiles; rm -rf $t; mkdir -p $t; cp -rp $mod/assets $t/
printf 'format: 2\nid: the_exiles\nname: The Exiles\nversion: "0.1.0"\napi: "1.0"\nsave_schema: 1\nauthor: jimmy\ndescription: faces\nworlds: [mm6]\n' > $t/mod.yml
printf 'mods:\n  - %s\n' $t > /tmp/exiles_texmount/staged_mods.yml
# Road beds follow the land as built without roads (things.py reads /tmp/pp_land.json): build the land once first.
rm -rf /tmp/landpass && mkdir -p /tmp/landpass && cp studio/pass/{project,plan,atmosphere,ids.lock}.yml /tmp/landpass/; cp studio/pass/*.glb /tmp/landpass/ 2>/dev/null || true
(cd studio/pass && NO_ROADS=1 python3 gen_sketch.py /tmp/landpass/sketch.yml >/dev/null)
(cd $core && $oy build /tmp/landpass --assets assets_dev --mount /tmp/exiles_texmount --out /tmp/landpass_build >/dev/null && $oy export /tmp/landpass_build/pillarpass.odm --out /tmp/pp_land.json >/dev/null)
for p in hideout stable fold cloister hoard; do (cd studio/$p && HIDE_NOKEY=1 python3 gen.py >/dev/null); done; HIDE_NOKEY=1 python3 studio/cave/dress.py
for p in pass cave; do [ -f studio/$p/gen_sketch.py ] && (cd studio/$p && python3 gen_sketch.py >/dev/null); done; for p in gate rose white red; do (cd studio/$p && NO_HOUSES=1 python3 gen_sketch.py >/dev/null); done
# Map strings need the built map scripts: build once without the mount, take the strings, then port.
build() { for p in pass cave hideout stable fold gate rose white red cloister hoard; do
  dir=$here/studio/$p; id=$(sed -n 's/^id:[[:space:]]*//p' $dir/project.yml)
  (cd $core && $oy validate $dir --assets assets_dev $1 && $oy build $dir --assets assets_dev $1 --out /tmp/exiles_build/$id) | tail -1
done; }
# the ways in, set on the ground the landpass measured
python3 tools/entrance_models.py /tmp/pp_land.json
build "--mount /tmp/exiles_texmount"
for f in /tmp/exiles_build/pillarpass/pillarpass.{odm,scene.yml,lua} /tmp/exiles_build/foothillcave/foothillcave.{blv,scene.yml,lua} /tmp/exiles_build/{unsworn_hideout/unsworn_hideout,dragoon_stable/dragoon_stable,shepherds_fold/shepherds_fold,sunken_cloister/sunken_cloister,dragon_hoard/dragon_hoard}.{blv,scene.yml,lua} /tmp/exiles_build/{gateway/gateway,rosewood/rosewood,whitereach/whitereach,redgorge/redgorge}.{odm,scene.yml,lua}; do cp $f $mod/maps/; done
python3 tools/choices.py $mod/maps/*.lua
python3 gen_mapstr.py
python3 port327.py
rm -rf /tmp/exiles_mount; (cd $core && $oy mod stage $here/$mod --assets assets_dev --mount /tmp/exiles_mount --mods $here/out/mods | tail -1)
for p in hideout stable fold cloister hoard; do (cd studio/$p && python3 gen.py >/dev/null); done; python3 studio/cave/dress.py
python3 tools/leaders.py studio/pass/sketch.yml
for p in gate rose white red; do (cd studio/$p && python3 gen_sketch.py >/dev/null); python3 tools/gate_names.py studio/$p/sketch.yml; done
build "--mount /tmp/exiles_mount"
# The outdoor map's terrain material file (the game needs it to draw the land), as Bloodmoon Isle's pack.sh makes it.
(cd $core && $oy install $here/studio/pass --build /tmp/exiles_build/pillarpass --mount /tmp/exiles_mount --assets assets_dev >/dev/null \
  && python3 openyamm-studio/calibration/outdoor_materials.py $here/studio/pass --mount /tmp/exiles_mount --build /tmp/exiles_build/pillarpass | tail -1)
mkdir -p $mod/assets/terrain_materials
cp /tmp/exiles_mount/worlds/mm6/terrain_materials/pillarpass* $mod/assets/terrain_materials/
(cd $core && $oy install $here/studio/gate --build /tmp/exiles_build/gateway --mount /tmp/exiles_mount --assets assets_dev >/dev/null \
  && python3 openyamm-studio/calibration/outdoor_materials.py $here/studio/gate --mount /tmp/exiles_mount --build /tmp/exiles_build/gateway | tail -1)
cp /tmp/exiles_mount/worlds/mm6/terrain_materials/gateway* $mod/assets/terrain_materials/
$oy export /tmp/exiles_build/gateway/gateway.odm --out /tmp/pg.json >/dev/null
for q in rose:rosewood white:whitereach red:redgorge; do k=${q%%:*}; i=${q##*:}
  (cd $core && $oy install $here/studio/$k --build /tmp/exiles_build/$i --mount /tmp/exiles_mount --assets assets_dev >/dev/null && python3 openyamm-studio/calibration/outdoor_materials.py $here/studio/$k --mount /tmp/exiles_mount --build /tmp/exiles_build/$i | tail -1)
  cp /tmp/exiles_mount/worlds/mm6/terrain_materials/$i* $mod/assets/terrain_materials/; $oy export /tmp/exiles_build/$i/$i.odm --out /tmp/p_$k.json >/dev/null
done
# The minimap and journal map picture (the game's own maps have one; a new map otherwise shows black).
$oy export /tmp/exiles_build/pillarpass/pillarpass.odm --out /tmp/pp.json >/dev/null
mkdir -p $mod/assets/icons_x2
# (own NPC portraits are not shipped: the engine wants icons named for the mod, and finds NPC faces as npc<number>)
python3 tools/portraits.py art/portraits $mod/assets/icons_x2
python3 tools/pitscan.py /tmp/pp.json 64 29
python3 tools/audit.py studio/pass/sketch.yml /tmp/pp.json 9 || echo "!!! AUDIT FAILED"
python3 tools/minimap.py /tmp/pp.json /tmp/exiles_mount/worlds/mm6/terrain_materials $mod/assets/icons_x2/the_exiles_pillarpass.png
python3 tools/gate_materials.py $mod/assets/terrain_materials studio/gate/sketch.yml $mod/assets/icons_x2/the_exiles_gateway.png
python3 tools/pitscan.py /tmp/pg.json 105 92 || true
for q in rose:rosewood white:whitereach red:redgorge; do python3 tools/paint_land.py ${q%%:*} ${q##*:} $mod/assets/terrain_materials $mod/assets/icons_x2/the_exiles_${q##*:}.png; done
for f in /tmp/exiles_build/pillarpass/pillarpass.{odm,scene.yml,lua} /tmp/exiles_build/foothillcave/foothillcave.{blv,scene.yml,lua} /tmp/exiles_build/{unsworn_hideout/unsworn_hideout,dragoon_stable/dragoon_stable,shepherds_fold/shepherds_fold,sunken_cloister/sunken_cloister,dragon_hoard/dragon_hoard}.{blv,scene.yml,lua} /tmp/exiles_build/{gateway/gateway,rosewood/rosewood,whitereach/whitereach,redgorge/redgorge}.{odm,scene.yml,lua}; do cp $f $mod/maps/; done
python3 tools/choices.py $mod/maps/*.lua
# the five stronghold leaders keep a name of their own (placed_monster_names 2102-2106); outdoor sketches cannot name an actor
python3 - $mod/maps/pillarpass.scene.yml <<'PY'
import re, sys
f = sys.argv[1]; s = open(f, encoding='utf-8').read()
for item, num in {14108: 2102, 14109: 2103, 14110: 2104, 14111: 2105, 14112: 2106}.items():
    pat = re.compile(r'(carried_item_id: %d\n(?:      .*\n)*?      unique_name_index: )0' % item)
    s, n = pat.subn(r'\g<1>%d' % num, s, count=1); assert n == 1, item
open(f, 'w', encoding='utf-8').write(s); print('named leaders: 5')
PY
python3 tools/gen329.py $mod
python3 tools/gen400.py $mod
(cd $core && $oy mod pot $here/$mod --assets assets_dev --mods $here/out/mods --out /tmp/ex.pot >/dev/null)
grep -q "^minimap_texture:" $mod/maps/pillarpass.scene.yml || echo "minimap_texture: the_exiles_pillarpass" >> $mod/maps/pillarpass.scene.yml
for i in gateway rosewood whitereach redgorge; do grep -q "^minimap_texture:" $mod/maps/$i.scene.yml || echo "minimap_texture: the_exiles_$i" >> $mod/maps/$i.scene.yml; done
python3 fill_po.py /tmp/ex.pot $mod
# every chest must have the event that opens it
python3 - $mod/maps <<'PY'
import re, sys, glob
for f in sorted(glob.glob(sys.argv[1] + "/*.scene.yml")):
    n = len(re.findall(r"^    kind: chest", open(f, encoding="utf-8").read(), re.M)); m = len(set(re.findall(r"OpenChest\((\d+)\)", open(f.replace(".scene.yml", ".lua"), encoding="utf-8").read())))
    if m < n: print("!!!", f.split("/")[-1], n, "chests, but only", m, "open")
PY
# the baked light of the maps (tools/bake.py), each only with the map it was baked from
python3 tools/put_bakes.py $mod
cp listing.yml $mod/listing.yml; mkdir -p $mod/listing; cp listing_preview.png $mod/listing/preview.png
python3 -c "import yaml,glob;[yaml.safe_load(open(f)) for f in glob.glob('$mod/**/*.yml',recursive=True)];print('yaml ok')"
for f in $mod/scripts/*.lua $mod/maps/*.lua; do /tmp/lua -e "assert(loadfile('$f'))" || echo "lua error: $f"; done
echo "done: $mod"
# plants of the outdoor map: loose, beside the mod (the game reads mods/worlds/<world>/ in front of its own files)
mkdir -p $here/out/mods/worlds/mm6/terrain_decorations && cp $here/studio/pass/terrain_decorations.yml $here/out/mods/worlds/mm6/terrain_decorations/pillarpass.yml && cp $here/studio/gate/terrain_decorations.yml $here/out/mods/worlds/mm6/terrain_decorations/gateway.yml
for q in rose:rosewood white:whitereach red:redgorge; do cp $here/studio/${q%%:*}/terrain_decorations.yml $here/out/mods/worlds/mm6/terrain_decorations/${q##*:}.yml; done
