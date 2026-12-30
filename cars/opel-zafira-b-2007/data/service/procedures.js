// Glow plugs for the 1.9 CDTI 16V (Z19DTH). M9 x 1.0, 8 Nm.
const coverView = { from: [-1.9, 18.5, 9.5], at: [-1.9, 8.7, 1.8] };
const glowView = { from: [-2.0, 14.5, 8.8], at: [-1.8, 8.3, 2.1] };
const up = [[0, 0.35, 0], [0, 3.0, 0]], plugOut = [[0, 0.45, 0.2], [0, 3.2, 1.2]];

export default {
  engineCoverOff: {
    name: 'Remove the engine cover', safety: ['ignitionOff'],
    steps: [
      { part: 'engineCover', do: 'Pull the plastic engine cover straight up off its four rubber mounting posts.', tools: ['workGloves'], stuck: ['Lift one corner at a time so the rubber grommets stay on the cover.'], view: coverView, motion: { kind: 'pull', out: up }, removes: ['engineCover'], was: { engineCover: [-1.9, 9, 1.7] } },
    ],
  },
  swapGlowPlugs: {
    name: 'Replace the four glow plugs', safety: ['warmGlowPlugs', 'ignitionOff'], supplies: ['4 glow plugs, M9 × 1.0 (Z19DTH 16V)'],
    steps: [
      { do: 'Warm the engine briefly, then switch the ignition off and take the key out. Warm aluminum threads greatly reduce the risk of snapping a glow plug.', tools: ['key'], view: glowView },
      { part: 'glowPlugConnectors', do: 'Pull the four rubber electrical caps straight off the tops of the glow plugs.', tools: ['workGloves'], specs: [['Connectors', '4']], stuck: ['Pull on the boot, not on the wire.'], view: glowView, motion: { kind: 'pull', out: plugOut }, removes: ['glowPlugConnectors'], was: { glowPlugConnectors: [-1.35, 8.73, 3.05] } },
      { part: 'glowPlugs', do: 'Spray penetrating oil around each glow plug base and wait a few minutes.', tools: ['penetratingOil', 'glasses'], view: glowView, was: { glowPlugs: [-1.79, 8.42, 2.87] } },
      { part: 'glowPlugs', do: 'Unscrew all four glow plugs and lift them out.', tools: ['deepSocket9?', 'extension', 'ratchet'], specs: [['Glow plugs', '4'], ['Thread', 'M9 × 1.0', 'check']], stuck: ['Stop at 15 ft-lb (20 N·m) if seized and soak again.'], view: glowView, motion: { kind: 'pull', out: plugOut }, removes: ['glowPlugs'], was: { glowPlugs: [-1.79, 8.42, 2.87] } },
      { part: 'glowPlugs', do: 'Start each new glow plug into its bore by hand, turning only the extension.', tools: ['deepSocket9?', 'extension'], stuck: ['If it binds, back it out and check the threads.'], view: glowView, motion: { kind: 'fit', out: plugOut }, fits: ['glowPlugs'], was: { glowPlugs: [-1.79, 8.42, 2.87] } },
      { part: 'glowPlugs', do: 'Torque all four glow plugs.', tools: ['deepSocket9?', 'extension', 'torqueIn'], specs: [['Torque', '71 in-lb (8 N·m)', 'check']], stuck: ['Do not exceed 89 in-lb (10 N·m); the slim M9 body twists off easily.'], view: glowView, was: { glowPlugs: [-1.79, 8.42, 2.87] } },
      { part: 'glowPlugConnectors', do: 'Push all four electrical caps back onto the glow plugs until each clicks.', tools: [], view: glowView, motion: { kind: 'fit', out: plugOut }, fits: ['glowPlugConnectors'], was: { glowPlugConnectors: [-1.35, 8.73, 3.05] } },
    ],
  },
  engineCoverOn: {
    name: 'Refit the engine cover',
    steps: [
      { part: 'engineCover', do: 'Align the engine cover over the oil filler cap and press it down onto its rubber posts.', tools: [], view: coverView, motion: { kind: 'fit', out: up }, fits: ['engineCover'], was: { engineCover: [-1.9, 9, 1.7] } },
    ],
  },
  tryDieselEngine: {
    name: 'Check starting', safety: ['running', 'fumes'],
    steps: [
      { part: 'engineCover', do: 'Clear all tools, switch the ignition on so the glow plug lamp lights and goes out, then start the engine. Check that no warning lamp stays on.', tools: ['key'], view: coverView, was: { engineCover: [-1.9, 9, 1.7] } },
    ],
  },
};
