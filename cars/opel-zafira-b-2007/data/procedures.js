// Reusable blocks of steps: id: { name, safety: ['id'], supplies: ['...'], steps: [{ part, do, tools, specs, stuck, view, motion, removes, fits }] }. Example: cars/mx5-mazdaspeed-2005/data/battery/procedures.js
import battery from './battery/procedures.js';
import brakes from './brakes/procedures.js';
import filters from './filters/procedures.js';
import service from './service/procedures.js';
import underside from './underside/procedures.js';
import wheels from './wheels/procedures.js';

export default {
  ...battery,
  ...brakes,
  ...filters,
  ...service,
  ...underside,
  ...wheels,
};
