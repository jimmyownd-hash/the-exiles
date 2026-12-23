"""Who fights, and how: exec'd after the yards (free, _busy) and before the plants. host() sets a band on ground the party
can walk to; every member has a part (host_talk.py writes the parts as behaviours) and belongs to a camp, which hears its
own alarm. host.json: [place in the actor list, monster, part, camp], read by tools/gen400.py. HOST_CLEAR: no trees there."""
_ROLES, HOST_CLEAR, _HP, _AMB = {}, [], [], []
_WT = _U2([_P2(b['polygon']).buffer(.35) for b in S['water']['bodies']]) if S['water']['bodies'] else _P3(0, 0)
def _walk():
    s = S['points'][0]['at']; q = [(int(s[1]), int(s[0]))]; ok = {q[0]}
    while q:
        j, i = q.pop()
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            y, x = j + a, i + b
            if 19 <= y < 109 and 19 <= x < 109 and (y, x) not in ok and abs(H[y, x] - H[j, i]) < 400: ok.add((y, x)); q.append((y, x))
    return ok
_OK = _walk()
def stand(at, r=.3, reach=2.6, level=None, tilt=130):
    d = 0
    while d <= reach:
        for t in range(max(1, round(d * 14))):
            a = 6.283 * t / max(1, round(d * 14)) + d; p = [round(at[0] + d * math.cos(a), 2), round(at[1] + d * math.sin(a), 2)]
            if (round(p[1]), round(p[0])) in _OK and not _WT.intersects(_P3(p).buffer(r)) and all(math.dist(p, q) > .62 for q in _HP) and free(p, r, road=False, tilt=tilt) and (level is None or abs(hz(*p) - level) < 260): return p
        d += .22
def part(role, camp, *ids):   # a part for somebody who is there already
    for i in ids: assert any(a['id'] == 'actor:' + i for a in S['actors']), i; _ROLES['actor:' + i] = (role, camp)
def host(camp, gid, key, at, parts, hidden=False, clear=1.0, spread=None, hostile=True, level=True):
    """parts: (monster, part, how many[, (dx, dy)])"""
    n = 0; tot = sum(p[2] for p in parts); sp = spread or .55 + .33 * math.sqrt(tot); c = stand(at, .3, 3.2); assert c, (key, at); z = hz(*c) if level else None; got = []
    for m, role, cnt, *o in parts:
        for k in range(cnt):
            a = 2.4 * n + camp; r = sp * math.sqrt((n + .3) / tot); q = [c[0] + o[0][0], c[1] + o[0][1]] if o else [c[0] + r * math.cos(a), c[1] + r * math.sin(a)]; p = stand(q, .28, 2.0, None if o else z); n += 1
            if not p: _lost.append((key, m)); continue
            i = '%s_h%d' % (key, n); actor(i, m, p, group=gid, hostile=hostile, **({'hidden': True} if hidden else {})); _ROLES['actor:' + i] = (role, camp); _HP.append(p); got.append(p)
    if clear: HOST_CLEAR.append((c[0], c[1], sp * clear + .5))
    return c
def ambush(gid, at, r, en, zh): T(en, zh); _AMB.append([gid, round((at[0] - 64) * 512), round((64 - at[1]) * 512), int(r * 512), en])
def host_done():
    al = [a['id'] for a in S['actors']]; json.dump({'roles': [[al.index(i), str(S['actors'][al.index(i)]['monster']), r, c] for i, (r, c) in _ROLES.items()], 'ambush': _AMB, 'count': len(al)}, open(HERE + '/host.json', 'w'), ensure_ascii=False)
    print('host: %d actors, %d with a part, %d hostile, lost %s' % (len(al), len(_ROLES), sum(a.get('hostile', True) for a in S['actors']), [q for q in _lost if len(q) == 2 and not isinstance(q[1], list)]))
