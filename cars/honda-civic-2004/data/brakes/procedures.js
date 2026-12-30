// Front brake pads. Order, torques and limits follow the workshop manual of the same body with the 1.7 engine.
const wheel = { from: [17, 5.2, 5], at: [7.8, 3.1, 0] }, brake = { from: [15, 5.4, -6], at: [7, 3.1, -1] }, inside = { from: [1.5, 3.6, -7.5], at: [6.8, 3, -1.1] };
const nuts = [[0.6, 0, 0], [2.6, 0, 0]], off = [[1.6, 0, 0], [5, 0, 0]], cap = [[0.5, 0, 0], [2.5, 0, 0]], bolt = [[-0.5, 0, 0], [-2.2, 0, 0]], back = [[0, 0, -0.5], [0, 0.3, -2.6]], four = ['Nuts', '4 per wheel'];
const swing = deg => ({ parts: ['caliperFront', 'caliperPiston'], pivot: [6.65, 3.795, -1.27], axis: [1, 0, 0], deg }), tire = ['tireFront'];

export default {
  padsReady: {
    name: 'Before you start', safety: ['oneSide'],
    steps: [
      { part: 'wheelCapFront', do: 'Pry off the center cap or wheel cover if it hides the nuts.', tools: ['flat?'], view: wheel, motion: { kind: 'pull', out: cap }, removes: ['wheelCapFront'], was: { wheelCapFront: [8.03, 3.08, 0] } },
      { part: 'wheelNutsFront', do: 'With the tires on the ground, loosen the nuts of both front wheels half a turn.', tools: ['lugWrench'], specs: [four], view: wheel, was: { wheelNutsFront: [8.03, 3.08, 0] } },
      { part: 'brakeReservoir', do: 'Look at the brake fluid. If the reservoir is full, take a little out: pushing the pistons back raises the level.', tools: ['rags', 'gloves'], stuck: ['Brake fluid takes off paint. Wash a spill off with water at once.'], area: 'bay', view: { from: [5, 13, 4.5], at: [3.5, 7.6, -2] }, was: { brakeReservoir: [3.51, 7.59, -2.05] } },
    ],
  },
  padWheelOff: {
    name: 'Take the wheel off', safety: ['stands'],
    steps: [
      { part: 'wheelNutsFront', do: 'Unscrew the four nuts.', tools: ['lugWrench'], specs: [four], view: wheel, motion: { kind: 'pull', out: nuts }, removes: ['wheelNutsFront'], was: { wheelNutsFront: [8.03, 3.08, 0] } },
      { part: 'rimFront', with: tire, do: 'Pull the wheel straight off.', tools: ['workGloves'], view: wheel, motion: { kind: 'pull', out: off }, removes: ['rimFront', ...tire], was: { rimFront: [7.36, 3.07, 0] } },
    ],
  },
  padsOut: {
    name: 'Take the old pads out', safety: ['brakeDust', 'brakeClean', 'stands'],
    steps: [
      { part: 'caliperBolt', do: 'Unscrew the lower bolt of the caliper.', tools: ['sockets', 'ratchet', 'wrenches', 'glasses'], stuck: ['Hold the pin with a wrench if it turns too.'], view: inside, seeThrough: ['wheelLiner', 'frontCrossmember', 'frontLowerArm'], motion: { kind: 'pull', out: bolt }, removes: ['caliperBolt'], was: { caliperBolt: [6.81, 2.35, -1.27] } },
      { part: 'caliperFront', with: ['caliperPiston'], do: 'Swing the caliper up around its upper pin and tie it there.', tools: ['cord'], stuck: ['Don’t stretch or twist the brake hose.', 'Look at the hose and the rubber boots of the pins. Cracked ones have to be replaced.'], view: brake, pose: swing(80), was: { caliperFront: [7.17, 3.07, -1.3] } },
      { part: 'padShims', do: 'Take off the shims. Note which one sits where.', tools: [], view: brake, motion: { kind: 'pull', out: back }, removes: ['padShims'], was: { padShims: [7.34, 3.08, -1.03] } },
      { part: 'padsFront', do: 'Pull both pads out and measure the lining.', tools: ['ruler'], specs: [['New', '0.37–0.41 in (9.5–10.5 mm)'], ['Replace at', '0.06 in (1.6 mm)']], stuck: ['Measure only the lining, not the steel plate behind it.'], view: brake, motion: { kind: 'pull', out: back }, removes: ['padsFront'], was: { padsFront: [7.34, 3.08, -1.03] } },
      { part: 'padRetainers', do: 'Unclip the pad retainers.', tools: ['flat'], view: brake, motion: { kind: 'pull', out: back }, removes: ['padRetainers'], was: { padRetainers: [7.33, 3.07, -1.03] } },
      { part: 'brakeFront', do: 'Wipe the caliper and its bracket clean. Look for cracks and deep grooves in the disc.', tools: ['rags', 'flashlight'], stuck: ['A cracked or badly grooved disc has to be replaced first.'], view: brake, was: { brakeFront: [7.15, 3.08, 0] } },
    ],
  },
  padsIn: {
    name: 'Fit the new pads', safety: ['brakeClean', 'stands'], supplies: ['Front brake pads, one set for both sides', 'Brake grease, Molykote M77 or the same kind'],
    steps: [
      { part: 'padRetainers', do: 'Grease the retainers thinly where they touch the bracket, and clip them in. Wipe off what comes out.', tools: ['rags', 'gloves'], view: brake, motion: { kind: 'fit', out: back }, fits: ['padRetainers'], was: { padRetainers: [7.33, 3.07, -1.03] } },
      { part: 'padsFront', do: 'Grease the backs of the pads thinly and push both pads in.', tools: ['gloves'], stuck: ['The pad with the wear indicator goes on the inside.', 'Touch neither the lining nor the disc with grease.'], view: brake, motion: { kind: 'fit', out: back }, fits: ['padsFront'], was: { padsFront: [7.34, 3.08, -1.03] } },
      { part: 'padShims', do: 'Grease both sides of the shims thinly and put them back where they were.', tools: ['gloves'], view: brake, motion: { kind: 'fit', out: back }, fits: ['padShims'], was: { padShims: [7.34, 3.08, -1.03] } },
      { part: 'caliperPiston', do: 'Push the piston slowly all the way into the caliper.', tools: ['pistonTool'], stuck: ['Watch the fluid reservoir. It must not overflow.', 'The rubber boot must not be pinched.'], view: brake, pose: swing(80), was: { caliperPiston: [6.92, 3.08, -1.07] } },
      { part: 'caliperFront', with: ['caliperPiston'], do: 'Swing the caliper down over the pads.', tools: [], stuck: ['If it doesn’t fit, push the piston in further. Don’t force it.'], view: brake, pose: swing(0), was: { caliperFront: [7.17, 3.07, -1.3] } },
      { part: 'caliperBolt', do: 'Screw the lower bolt in and tighten it.', tools: ['sockets', 'wrenches', 'torqueFt'], specs: [['Torque', '25 ft-lb (34 N·m)']], stuck: ['Don’t pinch the rubber boot of the pin.'], view: inside, seeThrough: ['wheelLiner', 'frontCrossmember', 'frontLowerArm'], motion: { kind: 'fit', out: bolt }, fits: ['caliperBolt'], was: { caliperBolt: [6.81, 2.35, -1.27] } },
    ],
  },
  padWheelOn: {
    name: 'Fit the wheel', safety: ['stands'],
    steps: [
      { part: 'rimFront', with: tire, do: 'Clean the faces where the wheel and the hub touch. Lift the wheel onto its studs.', tools: ['wireBrush', 'workGloves'], view: wheel, motion: { kind: 'fit', out: off }, fits: ['rimFront', ...tire], was: { rimFront: [7.36, 3.07, 0] } },
      { part: 'wheelNutsFront', do: 'Screw on the four nuts by hand and snug them crosswise.', tools: ['lugWrench'], specs: [four, ['Torque', 'No value given. Snug, by hand']], view: wheel, motion: { kind: 'fit', out: nuts }, fits: ['wheelNutsFront'], was: { wheelNutsFront: [8.03, 3.08, 0] } },
      { do: 'Do the same on the other side. Always replace the pads of both front wheels.', tools: [], view: { from: [18, 12, 18], at: [0, 3, 0], wide: true } },
    ],
  },
  padsDone: {
    name: 'Before you drive', safety: ['brakePedal', 'brakeFluid'],
    steps: [
      { part: 'wheelNutsFront', do: 'Tighten the nuts of both front wheels crosswise.', tools: ['sockets', 'torqueFt'], specs: [['Torque', '80 ft-lb (108 N·m)']], view: wheel, was: { wheelNutsFront: [8.03, 3.08, 0] } },
      { part: 'wheelCapFront', do: 'Push the center cap or wheel cover back on.', tools: [], view: wheel, motion: { kind: 'fit', out: cap }, fits: ['wheelCapFront'], was: { wheelCapFront: [8.03, 3.08, 0] } },
      { part: 'pedals', do: 'Press the brake pedal several times until it is firm.', tools: [], stuck: ['If it stays soft or sinks, don’t drive. Look for a leak.'], area: 'cabin', view: { from: [3.6, 8, -13], at: [3.5, 4.2, -5.6] }, was: { pedals: [3.52, 4.18, -5.35] } },
      { part: 'brakeReservoir', do: 'Fill the brake fluid up to the MAX mark and close the cap.', tools: ['rags'], specs: [['Fluid', 'DOT 3 or DOT 4', 'check']], area: 'bay', view: { from: [5, 13, 4.5], at: [3.5, 7.6, -2] }, was: { brakeReservoir: [3.51, 7.59, -2.05] } },
      { do: 'Try the brakes at walking speed. Then brake gently for the first miles, so that the pads wear in.', tools: ['key'], area: 'car' },
    ],
  },
};
