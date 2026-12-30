// Oil and coolant. The car stands on its own wheels on two ramps, so no lifting point is needed. Amounts, torques and order follow the workshop manual, the ramps don't.
const ramps = { from: [26, 7, 19], at: [3, 2, -3], wide: true }, below = { from: [-7, -10, 13], at: [0, 2.2, 2.8] }, car = { from: [30, 14, 18], at: [2, 5, -10], wide: true };
const plugView = { from: [-4, -4.2, -5.5], at: [-0.9, 2.9, 0.5] }, filterView = { from: [-5.2, -2.6, 10], at: [-1.25, 4.2, 3.7] }, drainView = { from: [6.4, -3, 1], at: [3.55, 3.2, 5.7] };
const fillerView = { from: [-5.6, 13.6, 5.2], at: [-3.95, 9, 1] }, stickView = { from: [-3, 14, 9], at: [-1.9, 7, 3.4] }, tankView = { from: [-8.6, 13.2, 6.6], at: [-5.2, 8.8, 2] };
const down = [[0, -0.35, 0], [0, -3, 0]], up = [[0, 0.3, 0], [0, 2, 0]], roll = [[0, 0, 2], [0, 0, 7]], chocks = [[-2, 0, 0], [-4, 0, 0]], plugOut = [[0, -0.16, -0.27], [0, -1.4, -2]], filterOut = [[0, -0.1, 0.35], [0, -3, 1.4]], drainOut = [[0, 0, -0.2], [0, -0.8, -1.2]];
const seven = ['Fasteners', '7'], oil = ['Oil', 'SAE 5W-30, Ford WSS-M2C913-B'], mix = ['Coolant', 'Ford WSS-M97B44-D, mixed 50:50 with water'];

export default {
  rampsUp: {
    name: 'Drive onto the ramps', safety: ['rampsOnly', 'rampsLoad'],
    steps: [
      { do: 'Park on hard, level ground with the front wheels straight. Set both ramps square against the front tires.', tools: ['ramps'], stuck: ['If the bumper touches the ramps, use longer, flatter ones.'], view: car, area: 'car' },
      { part: 'ramps', do: 'Have a helper guide you from the side. Drive up slowly until the tires sit against the stops.', tools: ['ramps', 'helper'], stuck: ['If a ramp slides, roll back and start again. Nobody stands in front of the car.'], view: ramps, area: 'car', motion: { kind: 'fit', out: roll }, fits: ['ramps'] },
      { part: 'chockFront', do: 'Set the parking brake, shift into first gear and switch off. Block both rear wheels, in front and behind.', tools: ['chocks'], stuck: ['Push the car hard from the side before you go under it. It must not move.'], view: { from: [-24, 6, -18], at: [-7.6, 2, -26.4] }, area: 'car', motion: { kind: 'fit', out: chocks }, fits: ['chockFront'], was: { chockFront: [-7.7, 0.65, -26.4] } },
    ],
  },
  undershieldOff: {
    name: 'Take the undershield off', safety: ['rampsOnly', 'cold'],
    steps: [
      { part: 'undershieldFasteners', do: 'Turn the fasteners of the undershield counterclockwise and take them out.', tools: ['flat?', 'glasses'], specs: [seven], stuck: ['Hold the undershield up while you take out the last ones.'], view: below, motion: { kind: 'pull', out: down }, removes: ['undershieldFasteners'], was: { undershieldFasteners: [0, 2.03, 2.75] } },
      { part: 'undershield', do: 'Lower the undershield and slide it out.', tools: [], view: below, motion: { kind: 'pull', out: down }, removes: ['undershield'], was: { undershield: [0, 2.01, 2.77] } },
    ],
  },
  changeOil: {
    name: 'Change the oil and the filter', safety: ['rampsOnly', 'coldOil', 'usedOil'], supplies: ['Oil filter', 'Oil drain plug, if the old one or its seal is damaged'],
    steps: [
      { part: 'oilFillerCap', do: 'Open the oil filler cap, so that the oil runs out faster.', tools: [], view: fillerView, motion: { kind: 'pull', out: up }, removes: ['oilFillerCap'], was: { oilFillerCap: [-3.95, 9.07, 0.98] } },
      { part: 'oilDrainPlug', do: 'Put the drain pan under the drain plug. Unscrew the plug and let the oil run out.', tools: ['drainPan', 'sockets', 'ratchet', 'gloves', 'glasses'], stuck: ['Keep your arm out of the way. The oil shoots out backward at first.'], view: plugView, motion: { kind: 'pull', out: plugOut }, removes: ['oilDrainPlug'], was: { oilDrainPlug: [-0.9, 2.89, 0.49] } },
      { do: 'Wipe the plug and look at its thread and seal. Replace it if either is damaged.', tools: ['rags'], view: plugView },
      { part: 'oilDrainPlug', do: 'When the oil only drips, screw the plug in by hand and tighten it.', tools: ['sockets', 'torqueFt'], specs: [['Torque', '21 ft-lb (28 N·m)']], view: plugView, motion: { kind: 'fit', out: plugOut }, fits: ['oilDrainPlug'], was: { oilDrainPlug: [-0.9, 2.89, 0.49] } },
      { part: 'oilFilter', do: 'Move the pan under the oil filter. Unscrew the filter and let it drain.', tools: ['drainPan', 'filterWrench?', 'gloves', 'glasses'], stuck: ['Check that the old seal came off with it. Two seals on top of each other leak.'], view: filterView, motion: { kind: 'pull', out: filterOut }, removes: ['oilFilter'], was: { oilFilter: [-1.25, 4.27, 3.71] } },
      { part: 'oilFilter', do: 'Wipe the seat clean and oil the new seal. Screw the filter on and tighten it as its box says.', tools: ['rags', 'gloves'], specs: [['Torque', 'No value given. Snug, by hand']], view: filterView, motion: { kind: 'fit', out: filterOut }, fits: ['oilFilter'], was: { oilFilter: [-1.25, 4.27, 3.71] } },
    ],
  },
  fillOil: {
    name: 'Fill in new oil', safety: ['running', 'fumes', 'rampsRunning'], supplies: ['4.3 L engine oil, SAE 5W-30, Ford WSS-M2C913-B'],
    steps: [
      { part: 'oilFillerPipe', do: 'Pour in about 4 L of oil. The rest follows when the car stands level.', tools: ['funnel'], specs: [oil, ['In all, with a new filter', '4.3 L']], view: fillerView, was: { oilFillerPipe: [-3.95, 8.65, 0.98] } },
      { part: 'oilFillerCap', do: 'Close the oil filler cap.', tools: [], view: fillerView, motion: { kind: 'fit', out: up }, fits: ['oilFillerCap'], was: { oilFillerCap: [-3.95, 9.07, 0.98] } },
      { do: 'Start the engine. The oil light must go out. Let it idle for a minute, then switch it off.', tools: ['key'], stuck: ['If the light stays on, stop the engine at once.'], view: stickView },
      { part: 'oilFilter', do: 'With the engine off, look at the drain plug and the filter from below. Both must be dry.', tools: ['flashlight'], stuck: ['The exhaust is hot now.'], view: filterView, was: { oilFilter: [-1.25, 4.27, 3.71] } },
    ],
  },
  undershieldOn: {
    name: 'Fit the undershield', safety: ['rampsOnly'],
    steps: [
      { part: 'undershield', do: 'Hold the undershield up in its place.', tools: [], stuck: ['Leave no tool or rag on top of it.'], view: below, motion: { kind: 'fit', out: down }, fits: ['undershield'], was: { undershield: [0, 2.01, 2.77] } },
      { part: 'undershieldFasteners', do: 'Put the fasteners in and turn them clockwise until they hold.', tools: ['flat?'], specs: [seven], view: below, motion: { kind: 'fit', out: down }, fits: ['undershieldFasteners'], was: { undershieldFasteners: [0, 2.03, 2.75] } },
    ],
  },
  rampsDown: {
    name: 'Drive off the ramps', safety: ['rampsOnly'],
    steps: [
      { part: 'chockFront', do: 'Take the chocks and all tools away. Check that nobody is near the car.', tools: [], view: { from: [-24, 6, -18], at: [-7.6, 2, -26.4] }, area: 'car', motion: { kind: 'pull', out: chocks }, removes: ['chockFront'], was: { chockFront: [-7.7, 0.65, -26.4] } },
      { part: 'ramps', do: 'Roll back slowly off the ramps, onto level ground, and switch the engine off.', tools: ['key', 'helper'], view: ramps, area: 'car', motion: { kind: 'pull', out: roll }, removes: ['ramps'] },
    ],
  },
  checkOil: {
    name: 'Check the oil level',
    steps: [
      { part: 'oilDipstick', do: 'Wait 5 minutes with the engine off. Wipe the dipstick, push it in fully and pull it out again.', tools: ['rags'], stuck: ['The car has to stand level.'], view: stickView, was: { oilDipstick: [-0.13, 6.14, 3.46] } },
      { part: 'oilDipstick', do: 'Add a little oil at a time until the level is just below the upper mark.', tools: ['funnel'], specs: [oil], stuck: ['Never go over the upper mark.'], view: stickView, was: { oilDipstick: [-0.13, 6.14, 3.46] } },
      { do: 'Close the hood. Take the old oil and filter to a collection point.', area: 'car', view: car },
    ],
  },
  coolantOpen: {
    name: 'Release the pressure', safety: ['coldCoolant', 'coolant'],
    steps: [
      { part: 'expansionTankCap', do: 'With the engine cold, lay a thick cloth over the cap. Turn it slowly 2 to 3 turns and wait until the hissing stops.', tools: ['towel', 'glasses'], view: tankView, was: { expansionTankCap: [-5.25, 9.13, 1.85] } },
      { part: 'expansionTankCap', do: 'Take the cap off.', tools: [], view: tankView, motion: { kind: 'pull', out: up }, removes: ['expansionTankCap'], was: { expansionTankCap: [-5.25, 9.13, 1.85] } },
    ],
  },
  drainCoolant: {
    name: 'Drain the coolant', safety: ['rampsOnly', 'coolant'], supplies: ['Coolant, Ford WSS-M97B44-D, and distilled water'],
    steps: [
      { part: 'radiatorDrainPlug', do: 'Put the drain pan under the radiator. Open the drain plug and let the coolant run out.', tools: ['drainPan', 'gloves', 'glasses'], stuck: ['Leave the hoses on. Only the plug lets out the right amount.', 'Its place in this picture is an estimate.'], view: drainView, motion: { kind: 'pull', out: drainOut }, removes: ['radiatorDrainPlug'], was: { radiatorDrainPlug: [3.55, 3.2, 5.7] } },
      { part: 'radiatorDrainPlug', do: 'Screw the drain plug back in.', tools: [], specs: [['Torque', 'No value given. Snug, by hand']], stuck: ['The plug is plastic and breaks easily.'], view: drainView, motion: { kind: 'fit', out: drainOut }, fits: ['radiatorDrainPlug'], was: { radiatorDrainPlug: [3.55, 3.2, 5.7] } },
      { part: 'expansionTank', do: 'Fill the expansion tank to the MAX mark, so that the engine isn’t started dry.', tools: ['funnel'], specs: [mix], view: tankView, was: { expansionTank: [-5.25, 8.49, 2.1] } },
      { part: 'expansionTankCap', do: 'Close the cap.', tools: [], view: tankView, motion: { kind: 'fit', out: up }, fits: ['expansionTankCap'], was: { expansionTankCap: [-5.25, 9.13, 1.85] } },
    ],
  },
  fillCoolant: {
    name: 'Fill and bleed the cooling system', safety: ['running', 'fumes', 'coolant', 'coldCoolant'], 
    steps: [
      { do: 'Set the heater to hot and switch its fan off.', tools: ['key'], area: 'cabin' },
      { part: 'expansionTankCap', do: 'Open the cap slowly again, with a cloth over it.', tools: ['towel', 'glasses'], stuck: ['If the engine got warm on the way down, let it cool first.'], view: tankView, motion: { kind: 'pull', out: up }, removes: ['expansionTankCap'], was: { expansionTankCap: [-5.25, 9.13, 1.85] } },
      { part: 'expansionTank', do: 'Fill the expansion tank slowly to 15 mm above the MAX mark.', tools: ['funnel'], specs: [mix, ['System holds', '6.5 L'], ['Protects to', '−13 °F (−25 °C)']], stuck: ['Less goes in than the system holds. Some of the old coolant stays in the engine.'], view: tankView, was: { expansionTank: [-5.25, 8.49, 2.1] } },
      { part: 'expansionTankCap', do: 'Close the cap.', tools: [], view: tankView, motion: { kind: 'fit', out: up }, fits: ['expansionTankCap'], was: { expansionTankCap: [-5.25, 9.13, 1.85] } },
      { part: 'expansionTank', do: 'Start the engine. Hold it at 2,500 rpm for 8 minutes, or until it is warm.', tools: ['key'], stuck: ['If the temperature climbs into the red, switch the engine off and let it cool.'], view: tankView, was: { expansionTank: [-5.25, 8.49, 2.1] } },
      { part: 'expansionTank', do: 'Hold 2,500 rpm for 3 more minutes, then 4,000 rpm for 5 seconds, then 2,500 rpm for 3 minutes. Switch the engine off.', tools: ['key'], view: tankView, was: { expansionTank: [-5.25, 8.49, 2.1] } },
      { part: 'radiator', do: 'Look for leaks at the radiator, its hoses and the drain plug.', tools: ['flashlight'], stuck: ['Touch nothing. The engine is hot.'], view: { from: [-6, 14, 14], at: [-1.5, 6, 5.5] }, was: { radiator: [0, 5.15, 6.09] } },
      { part: 'expansionTank', do: 'Let the engine cool down fully. Open the cap as before, fill up to the MAX mark and close the cap.', tools: ['towel', 'funnel'], specs: [mix], view: tankView, was: { expansionTank: [-5.25, 8.49, 2.1] } },
      { do: 'Close the hood. Take the old coolant to a collection point.', area: 'car', view: car },
    ],
  },
};
