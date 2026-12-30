// Front brake pads for the 2007 Opel Zafira B 1.9 CDTI (308 mm vented discs, 28 Nm guide pins, 110 Nm wheel bolts).
const wheel = { from: [17, 5.2, 5], at: [7.6, 3.16, 0] }, brake = { from: [15.5, 5.4, -6.5], at: [7.1, 3.16, -1.2] };
const inside = { from: [1.5, 3.6, -7.8], at: [6.8, 3.16, -1.2] }, car = { from: [31, 14, 19], at: [2, 5, -11], wide: true };
const standView = { from: [16, 4.2, 3.5], at: [4.6, 1.5, -4.8] };
const boltsOut = [[0.6, 0, 0], [2.6, 0, 0]], off = [[1.6, 0, 0], [5, 0, 0]], cap = [[0.5, 0, 0], [2.5, 0, 0]];
const pinOut = [[-0.5, 0, 0], [-2.2, 0, 0]], calOut = [[0, 0, -1.2], [0, 1.4, -2.4]], back = [[0, 0, -0.5], [0, 0, -2.4]];
const chocksOut = [[-2, 0, 0], [-4, 0, 0]], standIn = [[1.5, 0, 0], [4.5, 0, 0]];
const five = ['Wheel bolts', '5 per wheel'];

export default {
  padsReady: {
    name: 'Before you start', safety: ['oneSide'],
    steps: [
      { part: 'wheelCapFront', do: 'Pry off the wheel center cap if it covers the wheel bolts.', tools: ['flat?'], view: wheel, motion: { kind: 'pull', out: cap }, removes: ['wheelCapFront'], was: { wheelCapFront: [8.12, 3.16, 0] } },
      { part: 'wheelBoltsFront', do: 'With the front tires on the ground, loosen the five wheel bolts half a turn.', tools: ['lugWrench', 'lockKey'], specs: [five], view: wheel, was: { wheelBoltsFront: [8.09, 3.21, 0] } },
      { part: 'brakeReservoir', do: 'Check the brake fluid level. If it is right at MAX, draw a little out before pushing the caliper pistons back.', tools: ['rags', 'gloves'], area: 'bay', view: { from: [4.5, 13.5, 4], at: [1.45, 8.2, -2.1] }, was: { brakeReservoir: [1.45, 8.37, -2.15] } },
    ],
  },
  raiseFrontStands: {
    name: 'Raise the front onto jack stands', safety: ['stands', 'jackPlace', 'blockWheels'],
    steps: [
      { do: 'Park on hard, level ground, set the parking brake and leave the gearbox in first gear.', tools: [], view: car, area: 'car' },
      { part: 'chockFront', do: 'Chock both rear wheels front and back.', tools: ['chocks'], view: { from: [-24, 6, -19], at: [-7.5, 2, -27.0] }, area: 'car', motion: { kind: 'fit', out: chocksOut }, fits: ['chockFront'], was: { chockFront: [-7.6, 0.65, -27.03] } },
      { part: 'jackStandsFront', do: 'Lift the front at the reinforced subframe mounting point and place locked jack stands under both front subframe mounts.', tools: ['jack', 'stands'], stuck: ['Confirm the exact subframe support points on your car before lowering onto stands. Never lift on the oil pan or floor pan.'], view: standView, area: 'car', motion: { kind: 'fit', out: standIn }, fits: ['jackStandsFront'], was: { jackStandsFront: [4.6, 1.19, -4.8] } },
      { part: 'jackStandsFront', do: 'Lower the car onto both stands and push firmly from the side to verify it is rock solid.', tools: ['jack'], view: standView, area: 'car', was: { jackStandsFront: [4.6, 1.19, -4.8] } },
    ],
  },
  padWheelOff: {
    name: 'Remove the front wheel', safety: ['stands'],
    steps: [
      { part: 'wheelBoltsFront', do: 'Unscrew all five wheel bolts while supporting the wheel.', tools: ['lugWrench', 'lockKey'], specs: [five], view: wheel, motion: { kind: 'pull', out: boltsOut }, removes: ['wheelBoltsFront'], was: { wheelBoltsFront: [8.09, 3.21, 0] } },
      { part: 'rimFront', with: ['tireFront'], do: 'Pull the front wheel off the hub.', tools: ['workGloves'], view: wheel, motion: { kind: 'pull', out: off }, removes: ['rimFront', 'tireFront'], was: { rimFront: [7.45, 3.16, 0] } },
    ],
  },
  padsOut: {
    name: 'Remove the old brake pads', safety: ['brakeDust', 'brakeClean', 'stands'],
    steps: [
      { part: 'caliperBoltsFront', do: 'Pry off the dust caps and unscrew both 7 mm hex guide pin bolts.', tools: ['flat', 'hex7?', 'ratchet', 'glasses'], specs: [['Guide pin bolts', '2', 'check']], view: inside, seeThrough: ['wheelLiner', 'frontCrossmember', 'frontLowerArm'], motion: { kind: 'pull', out: pinOut }, removes: ['caliperBoltsFront'], was: { caliperBoltsFront: [6.77, 3.16, -1.16] } },
      { part: 'caliperFront', do: 'Unclip the anti-rattle spring, lift the caliper off the carrier and hang it from the strut spring with cord.', tools: ['cord', 'flat'], stuck: ['Never let the caliper hang by the flexible brake hose.'], view: brake, motion: { kind: 'pull', out: calOut }, removes: ['caliperFront'], was: { caliperFront: [7.19, 3.26, -1.25] } },
      { part: 'padsFront', do: 'Pull both old pads out and check their remaining lining thickness.', tools: ['ruler'], specs: [['Replace at', '2 mm of lining', 'check']], view: brake, motion: { kind: 'pull', out: back }, removes: ['padsFront'], was: { padsFront: [7.43, 3.16, -1.08] } },
      { part: 'brakeFront', do: 'Brush rust off the pad abutment seats in the carrier and inspect the 308 mm disc for cracks, lip wear or minimum thickness.', tools: ['wireBrush', 'rags', 'flashlight'], specs: [['Disc thickness', '25 mm new, 22 mm minimum', 'check']], view: brake, was: { brakeFront: [6.99, 3.16, 0] } },
    ],
  },
  padsIn: {
    name: 'Fit the new brake pads', safety: ['brakeClean', 'stands'], supplies: ['Front brake pad set (both sides)'],
    steps: [
      { part: 'padsFront', do: 'Press the caliper piston slowly back into its bore while watching the fluid reservoir, then seat both new pads in the carrier.', tools: ['pistonTool', 'gloves'], stuck: ['Keep grease and oil strictly away from the friction faces and brake disc.'], view: brake, motion: { kind: 'fit', out: back }, fits: ['padsFront'], was: { padsFront: [7.43, 3.16, -1.08] } },
      { part: 'caliperFront', do: 'Lower the caliper over the new pads and refit the outer retaining spring.', tools: [], view: brake, motion: { kind: 'fit', out: calOut }, fits: ['caliperFront'], was: { caliperFront: [7.19, 3.26, -1.25] } },
      { part: 'caliperBoltsFront', do: 'Clean the guide pins, screw both guide pin bolts in and torque them, then refit their dust caps.', tools: ['hex7?', 'torqueFt'], specs: [['Torque', '21 ft-lb (28 N·m)', 'check']], view: inside, seeThrough: ['wheelLiner', 'frontCrossmember', 'frontLowerArm'], motion: { kind: 'fit', out: pinOut }, fits: ['caliperBoltsFront'], was: { caliperBoltsFront: [6.77, 3.16, -1.16] } },
    ],
  },
  padWheelOn: {
    name: 'Refit the front wheel', safety: ['stands'],
    steps: [
      { part: 'rimFront', with: ['tireFront'], do: 'Brush rust off the hub face and lift the wheel onto the hub.', tools: ['wireBrush', 'workGloves'], view: wheel, motion: { kind: 'fit', out: off }, fits: ['rimFront', 'tireFront'], was: { rimFront: [7.45, 3.16, 0] } },
      { part: 'wheelBoltsFront', do: 'Thread all five wheel bolts in by hand and snug them in a star pattern.', tools: ['lugWrench', 'lockKey'], specs: [five, ['Torque', 'No value given. Snug, by hand']], view: wheel, motion: { kind: 'fit', out: boltsOut }, fits: ['wheelBoltsFront'], was: { wheelBoltsFront: [8.09, 3.21, 0] } },
      { do: 'Repeat the pad replacement on the opposite front wheel.', tools: [], view: { from: [18, 12, 18], at: [0, 3, 0], wide: true } },
    ],
  },
  lowerFrontStands: {
    name: 'Lower the front to the ground', safety: ['stands', 'jackPlace'],
    steps: [
      { part: 'jackStandsFront', do: 'Lift the front slightly with the floor jack, pull both stands clear and lower the car smoothly to the ground.', tools: ['jack'], view: standView, area: 'car', motion: { kind: 'pull', out: standIn }, removes: ['jackStandsFront'], was: { jackStandsFront: [4.6, 1.19, -4.8] } },
      { part: 'chockFront', do: 'Remove the rear wheel chocks.', tools: [], view: { from: [-24, 6, -19], at: [-7.5, 2, -27.0] }, area: 'car', motion: { kind: 'pull', out: chocksOut }, removes: ['chockFront'], was: { chockFront: [-7.6, 0.65, -27.03] } },
    ],
  },
  padsDone: {
    name: 'Before you drive', safety: ['brakePedal', 'brakeFluid'],
    steps: [
      { part: 'wheelBoltsFront', do: 'Torque all five wheel bolts on both front wheels in a star pattern.', tools: ['socket17?', 'lockKey', 'torqueFt'], specs: [['Torque', '81 ft-lb (110 N·m)', 'check']], view: wheel, was: { wheelBoltsFront: [8.09, 3.21, 0] } },
      { part: 'wheelCapFront', do: 'Press the center cap back into the wheel.', tools: [], view: wheel, motion: { kind: 'fit', out: cap }, fits: ['wheelCapFront'], was: { wheelCapFront: [8.12, 3.16, 0] } },
      { part: 'pedals', do: 'Pump the brake pedal slowly several times until it feels completely firm.', tools: [], stuck: ['Never drive if the pedal feels spongy or sinks.'], area: 'cabin', view: { from: [3.6, 8, -13], at: [3.4, 4.2, -5.6] }, was: { pedals: [3.17, 4.13, -5.65] } },
      { part: 'brakeReservoir', do: 'Check the brake fluid level and top up with DOT 4 if needed, then test the brakes gently at low speed.', tools: ['rags'], specs: [['Fluid', 'DOT 4', 'check']], area: 'bay', view: { from: [4.5, 13.5, 4], at: [1.45, 8.2, -2.1] }, was: { brakeReservoir: [1.45, 8.37, -2.15] } },
    ],
  },
};
