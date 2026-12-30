// Diesel glow plugs job for the Z19DTH 16V engine.
export default {
  glowPlugs: {
    name: 'Glow plugs', area: 'bay', files: ['bay'], part: 'glowPlugs', parts: ['glowPlugs'],
    view: { from: [-2, 16, 9.5], at: [-1.8, 8.2, 2.0] },
    procedures: ['engineCoverOff', 'swapGlowPlugs', 'engineCoverOn', 'tryDieselEngine'], was: { glowPlugs: [-1.79, 8.42, 2.87] },
  },
};
