# 2004 Ford Focus C-Max 1.8

The five-door C-Max of 2003 to 2007, before the facelift, with the steering wheel on the left. With the 1.8 gasoline engine (Duratec-HE, 88 kW) and a manual transmission. So far the outer body, the wheels, a simple cabin, the engine bay under a hood that opens, the suspension, steering and brakes, and eight jobs: oil, coolant, air cleaner, cabin air filter, spark plugs, battery, headlight and changing a wheel. **There is no scan:** the outer sizes are published ones, and the shape between them is an estimate, built to photos. Nothing was measured on a real car.

## Build the 3D files

From the repo's folder, with `pip install bpy`:

    python3 car-src/ford-focus-c-max-2004/build.py /tmp/cmax --pictures      # base.glb, body.glb, cabin.glb, cabin_trim.glb, jacking.glb
    python3 car-src/ford-focus-c-max-2004/bay.py /tmp/cmax --pictures        # bay.glb
    python3 car-src/ford-focus-c-max-2004/chassis.py /tmp/cmax --pictures    # chassis.glb
    node scripts/put-model.mjs ford-focus-c-max-2004 base /tmp/cmax/base.glb

and the same for `body`, `cabin`, `cabin_trim`, `jacking`, `bay` and `chassis`. The scripts use the shape tools in `car-src/ram-1500-2023/shapes.py`.

The body is one smooth surface, made from the tables `TOP`, `SIDE`, `FRONT` and `BACK`. Every panel, window and lamp is cut out of it along lines drawn from the side, from above, from the front or from behind. To correct the shape, change a table: all panels follow.

## Where the sizes come from

| Size | Value | Source |
|---|---|---|
| Length, wheelbase, height | 4,333, 2,640, 1,595 mm | [Parkers](https://www.parkers.co.uk/ford/focus-c-max/estate-2003/18-ff-lx-5d/specs/) and [auto-data.net](https://www.auto-data.net/en/ford-focus-c-max-i-1.8-16v-120hp-17964) |
| Width without and with mirrors | 1,825 and 2,022 mm | auto-data.net. Parkers gives the one with mirrors |
| Track, front and rear | 1,535 and 1,531 mm | auto-data.net |
| Tires | 205/55R16 | Not confirmed, marked `*`. Other sizes were sold. Go by the label on the car |

## Where the values come from

The [C-Max workshop manual from 06/2003](https://workshop-manuals.com/ford/c-max_2003.75_06.2003/), read in December 2026:

| What | Section |
|---|---|
| Engine: size, bore, stroke, valve clearance, oil and its amount, most torques | 303-01C, Specifications |
| Spark plugs and coils: torques, order of work | 303-07B. It prints 12 N·m as 10 lb-ft for the plugs, 303-01C as 9 lb-ft. 9 is the right conversion |
| Which belt drives what, how the tensioner turns | 303-05, 1.8L Duratec-HE |
| Coolant, its amount, the pressure of the cap | 303-03C, Specifications |
| Battery: type, nuts, tray bolts, order of work | 414-01, Specifications, Battery, Battery Disconnect and Connect |
| Setting the power windows after the battery was off | 501-11, Door Window Motor Initialization |
| Wheel nut torques, by the kind of nut, and the order; blocking the opposite wheel; the spare's size | 204-04, Wheel and Tire; 100-02, Jacking |
| Belt tensioner bolt | 303-01C says 18 N·m, 303-05 says 25 N·m. The app shows the first, marked `*` |
| Oil drain plug; the undershield's fasteners and the way they turn | 303-01C, Specifications; 414-01, Battery cables |
| Coolant: draining, filling and bleeding | 303-03C, Cooling System Draining, Filling and Bleeding |
| Cabin air filter, for steering on the left; accelerator pedal nuts | 412-01A |
| Headlight: order of work, screw | 417-01, Headlamp Assembly |
| Front and rear suspension, steering: what is there and the torques | 204-01, 204-02, 211 |
| Brakes: disc sizes, wear limits, torques | 206-03, 206-04. For the front anchor plate 206-03 says 120 N·m and 204-01 says 115. The app shows the first, marked `*` |
| Engine cover, oil filler pipe, hood latch | 303-01C, Intake Manifold |
| Air cleaner | 303-12, 1.8L Duratec-HE |

The workshop manual sends people to the owner's handbook for the car's jack. That an indentation in the sill marks each jacking point comes from the [2008 C-Max handbook](https://www.carmanualsonline.info/ford-c-max-2008-1-g-owners-manual/?srch=jacking+points), the same body after the facelift. Only the line quoted in a search result was read, because the site refuses automated reading, so it is marked `*`. The order of work and the speed limit of the spare follow the [Focus handbook](https://www.ffguide.net/changing_a_road_wheel-211.html).

The manual gives no type or gap for the spark plugs, so the job sends people to the owner's manual.

**Ramps instead of stands.** The manual's page on lifting points came out empty, and owners' forums disagree. So the oil and coolant jobs put the front wheels on ramps, where the car stands on its own wheels. That is our choice, not the manual's. So are filling some coolant in before the car drives off them, the pan under the filter, the first 4 L of oil and the check for leaks. The manual gives no torque for the oil filter or the radiator drain plug.

## Estimates

- The suspension, the steering, the brakes, the exhaust and the fuel tank: what is there follows the manual, only the brake discs have published sizes. The undershield has the fasteners of the manual's drawing, its shape is by eye.
- The radiator drain plug, the headlight's screw, clips and plug, the pedals, the heater housing, and the number of bolts on the filter cover and of nuts on the accelerator pedal.

- The engine bay: only bore and stroke are published sizes. What is there and which side it is on follow the manual. The sizes, shapes and exact places are by eye, and so are the places of the fuse box, the battery, the brake booster, the starter, the oil filter and the shift cables.
- The battery's covers, its hold-down, the panel in front of its tray and the bracket, ring and hoses of the air cleaner: the manual names them, but their shapes and places are by eye. So is the way the battery comes out, forward from under the cowl, and that the plug of the mass air flow sensor comes off first.
- The places of the jacking marks on the sill, and the look of the jack. The job tells people to go by the mark on their own car.
- The engine cover comes off by hand: the manual shows only an arrow that points up.

- How the length splits into front and rear overhang: by eye.
- The shape of the body, the windows, the lamps, the grille and the bumpers follow photos on Wikimedia Commons of cars from 2005 and of the same shape: [front](https://commons.wikimedia.org/wiki/File:2005_Ford_Focus_C-Max_Ghia_2.0_Front.jpg), [rear](https://commons.wikimedia.org/wiki/File:2005_Ford_Focus_C-Max_Ghia_2.0_Rear.jpg), [side](https://commons.wikimedia.org/wiki/File:Ford_Focus_C-MAX_silver_side_view.jpg). None of them is in the repo.
- The wheels have ten plain spokes. The real ones differ by trim.
- The cabin and the floor are plain shapes that fill the space. They are not modeled after the car.
- Badges have no lettering, and there are no license plates.

## Not there yet

- A scan.
- Brake pads and discs, brake fluid, suspension: the manual has the steps and torques, but the car has to stand on stands, and there is no source for where those go.
- The A/C belt can be used only once and is stretched on from below with a special tool.
- Bulbs: the manual covers only cars with xenon headlights. It has no steps for the wiper blades.
- This C-Max wasn't sold in North America, so it isn't on lemon-manuals.la.
