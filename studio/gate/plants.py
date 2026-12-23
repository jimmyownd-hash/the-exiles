# What grows: oaks in the knight's meadows, red and rose woods for the sorceress, black pines and bare snow trees for the warlock,
# thorn, dead wood and cactus in the badlands, rushes and drowned trees along the lake. Nothing in a road, a camp or the town.
OAK = {'6tree01': 4, '6tree02': 3}; RED = {'6tree03': 3, '6tree04': 4, '6tree05': 0.3}; _f = bool(os.environ.get('NO_HOUSES')); SNOW = {'rock12': 1} if _f else {'the_exiles_snowpine': 5, 'the_exiles_snowfir': 3, 'the_exiles_snowsap': 3, '6tree28': 1}; DRY = {'6tree28': 3, 'tree27': 2, 'tree26': 1}; CAC = {'Cac2': 1, 'Cac15': 1, 'Cac18': 1, 'Cac9': 1}
RED = {k: int(v * 10) for k, v in RED.items()}; SNOW = {k: v for k, v in SNOW.items() if v}
CLEAR = [(28, 101, 3.4), (100, 27, 3.2), (28.5, 26, 4), (33, 30.4, 2), (102.6, 95.6, 1.8), (95.2, 84.4, 1.6), (92.4, 83, 1.6), (98.6, 97.2, 1.8), (87.4, 93.6, 1.6), (97.5, 95.2, 1.4), (60, 60, 12.4), (97.4, 91.8, 5), (45.0, 60, 6.5), (40, 58, 8), (41, 65, 5), (78.2, 77.6, 2.4), (87.4, 61.4, 2.8), (75.4, 35.4, 2.2), (72.4, 86, 2.4), (36.8, 76.6, 2.6), (85.6, 51.8, 2), (89.4, 38.6, 1.4), (62, 25.6, 3), (62, 101.6, 2.4), (66.4, 83.4, 1.8), (55.2, 36.3, 2.2), (65, 37.5, 4), (106, 92.5, 2.5), (31, 35, 3)]
CLEAR = CLEAR + HOST_CLEAR
from shapely.geometry import Polygon as _P, Point as _Pt, LineString as _L
from shapely.ops import unary_union as _U
_wat = _U([_P(b['polygon']).buffer(0) for b in S['water']['bodies']])
from shapely.geometry import box as _bx
_sheer = _U([_bx(x, y, x + 1, y + 1) for y in range(17, 111) for x in range(17, 111) if H[y:y + 2, x:x + 2].max() - H[y:y + 2, x:x + 2].min() > 620])   # no tree on a brink
_no = _U([_Pt(x, y).buffer(r, 8) for x, y, r in CLEAR] + [_L(r['line']).buffer(.75) for r in S['roads']] + [_wat.buffer(.3), _sheer])
def grow(i, kinds, density, spacing, poly, no=True, **kw):
    g = (_P(poly) if isinstance(poly, list) else poly).buffer(0); g = g.difference(_no) if no else g; k = 0
    for q in getattr(g, 'geoms', None) or [g]:
        parts = [q] if not q.interiors else [z for x in range(int(q.bounds[0]), int(q.bounds[2]) + 1, 5) for zz in [q.intersection(_P([(x, 0), (x + 5, 0), (x + 5, 128), (x, 128)]))] for z in (getattr(zz, 'geoms', None) or [zz]) if z.geom_type == 'Polygon']
        for z in parts:
            if z.interiors: z = _P(z.exterior)
            n = int(z.area * density + .5)
            if z.area < 1.0 or n < 1: continue
            k += 1; z = z.simplify(.12); scatter('%s_%d' % (i, k), kinds, n, spacing, [[round(a, 2), round(b, 2)] for a, b in list(z.exterior.coords)[:-1]], **kw)
NE = [[78, 41], [80, 32], [86, 26], [92, 20], [104, 17], [109, 20], [108, 27], [103, 37], [92, 42], [84, 44]]; NW = [[20, 20], [28, 19.5], [40, 24], [44, 34], [46, 41], [41, 46], [34, 41], [25, 38], [20, 30]]
SW = [[19, 101], [22, 91], [32, 87], [39, 81], [45, 77], [47, 82], [42, 91], [40, 101], [28, 109], [19, 109]]; SE = [[78, 75], [88, 81], [96, 85], [109, 86], [109, 97], [98, 98], [88, 96], [79, 84]]
sector = lambda a0, a1, r0, r1: [list(_l.pol(a, max(_l.shore(a), 19) + r0)) for a in range(a0, a1 + 1, 6)] + [list(_l.pol(a, max(_l.shore(a), 19) + r1)) for a in range(a1, a0 - 1, -6)]
grow('ne', RED, .62, .95, NE); grow('ne_shore', RED, .35, 1.1, sector(-84, -6, 1.0, 5.0)); grow('ne_cliff', RED, .16, 1.3, sector(-84, -6, 5.0, 14), steep=True); grow('ne_under', {'mushrm01': 1, 'mushrm02': 1, 'mushrm03': 1}, .16, .7, NE)
grow('nw', SNOW, .36, 1.15, NW); grow('nw_cliff', SNOW, .20, 1.2, sector(-150, -96, 4.0, 16), steep=True); grow('nw_shore', SNOW, .16, 1.4, sector(-138, -96, 1.0, 4.4)); grow('nw_rock', {'6rock01': 3, 'rock65': 1}, .08, 1.3, NW)
grow('sw', DRY, .10, 1.7, SW); grow('sw_cac', CAC, .12, 1.4, SW); grow('sw_rock', {'6rock01': 4, 'rock68': 1, 'rock65': 1}, .16, 1.1, SW); grow('sw_shore', DRY, .10, 1.7, sector(96, 144, 1.2, 6.0)); grow('sw_cliff', {'6rock01': 1}, .10, 1.4, sector(96, 150, 5.0, 16), steep=True)
grow('se', dict(OAK, **{'6tree09': 2} if False else OAK), .16, 1.5, SE); grow('se_fl', {'6Flower02': 2, '6Flower07': 2}, .30, .7, SE); grow('se_shore', OAK, .20, 1.4, sector(6, 84, 1.2, 5.4)); grow('se_cliff', OAK, .10, 1.5, sector(6, 84, 5.4, 15), steep=True)
grow('rushes', {'rush03': 1}, 1.5, .45, sector(-168, 168, -.1, 1.1), no=False); grow('drowned', {'swptree1': 2, 'swptree2': 2, 'swptree4': 1}, .10, 1.5, sector(-88, 84, .4, 2.2)); grow('drowned_sw', {'6tree28': 1}, .10, 1.6, sector(90, 160, .4, 2.0)); grow('drowned_nw', {'6tree28': 1}, .08, 1.7, sector(-140, -98, .4, 2.0))
_iw = _wat.buffer(-.5); S['scatter'].append({'id': 'scatter:drowned_w', 'kinds': {'swptree1': 1, '6tree28': 2}, 'count': 9, 'spacing': 2.5, 'on': 'water', 'polygon': [[62, 73], [66, 80], [54, 80], [52, 74]]})
S['scatter'].append({'id': 'scatter:rocks_w', 'kinds': {'6rock01': 1}, 'count': 7, 'spacing': 2.0, 'on': 'water', 'polygon': [[74, 52], [80, 56], [80, 64], [75, 68], [73, 60]]})
grow('town_fl', {'6Flower02': 1, '6Flower07': 1}, .22, .7, _Pt(60, 60).buffer(9.4).difference(_Pt(60, 60).buffer(5.4)), no=False)
for _k, _n in enumerate(('tree16', 'tree17', '6tree29', '6tree30', '6tree19', 'tree20', 'tree24', 'tree03', 'tree01', 'tree12', 'tree09', 'tree15')):
    if os.environ.get('TREES'): deco('cat_%d' % _k, [98 + (_k % 6) * .9, 90.6 - (_k // 6) * 1.2], _n)
grow('hollow', {'6tree05': 1, 'mushrm03': 2, 'mushrm01': 2}, .4, .9, circle(62, 100, 5)); grow('trail', {'6rock01': 2, '6tree28': 1}, .10, 1.2, [[38, 22], [88, 20], [88, 28], [38, 28]], steep=True)
