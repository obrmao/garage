// Take the battery out and put one in. The order follows the workshop manual, which gives no torques for it. The coolant job uses these blocks too.
const view = { from: [-6.5, 14.5, 10], at: [-4.4, 6.5, 3.2] }, minus = { from: [-6, 11.5, 6.2], at: [-5.2, 6.9, 3] }, plus = { from: [-3.2, 11.5, 6.4], at: [-3.9, 6.9, 3] };
const up = [[0, 0.25, 0], [0, 2.2, 0]], out = [[0, 0.5, 0], [0, 4.5, 0]], hand = ['Torque', 'No value given. Snug, by hand'];
// the cables swing aside, each around its fixed end
const minusAside = deg => ({ parts: ['batteryNegative'], pivot: [-5.8, 6.1, 2.1], axis: [0, 0, 1], deg }), plusAside = deg => ({ parts: ['batteryPositive'], pivot: [-4.4, 7, 0.7], axis: [0, 1, 0], deg });

export default {
  batteryReady: {
    name: 'Before you start',
    steps: [
      { do: 'Have the code of the radio ready. Compare the new battery with the old one.', specs: [['Voltage', '12 V'], ['Capacity', '36 Ah', 'check']], stuck: ['The radio asks for its code after the battery was off.', 'Compare size, capacity and which side the plus post is on.'], view },
    ],
  },
  batteryOff: {
    name: 'Remove the battery', safety: ['batteryShort', 'batteryGas', 'batteryAcid'],
    steps: [
      { do: 'Switch off the ignition and everything else that uses power.', tools: ['key'], stuck: ['Write down the radio code and your stations first.'], view },
      { part: 'batteryNegative', do: 'Loosen the nut of the negative clamp, lift the clamp off and tuck the cable away.', tools: ['gloves', 'glasses', 'wrenches'], specs: [['Order', 'First off, last on'], ['Marked', '−']], stuck: ['Twist the clamp to free it. Don’t pry against the post.', 'The cable must not be able to spring back.'], view: minus, pose: minusAside(40), was: { batteryNegative: [-5.43, 6.63, 2.68] } },
      { part: 'batteryPositive', do: 'Lift the red cover. Loosen the nut of the positive clamp and lift the clamp off.', tools: ['wrenches'], specs: [['Marked', '+']], view: plus, pose: plusAside(-75), was: { batteryPositive: [-4.05, 6.94, 2.02] } },
      { part: 'batteryRetainerNuts', do: 'Unscrew the two nuts of the retainer.', tools: ['sockets', 'ratchet'], view, motion: { kind: 'pull', out: up }, removes: ['batteryRetainerNuts'], was: { batteryRetainerNuts: [-4.5, 7.04, 3.37] } },
      { part: 'batteryRetainer', do: 'Lift the retainer off.', tools: [], view, motion: { kind: 'pull', out: up }, removes: ['batteryRetainer'], was: { batteryRetainer: [-4.5, 6.96, 3.38] } },
      { part: 'batteryRods', do: 'Unhook the two rods and take them out.', tools: [], view, motion: { kind: 'pull', out: up }, removes: ['batteryRods'], was: { batteryRods: [-4.5, 6.01, 3.37] } },
      { part: 'battery', do: 'Lift the battery straight out. Keep it upright.', tools: ['gloves'], stuck: ['It is heavy. Lift with both hands.'], view, motion: { kind: 'pull', out }, removes: ['battery'], was: { battery: [-4.5, 6.09, 3.39] } },
    ],
  },
  batteryOn: {
    name: 'Fit the battery', safety: ['batteryShort', 'batteryGas', 'batteryAcid'],
    steps: [
      { part: 'batteryTray', do: 'Clean the tray and the cable clamps.', tools: ['terminalBrush', 'rags'], stuck: ['White or green crust is acid salt. Wash it off with water and baking soda, with gloves on.'], view, was: { batteryTray: [-4.5, 5.1, 3.38] } },
      { part: 'battery', do: 'Set the battery into the tray, with the posts toward the windshield.', tools: ['gloves'], view, motion: { kind: 'fit', out }, fits: ['battery'], was: { battery: [-4.5, 6.09, 3.39] } },
      { part: 'batteryRods', do: 'Hook in the two rods.', tools: [], stuck: ['Pull on them: both must hold.'], view, motion: { kind: 'fit', out: up }, fits: ['batteryRods'], was: { batteryRods: [-4.5, 6.01, 3.37] } },
      { part: 'batteryRetainer', do: 'Lay the retainer over the battery and the rods.', tools: [], view, motion: { kind: 'fit', out: up }, fits: ['batteryRetainer'], was: { batteryRetainer: [-4.5, 6.96, 3.38] } },
      { part: 'batteryRetainerNuts', do: 'Screw on the two nuts until the battery no longer moves.', tools: ['sockets', 'ratchet'], specs: [hand], stuck: ['Too tight cracks the battery case.'], view, motion: { kind: 'fit', out: up }, fits: ['batteryRetainerNuts'], was: { batteryRetainerNuts: [-4.5, 7.04, 3.37] } },
      { part: 'batteryPositive', do: 'Push the positive clamp onto its post and tighten the nut. Close the red cover.', tools: ['wrenches'], specs: [hand], view: plus, pose: plusAside(0), was: { batteryPositive: [-4.05, 6.94, 2.02] } },
      { part: 'batteryNegative', do: 'Push the negative clamp onto its post and tighten the nut.', tools: ['wrenches'], specs: [hand], stuck: ['A small spark is normal.'], view: minus, pose: minusAside(0), was: { batteryNegative: [-5.43, 6.63, 2.68] } },
    ],
  },
  batteryDone: {
    name: 'After the battery was off',
    steps: [
      { do: 'Start the engine. Enter the radio code and set the clock.', tools: ['key'], area: 'cabin' },
      { do: 'Take the old battery to a shop or a collection point.', tools: [], area: 'car' },
    ],
  },
};
