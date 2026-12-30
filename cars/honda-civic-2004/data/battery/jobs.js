// The battery sits in the right front corner of the engine bay.
export default {
  battery: {
    name: 'Battery', area: 'bay', files: ['bay'], part: 'battery', parts: ['battery'], view: { from: [-6.5, 14.5, 10], at: [-4.4, 6.5, 3.2] },
    procedures: ['batteryReady', 'batteryOff', 'batteryOn', 'batteryDone'], was: { battery: [-4.5, 6.09, 3.39] },
  },
};
