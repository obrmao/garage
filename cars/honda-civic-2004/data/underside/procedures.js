// Oil, coolant, transmission oil and the belt. Amounts, torques and order come from the manuals for the 1.5 and 1.7 engines of the same family.
const pan = { from: [6.5, -4, -8], at: [2.4, 2.8, 0.7] }, filter = { from: [2.2, -3.6, -7.5], at: [1.35, 3.9, 0.3] }, cap = { from: [4.6, 13, 4.5], at: [3, 7.8, 1.3] }, stick = { from: [4, 13, 10], at: [2.1, 6.6, 3] };
const down = [[0, -0.2, -0.5], [0, -2, -2.4]], up = [[0, 0.3, 0], [0, 2.4, 0]], oil = ['Oil', 'API SJ or better. Viscosity: see the owner’s manual', 'check'], amount = ['With a new filter', '3.7 US qt (3.5 L)', 'check'], shield = 'If your car has a splash shield under the engine, take it off first.';
const corner = { from: [-6, 14, 11], at: [-3, 6.8, 4.6] }, under = { from: [-6, -4, -1], at: [-2.6, 2.9, 5] }, block = { from: [-1.2, -3.8, -6.5], at: [0.35, 4, 0.4] }, reservoir = { from: [-7.5, 12.5, 9.5], at: [-4, 6, 4.7] };
const mix = ['Coolant', 'Honda All Season Type 2, ready mixed', 'check'], drainOut = [[0, 0, -0.2], [0, -1.2, -1.4]], boltOut = [[0, 0, -0.4], [0, -2, -2.4]], lift = [[0.1, 0.6, -0.08], [0.1, 4.5, -0.08]], snug = ['Torque', 'No value given. Snug, by hand'];
const gear = { from: [-10, -5, -4], at: [-2.5, 3.2, 1.2] }, filler = { from: [-6.6, -4.2, 0.2], at: [-3.1, 3.7, 1.1] }, gearDown = [[0, -0.4, 0], [0, -2.6, 0]], gearSide = [[-0.4, 0, 0], [-2.6, 0, 0]], mtf = ['Oil', 'Honda MTF', 'check'];
const belt = { from: [15, 7.5, 9], at: [3.9, 4.2, 2.6] }, bolts = { from: [13, 6.6, 10], at: [3.6, 4.7, 3.4] }, beltOut = [[0.5, 0, 0], [3.5, 0, 0]], through = ['frontApron', 'strutTowers', 'frontSpring', 'frontStrut', 'engineMountLeft'];
const slack = ['New belt', '0.20–0.26 in (5.0–6.5 mm)', 'check'], used = ['Used belt', '0.33–0.43 in (8.5–11.0 mm)', 'check'], push = ['Push with', '22 lb (98 N)', 'check'], torque = (id, view, text) => ({ part: id, view, seeThrough: through, ...text, was: { alternatorBelt: [3.97, 4.04, 2.45], alternatorMountingBolt: [3.26, 5.44, 2.95], alternatorLockBolt: [3.4, 4.14, 3.5], alternatorBracketBolt: [3.36, 4.14, 2.85], alternatorAdjuster: [3.62, 4.14, 3.88] } });

const over = ['frontCrossmember', 'driveshafts'], wheel = ['frontCrossmember', 'driveshafts'];

export default {
  changeOil: {
    name: 'Change the oil and the filter', safety: ['stands', 'coldOil', 'usedOil'], supplies: ['Oil filter', 'Washer for the oil drain plug'],
    steps: [
      { part: 'oilFillerCap', do: 'Open the oil filler cap, so that the oil runs out faster.', tools: [], view: cap, motion: { kind: 'pull', out: up }, removes: ['oilFillerCap'], was: { oilFillerCap: [3, 7.77, 1.25] } },
      { part: 'oilDrainPlug', with: ['oilDrainWasher'], do: 'Put the drain pan under the drain plug. Unscrew the plug and let the oil run out.', tools: ['drainPan', 'sockets', 'ratchet', 'gloves', 'glasses'], stuck: ['Keep your arm out of the way. The oil shoots out at first.', shield], view: pan, motion: { kind: 'pull', out: down }, removes: ['oilDrainPlug', 'oilDrainWasher'], was: { oilDrainPlug: [2.4, 2.55, 0.83] } },
      { part: 'oilDrainPlug', with: ['oilDrainWasher'], do: 'When the oil only drips, put a new washer on the plug. Screw it in by hand and tighten it.', tools: ['sockets', 'torqueFt', 'rags'], specs: [['Torque', '29 ft-lb (39 N·m)', 'check']], stuck: ['Don’t overtighten it. The pan is aluminum.'], view: pan, motion: { kind: 'fit', out: down }, fits: ['oilDrainPlug', 'oilDrainWasher'], was: { oilDrainPlug: [2.4, 2.55, 0.83] } },
      { part: 'oilFilter', do: 'Move the pan under the oil filter. Unscrew the filter.', tools: ['drainPan', 'filterWrench?', 'gloves', 'glasses'], stuck: ['Check that the old seal came off with it. Two seals on top of each other leak.'], view: filter, seeThrough: over, motion: { kind: 'pull', out: down }, removes: ['oilFilter'], was: { oilFilter: [1.35, 3.81, -0.01] } },
      { part: 'oilFilter', do: 'Wipe the seat clean and oil the new seal. Screw the filter on by hand until the seal touches.', tools: ['rags', 'gloves'], stuck: ['Use a filter with a built-in bypass valve.'], specs: [['Torque', 'No value given. Snug, by hand']], view: filter, seeThrough: over, motion: { kind: 'fit', out: down }, fits: ['oilFilter'], was: { oilFilter: [1.35, 3.81, -0.01] } },
      { part: 'oilFilter', do: 'Tighten the filter by the part of a turn printed on it or on its box.', tools: ['filterWrench?', 'torqueFt'], specs: [['Torque', '9 ft-lb (12 N·m): 3/4-turn type', 'check'], ['Torque', '16 ft-lb (22 N·m): 7/8-turn type', 'check']], view: filter, seeThrough: over, was: { oilFilter: [1.35, 3.81, -0.01] } },
    ],
  },
  fillOil: {
    name: 'Fill in new oil', safety: ['running', 'fumes'], supplies: ['3.5 L engine oil'],
    steps: [
      { part: 'valveCover', do: 'Pour in about 3 L of oil.', tools: ['funnel'], specs: [oil, amount], view: cap, was: { valveCover: [1.5, 7.28, 1.7] } },
      { part: 'oilFillerCap', do: 'Close the oil filler cap.', tools: [], view: cap, motion: { kind: 'fit', out: up }, fits: ['oilFillerCap'], was: { oilFillerCap: [3, 7.77, 1.25] } },
      { part: 'oilDipstick', do: 'Wipe the dipstick, push it in fully and pull it out again. Add oil until it reaches the upper mark.', tools: ['rags', 'funnel'], stuck: ['Never go over the upper mark.'], view: stick, was: { oilDipstick: [2.1, 5.95, 3.03] } },
      { do: 'Start the engine. The oil light must go out. Let it run for 3 minutes, then switch it off.', tools: ['key'], stuck: ['If the light stays on, stop the engine at once.'], view: cap },
      { do: 'Look under the car from the side. No oil may drip.', tools: ['flashlight'], stuck: ['If it drips, raise the car again as before and find the leak.'], area: 'car' },
      { part: 'oilDipstick', do: 'Wait a few minutes and check the level again.', tools: ['rags', 'funnel'], view: stick, was: { oilDipstick: [2.1, 5.95, 3.03] } },
      { do: 'Take the old oil and filter to a collection point.', tools: [], area: 'car' },
    ],
  },
  coolantReady: {
    name: 'Before you start', safety: ['coldCoolant'],
    steps: [
      { do: 'Switch the ignition on, set the heater to its hottest and switch the ignition off again.', tools: ['key'], stuck: ['Let the engine cool down for a few hours first.'], area: 'cabin' },
    ],
  },
  drainCoolant: {
    name: 'Drain the coolant', safety: ['stands', 'coldCoolant', 'coolant'], supplies: ['Washer for the block drain bolt', 'Liquid gasket'],
    steps: [
      { part: 'radiatorCap', do: 'With the engine cold, lay a thick cloth over the radiator cap. Turn it slowly, wait until any hissing stops, and take it off.', tools: ['towel', 'glasses'], view: corner, motion: { kind: 'pull', out: up }, removes: ['radiatorCap'], was: { radiatorCap: [-2.7, 7.26, 5.45] } },
      { part: 'radiatorDrainPlug', do: 'Put the drain pan under the radiator. Loosen the drain plug and let the coolant run out.', tools: ['drainPan', 'gloves', 'glasses'], stuck: ['Its place in this picture is an estimate.', shield], view: under, seeThrough: ['frontCrossmember'], motion: { kind: 'pull', out: drainOut }, removes: ['radiatorDrainPlug'], was: { radiatorDrainPlug: [-2.6, 2.86, 5.09] } },
      { part: 'blockDrainBolt', do: 'Move the pan under the rear of the engine. Unscrew the block drain bolt beside the oil filter and let the coolant run out.', tools: ['drainPan', 'sockets', 'ratchet', 'extension'], view: block, seeThrough: over, motion: { kind: 'pull', out: boltOut }, removes: ['blockDrainBolt'], was: { blockDrainBolt: [0.35, 4, 0.56] } },
      { part: 'blockDrainBolt', do: 'Put liquid gasket on the threads and a new washer on the bolt. Screw it in and tighten it.', tools: ['sockets', 'extension', 'torqueFt', 'rags'], specs: [['Torque', '58 ft-lb (78 N·m)', 'check']], view: block, seeThrough: over, motion: { kind: 'fit', out: boltOut }, fits: ['blockDrainBolt'], was: { blockDrainBolt: [0.35, 4, 0.56] } },
      { part: 'radiatorDrainPlug', do: 'Screw the drain plug of the radiator in.', tools: [], specs: [snug], stuck: ['The plug is plastic and breaks easily.'], view: under, seeThrough: ['frontCrossmember'], motion: { kind: 'fit', out: drainOut }, fits: ['radiatorDrainPlug'], was: { radiatorDrainPlug: [-2.6, 2.86, 5.09] } },
    ],
  },
  emptyReservoir: {
    name: 'Empty the reservoir', safety: ['coolant'],
    steps: [
      { part: 'coolantReservoirHose', do: 'Pull the hose off the reservoir.', tools: [], view: reservoir, motion: { kind: 'pull', out: up }, removes: ['coolantReservoirHose'], was: { coolantReservoirHose: [-3.25, 7.19, 4.96] } },
      { part: 'coolantReservoir', with: ['coolantReservoirCap'], do: 'Pull the reservoir up out of its holders. Pour the old coolant out and rinse it.', tools: ['gloves'], view: reservoir, motion: { kind: 'pull', out: lift }, removes: ['coolantReservoir', 'coolantReservoirCap'], was: { coolantReservoir: [-3.96, 5.76, 4.7] } },
      { part: 'coolantReservoir', with: ['coolantReservoirCap'], do: 'Push the reservoir back into its holders.', tools: [], view: reservoir, motion: { kind: 'fit', out: lift }, fits: ['coolantReservoir', 'coolantReservoirCap'], was: { coolantReservoir: [-3.96, 5.76, 4.7] } },
      { part: 'coolantReservoirHose', do: 'Push the hose back on.', tools: [], view: reservoir, motion: { kind: 'fit', out: up }, fits: ['coolantReservoirHose'], was: { coolantReservoirHose: [-3.25, 7.19, 4.96] } },
    ],
  },
  fillCoolant: {
    name: 'Fill in new coolant', safety: ['coolant'], supplies: ['4 L coolant, Honda All Season Type 2'],
    steps: [
      { part: 'coolantReservoir', do: 'Fill the reservoir to the MAX mark and close its cap.', tools: ['funnel'], specs: [mix], view: reservoir, was: { coolantReservoir: [-3.96, 5.76, 4.7] } },
      { part: 'radiator', do: 'Pour coolant slowly into the radiator, up to the base of the filler neck.', tools: ['funnel'], specs: [mix, ['In all, with the reservoir', '4.2 US qt (4.0 L)', 'check']], stuck: ['Don’t add water. This coolant is mixed 50:50 already.'], view: corner, was: { radiator: [0, 4.95, 5.46] } },
      { part: 'radiatorCap', do: 'Set the radiator cap on loosely, so that air can get out.', tools: [], view: corner, motion: { kind: 'fit', out: up }, fits: ['radiatorCap'], was: { radiatorCap: [-2.7, 7.26, 5.45] } },
    ],
  },
  bleedCoolant: {
    name: 'Let the air out', safety: ['running', 'fumes', 'coldCoolant'],
    steps: [
      { do: 'Start the engine and let it warm up until the radiator fan has come on twice. Switch it off.', tools: ['key'], stuck: ['Stay away from the loose cap. Hot coolant can come out.', 'If the temperature climbs into the red, switch the engine off at once.'], view: corner },
      { part: 'radiator', do: 'Let the engine cool down fully. Take the cap off as before and fill the radiator up again.', tools: ['towel', 'funnel'], specs: [mix], view: corner, was: { radiator: [0, 4.95, 5.46] } },
      { part: 'radiatorCap', do: 'Close the radiator cap tightly.', tools: [], view: corner, was: { radiatorCap: [-2.7, 7.26, 5.45] } },
      { do: 'Run the engine again and look for leaks from above and from the side.', tools: ['key', 'flashlight'], view: corner },
      { part: 'coolantReservoir', do: 'With the engine cold, fill the reservoir up to the MAX mark.', tools: ['funnel'], view: reservoir, was: { coolantReservoir: [-3.96, 5.76, 4.7] } },
      { do: 'Enter the radio code. Take the old coolant to a collection point.', tools: [], area: 'cabin' },
    ],
  },
  changeGearboxOil: {
    name: 'Change the transmission oil', safety: ['stands', 'coldOil', 'usedOil'], supplies: ['1.5 L Honda MTF', '2 washers for the transmission plugs'],
    steps: [
      { do: 'Check that the car sits level, front to back and side to side.', tools: ['level'], stuck: ['The filler hole only shows the right level on a level car. Set the stands again if it isn’t.'], area: 'car' },
      { part: 'gearboxFillerPlug', do: 'Unscrew the filler plug first.', tools: ['sockets', 'ratchet', 'gloves', 'glasses'], stuck: ['If it won’t open, don’t drain the oil: you couldn’t fill in new oil.', shield], view: filler, seeThrough: wheel, motion: { kind: 'pull', out: gearSide }, removes: ['gearboxFillerPlug'], was: { gearboxFillerPlug: [-3.13, 3.75, 1.15] } },
      { part: 'gearboxDrainPlug', do: 'Put the drain pan under the drain plug. Unscrew the plug and let the oil run out.', tools: ['drainPan', 'squareDrive?', 'gloves'], stuck: ['It is the lower plug. The place of both in this picture is an estimate.'], view: gear, motion: { kind: 'pull', out: gearDown }, removes: ['gearboxDrainPlug'], was: { gearboxDrainPlug: [-2.35, 2.96, 1.2] } },
      { part: 'gearboxDrainPlug', do: 'Wipe the plug clean. Screw it in with a new washer and tighten it.', tools: ['squareDrive?', 'torqueFt', 'rags'], specs: [['Torque', '29 ft-lb (39 N·m)', 'check']], view: gear, motion: { kind: 'fit', out: gearDown }, fits: ['gearboxDrainPlug'], was: { gearboxDrainPlug: [-2.35, 2.96, 1.2] } },
      { part: 'transmission', do: 'Pump new oil into the filler hole until it starts to run out again.', tools: ['fluidPump', 'drainPan'], specs: [mtf, ['Amount', '1.6 US qt (1.5 L)', 'check']], view: filler, seeThrough: wheel, was: { transmission: [-1.7, 3.81, 1.13] } },
      { part: 'gearboxFillerPlug', do: 'Screw the filler plug in with a new washer and tighten it.', tools: ['sockets', 'torqueFt', 'rags'], specs: [['Torque', '33 ft-lb (44 N·m)', 'check']], view: filler, seeThrough: wheel, motion: { kind: 'fit', out: gearSide }, fits: ['gearboxFillerPlug'], was: { gearboxFillerPlug: [-3.13, 3.75, 1.15] } },
    ],
  },
  checkBelt: {
    name: 'Check the belt', safety: ['cold', 'beltOff'],
    steps: [
      torque('alternatorBelt', belt, { do: 'Look at the belt. Replace it if it is cracked, frayed, shiny or oily.', tools: ['flashlight'], stuck: ['Measure on a cold engine, or 30 minutes after it ran.'] }),
      torque('alternatorBelt', belt, { do: 'Push on the belt halfway between the alternator and the crankshaft pulley, and measure how far it gives.', tools: ['ruler'], specs: [push, used], stuck: ['A belt that has run for more than 5 minutes counts as used.', 'If the belt is good, only turn the adjusting bolt as in “Fit the new belt”.'] }),
    ],
  },
  beltRemove: {
    name: 'Take the belt off', safety: ['stands', 'beltOff', 'cold'],
    steps: [
      torque('alternatorMountingBolt', bolts, { do: 'Loosen the mounting bolt at the top of the alternator.', tools: ['sockets', 'ratchet', 'extension'], stuck: [shield] }),
      torque('alternatorLockBolt', bolts, { seeThrough: [...through, 'alternatorBelt', 'alternator'], do: 'Loosen the lock bolt in the slot of the lower bracket.', tools: ['sockets', 'ratchet'] }),
      torque('alternatorBracketBolt', bolts, { do: 'Loosen the mounting bolt of the lower bracket.', tools: ['sockets', 'ratchet'] }),
      torque('alternatorAdjuster', bolts, { do: 'Unscrew the adjusting bolt until the alternator can swing toward the engine.', tools: ['wrenches'] }),
      torque('alternatorBelt', belt, { do: 'Take the belt off the three pulleys. Compare it with the new one.', tools: ['workGloves'], stuck: ['Length and number of ribs must be the same.'], motion: { kind: 'pull', out: beltOut }, removes: ['alternatorBelt'] }),
    ],
  },
  beltFit: {
    name: 'Fit the new belt', safety: ['stands', 'beltOff'], supplies: ['Alternator and A/C belt'],
    steps: [
      torque('alternatorBelt', belt, { do: 'Lay the belt around the crankshaft, A/C compressor and alternator pulleys.', tools: ['workGloves'], stuck: ['Feel along the pulleys with your hand. Every rib must sit in its groove.'], motion: { kind: 'fit', out: beltOut }, fits: ['alternatorBelt'] }),
      torque('alternatorMountingBolt', bolts, { do: 'Tighten the mounting bolt of the alternator lightly for now.', tools: ['sockets', 'torqueFt'], specs: [['Torque', '14 ft-lb (20 N·m), for now', 'check']] }),
      torque('alternatorAdjuster', bolts, { do: 'Turn the adjusting bolt until the belt gives as much as a new one should.', tools: ['wrenches', 'ruler'], specs: [push, slack], stuck: ['Too tight wears out the bearings of the alternator.'] }),
      torque('alternatorLockBolt', bolts, { seeThrough: [...through, 'alternatorBelt', 'alternator'], do: 'Tighten the lock bolt.', tools: ['sockets', 'torqueFt'], specs: [['Torque', '17 ft-lb (24 N·m)', 'check']] }),
      torque('alternatorMountingBolt', bolts, { do: 'Tighten the mounting bolt of the alternator.', tools: ['sockets', 'torqueFt'], specs: [['Torque', '33 ft-lb (44 N·m)', 'check']] }),
      torque('alternatorBracketBolt', bolts, { do: 'Tighten the mounting bolt of the lower bracket.', tools: ['sockets', 'torqueFt'], specs: [['Torque', '33 ft-lb (44 N·m)', 'check']] }),
    ],
  },
  beltSettle: {
    name: 'Run the belt in', safety: ['running', 'fumes'],
    steps: [
      { do: 'Check that no tool is left at the belt. Start the engine, let it run for 5 minutes and switch it off.', tools: ['key'], stuck: ['The charge warning light must go out.'], view: belt },
      torque('alternatorBelt', belt, { do: 'Let the engine cool for 30 minutes, take the key out and measure the belt again.', tools: ['ruler'], specs: [push, used], stuck: ['If it is outside this range, raise the car and adjust it as before.'] }),
    ],
  },
};
