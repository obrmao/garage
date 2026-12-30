// Air filter and cabin air filters. The hatchback's air cleaner has one screw in its lid, other than the sedan's.
const top = { from: [1, 17, 8], at: [1, 8, -0.6] }, clips = { from: [1.6, 13, 9.5], at: [0.9, 8, 0.2] }, up = [[0, 0.4, 0], [0, 3.4, 0]], lidUp = [[0, 0.45, 1.1], [0, 3, 4.5]], clipOff = [[0, 0.2, 0], [0, 1.4, 0.6]];
const glove = { from: [-1.6, 8.6, -12.2], at: [-4, 5.8, -6.6] }, behind = { from: [-3, 7.4, -13], at: [-3.6, 5.6, -5.8] }, drawer = [[0, 0, -0.5], [0, 0.2, -3.6]], stopsOut = [[0, 0, -0.3], [0, 0.3, -1.6]];
const hang = deg => ({ parts: ['gloveBox'], pivot: [-4.15, 4.9, -6.4], axis: [1, 0, 0], deg });

export default {
  airFilterOut: {
    name: 'Take the filter out', safety: ['cold', 'openEngine'],
    steps: [
      { part: 'airCleanerScrew', do: 'Unscrew the screw in the middle of the air cleaner lid.', tools: ['sockets', 'ratchet'], stuck: ['The lid of a sedan has several screws. This one has one.'], view: top, motion: { kind: 'pull', out: up }, removes: ['airCleanerScrew'], was: { airCleanerScrew: [1.03, 8.41, -0.05] } },
      { part: 'airCleanerClips', do: 'Open the clips around the lid.', tools: [], view: clips, motion: { kind: 'pull', out: clipOff }, removes: ['airCleanerClips'], was: { airCleanerClips: [0.8, 8.13, -0.63] } },
      { part: 'airCleanerLid', do: 'Lift the lid off.', tools: [], view: top, motion: { kind: 'pull', out: lidUp }, removes: ['airCleanerLid'], was: { airCleanerLid: [0.95, 8.42, -0.62] } },
      { part: 'airFilter', do: 'Lift the filter out. Note which side is up.', tools: [], stuck: ['Hold it against a light. If hardly any light comes through, replace it.'], view: top, motion: { kind: 'pull', out: up }, removes: ['airFilter'], was: { airFilter: [0.18, 8.06, -0.63] } },
      { part: 'airCleaner', do: 'Wipe leaves and dirt out of the housing.', tools: ['rags'], stuck: ['Let nothing fall into the hole of the throttle body.'], view: top, was: { airCleaner: [0.95, 7.53, -0.63] } },
    ],
  },
  airFilterIn: {
    name: 'Fit the new filter', safety: ['openEngine'], supplies: ['Air filter'],
    steps: [
      { part: 'airFilter', do: 'Lay the new filter in. Its seal must sit flat all around.', tools: [], view: top, motion: { kind: 'fit', out: up }, fits: ['airFilter'], was: { airFilter: [0.18, 8.06, -0.63] } },
      { part: 'airCleanerLid', do: 'Set the lid on.', tools: [], view: top, motion: { kind: 'fit', out: lidUp }, fits: ['airCleanerLid'], was: { airCleanerLid: [0.95, 8.42, -0.62] } },
      { part: 'airCleanerClips', do: 'Close all clips.', tools: [], view: clips, motion: { kind: 'fit', out: clipOff }, fits: ['airCleanerClips'], was: { airCleanerClips: [0.8, 8.13, -0.63] } },
      { part: 'airCleanerScrew', do: 'Screw in the screw and tighten it.', tools: ['sockets', 'torqueIn'], specs: [['Torque', '27 in-lb (3 N·m)', 'check']], stuck: ['This is very little. The housing is plastic.'], view: top, motion: { kind: 'fit', out: up }, fits: ['airCleanerScrew'], was: { airCleanerScrew: [1.03, 8.41, -0.05] } },
    ],
  },
  cabinFiltersOut: {
    name: 'Take the filters out',
    steps: [
      { part: 'gloveBox', do: 'Empty the glove box and open it.', tools: [], view: glove, pose: hang(-25), was: { gloveBox: [-4.15, 5.73, -6.9] } },
      { part: 'gloveBoxStops', do: 'Take out the stop on each side of the glove box.', tools: [], specs: [['Stops', '2']], stuck: ['Press the tab of the stop and pull.'], view: glove, motion: { kind: 'pull', out: stopsOut }, removes: ['gloveBoxStops'], was: { gloveBoxStops: [-4.15, 6.45, -6.62] } },
      { part: 'gloveBox', do: 'Let the glove box hang all the way down.', tools: [], view: glove, pose: hang(-85), was: { gloveBox: [-4.15, 5.73, -6.9] } },
      { part: 'cabinFilterLid', do: 'Unclip the lid of the filters and take it off.', tools: [], view: behind, motion: { kind: 'pull', out: drawer }, removes: ['cabinFilterLid'], was: { cabinFilterLid: [-2.9, 5.65, -6.1] } },
      { part: 'cabinFilterFirst', do: 'Pull the first filter out.', tools: [], specs: [['Airflow arrow', 'Points down', 'check']], stuck: ['Note which way the arrow on its frame points.'], view: behind, motion: { kind: 'pull', out: drawer }, removes: ['cabinFilterFirst'], was: { cabinFilterFirst: [-3, 5.64, -5.32] } },
      { part: 'cabinFilterSecond', do: 'Slide the second filter to the left, into the opening, and pull it out.', tools: [], view: behind, motion: { kind: 'pull', out: [[2.15, 0, 0], [2.15, 0.2, -3.6]] }, removes: ['cabinFilterSecond'], was: { cabinFilterSecond: [-5.15, 5.64, -5.32] } },
    ],
  },
  cabinFiltersIn: {
    name: 'Fit the new filters', supplies: ['2 cabin air filters'],
    steps: [
      { do: 'Take the old paper out of both frames and put the new one in, with its arrow the same way as the frame’s.', tools: [], stuck: ['Some new filters come with their own frame.'], view: behind },
      { part: 'cabinFilterSecond', do: 'Push one filter in and slide it to the right, as far as it goes.', tools: [], view: behind, motion: { kind: 'fit', out: [[2.15, 0, 0], [2.15, 0.2, -3.6]] }, fits: ['cabinFilterSecond'], was: { cabinFilterSecond: [-5.15, 5.64, -5.32] } },
      { part: 'cabinFilterFirst', do: 'Push the other filter in beside it.', tools: [], view: behind, motion: { kind: 'fit', out: drawer }, fits: ['cabinFilterFirst'], was: { cabinFilterFirst: [-3, 5.64, -5.32] } },
      { part: 'cabinFilterLid', do: 'Clip the lid on.', tools: [], view: behind, motion: { kind: 'fit', out: drawer }, fits: ['cabinFilterLid'], was: { cabinFilterLid: [-2.9, 5.65, -6.1] } },
      { part: 'gloveBox', do: 'Swing the glove box up.', tools: [], view: glove, pose: hang(-25), was: { gloveBox: [-4.15, 5.73, -6.9] } },
      { part: 'gloveBoxStops', do: 'Put both stops back in.', tools: [], view: glove, motion: { kind: 'fit', out: stopsOut }, fits: ['gloveBoxStops'], was: { gloveBoxStops: [-4.15, 6.45, -6.62] } },
      { part: 'gloveBox', do: 'Close the glove box. Switch the fan on and listen: it must not rub or rattle.', tools: ['key'], view: glove, pose: hang(0), was: { gloveBox: [-4.15, 5.73, -6.9] } },
    ],
  },
};
