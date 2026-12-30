// Safety notes that procedures name in `safety`. Those that are true for any car come from cars/shared/safety.js.
import known from '../../shared/safety.js';

export default {
  ...known,
  stands: 'Go under the car only while it rests on jack stands. Never rely on a jack.',
  jackPlace: 'Lift the car only at its jacking brackets and lifting points, on hard, level ground, with nobody in it.',
  blockWheels: 'Block the wheels that stay on the ground before you lift the car.',
  ignitionOff: 'Switch the ignition off and take the key out. The coils make a voltage that can hurt you.',
  beltOff: 'Switch the ignition off and take the key out, so that nobody can start the engine.',
  openPlugs: 'Let nothing fall into an open spark plug hole.',
  coldCoolant: 'Never open the cap of a hot cooling system. Hot coolant sprays out and scalds.',
  batteryShort: 'Never touch both posts, or the positive post and the body, with a tool. Take off rings and a metal watch.',
  batteryGas: 'Battery gas can explode. Keep flames, cigarettes and sparks away and let fresh air in.',
  batteryAcid: 'Battery acid burns skin and eyes. Wear gloves and safety glasses. Rinse a splash with water for 15 minutes and see a doctor.',
  wheelJackOnly: 'Never put any part of your body under the car. The car’s jack is only for changing a wheel, and the car can fall off it.',
  wheelTraffic: 'On a road, stop well away from traffic and set up a warning triangle.',
  brakeDust: 'Don’t breathe brake dust. Never blow it off or brush it dry. Wipe it off with a damp rag.',
  brakeClean: 'Keep oil and grease off the pads and discs. If any gets on them, the brakes can fail.',
  brakePedal: 'Pump the brake pedal until it is firm before the car moves. The first presses do nothing.',
  brakeFluid: 'Brake fluid harms eyes, skin and paint. Rinse it off with water at once.',
  oneSide: 'Finish one side before you open the other, so that one brake shows you how it goes together.',
};
