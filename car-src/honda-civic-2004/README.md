# 2004 Honda Civic 1.6 5-door

The European five-door hatchback of 2001 to 2005, after the 2004 facelift, with the steering wheel on the left, the 1.6 gasoline engine (81 kW) and a 5-speed manual transmission. The outer body, the wheels, a simple cabin, the engine bay under a hood that opens, the suspension, steering and brakes, and ten jobs. **There is no scan:** the outer sizes are published ones, and the shape between them is an estimate, built to photos. Nothing was measured on a real car.

**There was no manual for exactly this car.** It wasn't sold in North America, so it isn't on lemon-manuals.la. The jobs follow the manual of the US Civic of the same year with the 1.7 engine, and Honda manual pages for this Civic generation. What depends on the engine or the transmission is marked `*` in the app: check it against a manual for your car.

## Build the 3D files

From the repo's folder, with `pip install bpy`:

    python3 car-src/honda-civic-2004/build.py /tmp/civic --pictures      # base.glb, body.glb, cabin.glb, cabin_trim.glb, jacking.glb
    python3 car-src/honda-civic-2004/bay.py /tmp/civic --pictures        # bay.glb
    python3 car-src/honda-civic-2004/chassis.py /tmp/civic --pictures    # chassis.glb
    node scripts/put-model.mjs honda-civic-2004 base /tmp/civic/base.glb

and the same for `body`, `cabin`, `cabin_trim`, `jacking`, `bay` and `chassis`. The body is one smooth surface from the tables in `build.py`, cut into panels with `car-src/tools/surface.py`.

## Where the values come from

| What | Source |
|---|---|
| Outer sizes, track, tires, engine size and power, tank, alternator, stabilizer bars, kind of brakes; what the suspension, the intake and the dashboard are like | [Honda's press pack for the 5-door](https://hondanews.eu/eu/en/cars/media/pressreleases/34353/civic-01-5-door) |
| Torques, amounts and order of work for oil, coolant, spark plugs, belt, transmission oil, front brake pads and wheels; jacking brackets and lifting points | [2004 Civic 1.7 SOHC](https://lemon-manuals.la/Honda/2004/Civic%20L4-1.7L%20SOHC/) |
| The hatchback's air cleaner lid, the two cabin air filters, battery, 1.5 engine | [Honda manual pages for this generation](https://www.hondabook.ru/en/Civic/7) |

Read in December 2026.

- **Oil:** the manual lists two kinds of pan. The app shows the values of the VTEC engines, 39 N·m and 3.5 L. The other pan has 44 N·m and 3.2 L.
- **Oil filter:** two kinds, one tightened by 3/4 and one by 7/8 of a turn. The filter's box says which it is.
- **Spark plugs:** no source gives the type for the 1.6, so the job sends people to the owner's manual.
- **Battery:** the manual gives no torques. The press pack lists 36 and 45 Ah, for different versions.
- **Power steering:** electric, so there is no belt, pump or fluid for it, other than on the US car.

## Estimates

- The shape of the body, the windows and the lamps, by photos on Wikimedia Commons. None of them is in the repo.
- The engine bay and the underside: what is there and which side it is on follow the sources. Sizes, shapes and exact places are by eye, and so is the size of the brake discs.
- The jacking brackets and the lifting points are placed after the drawings of the US sedan. The jobs tell people to look for them on their own car.
- Our own choices, not the manual's: the first 3 L of oil, the check for leaks from the side, opening the filler plug of the transmission before the drain plug.
- The wheels, the cabin and the floor are plain shapes. Badges have no lettering, and there are no license plates.

## Not there yet

- A scan, and a manual for the 1.6.
- Headlight bulbs: the type for this car isn't confirmed, and the headlight comes out only after the bumper.
- Brake fluid, rear brakes, clutch, timing belt and suspension.
