// Raise the car and put it down again: written once for both ends. Brackets, lifting points and order follow the workshop manual.
const car = { from: [30, 14, 18], at: [2, 5, -10], wide: true }, roll = d => [[0, 0, 2 * d], [0, 0, 9 * d]], aside = [[1.5, 0, 0], [4.5, 0, 0]], chocksOut = [[-1.6, 0, 0], [-4, 0, 0]];

function lift(E, end, z, mark, d) {
  const jack = 'floorJack' + E, stands = 'stands' + E, bracket = end + 'Bracket', point = 'liftPoint' + E;
  const jackView = { from: [9, 2.2, z + 13 * d], at: [0, 1.6, z + d], wide: true }, bracketView = { from: [2.5, -3.4, z + 6 * d], at: [0, 2.1, z] }, standView = { from: [17, 3, mark + 6], at: [7.2, 1.2, mark] };
  return {
    ['raise' + E]: {
      name: `Raise the ${end}`, safety: ['stands', 'jackPlace', 'blockWheels'],
      steps: [
        ...(end === 'front' ? [
          { do: 'Park on hard, level ground, switch the ignition off and set the parking brake.', tools: [], view: car, area: 'car' },
          { part: 'chockFront', do: 'Block both rear wheels, in front and behind.', tools: ['chocks'], view: { from: [-24, 6, -18], at: [-7.4, 2, -26.8] }, area: 'car', motion: { kind: 'fit', out: chocksOut }, fits: ['chockFront'], was: { chockFront: [-7.37, 0.65, -26.8] } },
        ] : [{ do: 'Shift into reverse gear.', tools: [], area: 'cabin' }]),
        { part: bracket, do: `Find the ${end} jacking bracket, in the middle under the car.`, tools: ['flashlight'], stuck: ['Its place in this picture is an estimate.', 'Never lift at the oil pan, the transmission or the floor.'], view: bracketView, area: 'car', was: { frontBracket: [0, 2.05, 4.9], rearBracket: [0, 2.73, -30.3] } },
        { part: jack, do: 'Roll the jack in. Center the bracket on its saddle.', tools: ['jack'], view: jackView, area: 'car', motion: { kind: 'fit', out: roll(d) }, fits: [jack] },
        { part: point, do: 'Lift the car until the stands fit under the two lifting points of the sill.', tools: ['jack'], stuck: ['The lifting points are the reinforced parts of the sill, close to the wheels. Look for them on your car.', 'Rust there? Don’t put the car on it.'], view: standView, area: 'car', was: { liftPointFront: [7.2, 1.92, -4.8], liftPointRear: [7.2, 1.92, -20.9] } },
        { part: stands, do: 'Set a stand under both lifting points, at the same height, and lock them.', tools: [end === 'front' ? 'stands' : 'stands4'], view: standView, area: 'car', motion: { kind: 'fit', out: aside }, fits: [stands], was: { standsFront: [7.2, 0.82, -4.8], standsRear: [7.2, 0.82, -20.9] } },
        { part: stands, do: 'Lower the car slowly until it rests on both stands. Push it hard from the side: it must not move.', tools: ['jack'], stuck: ['If it moves or a stand leans, lift the car and set the stands again.'], view: standView, area: 'car', was: { standsFront: [7.2, 0.82, -4.8], standsRear: [7.2, 0.82, -20.9] } },
        { part: jack, do: 'Roll the jack out.', tools: [], view: jackView, area: 'car', motion: { kind: 'pull', out: roll(d) }, removes: [jack] },
      ],
    },
    ['lower' + E]: {
      name: `Lower the ${end}`, safety: ['stands', 'jackPlace'],
      steps: [
        { part: jack, do: `Take everything out from under the car. Center the jack under the ${end} jacking bracket.`, tools: ['jack'], view: jackView, area: 'car', motion: { kind: 'fit', out: roll(d) }, fits: [jack] },
        { part: stands, do: 'Lift the car just enough to free the stands. Reach in from the side and take them out.', tools: ['jack'], view: standView, area: 'car', motion: { kind: 'pull', out: aside }, removes: [stands], was: { standsFront: [7.2, 0.82, -4.8], standsRear: [7.2, 0.82, -20.9] } },
        { part: jack, do: 'Lower the car slowly to the ground and roll the jack out.', tools: [], stuck: ['Keep everyone clear of the car.'], view: jackView, area: 'car', motion: { kind: 'pull', out: roll(d) }, removes: [jack] },
        ...(end === 'front' ? [{ part: 'chockFront', do: 'Take the chocks away.', tools: [], view: { from: [-24, 6, -18], at: [-7.4, 2, -26.8] }, area: 'car', motion: { kind: 'pull', out: chocksOut }, removes: ['chockFront'], was: { chockFront: [-7.37, 0.65, -26.8] } }] : []),
      ],
    },
  };
}

export default { ...lift('Front', 'front', 4.9, -4.8, 1), ...lift('Rear', 'rear', -30.3, -20.9, -1) };
