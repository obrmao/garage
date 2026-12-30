"""Builds what is under the 2007 Opel Zafira B 1.9 CDTI: front MacPherson suspension, steering, 308/264 mm brakes,
rear torsion beam axle, exhaust with DPF, 58 L fuel tank and engine undershield. Run from the repo's folder:

    python3 car-src/opel-zafira-b-2007/chassis.py OUT_FOLDER [--pictures]
    # or: blender --background --python car-src/opel-zafira-b-2007/chassis.py -- OUT_FOLDER [--pictures]

It writes chassis.glb. App units: 1 = 10 cm, x to the car's left, y up, z forward, 0 at the middle of the front axle on the ground."""
import os
import sys

sys.path[:0] = ['car-src/tools', 'car-src/ram-1500-2023']
import shapes as s  # noqa: E402

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
m, out = s.m, argv[0]
os.makedirs(out, exist_ok=True)
box, rod, tube, beam, one, both = s.box, s.rod, s.tube, s.beam, s.one, s.both
plastic = m.material('engine_plastic', (.03, .03, .033), 0, .55)
cast, zinc, steel, rubber, black, frame = s.cast, s.zinc, s.steel, s.rubber, s.black, s.frame_black
spring = m.material('spring_blue', (.05, .07, .12), .3, .5)
lining = m.material('brake_lining', (.12, .1, .09), 0, .9)
AXLE, Y, REAR = 0, 3.16, -27.03                              # 2,703 mm wheelbase
group = []


def put(name, *pieces, twin=False):
    o = one(name, *pieces)
    group.extend(both(o) if twin else [o])


def plate(outline, lo, hi, mat, axis='y', r=.15):
    return s.prism(s.round_off(outline, r, 5), axis, lo, hi, mat)


# ---- engine undershield and six fasteners
shape = [(-3.4, -.55), (3.4, -.55), (4.8, 1.2), (4.8, 4.7), (4.1, 6.2), (-4.1, 6.2), (-4.8, 4.7), (-4.8, 1.2)]
put('undershield', plate(shape, 2.0, 2.07, plastic, r=.35), *[box((x - .06, 1.96, 1.0), (x + .06, 2.01, 5.2), plastic) for x in (-3, -1.5, 0, 1.5, 3)])
SPOTS = [(-3.2, 5.9), (0, 5.9), (3.2, 5.9), (-4.5, 3.0), (4.5, 3.0), (0, -.3)]
put('undershield_fasteners', *[p for x, z in SPOTS for p in (rod((x, 1.9, z), (x, 2.2, z), .12, black, 18), s.bolt((x, 1.9, z), (0, -1, 0), .08, .15))])

# ---- front suspension: MacPherson strut, L-shaped lower arm, subframe, stabilizer bar
put('front_crossmember', box((-3.6, 2.45, -2.5), (3.6, 2.88, -1.35), frame), *[box((x - .35, 2.42, -5.0), (x + .35, 2.92, .2), frame) for x in (-3.6, 3.6)])
put('front_knuckle', rod((6.15, Y, AXLE), (6.75, Y, AXLE), .72, cast, 32), beam([(6.25, Y, 0), (6.2, 2.55, 0)], .5, .35, cast, 'x'),
    beam([(6.2, Y + .4, -.05), (6.0, 4.6, -.1)], .5, .35, cast, 'x'), beam([(6.2, Y, -.4), (6.1, 3.3, -1.3)], .3, .3, cast, 'x'), twin=True)
put('front_strut', rod((6.0, 4.1, -.1), (5.88, 6.7, -.2), .27, black, 24), rod((5.88, 6.7, -.2), (5.76, 8.55, -.34), .1, steel, 16), rod((5.89, 6.5, -.19), (5.88, 6.6, -.2), .64, black, 32), twin=True)
put('front_spring', s.helix((5.87, 6.65, -.21), (5.78, 8.3, -.32), .55, .075, 5, spring), twin=True)
arm = [(3.4, .35), (3.9, .35), (6.35, .3), (6.4, -.3), (5.0, -.55), (4.05, -2.35), (3.4, -2.35)]
put('front_lower_arm', plate(arm, 2.48, 2.6, frame), s.eye((3.65, 2.6, .1), .24, .3, steel), s.eye((3.7, 2.6, -2.1), .28, .2, steel, (0, 1, 0)), twin=True)
put('front_ball_joint', rod((6.18, 2.4, 0), (6.18, 2.75, 0), .2, cast, 24), twin=True)
put('stabilizer_bar', tube('tool', [(5.55, 3.6, -.95), (5.2, 3.45, -1.9), (4.4, 3.25, -2.75), (0, 3.25, -2.85), (-4.4, 3.25, -2.75), (-5.2, 3.45, -1.9), (-5.55, 3.6, -.95)], .1, black, sides=14))
put('stabilizer_link', rod((5.65, 3.6, -.9), (5.8, 5.6, -.5), .055, black, 12), rod((5.55, 3.6, -.9), (5.75, 3.6, -.9), .12, rubber, 16), rod((5.75, 5.6, -.5), (6.0, 5.6, -.3), .12, rubber, 16), twin=True)

# ---- steering rack and tie rods
put('steering_gear', rod((-3.0, 3.2, -1.95), (3.0, 3.2, -1.95), .19, cast, 24), rod((1.55, 2.95, -1.95), (1.7, 3.9, -2.15), .24, cast, 20),
    *[tube('tool', [(q * (3.0 + .12 * i), 3.2, -1.95) for i in range(10)], [.26 if i % 2 else .19 for i in range(10)], rubber, sides=20, bend=False) for q in (-1, 1)])
put('tie_rod', rod((4.0, 3.2, -1.95), (5.95, 3.28, -1.4), .07, steel, 14), rod((5.45, 3.26, -1.55), (6.0, 3.28, -1.39), .12, cast, 16), rod((6.08, 3.1, -1.37), (6.08, 3.55, -1.37), .1, zinc, 14), twin=True)

# ---- brakes: 308 mm vented front, 264 mm solid rear (caliper tucked inside 16" rim barrel)
for k, z, track, r in (('front', AXLE, 14.88, 1.54), ('rear', REAR, 15.10, 1.32)):
    x = track / 2
    c = z - (r - .46)
    put(f'brake_pads_{k}', *[box((x + a, Y - .48, c - .22), (x + b, Y + .48, c + .22), mat) for a, b, mat in ((.13, .25, lining), (.25, .3, steel), (-.27, -.15, lining), (-.32, -.27, steel))], twin=True)
    put(f'brake_caliper_{k}', plate([(c - .54, Y - .46), (c + .2, Y - .46), (c + .2, Y + .46), (c - .54, Y + .46)], x - .84, x - .34, cast, 'x', .16),
        box((x - .84, Y - .4, c - .54), (x + .34, Y + .4, c - .34), cast),
        box((x + .28, Y - .4, c - .54), (x + .34, Y + .4, c + .12), cast),
        rod((x - .7, Y + .46, c - .34), (x - .7, Y + .66, c - .34), .05, zinc, 10), twin=True)
    put(f'brake_caliper_bolts_{k}', *[s.bolt((x - .88, Y + q * .64, c - .08), (-1, 0, 0), .085, .52) for q in (-1, 1)], twin=True)
    put(f'brake_hose_{k}', tube('tool', [(x - .8, Y + .1, c - .4), (x - 1.25, Y + .55, c - .52), (5.55, Y + 1.5, z - .9), (5.25, Y + 2.0, z - .8)], .055, black, sides=10), twin=True)

# ---- rear torsion beam axle (semi-independent), coil springs and shocks
put('rear_torsion_beam',
    box((-5.6, 2.7, -25.1), (5.6, 3.15, -24.55), frame),
    *[beam([(q * 5.65, 2.9, -23.1), (q * 5.85, 2.95, -24.8), (q * 6.25, 3.1, REAR)], .18, .55, frame) for q in (-1, 1)],
    *[s.eye((q * 5.65, 2.9, -23.1), .32, .24, steel, (1, 0, 0)) for q in (-1, 1)],
    *[rod((q * 6.1, Y, REAR), (q * 6.55, Y, REAR), .68, cast, 28) for q in (-1, 1)])
put('rear_spring', s.helix((4.85, 2.9, -26.8), (4.85, 4.5, -26.8), .5, .078, 5, spring), rod((4.85, 2.82, -26.8), (4.85, 2.92, -26.8), .56, rubber, 28), twin=True)
put('rear_shock', rod((5.85, 2.75, -27.5), (5.75, 4.95, -27.4), .24, black, 22), rod((5.75, 4.95, -27.4), (5.7, 6.25, -27.3), .09, steel, 14), s.eye((5.85, 2.75, -27.5), .2, .16, steel, (1, 0, 0)), twin=True)

# ---- exhaust with DPF canister, rear muffler, 58 L fuel tank
put('exhaust_pipe', tube('tool', [(-.5, 1.75, -4.4), (-.15, 1.72, -7.5), (0, 1.72, -20.5), (0, 1.88, -23.2), (0, 2.55, -25.6), (0, 2.6, -28.4), (-.8, 3.3, -30.5), (-1.5, 3.6, -31.8)], .24, s.rust, sides=20),
    rod((-.05, 1.72, -10.5), (-.05, 1.72, -15.5), .55, s.rust, 28))
put('muffler', tube('tool', [(-1.4, 3.6, -31.8), (-1.5, 3.6, -31.8), (-4.7, 3.6, -31.8), (-4.8, 3.6, -31.8)], [.6, .76, .76, .6], s.rust, sides=32, bend=False),
    tube('tool', [(-4.7, 3.5, -31.9), (-5.2, 3.3, -32.4), (-5.3, 2.95, -33.3)], .2, steel, sides=18))
put('fuel_tank', plate([(-3.8, -24.0), (4.2, -24.0), (4.2, -21.8), (-3.8, -21.8)], 2.65, 4.35, plastic, r=.35))

for o in group:
    o.data.name = o.name
s.finish(f'{out}/chassis.glb', group)
if '--pictures' in argv:
    for name, eye, look in (('under_front', (9, -8, 12), (1, 3, 0)), ('under_rear', (9, -9, -39), (0, 3, -27))):
        m.picture(f'{out}/{name}.png', eye=eye, look=look, size=(900, 600))
