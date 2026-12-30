// The tools that the steps use. Common ones come from the list all cars share (cars/shared/tools.js): put their ids in `use`. Others go below.
import known from '../../shared/tools.js';

const use = ['socket10', 'socket17', 'torx30', 'torx45', 'ratchet', 'extension', 'torqueFt', 'torqueIn', 'glasses', 'flat', 'terminalBrush', 'gloves', 'workGloves', 'key', 'rags', 'carJack', 'lugWrench', 'wireBrush', 'tireGauge', 'chocks', 'helper', 'drainPan', 'funnel', 'flashlight', 'towel', 'jack', 'stands', 'ruler'];
export default {
  ...Object.fromEntries(use.map(id => [id, known[id]])),
  ramps: { name: '2 car ramps, rated for the car’s weight' },
  wheelChocks: { name: '2 wheel chocks' },
  lockKey: { name: 'Key for the locking wheel bolts' },
  sockets: { name: 'Metric socket set' },
  torx20: { name: 'T20 Torx bit or driver' },
  torx25: { name: 'T25 Torx bit or driver' },
  hex7: { name: '7 mm hex bit (Allen)' },
  socket27: { name: '27 mm or 32 mm socket, for the oil filter cap' },
  deepSocket9: { name: 'Deep 9 mm or 10 mm socket, for glow plugs' },
  strapWrench: { name: 'Strap wrench or filter housing tool' },
  pistonTool: { name: 'Brake caliper piston spreader or C-clamp' },
  cord: { name: 'Strong cord or wire hook, to hang the caliper' },
  penetratingOil: { name: 'Penetrating oil' },
};
