# What only shows itself later: the sprites, the night of four flags, the banner, the chest between the obelisks.
SPOTS = ([58.4, 61.6], [61.6, 52.6], [47.6, 75.4], [79.4, 79.2], [94.6, 88.8], [63.4, 26.2], [55.2, 36.8])
for k, at in enumerate(SPOTS, 1): actor('sprite_%d' % k, 244, at, group=230 + k, npc=7151, hostile=False, hidden=True)
for k, at in enumerate(([59.2, 56.6], [63.2, 62.2], [56.4, 62.8]), 1): actor('sprite_town_%d' % k, 244, at, group=239, npc=7151, hostile=False, hidden=True)
SE = [68.6, 68.6]; NEG = [68.6, 51.4]; WG = [51.4, 68.6]; NWG = [51.4, 51.4]
team(241, 'karel_a', SE, [(BOSS.get('vet', 587), 0, 0), (BOSS.get('vet', 587), .8, .2), (BOSS.get('bow', 475), 1.5, 1.4), (BOSS.get('vet', 587), .1, .9), (BOSS.get('bow', 475), 1.9, 1.8)], hidden=True)
team(245, 'karel_b', SE, [(BOSS.get('karel', 588), .3, .3), (BOSS.get('vet', 587), -.3, .6), (BOSS.get('vet', 587), .9, .2), (BOSS.get('bow', 475), 1.5, 1.5)], hidden=True)
team(242, 'raid_slayer', WG, [(592, 0, 0), (550, -.8, -.3), (550, .3, .8), (85, -.6, .7), (592, -1.1, 1.0)], hidden=True)
team(243, 'raid_lamanda', NEG, [(247, 0, 0), (247, .8, -.8), (517, .7, .3), (247, -.4, -.7)], hidden=True)
team(244, 'raid_alamar', NWG, [(541, 0, 0), (541, .9, -.5), (280, -.7, .6)], hidden=True)
team(251, 'help_slayer', [56.0, 60.0], [(593, 0, 0), (592, -.4, 1.0), (551, .5, -.8)], hostile=False, hidden=True)
team(252, 'help_lamanda', [63.8, 56.8], [(244, 0, 0), (244, .7, .5), (247, .5, -.7), (244, -.6, .4)], hostile=False, hidden=True)
team(254, 'help_goblins', [61.4, 58.6], [(552, 0, 0), (550, .5, .5), (550, -.5, .6), (551, .1, -.7)], hostile=False, hidden=True)
team(253, 'help_alamar', [58.8, 57.2], [(542, 0, 0), (541, -.9, .3), (541, .9, -.2)], hostile=False, hidden=True)
BY['altar_glint'].pop('hidden', None); S['structures'].remove(BY['altar_glint'])
chest('obelisk_chest', [55.2, 36.3], 4, 3, hidden=True)
for i, q, show in (('flag', 150181, 'flag_iron'), ('obchest', 150200, 'obelisk_chest')):
    for t, trig in (('load', {}), ('timer', {'every': 3})): S['events'].append(dict({'id': 'evt:%s_%s' % (i, t), 'trigger': t, 'condition': {'qbit': q}, 'effects': [{'show': ['thing:' + show]}]}, **trig))
