// Safety notes that procedures name in `safety`. Those that are true for any car come from cars/shared/safety.js.
import known from '../../shared/safety.js';

export default {
  ...known,
  ignitionOff: 'Switch the ignition off and take the key out before working on electrical or fuel parts.',
  dieselFuel: 'Diesel fuel is flammable and irritates skin and eyes. Keep flames and sparks away, wear gloves and safety glasses, and wipe spills at once.',
  highPressureDiesel: 'Never open a high-pressure common-rail fuel pipe while the engine is running or just stopped. Fuel under pressure can pierce skin.',
  warmGlowPlugs: 'The engine is warm to help free the glow plugs. Watch out for hot metal, especially the exhaust manifold and turbocharger at the front.',
  batteryShort: 'Never touch both posts, or the positive post and the body, with a tool. Take off rings and a metal watch.',
  batteryGas: 'Battery gas can explode. Keep flames, cigarettes and sparks away and let fresh air in.',
  batteryAcid: 'Battery acid burns skin and eyes. Wear gloves and safety glasses. Rinse a splash with water for 15 minutes and see a doctor.',
  wheelJackOnly: 'Never put any part of your body under the car. The car’s jack is only for changing a wheel, and the car can fall off it.',
  wheelJackPlace: 'Jack the car up only at a marked jacking point, on hard, level ground, with nobody in it. Anywhere else the jack can slip or damage the car.',
  wheelTraffic: 'On a road, stop well away from traffic and set up a warning triangle.',
  rampsOnly: 'Go under the car only while its front wheels stand on both ramps, the rear wheels are blocked and the parking brake is set. Never under a car on a jack.',
  rampsLoad: 'Use ramps rated for the weight of the car, on hard, level ground.',
  rampsRunning: 'Nobody is under the car while the engine runs or is being started.',
  stands: 'Never work under a car held only by a jack. Always lower it onto locked jack stands first.',
  jackPlace: 'Lift and support the car only on solid, reinforced jacking or subframe points on hard, level ground.',
  blockWheels: 'Chock the wheels that stay on the ground, both in front and behind, before lifting the other end.',
  coldCoolant: 'Never open the cap of a hot cooling system. Hot coolant sprays out and scalds.',
  windowPinch: 'The windows don’t stop for a hand or a head during this. Keep the openings clear.',
  oneSide: 'Always replace brake pads on both front wheels at the same time.',
  brakeDust: 'Do not blow brake dust out with compressed air. Wipe it wet or use brake cleaner.',
  brakeClean: 'Keep oil and grease off the brake discs and pad linings.',
  brakePedal: 'Pump the brake pedal until it is firm before moving the car.',
  brakeFluid: 'Brake fluid damages paint. Wipe spills at once and rinse with water.',
};
