"""A car's body as one smooth closed surface, and panels cut from it along lines drawn on it. For a car that has no 3D scan yet.

Use it from a car's build.py, after shapes: say how far a point is outside the body, then draw the panels.

    import surface as f
    f.use(depth, mid, nose, tail, lamp)

`depth(x, y, z)` is below 0 inside. mid is a height inside the body, nose and tail are the places on its length from which the front and the rear are mapped, and lamp is a point behind the left headlight."""
import math

import shapes as s  # the shape tools of the Ram; brings bpy
import numpy as np
from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt

m = s.m
depth = MID = NOSE = TAIL = LAMP = None


def use(depth_, mid, nose_, tail_, lamp):
    """Set the body all other functions here work on."""
    global depth, MID, NOSE, TAIL, LAMP
    depth, MID, NOSE, TAIL, LAMP = depth_, mid, nose_, tail_, np.array(lamp)


tab = lambda v, pairs: np.interp(v, *zip(*sorted(pairs)))


def soft(v, pairs, w=.45):
    """The table with its bends rounded."""
    return np.mean([tab(np.asarray(v, float) + d, pairs) for d in np.linspace(-w, w, 9)], 0)


def bend(a, b, k):
    """The larger of two depths, with a round edge between them."""
    h = np.maximum(k - np.abs(a - b), 0) / k
    return np.maximum(a, b) + h * h * k / 4


def reach(start, way, g=0):
    """Where rays from inside leave the surface that lies `g` outside the body."""
    start, way = np.broadcast_arrays(np.asarray(start, float), np.asarray(way, float))
    lo, hi = np.zeros(len(start)), np.full(len(start), 14.)
    for _ in range(40):
        mid = (lo + hi) / 2
        inside = depth(*(start + way * mid[:, None]).T) < g
        lo, hi = np.where(inside, mid, lo), np.where(inside, hi, mid)
    return start + way * lo[:, None]


# a flat map of the surface for each way to look at it, in lengths: round the length of the car, round the nose, and round the tail
MAPS = {
    'ring': (lambda p: np.c_[((np.arctan2(p[:, 1] - MID, p[:, 0]) + math.pi / 2) % (2 * math.pi) - math.pi / 2) * 8, p[:, 2]],
             lambda q, g: reach(np.c_[0 * q[:, 0], 0 * q[:, 0] + MID, q[:, 1]], np.c_[np.cos(q[:, 0] / 8), np.sin(q[:, 0] / 8), 0 * q[:, 0]], g)),
    'nose': (lambda p: np.c_[np.arctan2(p[:, 0], p[:, 2] - NOSE) * 8, p[:, 1]],
             lambda q, g: reach(np.c_[0 * q[:, 0], q[:, 1], 0 * q[:, 0] + NOSE], np.c_[np.sin(q[:, 0] / 8), 0 * q[:, 0], np.cos(q[:, 0] / 8)], g)),
    'tail': (lambda p: np.c_[np.arctan2(p[:, 0], TAIL - p[:, 2]) * 8, p[:, 1]],
             lambda q, g: reach(np.c_[0 * q[:, 0], q[:, 1], 0 * q[:, 0] + TAIL], np.c_[np.sin(q[:, 0] / 8), 0 * q[:, 0], -np.cos(q[:, 0] / 8)], g)),
    'lamp': (lambda p: np.c_[np.arctan2(p[:, 0] - LAMP[0], p[:, 2] - LAMP[2]), np.arctan2(p[:, 1] - LAMP[1], np.hypot(p[:, 0] - LAMP[0], p[:, 2] - LAMP[2]))] * 5,
             lambda q, g: reach(np.tile(LAMP, (len(q), 1)), np.c_[np.cos(q[:, 1] / 5) * np.sin(q[:, 0] / 5), np.sin(q[:, 1] / 5), np.cos(q[:, 1] / 5) * np.cos(q[:, 0] / 5)], g)),
}


# ---- lines on the surface, drawn from the side (z, y), from above (x, z), from the front and from behind (x, y)
def fine(pts, step=.3):
    """More points along straight pieces."""
    done = []
    for a, b in zip(np.array(pts[:-1], float), np.array(pts[1:], float)):
        done += [tuple(a + (b - a) * t) for t in np.linspace(0, 1, max(2, int(np.linalg.norm(b - a) / step) + 1))[:-1]]
    return done + [tuple(pts[-1])]


def curve(*pts):
    """A smooth line through points."""
    P, done = [np.array(p, float) for p in pts], []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for t in np.linspace(0, 1, max(3, int(np.linalg.norm(c - b) / .25) + 1))[:-1]:
            done.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return done + [tuple(P[-1])]


def on(pts, start, way):
    return [tuple(p) for p in reach([start(*p) for p in pts], np.tile(np.array(way, float), (len(pts), 1)))]


side = lambda pts: on(fine(pts), lambda z, y: (0, y, z), (1, 0, 0))
top = lambda pts: on(fine(pts), lambda x, z: (x, 5, z), (0, 1, 0))
nose = lambda pts: on(fine(pts), lambda x, y: (x, y, NOSE - 1.5), (0, 0, 1))
tail = lambda pts: on(fine(pts), lambda x, y: (x, y, TAIL + 3), (0, 0, -1))
mirror = lambda line: line + [(-x, y, z) for x, y, z in line[::-1]]
closed = lambda pts: pts + pts[:1]
rounded = lambda pts, r: closed(s.round_off(pts, r, 7))


def within(q, loop):
    a, b = loop, np.roll(loop, -1, 0)
    hit = np.zeros(len(q), bool)
    for (x0, y0), (x1, y1) in zip(a, b):
        if y0 != y1:
            hit ^= ((y0 > q[:, 1]) != (y1 > q[:, 1])) & (q[:, 0] < (x1 - x0) * (q[:, 1] - y0) / (y1 - y0) + x0)
    return hit


def tidy(loop):
    """Without points that sit on each other."""
    done = [loop[0]]
    for p in loop[1:]:
        if np.linalg.norm(p - done[-1]) > .02:
            done.append(p)
    return np.array(done[:-1] if np.linalg.norm(done[0] - done[-1]) <= .02 else done)


def piece(name, how, loop, mat, holes=(), g=0, gap=.035, edge=.16, step=.5):
    """The piece of the surface inside a line, `g` above the body, with an edge that goes `edge` inward. `gap` is left free all round."""
    flat, solid = MAPS[how]
    loops = [tidy(flat(np.array(line, float))) for line in (loop, *holes)]
    loops = [tidy(np.array(s.inset([tuple(p) for p in q], gap if i == 0 else -gap))) if gap else q for i, q in enumerate(loops)]
    lo, hi = loops[0].min(0), loops[0].max(0)
    grid = np.array([(a + (step / 2 if j % 2 else 0), b) for j, b in enumerate(np.arange(lo[1], hi[1], step * .87)) for a in np.arange(lo[0], hi[0], step)])
    keep = within(grid, loops[0])
    for q in loops[1:]:
        keep &= ~within(grid, q)
    rims = np.concatenate([(q + t * (np.roll(q, -1, 0) - q)) for q in loops for t in (0, .5)])
    grid = grid[keep]
    if len(grid):
        grid = grid[np.array([np.min(np.hypot(*(rims - p).T)) > step * .4 for p in grid])]
    points, edges = [], []
    for q in loops:
        n, k = len(q), len(points)
        points += [Vector(p) for p in q]
        edges += [(k + i, k + (i + 1) % n) for i in range(n)]
    border = len(points)
    points += [Vector(p) for p in grid]
    verts, _, tris, origin, _, _ = delaunay_2d_cdt(points, edges, [], 0, 1e-5)
    q = np.array([tuple(v) for v in verts])
    middle = np.array([q[list(t)].mean(0) for t in tris])
    ok = within(middle, loops[0])
    for hole in loops[1:]:
        ok &= ~within(middle, hole)
    faces = [tuple(t) for t, k in zip(tris, ok) if k]
    P = solid(q, g)
    V, F = [m.at(*p) for p in P], list(faces)
    if edge:
        new = {}
        for i, o in enumerate(origin):
            for j in o:
                if j < border:
                    new[j] = i
        inner = solid(q, g - edge)
        k = len(V)
        V += [m.at(*p) for p in inner]
        F += [(new[a], new[b], k + new[b], k + new[a]) for a, b in edges if a in new and b in new and new[a] != new[b]]
    o = m.add(name, V, F, mat)
    c = np.mean([tuple(f.center) for f in o.data.polygons[:len(faces)]], 0)
    core = m.at(*LAMP) if how == 'lamp' else Vector((0, c[1] if how == 'ring' else -(NOSE if how == 'nose' else TAIL), MID if how == 'ring' else c[2]))
    if sum((f.center - core).dot(f.normal) * f.area for f in o.data.polygons) < 0:
        o.data.flip_normals()
    return o


def strip(line, how, r, mat, g=0, flatten=None):
    """A rod that lies on the surface along a line."""
    flat, solid = MAPS[how]
    q = tidy(flat(np.array(line, float)))
    if np.linalg.norm(np.subtract(line[0], line[-1])) < .02:
        q = np.concatenate([q, q[:2]])                       # a ring closes on itself
    return s.tube('tool', [tuple(p) for p in solid(q, g)], r, mat, ry=flatten, sides=10, bend=False)


def pad(name, spine, w, mat, n=22):
    """A cushion along a line seen from the side. spine: (z, y, half thickness, share of the width)."""
    P = np.array(spine, float)
    rings = []
    for i, (z, y, h, k) in enumerate(P):
        d = P[min(i + 1, len(P) - 1), :2] - P[max(i - 1, 0), :2]
        d = d / np.linalg.norm(d)
        rings.append([(w * k * math.copysign(abs(math.cos(a)) ** .5, math.cos(a)), y + d[0] * h * math.copysign(abs(math.sin(a)) ** .7, math.sin(a)), z - d[1] * h * math.copysign(abs(math.sin(a)) ** .7, math.sin(a))) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)])
    return s.loft(name, rings, mat)


def chair(name, x, z, y, w, cloth, trim, tall=1.):
    """A simple seat."""
    bits = [pad('tool', [(z + 2.6, y, .1, .8), (z + 2.45, y + .05, .45, .97), (z + 1, y, .55, 1), (z - 1.6, y - .15, .55, 1), (z - 2.3, y - .15, .3, .9)], w, cloth),
            pad('tool', [(z - 1.9, y - .1, .2, .85), (z - 2.1, y + .5, .5, 1), (z - 2.6, y + 2.2 * tall, .48, 1), (z - 3.25, y + 4.6 * tall, .4, .92), (z - 3.4, y + 5.3 * tall, .25, .72)], w, cloth),
            pad('tool', [(z - 3.4, y + 5.65 * tall, .12, .5), (z - 3.42, y + 5.85 * tall, .32, .6), (z - 3.5, y + 6.6 * tall, .32, .58), (z - 3.52, y + 6.85 * tall, .12, .45)], w, cloth),
            s.box((-w * .8, 2.4, z - (1.8 if z > -15 else 1.0)), (w * .8, y - .3, z + 1.8), trim)]
    bits += [s.rod((q * w * .3, y + 5.1 * tall, z - 3.35), (q * w * .3, y + 5.9 * tall, z - 3.43), .07, s.steel, 10) for q in (-1, 1)]
    o = s.one(name, *bits)
    for v in o.data.vertices:
        v.co.x += x
    return o
