// Regular service jobs. Their steps are in procedures.js next to this file.
export default {
  sparkPlugs: {
    name: 'Spark plugs', area: 'bay', files: ['bay'], part: 'sparkPlugs', parts: ['sparkPlugs'], view: { from: [-1.9, 19, 9.5], at: [-1.9, 8.2, 1.6] },
    procedures: ['checkPlugs', 'engineCoverOff', 'swapPlugs', 'engineCoverOn', 'tryEngine'], was: { sparkPlugs: [-2.06, 6.95, 1.6] },
  },
};
