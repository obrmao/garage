// Jobs: id: { name, area, files, part, parts, procedures: ['id', ...], view }. Example: cars/mx5-mazdaspeed-2005/data/battery/jobs.js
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
