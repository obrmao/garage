// Battery replacement for the 2007 Opel Zafira B 1.9 CDTI (left side of engine bay).
const above = { from: [4.2, 14.2, 8.2], at: [3.6, 7.6, 1.35] };
const minusView = { from: [5.5, 12.2, 5.2], at: [4.55, 8.3, 0.8] }, plusView = { from: [1.8, 12.2, 5.2], at: [2.65, 8.3, 0.8] };
const clampView = { from: [1.0, 12.8, 6.2], at: [2.1, 6.6, 1.35] }, car = { from: [26, 14, 14], at: [0, 7, -11], wide: true };
const up = [[0, 0.35, 0], [0, 2.8, 0]], clampOut = [[-0.25, 0.4, 0], [-0.4, 2.8, 0]], liftOut = [[0, 0.6, 0], [0, 3.8, 0.8]];
const minusAside = deg => ({ parts: ['batteryNegative'], pivot: [5.45, 7.3, 0.35], axis: [0, 0, 1], deg });
const plusAside = deg => ({ parts: ['batteryPositive', 'batteryClampCover'], pivot: [1.8, 7.4, 2.25], axis: [0, 1, 0], deg });

export default {
  prepareBattery: {
    name: 'Before you start',
    steps: [
      { do: 'Compare the new battery with the old one: check length, width, height, bottom hold-down lip and post polarity.', specs: [['Voltage', '12 V'], ['Capacity', '70–77 Ah (diesel)', 'check']], view: above },
      { do: 'Switch off the ignition, lights and all accessories, and take the key out.', tools: ['key'], view: above },
    ],
  },
  batteryOff: {
    name: 'Remove the old battery', safety: ['batteryShort', 'batteryGas', 'batteryAcid'],
    steps: [
      { part: 'batteryNegative', do: 'Loosen the negative terminal clamp nut, lift the negative clamp off its post and tuck the cable aside.', tools: ['gloves', 'glasses', 'socket10?', 'ratchet'], specs: [['Order', 'Negative first off, last on']], stuck: ['Twist gently to free it; do not pry against the lead post.'], view: minusView, pose: minusAside(-35), was: { batteryNegative: [4.95, 7.88, 0.64] } },
      { part: 'batteryPositive', with: ['batteryClampCover'], do: 'Flip open the red positive cover, loosen the positive clamp nut and lift the positive cable off.', tools: ['socket10?', 'ratchet'], stuck: ['Close the red cover over the clamp so it cannot touch body metal.'], view: plusView, pose: plusAside(45), was: { batteryPositive: [2.26, 7.91, 1.45] } },
      { part: 'batteryClampBolt', do: 'Unscrew the retaining bolt of the lower battery hold-down clamp.', tools: ['sockets', 'extension', 'ratchet'], view: clampView, motion: { kind: 'pull', out: up }, removes: ['batteryClampBolt'], was: { batteryClampBolt: [2.06, 6.52, 1.35] } },
      { part: 'batteryClamp', do: 'Lift the lower hold-down clamp out from beside the battery base.', tools: [], view: clampView, motion: { kind: 'pull', out: clampOut }, removes: ['batteryClamp'], was: { batteryClamp: [2.07, 6.46, 1.35] } },
      { part: 'battery', do: 'Lift the battery straight up and out of its tray, keeping it level.', tools: ['workGloves'], stuck: ['A diesel battery weighs around 18–20 kg. Lift with both hands.'], view: above, motion: { kind: 'pull', out: liftOut }, removes: ['battery'], was: { battery: [3.6, 7.36, 1.35] } },
    ],
  },
  batteryOn: {
    name: 'Fit the new battery', safety: ['batteryShort', 'batteryGas', 'batteryAcid'], supplies: ['New 12 V battery (70–77 Ah)'],
    steps: [
      { part: 'battery', do: 'Wipe the tray clean and lower the new battery into place with the posts on the same sides as before.', tools: ['rags', 'workGloves'], view: above, motion: { kind: 'fit', out: liftOut }, fits: ['battery'], was: { battery: [3.6, 7.36, 1.35] } },
      { part: 'batteryClamp', do: 'Set the lower hold-down clamp against the base lip of the battery.', tools: [], view: clampView, motion: { kind: 'fit', out: clampOut }, fits: ['batteryClamp'], was: { batteryClamp: [2.07, 6.46, 1.35] } },
      { part: 'batteryClampBolt', do: 'Thread the hold-down bolt in and tighten it until the battery cannot move.', tools: ['sockets', 'extension', 'ratchet'], specs: [['Torque', 'No value given. Snug, by hand']], view: clampView, motion: { kind: 'fit', out: up }, fits: ['batteryClampBolt'], was: { batteryClampBolt: [2.06, 6.52, 1.35] } },
      { part: 'batteryPositive', with: ['batteryClampCover'], do: 'Clean the positive clamp, press it fully onto the positive post, tighten the nut and close the red cover.', tools: ['terminalBrush', 'gloves', 'glasses', 'socket10?', 'ratchet'], specs: [['Torque', 'No value given. Snug, by hand']], view: plusView, pose: plusAside(0), was: { batteryPositive: [2.26, 7.91, 1.45] } },
      { part: 'batteryNegative', do: 'Confirm everything is off, press the negative clamp onto its post and tighten the nut.', tools: ['socket10?', 'ratchet'], specs: [['Order', 'Negative first off, last on'], ['Torque', 'No value given. Snug, by hand']], view: minusView, pose: minusAside(0), was: { batteryNegative: [4.95, 7.88, 0.64] } },
    ],
  },
  learnBattery: {
    name: 'Reset the windows and clock', safety: ['windowPinch'],
    steps: [
      { part: 'doorFrontWindow', do: 'Switch the ignition on. Run each power window fully down, then hold the switch up for 2–3 seconds after it closes to restore one-touch operation.', tools: ['key'], view: car, area: 'car' },
      { do: 'Start the engine to verify normal cranking, set the date and clock, and close the hood.', tools: ['key'], view: car, area: 'car' },
    ],
  },
};
