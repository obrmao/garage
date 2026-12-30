"""Shapes for an engine bay without a scan: boxes with round corners, bolts in a row, pulleys and the belts round them. Use it from a car's own script, after shapes."""
import math

import shapes as s  # the shape tools of the Ram; brings bpy
import numpy as np

m, steel = s.m, s.steel
belt = m.material('belt', (.018, .018, .018), 0, .8)


def block(lo, hi, mat, r=.15, axis='y'):
    """A box with round corners seen along one axis."""
    a, b = {'x': (2, 1), 'y': (0, 2), 'z': (0, 1)}[axis]
    k = 'xyz'.index(axis)
    return s.prism(s.round_off([(lo[a], lo[b]), (hi[a], lo[b]), (hi[a], hi[b]), (lo[a], hi[b])], r, 6), axis, lo[k], hi[k], mat)


def bolts(places, way, size=.07, length=.25):
    return [s.bolt(p, way, size, length) for p in places]


def pulley(y, z, r, x, w=.24, mat=steel):
    prof = [(.05, x - w * .3), (r * .55, x - w * .3), (r * .8, x + w * .1), (r * .86, x - w / 2), (r, x - w / 2), (r, x + w / 2), (.05, x + w / 2)]
    return s.lathe(prof, y, z, mat, 48)


def loop(wheels, x, w=.2, t=.045):
    """A belt round pulleys given as (y, z, radius), in order, all touched from outside."""
    pts = np.array([(y + r * math.sin(a), z + r * math.cos(a)) for y, z, r in wheels for a in np.linspace(0, 2 * math.pi, 120)])
    P = sorted(map(tuple, pts))                              # the outline round all of them
    turn = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    half = []
    for seq in (P, P[::-1]):
        h = []
        for p in seq:
            while len(h) > 1 and turn(h[-2], h[-1], p) <= 0:
                h.pop()
            h.append(p)
        half += h[:-1]
    q = np.array(half)
    c = q.mean(0)
    d = np.roll(q, -1, 0) - np.roll(q, 1, 0)
    nrm = np.c_[d[:, 1], -d[:, 0]] / np.linalg.norm(d, axis=1)[:, None]
    nrm *= np.sign(np.sum(nrm * (q - c), 1))[:, None]
    e = q + nrm * t
    k = len(q)
    vs = [m.at(x + a, *p) for a, src in ((-w / 2, q), (w / 2, q), (w / 2, e), (-w / 2, e)) for p in src]
    return m.add('tool', vs, [(r * k + i, r * k + (i + 1) % k, ((r + 1) % 4) * k + (i + 1) % k, ((r + 1) % 4) * k + i) for r in range(4) for i in range(k)], belt)
