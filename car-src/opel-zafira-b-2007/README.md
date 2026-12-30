# 2007 Opel Zafira B 1.9 CDTI

The seven-seat European MPV of 2005 to 2008, before the facelift, with the steering wheel on the left, the 1.9 CDTI 16V diesel engine (Z19DTH, 110 kW / 150 hp) and the M32 6-speed manual transmission. The outer body, the wheels, a simplified three-row Flex7 cabin, the engine bay under a hood that opens, the front MacPherson suspension, rear torsion beam axle, brakes, and nine jobs: engine oil and filter, coolant, air filter, diesel fuel filter, cabin air filter, glow plugs, front brake pads, battery and changing a wheel. **There is no scan:** the outer sizes are published ones, and the shape between them is an estimate, built to photos. Nothing was measured on a real car.

## Build the 3D files

From the repo's folder, with `pip install bpy` (or with Blender via `blender --background --python ... --`):

    python3 car-src/opel-zafira-b-2007/build.py /tmp/zafira --pictures      # base.glb, body.glb, cabin.glb, cabin_trim.glb, jacking.glb
    python3 car-src/opel-zafira-b-2007/bay.py /tmp/zafira --pictures        # bay.glb
    python3 car-src/opel-zafira-b-2007/chassis.py /tmp/zafira --pictures    # chassis.glb
    node scripts/put-model.mjs opel-zafira-b-2007 base /tmp/zafira/base.glb

and the same for `body`, `cabin`, `cabin_trim`, `jacking`, `bay` and `chassis`. The body is one smooth surface from the tables in `build.py`, cut into panels with `car-src/tools/surface.py`.

## Where the sizes come from

| Size | Value | Source |
|---|---|---|
| Length, width without mirrors, height, wheelbase | 4,467, 1,801, 1,645, 2,703 mm | [auto-data.net](https://www.auto-data.net/en/opel-zafira-b-1.9-cdti-150hp-2142) |
| Track, front and rear | 1,488 and 1,510 mm | auto-data.net |
| Engine bore, stroke, displacement, fuel tank | 82.0 mm, 90.4 mm, 1,910 cc, 58 L | [UltimateSpecs](https://www.ultimatespecs.com/car-specs/Opel/3994/Opel-Zafira-B-19-CDTI-150HP.html) |
| Tires | 205/55R16 | UltimateSpecs (17 in and 18 in wheels were also fitted; check the label on the car) |
| Brake discs, front and rear | 308 mm vented (25 mm new, 22 mm min), 264 mm solid (10 mm new, 8 mm min) | UltimateSpecs and Zafira B workshop data |

## Where the values come from

This car wasn't sold in North America, so it isn't on lemon-manuals.la. Service capacities, torques and procedures come from published Opel/Vauxhall Zafira B (Z19DTH) workshop data and Haynes manual specifications, read in December 2026:

- **Engine oil:** 4.3 L with filter, 5W-30 or 5W-40 meeting GM dexos2 / GM-LL-B-025. Oil drain plug (T45 Torx): 20 N·m (15 ft-lb); cartridge oil filter housing cap: 25 N·m (18 ft-lb). Marked `*` to confirm on the car (some steel/aluminum pan variants specify higher drain plug torque).
- **Coolant:** approx. 6.0–6.5 L silicate-free long-life ethylene glycol coolant (GM Dex-Cool red/orange).
- **Glow plugs:** M9 × 1.0, 8 N·m (71 in-lb; 8–10 N·m max). Remove with a warm engine to reduce the risk of shearing.
- **Brakes:** front caliper guide pin bolts 28 N·m (21 ft-lb), rear guide pin bolts 25 N·m (18 ft-lb), caliper carrier bolts 100 N·m (74 ft-lb), road wheel bolts 110 N·m (81 ft-lb).
- **Lifting:** ramps under the front wheels for oil and coolant; side sill jacking notches for wheel changes; front subframe structural points for jack stands during brake service. All marked `*` to verify on the car before lifting.

## Estimates

- The shape of the body, windows, lamps, grille and bumpers are estimates built to published outer dimensions and reference photos of pre-facelift Zafira B models. No photos are committed to this repo.
- Front and rear overhang split: 890 mm front, 874 mm rear, by eye.
- The engine bay and underside: major component sides follow the LHD Zafira B 1.9 CDTI (Z19DTH) layout (belts and airbox right, M32 gearbox, battery, UEC fuse box and expansion tank left, turbo/exhaust front, common rail and intake rear, fuel filter on bulkhead, rear torsion beam axle). Exact shapes, bracket positions and hose routes are estimates.
- The wheels, three-row Flex7 seats, dashboard and floor are simplified shapes. Badges have no lettering, and there are no license plates.

## Not there yet

- A 3D scan of the car.
- Timing belt and water pump, clutch/dual-mass flywheel, M32 gearbox oil change, rear brakes, brake fluid flush and headlight/front bumper removal.
