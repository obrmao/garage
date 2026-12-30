// Safety notes that procedures name in `safety`. Those that are true for any car come from cars/shared/safety.js.
import known from '../../shared/safety.js';

export default {
  ...known,
  ignitionOff: 'Switch the ignition off and take the key out. The coils make a voltage that can hurt you.',
  openPlugs: 'Let nothing fall into an open spark plug hole.',
  batteryShort: 'Never touch both posts, or the positive post and the body, with a tool. Take off rings and a metal watch.',
  batteryGas: 'Battery gas can explode. Keep flames, cigarettes and sparks away and let fresh air in.',
  batteryAcid: 'Battery acid burns skin and eyes. Wear gloves and safety glasses. Rinse a splash with water for 15 minutes and see a doctor.',
  wheelJackOnly: 'Never put any part of your body under the car. The car’s jack is only for changing a wheel, and the car can fall off it.',
  wheelJackPlace: 'Jack the car up only at a marked jacking point, on hard, level ground, with nobody in it. Anywhere else the jack can slip or damage the car.',
  wheelTraffic: 'On a road, stop well away from traffic and set up a warning triangle.',
  rampsOnly: 'Go under the car only while its front wheels stand on both ramps, the rear wheels are blocked and the parking brake is set. Never under a car on a jack.',
  rampsLoad: 'Use ramps rated for the weight of the car, on hard, level ground.',
  rampsRunning: 'Nobody is under the car while the engine runs or is being started.',
  coldCoolant: 'Never open the cap of a hot cooling system. Hot coolant sprays out and scalds.',
  ignitionPedal: 'Switch the ignition off and take the key out before you work at the pedals.',
  lightsOff: 'Switch the lights and the ignition off.',
  xenon: 'Xenon headlights work with high voltage. Never open the back of one while it is plugged in.',
  windowPinch: 'The windows don’t stop for a hand or a head during this. Keep the openings clear.',
};
