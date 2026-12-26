// Everything that describes the two eras. The simulation reads only this file.
// The sea is N x N tiles. The first island is BASE tiles wide, in the middle; more land is bought in plots.
export const TILE = 8, N = 40, HALF = N * TILE / 2, BASE = 22, OFF = (N - BASE) / 2, PLOT = 4, PLOTS = N / PLOT;
export const DAY = 100;            // real seconds per day at normal speed

export const ERAS = {
  old: { name: 'Old town', person: 'person_old', cars: ['cart'], spin: { old_clean: 'sail' }, capacity: [5, 12, 26], energyUse: 0.6 },
  new: { name: 'Modern city', person: 'person', cars: ['car', 'car', 'van', 'bus'], spin: { new_clean: 'blade' }, capacity: [5, 24, 70], energyUse: 1 },
};

// [old, new] pairs. radius is in tiles, resource numbers are people served.
export const ROLES = {
  home:   { cat: 'homes', size: [1, 1], cost: [150, 200], upkeep: [0, 0], name: ['Cottage', 'House'], text: 'People move in when life here is good. Homes grow by themselves.' },
  water:  { cat: 'supply', size: [1, 1], cost: [250, 500], upkeep: [6, 24], water: [45, 170], jobs: [1, 3], name: ['Well', 'Water tower'], text: 'Gives drinking water.' },
  farm:   { cat: 'supply', size: [2, 2], cost: [400, 700], upkeep: [10, 34], food: [48, 150], jobs: [6, 10], name: ['Farm', 'Greenhouse farm'], text: 'Grows food. Rain helps, heat and snow hurt.' },
  power:  { cat: 'supply', size: [2, 2], cost: [350, 900], upkeep: [10, 48], energy: [80, 280], jobs: [5, 12], dirt: [0, 5], name: ['Firewood yard', 'Power plant'], text: 'Gives heat and energy.' },
  clean:  { cat: 'supply', size: [1, 1], cost: [550, 650], upkeep: [8, 14], food: [36, 0], energy: [0, 85], jobs: [2, 1], unlock: 60, wind: true, name: ['Windmill', 'Wind turbine'], text: 'Runs on wind. Strong in a storm, weak in fog.' },
  shop:   { cat: 'work', size: [1, 1], cost: [300, 450], upkeep: [6, 14], jobs: [8, 16], sales: [60, 120], fun: 0.4, radius: 5, name: ['Market', 'Supermarket'], text: 'Jobs, and income from customers.' },
  work:   { cat: 'work', size: [2, 2], cost: [500, 900], upkeep: [12, 30], jobs: [18, 55], goods: [80, 180], dirt: [2, 4], unlock: 20, name: ['Workshop', 'Factory'], text: 'Many jobs and good income. Dirty, so keep it away from homes.' },
  health: { cat: 'service', size: [1, 2], cost: [450, 1200], upkeep: [16, 60], jobs: [3, 24], radius: 7, unlock: 30, name: ['Healer', 'Hospital'], text: 'Keeps the homes in its circle healthy.' },
  safety: { cat: 'service', size: [1, 1], cost: [450, 800], upkeep: [14, 36], jobs: [4, 10], radius: 7, unlock: 45, name: ['Watchtower', 'Fire station'], text: 'Puts out fires inside its circle.' },
  school: { cat: 'service', size: [2, 2], cost: [600, 1000], upkeep: [16, 44], jobs: [4, 16], radius: 8, unlock: 70, name: ['Schoolhouse', 'School'], text: 'Homes need it to grow to the largest size.' },
  park:   { cat: 'service', size: [1, 1], cost: [120, 180], upkeep: [3, 6], fun: 1, radius: 4, name: ['Fountain garden', 'Playground'], text: 'A place to relax. Raises mood nearby.' },
  landmark: { cat: 'service', size: [2, 2], cost: [4000, 8000], upkeep: [40, 120], jobs: [10, 60], fun: 1, radius: 12, unlock: 150, name: ['Cathedral', 'Skyscraper'], text: 'The pride of the city.' },
};
export const ROAD_COST = 10, TREE_COST = 8;
export const val = (role, key, era) => { const v = ROLES[role][key]; return Array.isArray(v) ? v[era === 'old' ? 0 : 1] : v ?? 0; };

export const WEATHER = {
  sun:   { name: 'Sunny', water: 1, well: 1, farm: 1, energy: 1, wind: .7, mood: 2, cloud: .25, fog: .0011, light: 1 },
  cloud: { name: 'Cloudy', water: 1, well: 1, farm: 1, energy: 1, wind: 1, mood: 0, cloud: .8, fog: .0017, light: .5 },
  rain:  { name: 'Rain', water: .85, well: 1.35, farm: 1.25, energy: 1.1, wind: 1.2, mood: -1, cloud: 1, fog: .003, light: .3, rain: 1 },
  storm: { name: 'Storm', water: .85, well: 1.4, farm: .8, energy: 1.2, wind: 2, mood: -4, cloud: 1.15, fog: .0042, light: .16, rain: 1.7 },
  snow:  { name: 'Snow', water: .9, well: .85, farm: .45, energy: 1.6, wind: 1, mood: 0, cloud: .95, fog: .0036, light: .5, snow: 1 },
  heat:  { name: 'Heatwave', water: 1.6, well: .75, farm: .7, energy: 1.15, wind: .4, mood: -3, cloud: .05, fog: .0016, light: 1.2 },
  fog:   { name: 'Fog', water: 1, well: 1, farm: 1, energy: 1.05, wind: .25, mood: -1, cloud: .7, fog: .012, light: .45 },
};

// Loose bricks for free building: [shape, w, height, d, name]
export const PARTS = [
  [0, 2, 1.2, 4, 'Brick 2×4'], [0, 2, 1.2, 2, 'Brick 2×2'], [0, 1, 1.2, 4, 'Brick 1×4'], [0, 1, 1.2, 2, 'Brick 1×2'], [0, 1, 1.2, 1, 'Brick 1×1'],
  [0, 4, .4, 4, 'Plate 4×4'], [0, 2, .4, 4, 'Plate 2×4'], [1, 2, .4, 2, 'Smooth 2×2'], [2, 2, 1.2, 1, 'Slope 2×1'],
  [3, 2, 1.2, 2, 'Round 2×2'], [4, 2, 2.4, 2, 'Cone 2×2'], [6, 2, 2.4, 1, 'Window 2×1'],
];
export const PAINTS = ['white', 'lgray', 'dgray', 'black', 'tan', 'brown', 'red', 'dred', 'orange', 'yellow', 'lime', 'green', 'dgreen', 'azure', 'blue', 'dblue', 'pink', 'nougat'];
export const PLOT_COST = [450, 800], GIFT = 150;
export const FIRST = ['Mira', 'Tomas', 'Leila', 'Anton', 'Zara', 'Hugo', 'Nadia', 'Oskar', 'Amina', 'Felix', 'Dina', 'Pavel', 'Rosa', 'Karim', 'Elsa', 'Timur', 'Greta', 'Marco', 'Lola', 'Rustam', 'Ines', 'Jonas', 'Sana', 'Viktor'];
