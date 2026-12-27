// City simulation. No rendering here, so it can run and be tested in Node.
import { N, BASE, OFF, PLOT, PLOTS, PLOT_COST, ERAS, ROLES, WEATHER, ROAD_COST, TREE_COST, RANKS, LOT, val, weekNow, challenge } from './data.js';
import { NAT, kind, a, firstNames } from './nations.js';

const D4 = [[0, 1], [1, 0], [0, -1], [-1, 0]];            // south, east, north, west: matches rot 0..3
export const key = (i, j) => j * N + i, GROW = 3000;
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

/** 0 sea, 1 grass, 2 beach. Bought plots are added to the first island. */
export function makeLand(plots = [], seed = 5) {
  const land = new Uint8Array(N * N), dry = (i, j) => i >= 0 && j >= 0 && i < N && j < N && land[key(i, j)] > 0;
  for (let j = 0; j < BASE; j++) for (let i = 0; i < BASE; i++) {
    const x = (i + .5) / BASE * 2 - 1, z = (j + .5) / BASE * 2 - 1, a = Math.atan2(z, x);
    const edge = .93 + .07 * Math.sin(a * 3 + seed) + .05 * Math.sin(a * 7 + seed * 2);
    if (Math.pow(Math.pow(Math.abs(x), 3.2) + Math.pow(Math.abs(z), 3.2), 1 / 3.2) < edge) land[key(i + OFF, j + OFF)] = 1;
  }
  for (const p of plots) for (let b = 0; b < PLOT; b++) for (let a = 0; a < PLOT; a++) land[key(p % PLOTS * PLOT + a, ((p / PLOTS) | 0) * PLOT + b)] = 1;
  const coast = []; for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) if (dry(i, j)) { let wet = false; for (let b = -1; b < 2; b++) for (let a = -1; a < 2; a++) if (!dry(i + a, j + b)) wet = true; if (wet) coast.push(key(i, j)); }
  for (const k of coast) land[k] = 2; return land;
}

export class Sim {
  constructor(era, name = 'Brickford') {
    this.era = era; this.nat = ''; this.name = name; this.plots = []; this.wild = 0; this.land = makeLand();
    this.t = .37; this.money = era === 'old' ? 4000 : 6500; this.tax = 10; this.speed = 1;
    this.weather = 'sun'; this.auto = true; this.weatherLeft = 1.5;
    this.food = 60; this.water = 60; this.pop = 0; this.happy = 60; this.next = 1;
    this.buildings = new Map(); this.grid = new Array(N * N).fill(null); this.trees = new Map(); this.bricks = 0;
    this.requests = []; this.requestIn = .5; this.mods = []; this.peak = 0; this.flow = {}; this.rand = Math.random;
    this.rank = 0; this.count = { wishes: 0, trees: 0, people: 0, trades: 0, bricks: 0 }; this.deals = []; this.week = null; this.stars = 0; this.guide = -1; this.reserved = {};
    this.oldRoads = new Set(); this.trials = false; this.trialIn = 2; this.trial = null; this.lines = {}; this.kept = 0;
    this.on = () => {};                                      // (event, data)
    this.free = false;                                       // sandbox: no costs
    this.effort();
    this.recount();
  }
  get e() { return ERAS[this.era]; }
  get W() { return WEATHER[this.weather]; }
  /** A modern city can still have buildings from its old days. */
  eraOf(b) { return b.old ? 'old' : this.era; }
  v(b, k) { return val(b.role, k, this.eraOf(b)); }
  works(b) { return b.linked && !b.fire && !b.hurt; }

  // ---- buying land ----
  setPlots(list) { this.plots = [...new Set(list)].filter(p => Number.isInteger(p) && p >= 0 && p < PLOTS * PLOTS); this.land = makeLand(this.plots); }
  /** Sea tiles in a plot, or 0 when it cannot be bought. */
  plotSea(p) {
    if (this.plots.includes(p)) return 0; const x = p % PLOTS * PLOT, z = ((p / PLOTS) | 0) * PLOT; let sea = 0, near = false;
    for (let b = 0; b < PLOT; b++) for (let a = 0; a < PLOT; a++) { const i = x + a, j = z + b; if (!this.land[key(i, j)]) sea++; else near = true; for (const [c, d] of D4) if (i + c >= 0 && j + d >= 0 && i + c < N && j + d < N && this.land[key(i + c, j + d)]) near = true; }
    return near ? sea : 0;
  }
  openPlots() { const r = []; for (let p = 0; p < PLOTS * PLOTS; p++) if (this.plotSea(p)) r.push(p); return r; }
  plotCost(p) { return Math.max(50, Math.round(PLOT_COST[this.era === 'old' ? 0 : 1] * (1 + .2 * this.plots.length) * this.plotSea(p) / 160) * 10); }
  buyPlot(p) { if (!this.plotSea(p)) return 'You can only buy sea next to your island'; if (this.track().some(([i, j]) => ((j / PLOT) | 0) * PLOTS + ((i / PLOT) | 0) === p)) return 'The railway runs here'; const c = this.plotCost(p); if (!this.free && this.money < c) return 'Not enough coins'; if (!this.free) this.money -= c; this.setPlots([...this.plots, p]); return ''; }

  // ---- map ----
  tiles(i, j, s) { const r = []; for (let b = 0; b < s; b++) for (let a = 0; a < s; a++) r.push([i + a, j + b]); return r; }
  isRoad(i, j) { return i >= 0 && j >= 0 && i < N && j < N && this.grid[key(i, j)] === 'road'; }
  freeTile(i, j) { return i >= 0 && j >= 0 && i < N && j < N && this.land[key(i, j)] > 0 && this.grid[key(i, j)] === null; }
  sizeOf(role, era = this.era) { return role === 'road' || role === 'tree' ? 1 : val(role, 'size', era); }
  costOf(role) { return role === 'road' ? ROAD_COST : role === 'tree' ? TREE_COST : val(role, 'cost', this.era); }
  check(role, i, j) {
    if (!this.tiles(i, j, this.sizeOf(role)).every(([a, b]) => this.freeTile(a, b))) return 'Something is in the way'; if (role === 'rail') { if ([...this.buildings.values()].some(b => b.role === 'rail')) return 'One railway station is enough'; if (this.railDir(i, j) < 0) return 'Put it on the shore, with open sea behind it'; }
    if (!this.free && this.money < this.costOf(role)) return 'Not enough coins';
    if (role !== 'road' && role !== 'tree' && !this.unlocked(role)) return `Opens ${this.lockText(role)}`;
    return '';
  }
  unlocked(role) { return this.free || (this.peak >= (ROLES[role].unlock || 0) && this.rank >= (ROLES[role].rank || 0)); }
  lockText(role) { const R = ROLES[role]; return this.rank < (R.rank || 0) ? `as a ${RANKS[R.rank].name[this.era === 'old' ? 0 : 1].toLowerCase()}` : `at ${R.unlock} people`; }

  // ---- ranks, trade and the weekly challenge ----
  called(role) { const t = a(kind(role, this)); return t[0].toUpperCase() + t.slice(1); }
  rankName(r = this.rank) { return RANKS[r].name[this.era === 'old' ? 0 : 1]; }
  goals() { return RANKS[this.rank].goals.map(g => { const have = Math.min(g.need, g.have(this)); return { text: g.text(this), have, need: g.need, done: have >= g.need }; }); }
  promote() { const R = RANKS[this.rank]; if (!R.goals.length || !this.goals().every(g => g.done)) return; this.rank++; this.money += R.reward; this.on('rank', { reward: R.reward, opens: RANKS[this.rank].opens }); }
  /** What could be sold every day without anyone going short. */
  spare(good) { const f = this.flow; return f.supply ? Math.max(0, Math.floor(f.supply[good] - f.need[good] * 1.05 - (this.reserved[good] || 0))) : 0; }
  /** Starts deliveries: n > 0 arrives here, n < 0 leaves. */
  deal(good, n, coins, ship = false) { this.deals.push({ good, n, left: LOT.days, ship }); this.money += coins; this.count.trades++; }
  shipLoad(sign) { return this.deals.filter(d => d.ship && Math.sign(d.n) === sign).length; }
  /** My part in this week's challenge. */
  effort() { const w = weekNow(); if (this.week?.w !== w) this.week = { w, base: { ...this.count }, paid: false }; const k = challenge(w).key; return Math.max(0, this.count[k] - this.week.base[k]); }
  /** Direction with nothing but sea from this spot to the edge of the map, or -1. */
  railDir(i, j) { return D4.findIndex(([dx, dz]) => { for (let q = 0; q < 2; q++) { let x = dx ? (dx > 0 ? i + 2 : i - 1) : i + q, z = dz ? (dz > 0 ? j + 2 : j - 1) : j + q; for (; x >= 0 && z >= 0 && x < N && z < N; x += dx, z += dz) if (this.land[key(x, z)]) return false; } return true; }); }
  /** Sea tiles under the railway. */
  track() { const r = [], b = [...this.buildings.values()].find(b => b.role === 'rail'); if (!b) return r; const [dx, dz] = D4[(b.rot + 2) % 4]; for (let q = 0; q < 2; q++) for (let x = dx ? (dx > 0 ? b.i + 2 : b.i - 1) : b.i + q, z = dz ? (dz > 0 ? b.j + 2 : b.j - 1) : b.j + q; x >= 0 && z >= 0 && x < N && z < N; x += dx, z += dz) r.push([x, z]); return r; }

  // ---- growing into a modern city ----
  canGrow() { return this.era === 'old' && this.rank >= 2 && this.peak >= 150; }
  grow() { if (!this.canGrow()) return 'Your town is not ready yet'; if (!this.free && this.money < GROW) return 'Not enough coins'; if (!this.free) this.money -= GROW; this.era = 'new'; for (const b of this.buildings.values()) b.old = true; this.oldRoads = new Set(this.grid.flatMap((g, k) => g === 'road' ? [k] : [])); this.recount(); this.mood(6, 2); return ''; }
  modernCost(b) { return b.role === 'home' ? 70 + 70 * b.level : Math.max(60, Math.round((val(b.role, 'cost', 'new') - val(b.role, 'cost', 'old')) * .06) * 10); }
  /** Room for the modern version, which can be bigger. */
  modernSpot(b) { const s = this.sizeOf(b.role); if (s === b.s) return [b.i, b.j]; let best = null; for (const [a, c] of [[0, 0], [-1, 0], [0, -1], [-1, -1]]) { const i = b.i + a, j = b.j + c; if (this.tiles(i, j, s).every(([x, y]) => (x >= 0 && y >= 0 && x < N && y < N && this.grid[key(x, y)] === b.id) || this.freeTile(x, y))) if (!best || this.faceRoad(i, j, s) >= 0) best = [i, j]; } return best; }
  modernise(b) {
    if (!b.old || this.era !== 'new') return 'This is modern already'; const at = this.modernSpot(b); if (!at) return 'The modern version needs more room'; const c = this.modernCost(b); if (!this.free && this.money < c) return 'Not enough coins'; if (!this.free) this.money -= c;
    for (const [a, q] of this.tiles(b.i, b.j, b.s)) this.grid[key(a, q)] = null; const s = this.sizeOf(b.role), moved = s !== b.s; b.i = at[0]; b.j = at[1]; b.s = s; delete b.old; delete b.keep; for (const [a, q] of this.tiles(b.i, b.j, s)) { if (this.trees.delete(key(a, q))) this.on('tree', { k: key(a, q), gone: true }); this.grid[key(a, q)] = b.id; } if (moved) b.rot = Math.max(0, this.faceRoad(b.i, b.j, s)); this.recount(); return '';
  }
  /** Old things in a district of 4 x 4 tiles. Buildings under protection do not count. */
  district(p) { const inside = (i, j) => ((j / PLOT) | 0) * PLOTS + ((i / PLOT) | 0) === p, list = [...this.buildings.values()].filter(b => b.old && !b.keep && inside(b.i, b.j)), roads = [...this.oldRoads].filter(k => inside(k % N, (k / N) | 0)); return { list, roads, cost: list.reduce((s, b) => s + this.modernCost(b), 0) + roads.length * 5 }; }
  moderniseDistrict(p) { const d = this.district(p); if (!d.list.length && !d.roads.length) return { err: 'Nothing old is left in this district' }; if (!this.free && this.money < d.cost) return { err: 'Not enough coins' }; for (const k of d.roads) this.oldRoads.delete(k); if (!this.free) this.money -= d.roads.length * 5; return { done: d.list.filter(b => !this.modernise(b)), left: d.list.filter(b => b.old).length }; }

  // ---- disasters: off unless the player wants them, and nothing is lost for good ----
  strike(kind) {
    if (this.trial) return null; const all = [...this.buildings.values()].filter(b => b.linked && !b.fire && !b.hurt && b.role !== 'park' && b.role !== 'stop'); if (all.length < 4) return null; kind ??= ['quake', 'flood', 'storm'][Math.floor(this.rand() * 3)];
    const wet = b => { for (let j = b.j - 3; j < b.j + b.s + 3; j++) for (let i = b.i - 3; i < b.i + b.s + 3; i++) if (!this.land[key(Math.max(0, Math.min(N - 1, i)), Math.max(0, Math.min(N - 1, j)))]) return true; return false; }; let pool = kind === 'flood' ? all.filter(wet) : all; if (pool.length < 3) { pool = all; if (kind === 'flood') kind = 'storm'; }
    if (kind === 'flood') { const c = pool[Math.floor(this.rand() * pool.length)]; pool.sort((a, b) => this.dist(a, c) - this.dist(b, c)); } else pool.sort(() => this.rand() - .5); const n = Math.min(pool.length, 3 + Math.floor(Math.min(5, this.pop / 90))), hit = pool.slice(0, n); for (const b of hit) b.hurt = 9; if (kind === 'storm') { this.weather = 'storm'; this.weatherLeft = .7; }
    this.trial = { kind, left: .75, ids: hit.map(b => b.id), saved: 0, n }; this.on('trial', this.trial); return this.trial;
  }
  /** The player helps one building. */
  rescue(b) { const t = this.trial; if (!t || !t.ids.includes(b.id)) return false; t.ids.splice(t.ids.indexOf(b.id), 1); t.saved++; delete b.hurt; if (!t.ids.length) this.endTrial(); return true; }
  endTrial() { const t = this.trial; this.trial = null; this.trialIn = 3 + this.rand() * 3; let lost = 0, helped = 0; for (const id of t.ids) { const b = this.buildings.get(id); if (!b) continue; if (this.covered(b, 'safety') && this.rand() < .5) { delete b.hurt; helped++; } else { b.hurt = 1.2; lost++; } } const coins = t.saved * 45 + (lost ? 0 : 120); if (!this.free) this.money += coins; this.mood(lost ? -3 : 5, 1.5); this.on('trialend', { ...t, lost, helped, coins }); }
  faceRoad(i, j, s) {
    for (let r = 0; r < 4; r++) for (let k = 0; k < s; k++) {
      const [dx, dz] = D4[r], a = dx ? (dx > 0 ? i + s : i - 1) : i + k, b = dz ? (dz > 0 ? j + s : j - 1) : j + k;
      if (this.isRoad(a, b)) return r;
    }
    return -1;
  }
  place(role, i, j, rot = null, look = null) {
    const err = this.check(role, i, j); if (err) return { err };
    if (!this.free) this.money -= this.costOf(role);
    for (const [a, b] of this.tiles(i, j, this.sizeOf(role))) if (this.trees.delete(key(a, b))) this.on('tree', { k: key(a, b), gone: true });
    if (role === 'road') { this.grid[key(i, j)] = 'road'; this.recount(); return { road: true }; }
    if (role === 'tree') { this.trees.set(key(i, j), Math.floor(this.rand() * 3)); if (!this.free) this.count.trees++; this.on('tree', { k: key(i, j) }); return { tree: true }; }
    const s = this.sizeOf(role), f = this.faceRoad(i, j, s); if (role === 'rail') rot = (this.railDir(i, j) + 2) % 4;
    const b = { id: this.next++, role, i, j, s, rot: rot ?? Math.max(0, f), level: 1, look: look ?? (this.rand() < .5 ? 'a' : 'b'), people: 0, happy: 60, ripe: 0, fire: 0, name: ((l, r) => l[Math.floor(r * l.length)])(firstNames(this.nat), this.rand()) };
    this.buildings.set(b.id, b); for (const [a, c] of this.tiles(i, j, s)) this.grid[key(a, c)] = b.id;
    this.recount(); return { b };
  }
  remove(i, j) {
    const g = this.grid[key(i, j)];
    if (g === 'road') { this.grid[key(i, j)] = null; this.oldRoads.delete(key(i, j)); this.recount(); return { road: true }; }
    if (typeof g === 'number') { const b = this.buildings.get(g); this.drop(b); return { b }; }
    if (this.trees.has(key(i, j))) { this.trees.delete(key(i, j)); this.on('tree', { k: key(i, j), gone: true }); return { tree: true }; }
    return {};
  }
  drop(b) { this.buildings.delete(b.id); for (const [a, c] of this.tiles(b.i, b.j, b.s)) this.grid[key(a, c)] = null; this.recount(); }

  /** Finds the main road network and which buildings are on it. */
  recount() {
    const comp = new Int32Array(N * N).fill(-1); let best = -1, most = -1, n = 0;
    const touching = [];
    for (let s = 0; s < N * N; s++) if (this.grid[s] === 'road' && comp[s] < 0) {
      const q = [s]; comp[s] = n; touching.push(0);
      while (q.length) { const c = q.pop(), i = c % N, j = (c / N) | 0; for (const [a, b] of D4) if (this.isRoad(i + a, j + b) && comp[key(i + a, j + b)] < 0) { comp[key(i + a, j + b)] = n; q.push(key(i + a, j + b)); } }
      n++;
    }
    for (const b of this.buildings.values()) { b.nets = this.doors(b).map(k => comp[k]); for (const c of new Set(b.nets)) touching[c]++; }
    touching.forEach((c, k) => { if (c > most) { most = c; best = k; } });
    for (const b of this.buildings.values()) b.linked = best >= 0 && b.nets.includes(best);
    this.comp = comp; this.main = best; this.network();
  }
  /** Road tiles next to a building. */
  doors(b) {
    const r = [];
    for (let k = 0; k < b.s; k++) for (const [a, c] of [[b.i + k, b.j + b.s], [b.i + b.s, b.j + k], [b.i + k, b.j - 1], [b.i - 1, b.j + k]]) if (this.isRoad(a, c)) r.push(key(a, c));
    return r;
  }
  dist(a, b) { return Math.hypot(a.i + a.s / 2 - b.i - b.s / 2, a.j + a.s / 2 - b.j - b.s / 2); }
  /** Which services stand next to a stop. One stop alone leads nowhere. */
  network() { const stops = this.stops = [...this.buildings.values()].filter(b => b.role === 'stop' && this.works(b)); this.lines = {}; if (stops.length < 2) return; for (const b of this.buildings.values()) { if (!this.works(b)) continue; const k = this.v(b, 'fun') ? 'fun' : ['health', 'safety', 'school'].includes(b.role) ? b.role : ''; if (k && !this.lines[k] && stops.some(s => this.dist(s, b) <= this.v(s, 'radius') + .5)) this.lines[k] = true; } }
  covered(home, kind) {
    if (this.lines[kind] && this.stops.some(s => this.dist(home, s) <= this.v(s, 'radius') + .5)) return true;
    for (const b of this.buildings.values()) {
      if (!b.linked || b.hurt) continue;
      const hit = kind === 'fun' ? this.v(b, 'fun') : b.role === kind;
      if (hit && this.dist(home, b) <= this.v(b, 'radius')) return true;
    }
    return false;
  }

  // ---- time ----
  step(dt) {                                                 // dt in days
    if (dt <= 0) return; this.effort();
    const day = Math.floor(this.t); this.t += dt; if (Math.floor(this.t) !== day && this.pop >= 20) { if (this.feastDay()) { this.mood(7, 1); this.on('feast', true); } else if (this.feastDay(day)) { const coins = Math.min(500, 40 + this.pop * 2); if (!this.free) this.money += coins; this.on('feast', coins); } } const W = this.W, era = this.e;
    this.network(); for (const b of this.buildings.values()) if (b.hurt && !this.trial?.ids.includes(b.id) && (b.hurt -= dt) <= 0) { delete b.hurt; this.on('mended', b); }
    if (this.trial) { if ((this.trial.left -= dt) <= 0) this.endTrial(); } else if (this.trials && this.pop >= 60 && !this.feastDay() && (this.trialIn -= dt) <= 0) this.strike();
    if (this.auto) { this.weatherLeft -= dt; if (this.weatherLeft <= 0) this.changeWeather(); }
    const sum = { water: 0, food: 0, energy: 0, jobs: 0, sales: 0, goods: 0, upkeep: 0, dirtBy: [] };
    const homes = [], pop = this.pop, workers = pop * .55; let oldPop = 0, kept = 0;
    for (const b of this.buildings.values()) { sum.upkeep += this.v(b, 'upkeep'); if (b.old) { if (b.role === 'home') oldPop += b.people; if (b.keep && b.linked) kept++; } if (b.role === 'home') homes.push(b); else if (this.works(b)) sum.jobs += this.v(b, 'jobs'); if (this.v(b, 'dirt')) sum.dirtBy.push(b); }
    const staff = sum.jobs ? clamp(workers / sum.jobs, 0, 1) : 1, work = workers ? clamp(sum.jobs / workers, 0, 1) : 1;
    const essential = Math.max(.6, staff);                   // people run wells and farms first
    for (const b of this.buildings.values()) {
      if (!this.works(b)) continue; const wind = ROLES[b.role].wind ? W.wind : 1;
      sum.water += this.v(b, 'water') * W.well * essential; sum.food += this.v(b, 'food') * essential * (b.role === 'farm' ? W.farm : wind);
      sum.energy += this.v(b, 'energy') * essential * wind; sum.sales += this.v(b, 'sales') * staff; sum.goods += this.v(b, 'goods') * staff;
    }
    this.kept = kept; sum.goods += Math.min(14, kept) * 16;   // visitors come for the historic centre
    for (const d of this.deals) sum[d.good] = Math.max(0, sum[d.good] + d.n); this.deals = this.deals.filter(d => (d.left -= dt) > 0 || (this.on('dealend', d), false));
    const need = { water: pop * W.water, food: pop, energy: (pop - Math.min(pop, oldPop) * (this.era === 'new' ? .4 : 0)) * era.energyUse * W.energy };
    const cap = { water: 60 + sum.water * .8, food: 80 + sum.food * 1.5 }, ok = {};
    for (const r of ['water', 'food']) {
      this[r] = clamp(this[r] + (sum[r] - need[r]) * dt, 0, cap[r]);
      ok[r] = need[r] < .5 || this[r] > .01 ? 1 : clamp(sum[r] / need[r], 0, 1);
    }
    ok.energy = need.energy < .5 ? 1 : clamp(sum.energy / need.energy, 0, 1); ok.jobs = work;
    this.flow = { supply: sum, need, ok, cap, staff };

    // homes
    this.mods = this.mods.filter(m => (m.left -= dt) > 0);
    const extra = this.mods.reduce((s, m) => s + m.v, 0) + W.mood + Math.min(8, this.bricks / 8) + Math.min(3, this.wild / 5) + Math.min(6, kept * .5) + (this.tax <= 10 ? (10 - this.tax) * 1.2 : (10 - this.tax) * 2.4);
    let total = 0, joy = 0, weight = 0; const vis = this.miss = { health: 0, safety: 0, school: 0, fun: 0 };
    for (const h of homes) {
      const c = h.cover = { health: this.covered(h, 'health'), safety: this.covered(h, 'safety'), school: this.covered(h, 'school'), fun: this.covered(h, 'fun') };
      const wants = { fun: this.peak >= 12, health: this.peak >= 40, safety: this.peak >= 60, school: this.peak >= 90 };
      let m = 0;
      if (h.linked) m = 24 * ok.water + 24 * ok.food + 15 * ok.energy + 13 * work; else m = 12;
      for (const [k, w] of [['fun', 7], ['health', 6], ['safety', 5], ['school', 6]]) { if (!wants[k] || c[k]) m += w; else vis[k]++; }
      let dirt = 0; for (const b of sum.dirtBy) { const d = this.dist(h, b); if (d < 5) dirt += this.v(b, 'dirt') * (1 - d / 5); }
      h.dirt = dirt; m = clamp(m + extra - dirt * 2.2, 0, 100);
      h.happy += (m - h.happy) * Math.min(1, dt * 3);
      const max = ERAS[this.eraOf(h)].capacity[h.level - 1]; h.max = max;
      if (this.works(h) && h.happy > 50) h.people = Math.min(max, h.people + (h.happy - 44) / 42 * (2 + max * .75) * dt);
      else if (h.happy < 38 || !h.linked) h.people = Math.max(0, h.people - (1.2 + max * .35) * dt);
      const ready = h.linked && h.people > max * .95 && h.happy > 70 && (h.level === 1 ? this.peak >= 25 && (c.fun || c.health) : h.level === 2 ? this.peak >= 100 && c.school && c.safety && c.health : false);
      h.ripe = ready ? h.ripe + dt : Math.max(0, h.ripe - dt);
      if (h.ripe > .5) { h.level++; h.ripe = 0; this.on('grow', h); }
      const f = Math.floor(h.people); total += f; joy += h.happy * (f + .5); weight += f + .5;
    }
    if (total > this.pop) this.count.people += total - this.pop; this.pop = total; this.happy = weight ? joy / weight : 60;
    if (total > this.peak) { const was = this.peak; this.peak = total; for (const r in ROLES) if (ROLES[r].unlock > was && ROLES[r].unlock <= total) this.on('unlock', r); }

    // money
    const buyers = sum.sales ? clamp(pop * 3.2 / sum.sales, 0, 1) : 0;
    this.income = { tax: pop * this.tax * .28, trade: sum.sales * buyers + sum.goods, upkeep: -sum.upkeep };
    if (!this.free) this.money += (this.income.tax + this.income.trade + this.income.upkeep) * dt;

    this.fires(dt); this.people(dt); if (!this.free) this.promote();
  }

  changeWeather(to) {
    const bag = ['sun', 'sun', 'sun', 'cloud', 'cloud', 'rain', 'rain', 'storm', 'snow', 'heat', 'fog'];
    if (!to) do to = bag[Math.floor(this.rand() * bag.length)]; while (to === this.weather);
    this.weather = to; this.weatherLeft = .8 + this.rand() * 1.4; this.on('weather', to);
  }
  fires(dt) {
    for (const b of [...this.buildings.values()]) {
      if (b.role === 'park' || b.role === 'water' || b.hurt) continue;
      const guard = this.covered(b, 'safety');
      if (!b.fire) {
        const p = (this.peak > 35 ? .0042 : 0) * (this.weather === 'heat' ? 3 : this.weather === 'storm' ? 2 : this.W.rain || this.W.snow ? .3 : 1) * (guard ? .5 : 1);
        if (this.rand() < p * dt) this.ignite(b);
      } else {
        b.fire += dt * (this.W.rain ? .5 : 1);
        if (guard && b.fire > .12) { b.fire = 0; this.on('saved', b); }
        else if (b.fire > .45) { this.drop(b); this.on('burnt', b); }
      }
    }
  }
  ignite(b) { b.fire = .001; this.on('fire', b); }
  /** One day in every seven is a festival. */
  feastDay(t = this.t) { return Math.floor(t) % 7 === 5; }
  mood(v, days) { this.mods.push({ v, left: days }); }

  // ---- what people ask for ----
  people(dt) {
    for (const q of [...this.requests]) {
      q.left -= dt;
      if (this.done(q)) { this.requests.splice(this.requests.indexOf(q), 1); if (!this.free) this.money += q.reward; this.count.wishes++; this.mood(4, 1.5); this.on('done', q); }
      else if (q.left <= 0) { this.requests.splice(this.requests.indexOf(q), 1); this.mood(-5, 1.2); this.on('late', q); }
    }
    this.requestIn -= dt;
    if (this.requestIn > 0 || this.pop < 3 || this.requests.length >= 3) return;
    const q = this.ask(); this.requestIn = q ? .45 + this.rand() * .5 : .2;
    if (q) { this.requests.push(q); this.on('ask', q); }
  }
  ask() {
    const f = this.flow, homes = [...this.buildings.values()].filter(b => b.role === 'home' && b.people >= 1 && b.linked);
    if (!homes.length) return null;
    const has = k => this.requests.some(q => q.kind === k), list = [], old = this.era === 'old', nm = r => kind(r, this);
    const add = (kind, text, w, days, reward, more = {}) => { if (!has(kind)) list.push({ kind, text, w, left: days, days, reward, ...more }); };
    const bare = k => homes.find(h => h.cover && !h.cover[k]);
    if (f.supply.water < f.need.water * 1.08) add('water', old ? 'The buckets come up empty. We need another well.' : 'The taps are running dry. We need more water.', f.ok.water < 1 ? 9 : 4, 1.6, 180);
    if (f.supply.food < f.need.food * 1.08) add('food', old ? 'There is not enough bread for everyone. Give us a farm.' : 'Shelves are empty and we are hungry. We need more food.', f.ok.food < 1 ? 9 : 4, 1.8, 220);
    if (f.supply.energy < f.need.energy * 1.05) add('energy', old ? 'The fires are going out. We need more firewood.' : 'The lights keep going off. We need more power.', f.ok.energy < 1 ? 7 : 3, 1.8, 220);
    if (f.ok.jobs < .8) add('jobs', old ? 'I have strong hands and no work.' : 'I have been looking for a job for weeks.', 4, 2.2, 200);
    for (const [k, min, text] of [['fun', 10, `The children have nowhere to play. A ${nm('park')} near my home would help.`], ['health', 32, `My mother is ill and there is no ${nm('health')} near us.`], ['safety', 48, `Who comes when a house burns? We need a ${nm('safety')}.`], ['school', 72, `Our children want to learn to read. Please build a ${nm('school')}.`]]) {
      const h = this.peak >= min && bare(k); if (h) add(k, text, 3, 2.6, 260, { home: h.id, from: h.name });
    }
    if (this.pop > 6) add('trees', 'It is so bare here. Could you plant 5 trees?', .8, 2.2, 90, { goal: this.trees.size + 5 });
    if (this.pop > 10) add('bricks', 'Build us something fun out of loose bricks. 12 or more!', 1, 3, 200, { goal: this.bricks + 12 });
    if (this.pop > 40) { let room = 0; for (let k = 0; k < N * N; k++) if (this.land[k] && this.grid[k] === null) room++; if (room < 60) add('land', 'There is hardly any room left here. Could the island grow?', 3, 3, 300, { goal: this.plots.length + 1 }); }
    if (this.tax > 13) add('tax', 'Taxes are too high. Please bring them down to 12%.', 5, 1.5, 60);
    if (!list.length) return null;
    let r = this.rand() * list.reduce((s, q) => s + q.w, 0), q = list[0]; for (q of list) if ((r -= q.w) <= 0) break;
    const h = q.home ? this.buildings.get(q.home) : homes[Math.floor(this.rand() * homes.length)];
    return { ...q, id: this.next++, home: h.id, from: h.name };
  }
  done(q) {
    const f = this.flow, h = this.buildings.get(q.home);
    switch (q.kind) {
      case 'water': case 'food': return f.supply[q.kind] >= f.need[q.kind] * 1.12;
      case 'energy': return f.supply.energy >= f.need.energy * 1.08;
      case 'jobs': return f.ok.jobs >= .92;
      case 'trees': return this.trees.size >= q.goal;
      case 'bricks': return this.bricks >= q.goal;
      case 'land': return this.plots.length >= q.goal;
      case 'tax': return this.tax <= 12;
      default: return h ? this.covered(h, q.kind) : false;
    }
  }
  /** The worst problem of a home, used for bubbles and thoughts. */
  problem(h) {
    const o = this.flow.ok; if (!o) return null;
    if (h.fire) return 'fire'; if (h.hurt) return 'hurt'; if (!h.linked) return 'road';
    if (o.water < .97) return 'water'; if (o.food < .97) return 'food'; if (o.energy < .95) return 'energy';
    if (o.jobs < .7) return 'jobs'; if (h.dirt > 2) return 'dirt'; return null;
  }

  save() { const o = {}; for (const k of ['era', 'nat', 'name', 't', 'money', 'tax', 'weather', 'auto', 'weatherLeft', 'food', 'water', 'pop', 'happy', 'next', 'requests', 'requestIn', 'mods', 'peak', 'free', 'plots', 'rank', 'count', 'deals', 'week', 'stars', 'guide', 'trials', 'trialIn']) o[k] = this[k]; o.oldRoads = [...this.oldRoads]; o.n = N; o.roads = this.grid.flatMap((g, k) => g === 'road' ? [k] : []); o.trees = [...this.trees]; o.b = [...this.buildings.values()].map(({ cover, nets, linked, dirt, max, ...b }) => b); return o; }
  /** Saves from before the sea grew used a 22 x 22 map. */
  static move(o) { const m = k => key(k % BASE + OFF, ((k / BASE) | 0) + OFF); return { ...o, n: N, plots: [], roads: o.roads.map(m), trees: o.trees.map(([k, t]) => [m(k), t]), b: o.b.map(b => ({ ...b, i: b.i + OFF, j: b.j + OFF })) }; }
  static load(o) {
    if (o.n !== N) o = Sim.move(o); const s = new Sim(o.era, o.name); if (!NAT.includes(o.nat)) o.nat = ''; for (const k in o) if (!['roads', 'trees', 'b', 'n', 'plots', 'oldRoads'].includes(k)) s[k] = o[k]; s.oldRoads = new Set((o.oldRoads || []).filter(k => o.roads.includes(k))); for (const b of o.b) if (b.hurt > 2) b.hurt = .3; s.setPlots(o.plots || []); if (!o.count) s.guide = -1;
    for (const k of o.roads) s.grid[k] = 'road'; s.trees = new Map(o.trees);
    for (const b of o.b) { s.buildings.set(b.id, b); for (const [a, c] of s.tiles(b.i, b.j, b.s)) s.grid[key(a, c)] = b.id; }
    s.recount(); return s;
  }
}

/** Small starting town, or a large sample city for the title screen. */
export function layout(sim, kind) {
  sim.free = true; const c = 11, road = (a, b) => { a += OFF; b += OFF; if (sim.grid[key(a, b)] !== 'road') sim.place('road', a, b); };
  const put = (r, i, j, level = 1, people) => { const x = sim.place(r, i + OFF, j + OFF).b; if (x) { x.level = level; x.people = people ?? (r === 'home' ? sim.e.capacity[level - 1] : 0); } };
  if (kind === 'start') {
    for (let i = c - 3; i <= c + 3; i++) road(i, c); 
    put('home', c - 2, c - 1, 1, 3); put('home', c - 1, c - 1, 1, 2); put('home', c, c - 1, 1, 2); put('water', c + 1, c - 1); put('farm', c + 1, c + 1); put('power', c - 3, c + 1);
  } else {
    for (let i = 3; i <= 18; i++) for (const j of [5, 10, 15]) road(i, j);
    for (let j = 5; j <= 15; j++) for (const i of [3, 8, 13, 18]) road(i, j);
    const plan = [['landmark', 9, 8], ['school', 11, 11], ['health', 4, 11], ['work', 14, 13], ['farm', 14, 16], ['farm', 9, 16], ['power', 16, 13], ['water', 19, 10], ['water', 2, 8], ['clean', 5, 16], ['clean', 4, 16], ['safety', 11, 9], ['shop', 7, 9], ['shop', 12, 11], ['park', 11, 6], ['park', 7, 6], ['park', 6, 14], ['clean', 19, 6], ['safety', 14, 11], ['shop', 16, 9]];
    for (const [r, i, j] of plan) put(r, i, j);
    let q = 0; for (let j = 3; j <= 17; j++) for (let i = 2; i <= 19; i++) if (sim.freeTile(i + OFF, j + OFF) && sim.faceRoad(i + OFF, j + OFF, 1) >= 0) { const d = Math.hypot(i - 10, j - 9); q++; if (q % 7 === 3) { sim.place('tree', i + OFF, j + OFF); continue; } put('home', i, j, d < 4 ? 3 : d < 6.6 ? 2 : 1); }
  }
  let s = 41; const rnd = () => (s = s * 16807 % 2147483647) / 2147483647;
  for (let k = 0; k < N * N; k++) { const i = k % N, j = (k / N) | 0, edge = Math.hypot(i - 10.5 - OFF, j - 10.5 - OFF); if (sim.land[k] === 1 && sim.grid[k] === null && !sim.trees.has(k) && rnd() < (edge > 7 ? .5 : .13)) sim.trees.set(k, Math.floor(rnd() * 3)); }
  sim.free = false; sim.recount(); sim.pop = [...sim.buildings.values()].reduce((a, b) => a + Math.floor(b.people), 0); sim.peak = kind === 'start' ? 0 : sim.pop;
}
