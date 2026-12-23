"""What grows: grow(name, kinds, per cell, apart, outline). CLEAR: (x, y, r) where nothing does."""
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
