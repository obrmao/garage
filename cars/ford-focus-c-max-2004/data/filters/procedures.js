// Replace the cabin air filter, for cars with the steering wheel on the left. The order follows the workshop manual.
const knees = { from: [4.2, 3.5, -13], at: [3.4, 5.2, -6.8] }, pedalView = { from: [4.6, 6.4, -11.5], at: [2, 4.4, -5.4] }, coverView = { from: [7, 5.4, -11], at: [1.2, 4.1, -6.1] };
const down = [[0, -0.3, -0.2], [0, -1.2, -3]], back = [[0, 0, -0.2], [0, 0, -1.5]], pedal = [[0, 0, -0.4], [0.6, -0.4, -3.2]], side = [[0.3, 0, 0], [1.6, 0, -1.4]], filter = [[1.65, 0, 0], [1.7, 0, -3]];
const three = ['Nuts', '3', 'check'];

export default {
  cabinFilterOut: {
    name: 'Take the old filter out', safety: ['ignitionPedal'],
    steps: [
      { part: 'footwellTrim', do: 'Slide the driver’s seat back. Release the two fasteners of the trim above the pedals and take the trim off.', tools: ['flashlight'], specs: [['Fasteners', '2']], view: knees, seeThrough: ['frontSeat'], motion: { kind: 'pull', out: down }, removes: ['footwellTrim'], was: { footwellTrim: [3.5, 5.19, -6.65] } },
      { part: 'acceleratorNuts', do: 'Unscrew the nuts of the accelerator pedal.', tools: ['sockets', 'ratchet', 'extension'], specs: [three], view: pedalView, seeThrough: ['frontSeat'], motion: { kind: 'pull', out: back }, removes: ['acceleratorNuts'], was: { acceleratorNuts: [1.95, 4.7, -4.92] } },
      { part: 'acceleratorPedal', do: 'Pull the pedal with its bracket off the bulkhead and lay it aside.', tools: [], stuck: ['Its wires stay plugged in. Don’t pull on them.'], view: pedalView, seeThrough: ['frontSeat'], motion: { kind: 'pull', out: pedal }, removes: ['acceleratorPedal'], was: { acceleratorPedal: [1.95, 4.08, -5.57] } },
      { part: 'cabinFilterBolts', do: 'Unscrew the bolts of the filter cover, on the side of the heater housing.', tools: ['sockets', 'ratchet'], view: coverView, motion: { kind: 'pull', out: side }, removes: ['cabinFilterBolts'], was: { cabinFilterBolts: [1.2, 4.02, -6.06] } },
      { part: 'cabinFilterCover', do: 'Lift the cover sideways and pull it out.', tools: [], view: coverView, motion: { kind: 'pull', out: side }, removes: ['cabinFilterCover'], was: { cabinFilterCover: [1.23, 4.02, -6.07] } },
      { part: 'cabinFilter', do: 'Pull the filter out. If it is still the stiff one from the factory, cut it through and take it out in pieces.', tools: ['knife', 'workGloves', 'glasses'], stuck: ['Cut away from yourself and don’t cut into the housing.'], view: coverView, motion: { kind: 'pull', out: filter }, removes: ['cabinFilter'], was: { cabinFilter: [0.05, 4.03, -6.08] } },
    ],
  },
  cabinFilterIn: {
    name: 'Fit the new filter', safety: ['ignitionPedal'], supplies: ['Cabin air filter'],
    steps: [
      { part: 'cabinFilter', do: 'Squeeze the new filter together a little and push it into the housing.', tools: [], stuck: ['An arrow on the filter shows the way the air flows. Fit it as the filter’s box says.'], view: coverView, motion: { kind: 'fit', out: filter }, fits: ['cabinFilter'], was: { cabinFilter: [0.05, 4.03, -6.08] } },
      { part: 'cabinFilterCover', do: 'Put the cover back on the housing.', tools: [], view: coverView, motion: { kind: 'fit', out: side }, fits: ['cabinFilterCover'], was: { cabinFilterCover: [1.23, 4.02, -6.07] } },
      { part: 'cabinFilterBolts', do: 'Screw in the bolts of the cover.', tools: ['sockets', 'ratchet'], specs: [['Torque', 'No value given. Snug, by hand']], stuck: ['If a thread is worn out, use the spare hole next to it.'], view: coverView, motion: { kind: 'fit', out: side }, fits: ['cabinFilterBolts'], was: { cabinFilterBolts: [1.2, 4.02, -6.06] } },
      { part: 'acceleratorPedal', do: 'Set the accelerator pedal back on its studs.', tools: [], view: pedalView, seeThrough: ['frontSeat'], motion: { kind: 'fit', out: pedal }, fits: ['acceleratorPedal'], was: { acceleratorPedal: [1.95, 4.08, -5.57] } },
      { part: 'acceleratorNuts', do: 'Fit the nuts of the pedal and tighten them.', tools: ['sockets', 'extension', 'torqueIn'], specs: [['Torque', '80 in-lb (9 N·m)'], three], view: pedalView, seeThrough: ['frontSeat'], motion: { kind: 'fit', out: back }, fits: ['acceleratorNuts'], was: { acceleratorNuts: [1.95, 4.7, -4.92] } },
      { part: 'footwellTrim', do: 'Fit the trim above the pedals and fasten it.', tools: [], specs: [['Fasteners', '2']], view: knees, seeThrough: ['frontSeat'], motion: { kind: 'fit', out: down }, fits: ['footwellTrim'], was: { footwellTrim: [3.5, 5.19, -6.65] } },
      { part: 'acceleratorPedal', do: 'Press the pedal to the floor by hand and let go. It must come back by itself and touch nothing.', tools: [], stuck: ['Do this before you start the engine.'], view: pedalView, seeThrough: ['frontSeat'], was: { acceleratorPedal: [1.95, 4.08, -5.57] } },
    ],
  },
};
