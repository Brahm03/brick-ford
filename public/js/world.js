// Turns the simulation into a scene: ground, roads, buildings, loose bricks, traffic, smoke.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { TILE, N, HALF, PLOT, PLOTS, ERAS, PAINTS, PARTS } from './data.js';
import { key } from './sim.js';
import { NATIONS } from './nations.js';
import { Animals } from './animals.js';
import { Life } from './life.js';
import { Trips } from './trips.js';
import { Batch, BrickPool, brickGeo, plastic, PLA, PAINT, MET, WIN, WAT, LAMP } from './brick.js';

const lin = hex => { const c = new THREE.Color('#' + hex); return [c.r, c.g, c.b]; };
const M = new THREE.Matrix4(), M2 = new THREE.Matrix4(), P = new THREE.Vector3(), Q = new THREE.Quaternion(), ONE = new THREE.Vector3(1, 1, 1), Y = new THREE.Vector3(0, 1, 0), S = new THREE.Vector3();
const at = (x, y, z, r = 0, s = 1) => M.compose(P.set(x, y, z), Q.setFromAxisAngle(Y, r), S.setScalar(s));
export const tileX = i => (i + .5) * TILE - HALF;
const GRASS = { '': ['4d9a44', '4f9d46', '4b9742', '519f49'].map(lin), ...Object.fromEntries(Object.entries(NATIONS).map(([k, n]) => [k, n.grass.map(lin)])) }, SAND = ['d9c08c', 'd6bc87'].map(lin);
const W = N * TILE;                                         // studs across
const SMOKE = { uz_old_work: [[4.6, 8.4, -3.8, .8]], uz_new_work: [[6.2, 11.6, -6.2, .9]], us_old_work: [[4, 12.6, -5.4, .9]], us_new_work: [[5.9, 15.6, 3.2, 1]], uk_old_work: [[6, 28, -4.6, 1.2]], uk_old_workb: [[-4.6, 12.4, 2, .9], [1.2, 13.6, 2.4, .9], [5.6, 12, -4.4, .9]], uk_new_work: [[6.2, 18.4, 4.6, 1]], uk_old_home1a: [[3.1, 9.7, -.6, .5]], uk_old_home1b: [[-2.6, 10.6, -.5, .5]], uk_old_home2a: [[0, 15.4, -1.1, .5]], uk_old_tavern: [[-2.7, 13.8, -1.1, .5]], us_old_home1a: [[3.1, 9.2, -1, .5]], us_old_home1b: [[-1.9, 9.2, -.9, .5]], us_old_wonder: [[5.2, 6.3, 4.65, 1]], old_home1a: [[1.5, 10.3, -1.5, .5]], old_home1b: [[1.5, 10.3, -1.5, .5]], old_home2a: [[-2, 14.5, -2, .5]], old_home2b: [[-2, 14.5, -2, .5]], old_home3a: [[-2.5, 18.2, -1, .5], [2.5, 18.2, -1, .5]], old_home3b: [[-2.5, 18.2, -1, .5], [2.5, 18.2, -1, .5]], old_work: [[-5, 14.8, -4, 1]],
  new_work: [[-5.4, 11.9, 4.6, 1], [-2.8, 11.9, 4.6, 1]], new_power: [[-4, 10.2, -3.6, 2.6], [3.2, 10.2, -3.6, 2.6], [-5.4, 13.6, 4, .8]] };
const BARE = new Set(['home', 'water', 'clean', 'health', 'safety']);  // lots that keep their studs

export class World {
  constructor(scene) {
    this.scene = scene; this.mat = plastic(); this.g = new THREE.Group(); scene.add(this.g); this.geo = {}; this.batch = {}; this.shown = new Map(); this.roads = new Map(); this.treeItems = new Map(); this.builds = []; this.free = new Map(); this.cells = new Map(); this.nextBrick = 1;
    this.pool = new BrickPool(this.g, this.mat); this.top = new Float32Array(W * W); this.base = new Float32Array(W * W); this.agents = []; this.spinners = []; this.angle = 0;
    this.plates = new Batch(this.g, brickGeo(1, TILE, 1.2, TILE), this.mat, { cap: 400, shadow: false });
    this.studHi = new Batch(this.g, this.studTile(12, true), this.mat, { cap: 120, shadow: false }); this.studLo = new Batch(this.g, this.studTile(6, false), this.mat, { cap: 400, shadow: false }); this.studs = new Map(); this.studNo = { add: () => ({ batch: this.studNo }), remove() {} };
    this.contact(); this.particles(); this.animals = new Animals(this); this.life = new Life(this); this.trips = new Trips(this); this.wets = []; this.rising = [];
  }
  async load(era, nat = '', onProgress, both = false) {   // both: a modern city that kept old buildings
    const L = new GLTFLoader(), get = async n => {
      if (this.geo['@' + n]) return; const r = await fetch(`models/${n}.json`); if (!r.ok) throw new Error('models are missing'); const rd = r.body.getReader(), parts = []; let got = 0; for (;;) { const { done, value } = await rd.read(); if (done) break; parts.push(value); got += value.length; this.loaded = (this.loaded || 0) + value.length; onProgress?.({ loaded: this.loaded }); }
      const file = JSON.parse(await new Blob(parts).text()); if (file.t) { Object.assign(this.info, file.t); this.colorList = Object.values(file.colors).map(lin); } const bin = atob(file.glb), buf = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) buf[i] = bin.charCodeAt(i); const g = await L.parseAsync(buf.buffer, ''); g.scene.updateMatrixWorld(true);
      g.scene.traverse(o => { if (!o.isMesh) return; const s = o.geometry, d = new THREE.BufferGeometry(); d.setIndex(s.index);
        const p = s.attributes.position, n0 = s.attributes.normal, uv = s.attributes.uv, a = new Float32Array(p.count * 3), b = new Float32Array(p.count * 3), c = new Float32Array(p.count * 2), v = new THREE.Vector3(), sc = new THREE.Vector3().setFromMatrixScale(o.matrixWorld).x;
        for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(o.matrixWorld).toArray(a, i * 3); v.fromBufferAttribute(n0, i).normalize().toArray(b, i * 3); c[i * 2] = uv.getX(i); c[i * 2 + 1] = uv.getY(i); }
        d.setAttribute('position', new THREE.BufferAttribute(a, 3)); d.setAttribute('normal', new THREE.BufferAttribute(b, 3)); d.setAttribute('uv', new THREE.BufferAttribute(c, 2)); d.setAttribute('color', s.attributes.color);
        this.geo[(o.name || o.parent.name).replace(/^more_/, '')] = d; });
      this.geo['@' + n] = true;
    };
    if (!this.info) { const j = await (await fetch('models/bricks-2.json')).json(); this.info = j.t; this.animalInfo = j.a; this.colors = Object.fromEntries(Object.entries(j.colors).map(([k, v]) => [k, lin(v)])); this.colorList = Object.values(this.colors); }
    await Promise.all([get('common-2'), ...(both && era === 'new' ? ['old', 'new'] : [era]).flatMap(e => [get(e + '-2'), get(`more-${e}-1`), nat && get(`${nat}-${e}-1`)])]); get(`life-${era}-1`).then(() => { this.life.next = 0; }).catch(() => {});   // the city also works without its street life
  }
  /** The nation's own version of a model, if it has one. */
  skin(name, era = this.sim.era) { const s = this.sim, n = s.nat && `${s.nat}_${era}_${name}`; return n && this.geo[n] ? n : null; }
  /** Every design a building can have here. */
  looks(role, level = 1, era = this.sim.era) { const { nat } = this.sim, k = `${era}_${role}` + (role === 'home' ? level : ''), l = role === 'home' ? ['a', 'b'] : ['', 'b'], f = p => l.map(x => p + x).filter(x => this.info[x]), own = nat ? f(`${nat}_${k}`) : []; return own.length ? own : f(k); }
  B(name) { return this.batch[name] ??= new Batch(this.g, this.geo[name], this.mat, { cap: 8 }); }
  studTile(seg, bevel) {
    const one = brickGeo(0, 1, .4, 1), p = [], n = [], u = [], idx = [], pr = bevel ? [[.3, 0, 1, 0, .5], [.3, .16, 1, 0, 1], [.27, .2, 0, 1, 1]] : [[.3, 0, 1, 0, .6], [.3, .2, .5, .8, 1]]; one.dispose();
    for (let x = 0; x < TILE; x++) for (let z = 0; z < TILE; z++) { const s = p.length / 3; for (const [r, y, a, b, ao] of pr) for (let k = 0; k < seg; k++) { const t = 6.28319 * k / seg; p.push(x - 3.5 + r * Math.cos(t), y, z - 3.5 + r * Math.sin(t)); n.push(a * Math.cos(t), b, a * Math.sin(t)); u.push(ao, 4.5 / 8); }
      for (let q = 0; q < pr.length - 1; q++) for (let k = 0; k < seg; k++) { const j = (k + 1) % seg, a = s + q * seg; idx.push(a + k, a + seg + k, a + seg + j, a + k, a + seg + j, a + j); } let t = s + (pr.length - 1) * seg; if (!bevel) { const o = p.length / 3; for (let k = 0; k < seg; k++) { const w = 6.28319 * k / seg; p.push(x - 3.5 + .3 * Math.cos(w), .2, z - 3.5 + .3 * Math.sin(w)); n.push(0, 1, 0); u.push(1, 4.5 / 8); } t = o; } for (let k = 1; k < seg - 1; k++) idx.push(t, t + k + 1, t + k); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(u, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(p.length).fill(1), 3)); g.setIndex(idx); return g;
  }
  contact() { // soft dark contact patch under every building
    const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), d = x.createImageData(64, 64); for (let j = 0; j < 64; j++) for (let i = 0; i < 64; i++) { const e = v => Math.min(1, Math.max(0, (32 - Math.abs(v - 31.5)) / 13)); const s = v => v * v * (3 - 2 * v); d.data[(j * 64 + i) * 4 + 3] = 150 * s(e(i)) * s(e(j)); } x.putImageData(d, 0, 0);
    const g = new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2); g.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(12).fill(1), 3)); const m = new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false, color: 0, polygonOffset: true, polygonOffsetFactor: -2 });
    this.shade = new Batch(this.g, g, m, { cap: 64, shadow: false, receive: false });
  }

  // ---- whole city ----
  show(sim, bricks = []) {
    this.clear(); this.sim = sim; this.grass = {}; this.syncLand(false);
    for (const b of sim.buildings.values()) this.addBuilding(b, false); this.syncRoads(); for (const k of sim.trees.keys()) this.addTree(k); this.syncStuds();
    for (const b of bricks) this.putBrick({ ...b }, true); sim.bricks = this.free.size;
  }
  /** Brings plates in line with the land map. New plates rise out of the sea. */
  syncLand(animate) {
    const sim = this.sim, tiles = []; this.landItems ??= new Map(); let n = 0;
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const k = key(i, j), l = sim.land[k]; if (!l) continue; const x = tileX(i), z = tileX(j), t = l === 2 ? SAND[(i + j) % 2] : GRASS[sim.nat || ''][(i * 7 + j * 13) % 4], o = this.landItems.get(k); tiles.push([k, x, z]);
      if (o) { if (this.grass[k] !== t) { this.grass[k] = t; this.plates.tint.setXYZ(o.at, ...t); this.plates.tint.needsUpdate = true; const s = this.studs.get(k); if (s) { s.batch.remove(s); this.studs.delete(k); } } continue; }
      this.grass[k] = t; const it = this.plates.add(at(x, animate ? -9 : -1.2, z), t); this.landItems.set(k, it); if (animate) this.rising.push({ k, it, x, z, t: -(n++ % 16) * .06 }); }
    this.phys?.land(tiles, TILE); this.syncStuds();
  }
  clear() {
    this.animals.reset(); this.life.reset(); this.trips.reset(); this.wets.length = 0; this.rising = []; this.landItems?.clear();
    for (const b of Object.values(this.batch)) b.clear(); for (const b of this.pool.map.values()) b.clear(); for (const b of [this.plates, this.studHi, this.studLo, this.shade]) b.clear();
    this.phys?.live.splice(0).forEach(o => o.body && this.phys.w.removeRigidBody(o.body)); if (this.phys) for (const id of [...this.phys.walls.keys()]) this.phys.unwall(id);
    for (const m of [this.shown, this.roads, this.treeItems, this.free, this.cells, this.studs]) m.clear(); this.builds = []; this.agents = []; this.spinners = []; this.top.fill(0); this.base.fill(0); this.bits.length = 0;
  }
  syncStuds() {
    const sim = this.sim, want = new Set(), up = new Set(this.rising.map(r => r.k)); for (const k in this.grass) { if (up.has(+k)) continue; const g = sim.grid[k]; if (g === null || (typeof g === 'number' && BARE.has(sim.buildings.get(g).role) && sim.buildings.get(g).s === 1)) want.add(+k); }
    for (const [k, it] of this.studs) if (!want.has(k)) { it.batch.remove(it); this.studs.delete(k); }
    for (const k of want) if (!this.studs.has(k)) this.studs.set(k, this.studLo.add(at(tileX(k % N), 0, tileX((k / N) | 0)).clone(), this.grass[k]));
    this.lodAt = null;
  }
  lod(cam) { // nearby studs get bevels, distant ones do not
    if (this.lodAt && this.lodAt.distanceToSquared(cam) < 16) return; this.lodAt = cam.clone();
    for (const [k, it] of this.studs) { const d = Math.hypot(cam.x - tileX(k % N), cam.y, cam.z - tileX((k / N) | 0)), b = this.lite ? (d < 130 ? this.studLo : this.studNo) : d < 62 ? this.studHi : this.studLo; if (it.batch !== b) { it.batch.remove(it); this.studs.set(k, b.add(at(tileX(k % N), 0, tileX((k / N) | 0)).clone(), this.grass[k])); } }
  }
  syncRoads() {
    const sim = this.sim; for (let k = 0; k < N * N; k++) { const i = k % N, j = (k / N) | 0, r = sim.grid[k] === 'road', m = r ? (sim.isRoad(i, j - 1) ? 1 : 0) | (sim.isRoad(i + 1, j) ? 2 : 0) | (sim.isRoad(i, j + 1) ? 4 : 0) | (sim.isRoad(i - 1, j) ? 8 : 0) : -1, o = this.roads.get(k), old = r && sim.era === 'new' && sim.oldRoads.has(k), e = old ? 'old' : sim.era;
      if (o && o.m === m && o.old === old) continue; if (o) { o.it.batch.remove(o.it); this.roads.delete(k); this.fillBase(i, j, 1, 0); } if (r) { this.roads.set(k, { m, old, it: this.B(this.skin('road_' + m, e) || `road_${e}_${m}`).add(at(tileX(i), 0, tileX(j))) }); this.fillBase(i, j, 1, -1); } }
    this.syncStuds();
  }
  addTree(k) { const n = ['tree_oak', 'tree_lime', 'tree_pine'][this.sim.trees.get(k)], r = ((k * 7919) % 100) / 100; this.dropTree(k); this.treeItems.set(k, this.B(this.skin(n) || n).add(at(tileX(k % N) + Math.round(r * 4 - 2), 0, tileX((k / N) | 0) + Math.round(((k * 104729) % 100) / 25 - 2), r * 6, .9 + r * .35), [1, 1, 1], r)); }
  dropTree(k) { const t = this.treeItems.get(k); if (t) { t.batch.remove(t); this.treeItems.delete(k); } }

  // ---- buildings ----
  tpl(b) { const l = this.looks(b.role, b.level, this.sim.eraOf(b)); return l[(b.look === 'b' ? 1 : 0) % l.length]; }
  matrix(b) { return new THREE.Matrix4().compose(new THREE.Vector3(tileX(b.i) + (b.s - 1) * TILE / 2, 0, tileX(b.j) + (b.s - 1) * TILE / 2), new THREE.Quaternion().setFromAxisAngle(Y, b.rot * Math.PI / 2), ONE); }
  addBuilding(b, animate = true) {
    const name = this.tpl(b), info = this.info[name], m = this.matrix(b), o = { b, name, m, item: null }; this.shown.set(b.id, o);
    P.setFromMatrixPosition(m); const x = P.x, z = P.z, full = b.s * TILE; o.shade = this.shade.add(new THREE.Matrix4().compose(new THREE.Vector3(x, .03, z), new THREE.Quaternion(), new THREE.Vector3(full + 2.2, 1, full + 2.2)));
    this.setBase(o, info); this.phys?.wall(b.id, x, z, full - 2, info.h * .8, full - 2);
    if (animate) { const parts = info.b.map((q, i) => ({ q, m: M2.multiplyMatrices(m, M.makeTranslation(q[1], q[2], q[3])).clone(), y: q[2] })).sort((a, c) => a.y - c.y), T = Math.min(2.4, .7 + parts.length * .006); parts.forEach((p, i) => { p.at = i / parts.length * T; }); this.builds.push({ o, parts, t: 0, i: 0, end: T + .45 }); }
    else this.finish(o);
    if (typeof b.fire === 'number' && !animate) this.syncStuds(); else this.syncStuds();
  }
  finish(o) {
    if (this.shown.get(o.b.id) !== o) return; o.item = this.B(o.name).add(o.m, [1, 1, 1], (o.b.id * .618) % 1); const sp = this.info[o.name].spin; if (sp) { const s = { o, m: o.m.clone().multiply(new THREE.Matrix4().makeTranslation(sp[0], sp[1], sp[2])), it: null, a: o.b.id }; s.it = this.B(sp[3]).add(s.m); this.spinners.push(s); o.spin = s; }
  }
  drawBrick(q, m) { const [sh, , , , w, h, d, c, rot, mat] = q; return this.pool.add(sh, w, h, d, rot, mat === PAINT ? PLA : mat, m, mat === PAINT ? [.8, .3, .2] : this.colorList[c]); }
  takeDown(id) {
    const o = this.shown.get(id); if (!o) return null; this.shown.delete(id); if (o.item) o.item.batch.remove(o.item); this.shade.remove(o.shade); if (o.spin) { o.spin.it.batch.remove(o.spin.it); this.spinners.splice(this.spinners.indexOf(o.spin), 1); }
    const k = this.builds.findIndex(a => a.o === o); if (k >= 0) { for (const p of this.builds[k].parts) if (p.it) p.it.batch.remove(p.it); this.builds.splice(k, 1); }
    this.fillBase(o.b.i, o.b.j, o.b.s, 0); this.phys?.unwall(id); this.syncStuds(); return o;
  }
  rebuild(b) { this.takeDown(b.id); this.addBuilding(b, true); this.puff(this.matrix(b), b.s * 5, 14); }
  /** The building turns into real rigid bricks. */
  collapse(id, how = 'push', from = null) {
    const o = this.takeDown(id); if (!o) return; const whole = this.info[o.name], turn = whole.spin && this.info[whole.spin[3]], all = turn && /wheel/.test(whole.spin[3]) ? whole.b.concat(turn.b.map(q => [q[0], q[1] + whole.spin[0], q[2] + whole.spin[1], q[3] + whole.spin[2], ...q.slice(4)])) : whole.b, list = all.filter(q => q[4] * q[5] * q[6] > .06 && !(q[4] > 2.5 && q[6] > 2.5 && q[5] > 2)).sort((a, b) => b[4] * b[5] * b[6] - a[4] * a[5] * a[6]).slice(0, 260), H = this.info[o.name].h, a = Math.random() * 6.28, dir = new THREE.Vector3(Math.cos(a), 0, Math.sin(a)), v = new THREE.Vector3(), w = new THREE.Vector3(), c = new THREE.Vector3().setFromMatrixPosition(o.m);
    if (from) dir.set(c.x - from.x, 0, c.z - from.z).normalize();
    for (const q of list) {
      const m = new THREE.Matrix4().multiplyMatrices(o.m, M.makeTranslation(q[1], q[2], q[3])); P.setFromMatrixPosition(m); const low = 1 - q[2] / H; v.set(0, 0, 0); w.set((Math.random() - .5) * 1.5, (Math.random() - .5) * 1.5, (Math.random() - .5) * 1.5);
      if (how === 'push') { const blast = q[2] < Math.max(3, H * .22); if (blast) v.set(P.x - c.x, 0, P.z - c.z).normalize().multiplyScalar(12 + Math.random() * 8).addScaledVector(dir, 5).setY(Math.random() * 5); else v.copy(dir).multiplyScalar(1 + 7 * q[2] / H); } if (how === 'shake') v.set((Math.random() - .5) * 13 + dir.x * 5 * q[2] / H, Math.random() * 3, (Math.random() - .5) * 13 + dir.z * 5 * q[2] / H); if (how === 'fire') v.set((c.x - P.x) * .5, -1, (c.z - P.z) * .5);
      if (how === 'hit' && from) { const d = P.distanceTo(from); if (d < 9) v.copy(P).sub(from).normalize().multiplyScalar(26 * (1 - d / 9)).addScaledVector(dir, 9 * (1 - d / 9)); }
      const mat = q[9] === PAINT ? PLA : q[9]; let col = this.colorList[q[7]]; if (how === 'fire') col = col.map(x => x * .12 + .01);
      this.phys.spawn({ shape: q[0], w: q[4], h: q[5], d: q[6], rot: q[8], mat, color: col, density: mat === MET ? 2.5 : 1 }, m, v, w, 6 + Math.random() * 5);
    }
    this.puff(o.m, o.b.s * 6, 46, how === 'fire' ? .12 : .62); this.loosen();
  }
  colOf(info) { // roof height for every stud of a template
    if (info.col) return info.col; const n = info.size * TILE, c = info.col = new Float32Array(n * n); for (const q of info.b) { const x0 = Math.max(0, Math.ceil(q[1] - q[4] / 2 + n / 2 - .5)), x1 = Math.min(n - 1, Math.floor(q[1] + q[4] / 2 + n / 2 - .5)), z0 = Math.max(0, Math.ceil(q[3] - q[6] / 2 + n / 2 - .5)), z1 = Math.min(n - 1, Math.floor(q[3] + q[6] / 2 + n / 2 - .5)); for (let z = z0; z <= z1; z++) for (let x = x0; x <= x1; x++) c[z * n + x] = Math.max(c[z * n + x], q[2] + q[5]); } return c;
  }
  setBase(o, info) { const n = o.b.s * TILE, c = this.colOf(info), X = o.b.i * TILE, Z = o.b.j * TILE; for (let z = 0; z < n; z++) for (let x = 0; x < n; x++) { const [u, v] = [[x, z], [n - 1 - z, x], [n - 1 - x, n - 1 - z], [z, n - 1 - x]][o.b.rot]; const k = (Z + z) * W + X + x; this.base[k] = c[v * n + u]; this.refresh(k); } }
  fillBase(i, j, s, h) { for (let z = 0; z < s * TILE; z++) for (let x = 0; x < s * TILE; x++) { const k = (j * TILE + z) * W + i * TILE + x; this.base[k] = h; this.refresh(k); } }
  refresh(k) { let t = this.base[k]; const l = this.cells.get(k); if (l) for (const b of l) t = Math.max(t, b.y + b.h); this.top[k] = t; }

  // ---- picking: walk the ray over the stud height map ----
  pick(ray) {
    const o = ray.origin, d = ray.direction; let t = d.y < 0 ? Math.max(0, (70 - o.y) / d.y) : 0; const p = new THREE.Vector3();
    for (let n = 0; n < 4000; n++, t += .2) { p.copy(d).multiplyScalar(t).add(o); const x = Math.floor(p.x + HALF), z = Math.floor(p.z + HALF); if (p.y < -1) return null; if (x < 0 || z < 0 || x >= W || z >= W) { if (p.y < 0) return null; continue; }
      const k = z * W + x, i = (x / TILE) | 0, j = (z / TILE) | 0; if (!this.sim.land[key(i, j)]) continue; if (p.y <= Math.max(0, this.top[k])) { const l = this.cells.get(k), hit = l?.find(b => p.y <= b.y + b.h + .2 && p.y >= b.y - .4) || null; return { x, z, k, i, j, y: Math.max(0, this.top[k]), p, brick: hit }; } }
    return null;
  }
  /** Plot of sea or land under the pointer. */
  pickPlot(ray) { const o = ray.origin, d = ray.direction; if (d.y > -.01) return -1; const t = (-1 - o.y) / d.y, i = Math.floor((o.x + d.x * t + HALF) / TILE / PLOT), j = Math.floor((o.z + d.z * t + HALF) / TILE / PLOT); return i < 0 || j < 0 || i >= PLOTS || j >= PLOTS ? -1 : j * PLOTS + i; }

  // ---- free building with loose bricks ----
  cellsOf(x, z, w, d) { const r = []; for (let b = 0; b < d; b++) for (let a = 0; a < w; a++) r.push([x + a, z + b]); return r; }
  fit(part, rot, hit) { // where a part would land
    const [shape, w0, h, d0] = PARTS[part], w = rot % 2 ? d0 : w0, d = rot % 2 ? w0 : d0, x = hit.x - Math.floor((w - 1) / 2), z = hit.z - Math.floor((d - 1) / 2), c = this.cellsOf(x, z, w, d); let y = 0, ok = true;
    for (const [a, b] of c) { if (a < 0 || b < 0 || a >= W || b >= W || !this.sim.land[key((a / TILE) | 0, (b / TILE) | 0)] || this.base[b * W + a] < 0) { ok = false; continue; } y = Math.max(y, this.top[b * W + a]); }
    return { shape, w, h, d, x, z, y: +y.toFixed(3), rot, ok, part };
  }
  brickMatrix(b, y = b.y) { return new THREE.Matrix4().makeTranslation(b.x + b.w / 2 - HALF, y, b.z + b.d / 2 - HALF); }
  putBrick(b, quiet) {
    b.id = this.nextBrick++; b.color = this.colors[b.paint]; const c = b.cells = this.cellsOf(b.x, b.z, b.w, b.d).map(([x, z]) => z * W + x); b.contacts = c.filter(k => Math.abs((this.top[k] || 0) - b.y) < .02); b.under = new Set(); b.over = new Set(); b.ground = false;
    for (const k of b.contacts) { const s = this.cells.get(k)?.find(o => Math.abs(o.y + o.h - b.y) < .02); if (s) { b.under.add(s); s.over.add(b); } else b.ground = true; }
    for (const k of c) { if (!this.cells.has(k)) this.cells.set(k, []); this.cells.get(k).push(b); this.refresh(k); }
    b.mat = b.shape === 6 ? WIN : PLA; b.item = this.pool.add(b.shape, b.w, b.h, b.d, b.rot, PLA, this.brickMatrix(b), b.color); this.free.set(b.id, b); this.sim.bricks = this.free.size;
    if (!quiet) { b.t = 0; b.fromY = 3; (this.dropping ??= []).push(b); const bad = this.unstable(b); if (bad) { setTimeout(() => this.release(bad, true), 260); return 'tips'; } } return 'ok';
  }
  /** Removes bricks from the model; as rigid bodies when they fall. */
  release(set, fall) {
    for (const b of set) { if (!this.free.delete(b.id)) continue; b.item.batch.remove(b.item); for (const k of b.cells) { const l = this.cells.get(k); if (l) { l.splice(l.indexOf(b), 1); if (!l.length) this.cells.delete(k); } this.refresh(k); } for (const u of b.under) u.over.delete(b); for (const o of b.over) o.under.delete(b);
      if (fall) this.phys.spawn({ ...b, mat: PLA, body: undefined }, this.brickMatrix(b), new THREE.Vector3(), new THREE.Vector3((Math.random() - .5) * .3, 0, (Math.random() - .5) * .3), 9); }
    this.sim.bricks = this.free.size; if (fall !== null) this.loosen();
  }
  held(without = null) { const ok = new Set(), q = []; for (const b of this.free.values()) if (b.ground && b !== without) { ok.add(b); q.push(b); } while (q.length) for (const o of q.pop().over) if (!ok.has(o) && o !== without) { ok.add(o); q.push(o); } return ok; }
  /** Drops everything that lost its support. */
  loosen() {
    for (const b of this.free.values()) if (b.ground) b.ground = b.contacts.some(k => Math.abs(this.base[k] - b.y) < .02 && !this.cells.get(k)?.some(o => o !== b && Math.abs(o.y + o.h - b.y) < .02));
    const ok = this.held(), gone = [...this.free.values()].filter(b => !ok.has(b)); if (gone.length) this.release(gone, true); return gone.length;
  }
  /** Balance: is some brick carrying a load whose centre of mass lies outside its joint? */
  unstable(fresh) {
    const chain = new Set([fresh]), q = [fresh]; while (q.length) for (const u of q.pop().under) if (!chain.has(u)) { chain.add(u); q.push(u); } if (chain.size > 160) return null; const all = this.held();
    for (const s of chain) { const left = this.held(s), load = [...all].filter(b => !left.has(b)); if (!load.length || !s.contacts.length) continue; let m = 0, x = 0, z = 0, x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9;
      for (const b of load) { const v = b.w * b.d * b.h * (b.shape === 2 || b.shape === 6 ? .5 : 1); m += v; x += v * (b.x + b.w / 2); z += v * (b.z + b.d / 2); } x /= m; z /= m; for (const k of s.contacts) { const a = k % W, c = (k / W) | 0; x0 = Math.min(x0, a); x1 = Math.max(x1, a + 1); z0 = Math.min(z0, c); z1 = Math.max(z1, c + 1); }
      const grip = .35 + .22 * Math.min(8, s.contacts.length); if (x < x0 - grip || x > x1 + grip || z < z0 - grip || z > z1 + grip) return load; }
    return null;
  }
  bricksOut() { return [...this.free.values()].sort((a, b) => a.y - b.y).map(({ shape, w, h, d, x, z, y, rot, part, paint }) => ({ shape, w, h, d, x, z, y, rot, part, paint })); }

  /** Changes the shown city into another state of the same city, piece by piece. */
  morph(next, bricks) {
    const sim = this.sim, id = b => [b.role, b.i, b.j].join(), now = new Map([...sim.buildings.values()].map(b => [id(b), b])), want = new Map([...next.buildings.values()].map(b => [id(b), b]));
    for (const [k, b] of now) { const n = want.get(k); if (n && n.level === b.level && n.look === b.look && n.rot === b.rot && !!n.old === !!b.old) continue; this.takeDown(b.id); if (!n) this.puff(this.matrix(b), b.s * 5, 16); sim.buildings.delete(b.id); for (const [x, y] of sim.tiles(b.i, b.j, b.s)) sim.grid[key(x, y)] = null; now.delete(k); }
    sim.oldRoads = next.oldRoads; if (next.plots.join() !== sim.plots.join()) { sim.setPlots(next.plots); this.syncLand(true); }
    for (let k = 0; k < N * N; k++) { const r = next.grid[k] === 'road'; if (r !== (sim.grid[k] === 'road') && (r || sim.grid[k] === 'road')) sim.grid[k] = r ? 'road' : null; }
    const fresh = []; for (const [k, b] of want) if (!now.has(k)) { const q = { ...b, id: this.nextId = (this.nextId || 1e6) + 1 }; sim.buildings.set(q.id, q); for (const [x, y] of sim.tiles(q.i, q.j, q.s)) sim.grid[key(x, y)] = q.id; fresh.push(q); }
    sim.recount(); this.syncRoads(); for (const q of fresh) this.addBuilding(q, true);
    for (const k of [...sim.trees.keys()]) if (next.trees.get(k) !== sim.trees.get(k)) { sim.trees.delete(k); this.dropTree(k); } for (const [k, t] of next.trees) if (!sim.trees.has(k)) { sim.trees.set(k, t); this.addTree(k); }
    const bk = b => [b.part, b.rot, b.x, b.z, b.y, b.paint].join(), have = new Set(bricks.map(bk)), old = [...this.free.values()], gone = old.filter(b => !have.has(bk(b))), kept = new Set(old.map(bk)); if (gone.length) this.release(gone, null); for (const b of bricks) if (!kept.has(bk(b))) this.putBrick({ ...b }, true);
    for (const k of ['name', 'pop', 'happy', 'weather']) sim[k] = next[k]; if (Math.abs(sim.t - next.t) > .04) sim.t = next.t;
  }

  // ---- traffic ----
  route(a, b, car) { // breadth-first over road tiles
    const sim = this.sim, s = sim.doors(a), goal = new Set(sim.doors(b)); if (!s.length || !goal.size) return null; const from = new Map(), start = s[Math.floor(Math.random() * s.length)], q = [start]; from.set(start, -1);
    for (let n = 0; n < q.length; n++) { const c = q[n]; if (goal.has(c)) { const r = []; for (let k = c; k !== -1; k = from.get(k)) r.push(k); return r.reverse(); } const i = c % N, j = (c / N) | 0, o = Math.random() < .5 ? 1 : -1; for (const [x, z] of [[o, 0], [0, o], [-o, 0], [0, -o]]) if (sim.isRoad(i + x, j + z) && !from.has(key(i + x, j + z)) && !(car && this.life.closed.has(key(i + x, j + z)))) { from.set(key(i + x, j + z), c); q.push(key(i + x, j + z)); } } return null;
  }
  spawnAgent(car, homes, others, trip = null) {
    const pickOne = l => l[Math.floor(Math.random() * l.length)], home = pickOne(homes), goal = pickOne(others); if (!home || !goal || home === goal) return; const back = !trip && Math.random() < .4, r = this.route(back ? goal : home, back ? home : goal, car); if (!r || r.length < 2 || (car && this.life.closed.has(r[0]))) return; const slow = !trip && car && Math.random() < .2 && this.life.ride(), o = slow ? 2.05 : car ? 1.3 : 2.92 + Math.random() * .16, pts = [], nation = NATIONS[this.sim.nat], side = car ? (nation?.left ? -1 : 1) : Math.random() < .5 ? 1 : -1;
    const c = k => [tileX(k % N), tileX((k / N) | 0)]; for (let n = 0; n < r.length; n++) { const [x, z] = c(r[n]), a = n ? c(r[n - 1]) : null, b = n < r.length - 1 ? c(r[n + 1]) : null, din = a ? [(x - a[0]) / TILE, (z - a[1]) / TILE] : [(b[0] - x) / TILE, (b[1] - z) / TILE], out = b ? [(b[0] - x) / TILE, (b[1] - z) / TILE] : din, turn = din[0] !== out[0] || din[1] !== out[1]; let ox = -din[1] * o * side, oz = din[0] * o * side; if (turn) { ox += -out[1] * o * side; oz += out[0] * o * side; } pts.push([x + ox, z + oz]); }
    const tint = pickOne(nation ? (car && this.sim.era === 'new' ? nation.tints : nation.cloth) : [[.55, .02, .02], [.02, .12, .4], [.75, .75, .72], [.03, .03, .04], [.6, .35, .02], [.04, .25, .1], [.35, .5, .6], [.5, .06, .25], [.7, .5, .04]]), plainName = car ? pickOne(ERAS[this.sim.era].cars) : ERAS[this.sim.era].person, name = trip?.name || slow || this.skin(car ? plainName : 'person') || plainName;
    const g = { car, slow, trip, home, goal, back, pts, n: 0, x: pts[0][0], z: pts[0][1], a: Math.atan2(pts[1][0] - pts[0][0], pts[1][1] - pts[0][1]), v: 0, max: trip ? trip.max : slow ? 4 + Math.random() : car ? (this.sim.era === 'old' ? 4.2 : 9 + Math.random() * 3) : 1.5 + Math.random() * .8, it: null, y: 0, s: 0, phase: Math.random() * 6 }; g.it = this.B(name).add(at(g.x, 0, g.z), tint); this.agents.push(g);
  }
  traffic(dt, night) {
    const sim = this.sim, all = [...sim.buildings.values()].filter(b => b.linked && !b.fire), homes = all.filter(b => b.role === 'home' && b.people >= 1), others = all.filter(b => b.role !== 'power'); const want = [Math.min(80, sim.pop * .4) * (1 - .7 * night), Math.min(sim.era === 'old' ? 16 : 40, sim.pop * .16) * (1 - .5 * night)], have = [0, 0]; for (const g of this.agents) if (!g.trip) have[+g.car]++;
    for (const t of [0, 1]) if (have[t] < want[t] && homes.length && Math.random() < dt * 9) this.spawnAgent(!!t, homes, others);
    for (const g of [...this.agents]) {
      const p = g.pts[g.n + 1]; g.s = Math.min(1, g.s + dt * 2); let go = g.max; const fx = Math.sin(g.a), fz = Math.cos(g.a);
      if (g.car) for (const o of this.agents) if (o !== g && o.car && !!o.slow === !!g.slow) { const x = o.x - g.x, z = o.z - g.z, f = x * fx + z * fz; if (f > 0 && f < 6.5 && Math.abs(x * fz - z * fx) < 1.3 && Math.cos(o.a - g.a) > .3) go = Math.min(go, f < 5 ? 0 : o.v); }
      g.stuck = go < .2 ? (g.stuck || 0) + dt : 0; g.v += (go - g.v) * Math.min(1, dt * (g.car ? 3 : 8)); let gone = !p || g.stuck > 9;
      if (p) { const x = p[0] - g.x, z = p[1] - g.z, d = Math.hypot(x, z); if (d < g.v * dt + (g.car ? 1.1 : .2)) { g.n++; } else { const a = Math.atan2(x, z); let e = a - g.a; e = Math.atan2(Math.sin(e), Math.cos(e)); g.a += e * Math.min(1, dt * (g.car ? 4.5 : 9)); if (Math.abs(e) > .6 && g.car) g.v *= 1 - dt * 2; const dx = g.car ? Math.sin(g.a) : x / d, dz = g.car ? Math.cos(g.a) : z / d; g.x += dx * g.v * dt; g.z += dz * g.v * dt; } }
      const i = Math.floor((g.x + HALF) / TILE), j = Math.floor((g.z + HALF) / TILE); if (!sim.isRoad(i, j)) gone = true;
      if (gone) { g.it.batch.remove(g.it); this.agents.splice(this.agents.indexOf(g), 1); continue; }
      let y = .21; if (!g.car) { const lx = g.x - tileX(i), lz = g.z - tileX(j), X = Math.abs(lx) > 2.6, Z = Math.abs(lz) > 2.6; if ((X && Z) || (X && !sim.isRoad(i + Math.sign(lx), j)) || (Z && !sim.isRoad(i, j + Math.sign(lz)))) y = .54; } g.y += (y - g.y) * Math.min(1, dt * 14);
      g.phase += dt * g.v * 5; Q.setFromEuler(E.set(0, g.a, g.car ? 0 : Math.sin(g.phase) * .07)); g.it.batch.set(g.it, M.compose(P.set(g.x, g.y + (g.car ? 0 : Math.abs(Math.sin(g.phase)) * .1), g.z), Q, S.setScalar(Math.min(1, g.s) * (g.car ? 1 : 1.15))));
    }
  }

  /** Closed buildings: dust and sparks, and water around them in a flood. */
  trouble(dt) {
    const sim = this.sim, t = sim.trial; this.wet ??= new Batch(this.g, new THREE.BoxGeometry(1, 1, 1).setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(72).fill(1), 3)), new THREE.MeshPhysicalMaterial({ color: '#2f86b0', transparent: true, opacity: .62, roughness: .08, depthWrite: false }), { cap: 12, shadow: false });
    const want = t?.kind === 'flood' ? t.ids.map(id => sim.buildings.get(id)).filter(Boolean) : []; for (const q of [...this.wets]) { const on = want.includes(q.b); q.h += ((on ? 1.5 : 0) - q.h) * Math.min(1, dt * 1.4); if (!on && q.h < .06) { this.wet.remove(q.it); this.wets.splice(this.wets.indexOf(q), 1); continue; } const s = q.b.s * TILE + 5; this.wet.set(q.it, M.compose(P.set(tileX(q.i) + (q.b.s - 1) * 4, q.h / 2, tileX(q.j) + (q.b.s - 1) * 4), Q.identity(), S.set(s, q.h + .02 * Math.sin(performance.now() / 300 + q.b.id), s))); }
    for (const b of want) if (!this.wets.some(q => q.b === b)) this.wets.push({ b, i: b.i, j: b.j, h: .05, it: this.wet.add(at(0, -50, 0)) });
    for (const b of sim.buildings.values()) if (b.hurt && Math.random() < dt * 3) { const o = this.shown.get(b.id); if (!o) continue; const r = b.s * 3, x = tileX(b.i) + (b.s - 1) * 4 + (Math.random() - .5) * 2 * r, z = tileX(b.j) + (b.s - 1) * 4 + (Math.random() - .5) * 2 * r, storm = t?.kind === 'storm'; this.bit(x, storm ? this.info[o.name].h : 1.5, z, storm ? 5 : 0, storm ? 3 : 1.6, 0, 1.4, 1.8, 1.8, storm ? [.35, .25, .15] : [.6, .56, .5], .4); }
  }
  // ---- smoke, dust, fire ----
  particles() {
    const n = 1100, g = new THREE.BufferGeometry(); this.pp = new Float32Array(n * 3); this.pc = new Float32Array(n * 4); this.ps = new Float32Array(n); this.bits = []; this.maxBits = n; g.setAttribute('position', new THREE.BufferAttribute(this.pp, 3)); g.setAttribute('c', new THREE.BufferAttribute(this.pc, 4)); g.setAttribute('s', new THREE.BufferAttribute(this.ps, 1));
    this.px = { value: 900 }; this.lum = { value: 1 }; this.dots = new THREE.Points(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { px: this.px, lum: this.lum }, vertexShader: 'attribute vec4 c; attribute float s; uniform float px; varying vec4 v; void main(){ v = c; vec4 p = viewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * p; gl_PointSize = px * s / -p.z; }', fragmentShader: 'uniform float lum; varying vec4 v; void main(){ vec2 q = gl_PointCoord - .5; float d = length(q); float a = v.a * smoothstep(.5, .08, d); bool hot = v.r > 1.; gl_FragColor = vec4(v.rgb * (hot ? 1. : lum * (.75 - q.y * .6)), a); \n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n }' })); this.dots.frustumCulled = false; this.scene.add(this.dots);
  }
  bit(x, y, z, vx, vy, vz, size, grow, life, col, a) { if (this.bits.length < this.maxBits) this.bits.push({ x, y, z, vx, vy, vz, size, grow, life, max: life, col, a }); }
  puff(m, r, n, g = .7) { const c = new THREE.Vector3().setFromMatrixPosition(m); for (let k = 0; k < n; k++) { const a = Math.random() * 6.28, q = Math.random() * r; this.bit(c.x + Math.cos(a) * q, .5 + Math.random() * 3, c.z + Math.sin(a) * q, Math.cos(a) * 3, .8 + Math.random() * 2, Math.sin(a) * 3, 2.5, 4, 1.4 + Math.random() * 1.4, [g, g * .96, g * .9], .3); } }
  air(dt, wind, cold) {
    for (const o of this.shown.values()) { if (!o.item) continue; const sm = SMOKE[o.name];
      if (sm && !o.b.fire && (o.b.role !== 'home' || o.b.people >= 1)) for (const [x, y, z, s] of sm) if (Math.random() < dt * (s > 2 ? 1.6 : 1.1) * (o.b.role === 'home' ? .3 + cold : 1)) { P.set(x, y, z).applyMatrix4(o.m); const g = o.b.role === 'home' || s > 2 ? .85 : .42; this.bit(P.x, P.y, P.z, wind * 1.2, 1.6 + s * .3, .3, .8 + s, 1.1 + s * .5, 3.2 + s * .6, [g, g, g], s > 2 ? .3 : .22); }
      if (o.b.fire) { const h = this.info[o.name].h, k = Math.min(1, .3 + o.b.fire * 3); for (let n = 0; n < 3; n++) if (Math.random() < dt * 34 * k) { const r = o.b.s * 2.8; P.set((Math.random() - .5) * 2 * r, h * (.15 + Math.random() * .7), (Math.random() - .5) * 2 * r).applyMatrix4(o.m); if (n < 2) this.bit(P.x, P.y, P.z, wind, 4 + Math.random() * 3, 0, 2.6, -1.8, .5 + Math.random() * .4, [6, 1.6 + Math.random() * 1.2, .15], .75); else this.bit(P.x, P.y + 2, P.z, wind * 1.6, 5, 0, 2, 3, 2.6, [.06, .06, .06], .5); } } }
    let n = 0; const keep = []; for (const b of this.bits) { b.life -= dt; if (b.life <= 0) continue; b.x += b.vx * dt; b.y += b.vy * dt; b.z += b.vz * dt; b.vx += (wind * 1.5 - b.vx) * dt * .6; b.vz *= 1 - dt * .8; b.size = Math.max(.1, b.size + b.grow * dt); this.pp.set([b.x, b.y, b.z], n * 3); const t = b.life / b.max; this.pc.set([...b.col, b.a * Math.min(1, t * 1.8) * Math.min(1, (1 - t) * 8)], n * 4); this.ps[n] = b.size; n++; keep.push(b); } this.bits = keep; const g = this.dots.geometry; g.setDrawRange(0, n); for (const k of ['position', 'c', 's']) g.attributes[k].needsUpdate = true; this.dots.visible = n > 0;
  }

  update(dt, real, { wind, night, cold }) {
    for (const a of [...this.builds]) { a.t += real; for (let k = a.i; k < a.parts.length && a.parts[k].at <= a.t; k++) { const p = a.parts[k]; p.it = this.drawBrick(p.q, p.m); a.i = k + 1; if (k % 5 === 0) this.onClick?.(); }
      for (let k = 0; k < a.i; k++) { const p = a.parts[k], f = (a.t - p.at) / .38; if (p.done) continue; const h = f >= 1 ? 0 : 11 * (1 - f * f); p.done = f >= 1; p.it.batch.set(p.it, M.makeTranslation(0, h, 0).multiply(p.m)); }
      if (a.t >= a.end) { for (const p of a.parts) if (p.it) p.it.batch.remove(p.it); this.builds.splice(this.builds.indexOf(a), 1); this.finish(a.o); } }
    if (this.dropping?.length) this.dropping = this.dropping.filter(b => { if (!this.free.has(b.id)) return false; b.t += real * 6; const h = Math.max(0, b.fromY * (1 - b.t * b.t)); b.item.batch.set(b.item, this.brickMatrix(b, b.y + h)); if (h <= 0) this.onClick?.(1); return h > 0; });
    if (this.rising.length) { this.rising = this.rising.filter(r => { r.t += real; const f = Math.min(1, Math.max(0, r.t / 1.1)), e = 1 - Math.pow(1 - f, 3) + Math.sin(f * Math.PI) * .06; this.plates.set(r.it, at(r.x, -9 + 7.8 * (f >= 1 ? 1 : e), r.z)); if (r.t > 0 && Math.random() < real * 5) this.bit(r.x + (Math.random() - .5) * 8, -.8, r.z + (Math.random() - .5) * 8, 0, 4 + Math.random() * 3, 0, 1.2, 1.5, .8, [.85, .93, .97], .5); return f < 1; }); if (!this.rising.length) { this.syncStuds(); this.onClick?.(1); } }
    for (const s of this.spinners) { const o = s.o.b.linked ? 1 : .05; s.w = (s.w ?? 0) + (wind * (/wheel/.test(this.info[s.o.name].spin[3]) ? .12 : 1.1) * o - (s.w ?? 0)) * Math.min(1, real * .5); s.a += s.w * real; s.it.batch.set(s.it, M.makeRotationZ(-s.a).premultiply(s.m)); }
    if (dt > 0) this.animals.update(Math.min(dt, .1), { night, wind, storm: wind > 1.6 });
    if (dt > 0) this.traffic(Math.min(dt, .1), night); this.life.update(Math.min(dt, .1), real, night); this.trips.update(Math.min(dt, .1), real, wind); this.trouble(real); this.air(real, wind, cold);
  }
}
const E = new THREE.Euler(0, 0, 0, 'YXZ');
