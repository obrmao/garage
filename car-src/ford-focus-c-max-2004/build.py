"""Builds the 3D files of the 2004 Ford Focus C-Max 1.8. Needs: pip install bpy. Run from the repo's folder:

    python3 car-src/ford-focus-c-max-2004/build.py OUT_FOLDER [--pictures]

It writes base.glb (wheels and floor), body.glb, cabin.glb, cabin_trim.glb and jacking.glb (the car's jack, a chock and ramps). App units: 1 = 10 cm, x to the car's left, y up, z forward, 0 at the middle of the front axle on the ground.

The body is one smooth closed surface, `depth`, made from the car's outline seen from the side, from above and from the front.
Every panel, window and lamp is a piece of that surface, cut along lines drawn on it."""
import math
import os
import sys

sys.path[:0] = ['car-src/tools', 'car-src/ram-1500-2023']
import shapes as s  # noqa: E402  (the shape tools of the Ram; brings bpy)
import numpy as np  # noqa: E402
from mathutils import Vector  # noqa: E402
from mathutils.geometry import delaunay_2d_cdt  # noqa: E402

m, out = s.m, sys.argv[1]
os.makedirs(out, exist_ok=True)

# ---- published sizes
BASE, REAR = 26.4, -34.48                                    # the front overhang, 88.5 cm, is read off photos
TIRE, TIRE_W, RIM = 3.16, 2.05, 2.03                         # 205/55R16
TRACK = (15.35, 15.31)
AXLES = (0, -BASE)

paint = m.material('paint_silver', (.36, .39, .42), .45, .34)
black, dark, chrome, rubber = s.black, s.dark, s.chrome, s.rubber
glass, tint = s.glass, s.clear('glass_rear', (.02, .025, .03), .6)
trim = m.material('cabin_grey', (.17, .175, .185), 0, .85)
light = m.material('headliner', (.52, .52, .5), 0, .9)
cloth = m.material('seat_cloth', (.06, .065, .08), 0, .95)
navy = m.material('badge_navy', (.01, .035, .16), .3, .3)
alloy = m.material('alloy', (.6, .61, .63), .8, .3)

# ---- the surface
tab = lambda v, pairs: np.interp(v, *zip(*sorted(pairs)))


def soft(v, pairs, w=.45):
    """The table with its bends rounded."""
    return np.mean([tab(np.asarray(v, float) + d, pairs) for d in np.linspace(-w, w, 9)], 0)


TOP = [(9.5, 7.0), (7.9, 7.95), (7, 8.5), (6, 8.95), (4, 9.75), (2, 10.35), (0, 10.8), (-1.2, 11.0), (-3, 11.95), (-5, 12.95), (-7, 13.85), (-9.2, 14.65), (-11, 15.15), (-13, 15.6),
       (-15, 15.85), (-17, 15.95), (-20, 15.9), (-24, 15.65), (-28, 15.2), (-31, 14.75), (-33, 14.4), (-35, 14.0)]
SIDE = [(1.5, 8.45), (2.3, 8.65), (3, 8.78), (4.5, 8.95), (6, 9.08), (7, 9.1), (8, 9.06), (9, 8.93), (9.9, 8.7), (11, 8.33), (12, 7.97), (13, 7.57), (14, 7.12), (15, 6.6), (16, 6.0)]
FRONT = [(1.5, 8.2), (2.5, 8.55), (3.5, 8.78), (4.5, 8.85), (5.5, 8.8), (6.5, 8.6), (7.2, 8.35), (7.8, 8.02), (8.4, 7.5), (9.5, 6)]
FRONT_BEND = [(0, 0), (1.5, .05), (3, .28), (4, .55), (5, .98), (6, 1.65), (7, 2.75), (7.8, 4.1), (8.5, 5.9), (9.2, 9)]
BACK = [(1.5, -33.6), (2.5, -34.1), (3.5, -34.4), (4.5, -34.48), (5.4, -34.42), (6, -34.15), (7, -34.05), (8.5, -33.95), (10, -33.65), (12, -32.95), (14, -32.1), (15, -31.6)]
BACK_BEND = [(0, 0), (2, .06), (4, .28), (5.5, .62), (6.5, 1.0), (7.3, 1.55), (8, 2.3), (8.6, 3.5), (9.2, 6)]


def bend(a, b, k):
    """The larger of two depths, with a round edge between them."""
    h = np.maximum(k - np.abs(a - b), 0) / k
    return np.maximum(a, b) + h * h * k / 4


def depth(x, y, z):
    """How far a point is outside the body, roughly. Below 0 is inside."""
    x = np.abs(x)
    flare = sum(.13 * np.clip(1 - np.abs(np.hypot(y - TIRE, z - a) - 3.6) / 1.1, 0, 1) ** 2 for a in AXLES)
    wide = soft(y, SIDE) * soft(z, [(8, .985), (3, .99), (-3, 1), (-22, 1), (-30, .975), (-35, .955)], 1.5) + flare
    top = soft(z, TOP) - .55 * (x / 7) ** 2.4
    slope = np.hypot(1, (soft(z + .1, TOP) - soft(z - .1, TOP)) / .2)
    front = soft(y, FRONT, .3) - tab(x, FRONT_BEND)
    back = soft(y, BACK, .25) + tab(x, BACK_BEND)
    d = bend(x - wide, (y - top) / slope, 1.5)
    d = bend(d, (z - front) * .8, .7)
    return bend(d, (back - z) * .85, .5)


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
MID, NOSE, TAIL = 6.5, .5, -27.0
LAMP = np.array([3.6, 5.8, 2.9])                             # a point behind the left headlight, for its own map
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
nose = lambda pts: on(fine(pts), lambda x, y: (x, y, -1), (0, 0, 1))
tail = lambda pts: on(fine(pts), lambda x, y: (x, y, -24), (0, 0, -1))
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


both, one, box, rod, tube = s.both, s.one, s.box, s.rod, s.tube
groups = {'body': [], 'base': [], 'cabin': [], 'cabin_trim': [], 'jacking': []}


def put(group, o, twin=False):
    groups[group].extend(both(o) if twin else [o])
    return o


# ---- the lines the panels share
arch = lambda a, d0, d1, r=3.55: [(a + r * math.cos(math.radians(d)), TIRE + r * math.sin(math.radians(d))) for d in np.linspace(d0, d1, 40)]
SILL = 2.15
screen = top(curve((7.55, -1.55), (7.3, -3.6), (6.85, -6.3), (6.3, -8.6), (5.75, -10.7)))                     # the windshield's left edge, from the bottom up
screen_low = top(curve((0, -.75), (3, -.9), (5.5, -1.15), (7.55, -1.55)))
screen_high = top(curve((5.75, -10.7), (3, -10.45), (0, -10.35)))
ditch = top(curve((5.75, -10.7), (5.85, -14), (5.85, -20), (5.75, -26), (5.6, -31.0)))                        # between the roof and the side
hood_side = top(curve((7.55, -1.55), (7.35, .3), (6.95, 2.5), (6.3, 4.6), (5.6, 5.9), (4.6, 6.95)))
hood_front = top(curve((4.6, 6.95), (3, 7.55), (0, 7.8)))
door_top = [(-5.65, 12.3), (-7.8, 13.35), (-10.2, 14.2), (-12.8, 14.68), (-15.4, 14.85), (-19, 14.82), (-22.6, 14.6)]
door_rear = [(-22.6, 14.6), (-23.1, 12.4), (-23.25, 10.3), (-23.2, 8.4), (-22.75, 6.7), (-22.05, 5.2), (-21.85, 3.9), (-21.8, 2.95)]
belt = lambda z: tab(z, [(-2, 9.95), (-5.6, 9.98), (-15, 10.15), (-23.3, 10.4), (-30, 10.6)])

# ---- hood, windshield, roof
hood_line = mirror(hood_front[::-1] + hood_side[::-1] + screen_low[::-1])
put('body', piece('hood', 'ring', hood_line, paint))
under = piece('hood_inner', 'ring', hood_line, dark, g=-.15, gap=.1, edge=0)
under.data.flip_normals()
put('body', under)
put('body', piece('windshield', 'ring', mirror(screen_low + screen + screen_high), glass, g=-.03, edge=.1))
put('body', piece('windshield_frame', 'ring', mirror(screen_low + screen + screen_high), black,
                  [mirror(top(curve((0, -1.7), (3, -1.85), (5.5, -2.1), (7.0, -2.5))) + top(curve((7.0, -2.5), (6.45, -6.0), (5.9, -8.6), (5.45, -10.2))) + top(curve((5.45, -10.2), (3, -9.95), (0, -9.85))))], g=-.07, edge=0))
roof_rear = top(curve((5.6, -31.0), (3, -31.45), (0, -31.6)))
put('body', piece('roof', 'ring', mirror(screen_high[::-1] + ditch + roof_rear), paint))

# ---- front fender: up to the hood, the lamp and the bumper
bumper_cut = side(curve((2.45, 5.95), (3.6, 6.35), (4.75, 6.75)))
lamp_back = side(curve((4.75, 6.75), (4.3, 7.4), (3.75, 8.3)))
lamp_top = side([(3.75, 8.3)]) + [p for p in hood_side if p[2] > 4.35]
hood_line = [p for p in hood_side if p[2] <= 4.2]
fender = side(arch(0, 52, 180) + [(-3.55, 2.2), (-4.1, 2.2), (-5.6, 2.2), (-5.6, 9.95)]) + side([(-5.6, 9.95), (-1.8, 9.98)]) + hood_line + side([(3.75, 8.3)]) + lamp_back[::-1] + bumper_cut[::-1]
put('body', piece('front_fender', 'ring', fender, paint), True)

# ---- the side of the body: pillars, roof rail, sill and rear quarter in one
tail_side = side(curve((-31.0, 14.55), (-31.45, 13.0), (-31.6, 10.8), (-31.35, 8.3)))
quarter_window = side(rounded([(-23.75, 10.62), (-23.4, 14.2), (-26, 14.05), (-28.4, 13.65), (-29.35, 12.6), (-29.3, 10.75)], .9))
front_window = side(rounded([(-3.0, 10.2), (-5.35, 10.2), (-5.35, 12.0)], .35))
body_side = (screen + ditch + tail_side + side([(-31.35, 8.3), (-31.3, 8.2), (-31.0, 6.0)]) + side(curve((-31.0, 6.0), (-30.0, 5.9), (-28.9, 5.68))) + side(arch(-BASE, 135, 0)) +
             side([(-22.85, SILL), (-5.75, SILL), (-5.75, 2.9), (-21.8, 2.9)]) + side(curve(*door_rear[::-1])) + side(curve(*door_top[::-1])) + side([(-5.65, 12.3), (-5.65, 10.0), (-1.8, 10.0)]))
put('body', piece('body_side', 'ring', body_side, paint, [quarter_window, front_window]), True)
for name, line, mat in (('quarter_window', quarter_window, tint), ('front_quarter_window', front_window, glass)):
    put('body', piece(name, 'ring', line, mat, g=-.03, gap=.02, edge=.08), True)

JACK = {'front': -6.4, 'rear': -21.2}                        # the marks of the jacking points: their places are by eye
for k, z in JACK.items():
    put('body', piece(f'jack_mark_{k}', 'ring', side([(z + .22 * math.cos(q), 2.24 + .3 * math.sin(q)) for q in np.linspace(0, math.pi, 13)]), dark, g=.012, gap=0, edge=0), True)

# ---- doors: a painted lower half, a black frame, and the window in it
split = -15.35
front_top, rear_top = [p for p in curve(*door_top) if p[0] >= split], [p for p in curve(*door_top) if p[0] <= split]
low_front = [(-5.65, 2.95), (split, 2.95), (split, belt(split) - .12), (-5.65, belt(-5.65) - .12)]
rear_edge = curve(*door_rear)
low_rear = [p for p in rear_edge if p[1] <= belt(-23.2) - .12]
put('body', piece('door_front', 'ring', side(closed(low_front)), paint), True)
put('body', piece('door_rear', 'ring', side([(split, belt(split) - .12)] + low_rear + [(split, 2.95), (split, belt(split) - .12)]), paint), True)
windows = {'front': rounded([(-6.0, 10.2), (-6.0, 12.2), (-8, 13.12), (-10.3, 13.9), (-12.9, 14.36), (-14.9, 14.5), (-14.9, 10.35)], .25),
           'rear': rounded([(-15.8, 10.38), (-15.8, 14.52), (-19, 14.5), (-22.35, 14.27), (-22.8, 12.4), (-22.92, 10.58)], .25)}
frames = {'front': front_top + [(split, belt(split) - .12), (-5.65, belt(-5.65) - .12), (-5.65, 12.3)],
          'rear': rear_top + [p for p in rear_edge if p[1] >= belt(-23.2) - .12] + [(split, belt(split) - .12), (split, 14.8)]}
for k, mat in (('front', glass), ('rear', tint)):
    put('body', piece(f'door_{k}_frame', 'ring', side(frames[k]), black, [side(windows[k])], g=-.015), True)
    put('body', piece(f'door_{k}_window', 'ring', side(windows[k]), mat, g=-.05, gap=0, edge=.08), True)
for k, z in (('front', -13.7), ('rear', -21.5)):
    y = 8.75 + (.1 if k == 'rear' else 0)
    cup = piece('tool', 'ring', side(closed(s.circle(z + .55, y - .05, .42, 24))), dark, g=.012, gap=0, edge=0)
    grip = [tuple(MAPS['ring'][1](MAPS['ring'][0](np.array(side([(z + a, y + .1), (z + a, y + .1)])[:1], float)), h)[0]) for a, h in ((1.25, .02), (1.05, .24), (.3, .32), (-.35, .24), (-.55, .02))]
    put('body', one(f'door_{k}_handle', tube('tool', grip, .1, paint, ry=.17, sides=14), cup), True)
for k, a, b in (('front', -6.0, -15.1), ('rear', -15.6, -21.55)):
    put('body', piece(f'door_{k}_strip', 'ring', side(rounded([(a, 5.95), (b, 6.05), (b, 6.5), (a, 6.4)], .12)), black, g=.09, gap=0, edge=.12), True)
put('body', piece('side_repeater', 'ring', side(closed(s.circle(-4.75, 8.75, .3, 24))), s.amber, g=.06, gap=0, edge=.08), True)
flap = side(closed(s.circle(-27.2, 8.55, .82, 48)))
right = piece('fuel_flap', 'ring', flap, paint, g=.02, gap=0, edge=.03)
ring = strip(closed(flap), 'ring', .025, dark, .01)
for o in (right, ring):                                      # only on the car's right
    for v in o.data.vertices:
        v.co.x = -v.co.x
    o.data.flip_normals()
put('body', one('fuel_flap', right, ring))

# ---- the front: bumper, grille, lamps
lamp_in = nose(curve((4.35, 6.72), (4.25, 7.2), (4.45, 7.65))) + hood_front[:1]
lamp_bottom = nose(curve((4.35, 6.72), (5.3, 6.62), (6.2, 6.62))) + bumper_cut[-1:]
lamp_line = lamp_bottom + lamp_back + lamp_top + lamp_in[::-1]
grille_line = [(0, 6.55), (2.2, 6.6), (3.5, 6.72), (4.0, 6.95), (4.12, 7.25), (3.95, 7.55), (3.2, 7.68), (0, 7.78)]
grille = lambda d=0: mirror(nose([(x * (1 - d / 4), 7.17 + (y - 7.17) * (1 - d / .6)) for x, y in fine(grille_line)]))
bumper_top = hood_front[::-1]
arch_front = side(arch(0, 52, 5))
VALANCE = 3.05
low_edge = lambda y: side([(3.5, y), (5.4, y)]) + nose([(6.9, y), (4, y), (0, y)])
upper_arch = [p for p in arch_front if p[1] > VALANCE]
intake = rounded([(-3.4, 3.3), (3.4, 3.3), (3.2, 4.45), (-3.2, 4.45)], .3)
fog = rounded([(4.35, 3.45), (6.9, 3.6), (7.05, 4.95), (4.25, 4.8)], .25)
half = bumper_top + lamp_in[::-1] + lamp_bottom + bumper_cut[::-1][1:] + upper_arch + low_edge(VALANCE)
fogs = nose(fog)
put('body', piece('front_bumper', 'nose', mirror(half), paint, [grille(-.06), nose(intake), fogs, [(-x, y, z) for x, y, z in fogs]]))
put('body', piece('front_bumper_lower', 'nose', mirror(low_edge(VALANCE)[::-1] + [p for p in arch_front if p[1] <= VALANCE] + side([(3.5, 2.0), (5.4, 1.95)]) + nose([(6.9, 1.9), (4, 1.85), (0, 1.85)])), black))


def mesh(line, how, box_, sx, sy, r, g):
    """Bars that cross, inside a line drawn from the front."""
    (x0, x1), (y0, y1) = box_
    loop, bars = np.array(line), []
    for k in np.arange(x0 - (y1 - y0) * 2, x1 + (y1 - y0) * 2, sx):
        for way in (1, -1):
            pts = np.array([(k + way * (y - (y0 + y1) / 2) * sx / sy, y) for y in np.linspace(y0, y1, 24)])
            pts = pts[within(pts, loop)]
            if len(pts) > 2:
                bars.append(strip(nose([tuple(p) for p in pts]), how, r, black, g))
    return bars


put('body', one('grille_mesh', piece('tool', 'nose', grille(), dark, g=-.3, gap=0, edge=0), *mesh([(x, y) for x, y in fine(grille_line)] + [(-x, y) for x, y in fine(grille_line)[::-1]], 'nose', ((-4.1, 4.1), (6.55, 7.78)), .42, .3, .035, -.12)))
put('body', strip(closed(grille(.02)), 'nose', .1, chrome, .02))
groups['body'][-1].name = 'grille_surround'


def badge(name, how, y, w, h, z_way):
    """The oval on the grille and the tailgate, without lettering."""
    o = nose if z_way > 0 else tail
    return one(name, piece('tool', how, o(closed([(w * math.cos(a), y + h * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)])), navy, g=.12, gap=0, edge=.25),
               strip(o(closed([(w * math.cos(a), y + h * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)])), how, .045, chrome, .12))


put('body', badge('badge_front', 'nose', 7.17, .82, .34, 1))
slats = [strip(nose([(-3.15, y), (3.15, y)]), 'nose', .07, black, -.1, .04) for y in (3.6, 3.88, 4.16)]
put('body', one('lower_grille', piece('tool', 'nose', nose(intake), dark, g=-.3, gap=0, edge=0), *slats))
put('body', one('fog_bezel', piece('tool', 'nose', fogs, black, g=-.12, gap=0, edge=.1), *[strip(nose([(4.55, y), (5.7, y + .05)]), 'nose', .05, dark, -.08) for y in (3.85, 4.15, 4.45)]), True)
spot = np.array(nose([(6.3, 4.22), (6.3, 4.22)])[0])
aim = np.array([.25, 0, 1]) / np.hypot(.25, 1)
put('body', one('fog_lamp', rod(spot - aim * .35, spot - aim * .0, .4, chrome, 28), rod(spot - aim * .02, spot + aim * .03, .35, s.lamp, 28)), True)

# lamp units: a bowl behind a clear lens, two round reflectors and the turn signal at the outer end
put('body', piece('headlight_lens', 'lamp', lamp_line, s.lens, step=.3, g=0, edge=.05), True)
bowl = [piece('tool', 'lamp', lamp_line, s.lamp, g=-.42, edge=0, gap=0, step=.3)]
for x, y, r in ((5.15, 7.2, .42), (6.15, 7.32, .5)):
    p = np.array(nose([(x, y), (x, y)])[0])
    d = np.array([.18, .02, 1.]) / np.linalg.norm([.18, .02, 1.])
    bowl += [tube('tool', [p - d * .75, p - d * .22], [r * .6, r], chrome, sides=28), rod(p - d * .23, p - d * .2, r * .84, s.steel, 28), rod(p - d * .21, p - d * .1, r * .3, s.lamp, 16)]
bowl += [s.prism(s.round_off([(4.95, 6.85), (6.3, 6.85), (6.3, 7.75), (4.95, 7.75)], .25), 'z', 4.7, 5.15, black), strip(lamp_top, 'lamp', .06, black, -.12), box((5.35, 7.7, 4.8), (5.75, 7.85, 5.2), black), *[rod((x, 6.62, 5.1), (x, 6.9, 5.1), .07, s.zinc, 12) for x in (5.2, 6.2)]]
put('body', one('headlight', *bowl), True)
turn = side(curve((4.95, 7.0), (4.6, 7.5), (4.1, 8.2))) + side(curve((4.1, 8.2), (4.7, 8.05), (5.35, 7.85))) + side([(5.35, 7.85), (5.3, 7.05), (4.95, 7.0)])
put('body', piece('turn_signal_front', 'lamp', turn, s.amber, step=.3, g=-.2, gap=.08, edge=.1), True)

# ---- the rear: tailgate with its window, lamps, bumper
gate_side = tail(curve((5.95, 14.3), (6.35, 13), (6.75, 11.2), (7.05, 9.6), (7.15, 8.3)))
gate_top = tail(curve((0, 14.55), (3.5, 14.5), (5.95, 14.3)))
gate = gate_top + gate_side + tail([(7.15, 8.3), (7.15, 5.95), (0, 5.85)])
rear_window = tail(curve((0, 14.1), (3.5, 14.05), (5.45, 13.8))) + tail(curve((5.45, 13.8), (5.95, 12.4), (6.3, 10.6))) + tail(curve((6.3, 10.6), (3.5, 10.3), (0, 10.2)))
gate_belt = tail(curve((6.95, 10.15), (3.5, 9.95), (0, 9.9)))
upper = gate_top + [p for p in gate_side if p[1] > 10.15] + gate_belt
put('body', piece('tailgate', 'tail', mirror(gate_belt[::-1] + [p for p in gate_side if p[1] < 10.15] + tail([(7.15, 8.3), (7.15, 5.95), (0, 5.85)])), paint))
put('body', piece('tailgate_frame', 'tail', mirror(upper), black, [mirror(rear_window)], g=-.02))
put('body', piece('rear_window', 'tail', mirror(rear_window), tint, g=-.04, gap=0, edge=.08))
lamp_rear = gate_side + tail([(7.15, 8.3), (7.7, 8.25)]) + side([(-31.6, 8.25), (-31.37, 8.3)]) + tail_side[::-1]
put('body', piece('taillight_lens', 'tail', lamp_rear, s.red, g=.06, edge=.2), True)
def across(y, k):
    """A point of the taillight at a height: 0 is its inner edge, 1 the outer one."""
    e = [(lambda q: [np.interp(y, q[::-1, 1], q[::-1, 0]), y])(MAPS['tail'][0](np.array(line))) for line in (gate_side, tail_side)]
    return tuple(MAPS['tail'][1](np.array([np.add(np.multiply(e[0], 1 - k), np.multiply(e[1], k))]), 0)[0])


clear_part = [across(y, .1) for y in np.linspace(9.9, 12.3, 12)] + [across(y, .82) for y in np.linspace(12.0, 10.1, 12)]
clear_part += clear_part[:1]
put('body', piece('taillight_clear', 'tail', clear_part, m.material('lamp_clear', (.82, .8, .8), .15, .2), g=.09, gap=0, edge=.1), True)
spoiler = [[(x, y + b, z + a) for a, b in ((.75, .12), (-.1, .1), (-.75, -.02), (-.8, -.16), (-.2, -.24), (.6, -.2))] for x, y, z in
           [(x, float(reach([(x, 5, -31.35 + abs(x) ** 2 * .012)], [(0, 1, 0)])[0][1]), -31.55 + abs(x) ** 2 * .012) for x in np.linspace(-5.7, 5.7, 41)]]
put('body', s.loft('spoiler', spoiler, paint))
put('body', s.loft('high_brake_light', [[(x, y - .02, z - .74), (x, y - .15, z - .74), (x, y - .15, z - .84), (x, y - .02, z - .84)] for x, y, z in [(x, spoiler[int(round((x + 5.7) / .285))][1][1] - .1, spoiler[int(round((x + 5.7) / .285))][1][2] + .1) for x in np.linspace(-1.14, 1.14, 9)]], s.red))
recess = tail(rounded([(-3.1, 7.35), (3.1, 7.35), (3.2, 8.95), (-3.2, 8.95)], .25))
put('body', one('plate_recess', piece('tool', 'tail', recess, dark, g=.012, gap=0, edge=0), strip(closed(recess), 'tail', .03, dark, .01)))
bar = tail(rounded([(-3.3, 8.82), (3.3, 8.82), (3.3, 9.28), (-3.3, 9.28)], .15))
put('body', piece('tailgate_handle', 'tail', bar, paint, g=.17, gap=0, edge=.2))
put('body', badge('badge_rear', 'tail', 9.62, .6, .25, -1))
pivot, tip = np.array(tail([(.0, 10.55), (0, 10.55)])[0]), None
blade = [tuple(p) for p in MAPS['tail'][1](MAPS['tail'][0](np.array(tail([(-.6, 10.75), (3.4, 11.0)]))), .1)]
put('body', one('rear_wiper', rod(pivot + [0, 0, .1], pivot - [0, 0, .22], .2, black), tube('tool', [pivot - [0, 0, .18], np.array(blade[len(blade) // 2]) - [0, 0, .1]], .08, black, bend=False), tube('tool', blade, .05, rubber, ry=.09, bend=False)))
LINE = 3.55
bumper_rear_top = tail([(0, 5.8), (7.2, 5.9)]) + side([(-32.2, 5.93), (-31.0, 5.95)]) + side(curve((-31.0, 5.95), (-30.0, 5.85), (-28.9, 5.63)))
arch_rear = side(arch(-BASE, 135, 184))
rear_low = lambda y: side([(-29.95, y), (-31.5, y)]) + tail([(7.6, y), (4, y), (0, y)])
put('body', piece('rear_bumper', 'tail', mirror(bumper_rear_top + [p for p in arch_rear if p[1] > LINE] + rear_low(LINE)), paint))
put('body', piece('rear_bumper_lower', 'tail', mirror(rear_low(LINE)[::-1] + [p for p in arch_rear if p[1] <= LINE] + side([(-29.95, 2.5), (-31.5, 2.5)]) + tail([(7.6, 2.5), (4, 2.55), (0, 2.6)])), black))
ends = [MAPS['tail'][0](np.array(q))[0, 0] for q in (tail([(7.3, 6.3), (7.3, 6.3)]), side([(-31.7, 6.3), (-31.7, 6.3)]))]
reflector = [tuple(p) for p in MAPS['tail'][1](np.array(fine(rounded([(ends[0], 6.05), (ends[1], 6.05), (ends[1], 6.6), (ends[0], 6.6)], .08))), 0)]
put('body', piece('rear_reflector', 'tail', reflector, s.red, g=.05, gap=0, edge=.1), True)
corner = tail([(7.15, 8.3), (7.15, 5.95)]) + bumper_rear_top[len(tail([(0, 5.8), (7.2, 5.9)])):len(tail([(0, 5.8), (7.2, 5.9)])) + len(side([(-32.2, 5.93), (-31.0, 5.95)]))] + side([(-30.8, 5.98), (-31.2, 8.25)]) + tail([(7.7, 8.25), (7.15, 8.3)])
put('body', piece('rear_corner_panel', 'tail', corner, paint, g=-.012), True)

# ---- what shows through the gaps, and the wheel openings
for a in AXLES:
    k = 'front' if a == 0 else 'rear'
    A = np.radians(np.linspace(-14, 194, 40))
    shell = [[(x, TIRE + r * math.sin(t), a + r * math.cos(t)) for x, r in ((5.4, 2.2), (5.4, 3.48), (8.55, 3.52), (8.55, 3.6), (5.3, 3.56), (5.3, 2.2))] for t in A]
    wall = m.add('tool', [m.at(5.35, TIRE, a)] + [m.at(5.35, TIRE + 3.5 * math.sin(t), a + 3.5 * math.cos(t)) for t in A], [(0, i + 1, i + 2) for i in range(len(A) - 1)], dark)
    put('body', one(f'wheel_liner_{k}', s.loft('tool', shell, dark), wall), True)
front_shell = [p for p in hood_side[::-1] if p[2] < 3.5] + side([(-5.4, 9.8), (-5.4, 2.3), (-3.5, 2.3)]) + side(arch(0, 180, 20)) + side([(3.45, 6.3), (3.5, 7.6)])
put('body', piece('inner_front', 'ring', front_shell, dark, g=-.55, gap=0, edge=0), True)
holes = [quarter_window, front_window, side(windows['front']), side(windows['rear'])]
inner = screen + ditch + tail_side + side([(-31.35, 8.3), (-30.6, 6.2), (-28.9, 5.8)]) + side(arch(-BASE, 135, 0)) + side([(-22.85, 2.3), (-5.2, 2.3), (-5.2, 9.9), (-1.8, 9.95)])
put('cabin_trim', piece('side_trim', 'ring', inner, trim, holes, g=-.32, gap=-.02, edge=0), True)
put('cabin_trim', piece('headliner', 'ring', mirror(screen_high[::-1] + ditch + roof_rear), light, g=-.3, gap=-.02, edge=0))
put('cabin_trim', piece('tailgate_trim', 'tail', mirror(gate), trim, [mirror(rear_window)], g=-.3, gap=-.02, edge=0))

# ---- mirrors, front wipers, aerial
M = np.array([9.35, 10.75, -5.75])
rings = []
for t in np.linspace(-1, 1, 15):
    k = max(.12, (1 - abs(t) ** 3) ** .5)
    c = M + [t * .76, .04 * t, -.12 * t]
    rings.append([(c[0], c[1] + .52 * k * math.copysign(abs(math.sin(a)) ** .7, math.sin(a)), c[2] + .06 + (.62 if math.cos(a) > 0 else .3) * k * math.copysign(abs(math.cos(a)) ** .8, math.cos(a))) for a in np.linspace(0, 2 * math.pi, 28, endpoint=False)])
put('body', s.loft('mirror_housing', rings, paint), True)
put('body', one('mirror_foot', s.loft('tool', [[(x, y + b, z + a) for a, b in ((.3, -.14), (.3, .14), (-.25, .14), (-.25, -.14))] for x, y, z in ((8.2, 10.2, -5.85), (8.7, 10.35, -5.8), (9.0, 10.5, -5.72))], black)), True)
put('body', s.loft('mirror_glass', [[(M[0] + .62 * u, M[1] + .4 * v, z + -.1 * u) for u, v in s.round_off([(-1, -1), (1, -1), (1, 1), (-1, 1)], .5)] for z in (-6.0, -6.06)], chrome), True)


def lie(pts, g):
    """Points seen from above, `g` over the glass."""
    return [tuple(p) for p in MAPS['ring'][1](MAPS['ring'][0](np.array(top(pts), float)), g)]


for k, foot, line in (('left', (5.6, -1.4), [(5.3, -2.3), (-.6, -1.95)]), ('right', (-5.6, -1.4), [(-1.2, -2.15), (-5.6, -2.4)])):
    a, b = np.array(lie([foot, foot], .08)[0]), lie(line, .1)
    put('body', one(f'wiper_{k}', rod(a - [0, .1, 0], a + [0, .12, 0], .2, black), tube('tool', [a + [0, .1, 0], np.array(b[len(b) // 2]) + [0, .1, 0]], .085, black, bend=False), tube('tool', b, .05, rubber, ry=.09, bend=False)))
root = np.array(top([(0, -11.5), (0, -11.5)])[0])
put('body', one('aerial', tube('tool', [root - [0, .05, -.2], root + [0, .18, -.15]], [.26, .16], black, bend=False), tube('tool', [root + [0, .1, -.05], root + [0, 2.6, -3.2]], .035, black, bend=False)))

# ---- wheels; brake discs of 278 mm in front and 260 mm behind
DISC = {'front': 1.39, 'rear': 1.30}
for a, t, k in ((0, TRACK[0], 'front'), (-BASE, TRACK[1], 'rear')):
    x = t / 2                                                # the middle of the tire
    w = TIRE_W / 2
    tire = [(RIM, -w * .86), (RIM * 1.04, -w), (2.62, -w * 1.06), (3.0, -w * .93), (3.12, -w * .78), (TIRE, -w * .45), (TIRE, w * .45), (3.12, w * .78), (3.0, w * .93), (2.62, w * 1.06), (RIM * 1.04, w), (RIM, w * .86)]
    grooves = [s.lathe([(TIRE - .02, x + g - .05), (TIRE + .004, x + g - .05), (TIRE + .004, x + g + .05), (TIRE - .02, x + g + .05)], TIRE, a, dark) for g in (-.5, -.17, .17, .5)]
    put('base', one(f'tire_{k}', s.lathe([(r, x + u) for r, u in tire], TIRE, a, rubber, 72), *grooves), True)
    rim = [s.lathe([(r, x + u) for r, u in ((RIM * .9, -w * .85), (RIM * 1.05, -w * .9), (RIM * 1.05, -w * .8), (RIM * .93, -w * .7), (RIM * .9, w * .55), (RIM * 1.0, w * .74), (RIM * 1.06, w * .8), (RIM * 1.06, w * .92), (RIM * .98, w * .92), (RIM * .87, w * .6), (RIM * .84, 0))], TIRE, a, alloy, 72),
           s.lathe([(.02, x + .28), (.78, x + .28), (.78, x + .5), (.6, x + .62), (.02, x + .62)], TIRE, a, alloy, 48)]
    for i in range(10):                                      # ten spokes
        d = math.radians(36 * i + 18)
        spoke = []
        for r, u, h, b in ((.6, .56, .17, .22), (1.1, .64, .15, .2), (1.6, .68, .17, .18), (RIM * .93, .66, .22, .16)):
            c = np.array([0, math.sin(d), math.cos(d)])
            e = np.array([0, math.cos(d), -math.sin(d)])
            q = np.array([x + u, TIRE, a]) + c * r
            spoke.append([tuple(q + e * h * i1 + np.array([1, 0, 0]) * b * (i2 - 1)) for i1, i2 in ((-1, 0), (-.7, 1), (.7, 1), (1, 0))])
        rim.append(s.loft('tool', spoke, alloy))
    put('base', one(f'rim_{k}', *rim), True)
    put('base', one(f'wheel_nuts_{k}', *[tube('tool', [(x + .6, TIRE + .45 * math.sin(q), a + .45 * math.cos(q)), (x + .74, TIRE + .45 * math.sin(q), a + .45 * math.cos(q))], .095, s.zinc, sides=6) for q in np.radians(np.arange(5) * 72 + 90)]), True)
    put('base', one(f'wheel_cap_{k}', tube('tool', [(x + .6, TIRE, a), (x + .72, TIRE, a), (x + .76, TIRE, a)], [.27, .27, .2], alloy, sides=28, bend=False)), True)
    put('base', one(f'brake_disc_{k}', s.lathe([(.5, x + .1), (DISC[k], x + .1), (DISC[k], x - .12), (.5, x - .12)], TIRE, a, s.steel, 56), rod((x - 1.2, TIRE, a), (x + .3, TIRE, a), .62, s.steel, 32), *[rod((x + .2, TIRE + .45 * math.sin(q), a + .45 * math.cos(q)), (x + .68, TIRE + .45 * math.sin(q), a + .45 * math.cos(q)), .05, s.zinc, 12) for q in np.radians(np.arange(5) * 72 + 90)]), True)
# ---- the jack under each point, and the chock at the wheel diagonally opposite
for k, z, far in (('front', JACK['front'], -BASE), ('rear', JACK['rear'], 0)):
    J, mid = 8.1, 1.05
    arms = [s.beam([(J + d, y, z + e * .12), (J + d, mid, z + e * 1.25)], .2, .05, s.steel, 'x') for d in (-.16, .16) for y in (.14, 1.93) for e in (-1, 1)]
    put('jacking', one(f'jack_{k}', box((J - .4, 0, z - .55), (J + .4, .1, z + .55), s.steel), box((J - .25, 1.93, z - .3), (J + .25, 2.03, z + .3), s.steel), *arms, rod((J, mid, z - 1.4), (J, mid, z + 1.4), .06, s.zinc, 14), *[rod((J - .25, mid, z + e * 1.25), (J + .25, mid, z + e * 1.25), .1, s.steel, 16) for e in (-1, 1)]), True)
    wedge = lambda e: s.prism([(far + e * 1.2, 0), (far + e * 3.4, 0), (far + e * 3.4, .35), (far + e * 3.15, 1.3), (far + e * 2.75, .95), (far + e * 2.1, .5)], 'x', -8.5, -6.9, s.amber)
    put('jacking', one(f'chock_{k}', wedge(1), wedge(-1)), True)
# ramps under the front wheels. The car stays where it is, so the ground tilts down in front of the rear wheels
low = lambda z: -1.7 * (1 + z / BASE)
put('jacking', one('ramp', s.prism([(-5.4, low(-5.4)), (-5.2, low(-5.2) + .12), (-1.1, 0), (1.4, 0), (1.55, .5), (1.8, .5), (1.95, low(1.95))], 'x', 6.5, 8.9, s.red), *[box((6.5, -.02 - .0 * i, -.9 + i * .5), (8.9, .02, -.8 + i * .5), black) for i in range(5)]), True)
floor = [(-4.6, 2.05), (-22.4, 2.05), (-23.2, 4.5), (-33.6, 4.55), (-33.6, 4.85), (-23.0, 4.8), (-22.2, 2.4), (-4.6, 2.4)]
parts = [s.prism(floor, 'x', -5.3, 5.3, dark)] + [box((a, 2.05, -22.6), (b, 2.4, -4.6), dark) for a, b in ((5.3, 8.5), (-8.5, -5.3))]
put('base', one('floor', *parts))

# ---- cabin: seats, dash and steering wheel, simplified
def pad(name, spine, w, mat, n=22):
    """A cushion along a line seen from the side. spine: (z, y, half thickness, share of the width)."""
    P = np.array(spine, float)
    rings = []
    for i, (z, y, h, k) in enumerate(P):
        d = P[min(i + 1, len(P) - 1), :2] - P[max(i - 1, 0), :2]
        d = d / np.linalg.norm(d)
        rings.append([(w * k * math.copysign(abs(math.cos(a)) ** .5, math.cos(a)), y + d[0] * h * math.copysign(abs(math.sin(a)) ** .7, math.sin(a)), z - d[1] * h * math.copysign(abs(math.sin(a)) ** .7, math.sin(a))) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)])
    return s.loft(name, rings, mat)


def chair(name, x, z, y, w, tall=1.):
    bits = [pad('tool', [(z + 2.6, y, .1, .8), (z + 2.45, y + .05, .45, .97), (z + 1, y, .55, 1), (z - 1.6, y - .15, .55, 1), (z - 2.3, y - .15, .3, .9)], w, cloth),
            pad('tool', [(z - 1.9, y - .1, .2, .85), (z - 2.1, y + .5, .5, 1), (z - 2.6, y + 2.2 * tall, .48, 1), (z - 3.25, y + 4.6 * tall, .4, .92), (z - 3.4, y + 5.3 * tall, .25, .72)], w, cloth),
            pad('tool', [(z - 3.4, y + 5.65 * tall, .12, .5), (z - 3.42, y + 5.85 * tall, .32, .6), (z - 3.5, y + 6.6 * tall, .32, .58), (z - 3.52, y + 6.85 * tall, .12, .45)], w, cloth),
            box((-w * .8, 2.4, z - (1.8 if z > -15 else 1.0)), (w * .8, y - .3, z + 1.8), trim)]
    bits += [rod((q * w * .3, y + 5.1 * tall, z - 3.35), (q * w * .3, y + 5.9 * tall, z - 3.43), .07, s.steel, 10) for q in (-1, 1)]
    o = one(name, *bits)
    for v in o.data.vertices:
        v.co.x += x
    return o


put('cabin', chair('seat_front', 3.75, -12.3, 5.7, 2.45), True)
put('cabin', chair('seat_rear_outer', 4.6, -21.2, 5.9, 2.05, .92), True)
put('cabin', chair('seat_rear_middle', 0, -21.2, 5.9, 1.95, .92))
dash = [(-4.4, 9.9), (-6.2, 10.05), (-7.6, 9.75), (-8.3, 9.1), (-8.2, 8.2), (-7.4, 7.2), (-6.6, 6.0), (-5.2, 5.2), (-4.4, 5.2)]
put('cabin', one('dashboard', s.prism(s.round_off(dash, .5), 'x', -7.9, 7.9, trim), s.prism(s.round_off([(-6.3, 9.9), (-7.3, 10.6), (-8.4, 10.35), (-8.4, 9.2), (-6.6, 9)], .3), 'x', 2.3, 5.2, trim), box((-1.3, 6.0, -8.45), (1.3, 9.2, -7.0), black)))
hub, tilt = np.array([3.75, 9.05, -9.55]), math.radians(28)
way = np.array([0, math.sin(tilt), -math.cos(tilt)])
upw = np.array([0, math.cos(tilt), math.sin(tilt)])
circle = [tuple(hub + 1.85 * (np.array([1, 0, 0]) * math.cos(a) + upw * math.sin(a))) for a in np.linspace(0, 2 * math.pi, 49)]
arms = [tube('tool', [hub - way * .1, hub + 1.8 * (np.array([1, 0, 0]) * math.cos(a) + upw * math.sin(a))], .2, black, ry=.09, bend=False) for a in np.radians([10, 170, 235, 305])]
put('cabin', one('steering_wheel', tube('tool', circle, .15, black, bend=False, sides=12), rod(hub - way * .25, hub + way * .18, .72, black, 32), rod(hub - way * 1.9, hub, .3, black, 16), *arms))
put('cabin', one('center_console', box((-1.1, 2.4, -15.5), (1.1, 5.0, -8.0), trim), rod((0, 5.0, -10), (0, 6.4, -10.3), .1, black), rod((0, 6.3, -10.28), (0, 6.9, -10.4), .28, black)))
carpet = [(-4.6, 2.42), (-22.2, 2.42), (-22.98, 4.84), (-32.9, 4.9), (-32.9, 5.05), (-22.85, 5.0), (-22.0, 2.6), (-4.6, 2.6)]
put('cabin', s.prism(carpet, 'x', -5.25, 5.25, trim))
groups['cabin'][-1].name = 'carpet'
wide_carpet = one('carpet_side', box((5.25, 2.42, -22.3), (8.3, 2.6, -4.6), trim))
put('cabin', wide_carpet, True)
# the driver's footwell: the lower trim, the pedals, and the cabin air filter in the left side of the heater housing
housing = s.cut(box((-1.2, 2.75, -7.3), (1.15, 5.15, -4.8), black), box((-1.0, 3.1, -6.55), (1.6, 4.95, -5.6), black))
put('cabin', one('heater_housing', s.recolor(housing, black)))
put('cabin', one('cabin_filter', box((-.45, 3.15, -6.5), (1.05, 4.9, -5.65), light), *[box((-.4 + i * .16, 3.13, -6.52), (-.34 + i * .16, 4.92, -5.63), s.lamp) for i in range(9)]))
put('cabin', one('cabin_filter_cover', box((1.16, 2.95, -6.7), (1.26, 5.1, -5.45), trim), *[box((1.26, y, -6.6), (1.31, y + .05, -5.55), trim) for y in (3.4, 3.8, 4.2, 4.6)]))
put('cabin', one('cabin_filter_bolts', *[s.bolt((1.27, y, z), (1, 0, 0), .06, .2) for y, z in ((3.05, -6.6), (5.0, -5.55), (4.05, -5.52))]))
put('cabin', one('footwell_trim', s.prism([(-5.3, 5.02), (-8.0, 5.3), (-8.0, 5.4), (-5.3, 5.12)], 'x', 1.4, 5.6, trim), *[rod((x, 4.98, -7.0), (x, 5.25, -7.0), .12, black, 18) for x in (2.4, 4.4)]))
pedal = lambda x, w, y0: [tube('tool', [(x, 5.0, -4.95), (x, 4.6, -5.5), (x, y0 + .15, -6.1)], .07, s.steel, sides=12), s.loft('tool', [[(x + a * w, y0 + b, -6.15 - b * .45 - c) for a, b in ((-1, -.3), (1, -.3), (1, .3), (-1, .3))] for c in (0, .1)], black)]
put('cabin', one('pedals', *pedal(3.3, .33, 3.7), *pedal(4.3, .33, 3.7)))
put('cabin', one('accelerator_pedal', *pedal(1.95, .18, 3.4), box((1.65, 4.4, -4.9), (2.25, 5.0, -4.76), black)))
put('cabin', one('accelerator_nuts', *[s.nut((x, y, -4.9), (0, 0, -1), .06, .08, .06) for x, y in ((1.75, 4.5), (2.15, 4.5), (1.75, 4.9))]))
put('cabin', one('bulkhead', box((-7.6, 2.4, -4.75), (7.6, 9.9, -4.5), trim)))

for name, group in groups.items():
    for o in group:
        o.data.name = o.name
    s.finish(f'{out}/{name}.glb', group)
if '--pictures' in sys.argv:
    size = (900, 600)
    for name, eye, look in (('front', (24, 15, 26), (0, 6.5, -11)), ('rear', (22, 14, -54), (0, 7, -17)), ('side', (60, 8, -13), (0, 7.5, -13)), ('nose', (0, 8, 45), (0, 7.5, 0))):
        m.picture(f'{out}/{name}.png', eye=eye, look=look, size=size)
