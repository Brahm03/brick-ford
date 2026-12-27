// Keeping a city: the whole game as text, and an encrypted copy that a recovery code opens.
import { N, ROLES, WEATHER, PARTS, PAINTS, PLOTS, RANKS, GOODS } from './data.js';
import { Sim } from './sim.js';
import { NAT } from './nations.js';

const pipe = async (bytes, s) => new Uint8Array(await new Response(new Blob([bytes]).stream().pipeThrough(s)).arrayBuffer());
const b64 = u => { let s = ''; for (let i = 0; i < u.length; i += 8192) s += String.fromCharCode(...u.subarray(i, i + 8192)); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); };
const un64 = t => Uint8Array.from(atob(t.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
const small = o => pipe(new TextEncoder().encode(JSON.stringify(o)), new CompressionStream('deflate-raw'));
async function large(z) { const rd = new Blob([z]).stream().pipeThrough(new DecompressionStream('deflate-raw')).getReader(), p = []; let n = 0; for (;;) { const { done, value } = await rd.read(); if (done) break; if ((n += value.length) > 6e6) throw new Error('This save is too large'); p.push(value); } return JSON.parse(await new Blob(p).text()); }

export const ABC = 'abcdefghijkmnpqrstuvwxyz23456789';
export const code = n => Array.from(crypto.getRandomValues(new Uint8Array(n)), b => ABC[b & 31]).join('');
export const nice = c => c.toUpperCase().match(/.{1,4}/g).join('-');
export const plain = t => String(t).toLowerCase().replace(/[^a-z0-9]/g, '').replace(/[1l]/g, 'i');   // codes never contain 1, L, 0 or O

/** Save to text and back. The text can come from anywhere, so every value is checked. */
export const toText = async save => 'BS1.' + b64(await small(save));
export async function fromText(t) { t = String(t).trim(); if (!/^BS1\.[\w-]{20,}$/.test(t)) throw new Error('This is not a save'); let o; try { o = await large(un64(t.slice(4))); } catch { throw new Error('This save is damaged. Copy all of it and try again.'); } return clean(o); }
export function clean(o) {
  const s = o?.sim, bad = () => { throw new Error('This save is damaged. Copy all of it and try again.'); }, num = (v, a, b, d = a) => typeof v === 'number' && Number.isFinite(v) ? Math.max(a, Math.min(b, v)) : d, int = (v, m) => Number.isInteger(v) && v >= 0 && v < m, str = (v, n = 24) => typeof v === 'string' ? v.slice(0, n) : '';
  if (!s || s.n !== N || !['old', 'new'].includes(s.era) || !Array.isArray(s.b) || !Array.isArray(s.roads) || !Array.isArray(s.trees)) bad();
  const K = N * N, r = { n: N, era: s.era, nat: NAT.includes(s.nat) ? s.nat : '', name: str(s.name) || 'Brickford', t: num(s.t, 0, 1e6), money: num(s.money, -1e9, 1e9, 0), tax: num(s.tax, 0, 20, 10), weather: WEATHER[s.weather] ? s.weather : 'sun', auto: s.auto !== false, weatherLeft: num(s.weatherLeft, 0, 9, 1), food: num(s.food, 0, 1e6), water: num(s.water, 0, 1e6), pop: num(s.pop, 0, 1e6), happy: num(s.happy, 0, 100, 60), next: num(s.next, 1, 1e9, 1), requestIn: num(s.requestIn, 0, 9, .5), peak: num(s.peak, 0, 1e6), free: false, stars: num(s.stars, 0, 1e4), guide: num(s.guide, -1, 20, -1), rank: Math.floor(num(s.rank, 0, RANKS.length - 1)) };
  r.plots = (Array.isArray(s.plots) ? s.plots : []).filter(p => int(p, PLOTS * PLOTS)); r.roads = s.roads.filter(k => int(k, K)); r.trees = s.trees.filter(t => Array.isArray(t) && int(t[0], K) && int(t[1], 3)).map(t => [t[0], t[1]]);
  r.count = Object.fromEntries(['wishes', 'trees', 'people', 'trades', 'bricks'].map(k => [k, num(s.count?.[k], 0, 1e9)])); r.week = s.week && int(s.week.w, 1e6) ? { w: s.week.w, paid: !!s.week.paid, base: Object.fromEntries(Object.keys(r.count).map(k => [k, num(s.week.base?.[k], 0, 1e9)])) } : null;
  r.mods = (Array.isArray(s.mods) ? s.mods : []).slice(0, 60).map(m => ({ v: num(m?.v, -20, 20, 0), left: num(m?.left, 0, 9) })); r.deals = (Array.isArray(s.deals) ? s.deals : []).filter(d => GOODS[d?.good]).slice(0, 40).map(d => ({ good: d.good, n: num(d.n, -200, 200, 0), left: num(d.left, 0, 9), ship: !!d.ship }));
  r.trials = s.trials === true; r.trialIn = num(s.trialIn, 0, 9, 2); const rs = new Set(r.roads); r.oldRoads = r.era === 'new' && Array.isArray(s.oldRoads) ? s.oldRoads.filter(k => rs.has(k)) : [];
  r.requests = []; const used = new Set(), size = new Sim(r.era);
  r.b = s.b.filter(b => ROLES[b?.role] && int(b.id, 1e9) && int(b.i, N) && int(b.j, N)).map(b => ({ id: b.id, role: b.role, i: b.i, j: b.j, s: size.sizeOf(b.role, b.old === true && r.era === 'new' ? 'old' : r.era), rot: int(b.rot, 4) ? b.rot : 0, level: b.role === 'home' && int(b.level, 4) ? Math.max(1, b.level) : 1, look: b.look === 'b' ? 'b' : 'a', people: num(b.people, 0, 100), happy: num(b.happy, 0, 100, 60), ripe: num(b.ripe, 0, 9), fire: num(b.fire, 0, 1), name: str(b.name) || 'Someone', ...(b.old === true && r.era === 'new' ? { old: true, keep: b.keep === true } : {}), ...(b.hurt > 0 ? { hurt: num(b.hurt, 0, 1.2) } : {}) })).filter(b => { if (b.i + b.s > N || b.j + b.s > N) return false; const c = size.tiles(b.i, b.j, b.s).map(([i, j]) => j * N + i); if (c.some(k => used.has(k))) return false; c.forEach(k => used.add(k)); return true; });
  r.next = Math.max(r.next, 1 + r.b.reduce((m, b) => Math.max(m, b.id), 0));
  const W = N * 8, bricks = (Array.isArray(o.bricks) ? o.bricks : []).slice(0, 20000).filter(b => PARTS[b?.part] && PAINTS.includes(b.paint) && int(b.rot, 4) && int(b.x, W) && int(b.z, W) && Number.isFinite(b.y)).map(b => { const q = PARTS[b.part], w = b.rot % 2 ? q[3] : q[1], d = b.rot % 2 ? q[1] : q[3]; return { shape: q[0], w, h: q[2], d, x: b.x, z: b.z, y: num(b.y, 0, 400), rot: b.rot, part: b.part, paint: b.paint }; }).filter(b => b.x + b.w <= W && b.z + b.d <= W);
  const cam = Array.isArray(o.cam) && o.cam.length === 6 && o.cam.every(Number.isFinite) ? o.cam : [0, 0, 0, 60, 90, 90]; return { sim: r, bricks, cam };
}

// The server sees a hash of the recovery code and an encrypted copy, never the code or the city.
const enc = new TextEncoder(), sha = async t => new Uint8Array(await crypto.subtle.digest('SHA-256', enc.encode(t)));
export const lockId = async c => [...await sha('brickford-id:' + c)].map(b => b.toString(16).padStart(2, '0')).join('');
const aes = async (c, use) => crypto.subtle.importKey('raw', await sha('brickford-key:' + c), 'AES-GCM', false, [use]);
export async function lock(c, obj) { const iv = crypto.getRandomValues(new Uint8Array(12)), d = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, await aes(c, 'encrypt'), await small(obj))), u = new Uint8Array(12 + d.length); u.set(iv); u.set(d, 12); return b64(u); }
export async function unlock(c, t) { const u = un64(t); return large(new Uint8Array(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: u.slice(0, 12) }, await aes(c, 'decrypt'), u.slice(12)))); }
