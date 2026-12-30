// Jobs that reach the engine from below, with the front wheels on ramps.
export default {
  oilChange: {
    name: 'Engine oil and filter', area: 'bay', files: ['bay', 'chassis', 'base', 'jacking'], part: 'oilFilter', parts: ['oilFilter', 'oilDrainPlug'], view: { from: [-6, -7, 13], at: [-1, 3, 2.5] },
    procedures: ['rampsUp', 'undershieldOff', 'changeOil', 'fillOil', 'undershieldOn', 'rampsDown', 'checkOil'], was: { oilFilter: [-1.25, 4.27, 3.71] },
  },
  coolantChange: {
    name: 'Coolant', area: 'bay', files: ['bay', 'chassis', 'base', 'jacking'], part: 'radiator', parts: ['radiator'], view: { from: [-7, 15, 13], at: [-2, 7, 3] },
    procedures: ['rampsUp', 'undershieldOff', 'coolantOpen', 'drainCoolant', 'undershieldOn', 'rampsDown', 'fillCoolant'], was: { radiator: [0, 5.15, 6.09] },
  },
};
