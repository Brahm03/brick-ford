// Shared world. Three ways to see another city:
//  1. live, through the room, for everyone who has the game open;
//  2. saved in the database, for people who may write there;
//  3. a text code that works for anyone.
import { N, ERAS, ROLES, WEATHER, PARTS, PAINTS, TILE } from './data.js';
import { Sim, key } from './sim.js';
import { NAT } from './nations.js';

const RK = Object.keys(ROLES), WK = Object.keys(WEATHER), clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const pipe = async (bytes, s) => new Uint8Array(await new Response(new Blob([bytes]).stream().pipeThrough(s)).arrayBuffer());

/** City to text. Only what a visitor sees: no coins, no requests. */
export async function encode(sim, bricks, { loose = true, trees = true } = {}) {
  const o = [], b = v => o.push(v & 255), w = v => { b(v); b(v >> 8); }; b(1); b((sim.era === 'old' ? 0 : 1) | Math.max(0, NAT.indexOf(sim.nat)) << 1); b(WK.indexOf(sim.weather)); b(Math.floor(sim.t % 1 * 256)); b(Math.round(sim.happy)); w(Math.min(65535, Math.floor(sim.t))); w(Math.min(65535, sim.pop));
  const nm = new TextEncoder().encode(sim.name).slice(0, 72); b(nm.length); nm.forEach(b); b(sim.plots.length); sim.plots.forEach(b);
  const roads = []; sim.grid.forEach((g, k) => { if (g === 'road') roads.push(k); }); w(roads.length); roads.forEach(k => w(k | (sim.oldRoads.has(k) ? 2048 : 0)));
  const bs = [...sim.buildings.values()]; w(bs.length); for (const q of bs) { w(key(q.i, q.j) | (q.look === 'b' ? 2048 : 0) | (q.old ? 4096 : 0) | (q.keep ? 8192 : 0)); const r = RK.indexOf(q.role); b(Math.min(15, r) | q.rot << 4 | (r >= 15 ? r - 15 : q.level - 1) << 6); /* 15: the role is in the level bits */ }
  const ts = trees ? [...sim.trees] : []; w(ts.length); for (const [k, t] of ts) w(k | t << 11); const ls = loose ? bricks.slice(0, 1500) : []; w(ls.length); for (const q of ls) { w(q.x | (q.rot & 3) << 9 | (q.part & 15) << 11); w(q.z | PAINTS.indexOf(q.paint) << 9); w(Math.round(q.y * 50)); }
  const z = await pipe(new Uint8Array(o), new CompressionStream('deflate-raw')); let s = ''; for (const c of z) s += String.fromCharCode(c); return 'BF1.' + btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}
/** Text to city. The text comes from other people, so every value is checked. */
export async function decode(text) {
  text = String(text).trim(); if (!/^BF1\.[\w-]{8,60000}$/.test(text)) throw new Error('This is not a city code'); const raw = atob(text.slice(4).replace(/-/g, '+').replace(/_/g, '/')), z = Uint8Array.from(raw, c => c.charCodeAt(0));
  const rd = new Blob([z]).stream().pipeThrough(new DecompressionStream('deflate-raw')).getReader(), parts = []; let size = 0; for (;;) { const { done, value } = await rd.read(); if (done) break; size += value.length; if (size > 90000) throw new Error('City is too large'); parts.push(value); }
  const d = new Uint8Array(await new Blob(parts).arrayBuffer()); let p = 0; const b = () => { if (p >= d.length) throw new Error('City code is cut off'); return d[p++]; }, w = () => b() | b() << 8;
  if (b() !== 1) throw new Error('Unknown city version'); const land = b(), era = land & 1 ? 'new' : 'old', nat = NAT[land >> 1] || '', weather = WK[b()] || 'sun', hour = b() / 256, happy = clamp(b(), 0, 100), day = w(), pop = w(), name = new TextDecoder().decode(d.slice(p + 1, p + 1 + d[p])).replace(/[\u0000-\u001f\u007f-\u009f\u200b-\u200f\u2028-\u202e\u2066-\u2069]/g, '').slice(0, 24) || 'Unnamed'; p += 1 + d[p];
  const s = new Sim(era, name); s.nat = nat; s.setPlots(Array.from({ length: b() }, b)); s.t = day + hour; s.weather = weather; s.auto = false; s.pop = s.peak = pop; s.happy = happy;
  const ok = k => k < N * N && s.land[k] > 0 && s.grid[k] === null; for (let n = w(); n > 0; n--) { const a = w(), k = a & 2047; if (ok(k)) { s.grid[k] = 'road'; if (a & 2048 && era === 'new') s.oldRoads.add(k); } }
  for (let n = w(); n > 0; n--) { const a = w(), c = b(), role = RK[(c & 15) === 15 ? 15 + (c >> 6) : c & 15], old = era === 'new' && !!(a & 4096), k = a & 2047, i = k % N, j = (k / N) | 0; if (!role) continue; const size2 = s.sizeOf(role, old ? 'old' : era); if (i + size2 > N || j + size2 > N || !s.tiles(i, j, size2).every(([x, y]) => ok(key(x, y)))) continue; const q = { id: s.next++, role, i, j, s: size2, rot: c >> 4 & 3, level: role === 'home' ? Math.min(3, (c >> 6) + 1) : 1, look: a & 2048 ? 'b' : 'a', people: 0, happy, ripe: 0, fire: 0, name: 'Someone', ...(old ? { old, keep: !!(a & 8192) } : {}) }; if (role === 'home') q.people = ERAS[s.eraOf(q)].capacity[q.level - 1] * .8; s.buildings.set(q.id, q); for (const [x, y] of s.tiles(i, j, size2)) s.grid[key(x, y)] = q.id; }
  for (let n = w(); n > 0; n--) { const a = w(), k = a & 2047; if (ok(k)) s.trees.set(k, Math.min(2, a >> 11 & 3)); }
  const bricks = [], W = N * TILE; for (let n = Math.min(1500, w()); n > 0; n--) { const a = w(), c = w(), y = w() / 50, part = a >> 11 & 15, rot = a >> 9 & 3, x = a & 511, z2 = c & 511, paint = PAINTS[c >> 9 & 31], q = PARTS[part]; if (!q || !paint || y > 200) continue; const bw = rot % 2 ? q[3] : q[1], bd = rot % 2 ? q[1] : q[3]; if (x + bw > W || z2 + bd > W) continue; bricks.push({ shape: q[0], w: bw, h: q[2], d: bd, x, z: z2, y: +y.toFixed(3), rot, part, paint }); }
  s.recount(); return { sim: s, bricks };
}

const seen = { get() { try { return JSON.parse(localStorage.getItem('brick-city-gifts')) || {}; } catch { return {}; } }, set(v) { try { localStorage.setItem('brick-city-gifts', JSON.stringify(v)); } catch {} } };
export class Net {
  constructor(on) { this.on = on; this.saved = new Map(); this.peers = []; this.names = {}; this.state = 'off'; this.last = ''; this.sent = 0; this.canSave = null; this.at = null; this.gifts = {}; }
  get joined() { return this.state === 'on'; }
  get me() { return this.uid || (this.tab ? 'tab-' + this.tab : 'me'); }
  /** Connects. Resolves true when at least one shared channel works. */
  async join() {
    if (this.state !== 'off') return this.joined; this.state = 'wait'; const use = n => Promise.race([Promise.resolve(window.claude?.use?.(n)).catch(() => null), new Promise(r => setTimeout(r, 15000, null))]);
    const [db, room, user] = await Promise.all(['db', 'room', 'user'].map(use)); this.db = db || null; this.room = room || null; this.user = user || null; this.uid = user ? await user.id().catch(() => null) : null; if (this.db && !this.uid) this.db = null;
    if (!this.db && !this.room) { this.state = 'off'; return false; } this.state = 'on';
    if (this.db) { const fail = () => { this.db = null; this.on.list(); }; this.db.collection('cities').limit(200).onSnapshot(s => { this.saved = new Map(s.docs.map(d => [d.id, d.data()])); this.resolve(); this.on.list(); }, fail); this.db.collection('gifts').limit(200).onSnapshot(s => { if (!s.metadata.fromCache) this.receive(s.docs); }, () => {}); }
    if (this.room) this.room.onPeers(c => { this.peers = c.peers.filter(p => p.kind === 'viewer'); this.tab = this.peers.find(p => p.sameTab)?.peer || this.tab; this.resolve(); this.on.peers(); if (c.joined.length || c.left.length || c.updated.some(p => p.presence.p !== undefined)) this.on.list(); if (this.at) this.live(); }, () => { this.room = null; this.peers = []; this.on.list(); });
    return true;
  }
  idOf(p) { return p.by || 'tab-' + p.peer; }
  async resolve() { const ids = [...new Set([...this.saved.keys(), ...this.peers.map(p => p.by).filter(Boolean)])].filter(i => !(i in this.names)); if (!ids.length || !this.user) return; for (const i of ids) this.names[i] = ''; try { const r = await this.user.profiles(ids.slice(0, 100)); for (const i of ids) this.names[i] = r?.[i]?.name || ''; this.on.list(); } catch {} }
  nameOf(id) { return this.names[id] || 'Someone'; }
  /** Everyone's cities: saved ones and those open right now. */
  cities() {
    const m = new Map(), str = v => String(v ?? '').slice(0, 24), num = v => Number.isFinite(+v) ? Math.max(0, Math.round(+v)) : 0, put = (id, q) => m.set(id, { id, name: str(q.n) || 'Unnamed', era: q.e === 'new' ? 'new' : 'old', pop: num(q.p), day: num(q.d), happy: clamp(num(q.h), 0, 100), online: false, me: id === this.uid });
    for (const [id, q] of this.saved) if (q) put(id, q); for (const p of this.peers) { if (p.sameTab || !p.presence.n) continue; const id = this.idOf(p); if (id === this.uid) continue; put(id, p.presence); m.get(id).online = true; m.get(id).live = true; } if (this.uid) m.delete(this.uid);
    return [...m.values()].sort((a, b) => b.online - a.online || b.pop - a.pop);
  }
  /** Shares my city with the others when it changed. */
  async publish(sim, bricks, force) {
    if (!this.joined || this.busy) return; this.busy = true;
    try {
      const sum = { n: sim.name, e: sim.era, p: sim.pop, d: Math.floor(sim.t) + 1, h: Math.round(sim.happy) }, sig = JSON.stringify([sum.p, sum.d, sim.weather, sim.trees.size, bricks.length, sim.plots.length, sim.grid.filter(g => g === 'road').length]) + [...sim.buildings.values()].map(b => b.id + '.' + b.level).join();
      if (sig === this.last && !this.unsaved && !force) return; if (force) this.sent = 0; if (sig !== this.last || force || !this.text) this.text = await encode(sim, bricks); this.last = sig; this.unsaved = !(await this.send(this.text, sum, sim, bricks));
    } finally { this.busy = false; }
  }
  /** Sends live state at once and saves it now and then. True when nothing is left to save. */
  async send(code, sum, sim, bricks) {
    if (this.room && code !== this.told) { this.told = code; let c = code; if (c.length > 3300) c = await encode(sim, bricks, { loose: false }); if (c.length > 3300) c = await encode(sim, bricks, { loose: false, trees: false }); this.room.presence({ ...sum, c: c.length > 3500 ? null : c, u: this.uid }).catch(() => {}); }
    if (!this.db || this.canSave === false) return true; if (Date.now() - this.sent < 15000) return false; this.sent = Date.now();
    try { await this.db.doc('maps/' + this.uid).set({ c: code, at: Date.now() }); await this.db.doc('cities/' + this.uid).set({ ...sum, at: Date.now() }); this.canSave = true; return true; } catch (e) { if (e?.code !== 'invalid_argument') return false; this.canSave = false; this.on.list(); return true; }
  }
  /** Follows one city; fn(code) runs at first and on every change. */
  watch(id, fn) { this.unwatch(); this.at = { id, fn, code: '' }; if (this.db && !id.startsWith('tab-')) this.at.off = this.db.doc('maps/' + id).onSnapshot(s => { const c = s.exists && s.data()?.c; if (c && !this.peerOf(id)?.presence.c) this.give(c); }, () => {}); this.live(); }
  unwatch() { this.at?.off?.(); this.at = null; }
  peerOf(id) { return this.peers.find(p => !p.sameTab && this.idOf(p) === id && p.presence.n); }
  live() { const c = this.at && this.peerOf(this.at.id)?.presence.c; if (typeof c === 'string') this.give(c); }
  give(c) { if (this.at && c !== this.at.code) { this.at.code = c; this.at.fn(c); } }
  /** Where I am looking: v is the city, xz the spot under my pointer. */
  spot(v, x, z) { if (this.room && this.joined) this.room.presence({ v, x: x === null ? null : Math.round(x * 10) / 10, z: z === null ? null : Math.round(z * 10) / 10 }).catch(() => {}); }
  here(id) { return this.peers.filter(p => !p.sameTab && p.presence.v === id); }
  // gifts: my document counts what I gave to whom; the receiver compares it with what they already took
  today() { return Math.floor(Date.now() / 864e5); }
  gave(id) { return this.gifts[id]?.day === this.today(); }
  async gift(id) { if (!this.db || this.canSave === false || id.startsWith('tab-') || this.gave(id)) return false; const r = this.db.doc('gifts/' + this.uid); try { const s = await r.get(), to = { ...(s.exists ? s.data().to : {}) }; if (to[id]?.day === this.today()) { this.gifts = to; return false; } to[id] = { n: (Number(to[id]?.n) || 0) + 1, day: this.today() }; await r.set({ to }); this.gifts = to; return true; } catch { return false; } }
  receive(docs) { const took = seen.get(); let n = 0, who = ''; for (const d of docs) { if (d.id === this.uid) { this.gifts = d.data().to || {}; continue; } const g = Math.min(9999, Number(d.data().to?.[this.uid]?.n) || 0), old = took[d.id] || 0; if (g > old) { n += Math.min(3, g - old); who = d.id; took[d.id] = g; } } if (n) { seen.set(took); this.on.gift(Math.min(6, n), who); } }
}
