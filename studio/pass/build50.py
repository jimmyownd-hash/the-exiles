# 0.5.0 (exec'd at the end of extras.py): one hand over the whole map. Buildings that differ from one another, the camp's
# gate and dry-stone wall, the two new companies' grounds, and every prop where somebody would have a reason to put it.
_BY = {x['id']: x for x in S['structures']}
def _drop(*ids):
    S['structures'][:] = [x for x in S['structures'] if x['id'] not in ['thing:' + i for i in ids]]
def _set(i, **kw):
    if 'thing:' + i not in _BY: _BY.update({x['id']: x for x in S['structures']})
    _BY['thing:' + i].update(kw)
def _st(i, kind, **kw):
    d = {'id': 'thing:' + i, 'kind': kind}; d.update(kw); S['structures'].append(d); _BY[d['id']] = d; return d
LOG = {'wall': 'gstrst', 'window': 'gstrwn1', 'door': 'gstrdr', 'post_left': 'gstrle', 'post_right': 'gstrre', 'roof': 'gstrrf', 'trim': 'gstmed', 'base': 'rblst', 'gable': 'gstmed'}
DARK = {'wall': 'dkwsde', 'window': 'dkwwn', 'door': 'dkwdr', 'post_left': 'dkwle', 'post_right': 'dkwre', 'roof': 'dkwrf', 'trim': 'CedHWal1', 'base': 'rblst', 'gable': 'dkwsde'}
ROK = {'wall': 'rokcsm', 'window': 'rokwin', 'door': 'rokdr', 'post_left': 'roklft', 'post_right': 'rokrt', 'roof': 'strroof1', 'trim': 'bmplnk', 'base': 'rokcsm', 'gable': 'bmplnk'}
RBL = {'wall': 'rblst', 'window': 'rblst', 'door': 'rokdr', 'post_left': 'rblle', 'post_right': 'rblre', 'roof': 'rblrf', 'trim': 'bmplnk', 'base': 'rblst', 'gable': 'rblst'}
RED = {'wall': 'rhctr', 'window': 'rhctrw', 'door': 'rhdr1', 'post_left': 'rhle', 'post_right': 'rhre', 'roof': 'strroof1', 'trim': 'bmplnk', 'base': 'rblst', 'gable': 'rhctr'}
STC = {'wall': 'stcplan', 'window': 'stc2wdw', 'door': 'stc2dr', 'post_left': 'stcplan', 'post_right': 'stcplan', 'roof': 'straw', 'trim': 'bmplnk', 'base': 'rblst', 'gable': 'stcplan'}

# ---- chests stand on the ground (they were raised 40 and showed a gap)
for x in S['structures']:
    if x['kind'] == 'chest': x.pop('raise', None)

# ---- the sword in the stone is the game's own sword in the stone
_set('sword_stone', decoration='swrdstn'); _set('sword_empty', decoration='swrdstx')
# ---- things that were called one thing and looked like another
_set('goblin_rack', decoration='dec87', title=T('rack_t', 'A rack of meat')); _set('drill_rack', decoration='bigbarel', at=[72.7, 53.0])
_set('hide_flag', decoration='fla4__01')

# ---- the camp's gate: two rubble pillars, a beam, a board; a dry-stone wall to each side that follows the land
_drop('palisade_1', 'palisade_2')
for i, line in enumerate([[[59.0, 48.9], [59.0, 47.7], [59.7, 47.0], [62.7, 47.0]], [[65.3, 47.0], [68.3, 47.0], [69.0, 47.7], [69.0, 48.9]]], 1):
    _st('camp_wall_%d' % i, 'wall', line=line, thickness=64, height=144, top='follow', textures={'wall': 'rblst', 'top': 'RblBW'}, title=T('camp_wall', 'A dry-stone wall'),
        effects=[{'text': T('s_camp_wall', 'Laid without mortar, by people who meant to be gone by spring.')}])
_st('camp_gate', 'trilithon', at=[64, 47.0], stone=[112, 112, 448], gap=1152, lintel=[56, 40], title=T('camp_gate', 'The camp gate'))
_st('camp_board', 'sign', at=[64, 47.0], hang=True, height=446, width=256, board_height=96, textures={'board': 'sign22', 'wall': 'CedHWal1'}, title=T('camp_board', 'Camp Ironfist. Wipe your feet.'))
# the south way out: two posts and a rail fence along the rim of the plateau, so nobody walks off it at night
for i, line in enumerate([[[60.8, 61.3], [62.8, 61.3]], [[65.2, 61.3], [69.4, 61.3]]], 1):
    _st('rim_rail_%d' % i, 'fence', line=line, post=20, rails=2, every=256, textures=FENCE_TEX, title=T('rim_rail', 'A rail along the edge'))
for i, x in enumerate((62.8, 65.2), 1): _st('south_post_%d' % i, 'obelisk', at=[x, 61.3], height=304, width=48, taper=1, tip=32, textures={'wall': 'bmplnk', 'top': 'bmplnk'}, title=T('south_post', 'The south gate'))

# ---- the forge: a stone smithy with a chimney, and its hearth under an open roof
_set('forge', size=[2, 1.5], at=[71.0, 49.2], facing='s', textures=RBL, windows='none', door={'part': 'smithy', 'wall': 's', 'bay': 1},
     parts=[{'id': 'smithy', 'at': [64, 96], 'size': [384, 448], 'wall_height': 256, 'roof': 'gable', 'ridge_along': 'ns', 'roof_height': 160, 'eaves': 24},
            {'id': 'chimney', 'at': [80, 160], 'size': [96, 96], 'wall_height': 560, 'roof': 'flat', 'parapet': 16},
            {'id': 'hearth', 'at': [448, 160], 'size': [448, 384], 'wall_height': 208, 'posts': 24, 'roof': 'lean_to', 'roof_low': 'e', 'roof_height': 112, 'textures': {'post': 'bmplnk', 'trim': 'bmplnk', 'roof': 'rblrf'}}],
     notes='The smith who came with the exiles: a stone smithy, and the hearth beside it under an open roof.')
_set('forge_fire', at=[72.3, 49.95], decoration='ckfyr00'); _set('forge_wood', at=[72.65, 49.8]); _set('forge_barrel', at=[72.0, 50.2])
for a in S['actors']:
    if a['id'] == 'actor:folk_forge': a['at'] = [72.2, 51.0]
for s in S['sounds']:
    if s['id'] == 'sound:forge': s['at'] = [72.3, 49.95]
_set('men_tent_2', at=[74.4, 47.6])

# 0.9.1 a painted board by each door that sells something, and winding gear so the ore pit looks like one
for _i, _at, _tn, _tx, _en in (('shop_smith', [71.0, 50.95], 0, 'the__anvil', 'Smith: weapons and repairs'), ('shop_healer', [57.05, 57.35], 90, 'the__herb', 'Healer'),
                               ('shop_drill', [72.55, 53.35], 90, 'the__drill', 'Drillmaster: training'), ('shop_store', [55.75, 52.85], 90, 'the__store', 'Stores')):
    _st(_i, 'sign', at=_at, turn=_tn, height=176, width=96, board_height=96, textures={'board': _tx, 'wall': 'bmplnk'}, title=T(_i, _en))
_st('ore_gear', 'trilithon', at=[33.5, 82.15], stone=[24, 24, 232], gap=176, lintel=[28, 24], textures={'wall': 'bmplnk', 'top': 'bmplnk'}, title=T('ore_gear', 'Winding gear over the pit'))

# ---- what the camp builds
_set('b_tavern', textures=DARK, windows='alternate', size=[2.2, 1.6], facing='w',
     parts=[{'id': 'hall', 'at': [160, 64], 'size': [832, 512], 'wall_height': 256, 'roof': 'gable', 'ridge_along': 'ew', 'half_hip': 96, 'roof_height': 224, 'eaves': 40,
             'porches': [{'wall': 'w', 'depth': 112, 'posts': 16}], 'title': _BY['thing:b_tavern']['title'], 'effects': _BY['thing:b_tavern']['parts'][0]['effects']},
            {'id': 'kitchen', 'at': [480, 560], 'size': [384, 224], 'wall_height': 208, 'roof': 'lean_to', 'roof_low': 's', 'roof_height': 96, 'textures': RBL, 'windows': 'none'},
            {'id': 'chimney', 'at': [768, 512], 'size': [96, 96], 'wall_height': 592, 'roof': 'flat', 'parapet': 16, 'textures': RBL, 'windows': 'none'}],
     door={'part': 'hall', 'wall': 'w', 'bay': 1})
_set('b_barracks', textures=LOG, windows='alternate', size=[2.4, 1.7], facing='w',
     parts=[{'id': 'long', 'at': [96, 64], 'size': [1088, 448], 'wall_height': 256, 'roof': 'gable', 'ridge_along': 'ew', 'roof_height': 192, 'eaves': 32, 'verge': 24,
             'title': _BY['thing:b_barracks']['title'], 'effects': _BY['thing:b_barracks']['parts'][0]['effects']},
            {'id': 'wing', 'at': [704, 448], 'size': [384, 384], 'wall_height': 256, 'roof': 'gable', 'ridge_along': 'ns', 'roof_height': 160, 'eaves': 24},
            {'id': 'chimney', 'at': [1088, 224], 'size': [96, 96], 'wall_height': 560, 'roof': 'flat', 'parapet': 16, 'textures': RBL, 'windows': 'none'}],
     door={'part': 'long', 'wall': 'w', 'bay': 1})
_tw = _BY['thing:b_tower']
for k in ('height', 'textures'): _tw.pop(k, None)
_twe = _tw.pop('effects'); _tw.update(kind='building', at=[55.0, 46.3], size=[1, 1], facing='s', textures=RBL, windows='none', door='none',
     parts=[{'id': 'shaft', 'at': [80, 80], 'size': [352, 352], 'wall_height': 512, 'batter': 32, 'batter_height': 256, 'roof': 'flat', 'title': _tw['title'], 'effects': _twe},
            {'id': 'watch', 'at': [72, 72], 'size': [368, 368], 'bottom': 512, 'wall_height': 192, 'posts': 24, 'sill': 56, 'roof': 'hip', 'roof_height': 144, 'eaves': 40,
             'textures': {'post': 'bmplnk', 'sill': 'gstmed', 'trim': 'bmplnk', 'roof': 'strroof1'}}])
_sh = _BY['thing:b_shrine']
for k in ('height', 'textures'): _sh.pop(k, None)
_sh.update(kind='building', at=[49.0, 59.0], size=[1, 1], facing='e', textures=RBL, windows='none', door='none',
     parts=[{'id': 'shrine', 'shape': 'round', 'at': [256, 256], 'radius': 184, 'sides': 6, 'wall_height': 208, 'posts': 32, 'roof': 'cone', 'roof_height': 176, 'eaves': 32,
             'textures': {'post': 'RblBW', 'trim': 'bmplnk', 'roof': 'plruf01'}, 'title': _sh['title']}])
# the burnt watchtower is a ruin one can read as a tower
_rt = _BY['thing:ruin_tower']
for k in ('height', 'textures'): _rt.pop(k, None)
_rte = _rt.pop('effects'); _rt.update(kind='building', at=[46.5, 72.5], size=[1, 1], facing='s', textures=RBL, windows='none', door='none',
     parts=[{'id': 'shell', 'shape': 'round', 'at': [256, 256], 'radius': 224, 'sides': 8, 'wall_height': 512, 'ruin': {'height': [48, 400], 'gaps': 0.3, 'thickness': 24, 'roof': 'none', 'seed': 5},
             'title': _rt['title'], 'effects': _rte}])
_set('ruin_beacon', at=[47.0, 73.0])
for k, (x, y) in enumerate([(47.0, 72.95), (47.15, 72.9), (46.85, 73.1)], 1): _set('ruin_smoke_%d' % k, at=[x, y])

# ---- the settlers: no two huts alike
_huts = [
    ([{'id': 'hut', 'at': [64, 96], 'size': [512, 384], 'wall_height': 208, 'roof': 'gable', 'ridge_along': 'ew', 'roof_height': 224, 'eaves': 40}], STC),
    ([{'id': 'hut', 'shape': 'round', 'at': [320, 320], 'radius': 256, 'sides': 8, 'wall_height': 192, 'roof': 'cone', 'roof_height': 288, 'eaves': 48}], STC),
    ([{'id': 'hut', 'at': [64, 64], 'size': [448, 512], 'wall_height': 224, 'roof': 'hip', 'roof_height': 240, 'eaves': 40}], dict(ROK, roof='straw')),
    ([{'id': 'hut', 'at': [64, 192], 'size': [512, 384], 'wall_height': 208, 'roof': 'gable', 'ridge_along': 'ew', 'roof_height': 192, 'eaves': 32},
      {'id': 'porch', 'at': [192, 64], 'size': [256, 160], 'wall_height': 176, 'posts': 16, 'roof': 'lean_to', 'roof_low': 'n', 'roof_height': 64, 'textures': {'post': 'bmplnk', 'trim': 'bmplnk', 'roof': 'straw'}}], STC)]
for i, (parts, tex) in enumerate(_huts, 1): _set('settler_hut_%d' % i, parts=parts, textures=tex, windows='alternate')
_set('peasant_hut', textures=STC, parts=[{'id': 'hut', 'at': [128, 128], 'size': [448, 512], 'wall_height': 208, 'roof': 'half_hip' if False else 'hip', 'roof_height': 272, 'eaves': 56},
     {'id': 'chimney', 'at': [160, 160], 'size': [80, 80], 'wall_height': 448, 'roof': 'flat', 'parapet': 12, 'textures': RBL}])

# ---- the shadow camp: a table with the ledger on it, under canvas
_lg = _BY['thing:hide_ledger']; _lg.pop('decoration')
_lg.update(kind='platform', size=[112, 64], height=44, textures={'top': 'desktop', 'wall': 'deskside'}, at=[88.9, 73.0])
_set('hide_fire', at=[89.6, 72.4]); _set('hide_barrel', at=[88.3, 72.5])
_st('hide_canvas', 'tent', at=[88.4, 73.0], size=[448, 384], turn=-90, height=304, wall_height=160, lean=24, open=True, textures={'canvas': 'tentwal2', 'inner': 'tentwal1', 'pole': 'bmplnk'}, title=T('hide_canvas', 'A black-market awning'))
for a in S['actors']:
    if a['id'] == 'actor:tolly': a['at'] = [89.7, 77.0]

# ---- the Dragoons: a red barn built against the empty mountain, an empty paddock, a trough, a rail with no horses on it
_st('stable_barn', 'building', at=[89, 96.6], size=[2, 1], facing='n', against='slope', floor=800, textures=RED, windows='alternate',
    parts=[{'id': 'barn', 'at': [96, 32], 'size': [832, 480], 'wall_height': 288, 'roof': 'gable', 'ridge_along': 'ew', 'roof_height': 192, 'eaves': 40}],
    title=T('m_stable', "The Dragoons' Stable"), hint=T('stable_hint', 'A red barn with its back in the mountain'), into={'map': 'dragoon_stable.blv', 'at': [160, 0, 1], 'facing': 1024})
_st('paddock', 'fence', line=[[86.3, 93.0], [88.7, 93.0], [88.7, 95.4], [86.3, 95.4]], closed=True, post=20, rails=2, every=256, textures=FENCE_TEX, title=T('paddock_t', 'An empty paddock'))
_deco('paddock_hay', [88.2, 93.6], 'haybale2', title=T('paddock_t', 'An empty paddock'), effects=[{'text': T('s_paddock', 'Raked this morning. The hay is fresh, the water is fresh, and there is not one hoofprint.')}])
_st('paddock_trough', 'platform', at=[87.5, 95.0], size=[192, 64], height=40, textures={'top': 'orwtr64', 'wall': 'RblBW'}, title=T('trough_t', 'A water trough'))
_st('hitch_rail', 'fence', line=[[91.4, 95.6], [93.0, 95.6]], post=20, rails=1, every=384, textures=FENCE_TEX, title=T('hitch_t', 'A hitching rail'),
    effects=[{'text': T('s_hitch', 'Forty halters hang on it, each with a name tag. All of them are tied in a neat bow.')}]) if False else _st('hitch_rail', 'fence', line=[[91.4, 95.6], [93.0, 95.6]], post=20, rails=1, every=384, textures=FENCE_TEX, title=T('hitch_t', 'A hitching rail with forty halters on it'))
_deco('stable_flag', [88.7, 96.3], 'fla3__01', title=T('stable_flag_t', 'The banner of the Ironfist Dragoons'))
actor('hale', '586', [89.4, 95.4], spread=0, group=G['guards'], npc=7135, hostile=False)
actor('dragoon_a', '586', [92.2, 95.0], spread=0, group=G['guards'], hostile=False)
_deco('dragoon_note', [85.9, 84.0], 'dec24x') if False else None

# the ring of stones on the mountain: the horn, and the slab that opens from below
_set('mesa_post', at=[90.0, 103.0], condition={'all': [{'item': 14119}, {'qbit': 150110}, {'not': {'qbit': 150107}}]},
     else_effects=[{'text': TXT['mesa_s']}],
     effects=[{'qbit': 150107}, {'take_item': 14119}, {'lua': 'evt.SetMessage("%s")' % T('s_horn',
        'You sound the horn. It goes out over the sea, the downs, the camp and the shut gate, and it comes back with nothing in it. You lower it. Then, very far off, behind the gate and behind the years, a horse answers. '
        'And another. You count them without meaning to. Seven. Then the wind is only the wind. You leave the horn on the post, where they can find it.')}])
_st('mesa_slab', 'platform', at=[91.2, 104.0], size=[160, 128], height=12, textures={'top': 'gset07', 'wall': 'gset07'}, title=T('mesa_slab_t', 'A flat slab'),
    condition={'qbit': 150108}, else_effects=[{'text': T('s_mesa_slab', 'A slab lying in the grass. When you stamp on it, it sounds hollow. It will not lift from this side.')}],
    effects=[{'teleport': {'to': [-4640, 3200, 1], 'direction': 270, 'map': 'dragoon_stable.blv'}}])
_st('sword_slab', 'platform', at=[74.7, 100.0], size=[128, 128], height=12, textures={'top': 'gset07', 'wall': 'gset07'}, title=T('sword_slab_t', 'A stone lid in the turf'),
    condition={'qbit': 150123}, else_effects=[{'text': T('s_sword_slab', 'A stone lid, flush with the turf, with a lidless eye cut into it. It is bolted from below.')}],
    effects=[{'teleport': {'to': [-3032, 4760, -479], 'direction': 270, 'map': 'unsworn_hideout.blv'}}])
_st('oak_slab', 'platform', at=[67.6, 98.4], size=[128, 96], height=12, textures={'top': 'bmplnk', 'wall': 'bmplnk'}, title=T('oak_slab_t', 'Boards under the turf'),
    condition={'qbit': 150121}, else_effects=[{'text': T('s_oak_slab', 'Old boards among the roots. There is a smell of sheep, and no sheep.')}],
    effects=[{'teleport': {'to': [-2208, -2420, 129], 'direction': 90, 'map': 'shepherds_fold.blv'}}])

# ---- the Fold: a long house under turf, a pen with nobody in it, two dogs who are still at work
# (the house itself is a model: tools/entrance_models.py, way_fold below) on ground made level for it
S['heights']['terraces'].append({'polygon': [[59, 95], [63, 95], [63, 98], [59, 98]], 'height': 448, 'slope': 1.5, 'notes': 'The level yard of the Fold.'})
_st('fold_pen', 'fence', line=[[62.7, 94.4], [65.1, 94.4], [65.1, 96.4], [62.7, 96.4]], closed=True, post=20, rails=2, every=224, textures=FENCE_TEX, title=T('fold_pen_t', 'A sheep pen'))
_deco('fold_straw', [64.4, 95.8], 'strwlg', title=T('fold_pen_t', 'A sheep pen'), effects=[{'text': T('s_fold_pen', 'Clean straw, a full rack and a gate on a good hinge. No sheep. The dogs walk round it twice an hour all the same.')}])
_deco('fold_hay', [63.3, 94.9], 'haybale2')
_st('fold_cot', 'building', at=[57.6, 94.4], size=[1.25, 1], facing='e', textures=ROK, windows='none',
    parts=[{'id': 'cot', 'at': [64, 64], 'size': [448, 384], 'wall_height': 208, 'roof': 'gable', 'ridge_along': 'ew', 'roof_height': 176, 'eaves': 32},
           {'id': 'chimney', 'at': [80, 208], 'size': [80, 80], 'wall_height': 448, 'roof': 'flat', 'parapet': 12}], title=T('fold_cot_t', "Mother Hild's cot"),
    effects=[{'text': T('s_fold_cot', 'Nobody answers. Through the crack in the door you see one stool, one bowl, and forty small bells hung on forty nails.')}])
actor('hild', '595', [60.5, 95.3], spread=0, group=G['folk'], npc=7137, hostile=False)
actor('fold_dog_1', '470', [62.2, 95.0], spread=0, group=G['folk'], hostile=False); actor('fold_dog_2', '471', [65.6, 95.4], spread=0, group=G['folk'], hostile=False)

# ---- the clerk by the notice board, and the chimes when they come home
for a in S['actors']:
    if a['id'] == 'actor:tolly': a['monster'] = '637'
actor('ansel', '607', [61.8, 56.9], spread=0, group=G['folk'], npc=7139, hostile=False)
_st('camp_bells', 'building', at=[62.7, 56.4], size=[1, 1], facing='s', hidden=True, textures=RBL, windows='none', door='none', title=T('bells_t', 'The camp chimes'),
    parts=[{'id': 'frame', 'at': [96, 160], 'size': [144, 32], 'wall_height': 168, 'posts': 20, 'roof': 'flat', 'textures': {'post': 'bmplnk', 'trim': 'CedHWal1', 'roof': 'CedHWal1'}, 'title': T('bells_t', 'The camp chimes'),
            'effects': [{'text': T('s_bells', 'Silver bells on an oak frame. The watch says they ring a little before anything comes up the road. The watch has stopped asking how.')}]}])
S['events'].append({'id': 'evt:bells_load', 'trigger': 'load', 'condition': {'qbit': 150131}, 'effects': [{'show': ['thing:camp_bells']}]})
S['events'].append({'id': 'evt:bells_now', 'trigger': 'timer', 'every': 3, 'condition': {'qbit': 150131}, 'effects': [{'show': ['thing:camp_bells']}]})

# ---- props that stood alone in the open now belong to something
for _i in ('court_brazier_1', 'court_brazier_2'): _set(_i, decoration='dec06')
_set('gate_keg', at=[62.9, 25.7]); _set('forge_barrel', at=[72.0, 50.2])
_set('seat_1', at=[65.1, 55.5]); _set('seat_4', at=[66.6, 57.9])
_set('well_bucket', at=[62.55, 54.75])
_drop('yard_prop_7'); _set('yard_prop_8', at=[53.9, 54.9])
_sign('sign_downs', [66.4, 92.6], [('fold', "The Shepherds' Fold", 's'), ('stable', "The Dragoons' Stable", 'e'), ('camp', 'Camp', 'n')])
S['areas'][:] = [a for a in S['areas'] if a['id'] not in ('zone:ruin', 'zone:hut') and not (a['id'] == 'zone:lookout' and a.get('circle', {}).get('r') == 2)]

# ---- pictures that exist: the names below have no 3D model in the game and would show as a red cross
_SWAP = {'cstump3a': 'stump5a', 'rock43': '6rock05', 'rock50': '6rock09', 'rock38': '6rock04', 'fla4__01': 'fla3__01', 'dec10': 'outlight2'}
for x in S['structures']:
    if x['kind'] == 'decoration' and x['decoration'] in _SWAP: x['decoration'] = _SWAP[x['decoration']]
_set('goblin_rack', decoration='dec22'); _set('goblin_post', decoration='dec57'); _set('b_shrine_stone', decoration='ped04')
_set('fold_straw', kind='platform', size=[288, 160], height=8, textures={'top': 'straw', 'wall': 'straw'}); _BY['thing:fold_straw'].pop('decoration')
# ---- the ring on the mountain: nine standing stones
_drop(*['mesa_stone_%d' % i for i in range(1, 12)])
import math as _mm   # one by one: the game grows no grass inside a model's box, and a ring is one box
for _k in range(9):
    _a = 2 * _mm.pi * _k / 9 + .17
    _st('mesa_ring%d' % _k, 'platform', at=[round(90 + 3.125 * _mm.cos(_a), 3), round(103 + 3.125 * _mm.sin(_a), 3)], size=[128, 88], turn=round((90 - _mm.degrees(_a)) / 5) * 5 % 180,
        height=[416, 372, 440, 400, 236, 424, 388, 448, 404][_k], textures={'wall': 'gset07', 'top': 'gset07'}, title=T('mesa_ring_t', 'An old standing stone'))
# ---- paths to the two companies: worn by feet, and no tree grows in them
if not os.environ.get('NO_ROADS'):
    S['roads'] += [road('link:fold_path', [[65, 92], [63.5, 93.5], [61, 95]]), road('link:stable_path', [[66, 93], [71, 93.5], [77, 92.5], [84, 94], [90, 95]])]
# ---- the commons as a place where sixty people eat: tables, benches, wood for the fire, washing on a line
_drop('seat_1', 'seat_2', 'seat_3', 'seat_4', 'cook_bowl', 'cook_cauldron', 'cook_bucket')
WOOD = {'top': 'CedHWal1', 'wall': 'CedHWal1'}
for i, (x, y) in enumerate([(66.0, 55.2), (65.0, 57.9)], 1):
    _st('table_%d' % i, 'building', at=[x - 0.5, y - 0.5], size=[1, 1], facing='s', textures=RBL, windows='none', door='none', title=T('table_t', 'A trestle table'),
        parts=[{'id': 'top', 'at': [144, 216], 'size': [224, 80], 'wall_height': 48, 'posts': 12, 'roof': 'flat', 'fascia': 8, 'textures': {'post': 'bmplnk', 'trim': 'CedHWal1', 'roof': 'CedHWal1'}, 'title': T('table_t', 'A trestle table'),
                'effects': [{'text': T('s_table', 'Names are cut into the planks, and under the names, what each of them misses most. Bread leads by a wide margin.')}]}])
    for j, dy in enumerate((-0.19, 0.19), 1): _st('bench_%d%d' % (i, j), 'platform', at=[x, y + dy], size=[208, 24], height=24, textures=WOOD, title=T('bench_t', 'A bench'))
_deco('cook_wood', [66.7, 56.7], '7dec16', title=T('wood_t', 'Firewood, stacked by someone tidy'))
_st('wash_line', 'fence', line=[[61.0, 58.9], [61.9, 58.9]], post=16, rails=1, every=512, textures=FENCE_TEX, title=T('wash_t', "The camp's washing line"))
_set('wash_tub', at=[61.45, 58.65])
# a bench under a tree at the edge of the plateau, turned to the valley: somebody sits here every evening
_deco('view_tree', [59.3, 60.6], '6tree01', title=T('view_tree_t', 'A tree with a view'))
_st('view_bench', 'platform', at=[59.75, 60.75], size=[144, 40], height=26, textures=WOOD, title=T('view_bench_t', 'A bench'), effects=[{'text': T('s_view_bench', 'Worn on one side only. Whoever sits here leaves room for somebody.')}])
_drop('overlook'); _set('view_bench', effects=[{'text': TXT['s_view_bench']}])
_st('rack', 'platform', at=[70.6, 53.4], size=[160, 32], height=72, textures=WOOD, title=T('drill_rack_t', 'Practice spears'))
_drop('drill_rack')

# 0.6.0 each company's own sign by its door, painted by us (assets/textures_x4)
for _i, _at, _tx, _en, _cn in (('sign_horse', [86.0, 90.4], 'the__horse', 'The Ironfist Dragoons', '艾恩法斯特龙骑士团'), ('sign_bell', [58.6, 93.6], 'the__bell', 'The Brotherhood of the Fold', '羊倌兄弟会'),
                              ('sign_eye', [88.8, 77.5], 'the__eye', 'Nothing to see here', '这里没什么可看的')):
    _st(_i, 'sign', at=_at, turn=180, height=208, width=112, board_height=112, textures={'board': _tx, 'wall': 'bmplnk'}, title=T(_i, _en))
# 0.6.0 the people the party helped turn up where they belong (guilds.py gives them something to say there)
for _g, _i, _m, _n, _at, _q, _set in ((101, 'home_perrin', '608', 7140, [63.7, 57.2], 150050, 150141), (102, 'home_pike', '586', 7136, [72.2, 59.6], 150103, 150142),
                                      (103, 'home_brannock', '607', 7131, [65.9, 60.0], 150002, None), (103, 'home_tavish', '608', 7132, [63.6, 58.9], 150002, None),
                                      (104, 'home_hob', '607', 7133, [59.9, 58.3], 150023, None)):
    S['actors'].append({'id': 'actor:' + _i, 'monster': _m, 'at': _at, 'spread': 0, 'group': _g, 'npc': _n, 'hostile': False, 'hidden': True})
    if _i == 'home_tavish': continue
    _c = {'all': [{'qbit': _q}, {'qbit': 150002}]} if _i == 'home_hob' else {'qbit': _q}
    _e = [{'show_actors': _g}] + ([{'qbit': _set}] if _set else [])
    S['events'] += [{'id': 'evt:%s_load' % _i, 'trigger': 'load', 'condition': _c, 'effects': _e}, {'id': 'evt:%s_now' % _i, 'trigger': 'timer', 'every': 3, 'condition': _c, 'effects': _e}]

# ---- the four ways in, modelled (tools/entrance_models.py); the door mesh is the way in, the rest says its hint
def _way(name, title, hint, mapfile, at, facing):
    _st('way_' + name, 'model', **{'from': {'glb': 'ent_%s.glb' % name, 'up': 'z', 'min_area': 1, 'min_angle': 1}, 'click': ['door'], 'title': title, 'hint': hint,
        'effects': [{'teleport': {'to': at, 'direction': facing, 'map': mapfile}}]})
_way('stable', T('m_stable', "The Dragoons' Stable"), T('stable_hint', 'A red barn with its back in the mountain'), 'dragoon_stable.blv', [160, 0, 1], 180)
_way('fold', T('m_fold', "The Shepherds' Fold"), T('fold_hint', 'A long house under turf'), 'shepherds_fold.blv', [-2368, 0, 1], 0)
_way('hide', T('m_hide', 'The Unsworn Hideout'), T('hide_hint', 'A cellar hatch, swept clean of dust'), 'unsworn_hideout.blv', [0, -144, 1], 90)
_way('cave', T('m_cave', 'Foothill Cave'), T('cave_hint', 'A cave in the hillside'), 'foothillcave.blv', [192, 0, 1], 0)
# ---- 0.6.0 the camp lived in: three hundred people do not fit in fourteen tents. Families pitch round fires of their own,
# the trodden earth keeps to the lanes and yards, and somebody has started a kitchen garden.
for _g in S['ground']:
    if _g.get('notes') == 'The trodden ground of the camp.': _g['material'] = 'grass_patchy'; _g['notes'] = 'The plateau: thin upland grass between the lanes.'
for _pg, _nt in (([[62, 47], [66, 47], [66, 51], [65, 52], [67, 54], [67, 58], [65, 59], [63, 59], [61, 57], [61, 54], [63, 52], [62, 51]], 'The street and the square, trodden bare.'),
                 ([[69, 49], [74, 49], [74, 52], [70, 52]], 'The forge yard.'), ([[53, 50], [58, 50], [58, 54], [54, 55]], 'The supply yard.'), ([[70, 55], [75, 55], [75, 58], [70, 58]], 'The drill ground.')):
    S['ground'].append({'material': 'dirt', 'polygon': _pg, 'notes': _nt})
for _g in S['ground']:
    if _g.get('notes') == 'The west downs.': _g['material'] = 'grass_patchy'
    if _g.get('notes') in ('The frozen north-west crags.', 'The frozen north-east crags.', 'The east ridge: stone and scree.'): _g['material'] = 'grass_patchy'
    if _g.get('notes') == 'The dark foothills round the cave.': _g['polygon'] = [[86, 83], [89, 83], [89, 86], [86, 86]]
    if _g.get('notes') == 'The marsh round the tarn.': _g['polygon'] = [[34, 43], [41, 43], [42, 52], [38, 54], [34, 53]]
for _r in S['roads']:   # only the way down from the gate and the street are wide enough for a wagon
    if _r['link'] == 'link:valley_road': _r['width'] = 'lane'
    if _r['link'] in ('link:pass_road', 'link:camp_street', 'link:valley_road', 'link:valley_path'): _r['surface'] = 'cobbles'   # Ironfist's men laid stone first of all
for _pg in ([[27, 86], [33, 86], [35, 91], [30, 93], [26, 90]], [[36, 96], [43, 95], [45, 101], [38, 103]]):
    S['ground'].append({'material': 'grass_patchy', 'polygon': _pg, 'notes': 'Thin turf between the needles.'})
S['ground'].append({'material': 'grass_patchy', 'polygon': [[85, 103], [86, 100], [88, 98], [92, 98], [94, 100], [95, 103], [94, 106], [92, 108], [88, 108], [86, 106]], 'notes': 'The top of the mesa: turf, not beach.'})
S['scatter'].append({'id': 'scatter:camp_flowers', 'kinds': {'6Flower02': 2, '6Flower07': 2}, 'count': 26, 'spacing': 0.8, 'polygon': [[45, 70], [60, 70], [60, 86], [55, 90], [45, 88]]})
S['scatter'].append({'id': 'scatter:fold_flowers', 'kinds': {'6Flower02': 1, '6Flower07': 2}, 'count': 18, 'spacing': 0.8, 'polygon': [[56, 90], [66, 88], [70, 94], [66, 99], [56, 99]]})
import math as _m
_CV = ['tentwal1', 'tentwal2']
def _hearth(name, at, spots, extra=()):
    _deco('hearth_' + name, at, 'cmpfyr00', title=T('hearth_t', "A family's fire"))
    for _k, (_dx, _dy) in enumerate(spots):
        _st('fam_%s%d' % (name, _k), 'tent', at=[round(at[0] + _dx, 2), round(at[1] + _dy, 2)], size=[272, 336], turn=round(_m.degrees(_m.atan2(_dx, -_dy)) / 15) * 15, height=264, wall_height=136, lean=20, open=False,
            textures={'canvas': _CV[_k % 2], 'inner': 'tentwal1', 'pole': 'CedVWal1', 'door': 'tentdor1'}, title=T('fam_tent', "A family's tent"), hint=T('fam_tent', "A family's tent"), hint_shared=True)
    for _k, (_d, _dx, _dy) in enumerate(extra): _deco('fam_%s_x%d' % (name, _k), [round(at[0] + _dx, 2), round(at[1] + _dy, 2)], _d)
_hearth('a', [60.4, 50.0], [(-0.8, -0.75), (0.75, -0.9), (-0.9, 0.75)], [('7dec16', -0.95, 0.05), ('Bucket', 0.0, -0.75)])
_hearth('b', [67.4, 50.0], [(-0.8, -0.8), (0.75, -0.85), (0.95, 0.7)], [('smlbarel', -0.7, 0.35), ('bag01', 0.05, 0.75)])
_hearth('c', [69.0, 59.3], [(-0.65, 1.05), (0.75, 0.95), (1.0, -0.55)], [('7dec16', -0.8, 0.15)])
_hearth('d', [54.2, 57.2], [(-0.9, -0.75), (0.45, -1.05), (-0.95, 0.65)], [('floursac', 0.6, -0.1), ('bag_A', -0.3, 0.75)])
_st('garden_rail', 'fence', line=[[55.7, 55.15], [57.0, 55.15], [57.0, 56.0], [55.7, 56.0]], closed=False, post=16, rails=2, every=224, textures=FENCE_TEX, title=T('garden_t', 'A kitchen garden'))
for _k in range(3):
    _st('garden_bed%d' % _k, 'platform', at=[56.35, round(55.3 + .25 * _k, 2)], size=[512, 72], height=20, textures={'top': '6dirttyl', 'wall': 'bmplnk'}, title=T('garden_t', 'A kitchen garden'),
        effects=[{'text': T('s_garden', 'Turnips, onions, and a row of something nobody recognises. The label reads: found by the gate, let us see.')}])
    for _j in range(4): _deco('garden_%d%d' % (_k, _j), [round(55.99 + .24 * _j, 2), round(55.3 + .25 * _k, 2)], ('6Flower02', '6Flower07', '6Flower02')[_k], **{'raise': 20})
for _k, _p in enumerate(([57.9, 53.4], [69.8, 54.4], [61.4, 60.7], [66.8, 60.8], [70.3, 47.8], [58.2, 48.9])): _deco('camp_tree%d' % _k, _p, ('6tree01', '6tree03', '6tree04')[_k % 3])
for _i, _mm, _p, _n in (('fam_folk_a', '595', [60.9, 50.6], 2), ('fam_folk_b', '607', [66.9, 50.7], 2), ('fam_folk_c', '595', [68.6, 58.7], 2), ('fam_folk_d', '607', [54.8, 57.7], 2), ('gardener', '595', [55.4, 55.6], 1)):
    S['actors'].append({'id': 'actor:' + _i, 'monster': _mm, 'at': _p, 'count': _n, 'spread': 0.3, 'group': G['folk'], 'hostile': False})

# ---- Heroes I's own sounds on Heroes I's own things (assets/audio, numbers in sound_src/index.json)
_SND = {'spring': 24, 'drink_pool': 24, 'drink_tarn': 24, 'faerie_ring': 8, 'scroll_tree': 8, 'mine_saw_site': 23, 'mine_ore_site': 23, 'mine_sul_site': 23, 'b_shrine_stone': 27, 'b_tavern_pot': 47,
        'stele_1': 14, 'stele_2': 14, 'stele_3': 14, 'dig_spot': 28, 'rift1': 16, 'rift2': 16, 'rift3': 16, 'mesa_slab': 16, 'sword_slab': 16, 'oak_slab': 16, 'grave': 11, 'relic_2': 11, 'dragoon_bones': 11,
        'strongbox_1': 28, 'strongbox_2': 28, 'strongbox_3': 28, 'supply_wagon': 17, 'timber_cart': 17, 'lookout': 9, 'wreck': 20, 'fold_cot': 22, 'relic_1': 13, 'relic_3': 13, 'sword_stone': 28,
        'heroes_obelisk_1': 21, 'heroes_obelisk_2': 21, 'heroes_obelisk_3': 21, 'heroes_obelisk_4': 21}
for _x in S['structures']:
    _n = _SND.get(_x['id'][6:])
    if _n and _x.get('effects'): _x['effects'] = [{'lua': 'evt.PlaySound(%d)' % (43000 + _n)}] + list(_x['effects'])

# the slope's trees leave the doors open to the eye: cave mouth, stable yard, the guild's rock
_new = []
for _x in S.get('scatter', []):
    if _x.get('id') == 'scatter:slope_pines_e':
        for _k, (_a, _b, _c, _d, _n) in enumerate(((86, 62, 96, 74, 20), (93, 74, 96, 80, 4), (89, 80, 96, 92, 14), (94, 92, 96, 96, 2), (86, 79, 89, 82, 3))):
            _y = dict(_x); _y.update(id='scatter:slope_pines_e%d' % _k, count=_n, polygon=[[_a, _b], [_c, _b], [_c, _d], [_a, _d]]); _new.append(_y)
        continue
    if _x.get('id') == 'scatter:dead_foothills': _x['polygon'] = [[76, 75], [87, 75], [87, 79], [93, 79], [93, 82], [84, 82], [84, 87], [89, 87], [89, 91], [81, 95], [76, 89]]; _x['count'] = 20
    _new.append(_x)
S['scatter'] = _new
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wilds91.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plots91.py'), encoding='utf-8').read())
