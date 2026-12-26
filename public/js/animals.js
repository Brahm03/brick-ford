// Wild and farm animals of the old town. They graze, wander, hop, flee and hunt.
import * as THREE from 'three';
import { TILE, N, HALF } from './data.js';
import { key } from './sim.js';

const M = new THREE.Matrix4(), R = new THREE.Matrix4(), T = new THREE.Matrix4(), P = new THREE.Vector3(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), E = new THREE.Euler(0, 0, 0, 'YXZ');
const W = N * TILE, SIZE = 1.3, rnd = (a, b) => a + Math.random() * (b - a);
export const ABOUT = {
  deer: ['Deer', 'Shy. Lives where many trees grow.'], rabbit: ['Rabbit', 'Lives on open grass.'], boar: ['Wild boar', 'Digs for food between the trees.'], fox: ['Fox', 'Hunts rabbits, mostly at night.'], bear: ['Bear', 'Rare. Needs a real forest, and is afraid of no one.'],
  cow: ['Cow', 'Belongs to a farm nearby.'], sheep: ['Sheep', 'Belongs to a farm nearby.'], chicken: ['Chicken', 'Belongs to a farm nearby.'],
};
const DOING = { idle: 'Eating', rest: 'Resting', walk: 'Wandering', run: 'Running away', hunt: 'Hunting' };

export class Animals {
  constructor(world) { this.w = world; this.list = []; this.gulls = []; this.t = 0; this.count = 0; }
  reset() { this.list.length = this.gulls.length = 0; this.t = 0; }
  open(x, z) { const a = Math.floor(x + HALF), b = Math.floor(z + HALF); if (a < 0 || b < 0 || a >= W || b >= W) return false; const s = this.w.sim, k = key((a / TILE) | 0, (b / TILE) | 0); return s.land[k] > 0 && s.grid[k] === null && this.w.top[b * W + a] < .02 && this.w.studs.has(k); }
  spawn(kind, near) {
    for (let n = 0; n < 24; n++) { const x = near ? near.x + rnd(-20, 20) : rnd(-HALF, HALF), z = near ? near.z + rnd(-20, 20) : rnd(-HALF, HALF); if (!this.open(x, z)) continue;
      const d = this.w.animalInfo[kind], a = { kind, d, x, z, a: rnd(0, 6.28), v: 0, do: 'idle', left: rnd(1, 6), phase: rnd(0, 6), grow: 0, tilt: 0, near, look: 0, size: SIZE * rnd(.88, 1.1), parts: [] }; M.makeScale(0, 0, 0);
      a.parts.push(this.w.B(kind + '_body').add(M)); if (d.head) a.parts.push(this.w.B(kind + '_head').add(M)); for (const _ of d.legs || []) a.parts.push(this.w.B(kind + '_leg').add(M)); this.list.push(a); return a; }
  }
  gone(a) { for (const p of a.parts) p.batch.remove(p); this.list.splice(this.list.indexOf(a), 1); }
  /** How many of each kind the land can feed. */
  want() {
    const s = this.w.sim; let free = 0; for (let k = 0; k < N * N; k++) if (s.land[k] === 1 && s.grid[k] === null) free++; const t = s.trees.size, c = (n, m) => Math.min(m, Math.floor(n));
    return { deer: Math.min(c(t / 9, 7), c(free / 14, 7)), rabbit: c(free / 24, 8), boar: Math.min(c(t / 22, 3), c(free / 40, 3)), fox: Math.min(c(t / 24, 2), c(free / 45, 2)), bear: t > 45 && free > 110 ? 1 : 0 };
  }
  settle() {
    const s = this.w.sim, want = this.want(), have = {}; for (const a of this.list) if (!a.near) have[a.kind] = (have[a.kind] || 0) + 1; for (const k in want) { if ((have[k] || 0) < want[k]) this.spawn(k); else if (have[k] > want[k]) { const a = this.list.find(b => b.kind === k && !b.near && !b.leaving); if (a) a.leaving = true; } }
    const farms = [...s.buildings.values()].filter(b => b.role === 'farm').slice(0, 5); for (const f of farms) { const own = this.list.filter(a => a.near?.id === f.id); for (const [k, n] of [['cow', 1], ['sheep', 2], ['chicken', 3]]) if (own.filter(a => a.kind === k).length < n) { this.spawn(k, { id: f.id, x: (f.i + 1) * TILE - HALF, z: (f.j + 1) * TILE - HALF }); break; } }
    for (const a of this.list) if (a.near && !s.buildings.has(a.near.id)) a.leaving = true; this.count = this.list.filter(a => !a.near).length; s.wild = this.count;
    if (!this.gulls.length) for (let n = 0; n < 7; n++) { M.makeScale(0, 0, 0); this.gulls.push({ o: n * .16 + rnd(0, .08), h: rnd(0, 7), r: rnd(-9, 9), p: rnd(0, 6), parts: [this.w.B('gull_body').add(M), this.w.B('gull_wing').add(M), this.w.B('gull_wing').add(M)] }); }
  }
  scare(x, z, r = 26) { for (const a of this.list) if (Math.hypot(a.x - x, a.z - z) < r) this.flee(a, x, z); }
  flee(a, x, z) { if (a.kind === 'bear' && a.do !== 'run') return; a.do = 'run'; a.left = rnd(1.4, 2.8); a.want = Math.atan2(a.x - x, a.z - z) + rnd(-.5, .5); }
  update(dt, { night, wind, storm }) {
    const s = this.w.sim; if (s.era !== 'old' || !this.w.animalInfo) return; if ((this.t -= dt) <= 0) { this.t = .7; this.settle(); }
    for (const a of [...this.list]) {
      a.grow = a.leaving ? a.grow - dt * .8 : Math.min(1, a.grow + dt * 1.2); if (a.leaving && a.grow <= 0) { this.gone(a); continue; } const d = a.d; a.left -= dt; a.look -= dt;
      if (a.look <= 0) { a.look = .3; let near = 8, who = null; if (a.kind !== 'bear' && a.kind !== 'chicken') for (const g of this.w.agents) { const q = Math.hypot(g.x - a.x, g.z - a.z); if (q < near && (!d.farm || g.car && q < 4)) { near = q; who = g; } }
        if (a.kind === 'rabbit' || a.kind === 'chicken') for (const f of this.list) if (f.kind === 'fox' && f.do === 'hunt' && Math.hypot(f.x - a.x, f.z - a.z) < 9) who = f; if (who) this.flee(a, who.x, who.z);
        if (a.kind === 'fox' && a.do !== 'run') { const r = this.list.filter(b => b.kind === 'rabbit').sort((p, q) => Math.hypot(p.x - a.x, p.z - a.z) - Math.hypot(q.x - a.x, q.z - a.z))[0]; if (a.do === 'hunt') { if (!r || a.left <= 0) { a.do = 'rest'; a.left = rnd(6, 14); } else a.want = Math.atan2(r.x - a.x, r.z - a.z); } else if (r && Math.hypot(r.x - a.x, r.z - a.z) < 26 && Math.random() < (night > .4 ? .05 : .012)) { a.do = 'hunt'; a.left = rnd(4, 7); } } }
      if (a.left <= 0) { if (a.do === 'idle' || a.do === 'rest') { a.do = 'walk'; a.left = rnd(2, 6); a.want = a.near && Math.hypot(a.x - a.near.x, a.z - a.near.z) > 17 ? Math.atan2(a.near.x - a.x, a.near.z - a.z) : a.a + rnd(-1.5, 1.5); } else { a.do = Math.random() < .2 + night * .5 ? 'rest' : 'idle'; a.left = rnd(3, 9) * (1 + night); } }
      let go = a.do === 'walk' ? d.walk : a.do === 'run' ? d.run : a.do === 'hunt' ? d.run * .82 : 0; if (d.hop && go) go *= .35 + .9 * Math.max(0, Math.sin(a.phase));
      if (go) { let e = a.want - a.a; e = Math.atan2(Math.sin(e), Math.cos(e)); a.a += THREE.MathUtils.clamp(e, -1, 1) * Math.min(1, dt * (a.do === 'walk' ? 2.2 : 7)); }
      a.v += (go - a.v) * Math.min(1, dt * 5); const nx = a.x + Math.sin(a.a) * a.v * dt, nz = a.z + Math.cos(a.a) * a.v * dt, fx = a.x + Math.sin(a.a) * 1.6, fz = a.z + Math.cos(a.a) * 1.6;
      if (this.open(nx, nz) && this.open(fx, fz) || !this.open(a.x, a.z) && a.stuck > .4) { a.x = nx; a.z = nz; a.stuck = 0; } else if (!this.open(a.x, a.z)) { a.stuck = (a.stuck || 0) + dt; a.do = 'run'; a.left = 1; if (!a.lost) a.want = rnd(0, 6.28); a.lost = (a.lost || 0) + dt; if (a.lost > 5) a.leaving = true; } else { for (let q = .5; q < 3.2; q += .45) { const l = a.a + q, r = a.a - q; if (this.open(a.x + Math.sin(l) * 2, a.z + Math.cos(l) * 2)) { a.want = l; break; } if (this.open(a.x + Math.sin(r) * 2, a.z + Math.cos(r) * 2)) { a.want = r; break; } } a.v *= .8; if (!go) { a.do = 'walk'; a.left = 1.5; } }
      if (this.open(a.x, a.z)) a.lost = 0; this.draw(a, dt);
    }
    // gulls ride the wind around the coast
    this.fly = (this.fly || 0) + dt * .055; const reach = 74 + Math.sqrt(s.plots?.length || 0) * 11; for (const g of this.gulls) { const t = this.fly + g.o, r = reach + g.r + 12 * Math.sin(t * 3.1), x = Math.cos(t) * r, z = Math.sin(t) * r, a = Math.atan2(-Math.sin(t), Math.cos(t)), glide = Math.max(0, Math.sin(this.fly * 14 + g.p)), f = Math.sin(this.fly * 190 + g.p * 9) * .5 * glide + .12, k = storm ? 0 : 2; Q.setFromEuler(E.set(.05, a, .32)); R.compose(P.set(x, 21 + g.h + 2 * Math.sin(t * 5 + g.p), z), Q, S.setScalar(Math.max(.001, k))); g.parts[0].batch.set(g.parts[0], R);
      for (const q of [0, 1]) { Q.setFromEuler(E.set(0, q ? Math.PI : 0, f)); T.compose(P.set(q ? -.1 : .1, .05, 0), Q, S.setScalar(1)); g.parts[1 + q].batch.set(g.parts[1 + q], M.multiplyMatrices(R, T)); } }
  }
  draw(a, dt) {
    const d = a.d; let y = .2, pitch = 0; a.phase += dt * (d.hop ? (a.v > .3 ? 9 : 0) : a.v * (d.step || 1) * 5.5 / a.size); if (d.hop) { const h = a.v > .3 ? Math.max(0, Math.sin(a.phase)) : 0; y += h * d.hop * (.6 + a.v * .09); pitch = -h * .35; }
    const eat = a.do === 'idle' && a.v < .3; if (d.peck) pitch = eat ? Math.max(0, Math.sin(a.phase += dt * 5)) * .7 : 0; Q.setFromEuler(E.set(pitch, a.a, a.do === 'run' ? Math.sin(a.phase) * .04 : 0)); const k = a.size * Math.max(.001, a.grow); const low = a.do === 'rest' && d.legs && a.v < .1; a.low = (a.low || 0) + ((low ? d.legs[0][1] * .72 : 0) - (a.low || 0)) * Math.min(1, dt * 2.5);
    R.compose(P.set(a.x, y + Math.abs(Math.sin(a.phase)) * a.v * .012 - a.low * k, a.z), Q, S.setScalar(k)); let n = 0; a.parts[0].batch.set(a.parts[n++], R);
    if (d.head) { const down = eat ? d.graze + Math.sin(a.phase + performance.now() * .002) * .09 : low ? .15 : 0; a.tilt += (down - a.tilt) * Math.min(1, dt * 2.6); Q.setFromEuler(E.set(a.tilt, eat ? Math.sin(performance.now() * .0006 + a.size * 50) * .3 : 0, 0)); T.compose(P.set(...d.head), Q, S.setScalar(1)); a.parts[n].batch.set(a.parts[n++], M.multiplyMatrices(R, T)); }
    const run = Math.min(1, a.v / d.run + .45) * (a.v > .15 ? 1 : 0); (d.legs || []).forEach((l, i) => { const f = a.do === 'run' || a.do === 'hunt' ? (i < 2 ? 0 : Math.PI * .8) + i % 2 * .5 : [0, Math.PI, Math.PI, 0][i]; Q.setFromEuler(E.set(Math.sin(a.phase + f) * .62 * run + (a.low > .05 ? (i < 2 ? -1.35 : 1.35) * Math.min(1, a.low / .3) : 0), 0, 0)); T.compose(P.set(...l), Q, S.setScalar(1)); a.parts[n].batch.set(a.parts[n++], M.multiplyMatrices(R, T)); });
  }
  text(a) { return [ABOUT[a.kind][0], `${DOING[a.do]}. ${ABOUT[a.kind][1]}`]; }
}
