// Spark plugs. Values and order come from the manuals for the 1.5 and 1.7 engines of the same family.
const top = { from: [1.4, 16.5, 10], at: [1.4, 7.9, 1.9] }, coils = { from: [0.4, 13.5, 8.2], at: [1.4, 7.8, 2] }, plugs = { from: [0, 14, 6.5], at: [1.4, 6.6, 1.95] };
const up = [[0, 0.35, 0], [0, 3, 0]], well = [[0, 0.6, 0], [0, 4, 0]], off = [[0, 0, 0.2], [0, 0.3, 0.8]], through = ['valveCover', 'cylinderHead'];

export default {
  checkPlugs: {
    name: 'Check the new plugs',
    steps: [
      { do: 'Check that the new plugs are the type listed for your engine, and measure the gap.', tools: ['feeler'], specs: [['Type', 'See the owner’s manual or ask the parts dealer, with the engine code'], ['Gap', '0.039–0.043 in (1.0–1.1 mm)', 'check']], stuck: ['Never bend the gap of platinum or iridium plugs. If it is wrong, use another plug.', 'Don’t use a plug that was dropped.'], view: top },
    ],
  },
  swapPlugs: {
    name: 'Replace the spark plugs', safety: ['cold', 'ignitionOff', 'openPlugs'], supplies: ['4 spark plugs', 'Anti-seize compound'],
    steps: [
      { part: 'coilCoverNuts', do: 'Unscrew the nuts of the ignition coil cover.', tools: ['sockets', 'ratchet'], specs: [['Nuts', '2', 'check']], view: top, motion: { kind: 'pull', out: up }, removes: ['coilCoverNuts'], was: { coilCoverNuts: [1.22, 7.99, 1.95] } },
      { part: 'coilCover', do: 'Lift the cover off.', tools: [], view: top, motion: { kind: 'pull', out: up }, removes: ['coilCover'], was: { coilCover: [1.22, 8.04, 1.97] } },
      { part: 'coilConnectors', do: 'Unplug the four ignition coils.', tools: [], stuck: ['Press the tab and pull on the connector, never on the wires.'], view: coils, motion: { kind: 'pull', out: off }, removes: ['coilConnectors'], was: { coilConnectors: [1.07, 7.57, 2.2] } },
      { part: 'coilNuts', do: 'Unscrew the nut of each coil.', tools: ['sockets', 'ratchet', 'extension'], specs: [['Nuts', '4']], view: coils, motion: { kind: 'pull', out: up }, removes: ['coilNuts'], was: { coilNuts: [1.49, 7.77, 1.53] } },
      { part: 'ignitionCoils', do: 'Pull the coils straight up off the plugs. Keep them in order.', tools: [], stuck: ['Twist a coil a little if it sticks.'], view: coils, motion: { kind: 'pull', out: well }, removes: ['ignitionCoils'], was: { ignitionCoils: [1.49, 7.34, 1.88] } },
      { part: 'sparkPlugs', do: 'Blow the dirt out of the four plug wells.', tools: ['airBlower', 'glasses'], view: plugs, seeThrough: through, was: { sparkPlugs: [1.49, 6.44, 1.95] } },
      { part: 'sparkPlugs', do: 'Unscrew the four spark plugs and lift them out.', tools: ['sparkSocket?', 'extension', 'ratchet'], specs: [['Plugs', '4']], stuck: ['If a plug turns hard, turn it back a little, then on.'], view: plugs, seeThrough: through, motion: { kind: 'pull', out: well }, removes: ['sparkPlugs'], was: { sparkPlugs: [1.49, 6.44, 1.95] } },
      { part: 'sparkPlugs', do: 'Put a little anti-seize on the threads. Lower each new plug into its well and screw it in by hand.', tools: ['sparkSocket?', 'extension'], stuck: ['Turn only the extension with your fingers. If it binds, take the plug out and start again.', 'Keep the anti-seize off the electrodes.'], view: plugs, seeThrough: through, motion: { kind: 'fit', out: well }, fits: ['sparkPlugs'], was: { sparkPlugs: [1.49, 6.44, 1.95] } },
      { part: 'sparkPlugs', do: 'Tighten the four plugs.', tools: ['sparkSocket?', 'extension', 'torqueFt'], specs: [['Torque', '13 ft-lb (18 N·m)', 'check']], stuck: ['Too tight damages the threads in the cylinder head.'], view: plugs, seeThrough: through, was: { sparkPlugs: [1.49, 6.44, 1.95] } },
      { part: 'ignitionCoils', do: 'Push each coil down onto its plug.', tools: [], view: coils, motion: { kind: 'fit', out: well }, fits: ['ignitionCoils'], was: { ignitionCoils: [1.49, 7.34, 1.88] } },
      { part: 'coilNuts', do: 'Screw on the four coil nuts and tighten them.', tools: ['sockets', 'extension', 'torqueIn'], specs: [['Torque', '104 in-lb (12 N·m)', 'check']], view: coils, motion: { kind: 'fit', out: up }, fits: ['coilNuts'], was: { coilNuts: [1.49, 7.77, 1.53] } },
      { part: 'coilConnectors', do: 'Plug the four coils in until each one clicks.', tools: [], view: coils, motion: { kind: 'fit', out: off }, fits: ['coilConnectors'], was: { coilConnectors: [1.07, 7.57, 2.2] } },
      { part: 'coilCover', do: 'Set the cover on.', tools: [], view: top, motion: { kind: 'fit', out: up }, fits: ['coilCover'], was: { coilCover: [1.22, 8.04, 1.97] } },
      { part: 'coilCoverNuts', do: 'Screw on the nuts of the cover.', tools: ['sockets', 'ratchet'], specs: [['Torque', 'No value given. Snug, by hand']], view: top, motion: { kind: 'fit', out: up }, fits: ['coilCoverNuts'], was: { coilCoverNuts: [1.22, 7.99, 1.95] } },
    ],
  },
  tryEngine: {
    name: 'Try the engine', safety: ['running', 'fumes'],
    steps: [
      { do: 'Start the engine. It must run smoothly.', tools: ['key'], stuck: ['If it shakes, switch it off and check the coil connectors.'], view: top },
    ],
  },
};
