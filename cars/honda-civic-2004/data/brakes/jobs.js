// Front brake pads, written for the car's left.
export default {
  frontPads: { name: 'Front brake pads', area: 'car', files: ['base', 'chassis', 'jacking', 'body'], sides: true, part: 'padsFront', parts: ['padsFront'], view: { from: [16, 5.5, -5], at: [7, 3.1, -0.9] }, procedures: ['padsReady', 'raiseFront', 'padWheelOff', 'padsOut', 'padsIn', 'padWheelOn', 'lowerFront', 'padsDone'], was: { padsFront: [7.34, 3.08, -1.03] } },
};
