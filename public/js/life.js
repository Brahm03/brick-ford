// Street life and festivals: stalls, benches, sitting people, bunting, dancers, fireworks.
// Only for the eye. Nothing here is saved, and a stall makes room as soon as something is built on its spot.
import * as THREE from 'three';
import { TILE, N, HALF } from './data.js';
import { key } from './sim.js';
import { NATIONS } from './nations.js';

const X = i => (i + .5) * TILE - HALF, W = N * TILE, D4 = [[0, 1], [1, 0], [0, -1], [-1, 0]], ONE = [1, 1, 1];
const hash = (k, s = 0) => { let h = Math.imul(k + 1, 374761393) ^ Math.imul(s + 7, 668265263); h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
const M = new THREE.Matrix4(), P = new THREE.Vector3(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), Y = new THREE.Vector3(0, 1, 0);
const PLAIN = [[.55, .02, .02], [.02, .12, .4], [.75, .75, .72], [.6, .35, .02], [.04, .25, .1], [.35, .5, .6], [.7, .5, .04]];
// Which pieces belong where. The Classic look borrows from everywhere.
const SETS = {
  uz_old: { lot: ['uz_old_lot_spice', 'uz_old_lot_tapchan', 'uz_old_lot_potter'], pave: ['uz_old_pave_carpets', 'uz_old_pave_samovar'], ride: 'uz_old_rider' },
  uz_new: { lot: ['uz_new_lot_melons', 'uz_new_lot_plov', 'uz_new_lot_books'], pave: ['uz_new_pave_bread', 'uz_new_pave_bench', 'new_pave_cafe', 'uz_new_pave_stop'], ride: 'new_bike' },
  us_old: { lot: ['us_old_lot_smith', 'us_old_lot_wagon', 'us_old_lot_store'], pave: ['us_old_pave_porch', 'us_old_pave_trough', 'us_old_pave_board'], ride: 'us_old_rider' },
  us_new: { lot: ['us_new_lot_hotdog', 'us_new_lot_icecream', 'us_new_lot_lemonade'], pave: ['us_new_pave_hydrant', 'us_new_pave_stop', 'new_pave_cafe'], ride: 'new_bike' },
  uk_old: { lot: ['uk_old_lot_fish', 'uk_old_lot_puppets', 'uk_old_lot_veg'], pave: ['uk_old_pave_flowers', 'uk_old_pave_churns'], ride: 'uk_old_rider' },
  uk_new: { lot: ['uk_new_lot_chips', 'uk_new_lot_market', 'uk_new_lot_tea'], pave: ['uk_new_pave_phone', 'uk_new_pave_stop', 'uk_new_pave_bench', 'new_pave_cafe'], ride: 'new_bike' },
  _old: { lot: ['uk_old_lot_veg', 'us_old_lot_smith', 'uk_old_lot_fish'], pave: ['uk_old_pave_flowers', 'uk_old_pave_churns', 'us_old_pave_porch'], ride: 'uk_old_rider' },
  _new: { lot: ['uk_new_lot_market', 'us_new_lot_hotdog', 'us_new_lot_icecream'], pave: ['new_pave_cafe', 'uk_new_pave_bench', 'uk_new_pave_bench'], ride: 'new_bike' },
};
// People at a piece: x, height, z, turn. Half turns look away from the road.
const SELL = [[0, .2, -.75, 0], [-.7, .2, 1.75, Math.PI], [.75, .2, 1.95, Math.PI]], FOLK = {
  lot: SELL, lot_tapchan: [[-1.05, .5, -.1, 1.6], [1.05, .5, .1, -1.6], [0, .5, -.85, 0]], lot_puppets: [[-.9, .05, 1.35, Math.PI], [0, .05, 1.4, Math.PI], [.9, .05, 1.35, Math.PI]], lot_wagon: [[0, .2, 1.6, .6]], lot_smith: [[.5, .2, -.5, 0]], lot_icecream: [[-.5, .2, 1.6, Math.PI], [-1.2, .2, 1.9, Math.PI]], lot_chips: [[-.4, .2, 1.7, Math.PI], [.6, .2, 1.9, Math.PI]], lot_hotdog: [[-.2, .2, -1.0, 0], [.2, .2, 1.4, Math.PI]], lot_melons: [[0, .2, -1.0, 0], [.4, .2, 1.7, Math.PI]], lot_books: [[.9, .2, 1.2, Math.PI]],
  pave_cafe: [[-1.25, .15, 0, 1.6], [.25, .15, 0, 1.6]], pave_bench: [[-.4, .15, -.05, 0]], pave_stop: [[-.5, .2, -.05, 0], [.55, .2, -.02, 0]], pave_porch: [[.45, .25, 0, 0]], pave_bread: [[1.25, 0, 0, -1.2]], pave_samovar: [[1.2, .1, 0, -1.4]], pave_flowers: [], pave_churns: [],
};
/** What is being celebrated: a day in the life of the city, or a real holiday on the player's calendar. */
export function festival(sim, now = new Date()) {
  if (!sim || sim.pop < 20) return null; const n = sim.nat || 'xx', old = sim.era === 'old', d = `${now.getMonth() + 1}-${now.getDate()}`;
  if (d === '12-31' || d === '1-1') return { name: 'New Year', set: 'xx', real: true }; const own = { uz: 'Navruz', us: 'Fourth of July', uk: old ? 'May Fair' : 'Bonfire Night', xx: old ? 'Harvest fair' : 'City festival' }[n];
  const real = { uz: '3-21', us: '7-4', uk: old ? '5-1' : '11-5' }[n] === d; return real || sim.feastDay() ? { name: own, set: n, real } : null;
}

export class Life {
  constructor(world) { this.w = world; this.items = new Map(); this.solid = new Set(); this.folk = []; this.dance = []; this.closed = new Set(); this.feast = null; this.next = 0; this.t = 0; this.boom = 0; this.onBoom = () => {}; }
  get set() { const s = this.w.sim; return SETS[`${s.nat || ''}_${s.era}`]; }
  geo(n) { return this.w.geo['life_' + n] ? 'life_' + n : null; }
  reset() { this.items.clear(); this.solid.clear(); this.folk.length = this.dance.length = 0; this.closed.clear(); this.feast = null; this.next = 0; }
  ride() { return this.geo(this.set.ride); }
  /** Everything that should stand in the street now: key -> [model, x, y, z, turn, kind]. */
  plan() {
    const w = this.w, s = w.sim, out = new Map(), pave = [], lot = [], lite = w.lite, set = this.set, taken = new Set(this.closed); if (this.feast) for (const k of this.flagSpots) taken.add(k);
    for (let k = 0; k < N * N; k++) {
      const i = k % N, j = (k / N) | 0, g = s.grid[k];
      if (g === 'road') {
        const mask = w.roads.get(k)?.m; if ((mask !== 5 && mask !== 10) || taken.has(k)) continue;
        for (let r = 0; r < 4; r++) { const [dx, dz] = D4[r], b = s.grid[key(i + dx, j + dz)]; if (s.isRoad(i + dx, j + dz) || typeof b !== 'number' || i + dx < 0 || i + dx >= N) continue; const o = s.buildings.get(b), h = hash(k, r), busy = o && (o.role === 'tavern' || o.role === 'shop' || o.role === 'landmark' || o.role === 'wonder'); if (!o?.linked || h > (busy ? .85 : .3)) continue;
          let l = set.pave; if (o.role === 'home') l = l.filter(n => !/cafe|carpets|samovar|bread/.test(n)); if (!l.length) continue; const n = l[(i + j + r + Math.floor(hash(k, r + 9) * 2)) % l.length], a = hash(k, r + 5) < .5 ? -2 : 2; pave.push([h, `p${k}/${r}`, n, X(i) + dx * 3.62 + (dz ? a : 0), .54, X(j) + dz * 3.62 + (dx ? a : 0), Math.atan2(-dx, -dz), n.split('_').slice(-2).join('_')]); }
      } else if (g === null && s.land[k] === 1 && !s.trees.has(k) && hash(k, 3) < .5) {
        const r = D4.findIndex(([a, b]) => s.isRoad(i + a, j + b)); if (r < 0 || this.bricksOn(i, j)) continue; let near = 0; for (let b = -3; b <= 3; b++) for (let a = -3; a <= 3; a++) if (typeof s.grid[key(i + a, j + b)] === 'number' && i + a >= 0 && i + a < N) near++; if (near < 4) continue;
        const [dx, dz] = D4[r], n = set.lot[(i + j * 2 + Math.floor(hash(k, 4) * 2)) % set.lot.length]; lot.push([hash(k, 3), 'l' + k, n, X(i) + dx * 1.9, .2, X(j) + dz * 1.9, Math.atan2(dx, dz), n.split('_').slice(-2).join('_')]);
      }
    }
    const most = s.pop < 3 ? 0 : 3 + s.pop / 14, take = (l, n) => l.sort((a, b) => a[0] - b[0]).slice(0, Math.floor(n)).forEach(([, id, ...v]) => out.set(id, v)); take(lot, Math.min(lite ? 10 : 22, most)); take(pave, Math.min(lite ? 16 : 46, most * 2));
    if (this.feast) for (const [k, n, x, z, a] of this.decor) out.set('f' + k + n, [n, x, .2, z, a, '']);
    return out;
  }
  bricksOn(i, j) { const w = this.w; for (let z = 0; z < TILE; z++) for (let x = 0; x < TILE; x++) if (w.cells.get((j * TILE + z) * W + i * TILE + x)?.size || w.cells.get((j * TILE + z) * W + i * TILE + x)?.length) return true; return false; }
  refresh() {
    const w = this.w, s = w.sim; if (!s || !this.ride()) return; const want = this.plan(), skin = w.skin('person') || (s.era === 'old' ? 'person_old' : 'person'), cloth = NATIONS[s.nat]?.cloth || PLAIN; let changed = false;
    for (const [id, o] of this.items) { const v = want.get(id); if (v && v[0] === o.n) continue; o.it.batch.remove(o.it); for (const f of o.folk) this.drop(f); this.items.delete(id); changed = true; }
    for (const [id, v] of want) { if (this.items.has(id)) continue; const [n, x, y, z, a, kind] = v, g = this.geo(n); if (!g) continue; const seed = hash(id.length * 131 + Math.round(x * 7 + z * 13)), o = { n, x, z, a, kind, folk: [], it: w.B(g).add(this.at(x, y, z, a), /cafe|melons|bike/.test(n) ? cloth[Math.floor(seed * cloth.length)] : ONE, seed) }; this.items.set(id, o); changed = true;
      const c = Math.cos(a), q = Math.sin(a); (FOLK[kind] || (kind.startsWith('lot') ? FOLK.lot : [])).forEach(([fx, fy, fz, fa], m) => { if (m && hash(seed * 1e6 | 0, m) < .25) return; const f = { x: x + fx * c + fz * q, y: y - .2 + fy, z: z - fx * q + fz * c, a: a + fa, p: hash(m * 17 + (seed * 1e5 | 0)) * 6.28, it: null, skin, tint: cloth[Math.floor(hash((seed * 1e5 | 0) + m * 31) * cloth.length)] }; if (fy < .12 && kind.startsWith('pave')) f.y = y + fy; f.it = w.B(skin).add(this.at(f.x, f.y, f.z, f.a, 1.1), f.tint); o.folk.push(f); this.folk.push(f); }); }
    if (changed) { this.solid.clear(); for (const o of this.items.values()) { if (!o.kind) continue; const lot = o.kind.startsWith('lot'), hx = lot ? 1.6 : 1.2, hz = lot ? 1.1 : .2, c = Math.cos(o.a), q = Math.sin(o.a); for (let a = -hx; a <= hx + .01; a += .4) for (let b = -hz; b <= hz + .01; b += .4) this.solid.add(Math.floor(o.z - a * q + b * c + HALF) * W + Math.floor(o.x + a * c + b * q + HALF)); } }
  }
  drop(f) { f.it?.batch.remove(f.it); f.it = null; this.folk.splice(this.folk.indexOf(f), 1); }
  at(x, y, z, a = 0, s = 1) { return M.compose(P.set(x, y, z), Q.setFromAxisAngle(Y, a), S.setScalar(s)); }

  // ---- festivals ----
  /** Starts, changes or ends the festival. The square is the busiest road tile in the middle of town; cars go around it. */
  celebrate(f) {
    const w = this.w, s = w.sim; if (!this.ride()) return; const id = f && f.name; if (id === (this.feast?.name || null) && (!f || s.grid[this.feast.k] === 'road')) return;
    for (const d of this.dance) d.it.batch.remove(d.it); this.dance.length = 0; this.closed.clear(); this.feast = null; this.next = 0; if (!f) return;
    let cx = 0, cz = 0, n = 0; for (const b of s.buildings.values()) if (b.linked) { cx += b.i; cz += b.j; n++; } if (!n) return; cx /= n; cz /= n; let k = -1, bd = 1e9; for (const [q, r] of w.roads) { const c = [1, 2, 4, 8].filter(x => r.m & x).length, d = Math.hypot(q % N - cx, ((q / N) | 0) - cz) - c * .8; if (c > 1 && d < bd) { bd = d; k = q; } } if (k < 0) return;
    const i = k % N, j = (k / N) | 0, x = X(i), z = X(j), dir = D4.find(([a, b]) => s.isRoad(i + a, j + b)), front = key(i + dir[0], j + dir[1]), a = Math.atan2(dir[0], dir[1]), stage = f.set === 'us' || f.set === 'xx', skin = w.skin('person') || (s.era === 'old' ? 'person_old' : 'person'), cloth = NATIONS[s.nat]?.cloth || PLAIN;
    this.feast = { ...f, k, x, z }; this.closed.add(k); if (stage) this.closed.add(front); for (const g of [...w.agents]) if (g.car && this.closed.has(key(Math.floor((g.x + HALF) / TILE), Math.floor((g.z + HALF) / TILE)))) { g.it.batch.remove(g.it); w.agents.splice(w.agents.indexOf(g), 1); }
    this.flagSpots = [...w.roads].filter(([q, r]) => (r.m === 5 || r.m === 10) && !this.closed.has(q) && Math.hypot(q % N - i, ((q / N) | 0) - j) < 7 && (q % N + ((q / N) | 0)) % 2 === 0).sort((p, q) => Math.hypot(p[0] % N - i, ((p[0] / N) | 0) - j) - Math.hypot(q[0] % N - i, ((q[0] / N) | 0) - j)).slice(0, w.lite ? 8 : 16).map(q => q[0]);
    this.decor = [[k, `${f.set}_${s.era}_feast`, x, z, a], ...this.flagSpots.map(q => { const ns = w.roads.get(q).m === 5; return [q, `${f.set}_${s.era}_flags`, X(q % N) + (ns ? 0 : 2), X((q / N) | 0) + (ns ? 2 : 0), ns ? 0 : Math.PI / 2]; })];
    const add = (px, pz) => this.dance.push({ x: px, z: pz, p: Math.random() * 6.28, it: w.B(skin).add(this.at(px, .2, pz), cloth[Math.floor(Math.random() * cloth.length)]) }); const crowd = Math.min(w.lite ? 12 : 26, 6 + s.pop / 10); this.ring = !stage; this.dir = dir;
    if (this.ring) for (let m = 0; m < 9; m++) add(x, z); else for (let m = 0; m < crowd; m++) { const u = (m % 5 - 2) * 1.0 + Math.random() * .3, v = 2.7 + Math.floor(m / 5) * 1.25 + Math.random() * .4; add(x + dir[0] * v + dir[1] * u, z + dir[1] * v + dir[0] * u); }
  }
  burst(x, y, z) { const w = this.w, C = [[3, .4, .2], [3, 2.1, .3], [.4, 1.4, 3.6], [.6, 2.6, .6], [3, .6, 2.4], [2.6, 2.6, 2.6]], c = C[Math.floor(Math.random() * C.length)], c2 = Math.random() < .5 ? c : C[Math.floor(Math.random() * C.length)], n = w.lite ? 34 : 70, v = 9 + Math.random() * 6; for (let k = 0; k < n; k++) { const u = Math.random() * 2 - 1, a = Math.random() * 6.28, r = Math.sqrt(1 - u * u), q = v * (.8 + Math.random() * .3); w.bit(x, y, z, Math.cos(a) * r * q, u * q, Math.sin(a) * r * q, 1.25, -.45, 1.3 + Math.random() * .6, k % 3 ? c : c2, .95); } this.onBoom(); }
  update(dt, real, night) {
    const w = this.w, s = w.sim; if (!s) return; this.t += dt; if ((this.next -= real) <= 0) { this.next = 1; this.refresh(); }
    const away = night > .75 && !this.feast; if (away !== this.away) { this.away = away; this.tick = 1; } this.tick = (this.tick || 0) + real; // sitting people do not need every frame
    if (this.tick > .05) { this.tick = 0; for (const f of this.folk) { const u = this.t * 1.3 + f.p; f.it.batch.set(f.it, this.at(f.x, f.y + Math.max(0, Math.sin(u * 2)) * .03, f.z, f.a + Math.sin(u * .6) * .28, away ? .0001 : 1.1)); } }
    const F = this.feast; if (!F) return; this.dance.forEach((d, m) => { const u = this.t * 5 + (this.ring ? m * .7 : d.p), y = .22 + Math.abs(Math.sin(u)) * .32; if (this.ring) { const a = m / this.dance.length * 6.283 + this.t * .45, r = 2.95; d.it.batch.set(d.it, this.at(F.x + Math.cos(a) * r, y + .1, F.z + Math.sin(a) * r, -a - Math.PI / 2, 1.1)); } else d.it.batch.set(d.it, this.at(d.x, y, d.z, Math.atan2(F.x - d.x, F.z - d.z) + Math.sin(u * .5) * .4, 1.1)); });
    if (dt > 0 && Math.random() < real * (w.lite ? 3 : 7)) { const c = [[.9, .1, .1], [.95, .75, .1], [.1, .5, .9], [.95, .95, .9], [.3, .75, .2]][Math.floor(Math.random() * 5)]; w.bit(F.x + (Math.random() - .5) * 14, 9 + Math.random() * 4, F.z + (Math.random() - .5) * 14, 0, -2.2, 0, .32, 0, 4, c, .95); }
    if (/bonfire/i.test(F.name) && Math.random() < real * 14) w.bit(F.x + (Math.random() - .5), 2.2, F.z + (Math.random() - .5), 0, 4, 0, 1.5, -1, .7, [6, 2, .2], .7);
    if (dt > 0 && night > .45 && (this.boom -= real) <= 0) { this.boom = .5 + Math.random() * 1.6; const c = this.cam; if (!c) return; P.set((Math.random() - .5) * 1.7, .1 + Math.random() * .75, .5).unproject(c).sub(c.position).normalize(); const h = 15 + Math.random() * 14, d = P.y < -.05 ? Math.min(170, Math.max(25, (c.position.y - h) / -P.y)) : 55 + Math.random() * 50; this.burst(c.position.x + P.x * d, c.position.y + P.y * d, c.position.z + P.z * d); }   // always somewhere on the screen
  }
}
