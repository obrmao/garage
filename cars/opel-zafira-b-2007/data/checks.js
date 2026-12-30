// Jobs that start with finding the cause. Rules: docs/checks.md
export default {
  changeWheel: {
    ask: 'Which wheel comes off?',
    ends: {
      front: { name: 'A front wheel', part: 'rimFront', parts: [], procedures: ['wheelReadyFront', 'wheelOffFront', 'wheelOnFront'] },
      rear: { name: 'A rear wheel', part: 'rimRear', parts: [], procedures: ['wheelReadyRear', 'wheelOffRear', 'wheelOnRear'] },
    },
  },
};
