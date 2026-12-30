// Change the battery. The air cleaner comes off first: the battery sits behind it, under the cowl. Order and torques follow the workshop manual.
const airView = { from: [-1.2, 14.6, 8.2], at: [2.4, 8.3, 1.6] }, pcvView = { from: [-1, 13, 4.6], at: [2.2, 8.1, 0.2] }, cleanerView = { from: [0.6, 14.8, 9.4], at: [3.5, 8.2, 0.8] };
const above = { from: [3.4, 13.6, 7.5], at: [3.4, 7.9, -1.6] }, minusView = { from: [2.9, 12.2, 4], at: [4.3, 8, -1.6] }, plusView = { from: [3.4, 12.2, 4], at: [2.6, 8.1, -1.6] };
const panelView = { from: [2.2, 11.8, 6], at: [3.4, 7.3, -1] }, car = { from: [25, 14, 12], at: [0, 7, -10], wide: true };
const out = { pipe: [[0, 0.35, 0.25], [-0.4, 3.2, 0.5]], up: [[0, 0.35, 0], [0, 3.2, 0]], ring: [[-0.2, 0, 0], [-1, 1.6, 0.4]], cover: [[0, 0.3, 0], [0, 1.4, 4.5]], shield: [[0, 0.2, 0], [0, 0.9, 3.4]], nuts: [[0, 0.2, 0], [0, 0.6, 1.8]], strap: [[0, 0.25, 0], [0, 0.8, 4]], panel: [[0, 0.2, 0.2], [0, 2.4, 2]], battery: [[0, 0.5, 0], [0, 1, 4.6]] };
// what stays on the car swings aside, each around its fixed end
const plugAside = deg => ({ parts: ['airFlowConnector'], pivot: [1, 7.92, 1.9], axis: [0, 1, 0], deg }), pcvAside = deg => ({ parts: ['pcvHose'], pivot: [-0.15, 8.05, 0.95], axis: [0, 1, 0], deg });
const minusAside = deg => ({ parts: ['batteryNegative'], pivot: [4.95, 6.7, -2.1], axis: [0, 0, 1], deg });
const plusAside = (deg, up) => ({ parts: ['batteryPositive', 'batteryClampCover'], pivot: [1.6, 7.3, -0.9], axis: [0, 1, 0], deg, move: [0, up, 0] });
const clampNut = ['Torque', '53 in-lb (6 N·m)'];

export default {
  prepareBattery: {
    name: 'Before you start',
    steps: [
      { do: 'Have the code of the radio ready, and compare the new battery with the old one.', specs: [['Type', 'Silver calcium (Ca)'], ['Capacity', '43, 50, 60 or 70 Ah, as on the old one']], stuck: ['The radio asks for its code after the battery was off.', 'Compare length, width, height and which side the plus post is on.'], view: above },
      { do: 'Switch off the engine, the lights and everything else that uses power.', tools: ['key'], view: above },
    ],
  },
  airCleanerOff: {
    name: 'Take the air cleaner off', safety: ['cold'],
    steps: [
      { part: 'airFlowConnector', do: 'Unplug the mass air flow sensor and lay the wires aside.', tools: [], stuck: ['Press the tab and pull on the connector, never on the wires.'], view: airView, pose: plugAside(100), was: { airFlowConnector: [1.45, 4.74, 1.29] } },
      { part: 'airOutletPipe', do: 'Loosen the clips at both ends of the outlet pipe and pull the pipe off.', tools: ['flat?', 'rags'], specs: [['Clips', '2']], stuck: ['Cover the open throttle body with a clean rag.'], view: airView, motion: { kind: 'pull', out: out.pipe }, removes: ['airOutletPipe'], was: { airOutletPipe: [1.96, 8.06, 3.29] } },
      { part: 'pcvHose', do: 'Press the quick coupling of the PCV hose and pull it off the air cleaner.', tools: [], view: pcvView, pose: pcvAside(-25), was: { pcvHose: [1.15, 8.12, 0.6] } },
      { part: 'airCleanerRetainer', do: 'Unhook the rubber retaining ring from the air cleaner.', tools: [], view: pcvView, motion: { kind: 'pull', out: out.ring }, removes: ['airCleanerRetainer'], was: { airCleanerRetainer: [2.36, 7.8, -0.35] } },
      { part: 'airCleaner', with: ['airFlowSensor'], do: 'Pull the air cleaner up out of its two rubber grommets and lift it out.', tools: [], specs: [['Pegs', '2']], stuck: ['Free the intake duct from it as it comes up.'], view: cleanerView, motion: { kind: 'pull', out: out.up }, removes: ['airCleaner', 'airFlowSensor'], was: { airCleaner: [3.54, 8.34, 0.93] } },
    ],
  },
  batteryOff: {
    name: 'Remove the battery', safety: ['batteryShort', 'batteryGas', 'batteryAcid'],
    steps: [
      { part: 'batteryCover', do: 'Lift the cover off the battery.', tools: [], view: above, motion: { kind: 'pull', out: out.cover }, removes: ['batteryCover'], was: { batteryCover: [3.45, 8.27, -2.02] } },
      { part: 'batteryNegative', do: 'Loosen the nut of the negative clamp, lift the clamp off its post and tuck the cable away.', tools: ['gloves', 'glasses', 'sockets', 'ratchet'], specs: [['Order', 'First off, last on']], stuck: ['Twist the clamp to free it. Don’t pry against the post.', 'The cable must not be able to spring back onto the post.'], view: minusView, pose: minusAside(-35), was: { batteryNegative: [4.54, 7.48, -1.74] } },
      { part: 'batteryShield', do: 'Press the tangs of the positive terminal shield and take it off.', tools: [], view: plusView, motion: { kind: 'pull', out: out.shield }, removes: ['batteryShield'], was: { batteryShield: [2.85, 8.24, -1.57] } },
      { part: 'batteryPositive', with: ['batteryClampCover'], do: 'Open the clamp cover, loosen the nut of the positive clamp and lift the clamp off.', tools: ['sockets', 'ratchet'], stuck: ['Close the cover again, so that the clamp can’t touch metal.'], view: plusView, pose: plusAside(-100, 0), was: { batteryPositive: [2.22, 7.76, -1.31] } },
      { part: 'batteryTrayPanel', do: 'Open the cable clips and take off the extension panel of the battery tray.', tools: [], view: panelView, motion: { kind: 'pull', out: out.panel }, removes: ['batteryTrayPanel'], was: { batteryTrayPanel: [3.45, 6.98, -1] } },
      { part: 'batteryBracketNuts', do: 'Remove the nuts of the battery hold-down.', tools: ['sockets', 'ratchet', 'extension'], view: above, motion: { kind: 'pull', out: out.nuts }, removes: ['batteryBracketNuts'], was: { batteryBracketNuts: [3.45, 8.11, -2.3] } },
      { part: 'batteryBracket', do: 'Take the hold-down off. Keep it away from both posts.', tools: [], view: above, motion: { kind: 'pull', out: out.strap }, removes: ['batteryBracket'], was: { batteryBracket: [3.45, 8.08, -2.3] } },
      { part: 'battery', do: 'Lift the battery out of its tray and bring it forward from under the cowl. Keep it level.', tools: ['workGloves'], stuck: ['It is heavy. Hold it with both hands, close to your body.'], view: above, motion: { kind: 'pull', out: out.battery }, removes: ['battery'], was: { battery: [3.45, 7.21, -2.1] } },
    ],
  },
  batteryOn: {
    name: 'Fit the new battery', safety: ['batteryShort', 'batteryGas', 'batteryAcid'], supplies: ['New battery'],
    steps: [
      { part: 'battery', do: 'Set the new battery in the tray, with its posts on the same sides as before.', tools: ['workGloves'], stuck: ['Hold the cables out of the way.', 'If it rocks, look for something under it.'], view: above, motion: { kind: 'fit', out: out.battery }, fits: ['battery'], was: { battery: [3.45, 7.21, -2.1] } },
      { part: 'batteryBracket', do: 'Lay the hold-down across the battery.', tools: [], view: above, motion: { kind: 'fit', out: out.strap }, fits: ['batteryBracket'], was: { batteryBracket: [3.45, 8.08, -2.3] } },
      { part: 'batteryBracketNuts', do: 'Fit the hold-down nuts and tighten them.', tools: ['sockets', 'extension', 'torqueIn'], specs: [clampNut], stuck: ['Try to rock the battery. It must not move.'], view: above, motion: { kind: 'fit', out: out.nuts }, fits: ['batteryBracketNuts'], was: { batteryBracketNuts: [3.45, 8.11, -2.3] } },
      { part: 'batteryTrayPanel', do: 'Fit the extension panel of the tray and clip the cables to it.', tools: [], view: panelView, motion: { kind: 'fit', out: out.panel }, fits: ['batteryTrayPanel'], was: { batteryTrayPanel: [3.45, 6.98, -1] } },
      { part: 'batteryPositive', with: ['batteryClampCover'], do: 'Clean the positive clamp, push it all the way down its post, tighten it and close its cover.', tools: ['terminalBrush', 'gloves', 'glasses', 'sockets', 'torqueIn'], specs: [clampNut], stuck: ['Dirt in the clamp can keep the car from starting.', 'Don’t let the tool touch the body or the hold-down.'], view: plusView, pose: plusAside(0, 0), was: { batteryPositive: [2.22, 7.76, -1.31] } },
      { part: 'batteryShield', do: 'Push the positive terminal shield on until its tangs snap in.', tools: [], view: plusView, motion: { kind: 'fit', out: out.shield }, fits: ['batteryShield'], was: { batteryShield: [2.85, 8.24, -1.57] } },
      { part: 'batteryNegative', do: 'Check that everything is still switched off. Push the negative clamp down its post and tighten it.', tools: ['sockets', 'torqueIn'], specs: [clampNut, ['Order', 'First off, last on']], stuck: ['Wait at least a minute after it was taken off, or the windows can’t be set later.'], view: minusView, pose: minusAside(0), was: { batteryNegative: [4.54, 7.48, -1.74] } },
      { part: 'batteryCover', do: 'Put the cover on the battery.', tools: [], view: above, motion: { kind: 'fit', out: out.cover }, fits: ['batteryCover'], was: { batteryCover: [3.45, 8.27, -2.02] } },
    ],
  },
  airCleanerOn: {
    name: 'Fit the air cleaner', safety: ['openEngine'],
    steps: [
      { part: 'airCleaner', with: ['airFlowSensor'], do: 'Push both pegs of the air cleaner into the rubber grommets of the bracket, with the intake duct in place.', tools: [], specs: [['Pegs', '2']], stuck: ['Feel that both pegs are in. A loose air cleaner rattles.'], view: cleanerView, motion: { kind: 'fit', out: out.up }, fits: ['airCleaner', 'airFlowSensor'], was: { airCleaner: [3.54, 8.34, 0.93] } },
      { part: 'airCleanerRetainer', do: 'Hook the rubber retaining ring onto the air cleaner.', tools: [], view: pcvView, motion: { kind: 'fit', out: out.ring }, fits: ['airCleanerRetainer'], was: { airCleanerRetainer: [2.36, 7.8, -0.35] } },
      { part: 'pcvHose', do: 'Wipe the coupling of the PCV hose and its place clean of oil, then push the hose on until it clicks.', tools: ['rags'], view: pcvView, pose: pcvAside(0), was: { pcvHose: [1.15, 8.12, 0.6] } },
      { part: 'airOutletPipe', do: 'Take the rag out of the throttle body, push the outlet pipe on at both ends and tighten its clips.', tools: ['flat?'], specs: [['Torque', 'No value given. Snug, by hand']], stuck: ['A pipe that leaks air makes the engine run badly.'], view: airView, motion: { kind: 'fit', out: out.pipe }, fits: ['airOutletPipe'], was: { airOutletPipe: [1.96, 8.06, 3.29] } },
      { part: 'airFlowConnector', do: 'Plug in the mass air flow sensor until it clicks.', tools: [], view: airView, pose: plugAside(0), was: { airFlowConnector: [1.45, 4.74, 1.29] } },
    ],
  },
  learnBattery: {
    name: 'Set the car up again', safety: ['running', 'fumes', 'windowPinch'],
    steps: [
      { do: 'Take all tools out of the engine bay. Start the engine and let it idle for 3 minutes.', stuck: ['The engine computer has lost its idle values and learns them again now.'], view: above },
      { do: 'When the engine is warm, hold it at 1,200 rpm for about 2 minutes.', view: above },
      { part: 'doorFrontWindow', do: 'Hold the close button until the window is shut. Let go, then hold it for 3 more seconds.', stuck: ['Do this and the next step for each power window.'], view: car },
      { part: 'doorFrontWindow', do: 'Press the open button briefly to its second stop, then the close button. The window must go down and up by itself.', stuck: ['If it doesn’t close by itself, do both steps again.'], view: car },
      { do: 'Close the hood. Enter the radio code and set the clock.', area: 'car', view: car },
      { area: 'car', do: 'Drive about 5 miles (8 km), some of it slowly and some faster.', stuck: ['The idle can be a little uneven until then.'], view: car },
    ],
  },
};
