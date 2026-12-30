// Battery replacement job.
export default {
  battery: {
    name: 'Battery replacement', area: 'bay', files: ['bay'], part: 'battery', parts: ['battery'],
    view: { from: [5, 14.5, 9], at: [3.6, 7.6, 1.35] },
    procedures: ['prepareBattery', 'batteryOff', 'batteryOn', 'learnBattery'], was: { battery: [3.6, 7.36, 1.35] },
  },
};
