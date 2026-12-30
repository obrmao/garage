"""Builds the engine bay of the 2004 Ford Focus C-Max: the 1.8 Duratec-HE, its gearbox, and what sits around them. Needs: pip install bpy. Run from the repo's folder:

    python3 car-src/ford-focus-c-max-2004/bay.py OUT_FOLDER [--pictures]

It writes bay.glb. App units: 1 = 10 cm, x to the car's left, y up, z forward, 0 at the middle of the front axle on the ground.
The engine sits across the car: belts on the car's right, gearbox on its left, intake in front, exhaust at the rear. README.md says what is an estimate."""
import math
import os
import sys

sys.path[:0] = ['car-src/tools', 'car-src/ram-1500-2023']
import shapes as s  # noqa: E402  (the shape tools of the Ram; brings bpy)
import numpy as np  # noqa: E402

m, out = s.m, sys.argv[1]
os.makedirs(out, exist_ok=True)
V, box, rod, tube, lathe, one, both = s.V, s.box, s.rod, s.tube, s.lathe, s.one, s.both
plastic = m.material('engine_plastic', (.03, .03, .033), 0, .55)
iron, cast, zinc, steel, rubber, black = m.material('iron', (.17, .17, .18), .5, .65), s.cast, s.zinc, s.steel, s.rubber, s.black
hose, belt = m.material('hose', (.025, .025, .027), 0, .7), m.material('belt', (.018, .018, .018), 0, .8)
white = m.material('tank_white', (.72, .73, .68), 0, .5)
metal = m.material('body_grey', (.3, .32, .345), .3, .5)
fins = m.material('radiator', (.2, .21, .22), .6, .6)
group = []


def put(name, *pieces, twin=False):
    o = one(name, *pieces)
    group.extend(both(o) if twin else [o])
    return o


def block(lo, hi, mat, r=.15, axis='y'):
    """A box with round corners seen along one axis."""
    a, b = {'x': (2, 1), 'y': (0, 2), 'z': (0, 1)}[axis]
    k = 'xyz'.index(axis)
    return s.prism(s.round_off([(lo[a], lo[b]), (hi[a], lo[b]), (hi[a], hi[b]), (lo[a], hi[b])], r, 6), axis, lo[k], hi[k], mat)


def bolts(places, way, size=.07, length=.25):
    return [s.bolt(p, way, size, length) for p in places]


# ---- published sizes: bore 83.0, stroke 83.1 mm
CRANK_Y, CRANK_Z = 4.3, 1.6
CYL = [-3.5 + .96 * i for i in range(4)]                     # No. 1 is at the belts, on the car's right
RIGHT, LEFT = -4.15, .02                                     # the ends of the block
DECK, HEAD, LID = 6.45, 7.75, 8.3                            # where the head, its cover and the coils start
Z = CRANK_Z

# ---- block, head, covers, oil pan
put('engine_block', block((RIGHT, 3.75, Z - 1.35), (LEFT, DECK, Z + 1.35), cast, .3, 'x'),
    *[rod((x, 5.2, Z + 1.3), (x, 5.2, Z + 1.42), .3, cast, 24) for x in CYL], *[box((x + .4, 3.9, Z - 1.42), (x + .5, 6.3, Z + 1.42), cast) for x in CYL[:3]])
put('cylinder_head', block((RIGHT, DECK, Z - 1.15), (LEFT, HEAD, Z + 1.15), cast, .12, 'x'), *[block((x - .34, 6.75, Z + 1.1), (x + .34, 7.35, Z + 1.3), cast, .15, 'z') for x in CYL])
put('valve_cover', block((RIGHT + .02, HEAD, Z - 1.2), (LEFT - .02, HEAD + .14, Z + 1.2), plastic, .1, 'x'), block((RIGHT + .12, HEAD + .1, Z - 1.05), (LEFT - .12, LID, Z + 1.05), plastic, .3, 'x'),
    *[rod((x, LID - .1, Z), (x, LID + .06, Z), .25, plastic, 24) for x in CYL], *bolts([(x, HEAD + .14, Z + k * 1.13) for x in (-3.9, -3.02, -2.06, -1.1, -.25) for k in (-1, 1)], (0, 1, 0)))
FILL = V(-3.95, LID, Z - .62)
put('oil_filler_neck', rod(FILL - [0, .1, 0], FILL + [0, .1, 0], .27, plastic, 28))
put('engine_front_cover', block((RIGHT - .32, 3.4, Z - 1.3), (RIGHT, HEAD + .1, Z + 1.3), cast, .4, 'x'), *bolts([(RIGHT - .32, y, Z + k * 1.15) for y in (4.2, 5, 5.8, 6.6, 7.3) for k in (-1, 1)], (-1, 0, 0)))
pan = [(Z - 1.3, 3.75), (Z + 1.3, 3.75), (Z + 1.3, 3.3), (Z + .9, 2.65), (Z - .9, 2.6), (Z - 1.3, 3.0)]
put('oil_pan', s.prism(s.round_off(pan, .2), 'x', RIGHT - .2, LEFT, cast), *[box((x - .04, 2.75, Z - 1.34), (x + .04, 3.7, Z + 1.34), cast) for x in np.linspace(-3.8, -.3, 7)])
DRAIN = V(-.9, 2.85, Z - 1.12)
put('oil_drain_plug', s.bolt(DRAIN + [0, .02, -.05], (0, -.5, -.85), .12, .3))
OF = V(-1.25, 4.35, Z + 1.35)
put('oil_filter', tube('tool', [OF + [0, 0, .3], OF + [0, -.03, .42], OF + [0, -.12, 1.15], OF + [0, -.14, 1.25]], [.34, .38, .38, .3], m.material('filter', (.75, .75, .73), .2, .4), sides=32, bend=False))
put('oil_filter_adapter', block(OF + [-.45, -.45, -.05], OF + [.45, .5, .3], cast, .15, 'z'))
dip = [(-.35, 4.0, Z + 1.4), (-.25, 5.6, Z + 1.75), (-.05, 7.2, Z + 2.1), (0, 8.0, Z + 2.25)]
put('oil_dipstick', tube('tool', dip, .055, zinc, sides=10), tube('tool', [(0, 8.0, Z + 2.25), (0, 8.18, Z + 2.28)], .1, s.amber, sides=14), rod((-.14, 8.24, Z + 2.29), (.14, 8.24, Z + 2.29), .06, s.amber, 12))

# ---- ignition
for name in ('cylinder_head', 'valve_cover'):                # the wells of the spark plugs
    solid = next(o for o in group if o.name == name)
    for x in CYL:
        solid = s.cut(solid, rod((x, 6.93, Z), (x, 9, Z), .15, black, 24))
put('spark_plugs', *[[rod((x, 6.5, Z), (x, 6.95, Z), .07, zinc, 16), tube('tool', [(x, 6.95, Z), (x, 7.08, Z)], .095, zinc, sides=6), rod((x, 7.08, Z), (x, 7.4, Z), .05, white, 16)] for x in CYL])
put('ignition_coils', *[[rod((x, 7.3, Z), (x, LID + .05, Z), .1, black, 18), block((x - .2, LID + .05, Z - .28), (x + .2, LID + .32, Z + .42), black, .1), block((x - .1, LID + .05, Z - .62), (x + .1, LID + .14, Z - .22), black, .08), block((x - .13, LID + .1, Z + .4), (x + .13, LID + .28, Z + .56), black, .03)] for x in CYL])
put('coil_bolts', *bolts([(x, LID + .14, Z - .48) for x in CYL], (0, 1, 0), .055, .3))
put('coil_connectors', *[s.plug((x, LID + .19, Z + .56), (0, 0, 1), w=.24, h=.16, length=.26) for x in CYL])
loom = [(x, LID + .19, Z + .98) for x in (CYL[0], *CYL, .5)]
put('coil_wiring', tube('tool', [(CYL[0] - .1, LID + .19, Z + .95), *[(x, LID + .19, Z + .98) for x in CYL], (.35, LID + .05, Z + .9), (1.0, 7.9, Z + .3), (1.7, 7.7, Z - .6)], .075, black, sides=12))

# ---- the cover over the engine, the filler pipe through it
COVER = 8.82
front = [(-4.6, Z - 1.15), (.75, Z - 1.15), (.95, Z + .5), (.7, Z + 1.95), (-4.25, Z + 1.95), (-4.7, Z + .9)]
lid = s.round_off(front, .3, 6)


def dome(x, z):
    """The height of the cover."""
    return COVER - .16 * max(0, (z - Z - .4)) ** 1.4 - .035 * abs(x + 1.9) ** 1.6


mid = V(-1.93, Z + .3)
rows = [[(mid[0] + (x - mid[0]) * k, (dome(mid[0] + (x - mid[0]) * k, mid[1] + (z - mid[1]) * k) if k < .985 else dome(x, z) - .1) - d, mid[1] + (z - mid[1]) * k) for x, z in lid] for k, d in
        ((1.0, .42), (1.0, 0), (.975, 0), (.8, 0), (.6, 0), (.4, 0), (.2, 0), (.03, 0), (.03, .1), (.2, .1), (.4, .1), (.6, .1), (.8, .1), (.965, .1), (.985, .42))]
n = len(lid)
faces = [(i * n + j, i * n + (j + 1) % n, ((i + 1) % len(rows)) * n + (j + 1) % n, ((i + 1) % len(rows)) * n + j) for i in range(len(rows)) if i != 7 for j in range(n)]
top_cap, low_cap = tuple(range(7 * n, 8 * n)), tuple(range(8 * n, 9 * n))
cover = m.add('tool', [m.at(*p) for r in rows for p in r], faces + [top_cap, low_cap], plastic)
hole = s.prism(s.circle(FILL[0], FILL[2], .32, 32), 'y', 8.0, 9.4, plastic)
cover = s.recolor(s.cut(cover, hole), plastic)
ridge = [tube('tool', [(x0 + (x1 - x0) * t, dome(x0 + (x1 - x0) * t, z) + .01, z) for t, z in ((0, Z - 1.05), (.5, Z + .3), (1, Z + 1.7))], .045, plastic, sides=8) for x0, x1 in ((-2.85, -3.35), (-.95, -.4))]
vents = [tube('tool', [(x, dome(x, z) + .005, z) for x in np.linspace(-2.7 - k * .02, -1.15 + k * .02, 7)], .022, black, sides=8) for k, z in enumerate(np.linspace(Z - .35, Z + .5, 8))]
put('engine_cover', cover, *ridge, *vents)
put('oil_filler_pipe', rod(FILL + [0, .08, 0], FILL + [0, .62, 0], .19, plastic, 28))
put('oil_filler_cap', tube('tool', [FILL + [0, .6, 0], FILL + [0, .8, 0], FILL + [0, .84, 0]], [.3, .3, .24], black, sides=32, bend=False), box(FILL + [-.24, .84, -.04], FILL + [.24, .94, .04], black))

# ---- intake: a plastic manifold in front, the throttle at its left end, the pipe to the air cleaner
runner = [(7.05, 1.25), (7.25, 1.95), (7.1, 2.6), (6.3, 2.95), (5.4, 2.85), (4.75, 2.35)]
put('intake_manifold', *[tube('tool', [(x * (.97 if abs(z) > 2 else 1), y, Z + z) for y, z in runner], .33, plastic, ry=.27, sides=20) for x in CYL],
    block((-3.3, 4.35, Z + 1.95), (-.7, 5.2, Z + 2.9), plastic, .3, 'x'), block((-3.95, 6.75, Z + 1.28), (-.2, 7.4, Z + 1.42), plastic, .1, 'z'), tube('tool', [(-.9, 4.8, Z + 2.45), (.1, 5.3, Z + 2.5), (.75, 6.4, Z + 2.3), (.95, 7.0, Z + 2.2)], .38, plastic, sides=24))
put('intake_bolts', *bolts([(x, y, Z + 1.42) for x, y in ((-3.92, 7.1), (-3.02, 7.32), (-2.06, 7.32), (-1.1, 7.32), (-.23, 7.1))], (0, 0, 1)))
TB = V(.95, 7.0, Z + 2.2)
up = V(.45, .75, -.1) / np.linalg.norm([.45, .75, -.1])
put('throttle_body', rod(TB - up * .05, TB + up * .55, .42, cast, 32), s.brick(TB + up * .28 + [0, 0, .3], (0, 0, 1), up, .5, .42, .3, black))
AC = V(3.45, 8.55, 1.25)
pipe = [TB + up * .5, TB + up * .95 + [.1, 0, -.05], (2.1, 8.4, Z + 1.7), (2.75, 8.55, Z + 1.15)]
put('air_outlet_pipe', tube('tool', pipe, .4, hose, sides=28), *[tube('tool', [V(*pipe[1]) * (1 - t) + V(*pipe[2]) * t, V(*pipe[1]) * (1 - t - .06) + V(*pipe[2]) * (t + .06)], .46, hose, sides=28) for t in (.15, .4, .65, .88)])
put('air_cleaner', block((2.45, 7.75, -.75), (4.75, 8.55, 2.6), plastic, .35), block((2.4, 8.52, -.8), (4.8, 8.62, 2.65), plastic, .38), block((2.55, 8.6, -.65), (4.65, 9.25, 2.45), plastic, .4), *[box((3.05 + k * .35, 9.23, -.35), (3.12 + k * .35, 9.29, 2.1), plastic) for k in range(4)],
    *[rod((3.55, 7.38, z), (3.55, 7.8, z), .09, plastic, 18) for z in (0, 1.8)], rod((2.28, 8.25, -.35), (2.5, 8.25, -.35), .08, plastic, 16))
put('air_intake_duct', tube('tool', [(3.9, 8.15, 2.5), (3.9, 8.1, 3.6), (3.75, 7.95, 4.9), (3.6, 7.85, 5.55)], .5, plastic, ry=.26, sides=20))
put('mass_air_flow_sensor', block((2.6, 8.85, Z + .72), (3.05, 9.02, Z + 1.12), black, .05), rod((2.72, 8.55, Z + 1.1), (3.0, 8.62, Z + .7), .44, plastic, 28))
put('air_flow_connector', s.plug((2.82, 9.02, Z + .92), (0, 1, 0), w=.3, h=.2, length=.28), tube('tool', [(2.82, 9.28, Z + .92), (2.75, 9.42, Z + .85), (2.3, 9.25, Z + .65), (1.7, 8.75, Z + .45), (1.15, 8.1, Z + .32), (1.0, 7.92, Z + .3)], .055, black, sides=10))
# it stands on a bracket: two pegs in rubber grommets, and a rubber ring that holds it down
put('air_cleaner_bracket', block((2.4, 7.3, -.6), (4.7, 7.38, 2.3), metal, .2), *[box((x - .15, 6.1, z - .04), (x + .15, 7.32, z + .04), metal) for x in (2.65, 4.45) for z in (.8, 2.0)], *[rod((3.55, 7.36, z), (3.55, 7.48, z), .18, rubber, 24) for z in (0, 1.8)], rod((2.28, 7.34, -.35), (2.5, 7.34, -.35), .06, metal, 14))
put('air_cleaner_retainer', tube('tool', [(2.36, 7.8 + .55 * math.cos(a), -.35 + .13 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 41)], .045, rubber, sides=10))
put('pcv_hose', tube('tool', [(-.15, 8.05, .95), (.6, 8.05, .9), (1.6, 8.13, .5), (2.22, 8.15, .3)], .1, hose, sides=16), rod((2.18, 8.15, .3), (2.46, 8.15, .3), .15, plastic, 20))

# ---- exhaust at the rear
port = lambda x: [(x, 7.0, Z - 1.1), (x * .8 - .35, 6.85, Z - 1.6), (x * .35 - 1.3, 6.2, Z - 1.95), (-1.95 + (x + 2.06) * .12, 5.4, Z - 2.0)]
put('exhaust_manifold', *[tube('tool', port(x), .2, iron, sides=16) for x in CYL], block((-3.95, 6.7, Z - 1.27), (-.2, 7.3, Z - 1.13), iron, .1, 'z'), rod((-1.95, 5.45, Z - 2.0), (-1.95, 5.2, Z - 2.0), .42, iron, 28))
put('exhaust_nuts', *[s.nut((x + k * .34, 7.0 + k * .16, Z - 1.27), (0, 0, -1), .06, .08, .06) for x in CYL for k in (-1, 1)])
put('catalytic_converter', tube('tool', [(-1.95, 5.2, Z - 2.0), (-1.95, 4.9, Z - 2.0), (-1.95, 3.75, Z - 2.05), (-1.95, 3.4, Z - 2.1)], [.34, .62, .62, .3], s.rust, sides=32, bend=False), tube('tool', [(-1.95, 3.45, Z - 2.1), (-1.9, 2.45, Z - 2.5), (-1.3, 1.95, Z - 3.7), (-.6, 1.72, -4.4)], .27, s.rust, sides=20))
put('oxygen_sensor', rod((-1.95, 5.32, Z - 2.38), (-1.95, 5.42, Z - 2.75), .09, zinc, 14), tube('tool', [(-1.95, 5.42, Z - 2.75), (-1.6, 6.2, Z - 2.7), (-.6, 7.4, Z - 2.2), (.5, 7.8, Z - 1.5)], .035, black, sides=8))
shield = [(x, y, Z - 1.35 - .95 * math.sin(math.pi * t) ** .6) for t, y in zip(np.linspace(0, .62, 9), np.linspace(7.55, 5.95, 9)) for x in (-3.8, -.4)]
put('exhaust_heat_shield', m.add('tool', [m.at(*p) for p in shield], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(8)], zinc))

# ---- belts: the long one drives the alternator and the coolant pump, the short one the A/C compressor
PX = RIGHT - .62


def pulley(y, z, r, x=PX, w=.24, mat=steel):
    prof = [(.05, x - w * .3), (r * .55, x - w * .3), (r * .8, x + w * .1), (r * .86, x - w / 2), (r, x - w / 2), (r, x + w / 2), (.05, x + w / 2)]
    return lathe(prof, y, z, mat, 48)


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


CR, ALT, WP, TEN, AIR = (CRANK_Y, Z, .72), (6.35, Z + 1.95, .29), (5.55, Z - .55, .55), (6.35, Z + .35, .34), (4.05, Z + 2.0, .55)
put('crankshaft_pulley', pulley(*CR), pulley(CR[0], CR[1], .72, PX + .27, .22), s.bolt((PX - .1, CR[0], CR[1]), (-1, 0, 0), .15, .5))
put('alternator', pulley(*ALT), rod((PX + .15, *ALT[:2]), (PX + .3, *ALT[:2]), .12, zinc, 16), rod((PX + .28, *ALT[:2]), (PX + 1.65, *ALT[:2]), .62, cast, 36), rod((PX + 1.63, *ALT[:2]), (PX + 1.8, *ALT[:2]), .5, black, 32), box((PX + .5, ALT[0] - .9, Z + 1.3), (PX + .8, ALT[0] - .45, Z + 2.1), cast), box((PX + .5, ALT[0] + .35, Z + 1.1), (PX + .8, ALT[0] + .6, Z + 1.9), cast))
put('coolant_pump', pulley(*WP), rod((PX, *WP[:2]), (RIGHT, *WP[:2]), .3, cast, 28), *bolts([(PX - .06, WP[0] + .22 * math.sin(a), WP[1] + .22 * math.cos(a)) for a in np.radians([90, 210, 330])], (-1, 0, 0), .05, .1))
put('belt_tensioner', pulley(*TEN, mat=plastic), s.loft('tool', [[(PX + .15 + a, TEN[0] + b - .7 * t, TEN[1] + c - .1 * t) for a, b, c in ((0, -.18, -.18), (.16, -.18, -.18), (.16, .18, .18), (0, .18, .18))] for t in (0, 1)], cast), rod((PX + .1, TEN[0] - .7, TEN[1] - .1), (RIGHT - .3, TEN[0] - .7, TEN[1] - .1), .3, cast, 28), s.bolt((PX - .06, *TEN[:2]), (-1, 0, 0), .1, .2))
put('accessory_belt', loop([CR, WP, TEN, ALT], PX))
put('ac_compressor', pulley(AIR[0], AIR[1], AIR[2], PX + .27, .22), rod((PX + .4, *AIR[:2]), (PX + 1.0, *AIR[:2]), .5, cast, 32), rod((PX + .95, *AIR[:2]), (PX + 2.1, *AIR[:2]), .55, cast, 32), box((PX + .7, 3.7, Z + 1.3), (PX + 1.9, 4.4, Z + 1.7), cast))
put('ac_belt', loop([CR, AIR], PX + .27, .18))

# ---- cooling
RZ = 5.95
put('radiator', box((-3.4, 3.1, RZ), (3.4, 7.2, RZ + .28), fins), block((-3.75, 3.0, RZ - .1), (-3.35, 7.3, RZ + .38), plastic, .1), block((3.35, 3.0, RZ - .1), (3.75, 7.3, RZ + .38), plastic, .1), *[box((-3.4, y, RZ - .015), (3.4, y + .03, RZ + .295), zinc) for y in np.linspace(3.2, 7.1, 27)])
put('ac_condenser', box((-3.3, 3.3, RZ + .5), (3.3, 7.0, RZ + .66), fins), *[box((-3.3, y, RZ + .485), (3.3, y + .04, RZ + .675), zinc) for y in np.linspace(3.35, 6.95, 19)], *[rod((x, 3.2, RZ + .58), (x, 7.1, RZ + .58), .11, zinc, 16) for x in (-3.35, 3.35)])
put('radiator_drain_plug', rod((3.55, 3.2, RZ - .1), (3.55, 3.2, RZ - .28), .13, white, 18), box((3.52, 3.08, RZ - .4), (3.58, 3.32, RZ - .26), white))
FAN = V(.35, 5.15, RZ - .3)
plate = s.cut(block((-3.3, 3.2, RZ - .26), (3.3, 7.1, RZ - .12), plastic, .2, 'z'), s.prism(s.circle(FAN[0], FAN[1], 1.72, 56), 'z', 4, 8, plastic))
blades = [s.loft('tool', [[tuple(FAN + V(r * math.cos(a + q), r * math.sin(a + q), z)) for q, z in ((-.12, -.12), (.2, .1), (.2, .14), (-.12, -.08))] for r in (.42, 1.62)], black) for a in np.linspace(0, 2 * math.pi, 7, endpoint=False)]
arms = [s.beam([FAN + [0, 0, -.22], FAN + V(1.76 * math.cos(a), 1.76 * math.sin(a), .1)], .14, .08, plastic, 'z') for a in np.radians([35, 145, 215, 325])]
put('cooling_fan', *blades, rod(FAN + [0, 0, -.14], FAN + [0, 0, .16], .45, black, 32))
put('fan_shroud', s.recolor(plate, plastic), *arms, rod(FAN + [0, 0, -.42], FAN + [0, 0, -.16], .4, plastic, 28))
OUTLET = V(LEFT, 7.15, Z - .3)
put('coolant_outlet', block((LEFT, 6.75, Z - .75), (LEFT + .4, 7.5, Z + .25), plastic, .15, 'x'), rod(OUTLET + [.3, .1, .25], OUTLET + [.75, .15, .5], .19, plastic, 20), rod(OUTLET + [.3, 0, -.3], OUTLET + [.75, 0, -.6], .12, plastic, 16))
THERM = V(-3.35, 5.05, Z + 1.35)
put('thermostat_housing', block(THERM + [-.35, -.35, 0], THERM + [.35, .35, .3], plastic, .15, 'z'), rod(THERM + [0, 0, .2], THERM + [.35, -.15, .75], .2, plastic, 20))
put('upper_radiator_hose', tube('tool', [OUTLET + [.55, .13, .4], OUTLET + [1.1, .15, .9], (1.9, 7.15, 3.2), (3.0, 7.0, 4.7), (3.55, 6.85, 5.5), (3.55, 6.85, 5.95)], .2, hose, sides=20))
put('lower_radiator_hose', tube('tool', [THERM + [.2, -.08, .5], THERM + [.4, -.3, 1.3], (-3.3, 3.75, 4.6), (-3.55, 3.5, 5.4), (-3.55, 3.5, 5.95)], .2, hose, sides=20))
put('heater_hoses', *[tube('tool', [OUTLET + [.55, 0, -.45], OUTLET + [.75 + k, .1 + k, -1.1], (.9 + k * 2, 7.4, -1.8), (.7 + k * 2, 7.2, -4.4)], .13, hose, sides=16) for k in (0, .16)])
put('expansion_tank', block((-5.65, 7.95, 1.35), (-4.85, 8.9, 2.85), white, .3), block((-5.7, 8.4, 1.3), (-4.8, 8.47, 2.9), white, .32), rod((-5.25, 8.85, 1.85), (-5.25, 9.02, 1.85), .28, white, 28))
put('expansion_tank_cap', tube('tool', [(-5.25, 9.0, 1.85), (-5.25, 9.22, 1.85), (-5.25, 9.26, 1.85)], [.34, .34, .27], black, sides=28, bend=False))
put('expansion_hoses', tube('tool', [(-5.25, 8.0, 2.55), (-5.2, 7.0, 3.6), (-4.5, 5.6, 4.6), (-3.6, 3.9, 4.7)], .13, hose, sides=16), tube('tool', [(-5.0, 8.65, 2.8), (-4.7, 8.2, 3.9), (-4.1, 7.3, 5.2), (-3.55, 7.1, 5.95)], .08, hose, sides=12))

# ---- gearbox, driveshafts, starter, mounts
put('transmission', s.loft('tool', [[(x, CRANK_Y + r * math.sin(a) * 1.02, Z - .15 * k + r * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)] for x, r, k in ((LEFT, 1.62, 0), (.25, 1.62, 0), (.95, 1.3, .5), (1.4, 1.2, 1), (3.1, 1.05, 1), (3.35, .8, 1))], cast),
    rod((.35, 3.35, 0), (1.95, 3.35, 0), 1.0, cast, 40), *[box((x, 3.2, Z - 1.3), (x + .07, 5.5, Z + 1.05), cast) for x in (1.6, 2.1, 2.6)])
put('gear_linkage', tube('tool', [(1.7, 5.35, Z - .3), (1.7, 5.95, Z - .3)], .1, zinc, sides=14), s.beam([(1.7, 5.9, Z - .3), (2.3, 5.95, Z - .5)], .12, .06, zinc, 'z'), *[tube('tool', [(2.3 + k, 5.98, Z - .5), (2.2 + k, 6.0, -.9), (1.0 + k, 5.6, -2.6), (.6 + k, 5.2, -4.4)], .06, black, sides=10) for k in (0, .2)])
put('starter', rod((-.95, 4.75, Z + 1.75), (.02, 4.75, Z + 1.75), .33, black, 28), rod((-.75, 5.2, Z + 1.75), (-.05, 5.2, Z + 1.75), .2, zinc, 20))
boot = lambda x0, x1, y0, y1: tube('tool', [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, 0) for t in np.linspace(0, 1, 11)], [.38 - .17 * t + (.04 if i % 2 else 0) for i, t in enumerate(np.linspace(0, 1, 11))], rubber, sides=24, bend=False)
put('driveshafts', rod((1.9, 3.35, 0), (6.4, 3.16, 0), .13, steel, 20), boot(2.1, 2.9, 3.34, 3.3), boot(6.1, 5.4, 3.17, 3.2), rod((.4, 3.35, 0), (-6.4, 3.16, 0), .13, steel, 20), boot(-6.1, -5.4, 3.16, 3.18), boot(-3.6, -4.3, 3.24, 3.22))
put('engine_mount_right', block((-5.3, 7.55, Z - .55), (-4.2, 7.8, Z + .55), cast, .2), rod((-5.0, 6.95, Z), (-5.0, 7.55, Z), .5, rubber, 28), block((-6.1, 6.7, Z - .7), (-4.55, 6.95, Z + .7), metal, .2), *[s.nut((-4.4, 7.8, Z + k), (0, 1, 0), .1, .12, .1) for k in (-.32, .32)], *bolts([(-5.95, 6.95, Z + k) for k in (-.5, .5)], (0, 1, 0), .09))
put('engine_mount_left', rod((2.3, 5.45, Z - .2), (2.3, 6.0, Z - .2), .45, rubber, 28), block((1.75, 5.25, Z - .75), (2.85, 5.47, Z + .35), cast, .15), block((1.85, 5.98, Z - 1.0), (4.9, 6.12, Z + .6), metal, .2))

# ---- battery beside and behind the air cleaner, fuse box, brake fluid
post = lambda x: rod((x, 8.03, -1.55), (x, 8.22, -1.55), .09, zinc, 18)
put('battery', block((2.35, 6.2, -2.95), (4.55, 7.95, -1.25), black, .08), block((2.32, 7.9, -2.98), (4.58, 8.05, -1.22), black, .08), post(4.2), post(2.75))
put('battery_tray', block((2.1, 6.1, -3.1), (4.8, 6.2, -1.1), plastic, .1), block((2.1, 6.1, -3.1), (4.8, 6.6, -3.0), plastic, .03), block((2.1, 6.1, -1.2), (4.8, 6.6, -1.1), plastic, .03), *[rod((x, 6.15, -2.3), (x, 8.2, -2.3), .035, zinc, 10) for x in (2.22, 4.68)])
put('battery_tray_panel', block((2.15, 6.12, -1.06), (4.75, 7.85, -1.0), plastic, .1, 'z'), *[box((x - .04, 6.3, -1.02), (x + .04, 7.7, -.95), plastic) for x in (2.8, 3.45, 4.1)])
put('battery_bracket', box((2.12, 8.05, -2.4), (4.78, 8.1, -2.2), zinc))
put('battery_bracket_nuts', *[s.nut((x, 8.1, -2.3), (0, 1, 0), .07, .08, .05) for x in (2.22, 4.68)])
put('battery_negative', block((4.05, 8.08, -1.78), (4.38, 8.18, -1.32), zinc, .08), tube('tool', [(4.25, 8.13, -1.65), (4.72, 8.15, -1.7), (4.95, 7.6, -1.9), (4.95, 6.7, -2.1)], .07, black, sides=12), s.nut((4.3, 8.18, -1.4), (0, 1, 0), .05, .06, .04))
red = m.material('cable_red', (.4, .02, .02), 0, .5)
put('battery_positive', block((2.58, 8.08, -1.78), (2.92, 8.18, -1.32), zinc, .08), tube('tool', [(2.66, 8.13, -1.6), (2.15, 8.1, -1.5), (1.6, 7.3, -.9)], .08, red, sides=12), s.nut((2.82, 8.18, -1.4), (0, 1, 0), .05, .06, .04))
put('starter_cable', tube('tool', [(1.6, 7.3, -.9), (1.2, 6.75, -.1), (.8, 6.2, .8), (.3, 5.6, 2.9), (-.2, 5.35, 3.4)], .08, red, sides=12))
put('battery_clamp_cover', block((2.54, 8.27, -1.84), (2.96, 8.32, -1.26), s.red, .08), *[box((x - .02, 8.12, -1.8), (x + .02, 8.3, -1.3), s.red) for x in (2.555, 2.945)])
put('battery_shield', block((2.4, 8.37, -2.0), (3.3, 8.41, -1.15), black, .06), box((3.26, 8.07, -1.95), (3.3, 8.39, -1.2), black), box((2.45, 8.07, -2.0), (3.28, 8.39, -1.96), black))
put('battery_cover', block((2.08, 8.55, -3.1), (4.82, 8.62, -.95), plastic, .12), *[box((x - .03, 8.3, -3.0), (x + .03, 8.58, -1.05), plastic) for x in (2.12, 4.78)], box((2.2, 7.9, -1.0), (4.7, 8.58, -.95), plastic), box((2.2, 8.3, -3.1), (4.7, 8.58, -3.05), plastic), *[box((x - .04, 8.61, -2.9), (x + .04, 8.65, -1.15), plastic) for x in (2.8, 3.45, 4.1)])
put('fuse_box', block((4.95, 7.6, 1.2), (5.9, 8.45, 2.9), black, .12), block((4.9, 8.42, 1.15), (5.95, 8.62, 2.95), black, .15))
put('brake_booster', tube('tool', [(1.35, 7.6, -3.9), (1.35, 7.6, -3.7), (1.35, 7.6, -3.05), (1.35, 7.6, -2.85)], [.95, 1.15, 1.1, .6], black, sides=40, bend=False), rod((1.35, 7.6, -2.9), (1.35, 7.6, -1.5), .2, cast, 20))
put('brake_reservoir', block((1.0, 7.85, -2.7), (1.7, 8.6, -1.55), white, .2), tube('tool', [(1.35, 8.58, -1.85), (1.35, 8.75, -1.85), (1.35, 8.78, -1.85)], [.24, .24, .18], black, sides=24, bend=False))

# ---- the body around it: aprons, strut towers, cross panel, cowl
edge = [(z, float(np.interp(z, [-1.55, .3, 2.5, 4.6, 5.9, 6.95], [7.55, 7.35, 6.95, 6.3, 5.6, 4.6])) - .55, float(np.interp(z, [-3, -1.5, 1, 3, 5, 6.3], [8.9, 9.0, 9.0, 8.7, 8.1, 7.6]))) for z in np.linspace(-3.6, 3.5, 26)]                # ends behind the headlight
wall = [[(x, y, z), (x - .12, y - .25, z), (5.45 if z < 3.7 else 5.1, 7.3 if abs(z) < 3.6 else 6.8, z), (5.4 if z < 3.7 else 5.0, 6.62 if abs(z) < 3.55 else 3.0, z)] for z, x, y in edge]
put('fender_apron', m.add('tool', [m.at(*p) for r in wall for p in r], [(i * 4 + j, i * 4 + j + 1, i * 4 + j + 5, i * 4 + j + 4) for i in range(len(wall) - 1) for j in range(3)], metal), twin=True)
put('strut_tower', tube('tool', [(5.85, 6.7, -.35), (5.85, 8.55, -.35), (5.85, 8.75, -.35)], [1.0, .92, .72], metal, sides=40, bend=False), twin=True)
put('strut_mount', rod((5.85, 8.72, -.35), (5.85, 8.86, -.35), .42, rubber, 32), s.nut((5.85, 8.86, -.35), (0, 1, 0), .13, .16, .15), *[s.nut((5.85 + .58 * math.cos(a), 8.74, -.35 + .58 * math.sin(a)), (0, 1, 0), .07, .08, .08) for a in np.radians([90, 210, 330])], twin=True)
bar = [(x, 7.62 - .012 * x * x, 6.35 - .02 * x * x) for x in np.linspace(-4.75, 4.75, 21)]
put('radiator_support', s.loft('tool', [[(x, y + b, z + a) for a, b in ((-.42, -.1), (.3, -.1), (.3, .1), (-.42, .1))] for x, y, z in bar], metal), box((-4.9, 2.6, 5.75), (4.9, 2.95, 6.5), metal), *[box((x - .15, 2.9, 5.85), (x + .15, 7.4, 6.3), metal) for x in (-4.6, 4.6)])
put('hood_hinge', s.beam([(6.2, 9.0, -1.5), (6.2, 9.3, -1.2), (6.2, 9.5, -.6)], .3, .06, metal, 'x'), rod((6.1, 9.0, -1.5), (6.3, 9.0, -1.5), .1, zinc, 16), twin=True)
put('headlight_screw', *s.bolt((5.55, 7.86, 5.0), (0, 1, 0), .08, .3), twin=True)
put('headlight_clips', *[box((x - .12, 6.55, 4.45), (x + .12, 6.95, 4.68), white) for x in (5.2, 6.2)], twin=True)
put('headlight_connector', *s.plug((5.7, 7.2, 4.7), (0, 0, -1), w=.34, h=.24, length=.32), tube('tool', [(5.7, 7.2, 4.3), (5.5, 7.05, 3.9), (5.2, 6.7, 3.6)], .06, black, sides=10), twin=True)
put('hood_latch', box((-.35, 7.7, 6.2), (.35, 7.95, 6.45), black), box((-.06, 7.72, 6.45), (.06, 7.98, 6.6), zinc))
cowl = [[(x, y - .02 * x * x * .25, z - .012 * x * x) for z, y in ((-1.05, 10.1), (-1.35, 9.55), (-1.75, 9.35), (-3.1, 9.35), (-3.1, 9.2), (-1.65, 9.2), (-1.2, 9.4), (-.92, 10.05))] for x in np.linspace(-6.9, 6.9, 29)]
put('cowl', s.loft('tool', cowl, black))
put('dash_panel', s.loft('tool', [[(x, y, z) for z, y in ((-4.3, 2.5), (-3.95, 5.5), (-3.95, 7.9), (-3.1, 9.0), (-3.2, 9.0), (-4.05, 7.95), (-4.05, 5.5), (-4.4, 2.5))] for x in (-5.4, 5.4)], metal))

for o in group:
    o.data.name = o.name
s.finish(f'{out}/bay.glb', group)
if '--pictures' in sys.argv:
    for name, eye, look in (('bay_top', (0, 24, 13), (0, 6.5, 1)), ('bay_front', (-12, 12, 20), (0, 6, 1)), ('bay_belts', (-18, 8, 6), (-3, 5.5, 1.5)), ('bay_rear', (8, 15, -14), (0, 6, 0))):
        m.picture(f'{out}/{name}.png', eye=eye, look=look, size=(900, 600))
