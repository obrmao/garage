// Engine air filter, diesel fuel filter (bulkhead canister) and cabin pollen filter (behind passenger glovebox).
const airView = { from: [-9.2, 14.5, 10.2], at: [-4.15, 7.6, 4.3] };
const fuelView = { from: [-1.5, 14.5, 4.5], at: [-1.45, 7.6, -3.05] };
const gloveView = { from: [-6.2, 7.5, -14.5], at: [-4.2, 5.5, -7.8] }, filterView = { from: [-5.2, 6.2, -12.5], at: [-2.1, 4.3, -6.3] };
const up = [[0, 0.35, 0], [0, 3.0, 0]], lidUp = [[0, 0.4, 0], [0, 2.8, 0]], backOut = [[0, 0, -0.5], [0, 0, -3.0]], downOut = [[0, -0.4, 0], [0, -1.8, 0]];
const mafAside = deg => ({ parts: ['airFlowConnector'], pivot: [-2.4, 8.3, 1.5], axis: [0, 1, 0], deg });
const linesAside = deg => ({ parts: ['fuelLines'], pivot: [-2.1, 8.65, 0.7], axis: [0, 1, 0], deg });

export default {
  swapAirFilter: {
    name: 'Replace the engine air filter', safety: ['cold', 'ignitionOff'], supplies: ['Engine air filter element'],
    steps: [
      { part: 'airFlowConnector', do: 'Press the locking tab and unplug the mass air flow sensor.', tools: [], view: airView, pose: mafAside(-25), was: { airFlowConnector: [-1.55, 4.35, 1.74] } },
      { part: 'airCleanerScrews', do: 'Loosen the six screws around the lid of the air filter box.', tools: ['torx25?', 'ratchet'], specs: [['Screws', '6', 'check']], view: airView, motion: { kind: 'pull', out: up }, removes: ['airCleanerScrews'], was: { airCleanerScrews: [-4.15, 8.08, 4.32] } },
      { part: 'airCleanerLid', do: 'Lift the lid off the air filter housing.', tools: [], view: airView, motion: { kind: 'pull', out: lidUp }, removes: ['airCleanerLid'], was: { airCleanerLid: [-4.15, 7.82, 4.33] } },
      { part: 'airFilter', do: 'Lift out the old filter element and wipe dust and leaves out of the lower box.', tools: ['rags'], stuck: ['Keep dirt from falling into the turbo inlet hose.'], view: airView, motion: { kind: 'pull', out: up }, removes: ['airFilter'], was: { airFilter: [-4.15, 7.48, 4.33] } },
      { part: 'airFilter', do: 'Drop the new air filter into the housing so its rubber seal sits flat all round.', tools: [], view: airView, motion: { kind: 'fit', out: up }, fits: ['airFilter'], was: { airFilter: [-4.15, 7.48, 4.33] } },
      { part: 'airCleanerLid', do: 'Set the lid back on the housing, aligning the rear tabs.', tools: [], view: airView, motion: { kind: 'fit', out: lidUp }, fits: ['airCleanerLid'], was: { airCleanerLid: [-4.15, 7.82, 4.33] } },
      { part: 'airCleanerScrews', do: 'Tighten the six lid screws evenly.', tools: ['torx25?', 'ratchet'], specs: [['Torque', 'No value given. Snug, by hand']], view: airView, motion: { kind: 'fit', out: up }, fits: ['airCleanerScrews'], was: { airCleanerScrews: [-4.15, 8.08, 4.32] } },
      { part: 'airFlowConnector', do: 'Plug the mass air flow sensor back in until it clicks.', tools: [], view: airView, pose: mafAside(0), was: { airFlowConnector: [-1.55, 4.35, 1.74] } },
    ],
  },
  swapFuelFilter: {
    name: 'Replace the diesel fuel filter', safety: ['cold', 'ignitionOff', 'dieselFuel', 'highPressureDiesel'], supplies: ['Diesel fuel filter cartridge with new seals'],
    steps: [
      { part: 'fuelLines', do: 'Pack rags around the fuel filter canister, press the quick-release clips and disconnect the fuel lines.', tools: ['rags', 'gloves', 'glasses'], stuck: ['Mark which line goes to which port before pulling them off.'], view: fuelView, pose: linesAside(-45), was: { fuelLines: [-1.45, 7.94, -1.62] } },
      { part: 'fuelFilterCap', do: 'Unscrew the plastic cap of the fuel filter canister.', tools: ['strapWrench?', 'gloves', 'glasses'], stuck: ['Hold the canister steady so you do not twist its bracket.'], view: fuelView, motion: { kind: 'pull', out: up }, removes: ['fuelFilterCap'], was: { fuelFilterCap: [-1.45, 8, -2.65] } },
      { part: 'fuelFilter', do: 'Lift the old diesel filter cartridge straight out into a drain pan.', tools: ['drainPan', 'gloves'], view: fuelView, motion: { kind: 'pull', out: up }, removes: ['fuelFilter'], was: { fuelFilter: [-1.45, 7.05, -2.65] } },
      { do: 'Empty water and sediment from the bottom of the canister and wipe the sealing rim clean.', tools: ['rags', 'drainPan', 'gloves'], view: fuelView },
      { part: 'fuelFilter', do: 'Wet the new seals with clean diesel fuel and push the new cartridge into the canister.', tools: ['gloves'], view: fuelView, motion: { kind: 'fit', out: up }, fits: ['fuelFilter'], was: { fuelFilter: [-1.45, 7.05, -2.65] } },
      { part: 'fuelFilterCap', do: 'Fit the new O-ring and tighten the canister cap firmly.', tools: ['strapWrench?', 'gloves'], specs: [['Torque', 'No value given. Tighten until the alignment marks meet', 'check']], view: fuelView, motion: { kind: 'fit', out: up }, fits: ['fuelFilterCap'], was: { fuelFilterCap: [-1.45, 8, -2.65] } },
      { part: 'fuelLines', do: 'Push both diesel fuel lines back onto the cap until each clip clicks.', tools: ['rags'], view: fuelView, pose: linesAside(0), was: { fuelLines: [-1.45, 7.94, -1.62] } },
    ],
  },
  primeDiesel: {
    name: 'Prime the fuel system and check for leaks', safety: ['running', 'fumes', 'dieselFuel'],
    steps: [
      { part: 'fuelFilterHousing', do: 'Turn the ignition to ON (without cranking) for 20 seconds, then OFF. Repeat three times so the in-tank pump fills the canister.', tools: ['key'], view: fuelView, was: { fuelFilterHousing: [-1.45, 7, -3.03] } },
      { part: 'fuelFilterCap', do: 'Start the engine, let it idle for two minutes and check the cap and fuel lines for any wetness or leaks.', tools: ['flashlight'], stuck: ['If it stalls once, repeat the ignition priming cycle and restart.'], view: fuelView, was: { fuelFilterCap: [-1.45, 8, -2.65] } },
    ],
  },
  gloveboxOff: {
    name: 'Remove the passenger glovebox', safety: ['ignitionOff'],
    steps: [
      { part: 'footwellTrim', do: 'Unclip and lower the plastic trim panel under the glovebox.', tools: [], view: gloveView, seeThrough: ['dashboard', 'frontSeat'], motion: { kind: 'pull', out: downOut }, removes: ['footwellTrim'], was: { footwellTrim: [-5.08, 3.91, -7.6] } },
      { part: 'gloveboxScrews', do: 'Open the glovebox and remove the four T20 Torx screws (two at the top, two at the bottom).', tools: ['torx20?'], specs: [['Screws', '4', 'check']], view: gloveView, seeThrough: ['dashboard', 'frontSeat'], motion: { kind: 'pull', out: backOut }, removes: ['gloveboxScrews'], was: { gloveboxScrews: [-4.45, 5.65, -8.38] } },
      { part: 'glovebox', do: 'Pull the glovebox straight back out of the dashboard, unplugging its interior lamp if fitted.', tools: [], view: gloveView, seeThrough: ['dashboard', 'frontSeat'], motion: { kind: 'pull', out: backOut }, removes: ['glovebox'], was: { glovebox: [-4.45, 5.65, -7.89] } },
    ],
  },
  swapCabinFilter: {
    name: 'Replace the cabin air filter', supplies: ['Cabin air (pollen) filter'],
    steps: [
      { part: 'cabinFilterClips', do: 'Release the clips holding the cabin air filter cover on the heater housing.', tools: ['flat?'], view: filterView, seeThrough: ['dashboard', 'frontSeat'], motion: { kind: 'pull', out: backOut }, removes: ['cabinFilterClips'], was: { cabinFilterClips: [-2.05, 4.3, -7.12] } },
      { part: 'cabinFilterCover', do: 'Remove the cabin air filter cover.', tools: [], view: filterView, seeThrough: ['dashboard', 'frontSeat'], motion: { kind: 'pull', out: backOut }, removes: ['cabinFilterCover'], was: { cabinFilterCover: [-2.05, 4.3, -7.02] } },
      { part: 'cabinFilter', do: 'Slide the old cabin filter out, noting the direction of its airflow arrow.', tools: ['flashlight'], stuck: ['Vacuum loose leaves out of the housing before fitting the new filter.'], view: filterView, seeThrough: ['dashboard', 'frontSeat'], motion: { kind: 'pull', out: backOut }, removes: ['cabinFilter'], was: { cabinFilter: [-2.05, 4.3, -6.15] } },
      { part: 'cabinFilter', do: 'Slide the new cabin filter in with the airflow arrow pointing toward the cabin.', tools: [], view: filterView, seeThrough: ['dashboard', 'frontSeat'], motion: { kind: 'fit', out: backOut }, fits: ['cabinFilter'], was: { cabinFilter: [-2.05, 4.3, -6.15] } },
      { part: 'cabinFilterCover', do: 'Fit the cover back over the filter slot.', tools: [], view: filterView, seeThrough: ['dashboard', 'frontSeat'], motion: { kind: 'fit', out: backOut }, fits: ['cabinFilterCover'], was: { cabinFilterCover: [-2.05, 4.3, -7.02] } },
      { part: 'cabinFilterClips', do: 'Snap the retaining clips back into place.', tools: [], view: filterView, seeThrough: ['dashboard', 'frontSeat'], motion: { kind: 'fit', out: backOut }, fits: ['cabinFilterClips'], was: { cabinFilterClips: [-2.05, 4.3, -7.12] } },
    ],
  },
  gloveboxOn: {
    name: 'Refit the glovebox',
    steps: [
      { part: 'glovebox', do: 'Reconnect the glovebox lamp if fitted and slide the glovebox back into the dash.', tools: [], view: gloveView, seeThrough: ['dashboard', 'frontSeat'], motion: { kind: 'fit', out: backOut }, fits: ['glovebox'], was: { glovebox: [-4.45, 5.65, -7.89] } },
      { part: 'gloveboxScrews', do: 'Fit and snug the four T20 Torx screws.', tools: ['torx20?'], specs: [['Screws', '4', 'check'], ['Torque', 'No value given. Snug, by hand']], view: gloveView, seeThrough: ['dashboard', 'frontSeat'], motion: { kind: 'fit', out: backOut }, fits: ['gloveboxScrews'], was: { gloveboxScrews: [-4.45, 5.65, -8.38] } },
      { part: 'footwellTrim', do: 'Clip the passenger footwell trim panel back into place.', tools: [], view: gloveView, seeThrough: ['dashboard', 'frontSeat'], motion: { kind: 'fit', out: downOut }, fits: ['footwellTrim'], was: { footwellTrim: [-5.08, 3.91, -7.6] } },
    ],
  },
};
