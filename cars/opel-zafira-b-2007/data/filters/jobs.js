// Air filter, diesel fuel filter and cabin pollen filter jobs.
export default {
  airFilter: {
    name: 'Engine air filter', area: 'bay', files: ['bay'], part: 'airFilter', parts: ['airFilter'],
    view: { from: [-10, 14.5, 9], at: [-5.2, 7.6, 3.2] },
    procedures: ['swapAirFilter'], was: { airFilter: [-4.15, 7.48, 4.33] },
  },
  fuelFilter: {
    name: 'Diesel fuel filter', area: 'bay', files: ['bay'], part: 'fuelFilter', parts: ['fuelFilter'],
    view: { from: [-2, 14.5, 4.5], at: [-1.45, 7.5, -3.65] },
    procedures: ['swapFuelFilter', 'primeDiesel'], was: { fuelFilter: [-1.45, 7.05, -2.65] },
  },
  cabinFilter: {
    name: 'Cabin air filter', area: 'cabin', files: ['cabin'], part: 'cabinFilter', parts: ['cabinFilter'],
    view: { from: [-5, 7.2, -13.5], at: [-2.4, 4.6, -6.5] },
    procedures: ['gloveboxOff', 'swapCabinFilter', 'gloveboxOn'], was: { cabinFilter: [-2.05, 4.3, -6.15] },
  },
};
