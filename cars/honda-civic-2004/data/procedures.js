// Reusable blocks of steps: id: { name, safety: ['id'], supplies: ['...'], steps: [{ part, do, tools, specs, stuck, view, motion, removes, fits }] }.
import battery from './battery/procedures.js';
import brakes from './brakes/procedures.js';
import filters from './filters/procedures.js';
import jacking from './jacking/procedures.js';
import service from './service/procedures.js';
import underside from './underside/procedures.js';
import wheels from './wheels/procedures.js';

export default {
  ...battery,
  ...brakes,
  ...filters,
  ...jacking,
  ...service,
  ...underside,
  ...wheels,
};
