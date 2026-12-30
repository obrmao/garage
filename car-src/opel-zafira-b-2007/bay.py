"""Builds the engine bay of the 2007 Opel Zafira B 1.9 CDTI (Z19DTH, 110 kW / 150 hp, M32 6-speed manual). Run from the repo's folder:

    python3 car-src/opel-zafira-b-2007/bay.py OUT_FOLDER [--pictures]
    # or: blender --background --python car-src/opel-zafira-b-2007/bay.py -- OUT_FOLDER [--pictures]

It writes bay.glb. App units: 1 = 10 cm, x to the car's left, y up, z forward, 0 at the middle of the front axle on the ground.
Transverse layout: belts and air filter on the car's right (-x), M32 gearbox, battery, fuse box and expansion tank on the left (+x),
exhaust manifold and turbocharger at the front (+z), common rail and intake manifold at the rear (-z), diesel fuel filter on the rear bulkhead."""
import math
import os
import sys

sys.path[:0] = ['car-src/tools', 'car-src/ram-1500-2023']
import shapes as s  # noqa: E402
import numpy as np  # noqa: E402
from engine import block, bolts, loop, pulley  # noqa: E402

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
m, out = s.m, argv[0]
os.makedirs(out, exist_ok=True)
V, box, rod, tube, lathe, one, both = s.V, s.box, s.rod, s.tube, s.lathe, s.one, s.both
plastic = m.material('engine_plastic', (.03, .03, .033), 0, .55)
iron, cast, zinc, steel, rubber, black = m.material('iron', (.16, .16, .17), .5, .65), s.cast, s.zinc, s.steel, s.rubber, s.black
hose = m.material('hose', (.025, .025, .027), 0, .7)
white = m.material('tank_white', (.74, .75, .7), 0, .5)
yellow = m.material('cap_yellow', (.78, .62, .05), .05, .45)
metal = m.material('body_grey', (.32, .34, .36), .3, .5)
fins = m.material('radiator', (.2, .21, .22), .6, .6)
filter_paper = m.material('filter_paper', (.76, .66, .38), 0, .85)
group = []


def put(name, *pieces, twin=False):
    o = one(name, *pieces)
    group.extend(both(o) if twin else [o])
    return o


# ---- Z19DTH 1.9 CDTI 16V: bore 82.0 mm, stroke 90.4 mm
CRANK_Y, CRANK_Z = 4.3, 1.55
CYL = [-3.35 + .92 * i for i in range(4)]                    # No. 1 at the timing belt (-x), No. 4 at the gearbox (+x)
RIGHT, LEFT = -4.0, .15
DECK, HEAD, LID = 6.5, 7.85, 8.42
Z = CRANK_Z

# ---- cast iron block, twin-cam aluminum head, cam carrier, oil pan, cartridge oil filter
put('engine_block', block((RIGHT, 3.7, Z - 1.3), (LEFT, DECK, Z + 1.3), iron, .28, 'x'),
    *[box((x + .38, 3.85, Z - 1.36), (x + .48, 6.35, Z + 1.36), iron) for x in CYL[:3]])
put('cylinder_head', block((RIGHT, DECK, Z - 1.25), (LEFT, HEAD, Z + 1.25), cast, .12, 'x'))
put('cam_carrier', block((RIGHT + .02, HEAD, Z - 1.2), (LEFT - .02, LID, Z + 1.2), cast, .16, 'x'),
    *bolts([(x, LID, Z + k * 1.08) for x in (-3.75, -2.85, -1.9, -1.0, -.1) for k in (-1, 1)], (0, 1, 0), .055, .2))
# yellow oil filler cap on the left (gearbox) end of the Z19DTH head
FILL = V(-.25, LID, Z - .55)
put('oil_filler_cap', tube('tool', [FILL, FILL + [0, .28, 0], FILL + [0, .34, 0]], [.3, .3, .25], yellow, sides=28, bend=False),
    box(FILL + [-.24, .34, -.045], FILL + [.24, .44, .045], yellow))
put('timing_cover', block((RIGHT - .42, 3.45, Z - 1.28), (RIGHT, LID + .05, Z + 1.28), cast, .35, 'x'),
    *bolts([(RIGHT - .42, y, Z + k * 1.1) for y in (4.3, 5.2, 6.2, 7.2, 8.0) for k in (-1, 1)], (-1, 0, 0), .055, .2))
pan = [(Z - 1.28, 3.7), (Z + 1.28, 3.7), (Z + 1.28, 3.2), (Z + .85, 2.55), (Z - .85, 2.5), (Z - 1.28, 2.95)]
put('oil_pan', s.prism(s.round_off(pan, .2), 'x', RIGHT - .15, LEFT, cast),
    *[box((x - .04, 2.68, Z - 1.32), (x + .04, 3.65, Z + 1.32), cast) for x in np.linspace(-3.7, -.2, 7)])
DRAIN = V(-.85, 2.7, Z - 1.05)
put('oil_drain_plug', s.bolt(DRAIN + [0, -.05, -.05], (0, -.7, -.7), .12, .28))

# cartridge oil filter housing and plastic screw cap (25 Nm)
OF = V(-.4, 4.95, Z - 1.38)
put('oil_filter_housing', rod(OF + [0, -.55, -.25], OF + [0, .25, -.45], .46, cast, 32), block(OF + [-.42, -.45, -.25], OF + [.42, .45, .05], cast, .12, 'z'))
put('oil_filter', rod(OF + [0, -.35, -.3], OF + [0, .35, -.48], .33, filter_paper, 28))
put('oil_filter_cap', rod(OF + [0, .25, -.45], OF + [0, .55, -.52], .47, plastic, 32),
    tube('tool', [OF + [0, .55, -.52], OF + [0, .72, -.56]], .18, plastic, sides=6, bend=False))

# yellow oil dipstick at front-right of the Z19DTH block
dip = [(-3.2, 3.9, Z + 1.35), (-3.15, 5.6, Z + 1.65), (-3.05, 7.25, Z + 1.95), (-3.0, 8.05, Z + 2.08)]
put('oil_dipstick', tube('tool', dip, .055, zinc, sides=10),
    tube('tool', [(-3.0, 8.05, Z + 2.08), (-3.0, 8.28, Z + 2.1)], .1, yellow, sides=14),
    rod((-3.16, 8.36, Z + 2.11), (-2.84, 8.36, Z + 2.11), .06, yellow, 12))

# ---- common rail, 4 injectors, 4 glow plugs (M9x1.0, 8 Nm) & acoustic CDTI engine cover
put('common_rail', rod((-3.55, LID + .28, Z - .85), (-.35, LID + .28, Z - .85), .14, steel, 24),
    *[tube('tool', [(x, LID + .28, Z - .85), (x, LID + .42, Z - .45), (x, LID + .38, Z + .02)], .038, steel, sides=10) for x in CYL])
put('fuel_injectors', *[[rod((x, LID - .05, Z + .02), (x, LID + .45, Z + .02), .11, steel, 18),
                         block((x - .12, LID + .38, Z - .14), (x + .12, LID + .54, Z + .18), black, .05)] for x in CYL])
put('glow_plugs', *[[rod((x + .18, LID - .25, Z + 1.24), (x + .18, LID + .22, Z + 1.38), .055, zinc, 14),
                     tube('tool', [(x + .18, LID + .14, Z + 1.35), (x + .18, LID + .24, Z + 1.39)], .075, zinc, sides=6)] for x in CYL])
put('glow_plug_connectors', *[[rod((x + .18, LID + .22, Z + 1.38), (x + .18, LID + .36, Z + 1.44), .09, black, 16),
                               tube('tool', [(x + .18, LID + .34, Z + 1.44), (x + .18, LID + .38, Z + 1.62)], .045, black, sides=10)] for x in CYL],
    tube('tool', [(CYL[0] + .18, LID + .38, Z + 1.62), *[(x + .18, LID + .38, Z + 1.62) for x in CYL], (.55, LID + .25, Z + 1.35)], .055, black, sides=10))

COVER = 9.08
c_outline = s.round_off([(-4.05, Z - 1.15), (.2, Z - 1.15), (.35, Z + .35), (.15, Z + 1.45), (-3.85, Z + 1.45), (-4.15, Z + .6)], .3, 6)
cover_solid = s.prism(c_outline, 'y', COVER - .2, COVER, plastic)
cap_hole = s.prism(s.circle(FILL[0], FILL[2], .38, 32), 'y', COVER - .4, COVER + .4, plastic)
cover_solid = s.recolor(s.cut(cover_solid, cap_hole), plastic)
ribs = [box((-3.5, COVER - .01, z), (-.8, COVER + .04, z + .08), s.dark) for z in np.linspace(Z - .5, Z + .7, 5)]
put('engine_cover', cover_solid, *ribs)

# ---- rear intake manifold & front exhaust manifold / turbocharger / DPF-cat
put('intake_manifold', block((-3.7, 6.7, Z - 2.05), (-.15, 7.65, Z - 1.25), cast, .2, 'x'),
    *[rod((x, 7.15, Z - 1.65), (x, 7.15, Z - 1.2), .26, cast, 18) for x in CYL],
    rod((-.15, 7.15, Z - 1.75), (.55, 7.15, Z - 1.65), .34, cast, 24))
put('exhaust_manifold', block((-3.7, 6.65, Z + 1.25), (-.25, 7.45, Z + 1.75), iron, .18, 'x'),
    *[rod((x, 7.05, Z + 1.22), (x, 7.05, Z + 1.65), .24, iron, 16) for x in CYL])
put('turbocharger', rod((-2.45, 5.95, Z + 1.95), (-1.55, 5.95, Z + 1.95), .42, iron, 24),
    rod((-1.55, 5.95, Z + 1.95), (-.85, 5.95, Z + 1.95), .48, cast, 24),
    rod((-1.95, 6.55, Z + 1.85), (-1.95, 5.95, Z + 1.95), .26, iron, 20))
put('catalytic_converter', tube('tool', [(-2.45, 5.95, Z + 1.95), (-2.6, 5.3, Z + 2.05), (-2.6, 3.8, Z + 2.0), (-2.4, 2.5, Z + 1.2), (-1.4, 1.8, -1.5), (-.5, 1.75, -4.4)], [.3, .62, .62, .3, .26, .26], s.rust, sides=24, bend=False))
put('exhaust_heat_shield', box((-3.65, 6.4, Z + 2.25), (-.5, 7.6, Z + 2.34), zinc))

# ---- right-side (-x) air filter box, MAF sensor, intake duct & boost hoses (clear of apron & timing cover)
put('air_cleaner', block((-4.95, 5.75, 3.2), (-3.35, 7.45, 5.45), plastic, .22))
put('air_filter', block((-4.8, 7.25, 3.35), (-3.5, 7.72, 5.3), filter_paper, .14))
put('air_cleaner_lid', block((-5.0, 7.45, 3.15), (-3.3, 8.15, 5.5), plastic, .24),
    *[box((-4.72 + k * .32, 8.13, 3.45), (-4.66 + k * .32, 8.19, 5.2), plastic) for k in range(4)])
put('air_cleaner_screws', *bolts([(x, 8.15, z) for x in (-4.88, -3.42) for z in (3.32, 4.32, 5.32)], (0, 1, 0), .055, .2))
put('air_intake_duct', tube('tool', [(-4.15, 6.8, 5.42), (-4.0, 7.2, 5.95), (-2.6, 7.65, 6.1), (-1.2, 7.72, 6.18)], .38, plastic, ry=.22, sides=20))
put('mass_air_flow_sensor', rod((-3.35, 7.8, 3.6), (-2.7, 7.75, 3.2), .38, plastic, 24),
    block((-3.2, 8.15, 3.25), (-2.88, 8.35, 3.58), black, .05))
put('air_flow_connector', s.plug((-3.04, 8.35, 3.42), (0, 1, 0), w=.26, h=.18, length=.24),
    tube('tool', [(-3.04, 8.58, 3.42), (-2.8, 8.65, 2.7), (-2.4, 8.3, 1.5)], .05, black, sides=10))
put('air_outlet_pipe', tube('tool', [(-2.75, 7.75, 3.2), (-2.0, 7.3, 3.3), (-1.35, 6.6, 3.45), (-1.1, 6.05, 3.5)], .34, hose, sides=24))
put('intercooler_hose', tube('tool', [(-1.05, 5.6, 3.55), (-1.4, 4.2, 4.8), (-3.3, 3.6, 5.45), (-3.6, 3.6, 5.85)], .3, hose, sides=20),
    tube('tool', [(3.5, 3.6, 5.85), (3.2, 5.0, 4.8), (2.2, 6.6, 3.4), (1.1, 7.15, 1.2), (.55, 7.15, -.1)], .3, hose, sides=20))

# ---- belts on the car's right (-x)
PX = RIGHT - .68
CR, ALT, TEN, AIR = (CRANK_Y, Z, .72), (6.35, Z - 1.55, .3), (5.9, Z + .35, .34), (4.05, Z + 1.85, .54)
put('crankshaft_pulley', pulley(*CR, PX), s.bolt((PX - .1, CR[0], CR[1]), (-1, 0, 0), .15, .45))
put('alternator', pulley(*ALT, PX), rod((PX + .15, *ALT[:2]), (PX + 1.6, *ALT[:2]), .62, cast, 32), rod((PX + 1.58, *ALT[:2]), (PX + 1.78, *ALT[:2]), .5, black, 28))
put('belt_tensioner', pulley(*TEN, PX, mat=plastic), rod((PX + .1, TEN[0] - .6, TEN[1] - .1), (RIGHT - .4, TEN[0] - .6, TEN[1] - .1), .28, cast, 24), s.bolt((PX - .06, *TEN[:2]), (-1, 0, 0), .1, .2))
put('ac_compressor', pulley(*AIR, PX), rod((PX + .2, *AIR[:2]), (PX + 1.85, *AIR[:2]), .54, cast, 32))
put('accessory_belt', loop([CR, ALT, TEN, AIR], PX))

# ---- cooling stack: radiator, intercooler, A/C condenser, cooling fan, expansion tank
RZ = 6.05
put('radiator', box((-3.5, 3.1, RZ), (3.5, 7.3, RZ + .28), fins),
    block((-3.85, 3.0, RZ - .1), (-3.45, 7.4, RZ + .38), plastic, .1),
    block((3.45, 3.0, RZ - .1), (3.85, 7.4, RZ + .38), plastic, .1),
    *[box((-3.5, y, RZ - .015), (3.5, y + .03, RZ + .295), zinc) for y in np.linspace(3.2, 7.2, 27)])
put('intercooler', box((-3.3, 3.25, RZ + .36), (3.3, 5.15, RZ + .58), fins),
    block((-3.65, 3.2, RZ + .3), (-3.28, 5.2, RZ + .64), plastic, .1),
    block((3.28, 3.2, RZ + .3), (3.65, 5.2, RZ + .64), plastic, .1))
put('ac_condenser', box((-3.35, 3.3, RZ + .66), (3.35, 7.1, RZ + .82), fins),
    *[rod((x, 3.2, RZ + .74), (x, 7.2, RZ + .74), .11, zinc, 16) for x in (-3.4, 3.4)])
put('radiator_drain_plug', rod((-3.65, 3.25, RZ - .1), (-3.65, 3.25, RZ - .3), .13, s.red, 18),
    box((-3.68, 3.12, RZ - .42), (-3.62, 3.38, RZ - .28), s.red))
FAN = V(.2, 5.2, RZ - .3)
plate = s.cut(block((-3.4, 3.2, RZ - .26), (3.4, 7.2, RZ - .12), plastic, .2, 'z'), s.prism(s.circle(FAN[0], FAN[1], 1.75, 56), 'z', 4, 8, plastic))
blades = [s.loft('tool', [[tuple(FAN + V(r * math.cos(a + q), r * math.sin(a + q), z)) for q, z in ((-.12, -.12), (.2, .1), (.2, .14), (-.12, -.08))] for r in (.42, 1.65)], black) for a in np.linspace(0, 2 * math.pi, 7, endpoint=False)]
arms = [s.beam([FAN + [0, 0, -.22], FAN + V(1.78 * math.cos(a), 1.78 * math.sin(a), .1)], .14, .08, plastic, 'z') for a in np.radians([35, 145, 215, 325])]
put('cooling_fan', *blades, rod(FAN + [0, 0, -.14], FAN + [0, 0, .16], .45, black, 32))
put('fan_shroud', s.recolor(plate, plastic), *arms, rod(FAN + [0, 0, -.42], FAN + [0, 0, -.16], .4, plastic, 28))
THERM = V(LEFT, 7.05, Z + .15)
put('thermostat_housing', block((LEFT, 6.7, Z - .3), (LEFT + .45, 7.45, Z + .55), cast, .12, 'x'), rod(THERM + [.35, 0, .2], THERM + [.8, 0, .55], .2, cast, 20))
put('upper_radiator_hose', tube('tool', [THERM + [.65, 0, .4], (1.6, 7.0, 3.2), (3.0, 6.95, 4.8), (3.65, 6.9, 5.6), (3.65, 6.9, 6.05)], .2, hose, sides=20))
put('lower_radiator_hose', tube('tool', [(-3.65, 3.55, 6.05), (-3.6, 3.55, 5.1), (-2.6, 3.9, 4.0), (-1.4, 4.6, 2.7), (LEFT + .15, 5.4, 1.8)], .2, hose, sides=20))
put('heater_hoses', *[tube('tool', [(LEFT + .25, 7.1 + k * .25, Z - .25), (.8 + k, 7.3, -1.6), (.7 + k, 7.2, -4.4)], .13, hose, sides=16) for k in (0, .22)])
# coolant expansion tank on rear-left (+x) near bulkhead
put('expansion_tank', block((2.7, 7.9, -3.55), (4.65, 8.95, -1.85), white, .32),
    block((2.65, 8.38, -3.6), (4.7, 8.46, -1.8), white, .34),
    rod((3.65, 8.9, -2.65), (3.65, 9.08, -2.65), .3, white, 28))
put('expansion_tank_cap', tube('tool', [(3.65, 9.06, -2.65), (3.65, 9.28, -2.65), (3.65, 9.32, -2.65)], [.35, .35, .28], black, sides=28, bend=False))
put('expansion_hoses', tube('tool', [(3.5, 7.95, -2.0), (3.2, 7.4, -.2), (2.4, 6.9, 2.2), (1.3, 6.95, 2.9)], .12, hose, sides=14),
    tube('tool', [(4.35, 8.6, -2.1), (4.45, 8.0, 1.5), (4.0, 7.4, 4.8), (3.65, 7.2, 6.05)], .075, hose, sides=12))

# ---- diesel fuel filter canister on rear bulkhead (hollow UFI cartridge housing, clear of dash panel)
FF = V(-1.45, 7.2, -2.65)
ff_shell = s.recolor(s.cut(rod(FF + [0, -.95, 0], FF + [0, .55, 0], .5, black, 32), rod(FF + [0, -.78, 0], FF + [0, .7, 0], .4, black, 32)), black)
put('fuel_filter_housing', ff_shell, box(FF + [-.5, -.4, -1.25], FF + [.5, .15, -.48], metal))
put('fuel_filter', rod(FF + [0, -.72, 0], FF + [0, .42, 0], .34, filter_paper, 28))
put('fuel_filter_cap', rod(FF + [0, .57, 0], FF + [0, .84, 0], .54, black, 32),
    rod(FF + [-.2, .82, .08], FF + [-.2, 1.04, .08], .09, black, 16),
    rod(FF + [.2, .82, .08], FF + [.2, 1.04, .08], .09, black, 16))
put('fuel_lines', tube('tool', [FF + [-.2, 1.08, .08], FF + [-.2, 1.24, .45], (-1.8, 8.4, -1.2), (-2.1, 8.65, .7)], .065, black, sides=12),
    tube('tool', [FF + [.2, 1.08, .08], FF + [.2, 1.24, -.25], (-.8, 7.2, -3.9)], .065, black, sides=12))

# ---- M32 6-speed gearbox, driveshafts, starter, mounts
put('transmission', s.loft('tool', [[(x, CRANK_Y + r * math.sin(a) * 1.02, Z - .15 * k + r * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)]
                                    for x, r, k in ((LEFT, 1.62, 0), (.45, 1.62, 0), (1.15, 1.32, .5), (1.6, 1.22, 1), (3.3, 1.08, 1), (3.6, .82, 1))], cast),
    rod((.5, 3.35, 0), (2.1, 3.35, 0), 1.0, cast, 40), *[box((x, 3.2, Z - 1.3), (x + .07, 5.5, Z + 1.05), cast) for x in (1.7, 2.2, 2.75)])
put('gear_linkage', tube('tool', [(1.85, 5.35, Z - .3), (1.85, 5.95, Z - .3)], .1, zinc, sides=14),
    *[tube('tool', [(2.3 + k, 5.95, Z - .5), (2.1 + k, 5.95, -.9), (1.0 + k, 5.6, -2.6), (.6 + k, 5.2, -4.4)], .06, black, sides=10) for k in (0, .2)])
put('starter', rod((-.85, 4.75, Z - 1.6), (.15, 4.75, Z - 1.6), .33, black, 28), rod((-.65, 5.2, Z - 1.6), (.05, 5.2, Z - 1.6), .2, zinc, 20))
boot = lambda x0, x1, y0, y1: tube('tool', [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, 0) for t in np.linspace(0, 1, 11)], [.38 - .17 * t + (.04 if i % 2 else 0) for i, t in enumerate(np.linspace(0, 1, 11))], rubber, sides=24, bend=False)
put('driveshafts', rod((2.05, 3.35, 0), (6.2, 3.16, 0), .13, steel, 20), boot(2.25, 3.0, 3.34, 3.3), boot(5.9, 5.2, 3.17, 3.2),
    rod((.55, 3.35, 0), (-6.2, 3.16, 0), .13, steel, 20), boot(-5.9, -5.2, 3.16, 3.18), boot(-3.5, -4.2, 3.24, 3.22))
put('engine_mount_right', block((-5.15, 7.6, Z - .55), (-4.05, 7.85, Z + .55), cast, .2), rod((-4.9, 7.0, Z), (-4.9, 7.6, Z), .48, rubber, 28), block((-5.9, 6.75, Z - .7), (-4.4, 7.0, Z + .7), metal, .2))
put('engine_mount_left', rod((2.4, 5.45, Z - .2), (2.4, 6.0, Z - .2), .45, rubber, 28), block((1.85, 5.25, Z - .75), (2.95, 5.47, Z + .35), cast, .15), block((1.95, 5.98, Z - 1.0), (4.85, 6.12, Z + .6), metal, .2))

# ---- left-side (+x) battery, UEC fuse box, brake booster & reservoir
BX, BZ = 3.6, 1.35
put('battery', block((BX - 1.35, 6.3, BZ - .88), (BX + 1.35, 8.15, BZ + .88), black, .08),
    block((BX - 1.38, 8.1, BZ - .91), (BX + 1.38, 8.24, BZ + .91), black, .08),
    rod((BX + .95, 8.22, BZ - .55), (BX + .95, 8.42, BZ - .55), .09, zinc, 18),
    rod((BX - .95, 8.22, BZ - .55), (BX - .95, 8.42, BZ - .55), .09, zinc, 18))
put('battery_tray', block((BX - 1.55, 6.18, BZ - 1.02), (BX + 1.55, 6.3, BZ + 1.02), plastic, .1))
put('battery_clamp', block((BX - 1.66, 6.3, BZ - .22), (BX - 1.4, 6.62, BZ + .22), zinc, .05))
put('battery_clamp_bolt', *s.bolt((BX - 1.54, 6.62, BZ), (0, 1, 0), .08, .28))
put('battery_negative', block((BX + .78, 8.28, BZ - .75), (BX + 1.12, 8.38, BZ - .35), zinc, .08),
    tube('tool', [(BX + 1.05, 8.33, BZ - .55), (BX + 1.6, 8.2, BZ - .75), (BX + 1.85, 7.3, BZ - 1.0)], .07, black, sides=12),
    s.nut((BX + .95, 8.38, BZ - .42), (0, 1, 0), .05, .06, .04))
red = m.material('cable_red', (.45, .02, .02), 0, .5)
put('battery_positive', block((BX - 1.12, 8.28, BZ - .75), (BX - .78, 8.38, BZ - .35), zinc, .08),
    tube('tool', [(BX - 1.05, 8.33, BZ - .55), (BX - 1.75, 8.1, BZ - .2), (BX - 1.8, 7.4, BZ + .9)], .08, red, sides=12),
    s.nut((BX - .95, 8.38, BZ - .42), (0, 1, 0), .05, .06, .04))
put('battery_clamp_cover', block((BX - 1.18, 8.46, BZ - .82), (BX - .72, 8.52, BZ - .28), s.red, .08),
    *[box((x - .02, 8.3, BZ - .78), (x + .02, 8.5, BZ - .32), s.red) for x in (BX - 1.16, BX - .74)])
put('fuse_box', block((3.7, 7.2, 2.75), (5.35, 8.25, 4.75), black, .12), block((3.65, 8.22, 2.7), (5.4, 8.44, 4.8), black, .15))
put('brake_booster', tube('tool', [(1.45, 7.65, -3.9), (1.45, 7.65, -3.7), (1.45, 7.65, -3.05), (1.45, 7.65, -2.85)], [.95, 1.15, 1.1, .6], black, sides=40, bend=False),
    rod((1.45, 7.65, -2.9), (1.45, 7.65, -1.55), .2, cast, 20))
put('brake_reservoir', block((1.1, 7.9, -2.7), (1.8, 8.65, -1.6), white, .2),
    tube('tool', [(1.45, 8.62, -1.9), (1.45, 8.8, -1.9), (1.45, 8.84, -1.9)], [.24, .24, .18], black, sides=24, bend=False))

# ---- surrounding body structure: aprons, strut towers, radiator support, cowl, bulkhead
edge = [(z, float(np.interp(z, [-1.65, .3, 2.5, 4.65, 6.0, 7.05], [7.45, 7.25, 6.85, 6.2, 5.45, 4.45])) - .55,
         float(np.interp(z, [-3, -1.5, 1, 3, 5, 6.3], [9.0, 9.1, 9.1, 8.8, 8.2, 7.7]))) for z in np.linspace(-3.6, 3.5, 26)]
wall = [[(x, y, z), (x - .12, y - .25, z), (5.35 if z < 3.7 else 5.0, 7.35 if abs(z) < 3.6 else 6.85, z), (5.3 if z < 3.7 else 4.9, 6.65 if abs(z) < 3.55 else 3.0, z)] for z, x, y in edge]
put('fender_apron', m.add('tool', [m.at(*p) for r in wall for p in r], [(i * 4 + j, i * 4 + j + 1, i * 4 + j + 5, i * 4 + j + 4) for i in range(len(wall) - 1) for j in range(3)], metal), twin=True)
put('strut_tower', tube('tool', [(5.75, 6.75, -.35), (5.75, 8.65, -.35), (5.75, 8.85, -.35)], [1.0, .92, .72], metal, sides=40, bend=False), twin=True)
put('strut_mount', rod((5.75, 8.82, -.35), (5.75, 8.96, -.35), .42, rubber, 32), s.nut((5.75, 8.96, -.35), (0, 1, 0), .13, .16, .15),
    *[s.nut((5.75 + .56 * math.cos(a), 8.84, -.35 + .56 * math.sin(a)), (0, 1, 0), .07, .08, .08) for a in np.radians([90, 210, 330])], twin=True)
bar = [(x, 7.72 - .012 * x * x, 6.45 - .02 * x * x) for x in np.linspace(-4.7, 4.7, 21)]
put('radiator_support', s.loft('tool', [[(x, y + b, z + a) for a, b in ((-.42, -.1), (.3, -.1), (.3, .1), (-.42, .1))] for x, y, z in bar], metal),
    box((-4.8, 2.6, 5.85), (4.8, 2.95, 6.6), metal), *[box((x - .15, 2.9, 5.95), (x + .15, 7.5, 6.4), metal) for x in (-4.55, 4.55)])
put('hood_hinge', s.beam([(6.1, 9.1, -1.5), (6.1, 9.4, -1.2), (6.1, 9.6, -.6)], .3, .06, metal, 'x'), rod((6.0, 9.1, -1.5), (6.2, 9.1, -1.5), .1, zinc, 16), twin=True)
put('hood_latch', box((-.35, 7.8, 6.3), (.35, 8.05, 6.55), black), box((-.06, 7.82, 6.55), (.06, 8.08, 6.7), zinc))
cowl = [[(x, y - .02 * x * x * .25, z - .012 * x * x) for z, y in ((-1.15, 10.2), (-1.45, 9.65), (-1.85, 9.45), (-3.1, 9.45), (-3.1, 9.3), (-1.75, 9.3), (-1.3, 9.5), (-1.02, 10.15))] for x in np.linspace(-6.8, 6.8, 29)]
put('cowl', s.loft('tool', cowl, black))
put('dash_panel', s.loft('tool', [[(x, y, z) for z, y in ((-4.3, 2.5), (-3.95, 5.5), (-3.95, 8.0), (-3.1, 9.1), (-3.2, 9.1), (-4.05, 8.05), (-4.05, 5.5), (-4.4, 2.5))] for x in (-5.3, 5.3)], metal))

for o in group:
    o.data.name = o.name
s.finish(f'{out}/bay.glb', group)
if '--pictures' in argv:
    for name, eye, look in (('bay_top', (0, 24, 13), (0, 6.5, 1)), ('bay_front', (-12, 12, 20), (0, 6, 1)), ('bay_belts', (-18, 8, 6), (-3, 5.5, 1.5)), ('bay_rear', (8, 15, -14), (0, 6, 0))):
        m.picture(f'{out}/{name}.png', eye=eye, look=look, size=(900, 600))
