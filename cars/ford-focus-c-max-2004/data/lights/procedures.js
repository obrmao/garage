// Take a headlight out and fit it: written for the car's left. Order and torque follow the workshop manual.
const top = { from: [6.6, 14.6, 9.6], at: [5.6, 7.7, 5] }, front = { from: [12, 11.5, 16], at: [5.8, 7.4, 5.4] }, behind = { from: [4.6, 14.6, 5.2], at: [5.6, 7.2, 4.4] };
const up = [[0, 0.3, 0], [0, 2.2, 0]], out = [[0, 0.1, 0.25], [0.3, 0.6, 5]], plug = [[-0.05, 0.05, -0.15], [-0.6, 0.5, -0.5]], unit = ['turnSignalFront'];

export default {
  headlightOff: {
    name: 'Take the headlight out', safety: ['lightsOff', 'xenon'],
    steps: [
      { part: 'headlightScrew', do: 'Unscrew the screw on top of the headlight.', tools: ['sockets', 'ratchet'], view: top, motion: { kind: 'pull', out: up }, removes: ['headlightScrew'], was: { headlightScrew: [5.55, 7.75, 5] } },
      { area: 'bay', part: 'headlight', with: unit, do: 'Press the catch behind the headlight down about 1 cm and start to pull the headlight forward.', tools: [], stuck: ['Lay a soft towel over the bumper, so that nothing gets scratched.'], view: top, was: { headlight: [5.94, 7.75, 5.75] } },
      { part: 'headlightConnector', do: 'Reach behind the headlight and unplug it.', tools: [], stuck: ['Press the tab and pull on the connector, never on the wires.'], view: behind, motion: { kind: 'pull', out: plug }, removes: ['headlightConnector'], was: { headlightConnector: [5.53, 7.02, 4.12] } },
      { area: 'bay', part: 'headlight', with: unit, do: 'Lift the headlight out to the front.', tools: ['towel'], view: front, motion: { kind: 'pull', out }, removes: ['headlight', ...unit], was: { headlight: [5.94, 7.75, 5.75] } },
    ],
  },
  headlightOn: {
    name: 'Fit the headlight', safety: ['lightsOff'],
    steps: [
      { area: 'bay', part: 'headlight', with: unit, do: 'Bring the headlight in from the front, close to its place.', tools: [], view: front, motion: { kind: 'fit', out }, fits: ['headlight', ...unit], was: { headlight: [5.94, 7.75, 5.75] } },
      { part: 'headlightConnector', do: 'Plug the headlight in until it clicks.', tools: [], view: behind, motion: { kind: 'fit', out: plug }, fits: ['headlightConnector'], was: { headlightConnector: [5.53, 7.02, 4.12] } },
      { part: 'headlightClips', do: 'Push the headlight back until it snaps into both clips at the bottom.', tools: [], specs: [['Clips', '2']], view: front, seeThrough: ['headlight', 'turnSignalFront', 'frontBumper'], was: { headlightClips: [5.7, 6.75, 4.56] } },
      { part: 'headlightScrew', do: 'Screw in the screw on top and tighten it.', tools: ['sockets', 'torqueIn'], specs: [['Torque', '35 in-lb (4 N·m)']], view: top, motion: { kind: 'fit', out: up }, fits: ['headlightScrew'], was: { headlightScrew: [5.55, 7.75, 5] } },
      { part: 'headlight', with: unit, do: 'Try the low and high beam and the turn signal. Have the aim of the headlight checked.', tools: ['key'], view: front, was: { headlight: [5.94, 7.75, 5.75] } },
    ],
  },
};
