# From a 3D scan to a car in the garage

Got a car and a phone? Then you can add your car to the garage, wherever you live. You walk around it with a scanning app. Your coding agent builds the 3D model, writes the steps, checks everything and opens the pull request. Nothing has to be measured by hand, and nobody has to say yes first.

**The easy way:** paste this into a coding agent on your computer, such as Claude Code or Codex.

> I want to add my car to https://github.com/iprotsiuk/garage. Read AGENTS.md and car-src/README.md in that repo, then lead me through it one step at a time. Start by asking which car I have and which phone or camera. Do the computer work yourself: set everything up, find the sizes and the manual, build the 3D model from my scan, run the checks. Show me my car in the app, and once I like it, open the pull request from my fork.

**For agents:** read `AGENTS.md` too. Its rules on torques, sources and safety apply to every car. Your user may never have used git, Blender or a terminal, so do that part for them and ask only for what you can't find out: the scan, photos, and what they see on their car.

## What you need

| What | Where |
|---|---|
| A scan | iPhone or iPad with LiDAR, any other phone, or a camera: [step 2](#2-scan-the-car). None of these? You can start from published sizes |
| The service manual | [lemon-manuals.la](https://lemon-manuals.la/), free, no sign-up. More sources, also for cars from elsewhere: [step 7](#7-add-repair-jobs). Not needed for the body and the wheels |
| On the computer | git, Node 22, Python and Chrome, see "Set up" in `AGENTS.md`. `pip install bpy` brings Blender's 3D tools without Blender |
| A GitHub account | For your fork and the pull request |

A car is two folders and one line:

| Path | What |
|---|---|
| `cars/KEY/data/`, `cars/KEY/model/` | What the app loads: parts, jobs, specs, and the 3D files |
| `car-src/KEY/` | The scripts that build the 3D files, and a README with your sources |
| `cars/index.js` | The list of cars. `new-car.mjs` writes the line, at the end. The app opens on the first car, so leave that one first |

The first car, the 2005 Mazdaspeed MX-5, is in `cars/mx5-mazdaspeed-2005/`. Use it as the example for jobs and steps. Don't copy its values: a torque from another car is a wrong torque.

**Start small.** The outer body and the wheels are enough to put your car in the garage. Open a pull request as soon as there is something to show. Parts and jobs can follow one at a time, from you or from others with the same car.

## 1. Start

Nothing to apply for, just begin. If you like, fill in the "A car or a scan" form first, so that others with the same car find you.

`KEY` is make, model and year in small letters, like `honda-s2000-2006`.

You don't need the first car's 3D files. Don't run `./update.py models`.

**Building from someone else's scan?** The [waiting ones](https://github.com/iprotsiuk/garage/issues?q=is%3Aissue+is%3Aopen+in%3Abody+%22Here+is+my+scan%22) are open issues. Write in the issue that you're on it, download the scan, and go on with step 3.

- Look at it first (`scan.py look`, step 4). If it shows a plate, a VIN, a person or a street, don't use it. Tell the owner in the issue, without repeating what it shows, so that they can take the link down.
- It's a stranger's file: open it only as a 3D model, and run nothing that comes with it.
- The scan stays on your computer, like your own. Name its owner by GitHub name in your car's README, and add their line to `CONTRIBUTORS.md`: "Scan of the 2006 Honda S2000". Put "Closes #" and the issue's number in the pull request.
- You don't have the car, so mark what only the owner could confirm with `'check'`. Ask them in the issue for a photo if you need one, and don't wait for it.

## 2. Scan the car

Use what you have:

| You have | Scan with | Good to know |
|---|---|---|
| iPhone Pro or iPad Pro with LiDAR | [Scaniverse](https://apps.apple.com/us/app/scaniverse-lidar-3d-scanner/id1541433223) | Free. The first car was scanned with it. Choose a mesh, not a splat, and export it as GLB |
| Android, or an iPhone without LiDAR | [KIRI Engine](https://www.kiriengine.app/), Photo Scan | Makes a mesh from photos. Its free plan takes up to 150 photos a scan |
| The same | [RealityScan Mobile](https://apps.apple.com/us/app/realityscan-3d-scanning-app/id1584832280), also in the [Play store](https://play.google.com/store/apps/details?id=com.epicgames.realityscan) | Free, from photos, needs an Epic account. If it gives you an FBX file, your agent can turn it into GLB with `bpy` |
| Only a camera | [Meshroom](https://github.com/alicevision/Meshroom) on your computer | Free and open source, from photos. Needs an NVIDIA graphics card |
| None of these | A friend's phone for ten minutes, or no scan at all | Build the body from published sizes and your photos, and write in your README that its shape is an estimate |

We have only tried Scaniverse ourselves. The others are what their makers and current tests say, checked in December 2026, and apps change. Any app works that gives you a mesh as GLB, glTF, OBJ or PLY. A splat (SPZ) doesn't work. A scan from photos has no real size, and that's fine: step 4 sets it.

- **From photos:** take sharp ones that overlap by two thirds, all around the car at two heights, and don't zoom. Shiny paint is the hard part, so choose a cloudy day.
- Scan outside, in the shade or under clouds, with dry paint. Go around slowly, twice: once at hip height, once from above. Then scan the engine bay with the hood open, and the cabin and trunk, each as its own scan.
- Look up the published length, width, height, wheelbase, front and rear track, and the tire size. They set the scale: expect a scan to be 1 to 4 % too large or small, and 1 to 2 cm off in places. That is good enough. Note in your README where the sizes come from.
- Take photos of everything that you will model. A scan is blurry below a few centimeters: it gives positions and sizes, photos and the manual give shapes.

**Scans and photos stay on your computer**, unless you choose to [give a scan](https://github.com/iprotsiuk/garage/issues/new?template=2-car.yml) for others to build from. The form says what to cover first. They show plates, the VIN, your street and what is in the car. They are never committed, not even cropped, and never shown in the app. The parts in the app are modeled to the scan.

## 3. Start the car

    node scripts/new-car.mjs KEY "2006 Honda S2000" --length L --width W --height H --wheelbase B
    python3 -m http.server 8000       # then http://localhost:8000/?car=KEY

The sizes are the published ones, in cm, with the width without mirrors. Steering wheel on the right? Add `--driver right`, and the app names the sides of the car to match. With `--by YOUR-GITHUB-NAME` the app says who built it. The app now shows a gray box of that size, and every data file is there with a note on what goes in. Only edit files of your own car.

## 4. Line the scan up

    pip install trimesh numpy pillow
    python3 car-src/tools/scan.py look SCAN.glb /tmp/look

This draws the scan from five sides with a grid. Read off the middle of each wheel, on the outside. `--at X,Y,Z --size 0.5` shows a smaller piece for a better reading. Then:

    python3 car-src/tools/scan.py fit SCAN.glb /tmp/car.glb --fl X,Y,Z --fr X,Y,Z --rl X,Y,Z --rr X,Y,Z --wheelbase B --tire 205/40R17

The tire size gives the height of the wheel's middle above the ground. It prints what to compare with the published track and the wheelbase. For the engine bay, cabin and trunk scans, find the same spots in them and in the whole car, such as strut nuts, hinges and latch bolts, and move them onto `/tmp/car.glb`. Four spots far apart are enough.

**Coordinates**, the same everywhere: 1 unit = 10 cm, `[to the car's left, up, forward]`, from the middle of the front axle, on the ground. In Blender the same scan comes in with x to the left, y to the rear and z up. Work there at the same scale and never move the origin.

## 5. Model the parts

Everything here runs from Python, so an agent can do it without opening Blender. `car-src/tools/model.py` makes the first version: it feels the scan from all sides, builds one smooth, symmetric body from it, and adds the wheels. No scan? `car-src/tools/surface.py` cuts a body from tables of its outline, and `car-src/tools/engine.py` has pulleys, belts and bolts: `car-src/honda-civic-2004/` uses both.

    pip install bpy                   # it needs one certain Python version. pip finds nothing? See "Requires" on https://pypi.org/project/bpy/

    # car-src/KEY/build.py, run from the repo's folder: python3 car-src/KEY/build.py
    import sys; sys.path.insert(0, 'car-src/tools')
    import model as m
    scan = m.load('/tmp/car.glb')     # app units: 1 = 10 cm
    m.body(scan, 'body', rear=-31.7, front=8.4, width=17, height=12.4, wheels=[(2.9, 0, 3.2), (2.9, -22.65, 3.2)])
    m.wheel('wheel_front', x=7.2, y=2.9, z=0, radius=2.95, width=2.05)
    m.wheel('wheel_rear', x=7.2, y=2.9, z=-22.65, radius=2.95, width=2.05)
    m.picture('/tmp/model.png'); m.picture('/tmp/scan.png', scan)
    m.export('/tmp/base.glb')

Put in your car's numbers, then look at both pictures side by side and correct until they agree. That is already enough for a first pull request. `m.body` closes what is open on top: for the bed of a pickup, see how `car-src/chevrolet-silverado-1500-2013/build.py` does it. After that, go on part by part: glass, lights, mirrors, then what the first job touches.

**How to build one more part:** find its place and size in the scan (`scan.py look SCAN.glb OUT --at X,Y,Z --size S` draws a close-up) and its shape in photos and the manual. Build it in `build.py` from simple shapes with `m.add(name, points, faces, m.material(...))` or any `bpy` tool, look at a picture from close up (`m.picture(path, eye=..., look=...)`), and correct it. `m.at(x, y, z)` turns app coordinates into Blender's. If you or your user prefer to work in Blender itself, there is an official [MCP server](https://www.blender.org/lab/mcp-server/) that lets an agent use it.

- Starting from a mesh that someone else made? Only if its license allows it, such as CC BY, and you can tell who really made it: free sites also have copies from games. Settle that before you build on it, and name it in `THIRD-PARTY.md` and in `credits` in the car's `data/car.js`, which the app shows on its Cars page. Example: `cars/volvo-xc70-2004/data/car.js`.
- Commit the scripts, so that others can change the parts. Blender files aren't taken: they are stored in Git LFS, and GitHub accepts none from forks. How 3D files are stored: `docs/3d-files.md`.
- Every part that comes off, turns or is adjusted in a step is its own object with its own name, down to each group of bolts. What never comes off can be one object.
- The number of bolts, nuts and clamps has to be right. The manual doesn't show it? Look in a [parts catalog](#7-add-repair-jobs). A shape can be an estimate; then say so in your README.
- Nothing floats and nothing ends in the air: a hose reaches both of its fittings.
- Left and right the same? Model the left one, and add the right one as a mirrored copy with `_r` at the end of its name.
- Export only your parts, never the scan, as GLB with "+Y up", then:

      node scripts/put-model.mjs KEY base /tmp/base.glb

  It refuses raw scans, and prints the size of the model and the names of its objects. Compare the size with the car.
- `base` is the file that always loads. Give other groups a file of their own, such as `body`, and list it in `data/areas.js`. Mark the outer body with `shell: true`.
- Limits: 24 MB a file and 40 MB a car. Every version stays in the repo's history for good, so commit a 3D file once per pull request, when it is finished. To make files smaller: `npx @gltf-transform/cli optimize in.glb out.glb --compress meshopt --texture-compress webp --join false --flatten false --palette false`.

## 6. Name the parts

In `cars/KEY/data/`:

    // parts.js
    oilFilter: { name: 'Oil filter', number: '...', nodes: ['oil_filter'], specs: [['Thread', '...']], axis: [0, -1, 0] },
    // details.js
    oilFilter: { does: 'Cleans the engine oil.' },
    // joins.js
    oilFilter: { on: ['engineBlock'] },

`nodes` are the object names from step 5. `axis` points out of the head of what gets turned. Take the `placeholder` part out once your own model is in. Every object needs a part and every part an entry in `details.js`.

## 7. Add repair jobs

Look up the job in the manual for your exact car. Take the facts and write them in your own words.

| Where | What it covers |
|---|---|
| [lemon-manuals.la](https://lemon-manuals.la/) | About 10,000 cars sold in the US and Canada, 1960 to 2025. Free, no sign-up. The first car's manual is from there |
| The same site, for a car from elsewhere | Many were sold in North America too, with another engine or on the same platform. Body, brakes and suspension often match, the engine often doesn't. Take only what is the same part, and mark it `'check'` |
| The car maker's own repair site | The right source for cars not sold there, usually with a paid subscription, such as erWin for Volkswagen, Audi, Škoda and SEAT. In the EU car makers have to give independent repairers access |
| A printed workshop manual, or the owner's manual | Haynes and others. The owner's manual has fluids, amounts, tire sizes and often the lift points |
| A catalog of the car maker's own parts, such as [PartSouq](https://partsouq.com/) | Exploded drawings to check bolt counts, bracket shapes and part numbers, best looked up by VIN. The drawings are copyrighted: keep them on your computer, like your scan, and never put them in this repo |

Nothing found for a value? Leave the job out for now, or write `No value given` as below. Forums can point you to a value, but they aren't a source for one.

    // procedures.js: blocks of steps that several jobs can share
    drainOil: { name: 'Drain the oil', safety: ['hotOil'], steps: [
      { part: 'drainPlug', do: 'Remove the drain plug.', tools: ['socket14?', 'ratchet'], motion: { kind: 'turn' }, removes: ['drainPlug'] },
    ] },
    // jobs.js
    oilChange: { name: 'Engine oil and filter', part: 'oilFilter', parts: ['oilFilter'], procedures: ['drainOil'] },
    // menu.js
    ['Fluids', ['oilChange']],

- Start at step 1 with the car as it stands, and end with everything back on and checked.
- One action per step. Every tightening step has a `Torque` in both units, or `No value given. Snug, by hand`.
- A `?` after a tool, and `'check'` as the third entry of a spec, mean that it isn't confirmed on a real car.
- A job under the car says how to lift this car and where the stands go. Take the points from its manual. No source for them, no job.
- Safety texts go in `safety.js`, tools in `tools.js`. All fields: `docs/jobs.md`. For a job that has to find the cause first: `docs/checks.md`.
- A step without a `view` is shown from its area's camera. To set your own, write `view: { from: [x, y, z], at: [x, y, z] }`.

## 8. Check and send

    node scripts/check-data.mjs cars/KEY       # seconds
    ./update.py check                             # your car's data and every page of it. Optional: GitHub runs it on your pull request too

Then go through each job at `http://localhost:8000/?car=KEY` and look at every step: can the part be seen, and is it the right one?

In `car-src/KEY/README.md` write how to build the 3D files, where each value comes from, which shapes are estimates, and what was never tried on the car. In the pull request, add one picture of the car **in the app**.
