// The places on the car: where the camera stands when a step has no view of its own, and the light. App units: 1 = 10 cm, [to the car's left, up, forward], from the middle of the front axle, on the ground.
export const areas = {
  car: { name: 'Car', view: { from: [34.3, 25.7, 30.8], at: [0, 6, -14.2], wide: true }, light: { at: [0, 6, -14.2], turn: 0, reach: 21.4 } },
  bay: { name: 'Engine bay', view: { from: [0, 22.9, 11.2], at: [0, 6.7, 0], wide: true }, light: { at: [0, 6.7, 0], turn: 0, reach: 9 } },
  cabin: { name: 'Interior', view: { from: [1.2, 14.2, -22.8], at: [0, 7.5, -10.2], wide: true }, light: { at: [0, 7.5, -10.2], turn: 180, reach: 9 } },
  trunk: { name: 'Trunk', view: { from: [0, 20.9, -41.6], at: [0, 6.7, -29.6], wide: true }, light: { at: [0, 6.7, -29.6], turn: 180, reach: 9 } },
};
// key: { name, area, model }. `base` has to be there: parts without a `file` are in it. `shell: true` marks the body around the car, which Hide body takes off.
export const files = {
  base: { name: 'wheels and floor', area: 'car', model: 'model/base.glb.txt' },
  body: { name: 'outer body', area: 'car', model: 'model/body.glb.txt', shell: true },
  bay: { name: 'engine bay', area: 'bay', model: 'model/bay.glb.txt' },
  chassis: { name: 'suspension, steering and brakes', area: 'car', model: 'model/chassis.glb.txt' },
  jacking: { name: 'jacks, stands and chocks', area: 'car', model: 'model/jacking.glb.txt' },
  cabin: { name: 'interior', area: 'cabin', model: 'model/cabin.glb.txt' },
  cabin_trim: { name: 'trim inside the body', area: 'cabin', model: 'model/cabin_trim.glb.txt', shell: true },
};
// what loads first
export const first = ['body', 'base', 'bay'];
