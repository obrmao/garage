// Regular service: spark plugs.
const coverView = { from: [-1.9, 19, 9.5], at: [-1.9, 8.6, 1.8] }, fillerView = { from: [-5.6, 13.6, 5.2], at: [-3.95, 9, 1] };
const coilView = { from: [-3.2, 14.5, 6.6], at: [-2.1, 8.3, 1.6] }, plugView = { from: [-3.6, 15, 4.6], at: [-2.1, 7.4, 1.6] };
const up = [[0, 0.35, 0], [0, 3.2, 0]], outOfWell = [[0, 0.6, 0], [0, 4, 0]], plugOff = [[0, 0, 0.18], [0, 0.3, 0.7]];

export default {
  checkPlugs: {
    name: 'Check the new plugs',
    steps: [
      { do: 'Check that the new spark plugs are the type listed for this engine.', tools: [], specs: [['Type and gap', 'See the owner’s manual or ask the parts dealer, with the engine code']], stuck: ['Don’t use a plug that was dropped.'], view: coverView },
    ],
  },
  engineCoverOff: {
    name: 'Take the engine cover off', safety: ['cold', 'ignitionOff'],
    steps: [
      { part: 'oilFillerPipe', with: ['oilFillerCap'], do: 'Open the clip of the oil filler pipe, turn the pipe counterclockwise and lift it out.', tools: [], view: fillerView, motion: { kind: 'pull', out: up }, removes: ['oilFillerPipe', 'oilFillerCap'], was: { oilFillerPipe: [-3.95, 8.65, 0.98] } },
      { part: 'engineCover', do: 'Pull the engine cover straight up until it comes free.', tools: [], stuck: ['Hold it near its rear corners first, then in the middle.'], view: coverView, motion: { kind: 'pull', out: up }, removes: ['engineCover'], was: { engineCover: [-1.88, 8.36, 2] } },
      { part: 'oilFillerPipe', with: ['oilFillerCap'], do: 'Put the oil filler pipe back in for now, so that nothing falls into the engine.', tools: [], view: fillerView, motion: { kind: 'fit', out: up }, fits: ['oilFillerPipe', 'oilFillerCap'], was: { oilFillerPipe: [-3.95, 8.65, 0.98] } },
    ],
  },
  swapPlugs: {
    name: 'Replace the spark plugs', safety: ['cold', 'ignitionOff', 'openPlugs'], supplies: ['4 spark plugs'],
    steps: [
      { part: 'coilConnectors', with: ['coilWiring'], do: 'Unplug the four ignition coils.', tools: [], specs: [['Connectors', '4']], stuck: ['Press the tab and pull on the connector, never on the wires.'], view: coilView, motion: { kind: 'pull', out: plugOff }, removes: ['coilConnectors', 'coilWiring'], was: { coilConnectors: [-2.06, 8.5, 2.34] } },
      { part: 'coilBolts', do: 'Remove the bolt of each coil.', tools: ['sockets', 'ratchet', 'extension'], specs: [['Bolts', '4']], view: coilView, motion: { kind: 'pull', out: up }, removes: ['coilBolts'], was: { coilBolts: [-2.06, 8.32, 1.12] } },
      { part: 'ignitionCoils', do: 'Pull the coils straight up off the plugs. Keep them in order.', tools: [], stuck: ['Twist a coil a little if it sticks.'], view: coilView, motion: { kind: 'pull', out: outOfWell }, removes: ['ignitionCoils'], was: { ignitionCoils: [-2.06, 7.96, 1.57] } },
      { part: 'sparkPlugs', do: 'Blow the dirt out of the four plug wells.', tools: ['airBlower', 'glasses'], view: plugView, seeThrough: ['valveCover', 'cylinderHead'], was: { sparkPlugs: [-2.06, 6.95, 1.6] } },
      { part: 'sparkPlugs', do: 'Unscrew the four spark plugs and lift them out.', tools: ['sparkSocket?', 'extension', 'ratchet'], specs: [['Plugs', '4']], stuck: ['If a plug turns hard, turn it back a little, then on.'], view: plugView, seeThrough: ['valveCover', 'cylinderHead'], motion: { kind: 'pull', out: outOfWell }, removes: ['sparkPlugs'], was: { sparkPlugs: [-2.06, 6.95, 1.6] } },
      { part: 'sparkPlugs', do: 'Lower each new plug into its well and screw it in by hand.', tools: ['sparkSocket?', 'extension'], stuck: ['Turn only the extension with your fingers. If it binds, take the plug out and start again.'], view: plugView, seeThrough: ['valveCover', 'cylinderHead'], motion: { kind: 'fit', out: outOfWell }, fits: ['sparkPlugs'], was: { sparkPlugs: [-2.06, 6.95, 1.6] } },
      { part: 'sparkPlugs', do: 'Tighten the four plugs.', tools: ['sparkSocket?', 'extension', 'torqueFt'], specs: [['Torque', '9 ft-lb (12 N·m)']], stuck: ['This is not much. Too tight damages the threads in the cylinder head.'], view: plugView, seeThrough: ['valveCover', 'cylinderHead'], was: { sparkPlugs: [-2.06, 6.95, 1.6] } },
      { part: 'ignitionCoils', do: 'Push each coil down onto its plug and line up its bolt hole.', tools: [], view: coilView, motion: { kind: 'fit', out: outOfWell }, fits: ['ignitionCoils'], was: { ignitionCoils: [-2.06, 7.96, 1.57] } },
      { part: 'coilBolts', do: 'Fit the four coil bolts and tighten them.', tools: ['sockets', 'extension', 'torqueIn'], specs: [['Torque', '89 in-lb (10 N·m)']], view: coilView, motion: { kind: 'fit', out: up }, fits: ['coilBolts'], was: { coilBolts: [-2.06, 8.32, 1.12] } },
      { part: 'coilConnectors', with: ['coilWiring'], do: 'Plug the four coils in until each one clicks.', tools: [], view: coilView, motion: { kind: 'fit', out: plugOff }, fits: ['coilConnectors', 'coilWiring'], was: { coilConnectors: [-2.06, 8.5, 2.34] } },
    ],
  },
  engineCoverOn: {
    name: 'Fit the engine cover', safety: ['openEngine'],
    steps: [
      { part: 'oilFillerPipe', with: ['oilFillerCap'], do: 'Take the oil filler pipe out again.', tools: [], view: fillerView, motion: { kind: 'pull', out: up }, removes: ['oilFillerPipe', 'oilFillerCap'], was: { oilFillerPipe: [-3.95, 8.65, 0.98] } },
      { part: 'engineCover', do: 'Push the engine cover down until it is held all round.', tools: [], view: coverView, motion: { kind: 'fit', out: up }, fits: ['engineCover'], was: { engineCover: [-1.88, 8.36, 2] } },
      { part: 'oilFillerPipe', with: ['oilFillerCap'], do: 'Put the oil filler pipe in and turn it about 90° clockwise until its clip snaps in.', tools: [], view: fillerView, motion: { kind: 'fit', out: up }, fits: ['oilFillerPipe', 'oilFillerCap'], was: { oilFillerPipe: [-3.95, 8.65, 0.98] } },
    ],
  },
  tryEngine: {
    name: 'Try the engine', safety: ['running', 'fumes'],
    steps: [
      { part: 'engineCover', do: 'Take all tools out of the engine bay and start the engine. It must idle smoothly, with no warning light.', stuck: ['If it shakes, stop it. A coil isn’t plugged in or not pushed down all the way.'], view: coverView, was: { engineCover: [-1.88, 8.36, 2] } },
    ],
  },
};
