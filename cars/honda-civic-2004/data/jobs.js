// Jobs: id: { name, area, files, part, parts, procedures: ['id', ...], view }. Each folder here holds a group of them.
import battery from './battery/jobs.js';
import brakes from './brakes/jobs.js';
import filters from './filters/jobs.js';
import service from './service/jobs.js';
import underside from './underside/jobs.js';
import wheels from './wheels/jobs.js';

export default {
  ...battery,
  ...brakes,
  ...filters,
  ...service,
  ...underside,
  ...wheels,
};
