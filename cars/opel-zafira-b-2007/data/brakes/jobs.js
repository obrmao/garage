// Front brake pads, written for the car's left.
export default {
  frontPads: {
    name: 'Front brake pads', area: 'car', files: ['base', 'chassis', 'jacking', 'body'], sides: true,
    part: 'padsFront', parts: ['padsFront'], view: { from: [16, 5.5, -5.5], at: [7.1, 3.16, -1.2] },
    procedures: ['padsReady', 'raiseFrontStands', 'padWheelOff', 'padsOut', 'padsIn', 'padWheelOn', 'lowerFrontStands', 'padsDone'], was: { padsFront: [7.43, 3.16, -1.08] },
  },
};
