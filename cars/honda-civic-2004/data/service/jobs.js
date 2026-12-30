// Regular service from above. The steps are in procedures.js next to this file.
export default {
  sparkPlugs: { name: 'Spark plugs', area: 'bay', files: ['bay'], part: 'sparkPlugs', parts: ['sparkPlugs'], view: { from: [1.4, 16.5, 10], at: [1.4, 7.4, 1.9] }, procedures: ['checkPlugs', 'swapPlugs', 'tryEngine'], was: { sparkPlugs: [1.49, 6.4, 1.95] } },
};
