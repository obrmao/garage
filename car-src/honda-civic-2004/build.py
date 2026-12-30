"""Builds the 3D files of the 2004 Honda Civic 1.6 5-door. Needs: pip install bpy. Run from the repo's folder:

    python3 car-src/honda-civic-2004/build.py OUT_FOLDER [--pictures]

It writes base.glb (wheels and floor), body.glb, cabin.glb, cabin_trim.glb and jacking.glb (jacks, stands and chocks). App units: 1 = 10 cm, x to the car's left, y up, z forward, 0 at the middle of the front axle on the ground.

The body is one smooth closed surface, `depth`, made from the car's outline seen from the side, from above and from the front.
Every panel, window and lamp is a piece of that surface, cut along lines drawn on it with car-src/tools/surface.py."""
import math
import os
import sys

sys.path[:0] = ['car-src/tools', 'car-src/ram-1500-2023']
import shapes as s  # noqa: E402  (the shape tools of the Ram; brings bpy)
import numpy as np  # noqa: E402
import surface as f  # noqa: E402
from surface import MAPS, bend, chair, closed, curve, mirror, nose, piece, reach, rounded, side, soft, strip, tab, tail, top  # noqa: E402

m, out = s.m, sys.argv[1]
os.makedirs(out, exist_ok=True)
both, one, box, rod, tube = s.both, s.one, s.box, s.rod, s.tube

# ---- published sizes
BASE, REAR = 26.8, -34.4                                     # the front overhang, 84.5 cm, is read off photos
TIRE, TIRE_W, RIM = 3.075, 1.95, 1.905                       # 195/60R15
TRACK = (14.70, 14.65)
AXLES = (0, -BASE)

paint = m.material('paint_silver', (.42, .45, .48), .45, .34)
black, dark, chrome, rubber = s.black, s.dark, s.chrome, s.rubber
glass, tint = s.glass, s.clear('glass_rear', (.02, .025, .03), .6)
trim = m.material('cabin_grey', (.16, .165, .17), 0, .85)
light = m.material('headliner', (.5, .5, .48), 0, .9)
cloth = m.material('seat_cloth', (.055, .058, .065), 0, .95)
alloy = m.material('alloy', (.6, .61, .63), .8, .3)
paper = m.material('filter_paper', (.62, .6, .52), 0, .95)

# ---- the surface
TOP = [(9.2, 6.1), (8.3, 6.8), (7.3, 7.4), (6.3, 7.9), (5, 8.45), (3, 9.12), (1, 9.68), (-.6, 10.08), (-1.6, 10.55), (-3, 11.35), (-5, 12.4), (-7, 13.3), (-9, 14.0), (-11, 14.5), (-13, 14.8),
       (-15.5, 14.95), (-18, 14.93), (-21, 14.78), (-24.5, 14.48), (-28, 14.08), (-31, 13.62), (-33, 13.25), (-35, 12.8)]
SIDE = [(1.5, 7.9), (2.2, 8.05), (3, 8.2), (4.5, 8.36), (6, 8.46), (6.7, 8.475), (7.5, 8.44), (8.4, 8.3), (9.3, 8.06), (10.3, 7.7), (11.3, 7.3), (12.2, 6.9), (13.1, 6.45), (14.1, 5.85), (15, 5.2)]
FRONT = [(1.5, 7.55), (2.5, 8.1), (3.5, 8.4), (4.5, 8.45), (5.3, 8.36), (6.0, 8.12), (6.7, 7.75), (7.3, 7.25), (8, 6.4), (9, 4.8)]
FRONT_BEND = [(0, 0), (1.4, .06), (2.8, .32), (3.7, .66), (4.65, 1.2), (5.6, 2.05), (6.5, 3.25), (7.25, 4.6), (7.9, 6.3), (8.55, 9)]
BACK = [(1.5, -33.5), (2.5, -34.0), (3.5, -34.33), (4.5, -34.4), (5.2, -34.32), (5.8, -34.08), (7, -33.98), (8.5, -33.8), (9.6, -33.5), (11.5, -32.55), (13, -31.75), (14, -31.2)]
BACK_BEND = [(0, 0), (1.9, .07), (3.7, .32), (5.1, .72), (6.0, 1.15), (6.8, 1.75), (7.45, 2.6), (8, 3.8), (8.55, 6)]


def depth(x, y, z):
    """How far a point is outside the body, roughly. Below 0 is inside."""
    x = np.abs(x)
    flare = sum(.1 * np.clip(1 - np.abs(np.hypot(y - TIRE, z - a) - 3.5) / 1.1, 0, 1) ** 2 for a in AXLES)
    wide = soft(y, SIDE) * soft(z, [(8, .975), (3, .99), (-3, 1), (-22, 1), (-30, .965), (-35, .94)], 1.5) + flare
    roof = soft(z, TOP) - .5 * (x / 6.5) ** 2.4
    slope = np.hypot(1, (soft(z + .1, TOP) - soft(z - .1, TOP)) / .2)
    front = soft(y, FRONT, .3) - tab(x, FRONT_BEND)
    back = soft(y, BACK, .25) + tab(x, BACK_BEND)
    d = bend(x - wide, (y - roof) / slope, 1.5)
    d = bend(d, (z - front) * .8, .8)
    return bend(d, (back - z) * .85, .5)


NOSE, TAIL = .5, -27.0
LAMP = np.array([3.5, 5.4, 2.4])                             # a point behind the left headlight
f.use(depth, 6.2, NOSE, TAIL, LAMP)
groups = {'body': [], 'base': [], 'cabin': [], 'cabin_trim': [], 'jacking': []}


def put(group, o, twin=False):
    groups[group].extend(both(o) if twin else [o])
    return o


# ---- the lines the panels share
arch = lambda a, d0, d1, r=3.42: [(a + r * math.cos(math.radians(d)), TIRE + r * math.sin(math.radians(d))) for d in np.linspace(d0, d1, 40)]
SILL = 2.0
screen = top(curve((7.0, -2.0), (6.8, -3.8), (6.35, -6.3), (5.85, -8.4), (5.3, -10.4)))                      # the windshield's left edge, from the bottom up
screen_low = top(curve((0, -.95), (3, -1.15), (5.2, -1.5), (7.0, -2.0)))
screen_high = top(curve((5.3, -10.4), (3, -10.1), (0, -10.0)))
ditch = top(curve((5.3, -10.4), (5.4, -14), (5.4, -20), (5.3, -26), (5.1, -30.6)))                           # between the roof and the side
hood_side = top(curve((7.0, -2.0), (6.9, .2), (6.6, 2.0), (6.0, 3.9), (5.1, 5.6), (3.9, 6.9)))
hood_front = top(curve((3.9, 6.9), (2.4, 7.45), (0, 7.65)))
door_top = [(-5.0, 11.35), (-7.0, 12.4), (-9.4, 13.2), (-12, 13.7), (-14.9, 13.92), (-18.5, 13.88), (-21.9, 13.62)]
door_rear = [(-21.9, 13.62), (-22.75, 11.6), (-23.1, 9.6), (-23.05, 7.9), (-22.7, 6.6), (-22.1, 5.3), (-21.95, 4.0), (-21.9, 2.85)]
belt = lambda z: tab(z, [(-2, 9.2), (-5, 9.3), (-14.9, 9.62), (-23.1, 9.85), (-30, 10.0)])
FRONT_EDGE = -5.0

# ---- hood, windshield, roof
hood_line = mirror(hood_front[::-1] + hood_side[::-1] + screen_low[::-1])
put('body', piece('hood', 'ring', hood_line, paint))
under = piece('hood_inner', 'ring', hood_line, dark, g=-.15, gap=.1, edge=0)
under.data.flip_normals()
put('body', under)
screen_line = mirror(screen_low + screen + screen_high)
put('body', piece('windshield', 'ring', screen_line, glass, g=-.03, edge=.1))
put('body', piece('windshield_frame', 'ring', screen_line, black,
                  [mirror(top(curve((0, -1.9), (3, -2.1), (5.1, -2.45), (6.45, -2.95))) + top(curve((6.45, -2.95), (5.95, -6.1), (5.45, -8.4), (5.0, -9.9))) + top(curve((5.0, -9.9), (3, -9.65), (0, -9.55))))], g=-.07, edge=0))
roof_rear = top(curve((5.1, -30.6), (3, -31.0), (0, -31.1)))
put('body', piece('roof', 'ring', mirror(screen_high[::-1] + ditch + roof_rear), paint))

# ---- front fender: up to the hood, the lamp and the bumper
bumper_cut = side(curve((2.45, 5.47), (3.3, 5.72), (4.3, 5.95)))
lamp_back = side(curve((4.3, 5.95), (3.75, 6.75), (3.0, 7.75)))
lamp_z = 3.6
lamp_top = side([(3.0, 7.75)]) + [p for p in hood_side if p[2] > lamp_z]
hood_line = [p for p in hood_side if p[2] <= lamp_z - .15]
fender = side(arch(0, 44, 180) + [(-3.45, 2.1), (FRONT_EDGE, 2.1), (FRONT_EDGE, 9.3)]) + side([(FRONT_EDGE, 9.3), (-2.3, 9.28)]) + hood_line + side([(3.0, 7.75)]) + lamp_back[::-1] + bumper_cut[::-1]
put('body', piece('front_fender', 'ring', fender, paint), True)

# ---- the side of the body: pillars, roof rail, sill and rear quarter in one
gate_high = tail(curve((5.2, 13.15), (5.7, 12.0), (6.05, 10.7), (6.2, 9.45)))                                 # the tailgate's edge above the lamp
gate_low = tail(curve((6.2, 9.45), (5.75, 8.2), (5.0, 6.45)))                                                # and beside it
lamp_side = side(curve((-32.05, 9.3), (-31.6, 7.9), (-31.0, 6.35)))                                          # the front edge of the taillight
quarter_window = side(rounded([(-23.6, 10.0), (-23.2, 11.7), (-22.55, 13.35), (-25.3, 13.15), (-27.1, 12.75), (-28.3, 11.5), (-28.75, 10.15)], .5))
body_side = (screen + ditch + gate_high + side([(-32.3, 9.4), (-32.05, 9.3)]) + lamp_side + side(curve((-31.0, 6.35), (-30.0, 6.0), (-29.25, 5.5))) + side(arch(-BASE, 135, 0)) +
             side([(-23.3, SILL), (FRONT_EDGE - .1, SILL), (FRONT_EDGE - .1, 2.8), (-21.95, 2.8)]) + side(curve(*door_rear[::-1])) + side(curve(*door_top[::-1])) + side([(FRONT_EDGE, 11.35), (FRONT_EDGE, 9.34), (-2.3, 9.34)]))
put('body', piece('body_side', 'ring', body_side, paint, [quarter_window]), True)
put('body', piece('quarter_window', 'ring', quarter_window, tint, g=-.03, gap=.02, edge=.08), True)

JACK = {'front': -4.8, 'rear': -20.9}                        # the lifting points on the sill, measured in the manual's drawing
for k, z in JACK.items():
    put('body', one(f'lift_point_{k}', box((7.15, 1.72, z - .35), (7.25, 2.12, z + .35), dark)), True)

# ---- doors: a painted lower half, a black frame, and the window in it
split = -14.55
front_top, rear_top = [p for p in curve(*door_top) if p[0] >= split], [p for p in curve(*door_top) if p[0] <= split]
low_front = [(FRONT_EDGE, 2.85), (split, 2.85), (split, belt(split) - .12), (FRONT_EDGE, belt(FRONT_EDGE) - .12)]
rear_edge = curve(*door_rear)
low_rear = [p for p in rear_edge if p[1] <= belt(-23.1) - .12]
put('body', piece('door_front', 'ring', side(closed(low_front)), paint), True)
put('body', piece('door_rear', 'ring', side([(split, belt(split) - .12)] + low_rear + [(split, 2.85), (split, belt(split) - .12)]), paint), True)
windows = {'front': rounded([(-6.1, 9.62), (-6.1, 11.45), (-7.6, 12.3), (-9.6, 12.9), (-12.1, 13.38), (-14.1, 13.53), (-14.1, 9.85)], .25),
           'rear': rounded([(-15.0, 9.88), (-15.0, 13.55), (-18.5, 13.52), (-21.65, 13.3), (-22.4, 11.5), (-22.72, 10.05)], .25)}
frames = {'front': front_top + [(split, belt(split) - .12), (FRONT_EDGE, belt(FRONT_EDGE) - .12), (FRONT_EDGE, 11.35)],
          'rear': rear_top + [p for p in rear_edge if p[1] >= belt(-23.1) - .12] + [(split, belt(split) - .12), (split, 13.9)]}
for k, mat in (('front', glass), ('rear', tint)):
    put('body', piece(f'door_{k}_frame', 'ring', side(frames[k]), black, [side(windows[k])], g=-.015), True)
    put('body', piece(f'door_{k}_window', 'ring', side(windows[k]), mat, g=-.05, gap=0, edge=.08), True)
for k, z in (('front', -13.1), ('rear', -21.2)):
    y = 8.35 + (.1 if k == 'rear' else 0)
    cup = piece('tool', 'ring', side(rounded([(z - .75, y - .42), (z + .75, y - .42), (z + .75, y + .4), (z - .75, y + .4)], .36)), dark, g=.012, gap=0, edge=0)
    lift = piece('tool', 'ring', side(rounded([(z - .62, y - .08), (z + .66, y - .08), (z + .6, y + .32), (z - .62, y + .32)], .16)), black, g=.12, gap=0, edge=.1)
    put('body', one(f'door_{k}_handle', cup, lift), True)
for k, a, b in (('front', FRONT_EDGE - .35, split + .25), ('rear', split - .25, -21.9)):
    put('body', piece(f'door_{k}_strip', 'ring', side(rounded([(a, 5.55), (b, 5.65), (b, 6.15), (a, 6.05)], .12)), paint, g=.1, gap=0, edge=.13), True)
put('body', piece('side_repeater', 'ring', side(closed(s.circle(-4.2, 8.1, .26, 24))), s.amber, g=.06, gap=0, edge=.08), True)
flap = side(closed(s.circle(-28.0, 8.0, .82, 48)))
put('body', one('fuel_flap', piece('tool', 'ring', flap, paint, g=.02, gap=0, edge=.03), strip(closed(flap), 'ring', .025, dark, .01)))                         # on the car's left

# ---- the front: bumper, grille, lamps
lamp_in = nose(curve((3.55, 6.0), (3.5, 6.45), (3.75, 6.95))) + hood_front[:1]
lamp_bottom = nose(curve((3.55, 6.0), (4.6, 5.8), (5.7, 5.78))) + bumper_cut[-1:]
lamp_line = lamp_bottom + lamp_back + lamp_top + lamp_in[::-1]
grille_line = [(0, 5.8), (1.9, 5.85), (2.7, 6.02), (3.1, 6.3), (3.15, 6.55), (2.6, 6.76), (1.4, 6.88), (0, 6.92)]
grille = lambda d=0: mirror(nose([(x * (1 - d / 3.2), 6.36 + (y - 6.36) * (1 - d / .55)) for x, y in f.fine(grille_line)]))
arch_front = side(arch(0, 44, 3))
VALANCE = 2.55
low_edge = lambda y: side([(3.4, y), (5.0, y)]) + nose([(6.4, y), (3.8, y), (0, y)])
upper_arch = [p for p in arch_front if p[1] > VALANCE]
intake = rounded([(-4.6, 3.05), (4.6, 3.05), (5.3, 3.75), (4.4, 3.95), (-4.4, 3.95), (-5.3, 3.75)], .18)
half = hood_front[::-1] + lamp_in[::-1] + lamp_bottom + bumper_cut[::-1][1:] + upper_arch + low_edge(VALANCE)
put('body', piece('front_bumper', 'nose', mirror(half), paint, [grille(-.05), nose(intake)]))
put('body', piece('front_bumper_lower', 'nose', mirror(low_edge(VALANCE)[::-1] + [p for p in arch_front if p[1] <= VALANCE] + side([(3.4, 1.9), (5.0, 1.8)]) + nose([(6.4, 1.75), (3.8, 1.7), (0, 1.7)])), black))
slats = [strip(nose([(-w, y), (w, y)]), 'nose', .07, black, -.08, .05) for y, w in ((6.0, 2.4), (6.18, 2.75), (6.36, 2.9), (6.54, 2.8), (6.72, 2.3))]
put('body', one('grille_slats', piece('tool', 'nose', grille(), dark, g=-.3, gap=0, edge=0), *slats))
put('body', strip(closed(grille(.02)), 'nose', .075, chrome, .02))
groups['body'][-1].name = 'grille_surround'


def badge(name, how, y, w, h):
    """The place of the badge, without its letter."""
    o = nose if how == 'nose' else tail
    line = o(rounded([(-w * .8, y - h), (w * .8, y - h), (w, y + h), (-w, y + h)], .14))
    return one(name, piece('tool', how, line, dark, g=.1, gap=0, edge=.25), strip(line, how, .05, chrome, .12))


put('body', badge('badge_front', 'nose', 6.36, .48, .37))
put('body', one('lower_grille', piece('tool', 'nose', nose(intake), dark, g=-.15, gap=0, edge=0), *[strip(nose([(-4.5, y), (4.5, y)]), 'nose', .06, black, -.05, .04) for y in (3.28, 3.5, 3.72)]))
plate_line = nose(rounded([(-2.6, 4.45), (2.6, 4.45), (2.6, 5.55), (-2.6, 5.55)], .08))
put('body', piece('front_plate_holder', 'nose', plate_line, black, g=.06, gap=0, edge=.1))

# lamp units: a bowl behind a clear lens, two round reflectors and the turn signal at the outer end
put('body', piece('headlight_lens', 'lamp', lamp_line, s.lens, step=.3, g=0, edge=.05), True)
bowl = [piece('tool', 'lamp', lamp_line, s.lamp, g=-.42, edge=0, gap=0, step=.3)]
for x, y, r in ((4.45, 6.62, .4), (5.35, 6.72, .5)):
    p = np.array(nose([(x, y), (x, y)])[0])
    d = np.array([.18, .02, 1.]) / np.linalg.norm([.18, .02, 1.])
    bowl += [tube('tool', [p - d * .75, p - d * .22], [r * .6, r], chrome, sides=28), rod(p - d * .23, p - d * .2, r * .84, s.steel, 28), rod(p - d * .21, p - d * .1, r * .3, s.lamp, 16)]
bowl += [s.prism(s.round_off([(4.3, 6.35), (5.4, 6.35), (5.4, 6.95), (4.3, 6.95)], .2), 'z', 4.7, 5.0, black)]
put('body', one('headlight', *bowl), True)
turn = side(curve((4.2, 6.35), (3.95, 6.85), (3.5, 7.45))) + side(curve((3.5, 7.45), (3.95, 7.4), (4.45, 7.25))) + side([(4.45, 7.25), (4.6, 6.4), (4.2, 6.35)])
put('body', piece('turn_signal_front', 'lamp', turn, s.lamp, step=.3, g=-.2, gap=.08, edge=.1), True)

# ---- the rear: tailgate with its window, lamps, bumper
gate_top = tail(curve((0, 13.4), (3.2, 13.35), (5.2, 13.15)))
gate_foot = tail(curve((5.0, 6.45), (4.2, 5.85), (2.9, 5.62), (0, 5.58)))
rear_window = tail(curve((0, 12.95), (3, 12.9), (4.75, 12.7))) + tail(curve((4.75, 12.7), (5.2, 11.6), (5.6, 10.35))) + tail(curve((5.6, 10.35), (3.2, 10.0), (0, 9.9)))
gate_belt = tail(curve((6.08, 9.95), (3.2, 9.55), (0, 9.45)))
put('body', piece('tailgate', 'tail', mirror(gate_belt[::-1] + [p for p in gate_high if p[1] < 9.95] + gate_low + gate_foot), paint))
put('body', piece('tailgate_frame', 'tail', mirror(gate_top + [p for p in gate_high if p[1] > 9.95] + gate_belt), black, [mirror(rear_window)], g=-.02))
put('body', piece('rear_window', 'tail', mirror(rear_window), tint, g=-.04, gap=0, edge=.08))
lamp_foot = tail([(5.0, 6.45), (6.4, 6.4)]) + side([(-32.0, 6.36), (-31.0, 6.35)])
lamp_roof = tail([(6.2, 9.45), (6.5, 9.43)]) + side([(-32.3, 9.38), (-32.05, 9.3)])
put('body', piece('taillight_lens', 'tail', lamp_roof + lamp_side + lamp_foot[::-1] + gate_low[::-1], s.red, g=.05, edge=.2), True)


def across(y, k):
    """A point of the taillight at a height: 0 is its inner edge, 1 the outer one."""
    e = [(lambda q: [np.interp(y, q[::-1, 1], q[::-1, 0]), y])(MAPS['tail'][0](np.array(line))) for line in (gate_low, lamp_side)]
    return tuple(MAPS['tail'][1](np.array([np.add(np.multiply(e[0], 1 - k), np.multiply(e[1], k))]), 0)[0])


clear = [across(7.35, k) for k in np.linspace(.04, .95, 12)] + [across(y, .95) for y in np.linspace(7.6, 9.15, 8)] + [across(9.15, k) for k in np.linspace(.85, .6, 4)] + [across(y, .55) for y in np.linspace(9.0, 8.3, 5)] + [across(8.2, k) for k in np.linspace(.5, .05, 7)]
put('body', piece('taillight_clear', 'tail', closed(clear), m.material('lamp_clear', (.82, .8, .8), .15, .2), g=.08, gap=0, edge=.1), True)
ridge = [(x, float(reach([(x, 5, -30.95 + x * x * .012)], [(0, 1, 0)])[0][1]), -31.15 + x * x * .012) for x in np.linspace(-5.2, 5.2, 41)]
spoiler = [[(x, y + b, z + a) for a, b in ((.75, .1), (-.1, .1), (-.95, -.08), (-1.0, -.24), (-.3, -.3), (.6, -.2))] for x, y, z in ridge]
put('body', s.loft('spoiler', spoiler, paint))
put('body', s.loft('high_brake_light', [[(x, y + b, z + a) for a, b in ((-.93, -.12), (-.93, -.22), (-1.03, -.23), (-1.03, -.12))] for x, y, z in ridge[16:25]], s.red))
recess = tail(rounded([(-2.8, 6.75), (2.8, 6.75), (2.9, 7.95), (-2.9, 7.95)], .15))
put('body', one('plate_recess', piece('tool', 'tail', recess, dark, g=.012, gap=0, edge=0), strip(closed(recess), 'tail', .03, dark, .01)))
bar = tail(rounded([(-3.5, 8.05), (3.5, 8.05), (3.5, 8.5), (-3.5, 8.5)], .18))
put('body', piece('tailgate_handle', 'tail', bar, chrome, g=.17, gap=0, edge=.2))
put('body', badge('badge_rear', 'tail', 9.02, .4, .32))
pivot = np.array(tail([(0, 10.2), (0, 10.2)])[0])
blade = [tuple(p) for p in MAPS['tail'][1](MAPS['tail'][0](np.array(tail([(-3.4, 10.75), (.8, 10.4)]))), .1)]
put('body', one('rear_wiper', rod(pivot + [0, 0, .1], pivot - [0, 0, .22], .2, black), tube('tool', [pivot - [0, 0, .18], np.array(blade[len(blade) // 2]) - [0, 0, .1]], .08, black, bend=False), tube('tool', blade, .05, rubber, ry=.09, bend=False)))
LINE = 2.75
bumper_top = gate_foot[::-1] + lamp_foot[1:] + side(curve((-31.0, 6.33), (-30.0, 5.98), (-29.25, 5.48)))
arch_rear = side(arch(-BASE, 135, 186))
rear_low = lambda y: side([(-30.25, y), (-31.5, y)]) + tail([(7.1, y), (3.7, y), (0, y)])
notch = tail(rounded([(5.0, 4.3), (6.1, 4.35), (6.1, 5.05), (5.1, 5.0)], .12))
put('body', piece('rear_bumper', 'tail', mirror(bumper_top + [p for p in arch_rear if p[1] > LINE] + rear_low(LINE)), paint))
put('body', piece('rear_bumper_lower', 'tail', mirror(rear_low(LINE)[::-1] + [p for p in arch_rear if p[1] <= LINE] + side([(-30.25, 2.2), (-31.5, 2.2)]) + tail([(7.1, 2.2), (3.7, 2.25), (0, 2.3)])), black))
put('body', piece('rear_reflector', 'tail', notch, s.red, g=.04, gap=0, edge=.1), True)

# ---- what shows through the gaps, and the wheel openings
for a in AXLES:
    k = 'front' if a == 0 else 'rear'
    A = np.radians(np.linspace(-14, 194, 40))
    shell = [[(x, TIRE + r * math.sin(t), a + r * math.cos(t)) for x, r in ((5.2, 2.1), (5.2, 3.34), (8.0, 3.38), (8.0, 3.46), (5.1, 3.42), (5.1, 2.1))] for t in A]
    wall = m.add('tool', [m.at(5.15, TIRE, a)] + [m.at(5.15, TIRE + 3.36 * math.sin(t), a + 3.36 * math.cos(t)) for t in A], [(0, i + 1, i + 2) for i in range(len(A) - 1)], dark)
    put('body', one(f'wheel_liner_{k}', s.loft('tool', shell, dark), wall), True)
front_shell = [p for p in hood_side[::-1] if p[2] < 2.9] + side([(-4.8, 9.1), (-4.8, 2.2), (-3.4, 2.2)]) + side(arch(0, 180, 20)) + side([(3.3, 5.7), (3.0, 7.3)])
put('body', piece('inner_front', 'ring', front_shell, dark, g=-.55, gap=0, edge=0), True)
holes = [quarter_window, side(windows['front']), side(windows['rear'])]
inner = screen + ditch + gate_high + lamp_side + side([(-30.6, 6.1), (-29.25, 5.6)]) + side(arch(-BASE, 135, 0)) + side([(-23.3, 2.2), (-4.9, 2.2), (-4.9, 9.2), (-2.4, 9.25)])
put('cabin_trim', piece('side_trim', 'ring', inner, trim, holes, g=-.32, gap=-.02, edge=0), True)
put('cabin_trim', piece('headliner', 'ring', mirror(screen_high[::-1] + ditch + roof_rear), light, g=-.3, gap=-.02, edge=0))
put('cabin_trim', piece('tailgate_trim', 'tail', mirror(gate_top + gate_high + gate_low + gate_foot), trim, [mirror(rear_window)], g=-.3, gap=-.02, edge=0))

# ---- mirrors, front wipers, aerial
M = np.array([8.65, 9.95, -5.75])
rings = []
for t in np.linspace(-1, 1, 15):
    k = max(.12, (1 - abs(t) ** 3) ** .5)
    c = M + [t * .8, .04 * t, -.14 * t]
    rings.append([(c[0], c[1] + .48 * k * math.copysign(abs(math.sin(a)) ** .7, math.sin(a)), c[2] + .06 + (.66 if math.cos(a) > 0 else .3) * k * math.copysign(abs(math.cos(a)) ** .8, math.cos(a))) for a in np.linspace(0, 2 * math.pi, 28, endpoint=False)])
put('body', s.loft('mirror_housing', rings, paint), True)
put('body', one('mirror_foot', s.loft('tool', [[(x, y + b, z + a) for a, b in ((.3, -.14), (.3, .14), (-.25, .14), (-.25, -.14))] for x, y, z in ((7.45, 9.5, -5.75), (7.95, 9.62, -5.75), (8.25, 9.75, -5.72))], black)), True)
put('body', s.loft('mirror_glass', [[(M[0] + .64 * u, M[1] + .37 * v, z - .11 * u) for u, v in s.round_off([(-1, -1), (1, -1), (1, 1), (-1, 1)], .5)] for z in (-6.0, -6.06)], chrome), True)


def lie(pts, g):
    """Points seen from above, `g` over the glass."""
    return [tuple(p) for p in MAPS['ring'][1](MAPS['ring'][0](np.array(top(pts), float)), g)]


for k, foot, line in (('left', (4.9, -1.75), [(5.5, -2.75), (-.4, -2.25)]), ('right', (-1.6, -1.35), [(-.6, -2.4), (-5.4, -2.85)])):
    a, b = np.array(lie([foot, foot], .08)[0]), lie(line, .1)
    put('body', one(f'wiper_{k}', rod(a - [0, .1, 0], a + [0, .12, 0], .2, black), tube('tool', [a + [0, .1, 0], np.array(b[len(b) // 2]) + [0, .1, 0]], .085, black, bend=False), tube('tool', b, .05, rubber, ry=.09, bend=False)))
root = np.array(top([(0, -28.6), (0, -28.6)])[0])
put('body', one('aerial', tube('tool', [root - [0, .05, -.2], root + [0, .18, -.15]], [.26, .16], black, bend=False), tube('tool', [root + [0, .1, -.05], root + [0, 1.5, -1.5]], .035, black, bend=False)))

# ---- wheels. The disc sizes are read off photos
DISC = {'front': 1.31, 'rear': 1.2}
STUDS = np.radians(np.arange(4) * 90 + 45)
for a, t, k in ((0, TRACK[0], 'front'), (-BASE, TRACK[1], 'rear')):
    x, w = t / 2, TIRE_W / 2                                 # the middle of the tire
    ring = [(RIM, -w * .86), (RIM * 1.04, -w), (2.52, -w * 1.06), (2.92, -w * .93), (3.03, -w * .78), (TIRE, -w * .45), (TIRE, w * .45), (3.03, w * .78), (2.92, w * .93), (2.52, w * 1.06), (RIM * 1.04, w), (RIM, w * .86)]
    grooves = [s.lathe([(TIRE - .02, x + g - .05), (TIRE + .004, x + g - .05), (TIRE + .004, x + g + .05), (TIRE - .02, x + g + .05)], TIRE, a, dark) for g in (-.5, -.17, .17, .5)]
    put('base', one(f'tire_{k}', s.lathe([(r, x + u) for r, u in ring], TIRE, a, rubber, 72), *grooves), True)
    rim = [s.lathe([(r, x + u) for r, u in ((RIM * .9, -w * .85), (RIM * 1.05, -w * .9), (RIM * 1.05, -w * .8), (RIM * .93, -w * .7), (RIM * .9, w * .55), (RIM * 1.0, w * .74), (RIM * 1.06, w * .8), (RIM * 1.06, w * .92), (RIM * .98, w * .92), (RIM * .87, w * .6), (RIM * .84, 0))], TIRE, a, alloy, 72),
           s.lathe([(.02, x + .28), (.78, x + .28), (.78, x + .5), (.6, x + .62), (.02, x + .62)], TIRE, a, alloy, 48)]
    for i in range(12):                                      # six pairs of spokes
        d = math.radians(30 * i + (8 if i % 2 else -8) + 15)
        c, e = np.array([0, math.sin(d), math.cos(d)]), np.array([0, math.cos(d), -math.sin(d)])
        spoke = []
        for r, u, h, b in ((.6, .56, .13, .22), (1.1, .64, .12, .2), (1.5, .68, .13, .18), (RIM * .93, .66, .17, .16)):
            q = np.array([x + u, TIRE, a]) + c * r
            spoke.append([tuple(q + e * h * i1 + np.array([1, 0, 0]) * b * (i2 - 1)) for i1, i2 in ((-1, 0), (-.7, 1), (.7, 1), (1, 0))])
        rim.append(s.loft('tool', spoke, alloy))
    put('base', one(f'rim_{k}', *rim), True)
    stud = [(TIRE + .5 * math.sin(q), a + .5 * math.cos(q)) for q in STUDS]                                   # on a 100 mm circle
    put('base', one(f'wheel_nuts_{k}', *[tube('tool', [(x + .6, y, z), (x + .76, y, z)], .1, s.zinc, sides=6) for y, z in stud]), True)
    put('base', one(f'wheel_cap_{k}', tube('tool', [(x + .6, TIRE, a), (x + .72, TIRE, a), (x + .76, TIRE, a)], [.3, .3, .23], alloy, sides=28, bend=False)), True)
    put('base', one(f'brake_disc_{k}', s.lathe([(.5, x + .1), (DISC[k], x + .1), (DISC[k], x - .12), (.5, x - .12)], TIRE, a, s.steel, 56), rod((x - 1.1, TIRE, a), (x + .3, TIRE, a), .66, s.steel, 32), *[rod((x + .2, y, z), (x + .7, y, z), .055, s.zinc, 12) for y, z in stud]), True)

# ---- the car's own jack under a lifting point, a chock at the wheel diagonally opposite
for k, z, far in (('front', JACK['front'], -BASE), ('rear', JACK['rear'], 0)):
    J, mid = 7.2, .95
    arms = [s.beam([(J + d, y, z + e * .12), (J + d, mid, z + e * 1.25)], .2, .05, s.steel, 'x') for d in (-.16, .16) for y in (.14, 1.62) for e in (-1, 1)]
    put('jacking', one(f'jack_{k}', box((J - .4, 0, z - .55), (J + .4, .1, z + .55), s.steel), box((J - .25, 1.62, z - .3), (J + .25, 1.72, z + .3), s.steel), *arms, rod((J, mid, z - 1.4), (J, mid, z + 1.4), .06, s.zinc, 14), *[rod((J - .25, mid, z + e * 1.25), (J + .25, mid, z + e * 1.25), .1, s.steel, 16) for e in (-1, 1)]), True)
    wedge = lambda e: s.prism([(far + e * 1.2, 0), (far + e * 3.3, 0), (far + e * 3.3, .35), (far + e * 3.05, 1.3), (far + e * 2.65, .95), (far + e * 2.0, .5)], 'x', -8.15, -6.6, s.amber)
    put('jacking', one(f'chock_{k}', wedge(1), wedge(-1)), True)
# a floor jack under the jacking bracket of each end, and stands under the lifting points
for k, z, d, up in (('front', 4.9, 1, 1.92), ('rear', -30.3, -1, 2.44)):
    q = lambda a: z + d * a                                  # away from the car
    deep = lambda x0, x1, y0, y1, a, b, mat: box((x0, y0, min(q(a), q(b))), (x1, y1, max(q(a), q(b))), mat)
    put('jacking', one(f'floor_jack_{k}', deep(-.95, -.8, .25, .95, .3, 6.2, s.red), deep(.8, .95, .25, .95, .3, 6.2, s.red), deep(-.95, .95, .5, .85, 4.4, 6.2, s.red), s.beam([(0, .8, q(5.0)), (0, up - .42, z)], .7, .25, s.red, 'x'),
        rod((0, up - .42, z), (0, up, z), .35, s.steel, 28), *[rod((x, .28, q(a)), (x + .3, .28, q(a)), .28, dark, 20) for x in (-1.25, .95) for a in (.5, 5.8)], tube('tool', [(0, .8, q(6.0)), (0, 2.6, q(7.6)), (0, 6.5, q(10.2))], .11, s.steel, sides=14)))
    z = JACK[k]
    feet = [(7.2 + a * .75, 0, z + b * .75) for a in (-1, 1) for b in (-1, 1)]
    put('jacking', one(f'axle_stand_{k}', *[s.beam([p, (7.2 + (p[0] - 7.2) * .22, 1.1, z + (p[2] - z) * .22)], .16, .16, s.amber, 'x') for p in feet], *[box((7.2 - .8, .1, z + e * .72 - .05), (7.2 + .8, .2, z + e * .72 + .05), s.amber) for e in (-1, 1)], rod((7.2, .75, z), (7.2, 1.6, z), .14, s.steel, 18), box((6.95, 1.6, z - .3), (7.45, 1.71, z + .3), s.steel)), True)

floor = [(-4.4, 1.95), (-22.6, 1.95), (-23.5, 4.0), (-33.4, 4.05), (-33.4, 4.35), (-23.3, 4.3), (-22.4, 2.25), (-4.4, 2.25)]
put('base', one('floor', s.prism(floor, 'x', -5.0, 5.0, dark), *[box((a, 1.95, -22.8), (b, 2.25, -4.4), dark) for a, b in ((5.0, 7.85), (-7.85, -5.0))]))

# ---- cabin: seats, dash and steering wheel, simplified. The gear lever stands on the dash; the floor is flat
put('cabin', chair('seat_front', 3.55, -12.0, 5.2, 2.3, cloth, trim, .95), True)
put('cabin', chair('seat_rear_outer', 4.2, -21.4, 5.4, 1.95, cloth, trim, .86), True)
put('cabin', chair('seat_rear_middle', 0, -21.4, 5.4, 1.85, cloth, trim, .86))
dash = [(-4.3, 9.0), (-6.0, 9.2), (-7.4, 8.95), (-8.0, 8.35), (-7.9, 7.6), (-7.3, 6.9), (-6.6, 6.7), (-4.3, 6.7)]
low = [(-4.3, 6.7), (-6.6, 6.7), (-7.0, 6.2), (-6.4, 5.0), (-5.2, 4.7), (-4.3, 4.7)]
put('cabin', one('dashboard', s.prism(s.round_off(dash, .4), 'x', -7.2, 7.2, trim), s.prism(low, 'x', 1.4, 7.1, trim), s.prism(s.round_off([(-6.1, 9.0), (-7.0, 9.75), (-8.1, 9.5), (-8.1, 8.4), (-6.4, 8.1)], .3), 'x', 2.1, 4.9, trim), box((-1.3, 6.9, -8.15), (1.3, 8.6, -7.0), black)))
hub, tilt = np.array([3.55, 8.3, -9.2]), math.radians(28)
way, upw = np.array([0, math.sin(tilt), -math.cos(tilt)]), np.array([0, math.cos(tilt), math.sin(tilt)])
at = lambda r, a: hub + r * (np.array([1, 0, 0]) * math.cos(a) + upw * math.sin(a))
arms = [tube('tool', [hub - way * .1, at(1.8, a)], .2, black, ry=.09, bend=False) for a in np.radians([10, 170, 235, 305])]
put('cabin', one('steering_wheel', tube('tool', [tuple(at(1.85, a)) for a in np.linspace(0, 2 * math.pi, 49)], .15, black, bend=False, sides=12), rod(hub - way * .25, hub + way * .18, .72, black, 32), rod(hub - way * 1.9, hub, .3, black, 16), *arms))
put('cabin', one('center_console', s.prism(s.round_off([(-4.5, 6.7), (-7.2, 6.8), (-8.7, 6.3), (-8.6, 5.7), (-7.0, 4.9), (-4.5, 4.7)], .25), 'x', -1.35, 1.35, trim), rod((0, 6.3, -8.2), (0, 7.3, -8.9), .1, black), rod((0, 7.2, -8.83), (0, 7.75, -9.2), .27, black)))
carpet = [(-4.4, 2.27), (-22.4, 2.27), (-23.28, 4.34), (-32.7, 4.4), (-32.7, 4.55), (-23.15, 4.5), (-22.2, 2.45), (-4.4, 2.45)]
put('cabin', one('carpet', s.prism(carpet, 'x', -4.95, 4.95, trim), *[box((a, 2.27, -22.5), (b, 2.45, -4.4), trim) for a, b in ((4.95, 7.65), (-7.65, -4.95))]))
pedal = lambda x, w, y0: [tube('tool', [(x, 5.2, -4.65), (x, 4.7, -5.2), (x, y0 + .15, -5.8)], .07, s.steel, sides=12), s.loft('tool', [[(x + a * w, y0 + b, -5.85 - b * .45 - c) for a, b in ((-1, -.3), (1, -.3), (1, .3), (-1, .3))] for c in (0, .1)], black)]
put('cabin', one('pedals', *pedal(4.5, .33, 3.6), *pedal(3.5, .33, 3.6), *pedal(2.4, .18, 3.4)))
put('cabin', one('bulkhead', box((-7.1, 2.25, -4.45), (7.1, 9.1, -4.2), trim)))

# the glove box on the car's right. Behind it the blower unit: one opening, two cabin filters that lie flat in it side by side
box_side = [(-6.45, 6.62), (-7.45, 6.62), (-7.3, 5.9), (-6.75, 4.85), (-6.3, 4.85)]
glove = s.recolor(s.cut(s.prism(box_side, 'x', -6.6, -1.7, trim), box((-6.4, 5.1, -7.05), (-1.9, 7.0, -6.45), trim)), trim)
put('cabin', one('glove_box', glove, box((-4.6, 6.15, -7.5), (-3.7, 6.4, -7.36), black)))
put('cabin', one('glove_box_stops', *[rod((x, 6.45, -6.62), (x + d * .3, 6.45, -6.62), .12, black, 18) for x, d in ((-6.6, -1), (-1.7, 1))]))
unit = s.cut(box((-6.5, 4.75, -6.0), (-1.75, 6.65, -4.5), black), box((-6.3, 5.35, -5.93), (-1.95, 5.95, -4.6), black))
unit = s.recolor(s.cut(unit, box((-4.05, 5.35, -6.2), (-1.95, 5.95, -5.8), black)), black)
put('cabin', one('blower_unit', unit, tube('tool', [(-5.4, 3.3, -5.2), (-5.4, 4.8, -5.2)], .75, black, sides=32)))


def drawer(x0, x1):
    """One filter in its frame."""
    rim = [box((x0, 5.4, z), (x1, 5.88, z + .08), black) for z in (-5.92, -4.75)] + [box((x, 5.4, -5.92), (x + .08, 5.88, -4.67), black) for x in (x0, x1 - .08)]
    return rim + [box((x0 + .08 + i * .1, 5.46, -5.84), (x0 + .13 + i * .1, 5.84, -4.75), paper) for i in range(int((x1 - x0 - .16) / .1))] + [box(((x0 + x1) / 2 - .3, 5.55, -5.97), ((x0 + x1) / 2 + .3, 5.72, -5.9), black)]


put('cabin', one('cabin_filter_first', *drawer(-4.0, -2.0)))
put('cabin', one('cabin_filter_second', *drawer(-6.15, -4.15)))
put('cabin', one('cabin_filter_lid', box((-4.15, 5.25, -6.12), (-1.85, 6.05, -6.02), trim), *[box((x, 5.32, -6.17), (x + .06, 5.98, -6.1), trim) for x in np.linspace(-3.9, -2.2, 5)], box((-4.1, 5.62, -6.17), (-1.9, 5.68, -6.1), trim), box((-1.87, 5.5, -6.2), (-1.65, 5.8, -6.0), trim)))

for name, group in groups.items():
    for o in group:
        o.data.name = o.name
    s.finish(f'{out}/{name}.glb', group)
if '--pictures' in sys.argv:
    for name, eye, look in (('front', (22, 13, 25), (0, 6, -10)), ('rear', (21, 13, -53), (0, 6.5, -17)), ('side', (60, 7.5, -13), (0, 7, -13)), ('nose', (0, 8, 43), (0, 7, 0))):
        m.picture(f'{out}/{name}.png', eye=eye, look=look, size=(900, 600))
