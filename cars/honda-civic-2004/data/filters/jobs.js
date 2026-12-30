// The filter of the engine's air and the two of the cabin air.
export default {
  airFilter: { name: 'Air filter', area: 'bay', files: ['bay'], part: 'airFilter', parts: ['airFilter'], view: { from: [1, 17, 8], at: [1, 8, -0.6] }, procedures: ['airFilterOut', 'airFilterIn'], was: { airFilter: [0.18, 8.06, -0.63] } },
  cabinFilter: { name: 'Cabin air filters', area: 'cabin', files: ['cabin'], part: 'cabinFilterFirst', parts: ['cabinFilterFirst', 'cabinFilterSecond'], view: { from: [-3.4, 8.2, -14], at: [-3.6, 5.8, -6] }, procedures: ['cabinFiltersOut', 'cabinFiltersIn'], was: { cabinFilterFirst: [-3, 5.64, -5.32] } },
};
