// The filter of the cabin air and the engine's air cleaner.
export default {
  cabinFilter: {
    name: 'Cabin air filter', area: 'cabin', files: ['cabin'], part: 'cabinFilter', parts: ['cabinFilter'], view: { from: [7, 7.6, -11], at: [1.6, 4.1, -6] },
    procedures: ['cabinFilterOut', 'cabinFilterIn'], was: { cabinFilter: [0.05, 4.03, -6.08] },
  },
  airCleaner: {
    name: 'Air cleaner', area: 'bay', files: ['bay'], part: 'airCleaner', parts: ['airCleaner'], view: { from: [0.6, 14.8, 9.4], at: [3.5, 8.2, 0.8] },
    procedures: ['engineCoverOff', 'airCleanerOff', 'airCleanerOn', 'engineCoverOn'], was: { airCleaner: [3.54, 8.34, 0.93] },
  },
};
