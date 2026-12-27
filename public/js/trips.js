// Trams, coaches and trains. They follow the stops and the station of the city; the rules are in sim.js.
import * as THREE from 'three';
import { TILE, N, HALF } from './data.js';

const X = i => (i + .5) * TILE - HALF, D4 = [[0, 1], [1, 0], [0, -1], [-1, 0]], M = new THREE.Matrix4(), P = new THREE.Vector3(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), Y = new THREE.Vector3(0, 1, 0);
const at = (x, y, z, a = 0, s = 1) => M.compose(P.set(x, y, z), Q.setFromAxisAngle(Y, a), S.setScalar(s)), FAR = 330, LEN = 6.7;

export class Trips {
  constructor(world) { this.w = world; this.rails = []; this.bridge = []; this.train = null; this.next = 0; this.onTrain = () => {}; }
  reset() { this.rails.length = this.bridge.length = 0; this.train = null; this.sig = ''; this.next = 0; }
  g(n) { return this.w.geo[n] ? n : null; }
  drop(l) { for (const it of l) it.batch.remove(it); l.length = 0; }
  /** Rails between tram stops and the viaduct behind the station. Only rebuilt when something moved. */
  lay() {
    const w = this.w, s = w.sim, stops = [...s.buildings.values()].filter(b => b.role === 'stop' && s.works(b)), rail = [...s.buildings.values()].find(b => b.role === 'rail'), trams = stops.filter(b => s.eraOf(b) === 'new' && b.look !== 'b'), sig = [stops.map(b => b.id + (b.look || '') + (b.old ? 'o' : '')), rail && [rail.id, rail.i, rail.j, rail.rot, rail.old], w.roads.size, s.era].join('/'); if (sig === this.sig) return; this.sig = sig;
    this.drop(this.rails); this.drop(this.bridge); if (this.train) { this.drop(this.train.cars); this.train = null; } this.lines = [];
    const wheels = s.era === 'old' ? stops : trams; for (let k = 0; k + 1 < wheels.length && k < 6; k++) this.lines.push([wheels[k], wheels[k + 1]]);
    if (trams.length > 1 && this.g('new_x_rail')) { const arms = new Set(); for (const [a, b] of this.lines) { const r = w.route(a, b, true); if (!r) continue; for (let n = 0; n + 1 < r.length; n++) { const d = r[n + 1] - r[n], q = d === N ? 0 : d === 1 ? 1 : d === -N ? 2 : 3; arms.add(r[n] * 4 + q); arms.add(r[n + 1] * 4 + (q + 2) % 4); } } for (const v of arms) { const k = v >> 2; this.rails.push(w.B('new_x_rail').add(at(X(k % N), 0, X((k / N) | 0), (v & 3) * Math.PI / 2))); } }
    if (rail && w.shown.has(rail.id)) { const e = s.eraOf(rail), n = this.g(e + '_x_viaduct'); if (!n) { this.sig = ''; return; } const [dx, dz] = D4[(rail.rot + 2) % 4], x = X(rail.i) + 4, z = X(rail.j) + 4, a = rail.rot * Math.PI / 2; for (let u = 12; u < (w.lite ? 230 : FAR + 20); u += 8) this.bridge.push(w.B(n).add(at(x + dx * u, 0, z + dz * u, a))); this.train = { rail, x, z, dx, dz, a, e, u: FAR, v: -1, wait: 3 + Math.random() * 6, cars: [] }; for (const c of ['loco', 'wagon', 'wagon', 'wagon']) this.train.cars.push(w.B(`${e}_x_${c}`).add(at(0, -60, 0))); }
  }
  update(dt, real, wind) {
    const w = this.w, s = w.sim; if (!s || !this.g('old_x_coach') && !this.g('new_x_tram')) return; if ((this.next -= real) <= 0) { this.next = 1.2; this.lay();
      const cab = s.era === 'old' ? 'old_x_coach' : 'new_x_tram', have = w.agents.filter(a => a.trip).length; if (dt > 0 && this.lines.length && this.g(cab) && have < Math.min(5, this.lines.length + 1)) { const l = this.lines[Math.floor(Math.random() * this.lines.length)], r = Math.random() < .5; if (l.every(b => s.buildings.has(b.id))) w.spawnAgent(true, [l[r ? 1 : 0]], [l[r ? 0 : 1]], { name: cab, max: s.era === 'old' ? 4.5 : 8 }); } }
    const t = this.train; if (!t || dt <= 0) return; if (!s.works(t.rail) && t.u >= FAR) return;
    if (t.wait > 0) { t.wait -= dt; if (t.wait <= 0 && t.v > 0 === false && t.u >= FAR) this.onTrain(t.e, t); if (t.wait <= 0 && t.u < 9) { t.v = 1; this.onTrain(t.e, t); } }
    else { const near = Math.max(.06, Math.min(1, (t.u - 1.6) / 70)), v = 34 * Math.sqrt(near); t.u += t.v * v * dt; if (t.v < 0 && t.u <= 2) { t.u = 2; t.wait = 9; } if (t.v > 0 && t.u >= FAR) { t.u = FAR; t.v = -1; t.wait = 12 + Math.random() * 14; } }
    t.cars.forEach((it, n) => { const u = t.u + n * LEN, hide = u > FAR - 4; it.batch.set(it, at(t.x + t.dx * u, hide ? -60 : .46, t.z + t.dz * u, t.a)); });
    if (t.e === 'old' && t.u < FAR - 20 && Math.random() < dt * (t.wait > 0 ? 2 : 9)) w.bit(t.x + t.dx * (t.u - 2.2), 4.2, t.z + t.dz * (t.u - 2.2), wind, 3, 0, 1.3, 1.6, 2.4, [.85, .85, .87], .4);
  }
}
