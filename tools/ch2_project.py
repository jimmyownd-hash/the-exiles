#!/usr/bin/env python3
"""project.yml, plan.yml and atmosphere.yml of the three countries round Gateway, from one table."""
import os, yaml
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda a: yaml.safe_dump(a, sort_keys=False, default_flow_style=None, width=150, allow_unicode=True)
MAPS = {
 'rose': dict(id='rosewood', name='The Rosewood', num=9689, slots=['Giant Spider', 'Pack Leader', 'Ruffian'], notes="Lady Lamanda's country: red woods on steep banks with sunken ways between them, a town round one enormous tree, white basins of warm water stepping down a hill, a lake with a long white bridge, and a sawmill that should not be there.",
   sky='lush', bmp='6sky01', fog=(9500, 34000), prec=None, start='s',
   spaces=dict(south='The south way', glade='The turning glade', tree='The great tree', lake='The lake', isle='The island', basins='The white basins', mill='The sawmill', gully="The spiders' gully", heights='The heights'),
   roads=[('south', 'south', 'glade'), ('main', 'glade', 'tree'), ('east', 'glade', 'heights'), ('shore', 'heights', 'lake'), ('mill', 'glade', 'mill'), ('gully', 'mill', 'gully'), ('gully2', 'gully', 'tree'), ('lake1', 'tree', 'lake'), ('lake2', 'tree', 'lake'), ('up', 'tree', 'basins'), ('isle', 'lake', 'isle')], water=['lake', 'pool1', 'pool2', 'pool3', 'pool4', 'pool5', 'pool6']),
 'white': dict(id='whitereach', name='The White Reach', num=9690, slots=['Dire Wolf', 'Ghost', 'Stone Gargoyle'], notes="Lord Alamar's country: a dark warm valley, a crack of blue ice up through the wall of the high land, and on top a great bowl of snow round a frozen lake. The tip of a drowned bell tower sticks out of the ice; the black tower looks down on it.",
   sky='frozen', bmp='6sky10', fog=(9000, 36000), prec='snow', start='e',
   spaces=dict(valley='The warm valley', springs='The hot springs', crack='The blue crack', ice='The frozen lake', tower='The black tower', glacier='The glacier', village='The drowned village', peak="The astrologer's peak"),
   roads=[('valley', 'valley', 'crack'), ('crack', 'crack', 'ice'), ('avenue', 'ice', 'tower'), ('springs', 'valley', 'springs'), ('village', 'ice', 'village'), ('peak', 'ice', 'peak')], water=['spring1', 'spring2']),
 'red': dict(id='redgorge', name='The Red Gorge', num=9691, slots=['Goblin Shaman', 'Dire Wolf', 'Ogre'], notes="Lord Slayer's country: a river has sawn an S through red table land; the ogres' town lies on the shelf of the inner bend, a warren of ridges behind it belongs to the goblins, and in the south-east a black cone smokes.",
   sky='arid', bmp='6sky10', fog=(12000, 42000), prec=None, start='n',
   spaces=dict(north='The north rim', town="Stonefoot, Lord Slayer's town", gorge='The gorge', warrens='The warrens', eastrim='The east rim', cone='Old Grumbler', southrim='The south rim', pyramid='The mesa of the pyramid'),
   roads=[('north', 'north', 'town'), ('landing', 'town', 'gorge'), ('riverside', 'gorge', 'gorge'), ('rim', 'north', 'eastrim'), ('cone', 'eastrim', 'cone'), ('west', 'town', 'pyramid'), ('southwest', 'pyramid', 'gorge'), ('southrim', 'cone', 'southrim'), ('warrens', 'town', 'warrens'), ('warrens2', 'warrens', 'north')], water=['river'])}
if __name__ == '__main__':
    for key, m in MAPS.items():
        d = f'{HERE}/studio/{key}/'; os.makedirs(d, exist_ok=True)
        open(d + 'project.yml', 'w').write(D({'format': 0, 'id': m['id'], 'name': m['name'], 'world': 'mm6', 'kind': 'outdoor', 'profile': 'odm', 'new': True, 'units': {'plan_grid': 512}, 'extent': {'terrain_cells': 128},
            'map_stats': {'id': m['num'], 'reference': 'oute3.odm', 'continent': 3, 'encounter_chance': 10, 'treasure_level': 6, 'trap_dice': 2, 'refill_days': 168, 'music': 37, 'slots': [{'monster': s, 'tier': 1, 'per_marker': [2, 3], 'weight': w} for s, w in zip(m['slots'], (40, 30, 30))]}, 'notes': m['notes']}))
        sp = [{'id': 'zone:' + k, 'name': v, 'kind': 'zone', 'purpose': v + '.'} for k, v in m['spaces'].items()] + [{'id': 'water:' + k, 'name': 'Lava' if k == 'lava' else 'Water', 'kind': 'water'} for k in m['water']]
        first = list(m['spaces'])[0]
        open(d + 'plan.yml', 'w').write(D({'format': 0, 'level': 'L1', 'pitch': m['notes'], 'datum': 'sea_level', 'spaces': sp, 'links': [{'id': 'link:' + a, 'from': 'zone:' + b, 'to': 'zone:' + c, 'kind': 'path'} for a, b, c in m['roads']],
            'entrances': [{'id': 'entrance:start', 'kind': 'arrival', 'space': 'zone:' + first, 'facing': {'s': 'n', 'e': 'w', 'n': 's'}[m['start']]}], 'height_bands': [{'id': 'band:all', 'range': [0, 8160]}], 'sketch': {'file': 'sketch.yml', 'grid': 512}}))
        a = {'format': 0, 'sky_theme': m['sky'], 'sky': m['bmp'], 'fog': {'weak_distance': m['fog'][0], 'strong_distance': m['fog'][1]}, 'notes': 'The same yellow sun as Pillar Pass.', 'flags': {'always_foggy': True}}
        if m['prec']: a['precipitation'] = m['prec']
        open(d + 'atmosphere.yml', 'w').write(D(a)); os.path.exists(d + 'ids.lock.yml') or open(d + 'ids.lock.yml', 'w').write('format: 0\n')
    print('projects:', ', '.join(m['id'] for m in MAPS.values()))
