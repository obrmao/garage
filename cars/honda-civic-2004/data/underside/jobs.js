// Jobs that need the car on stands: oil, coolant, transmission oil and the belt.
const files = ['bay', 'chassis', 'base', 'jacking'];
export default {
  oilChange: { name: 'Engine oil and filter', area: 'bay', files, part: 'oilFilter', parts: ['oilFilter', 'oilDrainWasher'], view: { from: [6, -6, -9], at: [1.6, 3.4, 0.4] }, procedures: ['raiseFront', 'changeOil', 'lowerFront', 'fillOil'], was: { oilFilter: [1.35, 3.81, -0.01] } },
  coolantChange: { name: 'Coolant', area: 'bay', files, part: 'radiator', parts: [], view: { from: [-7, 15, 13], at: [-2, 6, 3.4] }, procedures: ['coolantReady', 'batteryOff', 'raiseFront', 'drainCoolant', 'lowerFront', 'emptyReservoir', 'fillCoolant', 'batteryOn', 'bleedCoolant'], was: { radiator: [0, 4.95, 5.46] } },
  gearboxOil: { name: 'Manual transmission oil', area: 'bay', files, part: 'gearboxDrainPlug', parts: [], view: { from: [-10, -5, -5], at: [-2.6, 3.4, 1.1] }, procedures: ['raiseFront', 'raiseRear', 'changeGearboxOil', 'lowerRear', 'lowerFront'], was: { gearboxDrainPlug: [-2.35, 2.96, 1.2] } },
  driveBelt: { name: 'Alternator and A/C belt', area: 'bay', files, part: 'alternatorBelt', parts: ['alternatorBelt'], view: { from: [15, 7.5, 9], at: [3.9, 4.2, 2.6] }, procedures: ['checkBelt', 'raiseFront', 'beltRemove', 'beltFit', 'lowerFront', 'beltSettle'], was: { alternatorBelt: [3.97, 4.04, 2.45] } },
};
