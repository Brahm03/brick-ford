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
  // earned by rising in rank; new roles must stay at the end, city codes store their position
  tavern: { cat: 'work', size: [1, 1], cost: [380, 520], upkeep: [8, 16], jobs: [7, 12], sales: [90, 170], fun: 1, radius: 5, rank: 1, name: ['Tavern', 'Café'], text: 'People meet here. Good income, and homes nearby are happier.' },
  arena:  { cat: 'service', size: [2, 2], cost: [1400, 3200], upkeep: [26, 80], jobs: [10, 34], sales: [110, 260], fun: 1, radius: 10, rank: 2, name: ['Jousting field', 'Stadium'], text: 'Draws a crowd from far away.' },
  wonder: { cat: 'service', size: [2, 2], cost: [6000, 12000], upkeep: [60, 180], jobs: [20, 90], sales: [300, 700], fun: 1, radius: 16, rank: 3, name: ['Castle', 'Rocket pad'], text: 'Visitors come from every shore to see it.' },
  stop:   { cat: 'service', size: [1, 1], cost: [450, 1300], upkeep: [10, 32], jobs: [2, 5], radius: 4, unlock: 80, name: ['Coach post', ['Tram stop', 'Metro station']], text: 'Build two or more. Homes near one stop reach everything that is near another stop.' },
  rail:   { cat: 'service', size: [2, 2], cost: [3500, 6500], upkeep: [45, 130], jobs: [10, 28], sales: [180, 420], rank: 2, name: ['Railway station', 'Railway station'], text: 'Stands on the shore. Trains bring visitors over the sea, and they spend money.' },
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

// A lot is a daily delivery for a few days. The seller has that much less, the buyer that much more.
export const LOT = { size: 20, days: 2, prices: [60, 90, 120], shipBuys: 45, shipSells: 140, shipMax: 2 };
export const GOODS = { food: ['Food', 'Food'], water: ['Water', 'Water'], energy: ['Firewood', 'Power'] };

// City ranks. Each list of goals leads to the next rank. have(sim) is compared with need.
const n = (s, r) => { let c = 0; for (const b of s.buildings.values()) if (b.role === r && b.linked) c++; return c; };
export const RANKS = [
  { name: ['Hamlet', 'Settlement'], reward: 300, goals: [
    { text: () => '20 people', have: s => s.peak, need: 20 },
    { text: s => s.called('shop'), have: s => n(s, 'shop'), need: 1 },
    { text: () => 'Grant 2 wishes', have: s => s.count.wishes, need: 2 }] },
  { name: ['Village', 'Small town'], opens: 'tavern', reward: 600, goals: [
    { text: () => '60 people', have: s => s.peak, need: 60 },
    { text: () => 'Buy a plot of land', have: s => s.plots.length, need: 1 },
    { text: () => 'Grant 6 wishes', have: s => s.count.wishes, need: 6 }] },
  { name: ['Market town', 'Town'], opens: 'arena', reward: 1200, goals: [
    { text: () => '140 people', have: s => s.peak, need: 140 },
    { text: () => 'Health care, fire watch and school', have: s => ['health', 'safety', 'school'].filter(r => n(s, r)).length, need: 3 },
    { text: () => 'Trade twice', have: s => s.count.trades, need: 2 }] },
  { name: ['Royal town', 'City'], opens: 'wonder', reward: 3000, goals: [
    { text: () => '300 people', have: s => s.peak, need: 300 },
    { text: s => s.called('landmark'), have: s => n(s, 'landmark'), need: 1 },
    { text: () => 'Grant 15 wishes', have: s => s.count.wishes, need: 15 }] },
  { name: ['Kingdom', 'Metropolis'], goals: [] },
];

// One shared goal a week, the same for everybody. key is the counter that adds up.
export const CHALLENGES = [
  { key: 'wishes', need: 30, text: 'Grant 30 wishes together' },
  { key: 'trees', need: 150, text: 'Plant 150 trees together' },
  { key: 'people', need: 300, text: 'Welcome 300 new people together' },
  { key: 'trades', need: 12, text: 'Trade 12 lots together' },
  { key: 'bricks', need: 400, text: 'Place 400 loose bricks together' },
], PRIZE = 800;
export const weekNow = () => Math.floor((Date.now() / 864e5 + 3) / 7);   // Monday to Sunday, UTC, same as the database
export const challenge = (w = weekNow()) => CHALLENGES[w % CHALLENGES.length];
export const weekLeft = () => (weekNow() + 1) * 7 - 3 - Date.now() / 864e5;
export const PLOT_COST = [450, 800], GIFT = 150;
export const FIRST = ['Mira', 'Tomas', 'Leila', 'Anton', 'Zara', 'Hugo', 'Nadia', 'Oskar', 'Amina', 'Felix', 'Dina', 'Pavel', 'Rosa', 'Karim', 'Elsa', 'Timur', 'Greta', 'Marco', 'Lola', 'Rustam', 'Ines', 'Jonas', 'Sana', 'Viktor'];
