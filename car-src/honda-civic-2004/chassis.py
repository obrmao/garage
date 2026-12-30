"""Builds what is under the 2004 Honda Civic 1.6 5-door: suspension, steering, brakes, exhaust and fuel tank. Needs: pip install bpy. Run from the repo's folder:

    python3 car-src/honda-civic-2004/chassis.py OUT_FOLDER [--pictures]

It writes chassis.glb. App units: 1 = 10 cm, x to the car's left, y up, z forward, 0 at the middle of the front axle on the ground.
What is there follows Honda's description of the car. Sizes and places are by eye, see README.md. The left side is modeled, the right one is mirrored."""
import math
import os
import sys

sys.path[:0] = ['car-src/tools', 'car-src/ram-1500-2023']
import shapes as s  # noqa: E402  (the shape tools of the Ram; brings bpy)
import numpy as np  # noqa: E402

m, out = s.m, sys.argv[1]
os.makedirs(out, exist_ok=True)
V, box, rod, tube, beam, one, both = s.V, s.box, s.rod, s.tube, s.beam, s.one, s.both
plastic = m.material('engine_plastic', (.03, .03, .033), 0, .55)
cast, zinc, steel, rubber, black, frame = s.cast, s.zinc, s.steel, s.rubber, s.black, s.frame_black
spring = m.material('spring_blue', (.05, .07, .12), .3, .5)
lining = m.material('brake_lining', (.12, .1, .09), 0, .9)
Y, REAR = 3.075, -26.8                                       # the wheels' middles
group = []


def put(name, *pieces, twin=False):
    o = one(name, *pieces)
    group.extend(both(o) if twin else [o])


def plate(outline, lo, hi, mat, axis='y', r=.15):
    return s.prism(s.round_off(outline, r, 5), axis, lo, hi, mat)


# ---- the crossmember with the jacking bracket in front, and the bracket at the rear
put('front_crossmember', box((-3.4, 2.2, -2.3), (3.4, 2.6, -1.3), frame), *[box((x - .3, 2.15, -2.4), (x + .3, 2.6, 4.7), frame) for x in (-3.8, 3.8)], box((-3.8, 2.15, 4.4), (3.8, 2.4, 5.3), frame))
put('front_jacking_bracket', box((-.4, 1.93, 4.6), (.4, 2.16, 5.2), zinc))
put('rear_jacking_bracket', box((-.4, 2.55, -30.6), (.4, 3.0, -30.0), zinc), box((-.12, 2.45, -30.5), (.12, 2.6, -30.1), zinc))

# ---- front suspension: strut and spring, lower arm, knuckle, stabilizer bar
put('front_knuckle', rod((5.95, Y, 0), (6.6, Y, 0), .68, cast, 32), beam([(6.15, Y, 0), (6.1, 2.35, 0)], .45, .32, cast, 'x'), beam([(6.1, Y + .4, -.05), (5.85, 4.5, -.25)], .45, .32, cast, 'x'), twin=True)
put('front_strut', rod((5.85, 4.0, -.2), (5.6, 6.2, -.6), .25, black, 24), rod((5.6, 6.2, -.6), (5.37, 7.9, -.88), .1, steel, 16), rod((5.62, 6.0, -.57), (5.61, 6.1, -.58), .6, black, 32), twin=True)
put('front_spring', s.helix((5.6, 6.15, -.6), (5.4, 7.65, -.85), .52, .07, 5, spring), twin=True)
arm = [(3.2, .3), (3.7, .32), (6.25, .28), (6.3, -.28), (4.9, -.5), (3.9, -2.15), (3.2, -2.15)]
put('front_lower_arm', plate(arm, 2.25, 2.37, frame), s.eye((3.45, 2.37, .05), .22, .3, steel), s.eye((3.55, 2.37, -1.9), .26, .2, steel, (0, 1, 0)), twin=True)
put('front_ball_joint', rod((6.1, 2.15, 0), (6.1, 2.5, 0), .19, cast, 24), s.nut((6.1, 2.15, 0), (0, -1, 0), .12, .14, .1), twin=True)
put('stabilizer_bar', tube('tool', [(5.5, 2.75, -.9), (5.1, 2.95, -1.7), (4.4, 3.0, -2.55), (0, 3.0, -2.65), (-4.4, 3.0, -2.55), (-5.1, 2.95, -1.7), (-5.5, 2.75, -.9)], .127, black, sides=14))
put('stabilizer_link', rod((5.5, 2.75, -.9), (5.5, 2.3, -.7), .06, black, 12), rod((5.35, 2.75, -.9), (5.65, 2.75, -.9), .14, rubber, 16), twin=True)

# ---- steering: the gear sits high on the bulkhead, the rods leave it in the middle and turn the struts
put('steering_gear', rod((-2.6, 5.35, -3.35), (2.9, 5.35, -3.35), .2, cast, 24), rod((2.5, 5.15, -3.35), (2.65, 6.0, -3.6), .24, cast, 20), rod((1.3, 5.75, -3.35), (2.2, 5.75, -3.35), .3, zinc, 28), box((-.7, 5.2, -3.15), (.7, 5.5, -2.95), cast))
put('tie_rod', rod((.4, 5.35, -2.95), (5.1, 4.95, -1.3), .07, steel, 14), rod((4.6, 5.0, -1.48), (5.2, 4.94, -1.26), .11, cast, 16), rod((5.25, 4.75, -1.24), (5.25, 5.15, -1.24), .1, zinc, 14), beam([(5.72, 4.8, -.3), (5.25, 4.85, -1.24)], .2, .16, cast, 'x'), twin=True)

# ---- front brakes, in the pieces the pad job takes apart. The caliper sits behind the axle and swings up on its upper pin
X, R = 7.35, 1.31
C = -(R - .3)
put('brake_pads_front', *[p for a, b, lo, hi in ((.13, .26, .26, .31), (-.28, -.15, -.33, -.28)) for p in (box((X + a, Y - .48, C - .24), (X + b, Y + .48, C + .22), lining), box((X + lo, Y - .56, C - .28), (X + hi, Y + .56, C + .24), steel))], twin=True)
put('brake_pad_shims', *[box((X + a, Y - .46, C - .25), (X + a + .015, Y + .46, C + .2), zinc) for a in (.315, -.35)], twin=True)
put('brake_pad_retainers', *[p for q in (-1, 1) for a in (.2, -.24) for p in (box((X + a - .09, Y + q * .6 - .02, C - .26), (X + a + .09, Y + q * .6 + .02, C + .22), zinc),)], twin=True)
put('caliper_bracket_front', *[box((X - .5, Y + q * .72 - .1, C - .3), (X + .36, Y + q * .72 + .1, C + .2), cast) for q in (-1, 1)], box((X - .52, Y - .8, C + .12), (X - .38, Y + .8, C + .3), cast), twin=True)
put('caliper_bracket_bolts', *[s.bolt((X - .52, Y + q * .45, C + .21), (-1, 0, 0), .11, .3) for q in (-1, 1)], twin=True)
put('brake_caliper_front', plate([(C - .62, Y - .46), (C + .1, Y - .46), (C + .1, Y + .46), (C - .62, Y + .46)], X - .85, X - .38, cast, 'x', .2), box((X - .8, Y - .4, C - .68), (X + .5, Y + .4, C - .48), cast), box((X + .36, Y - .4, C - .68), (X + .5, Y + .4, C + .08), cast), *[box((X - .72, Y + q * .72 - .12, C - .42), (X - .56, Y + q * .72 + .12, C - .1), cast) for q in (-1, 1)],
    box((X - .72, Y - .84, C - .42), (X - .58, Y + .84, C - .2), cast), rod((X - .68, Y + .45, C - .5), (X - .68, Y + .66, C - .5), .05, zinc, 10), twin=True)
put('caliper_piston', rod((X - .5, Y, C - .06), (X - .36, Y, C - .06), .3, steel, 32), twin=True)
put('caliper_bolt', s.bolt((X - .72, Y - .72, C - .26), (-1, 0, 0), .085, .45), twin=True)
put('caliper_pin', rod((X - .72, Y + .72, C - .26), (X - .4, Y + .72, C - .26), .07, zinc, 14), s.bolt((X - .72, Y + .72, C - .26), (-1, 0, 0), .085, .1), twin=True)
put('brake_hose_front', tube('tool', [(X - .85, Y + .1, C - .3), (X - 1.15, Y + .5, C - .5), (5.65, Y + 1.5, C - .35), (5.35, Y + 1.9, C - .2)], .055, black, sides=10), twin=True)

# ---- rear brakes and suspension: trailing arm, two arms across, the spring round the shock
XR, RR = 7.325, 1.2
C = REAR - (RR - .28)
put('brake_pads_rear', *[box((XR + a, Y - .36, C - .2), (XR + b, Y + .36, C + .2), mat) for a, b, mat in ((.12, .22, lining), (.22, .27, steel), (-.24, -.14, lining), (-.29, -.24, steel))], twin=True)
put('brake_caliper_rear', plate([(C - .55, Y - .38), (C + .18, Y - .38), (C + .18, Y + .38), (C - .55, Y + .38)], XR - .8, XR - .3, cast, 'x', .18), box((XR - .75, Y - .32, C - .6), (XR + .4, Y + .32, C - .42), cast), box((XR + .28, Y - .32, C - .6), (XR + .4, Y + .32, C + .1), cast), rod((XR - .65, Y + .38, C - .4), (XR - .65, Y + .58, C - .4), .05, zinc, 10), twin=True)
put('brake_hose_rear', tube('tool', [(XR - .8, Y, C - .3), (5.9, Y + .6, C - .4), (5.4, Y + 1.0, C + .2)], .05, black, sides=10), twin=True)
put('rear_crossmember', box((-2.4, 2.7, -28.2), (2.4, 3.1, -27.0), frame))
put('rear_trailing_arm', beam([(5.3, 2.7, -23.4), (5.4, 2.75, -24.9), (5.95, 2.95, -26.4)], .14, .5, frame), s.eye((5.3, 2.7, -23.4), .28, .22, steel, (1, 0, 0)), rod((5.7, Y, REAR), (6.35, Y, REAR), .62, cast, 28), beam([(5.95, 2.45, -27.1), (5.95, 3.1, -26.8), (5.95, 4.3, -26.8)], .3, .28, cast, 'z'), twin=True)
put('rear_lower_arm', beam([(2.3, 2.6, -27.6), (4.2, 2.5, -27.5), (6.0, 2.45, -27.2)], .4, .16, frame, 'x'), twin=True)
put('rear_upper_arm', beam([(3.0, 4.35, -26.9), (4.5, 4.5, -26.85), (5.95, 4.3, -26.8)], .32, .13, frame, 'x'), twin=True)
put('rear_spring', s.helix((5.05, 3.9, -27.4), (4.95, 5.6, -27.2), .42, .065, 6, spring), twin=True)
put('rear_shock', rod((5.15, 2.6, -27.45), (5.05, 4.6, -27.35), .2, black, 22), rod((5.05, 4.6, -27.35), (4.95, 5.9, -27.15), .08, steel, 14), rod((5.07, 3.8, -27.4), (5.06, 3.88, -27.4), .5, black, 28), s.eye((5.15, 2.6, -27.45), .18, .16, steel, (1, 0, 0)), twin=True)
put('rear_stabilizer_bar', tube('tool', [(5.0, 2.7, -26.9), (4.6, 2.9, -28.2), (3.8, 3.0, -28.6), (0, 3.0, -28.7), (-3.8, 3.0, -28.6), (-4.6, 2.9, -28.2), (-5.0, 2.7, -26.9)], .065, black, sides=12))

# ---- exhaust behind the converter, fuel tank
put('exhaust_pipe', tube('tool', [(0, 1.75, -4.2), (0, 1.75, -7), (0, 1.75, -20), (0, 1.8, -23.5), (0, 2.25, -25.6), (0, 2.35, -28.2), (-.8, 2.9, -30.0), (-1.4, 3.1, -31.2)], .22, s.rust, sides=20), rod((0, 1.75, -11.5), (0, 1.75, -15.2), .42, s.rust, 28))
put('muffler', tube('tool', [(-1.3, 3.15, -31.4), (-1.4, 3.15, -31.4), (-4.4, 3.15, -31.4), (-4.5, 3.15, -31.4)], [.5, .62, .62, .5], s.rust, sides=32, bend=False), tube('tool', [(-4.4, 3.05, -31.6), (-4.8, 2.7, -32.2), (-4.85, 2.4, -33.0)], .17, steel, sides=18))
put('fuel_tank', plate([(-3.8, -26.2), (3.8, -26.2), (3.8, -23.7), (-3.8, -23.7)], 2.2, 3.9, plastic, r=.35))

for o in group:
    o.data.name = o.name
s.finish(f'{out}/chassis.glb', group)
if '--pictures' in sys.argv:
    for name, eye, look in (('under_front', (9, -8, 12), (1, 3, 0)), ('under_rear', (9, -9, -39), (0, 3, -26.5)), ('brake', (14, 5, -5), (7, 3, -.8))):
        m.picture(f'{out}/{name}.png', eye=eye, look=look, size=(900, 600))
