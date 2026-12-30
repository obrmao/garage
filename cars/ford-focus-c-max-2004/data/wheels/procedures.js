// Change a wheel: written once for both ends of the car, for the car's left. The jacking points follow the owner's handbook, the torques the workshop manual.
const chocks = [[-2, 0, 0], [-4, 0, 0]], jack = [[1.2, 0, 0], [4, 0, 0]], cap = [[0.5, 0, 0], [2.5, 0, 0]], nuts = [[0.6, 0, 0], [2.6, 0, 0]], wheel = [[1.6, 0, 0], [5, 0, 0]];
const nutTorques = [['Torque', '66 ft-lb (90 N·m): gold, steel wheel'], ['Torque', '81 ft-lb (110 N·m): with washer, alloy wheel'], ['Torque', '96 ft-lb (130 N·m): silver, or one-piece alloy']];
const five = ['Nuts', '5'], trunk = { from: [14, 15, -50], at: [0, 7, -28], wide: true }, car = { from: [30, 14, 18], at: [2, 5, -10], wide: true };

function change(E, z, mark, far) {
  const rim = 'rim' + E, all = ['tire' + E], nut = 'wheelNuts' + E, lid = 'wheelCap' + E, jackId = 'wheelJack' + E, chock = 'chock' + E, point = 'jackPoint' + E;
  const near = { from: [17.5, 5.6, z + 5], at: [8, 3.2, z] }, low = { from: [18, 3.4, mark + 5], at: [8.2, 1.5, mark] }, across = { from: [-24, 6, far + 8], at: [-7.6, 2, far] };
  return {
    ['wheelReady' + E]: {
      name: 'Secure the car', safety: ['wheelTraffic', 'wheelJackPlace'],
      steps: [
        { do: 'Park on hard, level ground with the front wheels straight. Switch the ignition off, set the parking brake and shift into first or reverse gear.', tools: [], view: car },
        { do: 'Take the jack, the wheel brace and the spare wheel out from under the trunk floor. Have everyone get out of the car.', tools: ['carJack', 'lugWrench', 'lockKey'], specs: [['Factory spare', '125/85 R16, for short drives only']], stuck: ['A car with a tire repair kit may have no jack and no spare.', 'Don’t use a jack that is bent, dry or dirty on its thread.'], area: 'trunk', view: trunk },
        { part: chock, do: 'Block the wheel diagonally opposite, in front and behind.', tools: ['wheelChocks'], view: across, motion: { kind: 'fit', out: chocks }, fits: [chock], was: { chockFront: [-7.7, 0.65, -26.4], chockRear: [-7.7, 0.65, 0] } },
      ],
    },
    ['wheelOff' + E]: {
      name: 'Take the wheel off', safety: ['wheelJackOnly', 'wheelJackPlace'],
      steps: [
        { part: lid, do: 'Pry off the wheel cover or center cap if it hides the nuts.', tools: ['flat?'], view: near, motion: { kind: 'pull', out: cap }, removes: [lid], was: { wheelCapFront: [8.36, 3.16, 0], wheelCapRear: [8.34, 3.16, -26.4] } },
        { part: nut, do: 'With the tire still on the ground, loosen each nut half a turn.', tools: ['lugWrench', 'lockKey'], specs: [five, ['Turn', 'Counterclockwise']], stuck: ['Never heat a nut that is stuck. It can damage the wheel and the hub.'], view: near, was: { wheelNutsFront: [8.34, 3.2, 0], wheelNutsRear: [8.33, 3.2, -26.4] } },
        { part: point, do: 'Find the indentation in the sill nearest to the wheel. The jack goes under the sill there and nowhere else.', stuck: ['Wipe the sill clean if you can’t see it.', 'Its place in this picture is an estimate. Go by the mark on your car.', 'No mark, or rust there? Don’t jack the car up.'], view: low, was: { jackPointFront: [8.67, 2.38, -6.4], jackPointRear: [8.67, 2.38, -21.2] } },
        { part: jackId, do: 'Set the jack upright under the mark, with its base flat on the ground. Turn it up until it touches the sill.', tools: ['carJack'], stuck: ['Put nothing between the jack and the car, or under the jack. On soft ground, move the car.'], view: low, motion: { kind: 'fit', out: jack }, fits: [jackId], was: { wheelJackFront: [8.1, 1.01, -6.4], wheelJackRear: [8.1, 1.01, -21.2] } },
        { part: jackId, do: 'Raise the car until the tire is just clear of the ground.', tools: ['carJack'], stuck: ['If the jack leans, let the car down and start again.'], view: low, was: { wheelJackFront: [8.1, 1.01, -6.4], wheelJackRear: [8.1, 1.01, -21.2] } },
        { part: nut, do: 'Unscrew the five nuts. Take the top one off last.', tools: ['lugWrench', 'lockKey'], specs: [five], view: near, motion: { kind: 'pull', out: nuts }, removes: [nut], was: { wheelNutsFront: [8.34, 3.2, 0], wheelNutsRear: [8.33, 3.2, -26.4] } },
        { part: rim, with: all, do: 'Pull the wheel straight off and lay it down flat, outer side up.', tools: ['workGloves'], view: near, motion: { kind: 'pull', out: wheel }, removes: [rim, ...all], was: { rimFront: [7.69, 3.16, 0], rimRear: [7.67, 3.16, -26.4] } },
      ],
    },
    ['wheelOn' + E]: {
      name: 'Fit the wheel', safety: ['wheelJackOnly'],
      steps: [
        { part: 'brake' + E, do: 'Brush rust and dirt off the faces where the wheel and the hub touch.', tools: ['wireBrush', 'rags', 'glasses'], stuck: ['Dirt there lets the nuts come loose while you drive.', 'Keep oil and grease off the brake disc.'], view: near, was: { brakeFront: [7.41, 3.16, 0], brakeRear: [7.39, 3.16, -26.4] } },
        { part: rim, with: all, do: 'Lift the wheel onto the five studs.', tools: ['workGloves'], stuck: ['An arrow on the tire must point the way it rolls forward.'], view: near, motion: { kind: 'fit', out: wheel }, fits: [rim, ...all], was: { rimFront: [7.69, 3.16, 0], rimRear: [7.67, 3.16, -26.4] } },
        { part: nut, do: 'Screw on all five nuts by hand, cone toward the wheel. Then snug them, every second one in turn.', tools: ['lugWrench', 'lockKey'], specs: [five, ['Torque', 'No value given. Snug, by hand']], stuck: ['Use the nuts made for this wheel. Alloy and steel wheels can need different ones.'], view: near, motion: { kind: 'fit', out: nuts }, fits: [nut], was: { wheelNutsFront: [8.34, 3.2, 0], wheelNutsRear: [8.33, 3.2, -26.4] } },
        { part: jackId, do: 'Let the car down until it stands on the tire, and take the jack away.', tools: ['carJack'], view: low, motion: { kind: 'pull', out: jack }, removes: [jackId], was: { wheelJackFront: [8.1, 1.01, -6.4], wheelJackRear: [8.1, 1.01, -21.2] } },
        { part: nut, do: 'Tighten the nuts, every second one in turn.', tools: ['sockets', 'lockKey', 'torqueFt'], specs: nutTorques, stuck: ['Not sure which nuts you have? Ask a Ford dealer.'], view: near, was: { wheelNutsFront: [8.34, 3.2, 0], wheelNutsRear: [8.33, 3.2, -26.4] } },
        { part: lid, do: 'Push the wheel cover or center cap back on.', tools: [], view: near, motion: { kind: 'fit', out: cap }, fits: [lid], was: { wheelCapFront: [8.36, 3.16, 0], wheelCapRear: [8.34, 3.16, -26.4] } },
        { part: chock, do: 'Take the chocks away.', tools: [], view: across, motion: { kind: 'pull', out: chocks }, removes: [chock], was: { chockFront: [-7.7, 0.65, -26.4], chockRear: [-7.7, 0.65, 0] } },
        { part: 'tire' + E, do: 'Check the tire pressure against the label on the car. Have the nuts checked again soon.', tools: ['tireGauge'], specs: [['Temporary spare', '50 mph (80 km/h) at most', 'check']], stuck: ['With the temporary spare, drive only as far as you must.'], view: near, was: { tireFront: [7.68, 3.16, 0], tireRear: [7.65, 3.16, -26.4] } },
      ],
    },
  };
}

export default { ...change('Front', 0, -6.4, -26.4), ...change('Rear', -26.4, -21.2, 0) };
