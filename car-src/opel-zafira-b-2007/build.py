"""Builds the 3D files of the 2007 Opel Zafira B 1.9 CDTI. Run from the repo's folder:

    python3 car-src/opel-zafira-b-2007/build.py OUT_FOLDER [--pictures]
    # or: blender --background --python car-src/opel-zafira-b-2007/build.py -- OUT_FOLDER [--pictures]

It writes base.glb (wheels and floor), body.glb, cabin.glb, cabin_trim.glb and jacking.glb (the car's jack, jack stands, chocks and ramps).
App units: 1 = 10 cm, x to the car's left, y up, z forward, 0 at the middle of the front axle on the ground.

The body is one smooth closed surface, `depth`, made from the car's outline seen from the side, from above and from the front.
Every panel, window and lamp is a piece of that surface, cut along lines drawn on it."""
import math
import os
import sys

sys.path[:0] = ['car-src/tools', 'car-src/ram-1500-2023']
import shapes as s  # noqa: E402  (the shape tools of the Ram; brings bpy)
import numpy as np  # noqa: E402
import surface as f  # noqa: E402
from surface import MAPS, bend, chair, closed, curve, fine, mirror, nose, piece, reach, rounded, side, soft, strip, tab, tail, top, within  # noqa: E402

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
m, out = s.m, argv[0]
os.makedirs(out, exist_ok=True)

# ---- published sizes: 4,467 x 1,801 x 1,645 mm, wheelbase 2,703 mm
BASE, REAR = 27.03, -35.77                                   # front overhang 89.0 cm, rear overhang 87.4 cm
TIRE, TIRE_W, RIM = 3.16, 2.05, 2.03                         # 205/55R16
TRACK = (14.88, 15.10)
AXLES = (0, -BASE)

paint = m.material('paint_silver', (.42, .44, .46), .45, .32)  # Star Silver metallic
black, dark, chrome, rubber = s.black, s.dark, s.chrome, s.rubber
glass, tint = s.glass, s.clear('glass_rear', (.02, .025, .03), .6)
trim = m.material('cabin_grey', (.16, .165, .175), 0, .85)
light = m.material('headliner', (.54, .54, .52), 0, .9)
cloth = m.material('seat_cloth', (.055, .06, .075), 0, .95)
alloy = m.material('alloy', (.62, .63, .65), .8, .28)
clear_lamp = m.material('lamp_clear', (.84, .83, .82), .15, .2)

# ---- the surface: taller, longer seven-seat MPV outline
TOP = [(9.6, 7.1), (8.2, 8.0), (7.2, 8.65), (6.0, 9.2), (4.0, 9.95), (2.0, 10.55), (0.0, 11.0), (-1.4, 11.25),
       (-3.2, 12.25), (-5.2, 13.3), (-7.4, 14.35), (-9.8, 15.25), (-12.0, 15.85), (-14.5, 16.25), (-17.5, 16.45),
       (-21.5, 16.45), (-25.5, 16.3), (-29.5, 16.0), (-32.5, 15.65), (-34.5, 15.25), (-36.5, 14.6)]
SIDE = [(1.5, 8.35), (2.3, 8.58), (3.2, 8.74), (4.8, 8.92), (6.2, 9.0), (7.4, 9.0), (8.5, 8.92), (9.6, 8.74),
        (10.8, 8.42), (12.0, 8.04), (13.2, 7.62), (14.4, 7.15), (15.5, 6.62), (16.5, 6.08)]
FRONT = [(1.5, 8.2), (2.5, 8.6), (3.5, 8.85), (4.5, 8.9), (5.6, 8.82), (6.6, 8.62), (7.4, 8.35), (8.0, 8.0), (8.6, 7.45), (9.6, 6.0)]
FRONT_BEND = [(0, 0), (1.5, .07), (3.0, .34), (4.2, .68), (5.2, 1.15), (6.2, 1.85), (7.1, 2.95), (7.9, 4.35), (8.6, 6.1), (9.3, 9.2)]
BACK = [(1.5, -34.9), (2.5, -35.42), (3.5, -35.7), (4.6, -35.77), (5.6, -35.68), (6.4, -35.45), (7.6, -35.32),
        (9.2, -35.15), (11.0, -34.82), (13.0, -34.25), (14.8, -33.55), (16.2, -32.95)]
BACK_BEND = [(0, 0), (2.0, .06), (4.0, .26), (5.5, .58), (6.5, .98), (7.3, 1.52), (8.0, 2.28), (8.6, 3.45), (9.2, 6.0)]


def depth(x, y, z):
    """How far a point is outside the body, roughly. Below 0 is inside."""
    x = np.abs(x)
    flare = sum(.13 * np.clip(1 - np.abs(np.hypot(y - TIRE, z - a) - 3.6) / 1.1, 0, 1) ** 2 for a in AXLES)
    wide = soft(y, SIDE) * soft(z, [(8.5, .985), (3, .99), (-3, 1), (-24, 1), (-31.5, .975), (-36.5, .955)], 1.5) + flare
    top_y = soft(z, TOP) - .52 * (x / 7) ** 2.4
    slope = np.hypot(1, (soft(z + .1, TOP) - soft(z - .1, TOP)) / .2)
    front = soft(y, FRONT, .3) - tab(x, FRONT_BEND)
    back = soft(y, BACK, .25) + tab(x, BACK_BEND)
    d = bend(x - wide, (y - top_y) / slope, 1.45)
    d = bend(d, (z - front) * .8, .7)
    return bend(d, (back - z) * .85, .5)


MID, NOSE, TAIL = 6.7, .5, -28.0
LAMP = (3.6, 6.0, 3.0)                                       # a point behind the left headlight
f.use(depth, MID, NOSE, TAIL, LAMP)

both, one, box, rod, tube = s.both, s.one, s.box, s.rod, s.tube
groups = {'body': [], 'base': [], 'cabin': [], 'cabin_trim': [], 'jacking': []}


def put(group, o, twin=False):
    groups[group].extend(both(o) if twin else [o])
    return o


# ---- shared panel lines
arch = lambda a, d0, d1, r=3.55: [(a + r * math.cos(math.radians(d)), TIRE + r * math.sin(math.radians(d))) for d in np.linspace(d0, d1, 40)]
SILL = 2.15
screen = top(curve((7.45, -1.65), (7.15, -3.9), (6.7, -6.7), (6.2, -9.2), (5.75, -11.4)))
screen_low = top(curve((0, -.85), (3.0, -1.0), (5.4, -1.25), (7.45, -1.65)))
screen_high = top(curve((5.75, -11.4), (3.0, -11.15), (0, -11.05)))
ditch = top(curve((5.75, -11.4), (5.85, -15.5), (5.85, -22.0), (5.75, -28.0), (5.6, -32.6)))
hood_side = top(curve((7.45, -1.65), (7.25, .3), (6.85, 2.5), (6.2, 4.65), (5.45, 6.0), (4.45, 7.05)))
hood_front = top(curve((4.45, 7.05), (2.9, 7.62), (0, 7.88)))
door_top = [(-5.65, 12.6), (-7.9, 13.75), (-10.5, 14.7), (-13.2, 15.22), (-16.0, 15.38), (-19.8, 15.36), (-23.4, 15.18)]
door_rear = [(-23.4, 15.18), (-23.85, 12.9), (-23.95, 10.6), (-23.85, 8.5), (-23.35, 6.7), (-22.65, 5.1), (-22.45, 3.85), (-22.4, 2.95)]
belt = lambda z: tab(z, [(-2, 10.1), (-5.6, 10.15), (-15.5, 10.35), (-24.0, 10.62), (-32.0, 10.85)])

# ---- hood, windshield, roof
hood_line = mirror(hood_front[::-1] + hood_side[::-1] + screen_low[::-1])
put('body', piece('hood', 'ring', hood_line, paint))
under = piece('hood_inner', 'ring', hood_line, dark, g=-.15, gap=.1, edge=0)
under.data.flip_normals()
put('body', under)
put('body', piece('windshield', 'ring', mirror(screen_low + screen + screen_high), glass, g=-.03, edge=.1))
put('body', piece('windshield_frame', 'ring', mirror(screen_low + screen + screen_high), black,
                  [mirror(top(curve((0, -1.8), (3, -1.95), (5.4, -2.2), (6.9, -2.65))) +
                          top(curve((6.9, -2.65), (6.35, -6.3), (5.85, -9.2), (5.45, -10.9))) +
                          top(curve((5.45, -10.9), (3, -10.65), (0, -10.55))))], g=-.07, edge=0))
roof_rear = top(curve((5.6, -32.6), (3, -33.05), (0, -33.2)))
put('body', piece('roof', 'ring', mirror(screen_high[::-1] + ditch + roof_rear), paint))
# signature Zafira B roof rails along the roof ditches
rail_pts = [tuple(p) for p in MAPS['ring'][1](MAPS['ring'][0](np.array(top(curve((5.55, -12.6), (5.65, -18.0), (5.62, -25.0), (5.5, -31.2))), float)), .28)]
put('body', one('roof_rail', tube('tool', rail_pts, .11, black, ry=.08, sides=10),
                *[rod(np.array(rail_pts[i]) - [0, .28, 0], np.array(rail_pts[i]) + [0, .02, 0], .12, black, 12) for i in (0, len(rail_pts) // 2, -1)]), True)

# ---- front fender
bumper_cut = side(curve((2.45, 5.95), (3.65, 6.42), (4.8, 6.82)))
lamp_back = side(curve((4.8, 6.82), (4.25, 7.55), (3.65, 8.5)))
lamp_top = side([(3.65, 8.5)]) + [p for p in hood_side if p[2] > 4.25]
hood_fender = [p for p in hood_side if p[2] <= 4.15]
fender = (side(arch(0, 52, 180) + [(-3.55, 2.2), (-4.1, 2.2), (-5.6, 2.2), (-5.6, 10.1)]) +
          side([(-5.6, 10.1), (-1.8, 10.12)]) + hood_fender + side([(3.65, 8.5)]) + lamp_back[::-1] + bumper_cut[::-1])
put('body', piece('front_fender', 'ring', fender, paint), True)

# ---- body side: A/B/C/D pillars, roof rail, sill, long 3rd-row rear quarter window
tail_side = side(curve((-32.6, 15.15), (-33.0, 13.4), (-33.15, 11.1), (-32.9, 8.4)))
quarter_window = side(rounded([(-24.45, 10.85), (-24.15, 14.78), (-27.8, 14.62), (-30.8, 14.2), (-31.65, 12.95), (-31.55, 11.0)], .85))
front_window = side(rounded([(-2.95, 10.35), (-5.35, 10.35), (-5.35, 12.25)], .35))
body_side = (screen + ditch + tail_side + side([(-32.9, 8.4), (-32.85, 8.3), (-32.5, 5.92)]) +
             side(curve((-32.5, 5.92), (-31.2, 5.84), (-29.55, 5.65))) + side(arch(-BASE, 135, 0)) +
             side([(-23.48, SILL), (-5.75, SILL), (-5.75, 2.9), (-22.4, 2.9)]) +
             side(curve(*door_rear[::-1])) + side(curve(*door_top[::-1])) + side([(-5.65, 12.6), (-5.65, 10.15), (-1.8, 10.15)]))
put('body', piece('body_side', 'ring', body_side, paint, [quarter_window, front_window]), True)
for name, line, mat in (('quarter_window', quarter_window, tint), ('front_quarter_window', front_window, glass)):
    put('body', piece(name, 'ring', line, mat, g=-.03, gap=.02, edge=.08), True)

JACK = {'front': -6.4, 'rear': -21.8}                        # reinforced sill notches behind front wheel and ahead of rear wheel
for k, z in JACK.items():
    put('body', piece(f'jack_mark_{k}', 'ring', side([(z + .22 * math.cos(q), 2.24 + .3 * math.sin(q)) for q in np.linspace(0, math.pi, 13)]), dark, g=.012, gap=0, edge=0), True)

# ---- four doors, frames, windows, handles, side rubbing strips
split = -15.6
front_top, rear_top = [p for p in curve(*door_top) if p[0] >= split], [p for p in curve(*door_top) if p[0] <= split]
low_front = [(-5.65, 2.95), (split, 2.95), (split, belt(split) - .12), (-5.65, belt(-5.65) - .12)]
rear_edge = curve(*door_rear)
low_rear = [p for p in rear_edge if p[1] <= belt(-23.9) - .12]
put('body', piece('door_front', 'ring', side(closed(low_front)), paint), True)
put('body', piece('door_rear', 'ring', side([(split, belt(split) - .12)] + low_rear + [(split, 2.95), (split, belt(split) - .12)]), paint), True)
windows = {'front': rounded([(-6.0, 10.35), (-6.0, 12.45), (-8.1, 13.5), (-10.6, 14.38), (-13.3, 14.88), (-15.15, 15.02), (-15.15, 10.52)], .25),
           'rear': rounded([(-16.05, 10.55), (-16.05, 15.05), (-19.8, 15.02), (-23.1, 14.8), (-23.5, 12.9), (-23.62, 10.8)], .25)}
frames = {'front': front_top + [(split, belt(split) - .12), (-5.65, belt(-5.65) - .12), (-5.65, 12.6)],
          'rear': rear_top + [p for p in rear_edge if p[1] >= belt(-23.9) - .12] + [(split, belt(split) - .12), (split, 15.35)]}
for k, mat in (('front', glass), ('rear', tint)):
    put('body', piece(f'door_{k}_frame', 'ring', side(frames[k]), black, [side(windows[k])], g=-.015), True)
    put('body', piece(f'door_{k}_window', 'ring', side(windows[k]), mat, g=-.05, gap=0, edge=.08), True)
for k, z in (('front', -13.9), ('rear', -22.1)):
    y = 8.95 + (.1 if k == 'rear' else 0)
    cup = piece('tool', 'ring', side(closed(s.circle(z + .55, y - .05, .42, 24))), dark, g=.012, gap=0, edge=0)
    grip = [tuple(MAPS['ring'][1](MAPS['ring'][0](np.array(side([(z + a, y + .1), (z + a, y + .1)])[:1], float)), h)[0]) for a, h in ((1.25, .02), (1.05, .24), (.3, .32), (-.35, .24), (-.55, .02))]
    put('body', one(f'door_{k}_handle', tube('tool', grip, .1, paint, ry=.17, sides=14), cup), True)
for k, a, b in (('front', -6.0, -15.35), ('rear', -15.85, -22.2)):
    put('body', piece(f'door_{k}_strip', 'ring', side(rounded([(a, 5.95), (b, 6.08), (b, 6.52), (a, 6.4)], .12)), paint, g=.09, gap=0, edge=.12), True)
put('body', piece('side_repeater', 'ring', side(closed(s.circle(-4.75, 8.9, .26, 24))), clear_lamp, g=.06, gap=0, edge=.08), True)
flap = side(closed(s.circle(-28.6, 8.75, .82, 48)))
right = piece('fuel_flap', 'ring', flap, paint, g=.02, gap=0, edge=.03)
ring = strip(closed(flap), 'ring', .025, dark, .01)
for o in (right, ring):                                      # on the car's right
    for v in o.data.vertices:
        v.co.x = -v.co.x
    o.data.flip_normals()
put('body', one('fuel_flap', right, ring))

# ---- front: Zafira B trapezoidal grille with wide chrome Opel crossbar, swept headlights, bumper
lamp_in = nose(curve((4.2, 6.72), (4.15, 7.28), (4.32, 7.72))) + hood_front[:1]
lamp_bottom = nose(curve((4.2, 6.72), (5.25, 6.65), (6.2, 6.68))) + bumper_cut[-1:]
lamp_line = lamp_bottom + lamp_back + lamp_top + lamp_in[::-1]
grille_line = [(0, 6.22), (2.4, 6.26), (3.65, 6.42), (3.98, 6.85), (4.05, 7.38), (3.92, 7.72), (3.1, 7.82), (0, 7.88)]
grille = lambda d=0: mirror(nose([(x * (1 - d / 4), 7.05 + (y - 7.05) * (1 - d / .8)) for x, y in fine(grille_line)]))
bumper_top = hood_front[::-1]
arch_front = side(arch(0, 52, 5))
VALANCE = 2.95
low_edge = lambda y: side([(3.5, y), (5.4, y)]) + nose([(6.8, y), (4, y), (0, y)])
upper_arch = [p for p in arch_front if p[1] > VALANCE]
intake = rounded([(-3.7, 3.15), (3.7, 3.15), (3.45, 4.4), (-3.45, 4.4)], .28)
fog = rounded([(4.45, 3.35), (6.8, 3.5), (6.95, 4.75), (4.35, 4.65)], .22)
half = bumper_top + lamp_in[::-1] + lamp_bottom + bumper_cut[::-1][1:] + upper_arch + low_edge(VALANCE)
fogs = nose(fog)
put('body', piece('front_bumper', 'nose', mirror(half), paint, [grille(-.06), nose(intake), fogs, [(-x, y, z) for x, y, z in fogs]]))
put('body', piece('front_bumper_lower', 'nose', mirror(low_edge(VALANCE)[::-1] + [p for p in arch_front if p[1] <= VALANCE] + side([(3.5, 1.95), (5.4, 1.9)]) + nose([(6.8, 1.85), (4, 1.82), (0, 1.82)])), black))

slats_upper = [strip(nose([(-3.75, y), (3.75, y)]), 'nose', .06, black, -.14, .03) for y in (6.52, 6.82, 7.12, 7.42)]
put('body', one('grille_mesh', piece('tool', 'nose', grille(), dark, g=-.3, gap=0, edge=0), *slats_upper))
# Zafira B wide horizontal chrome bar across the top of the grille
chrome_bar = nose(rounded([(-3.88, 7.32), (3.88, 7.32), (3.82, 7.72), (-3.82, 7.72)], .08))
put('body', one('grille_surround', piece('tool', 'nose', chrome_bar, chrome, g=.08, gap=0, edge=.14), strip(closed(grille(.02)), 'nose', .07, black, .01)))
# plain round emblem without lettering
put('body', one('badge_front',
                piece('tool', 'nose', nose(closed([(.52 * math.cos(a), 7.5 + .52 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 36, endpoint=False)])), dark, g=.12, gap=0, edge=.15),
                strip(nose(closed([(.52 * math.cos(a), 7.5 + .52 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 36, endpoint=False)])), 'nose', .055, chrome, .14)))
slats = [strip(nose([(-3.35, y), (3.35, y)]), 'nose', .065, black, -.1, .04) for y in (3.45, 3.76, 4.08)]
put('body', one('lower_grille', piece('tool', 'nose', nose(intake), dark, g=-.3, gap=0, edge=0), *slats))
put('body', one('fog_bezel', piece('tool', 'nose', fogs, black, g=-.12, gap=0, edge=.1), *[strip(nose([(4.6, y), (5.7, y + .04)]), 'nose', .045, dark, -.08) for y in (3.72, 4.02, 4.32)]), True)
spot = np.array(nose([(6.25, 4.08), (6.25, 4.08)])[0])
aim = np.array([.25, 0, 1]) / np.hypot(.25, 1)
put('body', one('fog_lamp', rod(spot - aim * .35, spot, .36, chrome, 28), rod(spot - aim * .02, spot + aim * .03, .31, s.lamp, 28)), True)

# headlights: dark-bezel pre-facelift Zafira B units with twin round reflectors
put('body', piece('headlight_lens', 'lamp', lamp_line, s.lens, step=.3, g=0, edge=.05), True)
bowl = [piece('tool', 'lamp', lamp_line, dark, g=-.42, edge=0, gap=0, step=.3)]
for x, y, r in ((5.0, 7.25, .44), (6.05, 7.42, .52)):
    p = np.array(nose([(x, y), (x, y)])[0])
    d = np.array([.18, .02, 1.]) / np.linalg.norm([.18, .02, 1.])
    bowl += [tube('tool', [p - d * .75, p - d * .22], [r * .6, r], chrome, sides=28), rod(p - d * .23, p - d * .2, r * .84, s.steel, 28), rod(p - d * .21, p - d * .1, r * .3, s.lamp, 16)]
bowl += [s.prism(s.round_off([(4.85, 6.85), (6.25, 6.85), (6.25, 7.82), (4.85, 7.82)], .25), 'z', 4.7, 5.2, black), strip(lamp_top, 'lamp', .06, black, -.12)]
put('body', one('headlight', *bowl), True)
turn = side(curve((4.9, 7.05), (4.55, 7.6), (4.05, 8.35))) + side(curve((4.05, 8.35), (4.7, 8.15), (5.3, 7.95))) + side([(5.3, 7.95), (5.25, 7.1), (4.9, 7.05)])
put('body', piece('turn_signal_front', 'lamp', turn, s.amber, step=.3, g=-.2, gap=.08, edge=.1), True)

# ---- rear: upright tailgate, wide chrome trim strip, vertical rectangular-trapezoidal taillights
gate_side = tail(curve((5.9, 15.05), (6.3, 13.6), (6.7, 11.7), (7.0, 9.9), (7.1, 8.4)))
gate_top = tail(curve((0, 15.35), (3.5, 15.28), (5.9, 15.05)))
gate = gate_top + gate_side + tail([(7.1, 8.4), (7.1, 5.85), (0, 5.75)])
rear_window = tail(curve((0, 14.88), (3.5, 14.82), (5.42, 14.55))) + tail(curve((5.42, 14.55), (5.9, 13.0), (6.25, 11.0))) + tail(curve((6.25, 11.0), (3.5, 10.7), (0, 10.6)))
gate_belt = tail(curve((6.9, 10.55), (3.5, 10.35), (0, 10.3)))
upper = gate_top + [p for p in gate_side if p[1] > 10.55] + gate_belt
put('body', piece('tailgate', 'tail', mirror(gate_belt[::-1] + [p for p in gate_side if p[1] < 10.55] + tail([(7.1, 8.4), (7.1, 5.85), (0, 5.75)])), paint))
put('body', piece('tailgate_frame', 'tail', mirror(upper), black, [mirror(rear_window)], g=-.02))
put('body', piece('rear_window', 'tail', mirror(rear_window), tint, g=-.04, gap=0, edge=.08))
lamp_rear = gate_side + tail([(7.1, 8.4), (7.65, 8.35)]) + side([(-33.15, 8.35), (-32.92, 8.4)]) + tail_side[::-1]
put('body', piece('taillight_lens', 'tail', lamp_rear, s.red, g=.06, edge=.2), True)


def across(y, k):
    e = [(lambda q: [np.interp(y, q[::-1, 1], q[::-1, 0]), y])(MAPS['tail'][0](np.array(line))) for line in (gate_side, tail_side)]
    return tuple(MAPS['tail'][1](np.array([np.add(np.multiply(e[0], 1 - k), np.multiply(e[1], k))]), 0)[0])


clear_part = [across(y, .08) for y in np.linspace(10.0, 11.4, 10)] + [across(y, .88) for y in np.linspace(11.3, 10.1, 10)]
clear_part += clear_part[:1]
put('body', piece('taillight_clear', 'tail', clear_part, clear_lamp, g=.09, gap=0, edge=.1), True)
spoiler = [[(x, y + b, z + a) for a, b in ((.75, .12), (-.1, .1), (-.72, -.02), (-.78, -.16), (-.2, -.24), (.6, -.2))] for x, y, z in
           [(x, float(reach([(x, 5, -32.9 + abs(x) ** 2 * .011)], [(0, 1, 0)])[0][1]), -33.1 + abs(x) ** 2 * .011) for x in np.linspace(-5.6, 5.6, 41)]]
put('body', s.loft('spoiler', spoiler, paint))
put('body', s.loft('high_brake_light', [[(x, y - .02, z - .72), (x, y - .15, z - .72), (x, y - .15, z - .82), (x, y - .02, z - .82)] for x, y, z in
                                        [(x, spoiler[int(round((x + 5.6) / .28))][1][1] - .1, spoiler[int(round((x + 5.6) / .28))][1][2] + .1) for x in np.linspace(-1.12, 1.12, 9)]], s.red))
recess = tail(rounded([(-3.1, 7.25), (3.1, 7.25), (3.2, 8.85), (-3.2, 8.85)], .25))
put('body', one('plate_recess', piece('tool', 'tail', recess, dark, g=.012, gap=0, edge=0), strip(closed(recess), 'tail', .03, dark, .01)))
# Zafira B wide horizontal chrome strip under the rear window
bar = tail(rounded([(-6.45, 9.75), (6.45, 9.75), (6.52, 10.18), (-6.52, 10.18)], .08))
put('body', piece('tailgate_handle', 'tail', bar, chrome, g=.14, gap=0, edge=.16))
put('body', one('badge_rear',
                piece('tool', 'tail', tail(closed([(.42 * math.cos(a), 9.28 + .42 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 32, endpoint=False)])), dark, g=.1, gap=0, edge=.14),
                strip(tail(closed([(.42 * math.cos(a), 9.28 + .42 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 32, endpoint=False)])), 'tail', .045, chrome, .12)))
pivot = np.array(tail([(0, 10.95), (0, 10.95)])[0])
blade = [tuple(p) for p in MAPS['tail'][1](MAPS['tail'][0](np.array(tail([(-.6, 11.15), (3.5, 11.4)]))), .1)]
put('body', one('rear_wiper', rod(pivot + [0, 0, .1], pivot - [0, 0, .22], .2, black), tube('tool', [pivot - [0, 0, .18], np.array(blade[len(blade) // 2]) - [0, 0, .1]], .08, black, bend=False), tube('tool', blade, .05, rubber, ry=.09, bend=False)))
LINE = 3.45
bumper_rear_top = tail([(0, 5.7), (7.15, 5.8)]) + side([(-33.5, 5.85), (-32.5, 5.9)]) + side(curve((-32.5, 5.9), (-31.2, 5.82), (-29.55, 5.63)))
arch_rear = side(arch(-BASE, 135, 184))
rear_low = lambda y: side([(-30.58, y), (-32.8, y)]) + tail([(7.55, y), (4, y), (0, y)])
put('body', piece('rear_bumper', 'tail', mirror(bumper_rear_top + [p for p in arch_rear if p[1] > LINE] + rear_low(LINE)), paint))
put('body', piece('rear_bumper_lower', 'tail', mirror(rear_low(LINE)[::-1] + [p for p in arch_rear if p[1] <= LINE] + side([(-30.58, 2.45), (-32.8, 2.45)]) + tail([(7.55, 2.45), (4, 2.5), (0, 2.55)])), black))
ends = [MAPS['tail'][0](np.array(q))[0, 0] for q in (tail([(7.25, 6.25), (7.25, 6.25)]), side([(-33.1, 6.25), (-33.1, 6.25)]))]
reflector = [tuple(p) for p in MAPS['tail'][1](np.array(fine(rounded([(ends[0], 6.0), (ends[1], 6.0), (ends[1], 6.52), (ends[0], 6.52)], .08))), 0)]
put('body', piece('rear_reflector', 'tail', reflector, s.red, g=.05, gap=0, edge=.1), True)
corner = (tail([(7.1, 8.4), (7.1, 5.85)]) +
          bumper_rear_top[len(tail([(0, 5.7), (7.15, 5.8)])):len(tail([(0, 5.7), (7.15, 5.8)])) + len(side([(-33.5, 5.85), (-32.5, 5.9)]))] +
          side([(-32.3, 5.95), (-32.7, 8.35)]) + tail([(7.65, 8.35), (7.1, 8.4)]))
put('body', piece('rear_corner_panel', 'tail', corner, paint, g=-.012), True)

# ---- wheel liners and inner panels
for a in AXLES:
    k = 'front' if a == 0 else 'rear'
    A = np.radians(np.linspace(-14, 194, 40))
    shell = [[(x, TIRE + r * math.sin(t), a + r * math.cos(t)) for x, r in ((5.2, 2.2), (5.2, 3.48), (8.45, 3.52), (8.45, 3.6), (5.1, 3.56), (5.1, 2.2))] for t in A]
    wall = m.add('tool', [m.at(5.15, TIRE, a)] + [m.at(5.15, TIRE + 3.5 * math.sin(t), a + 3.5 * math.cos(t)) for t in A], [(0, i + 1, i + 2) for i in range(len(A) - 1)], dark)
    put('body', one(f'wheel_liner_{k}', s.loft('tool', shell, dark), wall), True)
front_shell = [p for p in hood_side[::-1] if p[2] < 3.5] + side([(-5.4, 9.95), (-5.4, 2.3), (-3.5, 2.3)]) + side(arch(0, 180, 20)) + side([(3.45, 6.3), (3.5, 7.6)])
put('body', piece('inner_front', 'ring', front_shell, dark, g=-.55, gap=0, edge=0), True)
holes = [quarter_window, front_window, side(windows['front']), side(windows['rear'])]
inner = (screen + ditch + tail_side + side([(-32.9, 8.4), (-32.1, 6.2), (-29.55, 5.8)]) +
         side(arch(-BASE, 135, 0)) + side([(-23.48, 2.3), (-5.2, 2.3), (-5.2, 10.05), (-1.8, 10.1)]))
put('cabin_trim', piece('side_trim', 'ring', inner, trim, holes, g=-.32, gap=-.02, edge=0), True)
put('cabin_trim', piece('headliner', 'ring', mirror(screen_high[::-1] + ditch + roof_rear), light, g=-.3, gap=-.02, edge=0))
put('cabin_trim', piece('tailgate_trim', 'tail', mirror(gate), trim, [mirror(rear_window)], g=-.3, gap=-.02, edge=0))

# ---- mirrors, front wipers, aerial
M = np.array([9.25, 10.9, -5.8])
rings = []
for t in np.linspace(-1, 1, 15):
    k = max(.12, (1 - abs(t) ** 3) ** .5)
    c = M + [t * .78, .04 * t, -.12 * t]
    rings.append([(c[0], c[1] + .5 * k * math.copysign(abs(math.sin(a)) ** .7, math.sin(a)), c[2] + .06 + (.6 if math.cos(a) > 0 else .28) * k * math.copysign(abs(math.cos(a)) ** .8, math.cos(a))) for a in np.linspace(0, 2 * math.pi, 28, endpoint=False)])
put('body', s.loft('mirror_housing', rings, paint), True)
put('body', one('mirror_foot', s.loft('tool', [[(x, y + b, z + a) for a, b in ((.3, -.14), (.3, .14), (-.25, .14), (-.25, -.14))] for x, y, z in ((8.1, 10.35, -5.9), (8.6, 10.5, -5.85), (8.9, 10.65, -5.78))], black)), True)
put('body', s.loft('mirror_glass', [[(M[0] + .62 * u, M[1] + .38 * v, z - .1 * u) for u, v in s.round_off([(-1, -1), (1, -1), (1, 1), (-1, 1)], .5)] for z in (-6.05, -6.11)], chrome), True)


def lie(pts, g):
    return [tuple(p) for p in MAPS['ring'][1](MAPS['ring'][0](np.array(top(pts), float)), g)]


for k, foot, line in (('left', (5.4, -1.5), [(5.2, -2.4), (-.5, -2.05)]), ('right', (-5.4, -1.5), [(-1.1, -2.25), (-5.5, -2.5)])):
    a, b = np.array(lie([foot, foot], .08)[0]), lie(line, .1)
    put('body', one(f'wiper_{k}', rod(a - [0, .1, 0], a + [0, .12, 0], .2, black), tube('tool', [a + [0, .1, 0], np.array(b[len(b) // 2]) + [0, .1, 0]], .085, black, bend=False), tube('tool', b, .05, rubber, ry=.09, bend=False)))
root = np.array(top([(0, -30.5), (0, -30.5)])[0])             # Zafira B roof aerial sits at the rear of the roof
put('body', one('aerial', tube('tool', [root - [0, .05, -.2], root + [0, .18, -.15]], [.24, .15], black, bend=False), tube('tool', [root + [0, .1, -.05], root + [0, 2.3, -2.7]], .035, black, bend=False)))

# ---- wheels: 205/55R16, 5x110 wheel bolts, brake discs 308 mm front / 264 mm rear
DISC = {'front': 1.54, 'rear': 1.32}
for a, t, k in ((0, TRACK[0], 'front'), (-BASE, TRACK[1], 'rear')):
    x = t / 2
    w = TIRE_W / 2
    tire = [(RIM, -w * .86), (RIM * 1.04, -w), (2.62, -w * 1.06), (3.0, -w * .93), (3.12, -w * .78), (TIRE, -w * .45), (TIRE, w * .45), (3.12, w * .78), (3.0, w * .93), (2.62, w * 1.06), (RIM * 1.04, w), (RIM, w * .86)]
    grooves = [s.lathe([(TIRE - .02, x + g - .05), (TIRE + .004, x + g - .05), (TIRE + .004, x + g + .05), (TIRE - .02, x + g + .05)], TIRE, a, dark) for g in (-.5, -.17, .17, .5)]
    put('base', one(f'tire_{k}', s.lathe([(r, x + u) for r, u in tire], TIRE, a, rubber, 72), *grooves), True)
    rim = [s.lathe([(r, x + u) for r, u in ((RIM * .9, -w * .85), (RIM * 1.05, -w * .9), (RIM * 1.05, -w * .8), (RIM * .93, -w * .7), (RIM * .9, w * .55), (RIM * 1.0, w * .74), (RIM * 1.06, w * .8), (RIM * 1.06, w * .92), (RIM * .98, w * .92), (RIM * .87, w * .6), (RIM * .84, 0))], TIRE, a, alloy, 72),
           s.lathe([(.02, x + .28), (.82, x + .28), (.82, x + .5), (.62, x + .62), (.02, x + .62)], TIRE, a, alloy, 48)]
    for i in range(5):                                       # five twin-spoke Opel alloy style
        for off in (-10, 10):
            d = math.radians(72 * i + off + 18)
            spoke = []
            for r, u, h, b in ((.62, .56, .14, .2), (1.15, .64, .13, .18), (1.62, .68, .14, .16), (RIM * .93, .66, .18, .15)):
                c = np.array([0, math.sin(d), math.cos(d)])
                e = np.array([0, math.cos(d), -math.sin(d)])
                q = np.array([x + u, TIRE, a]) + c * r
                spoke.append([tuple(q + e * h * i1 + np.array([1, 0, 0]) * b * (i2 - 1)) for i1, i2 in ((-1, 0), (-.7, 1), (.7, 1), (1, 0))])
            rim.append(s.loft('tool', spoke, alloy))
    put('base', one(f'rim_{k}', *rim), True)
    put('base', one(f'wheel_bolts_{k}', *[tube('tool', [(x + .55, TIRE + .55 * math.sin(q), a + .55 * math.cos(q)), (x + .74, TIRE + .55 * math.sin(q), a + .55 * math.cos(q))], .095, s.zinc, sides=6) for q in np.radians(np.arange(5) * 72 + 90)]), True)
    put('base', one(f'wheel_cap_{k}', tube('tool', [(x + .6, TIRE, a), (x + .72, TIRE, a), (x + .76, TIRE, a)], [.28, .28, .22], alloy, sides=28, bend=False)), True)
    put('base', one(f'brake_disc_{k}', s.lathe([(.5, x + .1), (DISC[k], x + .1), (DISC[k], x - .14), (.5, x - .14)], TIRE, a, s.steel, 56), rod((x - 1.2, TIRE, a), (x + .3, TIRE, a), .66, s.steel, 32)), True)

# ---- jack, stands, chocks and ramps
for k, z, far in (('front', JACK['front'], -BASE), ('rear', JACK['rear'], 0)):
    J, mid = 7.9, 1.05
    arms = [s.beam([(J + d, y, z + e * .12), (J + d, mid, z + e * 1.25)], .2, .05, s.steel, 'x') for d in (-.16, .16) for y in (.14, 1.93) for e in (-1, 1)]
    put('jacking', one(f'jack_{k}', box((J - .4, 0, z - .55), (J + .4, .1, z + .55), s.steel), box((J - .25, 1.93, z - .3), (J + .25, 2.03, z + .3), s.steel), *arms, rod((J, mid, z - 1.4), (J, mid, z + 1.4), .06, s.zinc, 14), *[rod((J - .25, mid, z + e * 1.25), (J + .25, mid, z + e * 1.25), .1, s.steel, 16) for e in (-1, 1)]), True)
    wedge = lambda e: s.prism([(far + e * 1.2, 0), (far + e * 3.4, 0), (far + e * 3.4, .35), (far + e * 3.15, 1.3), (far + e * 2.75, .95), (far + e * 2.1, .5)], 'x', -8.4, -6.8, s.amber)
    put('jacking', one(f'chock_{k}', wedge(1), wedge(-1)), True)

# front jack stands under the reinforced subframe mounts for brake service
SX, SZ = 4.6, -4.8
put('jacking', one('jack_stand_front',
                   box((SX - .7, 0, SZ - .7), (SX + .7, .12, SZ + .7), s.red),
                   *[s.beam([(SX + dx * .6, .1, SZ + dz * .6), (SX + dx * .22, 1.85, SZ + dz * .22)], .12, .12, s.red, 'y') for dx in (-1, 1) for dz in (-1, 1)],
                   rod((SX, 1.5, SZ), (SX, 2.25, SZ), .14, s.steel, 16),
                   box((SX - .35, 2.22, SZ - .25), (SX + .35, 2.38, SZ + .25), black)), True)

low = lambda z: -1.7 * (1 + z / BASE)
put('jacking', one('ramp', s.prism([(-5.4, low(-5.4)), (-5.2, low(-5.2) + .12), (-1.1, 0), (1.4, 0), (1.55, .5), (1.8, .5), (1.95, low(1.95))], 'x', 6.3, 8.7, s.red), *[box((6.3, -.02, -.9 + i * .5), (8.7, .02, -.8 + i * .5), black) for i in range(5)]), True)

floor = [(-4.6, 2.05), (-23.0, 2.05), (-23.8, 4.45), (-34.8, 4.5), (-34.8, 4.8), (-23.6, 4.75), (-22.8, 2.4), (-4.6, 2.4)]
parts = [s.prism(floor, 'x', -5.1, 5.1, dark)] + [box((a, 2.05, -23.2), (b, 2.4, -4.6), dark) for a, b in ((5.1, 8.4), (-8.4, -5.1))]
put('base', one('floor', *parts))

# ---- cabin: Flex7 3-row seats (front pair, 2nd-row 3-seat bench, compact 3rd-row seats), dash, glovebox & passenger-side pollen filter
put('cabin', chair('seat_front', 3.65, -12.0, 5.8, 2.4, cloth, trim), True)
put('cabin', chair('seat_row2_outer', 4.55, -20.5, 6.0, 2.0, cloth, trim, .92), True)
put('cabin', chair('seat_row2_middle', 0, -20.5, 6.0, 1.9, cloth, trim, .92))
put('cabin', chair('seat_row3', 2.8, -28.4, 6.3, 1.85, cloth, trim, .78), True)
dash = [(-4.4, 10.0), (-6.2, 10.15), (-7.6, 9.85), (-8.3, 9.2), (-8.2, 8.2), (-7.4, 7.2), (-6.6, 6.0), (-5.2, 5.2), (-4.4, 5.2)]
put('cabin', one('dashboard', s.prism(s.round_off(dash, .5), 'x', -7.8, 7.8, trim),
                 s.prism(s.round_off([(-6.3, 10.0), (-7.3, 10.7), (-8.4, 10.45), (-8.4, 9.3), (-6.6, 9.1)], .3), 'x', 2.2, 5.1, trim),
                 box((-1.35, 5.9, -8.45), (1.35, 9.3, -7.0), black)))
hub, tilt = np.array([3.65, 9.15, -9.55]), math.radians(28)
way = np.array([0, math.sin(tilt), -math.cos(tilt)])
upw = np.array([0, math.cos(tilt), math.sin(tilt)])
circle = [tuple(hub + 1.82 * (np.array([1, 0, 0]) * math.cos(a) + upw * math.sin(a))) for a in np.linspace(0, 2 * math.pi, 49)]
arms = [tube('tool', [hub - way * .1, hub + 1.78 * (np.array([1, 0, 0]) * math.cos(a) + upw * math.sin(a))], .2, black, ry=.09, bend=False) for a in np.radians([15, 165, 270])]
put('cabin', one('steering_wheel', tube('tool', circle, .15, black, bend=False, sides=12), rod(hub - way * .25, hub + way * .18, .72, black, 32), rod(hub - way * 1.9, hub, .3, black, 16), *arms))
# Zafira B high-mounted center console gear lever
put('cabin', one('center_console', box((-1.15, 2.4, -15.6), (1.15, 5.2, -7.8), trim),
                 box((-1.0, 5.1, -9.4), (1.0, 6.2, -7.5), trim),
                 rod((0, 6.1, -8.5), (0, 7.35, -8.85), .1, black), rod((0, 7.25, -8.82), (0, 7.82, -8.98), .28, black)))
carpet = [(-4.6, 2.42), (-22.8, 2.42), (-23.6, 4.78), (-34.1, 4.85), (-34.1, 5.0), (-23.45, 4.95), (-22.6, 2.6), (-4.6, 2.6)]
put('cabin', s.prism(carpet, 'x', -5.05, 5.05, trim))
groups['cabin'][-1].name = 'carpet'
wide_carpet = one('carpet_side', box((5.05, 2.42, -22.9), (8.2, 2.6, -4.6), trim))
put('cabin', wide_carpet, True)

# passenger-side (-x) glovebox and cabin pollen filter behind it (LHD Zafira B layout)
housing = s.cut(box((-3.2, 3.0, -6.9), (-.8, 5.5, -4.8), black), box((-3.0, 3.35, -7.1), (-1.1, 5.25, -5.4), black))
put('cabin', one('heater_housing', s.recolor(housing, black)))
put('cabin', one('cabin_filter', box((-2.9, 3.45, -6.8), (-1.2, 5.15, -5.5), light),
                 *[box((-2.85 + i * .18, 3.43, -6.82), (-2.79 + i * .18, 5.17, -5.48), s.lamp) for i in range(9)]))
put('cabin', one('cabin_filter_cover', box((-3.05, 3.3, -7.06), (-1.05, 5.3, -6.92), trim),
                 *[box((-2.9, y, -7.12), (-1.2, y + .06, -7.04), trim) for y in (3.7, 4.3, 4.9)]))
put('cabin', one('cabin_filter_clips', *[box((x - .12, y - .1, -7.18), (x + .12, y + .1, -7.05), black) for x in (-2.95, -1.15) for y in (3.65, 4.95)]))
put('cabin', one('glovebox', box((-6.8, 4.3, -8.3), (-2.1, 7.0, -7.25), trim),
                 box((-6.9, 4.2, -8.42), (-2.0, 7.1, -8.25), trim),
                 box((-5.1, 6.45, -8.52), (-3.8, 6.75, -8.38), black)))
put('cabin', one('glovebox_screws', *[s.bolt((x, y, -8.44), (0, 0, -1), .06, .18) for x, y in ((-6.5, 6.95), (-2.4, 6.95), (-6.5, 4.35), (-2.4, 4.35))]))
put('cabin', one('footwell_trim', s.prism([(-7.0, 3.85), (-8.2, 3.9), (-8.2, 4.0), (-7.0, 3.95)], 'x', -6.8, -3.35, trim),
                 *[rod((x, 3.8, -7.6), (x, 4.02, -7.6), .1, black, 16) for x in (-6.0, -4.1)]))
pedal = lambda x, w, y0: [tube('tool', [(x, 5.1, -4.95), (x, 4.7, -5.5), (x, y0 + .15, -6.1)], .07, s.steel, sides=12),
                          s.loft('tool', [[(x + a * w, y0 + b, -6.15 - b * .45 - c) for a, b in ((-1, -.3), (1, -.3), (1, .3), (-1, .3))] for c in (0, .1)], black)]
put('cabin', one('pedals', *pedal(3.2, .32, 3.7), *pedal(4.2, .32, 3.7), *pedal(2.0, .18, 3.4)))
put('cabin', one('bulkhead', box((-7.5, 2.4, -4.75), (7.5, 10.0, -4.5), trim)))

for name, group in groups.items():
    for o in group:
        o.data.name = o.name
    s.finish(f'{out}/{name}.glb', group)
if '--pictures' in argv:
    size = (900, 600)
    for name, eye, look in (('front', (24, 16, 27), (0, 6.8, -12)), ('rear', (22, 15, -56), (0, 7.2, -18)), ('side', (62, 8.2, -14), (0, 7.8, -14)), ('nose', (0, 8.2, 46), (0, 7.5, 0))):
        m.picture(f'{out}/{name}.png', eye=eye, look=look, size=size)
