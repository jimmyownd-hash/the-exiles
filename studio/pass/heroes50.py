# 0.5.0 Heroes of Might and Magic on this island (exec'd after build50.py): four obelisks and a dig, the astrologers'
# week, a gazebo, and the other three lords of the first Heroes, who all want the same continent.
OBQ = [150132, 150133, 150134, 150135]
def _w(n): return n
OB = [(1, [67.6, 32.6], 'The stone is carved: Claimed for Ironfist. Under it, a scrap of map: a field of needles, far from here, where the sun goes down.',
       'Ironfist has signed it. So has everyone who came after him.'),
      (2, [85.6, 55.0], 'Painted across the stone: SLAYER WAS HERE. ALL THIS IS MINE. ASK ANYONE. Under it, a scrap of map: a man in strange armor sits among the needles.',
       'SLAYER WAS HERE. Somebody has added: and could not read the map.'),
      (3, [70.5, 106.0], 'A neat plaque: Lady Lamanda asks that you keep off the grass, and kindly put the stones back. Under it, a scrap of map: from the man in armor, walk one stone\'s throw toward the sea.',
       'Lady Lamanda asks that you keep off the grass.'),
      (4, [29.8, 88.6], 'Burned into the stone: Property of Lord Alamar. Trespassers will be studied. Under it, a scrap of map: an X, and a note in a hand like a spider: bring a shovel, heroes always forget the shovel.',
       'Property of Lord Alamar. Trespassers will be studied.')]
_dig = {'all': [{'qbit': q} for q in OBQ]}
for n, at, first, again in OB:
    q = OBQ[n - 1]
    _st('heroes_obelisk_%d' % n, 'obelisk', at=at, height=640, width=112, taper=0.62, tip=96, sides=4, plinth=[224, 24], textures={'wall': 'granite', 'top': 'granite', 'plinth': 'RblBW'},
        title=T('ob_t', 'An obelisk'), condition={'not': {'qbit': q}},
        effects=[{'qbit': q}, {'lua': 'evt.SetMessage("%s")' % T('ob_%d' % n, first)}], else_effects=[{'text': T('ob_%d_again' % n, again)}])
_st('dig_spot', 'platform', at=[33.4, 96.9], size=[112, 112], height=8, hidden=True, textures={'top': '6dirttyl', 'wall': '6dirttyl'}, title=T('dig_t', 'Loose earth, and an X'), condition={'not': {'qbit': 150137}},
    else_effects=[{'text': T('dig_done', 'A hole, a shovel and a certain satisfaction.')}],
    effects=[{'qbit': 150137}, {'give_item': 14128}, {'lua': 'evt.ForPlayer(Players.All)\nAddValue(Experience, 1500)\nevt.ForPlayer(Players.Current)\nevt.SetMessage("%s")' % T('dig_s',
        'You dig. Ten paces down, wrapped in oilcloth, lies the Ultimate Crown, for which four lords have turned over every meadow on the continent. There is a letter with it: To the finder. It gave me plus twelve to everything, and nobody asked me to dinner for eleven years. Good luck. The gold has worn off, and so has the plus twelve. It still fits.')}])
for nm, tr in (('load', {'trigger': 'load'}), ('now', {'trigger': 'timer', 'every': 3})):
    S['events'].append(dict({'id': 'evt:dig_' + nm, 'condition': _dig, 'effects': [{'show': ['thing:dig_spot']}]}, **tr))
# the astrologers' slate by the notice board: the week of the year decides the creature, as the original does it
WEEKS = [('w1', 'The astrologers proclaim the week of the Squirrel. Nothing happens, very quickly.'), ('w2', 'The astrologers proclaim the week of the Peasant. The peasants had plans already.'),
         ('w3', 'The astrologers proclaim the week of the Goblin. All goblin dwellings double their growth. Nobody asked the goblins.'), ('w4', 'The astrologers proclaim the week of the Griffin. You have no griffins. The astrologers are sorry to hear it.'),
         ('w5', 'The astrologers proclaim the week of the Sheep. Mother Hild has sent the slate back.'), ('w6', 'The astrologers proclaim the week of the Phoenix. Please keep the straw away from the cookfire.'),
         ('w7', 'The astrologers proclaim the week of the Horse. Captain Hale read it twice and went for a walk.'), ('w8', 'The astrologers proclaim PLAGUE. All populations are halved. On closer reading, it says plaque. Clean your teeth.')]
_lua = 'local week = 0\nfor n = 1, 336 do\n    if IsAtLeast(DayOfYear, n) then week = math.floor((n - 1) / 7) % 8 break end\nend\n' + '\n'.join('%s week == %d then evt.StatusText("%s", 8)' % ('if' if i == 0 else 'elseif', i, T(k, v)) for i, (k, v) in enumerate(WEEKS)) + '\nend'
_st('astro_slate', 'sign', at=[62.4, 57.3], turn=0, height=160, width=112, board_height=80, textures={'board': 'sign3', 'wall': 'bmplnk'}, title=T('astro_t', "The astrologers' slate"), lua=_lua)
# the gazebo of Ironfist's corner of the first map: an old soldier, a bench, a lesson
_st('gazebo', 'building', at=[43.5, 84.5], size=[1, 1], facing='s', textures=dict(RBL), windows='none', door='none',
    parts=[{'id': 'gazebo', 'shape': 'round', 'at': [256, 256], 'radius': 208, 'sides': 8, 'wall_height': 224, 'posts': 20, 'roof': 'cone', 'roof_height': 160, 'eaves': 32,
            'textures': {'post': 'CedVWal1', 'trim': 'CedHWal1', 'roof': 'strroof1'}, 'title': T('gazebo_t', 'A gazebo'),
            'effects': [{'text': T('gazebo_s', 'An old soldier stands in here with his boots in his hand. He looks as if he has a story, and as if you will hear it.')}]}])
actor('old_soldier', '608', [43.5, 84.5], spread=0, group=G['folk'], hostile=False, npc=7143, dormant=True)

if os.environ.get('SHOW_ALL'):   # a look at everything the quests raise (pictures only, never shipped)
    for x in S['structures']:
        if x['id'].split(':')[1].startswith(('b_', 'settler', 'camp_bells', 'camp_grow', 'dig')): x.pop('hidden', None)
        if x['id'].split(':')[1].startswith('rag_'): x['hidden'] = True
