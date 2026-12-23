#!/usr/bin/env python3
"""Bakes the light of one of the mod's maps and keeps it in studio/<project>/bake/ (make_mod.sh copies it into maps/).

    python3 tools/bake.py stage                    # once after a build: the private asset root
    python3 tools/bake.py <pass|cave|hideout|stable|fold> [samples] [--recompose]

The bakers are OpenYAMM's own (tools/lighting/bake_indoor.py, bake_outdoor.py, bake_lamps.py), run on the bpy module.
A room whose lamps a script switches (the hideout's hall) keeps its live lights: baked faces do not follow evt.SetLight.
"""
import json, os, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
CORE = Path('/home/claude/oy327'); LIGHT = CORE / 'tools/lighting'; GAME = HERE / 'tools/bake_game.py'
OUT = Path('/home/claude/bk'); STAGE = OUT / 'stage'
MAPS = {'pass': 'pillarpass.odm', 'cave': 'foothillcave.blv', 'hideout': 'unsworn_hideout.blv',
        'stable': 'dragoon_stable.blv', 'fold': 'shepherds_fold.blv', 'cloister': 'sunken_cloister.blv', 'hoard': 'dragon_hoard.blv',
        'gate': 'gateway.odm', 'rose': 'rosewood.odm', 'white': 'whitereach.odm', 'red': 'redgorge.odm'}
MOD = HERE / 'out/mods/the_exiles'


def put(src, dst):
    """A copy that never writes through a hard link."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_name('.' + dst.name + '.new'); shutil.copyfile(src, tmp); os.replace(tmp, dst)


def stage():
    shutil.rmtree(STAGE, ignore_errors=True); STAGE.mkdir(parents=True)
    (STAGE / 'assets_source').symlink_to((CORE / 'assets_source').resolve())
    subprocess.check_call(['cp', '-al', str(CORE / 'assets_dev'), str(STAGE / 'assets')])
    for f in Path('/tmp/exiles_mount').rglob('*'):
        if f.is_file() and f.name != 'staged_mods.yml': put(f, STAGE / 'assets' / f.relative_to('/tmp/exiles_mount'))
    for f in (MOD / 'assets/textures_x4').glob('*.png'):   # the baker reads the faces' masters
        put(f, OUT / 'src/worlds/mm6/textures_x4' / f.name)
    # Decorations drawn as models cast through their models; their old sprites are not in the source art, so the baker
    # finds blank ones.
    # (the mod's own decorations have models only: any blank sprite will do)
    for t in (STAGE / 'assets/engine/data_tables').glob('decoration_data*.txt'):
        rows = t.read_bytes().split(b'\n'); out = []
        for r in rows:
            c = r.split(b'\t')
            if len(c) > 12 and c[1].startswith(b'the_exiles_') and c[12].strip() not in (b'', b'0'): c[12] = b'17880'
            out.append(b'\t'.join(c))
        tmp = t.with_name('.dd'); tmp.write_bytes(b'\n'.join(out)); os.replace(tmp, t)
    from PIL import Image
    old = STAGE / 'assets/_legacy/sprites_original'; old.mkdir(parents=True, exist_ok=True)
    for name in (HERE / 'studio/pass/bake_blank_sprites.txt').read_text().split():
        im = Image.new('P', (8, 8), 0); im.putpalette([255, 0, 255] + [0] * 765); im.save(old / (name + '.bmp'))
    for project, name in MAPS.items():
        stem = name.split('.')[0]
        subprocess.check_call([str(CORE / 'openyamm-studio/build/oymap'), 'install', str(HERE / 'studio' / project), '--build',
                               '/tmp/exiles_build/' + stem, '--root', str(STAGE / 'assets')], cwd=CORE, stdout=subprocess.DEVNULL)
        for ext in (name.split('.')[1], 'scene.yml'):       # as the mod ships them
            put(MOD / 'maps' / f'{stem}.{ext}', STAGE / 'assets/worlds/mm6/maps' / f'{stem}.{ext}')


def run(script, *args, live=()):
    code = ("import bpy,sys,runpy\nsys.path.insert(0,%r)\nsys.argv=[%r,'--']+%r\n" % (str(LIGHT), str(LIGHT / script), [str(a) for a in args]))
    if live:    # faces of these rooms stay out of the bake but still shade and bounce
        code += ("src=open(%r).read()\nold='    return not face[\\'mover\\'] or'\nassert old in src\n"
                 "src=src.replace(old,'    if face[\\'sector\\'] in %r: return False\\n'+old)\n"
                 "g={'__name__':'__main__','__file__':%r}\nexec(compile(src,%r,'exec'),g)\n"
                 % (str(LIGHT / script), tuple(live), str(LIGHT / script), str(LIGHT / script)))
    else:
        code += "runpy.run_path(sys.argv[0],run_name='__main__')\n"
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    subprocess.check_call([sys.executable, '-c', code], cwd=CORE, env=env)


def main():
    if sys.argv[1] == 'stage': return stage()
    project = sys.argv[1]; name = MAPS[project]; stem, ext = name.split('.')
    profile = HERE / 'studio' / project / 'lighting.json'; out = OUT / ('out_' + project); data = json.loads(profile.read_text())
    live = data.pop('live_sectors', []); os.environ['BAKE_MOVE'] = json.dumps(data.pop('move_lights', {}))
    clean = OUT / (project + '.profile.json'); clean.write_text(json.dumps(data))
    args = ['--assets', STAGE / 'assets', '--sources', OUT / 'src', '--profile', clean, '--output', out, '--game-binary', GAME]
    rest = [a for a in sys.argv[2:]]
    if rest and rest[0].isdigit(): args += ['--samples', rest.pop(0)]
    args += rest
    run('bake_indoor.py' if ext == 'blv' else 'bake_outdoor.py', *args, live=live)
    files = [stem + '.lighting', stem + '.bake.json']
    if ext == 'odm':
        for f in files: put(out / f, STAGE / 'assets/worlds/mm6/maps' / f)
        subprocess.check_call([sys.executable, str(LIGHT / 'bake_lamps.py'), '--installed', str(STAGE / 'assets/worlds/mm6/maps' / files[0]),
                               '--assets', str(STAGE / 'assets'), '--output', str(out), '--game-binary', str(GAME)], cwd=CORE)
        files += [stem + s for s in ('.lamps', '.landshade') if (out / (stem + s)).is_file()]
    keep = HERE / 'studio' / project / 'bake'; shutil.rmtree(keep, ignore_errors=True)
    for f in files: put(out / f, keep / f)
    print('baked', project, {f: (keep / f).stat().st_size for f in files})


main()
