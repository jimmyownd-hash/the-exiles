#!/usr/bin/env bash
# Run once the author publishes the modding release. It does the mechanical part in one go:
#   1. update the OpenYAMM checkout and rebuild Map Studio;
#   2. rebuild both maps and the whole mod (tools/make_mod.sh);
#   3. pack the maps with the release's own packer (format 2) beside ours, so the two can be compared;
#   4. run the release's mod checker on our mod, if the release has one.
# What is left by hand is the list "发布后对照清单" in the content doc.
set -uo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
core=/home/claude/pjasicek/openyamm; oy=$core/openyamm-studio/build/oymap
(cd $core && git pull --ff-only && (cd openyamm-studio && cmake --build build --target oymap -j 2)) || echo "!! update or build failed: fix first"
bash "$here/tools/make_mod.sh" || exit 1
rm -rf /tmp/exiles_pack && mkdir -p /tmp/exiles_pack/mount
for p in pass cave; do
  id=$(sed -n 's/^id:[[:space:]]*//p' $here/studio/$p/project.yml)
  (cd $core && $oy install $here/studio/$p --build /tmp/exiles_build/$id --mount /tmp/exiles_pack/mount --assets assets_dev)
done
(cd $core && $oy mod pack $here/studio/pass $here/studio/cave --format 2 --id the_exiles --assets assets_dev \
   --builds /tmp/exiles_build --mount /tmp/exiles_pack/mount --out /tmp/exiles_pack) \
  || echo "!! this release's packer takes other arguments: see its devdocs/modding/README.md"
echo "== files the release's packer writes that ours lacks, and the other way round:"
diff <(cd /tmp/exiles_pack/the_exiles 2>/dev/null && find . -type f | sort) <(cd $here/out/mods/the_exiles && find . -type f | sort)
(cd $core && $oy mod check $here/out/mods/the_exiles --assets assets_dev --mods $here/out/mods) \
  || echo "!! mod check reported problems (or does not exist in this release)"
