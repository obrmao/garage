// Oil and coolant jobs, using front ramps.
export default {
  oilChange: {
    name: 'Engine oil and filter', area: 'bay', files: ['bay', 'chassis', 'jacking'], part: 'oilFilter', parts: ['oilFilter'],
    view: { from: [-2, 16, 12], at: [-1.5, 6.5, 1.5] },
    procedures: ['rampsUp', 'undershieldOff', 'changeOil', 'fillOil', 'undershieldOn', 'rampsDown', 'checkOil'], was: { oilFilter: [-0.4, 4.95, -0.22] },
  },
  coolantChange: {
    name: 'Coolant drain and refill', area: 'bay', files: ['bay', 'chassis', 'jacking'], part: 'expansionTank', parts: ['expansionTank'],
    view: { from: [6, 15, 7], at: [3.2, 8.2, -2.2] },
    procedures: ['rampsUp', 'undershieldOff', 'coolantOpen', 'drainCoolant', 'undershieldOn', 'rampsDown', 'fillCoolant'], was: { expansionTank: [3.67, 8.49, -2.7] },
  },
};
