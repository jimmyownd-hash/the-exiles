# The Exiles 1.1.0

An OpenYAMM 3.29 content mod for the MM6 world, two chapters. Five outdoor maps, six dungeons, a camp, a town, three guilds.

## Install
This is the source. The playable zip goes into the game's `mods` folder. It holds `the_exiles/` and
`worlds/mm6/terrain_decorations/pillarpass.yml` (the plants of Pillar Pass, a loose file beside the mod).
Texts are English, with a zh-cn catalogue.

## New in 1.1.0
Chapter two's monsters are placed anew and fight together: lookouts ring for help, singers shield their friends, bands lose
heart without their leader, some wait under the snow. Seven new leaders. Chapter one learns the same parts and is a little
harder. `studio/*/host.py` says who stands where, `host_talk.py` writes the behaviours, `tools/gen400.py` puts the actor
numbers into the map scripts. A defeat wakes the party in our own time (`scripts/wake.lua`). Houses in Gateway that lacked a
wall or stood in the hill are fixed (`tools/openfaces.py` finds such models). Saves from 1.0.0 go on.

## New in 1.0.0
Chapter two, "Gateway": a town that has flown no lord's flag for forty years, and four lords who want it. Four outdoor maps
(Gateway, the Rosewood, the White Reach, the Red Gorge), two dungeons (the Sunken Cloister, the Dragon's Hoard), an ending
that depends on whom the party helped, and new portraits. It is meant for a party of level 10 or higher. The map fixes of
pull request #1 are in. Saves from 0.9.2 go on.

## Music and sounds
All of them were made for this mod by Tyrkys with ElevenLabs (`art/audio`, with his README). Nothing of Heroes 1 is needed or
used any more. Three small sounds are made of sine waves by our own script.

Most portraits, the entrance pictures and the loading pictures were made by the owner with Gemini.
The story uses characters of the Might and Magic series.

## Source
Map Studio projects in `studio/`, art in `art/`, generators in the root and `tools/`. `bash tools/make_mod.sh` builds the
mod; it expects an OpenYAMM checkout at the path in `core=` at its top, and a few helpers under /tmp from our workspace
(such as /tmp/lua), so paths need adjusting. `port400.py`, `gate_talk.py`, `lands_talk.py`, `tools/props_ch2.py` and `studio/{gate,rose,white,red,cloister,hoard}` hold chapter two;
`listing_en.yml` is the listing of the English zip. `tools/clean_edition.py` makes the release. Baked light is in `studio/*/bake`; moving a wall or
the ground means baking again (`tools/bake.py`).

## Tested
`oymap mod check` is clean; the quest scenarios of both chapters and the save upgrade from 1.0.0 pass. Nobody has
played chapter two by hand yet, so its fights and difficulty are untested.

## Two engine requests
1. Names over monsters, decoration hints, item set names and house enter_text are looked up only in the game's own
   catalogue, so a mod's `mod.po` cannot translate them.
2. A way for a mod to switch off the hirelings' profession news on its own maps (they talk of the Temple of Baa,
   which does not exist yet in this story).
