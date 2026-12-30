// Engine oil and coolant service on front ramps. Values from Zafira B Z19DTH workshop data; marked check where not verified on the car.
const ramps = { from: [26, 7, 19], at: [3, 2, -3], wide: true }, below = { from: [-7, -10, 13], at: [0, 2.2, 2.8] }, car = { from: [31, 14, 19], at: [2, 5, -11], wide: true };
const plugView = { from: [-4, -4.5, -5.5], at: [-0.85, 2.7, 0.5] }, filterView = { from: [-4.5, 11.5, -7.5], at: [-0.4, 5.2, 0.0] };
const drainView = { from: [-6.8, -3, 1.5], at: [-3.65, 3.25, 5.8] };
const fillerView = { from: [2.8, 13.5, 5.2], at: [-0.25, 8.6, 1.0] }, stickView = { from: [-5.5, 13.5, 8.8], at: [-3.0, 7.6, 3.6] };
const tankView = { from: [7.8, 13.5, 3.5], at: [3.65, 8.7, -2.65] };
const down = [[0, -0.35, 0], [0, -3, 0]], up = [[0, 0.35, 0], [0, 2.2, 0]], roll = [[0, 0, 2], [0, 0, 7]], chocks = [[-2, 0, 0], [-4, 0, 0]];
const plugOut = [[0, -0.2, -0.2], [0, -1.6, -1.6]], filterOut = [[0, 0.35, -0.15], [0, 2.6, -0.8]], drainOut = [[0, 0, -0.2], [0, -0.8, -1.2]];
const six = ['Fasteners', '6', 'check'], oilSpec = ['Oil', 'SAE 5W-30 or 5W-40, GM dexos2 / GM-LL-B-025', 'check'], mix = ['Coolant', 'Silicate-free red/orange (GM Dex-Cool), 50:50 with distilled water', 'check'];

export default {
  rampsUp: {
    name: 'Drive onto the ramps', safety: ['rampsOnly', 'rampsLoad'],
    steps: [
      { do: 'Park on hard, level ground with the front wheels straight. Set both ramps square against the front tires.', tools: ['ramps'], stuck: ['If the lower bumper touches the ramps, use longer, flatter ones.'], view: car, area: 'car' },
      { part: 'ramps', do: 'Have a helper guide you from the side. Drive up slowly until the front tires sit against the stops.', tools: ['ramps', 'helper'], stuck: ['If a ramp slides, roll back and start again. Nobody stands in front of the car.'], view: ramps, area: 'car', motion: { kind: 'fit', out: roll }, fits: ['ramps'] },
      { part: 'chockFront', do: 'Set the parking brake, shift into first gear and switch off. Block both rear wheels, in front and behind.', tools: ['chocks'], stuck: ['Push the car firmly from the side before going under it. It must not move.'], view: { from: [-24, 6, -19], at: [-7.5, 2, -27.0] }, area: 'car', motion: { kind: 'fit', out: chocks }, fits: ['chockFront'], was: { chockFront: [-7.6, 0.65, -27.03] } },
    ],
  },
  undershieldOff: {
    name: 'Take the undershield off', safety: ['rampsOnly', 'cold'],
    steps: [
      { part: 'undershieldFasteners', do: 'Remove the fasteners holding the engine undershield.', tools: ['torx30?', 'ratchet', 'glasses'], specs: [six], stuck: ['Support the undershield with one hand while taking out the last fasteners.'], view: below, motion: { kind: 'pull', out: down }, removes: ['undershieldFasteners'], was: { undershieldFasteners: [0, 2.01, 2.8] } },
      { part: 'undershield', do: 'Lower the undershield and slide it out from under the car.', tools: [], view: below, motion: { kind: 'pull', out: down }, removes: ['undershield'], was: { undershield: [0, 2.01, 2.82] } },
    ],
  },
  changeOil: {
    name: 'Drain the oil and swap the filter cartridge', safety: ['rampsOnly', 'coldOil', 'usedOil'], supplies: ['Oil filter cartridge with new O-ring', 'New drain plug sealing washer'],
    steps: [
      { part: 'oilFillerCap', do: 'Unscrew the yellow oil filler cap so the old oil drains cleanly.', tools: [], view: fillerView, motion: { kind: 'pull', out: up }, removes: ['oilFillerCap'], was: { oilFillerCap: [-0.25, 8.64, 1] } },
      { part: 'oilDrainPlug', do: 'Set the pan underneath, unscrew the T45 plug and drain the oil.', tools: ['drainPan', 'torx45?', 'ratchet', 'gloves', 'glasses'], stuck: ['Keep clear as the oil streams out.'], view: plugView, motion: { kind: 'pull', out: plugOut }, removes: ['oilDrainPlug'], was: { oilDrainPlug: [-0.85, 2.69, 0.49] } },
      { do: 'Clean the drain plug and fit a new sealing washer.', tools: ['rags'], view: plugView },
      { part: 'oilDrainPlug', do: 'Once the oil slows to a drip, thread the drain plug in by hand and tighten it.', tools: ['torx45?', 'torqueFt'], specs: [['Torque', '15 ft-lb (20 N·m)', 'check']], view: plugView, motion: { kind: 'fit', out: plugOut }, fits: ['oilDrainPlug'], was: { oilDrainPlug: [-0.85, 2.69, 0.49] } },
      { part: 'oilFilterCap', do: 'Pack rags below the filter housing and unscrew the cap.', tools: ['socket27?', 'extension', 'ratchet', 'rags'], view: filterView, seeThrough: ['intakeManifold', 'dashPanel'], motion: { kind: 'pull', out: filterOut }, removes: ['oilFilterCap'], was: { oilFilterCap: [-0.4, 5.4, -0.31] } },
      { part: 'oilFilter', do: 'Pull the old filter cartridge out and remove the old rubber O-ring from the cap.', tools: ['gloves', 'rags'], view: filterView, seeThrough: ['intakeManifold', 'dashPanel'], motion: { kind: 'pull', out: filterOut }, removes: ['oilFilter'], was: { oilFilter: [-0.4, 4.95, -0.22] } },
      { part: 'oilFilter', do: 'Lubricate the new O-ring with fresh engine oil, fit it on the cap and press the new cartridge into place.', tools: ['gloves'], view: filterView, seeThrough: ['intakeManifold', 'dashPanel'], motion: { kind: 'fit', out: filterOut }, fits: ['oilFilter'], was: { oilFilter: [-0.4, 4.95, -0.22] } },
      { part: 'oilFilterCap', do: 'Thread the filter housing cap in by hand and torque it.', tools: ['socket27?', 'extension', 'torqueFt'], specs: [['Torque', '18 ft-lb (25 N·m)', 'check']], stuck: ['Do not over-tighten the plastic cap.'], view: filterView, seeThrough: ['intakeManifold', 'dashPanel'], motion: { kind: 'fit', out: filterOut }, fits: ['oilFilterCap'], was: { oilFilterCap: [-0.4, 5.4, -0.31] } },
    ],
  },
  fillOil: {
    name: 'Fill with new engine oil', safety: ['running', 'fumes', 'rampsRunning'], supplies: ['4.3 L engine oil, SAE 5W-30 or 5W-40, GM dexos2 / GM-LL-B-025'],
    steps: [
      { part: 'camCarrier', do: 'Pour in 4.0 L of fresh oil through the filler opening. Top up the last 0.3 L once the car is level.', tools: ['funnel'], specs: [oilSpec, ['Total capacity with filter', '4.3 L', 'check']], view: fillerView, was: { camCarrier: [-1.93, 8.17, 1.55] } },
      { part: 'oilFillerCap', do: 'Screw the yellow oil filler cap back on snugly.', tools: [], view: fillerView, motion: { kind: 'fit', out: up }, fits: ['oilFillerCap'], was: { oilFillerCap: [-0.25, 8.64, 1] } },
      { do: 'Start the engine and watch that the oil pressure light goes out. Idle for one minute, then switch off.', tools: ['key'], stuck: ['If the warning light stays on after a few seconds, stop the engine at once.'], view: stickView },
      { part: 'oilDrainPlug', do: 'With the engine off, check the drain plug and filter housing for any leaks.', tools: ['flashlight'], view: plugView, was: { oilDrainPlug: [-0.85, 2.69, 0.49] } },
    ],
  },
  undershieldOn: {
    name: 'Refit the undershield', safety: ['rampsOnly'],
    steps: [
      { part: 'undershield', do: 'Lift the undershield back into place.', tools: [], stuck: ['Check that no tool or rag was left on top of it.'], view: below, motion: { kind: 'fit', out: down }, fits: ['undershield'], was: { undershield: [0, 2.01, 2.82] } },
      { part: 'undershieldFasteners', do: 'Fit and tighten the undershield fasteners.', tools: ['torx30?', 'ratchet'], specs: [six, ['Torque', 'No value given. Snug, by hand']], view: below, motion: { kind: 'fit', out: down }, fits: ['undershieldFasteners'], was: { undershieldFasteners: [0, 2.01, 2.8] } },
    ],
  },
  rampsDown: {
    name: 'Drive off the ramps', safety: ['rampsOnly'],
    steps: [
      { part: 'chockFront', do: 'Remove the wheel chocks and clear all tools from around the car.', tools: [], view: { from: [-24, 6, -19], at: [-7.5, 2, -27.0] }, area: 'car', motion: { kind: 'pull', out: chocks }, removes: ['chockFront'], was: { chockFront: [-7.6, 0.65, -27.03] } },
      { part: 'ramps', do: 'Have a helper watch as you roll slowly backward off the ramps onto level ground, then switch off.', tools: ['key', 'helper'], view: ramps, area: 'car', motion: { kind: 'pull', out: roll }, removes: ['ramps'] },
    ],
  },
  checkOil: {
    name: 'Check the oil level',
    steps: [
      { part: 'oilDipstick', do: 'Wait 5 minutes on level ground. Pull the yellow dipstick, wipe it, insert it fully and check the level.', tools: ['rags'], view: stickView, was: { oilDipstick: [-3.05, 6.16, 3.3] } },
      { part: 'oilDipstick', do: 'Add small amounts of oil until the level sits just below the upper mark.', tools: ['funnel'], specs: [oilSpec], stuck: ['Never overfill a diesel engine above MAX.'], view: stickView, was: { oilDipstick: [-3.05, 6.16, 3.3] } },
      { do: 'Close the hood and take the used oil and filter to a recycling point.', area: 'car', view: car },
    ],
  },
  coolantOpen: {
    name: 'Release cooling system pressure', safety: ['coldCoolant', 'coolant'],
    steps: [
      { part: 'expansionTankCap', do: 'With the engine cold, lay a thick towel over the expansion tank cap and turn it slowly to vent any pressure.', tools: ['towel', 'glasses'], view: tankView, was: { expansionTankCap: [3.65, 9.19, -2.65] } },
      { part: 'expansionTankCap', do: 'Unscrew and remove the expansion tank cap.', tools: [], view: tankView, motion: { kind: 'pull', out: up }, removes: ['expansionTankCap'], was: { expansionTankCap: [3.65, 9.19, -2.65] } },
    ],
  },
  drainCoolant: {
    name: 'Drain the coolant', safety: ['rampsOnly', 'coolant'], supplies: ['6.5 L silicate-free long-life coolant mix (GM Dex-Cool 50:50)'],
    steps: [
      { part: 'radiatorDrainPlug', do: 'Place the drain pan under the lower-right corner of the radiator. Open the drain plug and let the coolant drain.', tools: ['drainPan', 'gloves', 'glasses'], stuck: ['The plug’s exact position on the tank is an estimate; check the lower corner of your radiator.'], view: drainView, motion: { kind: 'pull', out: drainOut }, removes: ['radiatorDrainPlug'], was: { radiatorDrainPlug: [-3.65, 3.25, 5.79] } },
      { part: 'radiatorDrainPlug', do: 'Close the radiator drain plug.', tools: [], specs: [['Torque', 'No value given. Snug, by hand']], stuck: ['It is plastic and snaps easily if forced.'], view: drainView, motion: { kind: 'fit', out: drainOut }, fits: ['radiatorDrainPlug'], was: { radiatorDrainPlug: [-3.65, 3.25, 5.79] } },
      { part: 'expansionTank', do: 'Fill the expansion tank to the KALT/COLD mark so the engine does not start dry when backing off the ramps.', tools: ['funnel'], specs: [mix], view: tankView, was: { expansionTank: [3.67, 8.49, -2.7] } },
      { part: 'expansionTankCap', do: 'Screw the expansion tank cap back on.', tools: [], view: tankView, motion: { kind: 'fit', out: up }, fits: ['expansionTankCap'], was: { expansionTankCap: [3.65, 9.19, -2.65] } },
    ],
  },
  fillCoolant: {
    name: 'Fill and bleed the cooling system', safety: ['running', 'fumes', 'coolant', 'coldCoolant'],
    steps: [
      { do: 'Set the cabin heater to maximum heat.', tools: ['key'], area: 'cabin' },
      { part: 'expansionTankCap', do: 'Confirm the engine is cool, then remove the expansion tank cap.', tools: ['towel', 'glasses'], view: tankView, motion: { kind: 'pull', out: up }, removes: ['expansionTankCap'], was: { expansionTankCap: [3.65, 9.19, -2.65] } },
      { part: 'expansionTank', do: 'Fill slowly to the KALT/COLD mark on the tank.', tools: ['funnel'], specs: [mix, ['Total capacity', '6.0–6.5 L', 'check']], stuck: ['Not all of the old coolant drains out, so add slowly.'], view: tankView, was: { expansionTank: [3.67, 8.49, -2.7] } },
      { part: 'expansionTankCap', do: 'Screw the expansion tank cap on firmly.', tools: [], view: tankView, motion: { kind: 'fit', out: up }, fits: ['expansionTankCap'], was: { expansionTankCap: [3.65, 9.19, -2.65] } },
      { part: 'expansionTank', do: 'Start the engine and idle until warm and the cooling fan cycles on, watching the temperature gauge.', tools: ['key'], stuck: ['If the temperature rises toward red, switch off immediately and let it cool.'], view: tankView, was: { expansionTank: [3.67, 8.49, -2.7] } },
      { part: 'radiator', do: 'Inspect the radiator, hoses and drain plug for leaks.', tools: ['flashlight'], view: { from: [-6, 14, 15], at: [-1.5, 6, 5.5] }, was: { radiator: [0, 5.2, 6.19] } },
      { part: 'expansionTank', do: 'Let the engine cool completely, check the level at the KALT/COLD mark and top up if needed.', tools: ['towel', 'funnel'], specs: [mix], view: tankView, was: { expansionTank: [3.67, 8.49, -2.7] } },
      { do: 'Close the hood and dispose of old coolant at a collection center.', area: 'car', view: car },
    ],
  },
};
