// The tools that the steps use. Common ones come from the list all cars share (cars/shared/tools.js): put their ids in `use`. Others go below.
import known from '../../shared/tools.js';

const use = ['ratchet', 'extension', 'torqueFt', 'torqueIn', 'sparkSocket', 'flat', 'filterWrench', 'jack', 'stands', 'stands4', 'carJack', 'lugWrench', 'tireGauge', 'chocks', 'level', 'drainPan', 'funnel', 'fluidPump', 'feeler', 'ruler', 'terminalBrush', 'wireBrush', 'gloves', 'workGloves', 'glasses', 'key', 'rags', 'flashlight', 'towel'];
export default {
  ...Object.fromEntries(use.map(id => [id, known[id]])),
  wheelChocks: { name: '2 wheel chocks' },
  sockets: { name: 'Metric socket set' },
  wrenches: { name: 'Metric wrench set' },
  squareDrive: { name: 'Square-drive ratchet, 3/8 in' },
  airBlower: { name: 'Compressed air' },
  pistonTool: { name: 'Brake piston tool or large C-clamp' },
  cord: { name: 'Strong cord or wire' },
};
