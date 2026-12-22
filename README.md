# The Exiles 0.9.3

An OpenYAMM 3.29 content mod for the MM6 world, chapter one. One outdoor map, four dungeons, a camp, three guilds.

## Install
This is the source. The playable zip goes into the game's `mods` folder. It holds `the_exiles/` and
`worlds/mm6/terrain_decorations/pillarpass.yml` (the plants of Pillar Pass, a loose file beside the mod).
Texts are English, with a zh-cn catalogue.

## New since 0.9.0
The guild chests open, the sets say what they do and have a fourth piece each, painted shop signs, the wilds rebuilt (five
leaders' camps, fences round every camp and family yard), 35 small finds and a small quest for a child, twenty-nine new
portraits. Saves from 0.5.0 on go on: the outdoor map and the three guild dungeons reset once, quests are kept.

## No Heroes 1 audio in this repository
The builds we test with use five themes and 18 sounds of Heroes of Might and Magic (1995). They are not ours to share, so
they are left out here, and the ending film has no sound track. The build expects them; drop in your own:
- `music_src/`: becomes `assets/music/the_exiles_{knights,cave,fold,hide,stable}.mp3` (numbers 100101-100105, `music_track`
  in `tables/maps.yml`; the number of a track of the game works there too).
- `sound_src/`: becomes `assets/audio/the_exiles_h1_*.wav` (numbers 43007-43047, played with `evt.PlaySound`).

Most portraits, the entrance pictures and the loading pictures were made by the owner with Gemini.
The story uses characters of the Might and Magic series.

## Source
Map Studio projects in `studio/`, art in `art/`, generators in the root and `tools/`. `bash tools/make_mod.sh` builds the
mod; it expects an OpenYAMM checkout at the path in `core=` at its top, and a few helpers under /tmp from our workspace
(such as /tmp/lua), so paths need adjusting. `port332.py` and `studio/pass/{wilds91,plots91}.py` hold what is new in 0.9.2;
`listing_en.yml` is the listing of the English zip. `tools/clean_edition.py` makes the release (0.9.3): no Heroes 1 audio, the maps play tracks of the game, the small sounds are made in the script. Baked light is in `studio/*/bake`; moving a wall or
the ground means baking again (`tools/bake.py`).

## Tested
`oymap mod check` is clean; quest scenarios and save upgrades from 0.7.0 and 0.9.0 pass. Nobody has played this version
from start to end by hand yet.

## Two engine requests
1. Names over monsters, decoration hints, item set names and house enter_text are looked up only in the game's own
   catalogue, so a mod's `mod.po` cannot translate them.
2. A way for a mod to switch off the hirelings' profession news on its own maps (they talk of the Temple of Baa,
   which does not exist yet in this story).
