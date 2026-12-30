"""Builds the engine bay of the 2004 Honda Civic 1.6 5-door: the D16V1 engine, its gearbox, and what sits around them. Needs: pip install bpy. Run from the repo's folder:

    python3 car-src/honda-civic-2004/bay.py OUT_FOLDER [--pictures]

It writes bay.glb. App units: 1 = 10 cm, x to the car's left, y up, z forward, 0 at the middle of the front axle on the ground.
The engine sits across the car: belt on the car's left, gearbox on its right, exhaust in front, intake at the rear with the air cleaner above it. README.md says what is an estimate."""
import math
import os
import sys

sys.path[:0] = ['car-src/tools', 'car-src/ram-1500-2023']
import shapes as s  # noqa: E402  (the shape tools of the Ram; brings bpy)
import numpy as np  # noqa: E402
from engine import block, bolts, loop, pulley  # noqa: E402

m, out = s.m, sys.argv[1]
os.makedirs(out, exist_ok=True)
V, box, rod, tube, one, both = s.V, s.box, s.rod, s.tube, s.one, s.both
plastic = m.material('engine_plastic', (.03, .03, .033), 0, .55)
iron, cast, zinc, steel, rubber, black = m.material('iron', (.17, .17, .18), .5, .65), s.cast, s.zinc, s.steel, s.rubber, s.black
hose = m.material('hose', (.025, .025, .027), 0, .7)
white = m.material('tank_white', (.72, .73, .68), 0, .5)
metal = m.material('body_grey', (.3, .32, .345), .3, .5)
fins = m.material('radiator', (.2, .21, .22), .6, .6)
red = m.material('cable_red', (.4, .02, .02), 0, .5)
paper = m.material('filter_paper', (.62, .6, .52), 0, .95)
group = []


def put(name, *pieces, twin=False):
    o = one(name, *pieces)
    group.extend(both(o) if twin else [o])
    return o


# ---- the engine's own sizes: 75 mm bore, 1590 cc
CRANK_Y, Z = 3.9, 1.7                                        # the crankshaft's middle
CYL = [2.75 - .84 * i for i in range(4)]                     # No. 1 is at the belt, on the car's left
RIGHT, LEFT = -.25, 3.25                                     # the ends of the block
DECK, HEAD, LID = 5.95, 7.0, 7.62                            # where the head, its cover and the coils start

# ---- block, head, covers, oil pan
put('engine_block', block((RIGHT, 3.4, Z - 1.1), (LEFT, DECK, Z + 1.1), cast, .25, 'x'), *[rod((x, 4.9, Z + 1.05), (x, 4.9, Z + 1.16), .26, cast, 24) for x in CYL], *[box((x - .47, 3.5, Z - 1.17), (x - .37, 5.8, Z + 1.17), cast) for x in CYL[:3]])
put('cylinder_head', block((RIGHT, DECK, Z - 1.0), (LEFT, HEAD, Z + 1.0), cast, .12, 'x'))
put('valve_cover', block((RIGHT + .02, HEAD, Z - 1.02), (LEFT - .02, HEAD + .13, Z + 1.02), plastic, .1, 'x'), block((RIGHT + .1, HEAD + .1, Z - .88), (LEFT - .1, LID, Z + .88), plastic, .3, 'x'), *[rod((x, LID - .1, Z + .25), (x, LID + .05, Z + .25), .22, plastic, 24) for x in CYL],
    *bolts([(x, HEAD + .13, Z + k * .95) for x in (3.05, 1.5, -.05) for k in (-1, 1)], (0, 1, 0)))
FILL = V(3.0, LID, Z - .62)
put('oil_filler_cap', rod(FILL - [0, .1, 0], FILL + [0, .1, 0], .25, plastic, 28), tube('tool', [FILL + [0, .08, 0], FILL + [0, .27, 0], FILL + [0, .3, 0]], [.31, .31, .25], black, sides=32, bend=False), box(FILL + [-.25, .3, -.04], FILL + [.25, .4, .04], black))
put('timing_cover', block((LEFT, 3.2, Z - 1.15), (LEFT + .38, HEAD + .45, Z + 1.05), plastic, .45, 'x'), *bolts([(LEFT + .38, y, Z + k * .9) for y in (4.0, 5.2, 6.4, 7.2) for k in (-1, 1)], (1, 0, 0), .055, .2))
pan = [(Z - 1.1, 3.4), (Z + 1.1, 3.4), (Z + 1.05, 2.9), (Z + .75, 2.25), (Z - .75, 2.25), (Z - 1.05, 2.7)]
put('oil_pan', s.prism(s.round_off(pan, .2), 'x', RIGHT, LEFT + .1, cast), *bolts([(x, 3.36, Z + k * 1.02) for x in (.1, .9, 1.7, 2.5, 3.1) for k in (-1, 1)], (0, -1, 0), .05, .1))
DRAIN = V(2.4, 2.52, Z - .92)
put('oil_drain_plug', s.bolt(DRAIN + [0, .02, -.02], (0, -.35, -.94), .115, .3))
put('oil_drain_washer', rod(DRAIN + [0, .035, .025], DRAIN + [0, .02, -.02], .15, zinc, 28))
OF = V(1.35, 4.05, Z - 1.1)
way = V(0, -.35, -.94)
put('oil_filter', tube('tool', [OF + way * .22, OF + way * .32, OF + way * 1.0, OF + way * 1.08], [.3, .34, .34, .27], m.material('filter', (.02, .06, .2), .2, .4), sides=32, bend=False), *[rod(OF + way * 1.0 + [.3 * math.cos(a), .3 * math.sin(a), 0], OF + way * 1.06 + [.29 * math.cos(a), .29 * math.sin(a), 0], .03, black, 8) for a in np.linspace(0, 2 * math.pi, 12, endpoint=False)])
put('oil_filter_base', block(OF + [-.4, -.4, -.05], OF + [.4, .4, .1], cast, .15, 'z'), rod(OF, OF + way * .24, .28, cast, 28))
BD = V(.35, 4.0, Z - 1.1)
put('block_drain_bolt', rod(BD + [0, 0, .1], BD + [0, 0, -.12], .19, cast, 24), s.bolt(BD + [0, 0, -.12], (0, 0, -1), .13, .3))
dip = [(2.2, 3.9, Z + 1.1), (2.15, 5.6, Z + 1.5), (2.1, 7.1, Z + 1.55), (2.1, 7.55, Z + 1.5)]
put('oil_dipstick', tube('tool', dip, .05, zinc, sides=10), tube('tool', [(2.1, 7.5, Z + 1.5), (2.1, 7.68, Z + 1.5)], .09, s.amber, sides=14), tube('tool', [(2.1 + .15 * math.cos(a), 7.83 + .15 * math.sin(a), Z + 1.5) for a in np.linspace(0, 2 * math.pi, 25)], .04, s.amber, sides=8))

# ---- ignition: a coil on every plug, a cover over all four
PZ = Z + .25
for name in ('cylinder_head', 'valve_cover'):                # the wells of the spark plugs
    solid = next(o for o in group if o.name == name)
    for x in CYL:
        solid = s.cut(solid, rod((x, 6.35, PZ), (x, 9, PZ), .15, black, 24))
put('spark_plugs', *[[rod((x, 6.03, PZ), (x, 6.38, PZ), .07, zinc, 16), tube('tool', [(x, 6.38, PZ), (x, 6.52, PZ)], .1, zinc, sides=6), rod((x, 6.52, PZ), (x, 6.85, PZ), .05, white, 16)] for x in CYL])
put('ignition_coils', *[[rod((x, 6.75, PZ), (x, LID + .05, PZ), .1, black, 18), block((x - .2, LID + .05, PZ - .26), (x + .2, LID + .3, PZ + .3), black, .08), block((x - .12, LID + .05, PZ - .56), (x + .12, LID + .12, PZ - .2), black, .06), block((x - .12, LID + .08, PZ + .28), (x + .12, LID + .26, PZ + .42), black, .03)] for x in CYL])
put('coil_nuts', *[s.nut((x, LID + .12, PZ - .42), (0, 1, 0), .06, .09, .08) for x in CYL])
put('coil_connectors', *[s.plug((x, LID + .17, PZ + .42), (0, 0, 1), w=.22, h=.16, length=.24) for x in CYL], tube('tool', [(CYL[0] + .1, LID + .17, PZ + .78), *[(x, LID + .17, PZ + .8) for x in CYL], (-.35, LID + .05, PZ + .7), (-.7, 7.3, Z - .1)], .07, black, sides=12))
put('coil_cover', s.prism(s.round_off([(Z - .42, LID + .34), (Z + .85, LID + .34), (Z + .95, LID + .2), (Z + .95, LID + .5), (Z + .7, LID + .6), (Z - .3, LID + .6), (Z - .42, LID + .5)], .04), 'x', -.15, 3.35 - .75, plastic), *[box((x - .03, LID + .59, Z - .3), (x + .03, LID + .63, Z + .7), plastic) for x in np.linspace(.15, 2.3, 7)])
put('coil_cover_nuts', *[p for x in (.03, 2.42) for p in (s.nut((x, LID + .6, PZ), (0, 1, 0), .06, .09, .06), rod((x, LID, PZ), (x, LID + .6, PZ), .035, zinc, 10))])

# ---- intake at the rear: a plastic manifold, the throttle body on top, the air cleaner on that
port = [(6.55, -.95), (6.75, -1.5), (6.5, -2.2), (5.7, -2.55), (4.9, -2.3), (4.55, -1.8)]
put('intake_manifold', *[tube('tool', [(x, y, Z + z) for y, z in port], .3, plastic, ry=.25, sides=20) for x in CYL], block((.1, 5.2, Z - 2.35), (2.9, 6.3, Z - 1.6), plastic, .25, 'x'), block((-.2, 6.25, Z - 1.12), (3.2, 6.85, Z - .98), plastic, .1, 'z'))
TB = V(.95, 6.75, Z - 1.75)
put('throttle_body', rod(TB, TB + [0, .7, 0], .36, cast, 32), block(TB + [-.45, .1, -.35], TB + [.45, .35, .35], cast, .1), rod(TB + [.3, .35, 0], TB + [.7, .35, 0], .24, zinc, 28), s.brick(TB + [-.35, .35, 0], (-1, 0, 0), (0, 1, 0), .4, .3, .3, black))
put('throttle_cable', tube('tool', [TB + [.62, .55, 0], (2.4, 7.5, Z - 1.6), (3.0, 7.75, Z - 2.4), (2.6, 7.9, -2.6), (1.9, 7.6, -3.7)], .04, black, sides=10))
AIR = 7.5                                                    # the underside of the air cleaner
shape = [(-.75, -1.85), (2.0, -1.85), (2.65, -1.2), (2.65, .35), (2.2, .6), (-.75, .6)]
wide = s.inset(shape, -.06)
low = s.cut(s.prism(s.round_off(shape, .15), 'y', AIR, AIR + .5, plastic), s.prism(s.round_off(s.inset(shape, .1), .12), 'y', AIR + .1, 9, plastic))
put('air_cleaner', s.recolor(low, plastic), box((1.0, AIR + .08, -1.75), (1.08, AIR + .46, .5), plastic), rod((1.03, AIR + .1, -.05), (1.03, AIR + .55, -.05), .12, plastic, 20), rod(TB + [0, .68, 0], TB + [0, .78, 0], .42, rubber, 28), *[box((x - .1, AIR - .5, z - .05), (x + .1, AIR + .1, z + .05), metal) for x, z in ((-.6, .5), (2.4, .2))])
put('air_filter', *[box((-.62 + i * .1, AIR + .46, -1.68), (-.57 + i * .1, AIR + .66, .45), paper) for i in range(16)], *[box(a, b, black) for a, b in (((-.7, AIR + .48, -1.78), (.96, AIR + .56, -1.68)), ((-.7, AIR + .48, .43), (.96, AIR + .56, .53)), ((-.7, AIR + .48, -1.78), (-.62, AIR + .56, .53)), ((.88, AIR + .48, -1.78), (.96, AIR + .56, .53)))])
put('air_cleaner_lid', s.prism(s.round_off(wide, .16), 'y', AIR + .7, AIR + .8, plastic), s.prism(s.round_off(s.inset(shape, .05), .2), 'y', AIR + .78, AIR + 1.1, plastic), *[box((-.65, AIR + 1.09, z), (1.9 if z < -1.2 or z > .1 else 2.5, AIR + 1.14, z + .1), plastic) for z in np.linspace(-1.65, .35, 8)])
put('air_cleaner_screw', s.bolt((1.03, AIR + 1.14, -.05), (0, 1, 0), .08, .55))
put('air_cleaner_clips', *[box((x - .15, AIR + .4, z - .04), (x + .15, AIR + .86, z + .04), zinc) for x, z in ((.0, .69), (1.6, .69), (.0, -1.96), (1.6, -1.96))])
put('intake_air_sensor', s.plug((-.82, AIR + .25, -1.2), (-1, 0, 0), w=.26, h=.18, length=.3), tube('tool', [(-1.1, AIR + .25, -1.2), (-1.35, AIR, -1.4), (-1.3, 6.8, -1.8)], .04, black, sides=8))
put('resonator', s.prism(s.round_off([(-3.2, -.9), (-1.45, -.9), (-1.25, 1.0), (-1.0, 2.6), (-1.4, 3.25), (-2.5, 3.25), (-3.1, 2.2)], .3), 'y', 6.95, 7.75, plastic), *[box((-2.9, 7.74, z), (-1.5, 7.79, z + .12), plastic) for z in np.linspace(-.6, 2.4, 7)], tube('tool', [(-1.5, 7.4, -.3), (-1.1, 7.55, -.5), (-.72, 7.65, -.6)], .32, plastic, sides=24))
put('air_intake', tube('tool', [(-2.9, 7.3, 1.75), (-3.9, 7.45, 1.95), (-4.9, 7.5, 2.0), (-5.35, 7.5, 2.0)], [.34, .34, .38, .5], plastic, sides=28))

# ---- exhaust in front, with the converter right under it
pipe = lambda x: [(x, 6.45, Z + .95), (x * .85 + .15, 6.35, Z + 1.35), (x * .4 + .55, 5.9, Z + 1.65), (1.0 + (x - 1.5) * .12, 5.45, Z + 1.65)]
put('exhaust_manifold', *[tube('tool', pipe(x), .17, iron, sides=16) for x in CYL], block((-.15, 6.2, Z + .97), (3.15, 6.72, Z + 1.07), iron, .1, 'z'))
put('exhaust_nuts', *[s.nut((x + k * .3, 6.46 + k * .14, Z + 1.07), (0, 0, 1), .055, .08, .06) for x in CYL for k in (-1, 1)])
put('catalytic_converter', tube('tool', [(1.0, 5.5, Z + 1.65), (1.0, 5.2, Z + 1.65), (1.0, 3.9, Z + 1.6), (1.0, 3.55, Z + 1.55)], [.3, .5, .5, .26], s.rust, sides=32, bend=False), tube('tool', [(1.0, 3.6, Z + 1.55), (1.0, 2.4, Z + 1.45), (.95, 1.95, Z + .9), (.9, 1.85, Z - .4), (.5, 1.75, -2.4), (0, 1.75, -4.2)], .24, s.rust, sides=20))
put('oxygen_sensor', rod((1.0, 5.35, Z + 2.0), (1.0, 5.48, Z + 2.3), .08, zinc, 14), tube('tool', [(1.0, 5.48, Z + 2.3), (.4, 6.3, Z + 2.2), (-.5, 7.0, Z + 1.5)], .035, black, sides=8))
shield = [(x, y, Z + 1.2 + .72 * math.sin(math.pi * t) ** .6) for t, y in zip(np.linspace(0, .62, 9), np.linspace(6.95, 5.5, 9)) for x in (-.1, 3.0)]
put('exhaust_heat_shield', m.add('tool', [m.at(*p) for p in shield], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(8)], zinc))

# ---- the belt drives the alternator and the A/C compressor, both in front. No steering pump: the steering is electric
PX = LEFT + .72
CR, ALT, COMP = (CRANK_Y, Z, .7), (4.82, Z + 1.75, .3), (3.45, Z + 1.7, .5)
put('crankshaft_pulley', pulley(*CR, PX), rod((LEFT + .3, *CR[:2]), (PX, *CR[:2]), .25, steel, 24), s.bolt((PX + .1, CR[0], CR[1]), (1, 0, 0), .17, .5))
put('alternator', pulley(*ALT, PX), rod((PX - .28, *ALT[:2]), (PX - .1, *ALT[:2]), .12, zinc, 16), rod((PX - 1.55, *ALT[:2]), (PX - .24, *ALT[:2]), .55, cast, 36), rod((PX - 1.68, *ALT[:2]), (PX - 1.53, *ALT[:2]), .45, black, 32), box((PX - .9, ALT[0] + .3, ALT[1] - .75), (PX - .4, ALT[0] + .8, ALT[1] - .15), cast), box((PX - .8, ALT[0] - .82, ALT[1] - .2), (PX - .4, ALT[0] - .4, ALT[1] + .3), cast))
put('ac_compressor', pulley(*COMP, PX), rod((PX - .5, *COMP[:2]), (PX - .1, *COMP[:2]), .42, cast, 32), rod((PX - 1.7, *COMP[:2]), (PX - .45, *COMP[:2]), .48, cast, 32))
put('alternator_belt', loop([CR, COMP, ALT], PX))
put('alternator_mounting_bolt', s.bolt((PX - .4, ALT[0] + .62, ALT[1] - .5), (1, 0, 0), .11, .75))
BR = V(PX - .42, ALT[0] - .68, ALT[1])
put('alternator_bracket', block((BR[0] - .12, BR[1] - .13, BR[2] - .75), (BR[0] - .02, BR[1] + .13, BR[2] + .6), zinc, .06, 'x'), box((BR[0] - .12, BR[1] - .13, BR[2] + .52), (BR[0] + .15, BR[1] + .13, BR[2] + .6), zinc))
put('alternator_lock_bolt', s.bolt(BR + [0, 0, .05], (1, 0, 0), .09, .4))
put('alternator_bracket_bolt', s.bolt(BR + [0, 0, -.6], (1, 0, 0), .11, .5))
put('alternator_adjusting_bolt', rod(BR + [.07, 0, .0], BR + [.07, 0, .75], .045, zinc, 12), s.beam([BR + [.07, -.16, .8], BR + [.07, .16, .8]], .1, .06, zinc, 'x'))
WP = V(LEFT - .15, 4.75, Z - .5)
put('coolant_pump', rod(WP, WP + [.55, 0, 0], .42, cast, 28))

# ---- cooling
RZ = 5.35
put('radiator', box((-3.3, 3.0, RZ), (3.3, 6.75, RZ + .25), fins), block((-3.3, 6.7, RZ - .1), (3.3, 7.05, RZ + .34), plastic, .1, 'x'), block((-3.3, 2.7, RZ - .1), (3.3, 3.05, RZ + .34), plastic, .1, 'x'), *[box((x, 3.05, RZ - .012), (x + .03, 6.7, RZ + .262), zinc) for x in np.linspace(-3.2, 3.17, 33)], rod((-2.7, 7.0, RZ + .1), (-2.7, 7.2, RZ + .1), .22, plastic, 28))
CAP = V(-2.7, 7.2, RZ + .1)
put('radiator_cap', tube('tool', [CAP, CAP + [0, .08, 0], CAP + [0, .13, 0]], [.31, .31, .22], zinc, sides=32, bend=False), box(CAP + [-.34, .05, -.08], CAP + [.34, .12, .08], zinc))
put('ac_condenser', box((-3.1, 3.1, RZ + .5), (3.1, 6.6, RZ + .64), fins), *[box((-3.1, y, RZ + .485), (3.1, y + .04, RZ + .655), zinc) for y in np.linspace(3.15, 6.55, 18)], *[rod((x, 3.0, RZ + .57), (x, 6.7, RZ + .57), .1, zinc, 16) for x in (-3.15, 3.15)])
DR = V(-2.6, 2.86, RZ - .1)
put('radiator_drain_plug', rod(DR, DR + [0, 0, -.2], .12, white, 18), box(DR + [-.03, -.12, -.33], DR + [.03, .12, -.18], white))
for name, x in (('radiator_fan', 1.6), ('condenser_fan', -1.6)):
    F = V(x, 4.9, RZ - .32)
    plate = s.cut(block((x - 1.58, 3.15, RZ - .26), (x + 1.58, 6.65, RZ - .12), plastic, .2, 'z'), s.prism(s.circle(F[0], F[1], 1.42, 56), 'z', 4, 8, plastic))
    blades = [s.loft('tool', [[tuple(F + V(r * math.cos(a + q), r * math.sin(a + q), z)) for q, z in ((-.14, -.1), (.24, .08), (.24, .12), (-.14, -.06))] for r in (.36, 1.34)], black) for a in np.linspace(0, 2 * math.pi, 5, endpoint=False)]
    arms = [s.beam([F + [0, 0, -.2], F + V(1.48 * math.cos(a), 1.48 * math.sin(a), .1)], .12, .07, plastic, 'z') for a in np.radians([90, 210, 330])]
    put(name, s.recolor(plate, plastic), *arms, *blades, rod(F + [0, 0, -.12], F + [0, 0, .12], .38, black, 32), rod(F + [0, 0, -.42], F + [0, 0, -.12], .32, zinc, 28))
WO = V(RIGHT, 6.4, Z - .1)
put('water_passage', block((RIGHT - .4, 6.0, Z - .6), (RIGHT, 6.85, Z + .5), cast, .15, 'x'), rod(WO + [-.3, .1, .3], WO + [-.65, .15, .7], .18, cast, 20), rod(WO + [-.3, 0, -.35], WO + [-.7, 0, -.6], .12, cast, 16))
TH = V(.1, 4.55, Z - 1.1)
put('thermostat_housing', block((-.55, 4.75, Z - 1.55), (.0, 5.3, Z - 1.05), cast, .12), tube('tool', [(-.4, 5.0, Z - 1.3), (-.8, 4.95, Z - .9), (-1.0, 4.9, Z - .3)], .18, cast, sides=18))
put('upper_radiator_hose', tube('tool', [WO + [-.5, .13, .5], WO + [-1.0, .3, 1.3], (-1.9, 6.85, 3.9), (-2.0, 6.87, 4.8), (-2.0, 6.88, RZ - .05)], .19, hose, sides=20))
put('lower_radiator_hose', tube('tool', [(-.9, 4.93, Z - .6), (-1.35, 5.2, Z + .4), (-1.5, 5.6, Z + 1.6), (.2, 2.6, 4.2), (1.0, 2.88, RZ - .5), (1.3, 2.88, RZ - .05)][:3] + [(-1.2, 4.2, 4.0), (-.3, 3.0, 4.4), (-.1, 2.88, RZ - .05)], .19, hose, sides=20))
put('heater_hoses', *[tube('tool', [WO + [-.55, 0, -.5], WO + [-1.0 - k, k, -1.3], (-.9 - k * 2, 6.3, -1.9), (-.2 - k * 2, 6.2, -4.1)], .12, hose, sides=16) for k in (0, .16)])
RES = V(-3.95, 0, 4.75)
put('coolant_reservoir', block((-4.4, 4.4, 4.3), (-3.5, 6.75, 5.15), white, .2), block((-4.35, 6.7, 4.35), (-3.7, 7.0, 5.0), white, .2), rod((-4.0, 6.9, 4.68), (-4.0, 7.12, 4.68), .2, white, 24), *[box((-4.42, y, 4.25), (-4.0, y + .04, 4.32), black) for y in (4.95, 6.35)])
put('coolant_reservoir_cap', tube('tool', [(-4.0, 7.1, 4.68), (-4.0, 7.3, 4.68), (-4.0, 7.34, 4.68)], [.26, .26, .2], black, sides=28, bend=False))
put('coolant_reservoir_hose', tube('tool', [(-2.75, 7.12, RZ - .1), (-3.0, 7.2, RZ - .3), (-3.5, 7.25, 4.75), (-3.78, 7.2, 4.68)], .06, hose, sides=12))

# ---- gearbox on the right, driveshafts, starter, mounts
put('transmission', s.loft('tool', [[(x, CRANK_Y + r * math.sin(a) * 1.02, Z - .12 * k + r * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)] for x, r, k in ((RIGHT, 1.45, 0), (-.5, 1.45, 0), (-1.1, 1.2, .5), (-1.6, 1.1, 1), (-2.9, 1.0, 1), (-3.15, .75, 1))], cast), rod((-.6, 3.2, .05), (-2.0, 3.2, .05), .95, cast, 40), *[box((x - .07, 2.95, Z - 1.2), (x, 4.95, Z + .95), cast) for x in (-1.8, -2.3, -2.8)])
TF, TD = V(-3.12, 3.75, Z - .55), V(-2.35, 2.92, Z - .5)
put('transmission_filler_plug', rod(TF + [.1, 0, 0], TF + [-.05, 0, 0], .22, cast, 24), rod(TF + [-.05, 0, 0], TF + [-.09, 0, 0], .17, zinc, 28), s.bolt(TF + [-.09, 0, 0], (-1, 0, 0), .12, .3))
put('transmission_drain_plug', rod(TD + [0, .25, 0], TD + [0, .0, 0], .22, cast, 24), rod(TD, TD - [0, .04, 0], .17, zinc, 28), s.cut(rod(TD - [0, .04, 0], TD - [0, .18, 0], .13, zinc, 24), box(TD + [-.05, -.3, -.05], TD + [.05, -.09, .05], zinc)))
put('gear_linkage', tube('tool', [(-1.7, 4.85, Z - .3), (-1.7, 5.45, Z - .3)], .1, zinc, sides=14), s.beam([(-1.7, 5.4, Z - .3), (-2.2, 5.45, Z - .5)], .12, .06, zinc, 'z'), *[tube('tool', [(-2.2 + k, 5.48, Z - .5), (-2.1 + k, 5.6, -.5), (-1.0 + k, 5.8, -2.4), (-.5 + k, 5.9, -4.1)], .055, black, sides=10) for k in (0, .2)])
put('starter', rod((-.35, 4.55, Z + 1.55), (.55, 4.55, Z + 1.55), .3, black, 28), rod((-.2, 4.95, Z + 1.5), (.35, 4.95, Z + 1.5), .17, zinc, 20))
boot = lambda x0, x1, y0, y1: tube('tool', [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, 0) for t in np.linspace(0, 1, 11)], [.36 - .17 * t + (.04 if i % 2 else 0) for i, t in enumerate(np.linspace(0, 1, 11))], rubber, sides=24, bend=False)
put('driveshafts', rod((-.5, 3.2, 0), (6.2, 3.08, 0), .12, steel, 20), boot(3.4, 4.1, 3.13, 3.12), boot(5.9, 5.2, 3.09, 3.1), rod((-1.9, 3.2, 0), (-6.2, 3.08, 0), .12, steel, 20), boot(-5.9, -5.2, 3.09, 3.1), boot(-2.1, -2.9, 3.19, 3.17))
put('engine_mount_left', block((3.0, 6.55, Z - .5), (4.4, 6.78, Z + .5), cast, .2), rod((4.3, 5.95, Z), (4.3, 6.55, Z), .42, rubber, 28), block((3.8, 5.75, Z - .6), (5.3, 5.95, Z + .6), metal, .2), *[s.nut((3.3, 6.78, Z + k), (0, 1, 0), .1, .12, .1) for k in (-.3, .3)])
put('engine_mount_right', rod((-2.7, 4.85, Z - .2), (-2.7, 5.45, Z - .2), .42, rubber, 28), block((-3.2, 4.65, Z - .7), (-2.2, 4.87, Z + .3), cast, .15), block((-5.2, 5.43, Z - .8), (-2.3, 5.57, Z + .5), metal, .2))

# ---- battery in the right front corner, relay box behind it, brake fluid on the left
B0, B1 = V(-5.5, 5.05, 2.75), V(-3.5, 6.85, 4.02)
post = lambda x: rod((x, 6.92, 3.05), (x, 7.12, 3.05), .09, zinc, 18)
NEG, POS = -5.15, -3.85
put('battery', block(B0, B1, black, .08), block(B0 + [-.03, 1.78, -.03], B1 + [.03, .1, .03], black, .08), post(NEG), post(POS))
put('battery_tray', block((-5.65, 4.9, 2.6), (-3.35, 5.0, 4.15), plastic, .1), box((-5.65, 4.95, 2.6), (-3.35, 5.3, 2.66), plastic), box((-5.65, 4.95, 4.09), (-3.35, 5.3, 4.15), plastic))
put('battery_rods', *[tube('tool', [(-4.5, 5.0, z + d * .2), (-4.5, 4.95, z), (-4.5, 6.2, z), (-4.5, 7.18, z)], .035, zinc, sides=10) for z, d in ((2.55, -1), (4.2, 1))])
put('battery_retainer', box((-4.6, 6.97, 2.45), (-4.4, 7.02, 4.3), zinc), *[box((x, 6.9, 2.45), (x + .04, 7.02, 4.3), zinc) for x in (-4.6, -4.44)])
put('battery_retainer_nuts', *[s.nut((-4.5, 7.02, z), (0, 1, 0), .07, .09, .05) for z in (2.55, 4.2)])
put('battery_negative', block((NEG - .16, 6.98, 2.85), (NEG + .16, 7.08, 3.32), zinc, .08), tube('tool', [(NEG, 7.03, 2.95), (NEG - .3, 7.05, 2.6), (NEG - .55, 6.7, 2.3), (NEG - .65, 6.1, 2.1)], .065, black, sides=12), s.nut((NEG, 7.08, 3.24), (0, 1, 0), .05, .06, .04))
put('battery_positive', block((POS - .16, 6.98, 2.85), (POS + .16, 7.08, 3.32), zinc, .08), tube('tool', [(POS, 7.03, 2.95), (POS + .1, 6.95, 2.4), (-3.75, 6.7, 1.6), (-4.1, 6.9, 1.0), (-4.4, 7.0, .7)], .065, red, sides=12), s.nut((POS, 7.08, 3.24), (0, 1, 0), .05, .06, .04), box((POS - .2, 7.1, 2.8), (POS + .2, 7.24, 3.38), red))
put('relay_box', block((-5.75, 6.6, -.2), (-4.2, 7.5, 1.1), black, .12), block((-5.8, 7.46, -.25), (-4.15, 7.68, 1.15), black, .15))
put('brake_booster', tube('tool', [(3.5, 6.9, -3.75), (3.5, 6.9, -3.55), (3.5, 6.9, -2.95), (3.5, 6.9, -2.75)], [.9, 1.05, 1.0, .6], black, sides=40, bend=False), rod((3.5, 6.9, -2.8), (3.5, 6.9, -1.5), .2, cast, 20))
put('brake_reservoir', block((3.15, 7.15, -2.6), (3.85, 7.85, -1.5), white, .2), tube('tool', [(3.5, 7.83, -1.8), (3.5, 8.0, -1.8), (3.5, 8.03, -1.8)], [.24, .24, .18], black, sides=24, bend=False), *[box((3.85, y, -2.4), (3.865, y + .03, -1.7), black) for y in (7.3, 7.65)])

# ---- the body around it: aprons, strut towers, radiator support, cowl
edge = [(z, float(np.interp(z, [-2, .2, 2, 3.9, 5.6], [7.0, 6.9, 6.6, 6.0, 5.1])) - .55, float(np.interp(z, [-3, -1.5, 1, 3, 5], [8.4, 8.4, 8.2, 7.75, 7.2]))) for z in np.linspace(-3.5, 3.0, 26)]   # ends behind the headlight
wall = [[(x, y, z), (x - .12, y - .25, z), (5.95 if z > 1.2 else 5.45, 6.8 if abs(z) < 3.5 else 6.4, z), (5.9 if z > 1.2 else 5.2, 6.35 if abs(z) < 3.42 else 2.8, z)] for z, x, y in edge]
put('fender_apron', m.add('tool', [m.at(*p) for r in wall for p in r], [(i * 4 + j, i * 4 + j + 1, i * 4 + j + 5, i * 4 + j + 4) for i in range(len(wall) - 1) for j in range(3)], metal), twin=True)
put('strut_tower', tube('tool', [(5.35, 6.3, -.9), (5.35, 7.95, -.9), (5.35, 8.12, -.9)], [.9, .82, .62], metal, sides=40, bend=False), twin=True)
put('strut_mount', rod((5.35, 8.1, -.9), (5.35, 8.22, -.9), .38, rubber, 32), s.nut((5.35, 8.22, -.9), (0, 1, 0), .13, .16, .12), *[s.nut((5.35 + .5 * math.cos(a), 8.11, -.9 + .5 * math.sin(a)), (0, 1, 0), .07, .08, .08) for a in np.radians([90, 210, 330])], twin=True)
bar = [(x, 7.3 - .012 * x * x, 5.85 - .02 * x * x) for x in np.linspace(-4.3, 4.3, 21)]
put('radiator_support', s.loft('tool', [[(x, y + b, z + a) for a, b in ((-.22, -.08), (.3, -.08), (.3, .08), (-.22, .08))] for x, y, z in bar], metal), box((-4.5, 2.35, 5.2), (4.5, 2.65, 5.95), metal), *[box((x - .15, 2.6, 5.35), (x + .15, 7.05, 5.75), metal) for x in (-4.25, 4.25)])
put('hood_latch', box((-.3, 7.38, 5.75), (.3, 7.6, 6.0), black), box((-.06, 7.4, 6.0), (.06, 7.62, 6.14), zinc))
put('hood_hinge', s.beam([(5.8, 8.4, -1.9), (5.8, 8.65, -1.6), (5.8, 8.8, -1.0)], .3, .06, metal, 'x'), rod((5.7, 8.4, -1.9), (5.9, 8.4, -1.9), .1, zinc, 16), twin=True)
put('headlight_connector', *s.plug((4.9, 6.65, 4.7), (0, 0, -1), w=.34, h=.24, length=.32), tube('tool', [(4.9, 6.65, 4.3), (4.85, 6.5, 4.1), (4.85, 6.0, 4.3)], .055, black, sides=10), twin=True)
cowl = [[(x, y - .02 * x * x * .25, z - .012 * x * x) for z, y in ((-1.4, 9.45), (-1.7, 8.95), (-2.1, 8.75), (-3.3, 8.75), (-3.3, 8.6), (-2.0, 8.6), (-1.55, 8.8), (-1.27, 9.4))] for x in np.linspace(-6.3, 6.3, 29)]
put('cowl', s.loft('tool', cowl, black))
put('dash_panel', s.loft('tool', [[(x, y, z) for z, y in ((-4.15, 2.3), (-3.8, 5.0), (-3.8, 7.3), (-3.1, 8.5), (-3.2, 8.5), (-3.9, 7.35), (-3.9, 5.0), (-4.2, 2.3))] for x in (-5.1, 5.1)], metal))

for o in group:
    o.data.name = o.name
s.finish(f'{out}/bay.glb', group)
if '--pictures' in sys.argv:
    for name, eye, look in (('bay_top', (0, 22, 13), (0, 6, 1)), ('bay_front', (-11, 11, 19), (-.5, 5.5, 1)), ('bay_belts', (17, 7, 7), (3, 5, 1.7)), ('bay_rear', (-5, 1.0, -9), (0, 4, .8))):
        m.picture(f'{out}/{name}.png', eye=eye, look=look, size=(900, 600))
