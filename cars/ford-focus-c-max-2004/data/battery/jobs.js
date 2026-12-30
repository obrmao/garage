// The battery, and the air cleaner that is in its way.
export default {
  battery: {
    name: 'Battery', area: 'bay', files: ['bay'], part: 'battery', parts: ['battery'], view: { from: [3.4, 13.6, 7.5], at: [3.4, 7.9, -1.6] },
    procedures: ['prepareBattery', 'engineCoverOff', 'airCleanerOff', 'batteryOff', 'batteryOn', 'airCleanerOn', 'engineCoverOn', 'learnBattery'], was: { battery: [3.45, 7.21, -2.1] },
  },
};
