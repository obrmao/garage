// Change a wheel on the 2007 Opel Zafira B (5x110 wheel bolts, 110 Nm, sill jacking notches).
const chocks = [[-2, 0, 0], [-4, 0, 0]], jack = [[1.2, 0, 0], [4, 0, 0]], cap = [[0.5, 0, 0], [2.5, 0, 0]], bolts = [[0.6, 0, 0], [2.6, 0, 0]], wheel = [[1.6, 0, 0], [5, 0, 0]];
const five = ['Wheel bolts', '5'], trunk = { from: [14, 15, -52], at: [0, 7, -30], wide: true }, car = { from: [31, 14, 19], at: [2, 5, -11], wide: true };

function change(E, z, mark, far) {
  const rim = 'rim' + E, all = ['tire' + E], bolt = 'wheelBolts' + E, lid = 'wheelCap' + E, jackId = 'wheelJack' + E, chock = 'chock' + E, point = 'jackPoint' + E;
  const near = { from: [17.5, 5.6, z + 5], at: [7.6, 3.16, z] }, low = { from: [18, 3.4, mark + 5], at: [8.0, 1.5, mark] }, across = { from: [-24, 6, far + 8], at: [-7.5, 2, far] };
  return {
    ['wheelReady' + E]: {
      name: 'Secure the car', safety: ['wheelTraffic', 'wheelJackPlace'],
      steps: [
        { do: 'Park on hard, level ground with the front wheels straight. Switch off the ignition, pull the parking brake firmly and put the gearbox in first or reverse.', tools: [], view: car },
        { do: 'Get the jack, lug wrench and spare wheel out. Have everyone step out of the car.', tools: ['carJack', 'lugWrench', 'lockKey'], area: 'trunk', view: trunk },
        { part: chock, do: 'Chock the wheel diagonally opposite, both in front and behind the tire.', tools: ['wheelChocks'], view: across, motion: { kind: 'fit', out: chocks }, fits: [chock], was: { chockFront: [-7.6, 0.65, -27.03], chockRear: [-7.6, 0.65, 0] } },
      ],
    },
    ['wheelOff' + E]: {
      name: 'Remove the wheel', safety: ['wheelJackOnly', 'wheelJackPlace'],
      steps: [
        { part: lid, do: 'Pry off the wheel trim or center cap if it hides the wheel bolts.', tools: ['flat?'], view: near, motion: { kind: 'pull', out: cap }, removes: [lid], was: { wheelCapFront: [8.12, 3.16, 0], wheelCapRear: [8.23, 3.16, -27.03] } },
        { part: bolt, do: 'With the tire still on the ground, crack all five wheel bolts loose half a turn counterclockwise.', tools: ['lugWrench', 'lockKey'], specs: [five], view: near, was: { wheelBoltsFront: [8.09, 3.21, 0], wheelBoltsRear: [8.2, 3.21, -27.03] } },
        { part: point, do: 'Locate the reinforced jacking notch stamped into the lower sill nearest the wheel.', stuck: ['Its position here is an estimate—align with the actual notch on your sill. Do not lift on rusted metal.'], view: low, was: { jackPointFront: [8.6, 2.38, -6.4], jackPointRear: [8.6, 2.38, -21.8] } },
        { part: jackId, do: 'Set the scissor jack upright under the sill notch with its base flat on solid ground and raise it until it seats cleanly.', tools: ['carJack'], view: low, motion: { kind: 'fit', out: jack }, fits: [jackId], was: { wheelJackFront: [7.9, 1.01, -6.4], wheelJackRear: [7.9, 1.01, -21.8] } },
        { part: jackId, do: 'Crank the jack up until the tire just clears the ground.', tools: ['carJack'], stuck: ['If the jack tilts, lower immediately and reposition.'], view: low, was: { wheelJackFront: [7.9, 1.01, -6.4], wheelJackRear: [7.9, 1.01, -21.8] } },
        { part: bolt, do: 'Unscrew all five wheel bolts, taking the top bolt out last so the wheel does not tilt off.', tools: ['lugWrench', 'lockKey'], specs: [five], view: near, motion: { kind: 'pull', out: bolts }, removes: [bolt], was: { wheelBoltsFront: [8.09, 3.21, 0], wheelBoltsRear: [8.2, 3.21, -27.03] } },
        { part: rim, with: all, do: 'Pull the wheel straight off the hub and lay it flat on the ground.', tools: ['workGloves'], view: near, motion: { kind: 'pull', out: wheel }, removes: [rim, ...all], was: { rimFront: [7.45, 3.16, 0], rimRear: [7.56, 3.16, -27.03] } },
      ],
    },
    ['wheelOn' + E]: {
      name: 'Fit the wheel', safety: ['wheelJackOnly'],
      steps: [
        { part: 'brake' + E, do: 'Brush loose rust and dirt off the hub mounting face.', tools: ['wireBrush', 'rags', 'glasses'], view: near, was: { brakeFront: [6.99, 3.16, 0], brakeRear: [7.1, 3.16, -27.03] } },
        { part: rim, with: all, do: 'Lift the wheel onto the center hub spigot and line up the five bolt holes.', tools: ['workGloves'], view: near, motion: { kind: 'fit', out: wheel }, fits: [rim, ...all], was: { rimFront: [7.45, 3.16, 0], rimRear: [7.56, 3.16, -27.03] } },
        { part: bolt, do: 'Thread all five wheel bolts in by hand and snug them in a star pattern.', tools: ['lugWrench', 'lockKey'], specs: [five, ['Torque', 'No value given. Snug, by hand']], view: near, motion: { kind: 'fit', out: bolts }, fits: [bolt], was: { wheelBoltsFront: [8.09, 3.21, 0], wheelBoltsRear: [8.2, 3.21, -27.03] } },
        { part: jackId, do: 'Lower the car until the tire carries the weight, then remove the jack.', tools: ['carJack'], view: low, motion: { kind: 'pull', out: jack }, removes: [jackId], was: { wheelJackFront: [7.9, 1.01, -6.4], wheelJackRear: [7.9, 1.01, -21.8] } },
        { part: bolt, do: 'Torque all five wheel bolts in a star pattern.', tools: ['socket17?', 'lockKey', 'torqueFt'], specs: [['Torque', '81 ft-lb (110 N·m)', 'check']], view: near, was: { wheelBoltsFront: [8.09, 3.21, 0], wheelBoltsRear: [8.2, 3.21, -27.03] } },
        { part: lid, do: 'Press the center cap or wheel cover back on.', tools: [], view: near, motion: { kind: 'fit', out: cap }, fits: [lid], was: { wheelCapFront: [8.12, 3.16, 0], wheelCapRear: [8.23, 3.16, -27.03] } },
        { part: chock, do: 'Remove the wheel chocks.', tools: [], view: across, motion: { kind: 'pull', out: chocks }, removes: [chock], was: { chockFront: [-7.6, 0.65, -27.03], chockRear: [-7.6, 0.65, 0] } },
        { part: 'tire' + E, do: 'Check tire pressure against the fuel-flap label and recheck wheel bolt tightness after 50 km.', tools: ['tireGauge'], view: near, was: { tireFront: [7.44, 3.16, 0], tireRear: [7.55, 3.16, -27.03] } },
      ],
    },
  };
}

export default { ...change('Front', 0, -6.4, -27.03), ...change('Rear', -27.03, -21.8, 0) };
