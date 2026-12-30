// The places on the car: where the camera stands when a step has no view of its own, and the light. App units: 1 = 10 cm, [to the car's left, up, forward], from the middle of the front axle, on the ground.
export const areas = {
  car: { name: 'Car', view: { from: [36, 26, 32], at: [0, 6.8, -14], wide: true }, light: { at: [0, 6.8, -14], turn: 0, reach: 23 } },
  bay: { name: 'Engine bay', view: { from: [0, 24.5, 12], at: [0, 7.2, 0.5], wide: true }, light: { at: [0, 7.2, 0.5], turn: 0, reach: 9 } },
  cabin: { name: 'Interior', view: { from: [1.2, 15.5, -23], at: [0, 8, -10], wide: true }, light: { at: [0, 8, -10], turn: 180, reach: 9 } },
  trunk: { name: 'Trunk', view: { from: [0, 22, -43], at: [0, 7.2, -30], wide: true }, light: { at: [0, 7.2, -30], turn: 180, reach: 9 } },
};
// key: { name, area, model }. `base` has to be there: parts without a `file` are in it. `shell: true` marks the body around the car, which Hide body takes off.
export const files = {
  base: { name: 'wheels and floor', area: 'car', model: 'model/base.glb.txt' },
  body: { name: 'outer body', area: 'car', model: 'model/body.glb.txt', shell: true },
  bay: { name: 'engine bay', area: 'bay', model: 'model/bay.glb.txt' },
  chassis: { name: 'suspension, steering and brakes', area: 'car', model: 'model/chassis.glb.txt' },
  jacking: { name: 'jack, stands, chocks and ramps', area: 'car', model: 'model/jacking.glb.txt' },
  cabin: { name: 'interior', area: 'cabin', model: 'model/cabin.glb.txt' },
  cabin_trim: { name: 'trim inside the body', area: 'cabin', model: 'model/cabin_trim.glb.txt', shell: true },
};
// what loads first
export const first = ['body', 'base', 'bay'];
