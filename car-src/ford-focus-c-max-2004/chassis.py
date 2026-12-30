"""Builds what is under the 2004 Ford Focus C-Max: suspension, steering, brakes, exhaust, fuel tank and the engine undershield. Needs: pip install bpy. Run from the repo's folder:

    python3 car-src/ford-focus-c-max-2004/chassis.py OUT_FOLDER [--pictures]

It writes chassis.glb. App units: 1 = 10 cm, x to the car's left, y up, z forward, 0 at the middle of the front axle on the ground.
What is there follows the workshop manual. Sizes and places are by eye, see README.md. The left side is modeled, the right one is mirrored."""
import math
import os
import sys

sys.path[:0] = ['car-src/tools', 'car-src/ram-1500-2023']
import shapes as s  # noqa: E402  (the shape tools of the Ram; brings bpy)

m, out = s.m, sys.argv[1]
os.makedirs(out, exist_ok=True)
V, box, rod, tube, beam, lathe, one, both = s.V, s.box, s.rod, s.tube, s.beam, s.lathe, s.one, s.both
plastic = m.material('engine_plastic', (.03, .03, .033), 0, .55)
cast, zinc, steel, rubber, black, frame = s.cast, s.zinc, s.steel, s.rubber, s.black, s.frame_black
spring = m.material('spring_blue', (.05, .07, .12), .3, .5)
lining = m.material('brake_lining', (.12, .1, .09), 0, .9)
AXLE, Y, REAR = 0, 3.16, -26.4                               # the wheels' middles
group = []


def put(name, *pieces, twin=False):
    o = one(name, *pieces)
    group.extend(both(o) if twin else [o])


def plate(outline, lo, hi, mat, axis='y', r=.15):
    return s.prism(s.round_off(outline, r, 5), axis, lo, hi, mat)


# ---- the undershield and its seven fasteners: three in front, one at each side, two behind
shape = [(-3.4, -.55), (3.4, -.55), (4.9, 1.2), (4.9, 4.6), (4.2, 6.1), (-4.2, 6.1), (-4.9, 4.6), (-4.9, 1.2)]
put('undershield', plate(shape, 2.0, 2.07, plastic, r=.35), *[box((x - .06, 1.96, 1.0), (x + .06, 2.01, 5.2), plastic) for x in (-3, -1.5, 0, 1.5, 3)], box((-2.4, 1.95, .2), (-.6, 2.01, .9), plastic))
SPOTS = [(-3.3, 5.8), (0, 5.8), (3.3, 5.8), (-4.65, 3.2), (4.65, 3.2), (-2.9, -.3), (2.9, -.3)]
put('undershield_fasteners', *[p for x, z in SPOTS for p in (rod((x, 1.9, z), (x, 2.2, z), .13, black, 18), box((x - .1, 1.86, z - .025), (x + .1, 1.91, z + .025), zinc))])

# ---- front suspension: strut and spring, L-shaped lower arm, knuckle, stabilizer bar, crossmember
put('front_crossmember', box((-3.6, 2.5, -2.5), (3.6, 2.9, -1.4), frame), *[box((x - .35, 2.45, -2.6), (x + .35, 2.95, -.2), frame) for x in (-3.6, 3.6)])
put('front_knuckle', rod((6.35, Y, AXLE), (6.95, Y, AXLE), .72, cast, 32), beam([(6.45, Y, 0), (6.4, 2.55, 0)], .5, .35, cast, 'x'), beam([(6.4, Y + .4, -.05), (6.2, 4.6, -.1)], .5, .35, cast, 'x'), beam([(6.4, Y, -.4), (6.3, 3.3, -1.3)], .3, .3, cast, 'x'), twin=True)
put('front_strut', rod((6.2, 4.1, -.1), (6.02, 6.6, -.2), .27, black, 24), rod((6.02, 6.6, -.2), (5.87, 8.45, -.34), .1, steel, 16), rod((6.03, 6.4, -.19), (6.02, 6.5, -.2), .64, black, 32), twin=True)
put('front_spring', s.helix((6.0, 6.55, -.21), (5.89, 8.2, -.32), .55, .075, 5, spring), twin=True)
arm = [(3.5, .35), (4.0, .35), (6.55, .3), (6.6, -.3), (5.2, -.55), (4.15, -2.35), (3.5, -2.35)]
put('front_lower_arm', plate(arm, 2.5, 2.62, frame), s.eye((3.75, 2.62, .1), .24, .3, steel), s.eye((3.8, 2.62, -2.1), .28, .2, steel, (0, 1, 0)), twin=True)
put('front_ball_joint', rod((6.38, 2.4, 0), (6.38, 2.75, 0), .2, cast, 24), *[rod((x, 2.45, z), (x, 2.67, z), .07, zinc, 12) for x, z in ((6.0, -.2), (6.0, .2), (5.8, 0))], twin=True)
put('stabilizer_bar', tube('tool', [(5.75, 3.6, -.95), (5.4, 3.45, -1.9), (4.6, 3.25, -2.75), (0, 3.25, -2.85), (-4.6, 3.25, -2.75), (-5.4, 3.45, -1.9), (-5.75, 3.6, -.95)], .1, black, sides=14))
put('stabilizer_link', rod((5.85, 3.6, -.9), (5.95, 5.6, -.5), .05, black, 12), rod((5.75, 3.6, -.9), (5.95, 3.6, -.9), .12, rubber, 16), rod((5.9, 5.6, -.5), (6.15, 5.6, -.3), .12, rubber, 16), twin=True)

# ---- steering
put('steering_gear', rod((-3.1, 3.2, -1.95), (3.1, 3.2, -1.95), .19, cast, 24), rod((1.6, 2.95, -1.95), (1.75, 3.9, -2.15), .24, cast, 20), *[tube('tool', [(q * (3.1 + .12 * i), 3.2, -1.95) for i in range(10)], [.26 if i % 2 else .19 for i in range(10)], rubber, sides=20, bend=False) for q in (-1, 1)])
put('tie_rod', rod((4.1, 3.2, -1.95), (6.15, 3.28, -1.4), .07, steel, 14), rod((5.6, 3.26, -1.55), (6.2, 3.28, -1.39), .12, cast, 16), rod((6.28, 3.1, -1.37), (6.28, 3.55, -1.37), .1, zinc, 14), twin=True)

# ---- brakes: published disc sizes are in build.py
for k, z, track, r, back in (('front', AXLE, 15.35, 1.39, -1), ('rear', REAR, 15.31, 1.30, -1)):
    x = track / 2
    c = z + back * (r - .32)
    put(f'brake_pads_{k}', *[box((x + a, Y - .5, c - .24), (x + b, Y + .5, c + .24), mat) for a, b, mat in ((.13, .25, lining), (.25, .3, steel), (-.27, -.15, lining), (-.32, -.27, steel))], twin=True)
    put(f'brake_caliper_{k}', plate([(c - .75, Y - .5), (c + .22, Y - .5), (c + .22, Y + .5), (c - .75, Y + .5)], x - .85, x - .33, cast, 'x', .2),
        box((x - .85, Y - .42, c - .75), (x + .42, Y + .42, c - .5), cast), box((x + .31, Y - .42, c - .75), (x + .42, Y + .42, c + .12), cast), *[rod((x - .95, Y + q * .72, c - .1), (x - .35, Y + q * .72, c - .1), .09, zinc, 14) for q in (-1, 1)],
        rod((x - .7, Y + .5, c - .45), (x - .7, Y + .72, c - .45), .05, zinc, 10), twin=True)
    put(f'brake_hose_{k}', tube('tool', [(x - .8, Y + .1, c - .5), (x - 1.25, Y + .55, c - .6), (5.75, Y + 1.5, z - .9), (5.45, Y + 2.0, z - .8)], .055, black, sides=10), twin=True)

# ---- rear suspension: a trailing arm and three cross arms on each side, the spring on the rear lower one
put('rear_axle', box((-2.6, 2.95, -27.4), (2.6, 3.25, -25.5), frame), box((-2.6, 3.25, -26.8), (2.6, 4.1, -26.0), frame))
put('rear_trailing_arm', beam([(5.8, 2.9, -23.0), (5.85, 2.95, -24.4), (6.25, 3.1, -26.0)], .14, .55, frame), s.eye((5.8, 2.9, -23.0), .3, .22, steel, (1, 0, 0)), rod((6.15, Y, REAR), (6.6, Y, REAR), .68, cast, 28), beam([(6.35, 2.6, -27.0), (6.35, 3.1, -26.4), (6.35, 4.0, -26.4)], .3, .3, cast, 'z'), twin=True)
put('rear_lower_arm', plate([(2.4, -27.4), (3.4, -27.75), (5.2, -27.75), (6.5, -27.2), (6.5, -26.9), (5.2, -26.7), (3.4, -26.7), (2.4, -27.05)], 2.6, 2.75, frame), twin=True)
put('rear_front_arm', beam([(2.5, 2.9, -25.5), (6.35, 2.85, -25.7)], .3, .18, frame, 'x'), twin=True)
put('rear_upper_arm', beam([(2.5, 3.95, -26.4), (4.4, 4.15, -26.4), (6.35, 3.95, -26.4)], .35, .14, frame, 'x'), twin=True)
put('rear_spring', s.helix((4.3, 2.82, -27.2), (4.3, 4.4, -27.2), .48, .075, 5, spring), rod((4.3, 2.75, -27.2), (4.3, 2.85, -27.2), .55, rubber, 28), twin=True)
put('rear_shock', rod((5.75, 2.75, -27.4), (5.68, 4.9, -27.3), .24, black, 22), rod((5.68, 4.9, -27.3), (5.64, 6.2, -27.2), .09, steel, 14), s.eye((5.75, 2.75, -27.4), .2, .16, steel, (1, 0, 0)), twin=True)

# ---- exhaust behind the converter, fuel tank
put('exhaust_pipe', tube('tool', [(-.6, 1.72, -4.4), (-.2, 1.7, -7), (0, 1.7, -20), (0, 1.85, -23), (0, 2.45, -25.4), (0, 2.5, -27.6), (-.6, 3.3, -29.6), (-1.4, 3.6, -30.5)], .24, s.rust, sides=20), rod((-.1, 1.7, -11), (-.1, 1.7, -15), .5, s.rust, 28))
put('muffler', tube('tool', [(-1.3, 3.6, -30.5), (-1.4, 3.6, -30.5), (-4.6, 3.6, -30.5), (-4.7, 3.6, -30.5)], [.6, .75, .75, .6], s.rust, sides=32, bend=False), tube('tool', [(-4.6, 3.5, -30.6), (-5.1, 3.3, -31.0), (-5.2, 2.95, -31.9)], .2, steel, sides=18))
put('fuel_tank', plate([(-3.6, -25.1), (4.3, -25.1), (4.3, -23.4), (-3.6, -23.4)], 2.65, 4.3, plastic, r=.35))

for o in group:
    o.data.name = o.name
s.finish(f'{out}/chassis.glb', group)
if '--pictures' in sys.argv:
    for name, eye, look in (('under_front', (9, -8, 12), (1, 3, 0)), ('under_rear', (9, -9, -38), (0, 3, -26))):
        m.picture(f'{out}/{name}.png', eye=eye, look=look, size=(900, 600))
