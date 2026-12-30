// Change a wheel: written once for both ends of the car, for the car's left. The lifting points and the torque follow the workshop manual.
const chocks = [[-2, 0, 0], [-4, 0, 0]], jack = [[1.2, 0, 0], [4, 0, 0]], cap = [[0.5, 0, 0], [2.5, 0, 0]], nuts = [[0.6, 0, 0], [2.6, 0, 0]], off = [[1.6, 0, 0], [5, 0, 0]];
const four = ['Nuts', '4'], trunk = { from: [13, 14, -50], at: [0, 6.6, -28], wide: true }, car = { from: [30, 14, 18], at: [2, 5, -10], wide: true };

function change(E, z, mark, far) {
  const rim = 'rim' + E, tire = ['tire' + E], nut = 'wheelNuts' + E, lid = 'wheelCap' + E, lift = 'wheelJack' + E, chock = 'chock' + E, point = 'liftPoint' + E;
  const near = { from: [17, 5.4, z + 5], at: [7.8, 3.1, z] }, low = { from: [16.5, 2.4, mark + 5], at: [7.2, 1.3, mark] }, across = { from: [-23, 6, far + 8], at: [-7.4, 2, far] };
  return {
    ['wheelReady' + E]: {
      name: 'Secure the car', safety: ['wheelTraffic', 'jackPlace'],
      steps: [
        { do: 'Park on hard, level ground. Switch the ignition off, set the parking brake and shift into reverse gear.', tools: [], view: car },
        { do: 'Take the jack, the lug wrench and the spare wheel out of the trunk. Have everyone get out of the car.', tools: ['carJack', 'lugWrench'], stuck: ['Don’t use a jack that is bent, dry or dirty on its thread.'], area: 'trunk', view: trunk },
        { part: chock, do: 'Block the wheel diagonally opposite, in front and behind.', tools: ['wheelChocks'], view: across, motion: { kind: 'fit', out: chocks }, fits: [chock], was: { chockFront: [-7.37, 0.65, -26.8], chockRear: [-7.37, 0.65, 0] } },
      ],
    },
    ['wheelOff' + E]: {
      name: 'Take the wheel off', safety: ['wheelJackOnly', 'jackPlace'],
      steps: [
        { part: lid, do: 'Pry off the center cap or wheel cover if it hides the nuts.', tools: ['flat?'], view: near, motion: { kind: 'pull', out: cap }, removes: [lid], was: { wheelCapFront: [8.03, 3.08, 0], wheelCapRear: [8.01, 3.08, -26.8] } },
        { part: nut, do: 'With the tire still on the ground, loosen each nut half a turn.', tools: ['lugWrench'], specs: [four, ['Turn', 'Counterclockwise']], view: near, was: { wheelNutsFront: [8.03, 3.08, 0], wheelNutsRear: [8.01, 3.08, -26.8] } },
        { part: point, do: 'Find the lifting point nearest to the wheel. It is a reinforced part of the sill’s lower edge.', stuck: ['Wipe the sill clean if you can’t see it.', 'Go by the marks on your car, not by this picture.', 'Rust there? Don’t jack the car up.'], view: low, was: { liftPointFront: [7.2, 1.92, -4.8], liftPointRear: [7.2, 1.92, -20.9] } },
        { part: lift, do: 'Set the jack upright under the lifting point, flat on the ground. Turn it up until it touches the sill.', tools: ['carJack'], stuck: ['Put nothing between the jack and the car, or under the jack.'], view: low, motion: { kind: 'fit', out: jack }, fits: [lift], was: { wheelJackFront: [7.2, 0.86, -4.8], wheelJackRear: [7.2, 0.86, -20.9] } },
        { part: lift, do: 'Raise the car until the tire is just clear of the ground.', tools: ['carJack'], stuck: ['If the jack leans, let the car down and start again.'], view: low, was: { wheelJackFront: [7.2, 0.86, -4.8], wheelJackRear: [7.2, 0.86, -20.9] } },
        { part: nut, do: 'Unscrew the four nuts. Take the top ones off last.', tools: ['lugWrench'], specs: [four], view: near, motion: { kind: 'pull', out: nuts }, removes: [nut], was: { wheelNutsFront: [8.03, 3.08, 0], wheelNutsRear: [8.01, 3.08, -26.8] } },
        { part: rim, with: tire, do: 'Pull the wheel straight off and lay it down flat, outer side up.', tools: ['workGloves'], view: near, motion: { kind: 'pull', out: off }, removes: [rim, ...tire], was: { rimFront: [7.36, 3.07, 0], rimRear: [7.33, 3.07, -26.8] } },
      ],
    },
    ['wheelOn' + E]: {
      name: 'Fit the wheel', safety: ['wheelJackOnly'],
      steps: [
        { part: 'brake' + E, do: 'Clean the faces where the wheel and the hub touch.', tools: ['wireBrush', 'rags', 'glasses'], stuck: ['Dirt there lets the nuts come loose while you drive.', 'Keep oil and grease off the brake disc.'], view: near, was: { brakeFront: [7.15, 3.08, 0], brakeRear: [7.12, 3.08, -26.8] } },
        { part: rim, with: tire, do: 'Lift the wheel onto the four studs.', tools: ['workGloves'], view: near, motion: { kind: 'fit', out: off }, fits: [rim, ...tire], was: { rimFront: [7.36, 3.07, 0], rimRear: [7.33, 3.07, -26.8] } },
        { part: nut, do: 'Screw on all four nuts by hand, tapered end toward the wheel. Then snug them crosswise.', tools: ['lugWrench'], specs: [four, ['Torque', 'No value given. Snug, by hand']], view: near, motion: { kind: 'fit', out: nuts }, fits: [nut], was: { wheelNutsFront: [8.03, 3.08, 0], wheelNutsRear: [8.01, 3.08, -26.8] } },
        { part: lift, do: 'Let the car down until it stands on the tire, and take the jack away.', tools: ['carJack'], view: low, motion: { kind: 'pull', out: jack }, removes: [lift], was: { wheelJackFront: [7.2, 0.86, -4.8], wheelJackRear: [7.2, 0.86, -20.9] } },
        { part: nut, do: 'Tighten the nuts crosswise.', tools: ['sockets', 'torqueFt'], specs: [['Torque', '80 ft-lb (108 N·m)']], view: near, was: { wheelNutsFront: [8.03, 3.08, 0], wheelNutsRear: [8.01, 3.08, -26.8] } },
        { part: lid, do: 'Push the center cap or wheel cover back on.', tools: [], stuck: ['It may not fit the spare. Keep it in the trunk.'], view: near, motion: { kind: 'fit', out: cap }, fits: [lid], was: { wheelCapFront: [8.03, 3.08, 0], wheelCapRear: [8.01, 3.08, -26.8] } },
        { part: chock, do: 'Take the chocks away.', tools: [], view: across, motion: { kind: 'pull', out: chocks }, removes: [chock], was: { chockFront: [-7.37, 0.65, -26.8], chockRear: [-7.37, 0.65, 0] } },
        { part: 'tire' + E, do: 'Check the tire pressure against the label on the car.', tools: ['tireGauge'], specs: [['Compact spare', '50 mph (80 km/h) at most', 'check']], stuck: ['Drive only as far as you must on a compact spare.'], view: near, was: { tireFront: [7.35, 3.07, 0], tireRear: [7.32, 3.07, -26.8] } },
      ],
    },
  };
}

export default { ...change('Front', 0, -4.8, -26.8), ...change('Rear', -26.8, -20.9, 0) };
