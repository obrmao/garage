// The tools that the steps use. Common ones come from the list all cars share (cars/shared/tools.js): put their ids in `use`. Others go below.
import known from '../../shared/tools.js';

const use = ['ratchet', 'extension', 'torqueFt', 'torqueIn', 'glasses', 'sparkSocket', 'flat', 'terminalBrush', 'gloves', 'workGloves', 'key', 'rags', 'carJack', 'lugWrench', 'wireBrush', 'tireGauge', 'chocks', 'helper', 'drainPan', 'funnel', 'filterWrench', 'flashlight', 'towel', 'knife'];
export default {
  ...Object.fromEntries(use.map(id => [id, known[id]])),
  ramps: { name: '2 car ramps, rated for the car’s weight' },
  wheelChocks: { name: '2 wheel chocks' },
  lockKey: { name: 'Key for the locking wheel nuts' },
  sockets: { name: 'Metric socket set' },
  airBlower: { name: 'Compressed air' },
};
