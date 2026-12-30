// Parts that belong together in the view.
// the hood and what swings up with it
export const hood = { file: 'body', parts: ['hood'], pose: { pivot: [0, 10.6, -1.1], axis: [1, 0, 0], deg: -50 }, part: 'hoodHinges' };
// if one of these is in the way of a job on something else, all of them go see-through
export const together = [];
export { isWiring } from '../../shared/wiring.js';
