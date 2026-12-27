// Shared world for the public website, on Supabase. A world is a secret code in the invite link.
// Players have no accounts: each browser keeps a random key that proves the city is theirs.
import { createClient } from '../vendor/supabase.js';
import { Net, encode } from './net.js';
import { code, plain, lock, unlock, lockId } from './keep.js';

const get = k => { try { return localStorage.getItem(k); } catch { return null; } }, put = (k, v) => { try { localStorage.setItem(k, v); } catch {} };
const okWorld = w => /^[a-z0-9]{8,24}$/.test(w || '');

export class Online extends Net {
  constructor(on, cfg) {
    super(on); this.cfg = cfg; this.online = true; this.nicks = new Map(); this.here_ = new Map(); this.seen = {}; this.tab = code(12);
    const w = new URLSearchParams(location.search).get('w'); this.invited = okWorld(w) && w !== get('brickford-world'); this.world = okWorld(w) ? w : okWorld(get('brickford-world')) ? get('brickford-world') : code(8); this.nick = get('brickford-nick') || '';
    let me = null; try { me = JSON.parse(get('brickford-player')); } catch {} if (!me?.id || !me?.secret) { me = { id: crypto.randomUUID(), secret: code(40) }; put('brickford-player', JSON.stringify(me)); } this.uid = me.id; this.secret = me.secret; this.recovery = get('brickford-recovery') || ''; this.keptAt = 0; this.market = []; this.team = []; this.effortSent = -1; this.findable = null; this.followers = 0; this.following = new Map();
  }
  get link() { return `${location.origin}${location.pathname}?w=${this.world}`; }
  get me() { return this.uid; }
  setNick(n) { this.nick = String(n).trim().slice(0, 24); put('brickford-nick', this.nick); }
  connect() { return this.sb ??= createClient(this.cfg.url, this.cfg.key, { auth: { persistSession: false, autoRefreshToken: false } }); }
  async rpc(fn, args) { this.connect(); const { data, error } = await this.sb.rpc(fn, args); if (error) throw Object.assign(new Error(error.message), { code: error.code }); return data; }
  async join() {
    if (this.state !== 'off') return this.joined; if (!this.nick) return false; this.state = 'wait';
    try {
      this.connect(); await this.refresh(true); put('brickford-world', this.world); history.replaceState(null, '', `?w=${this.world}`); this.invited = false;
      const ch = this.ch = this.sb.channel('world:' + this.world, { config: { presence: { key: this.tab }, broadcast: { self: false } } });
      ch.on('presence', { event: 'sync' }, () => this.sync()).on('broadcast', { event: 'spot' }, ({ payload: p }) => this.merge(p?.t, { v: p?.v, x: p?.x, z: p?.z })).on('broadcast', { event: 'city' }, ({ payload: p }) => this.merge(p?.t, { c: p?.c })).on('broadcast', { event: 'gift' }, ({ payload: p }) => { if (p?.to === this.uid) this.collect(); }).on('broadcast', { event: 'market' }, ({ payload: p }) => { if (p?.to === this.uid) this.sales(); this.shop(); });
      await new Promise(r => { const t = setTimeout(r, 8000); ch.subscribe(s => { if (s === 'SUBSCRIBED') { clearTimeout(t); this.linked = true; if (this.sum) this.announce(); r(); } else if (s !== 'CLOSED') this.linked = false; }); });
      this.state = 'on'; this.canSave = true; this.collect(); this.sales(); this.shop(); this.effort(); this.reach(); return true;
    } catch (e) { console.warn('Shared world:', e.message); this.state = 'off'; this.ch && this.sb.removeChannel(this.ch); this.ch = null; return false; }
  }
  async refresh(strict) { try { const l = await this.rpc('list_cities', { p_world: this.world }); this.saved = new Map(l.map(c => [c.id, { n: c.name, e: c.era, p: c.pop, d: c.day, h: c.happy }])); for (const c of l) this.nicks.set(c.id, c.nick); this.on.list(); } catch (e) { if (strict) throw e; } }
  announce() { this.ch?.track({ id: this.uid, nick: this.nick, ...this.sum }).catch(() => {}); }
  sync() {
    const st = this.ch.presenceState(), now = new Map(); let fresh = false;
    for (const [t, l] of Object.entries(st)) { const m = l[l.length - 1]; if (!m || typeof m.id !== 'string') continue; if (typeof m.nick === 'string') this.nicks.set(m.id, m.nick.slice(0, 24)); const same = t === this.tab, old = this.here_.get(t); if (!old && !same) fresh = true; now.set(t, { peer: t, by: m.id, isMe: m.id === this.uid, sameTab: same, kind: 'viewer', guest: false, presence: { ...(old?.presence || {}), n: m.n, e: m.e, p: m.p, d: m.d, h: m.h } }); }
    const left = [...this.here_.keys()].some(t => !now.has(t)); if (left) this.refresh(); this.here_ = now; this.peers = [...now.values()]; this.on.peers(); this.on.list(); if (fresh) { this.refresh(); this.spotted = ''; this.spot(...(this.lastSpot || [this.uid, null, null])); }
  }
  merge(t, patch) { const p = this.here_.get(t); if (!p || p.sameTab) return; const q = { ...p, presence: { ...p.presence, ...patch } }; this.here_.set(t, q); this.peers = [...this.here_.values()]; if ('v' in patch) { const was = p.presence.v; if (was !== patch.v) this.on.peers(); if (patch.v === this.uid && was !== patch.v) this.tellCity(); } if ('c' in patch && this.at) this.live(); }
  nameOf(id) { return this.nicks.get(id) || 'Someone'; }
  resolve() {}
  tellCity() { if (this.city && this.linked && this.here(this.uid).length) this.ch.send({ type: 'broadcast', event: 'city', payload: { t: this.tab, c: this.city } }); }
  async send(c, sum) {
    const changed = c !== this.city; this.city = c; const s = JSON.stringify(sum); if (s !== JSON.stringify(this.sum)) { this.sum = sum; if (this.linked) this.announce(); } if (changed) this.tellCity();
    if (Date.now() - this.sent < 12000) return false; this.sent = Date.now();
    try { return await this.rpc('save_city', { p_id: this.uid, p_secret: this.secret, p_world: this.world, p_nick: this.nick, p_name: sum.n, p_era: sum.e, p_pop: sum.p, p_happy: sum.h, p_day: sum.d, p_code: c }); } catch (e) { console.warn('City not saved online:', e.message); this.problem = /full/.test(e.message) ? 'This world is full (60 cities). Start your own world instead.' : ''; if (this.problem) this.on.list(); return false; }
  }
  watch(id, fn) { this.unwatch(); this.at = { id, fn, code: '' }; const at = this.at; this.rpc('get_city', { p_world: this.world, p_id: id }).then(c => { if (this.at !== at) return; if (c) { if (!at.code) this.give(c); } else this.far(at); }).catch(() => {}); this.live(); }
  /** A city of another world has no live channel, so it is asked for again now and then. */
  async far(at) { while (this.at === at) { if (!document.hidden || !at.code) try { const c = await this.rpc('open_city', { p_id: at.id }); if (this.at !== at) return; if (c) this.give(c); } catch {} await new Promise(r => setTimeout(r, 20000)); } }
  spot(v, x, z) { // only sent while somebody can see it, and at most three times a second
    this.lastSpot = [v, x, z]; if (!this.linked || this.wait) return; const others = this.peers.some(p => !p.sameTab && (p.presence.v === v || p.by === v)); if (!others && v === this.spotted) return; const go = () => { this.wait = null; const [a, b, c] = this.lastSpot, r = n => n == null ? null : Math.round(n * 10) / 10, s = [a, r(b), r(c)].join(); if (s === this.told) return; this.told = s; this.spotted = a; this.ch.send({ type: 'broadcast', event: 'spot', payload: { t: this.tab, v: a, x: r(b), z: r(c) } }); }; this.wait = setTimeout(go, v === this.spotted ? 330 : 0);
  }
  gave(id) { return this.seen[id] === this.today(); }
  async gift(id) { if (this.gave(id)) return false; try { const ok = await this.rpc('send_gift', { p_id: this.uid, p_secret: this.secret, p_to: id }); this.seen[id] = this.today(); if (ok) this.ch?.send({ type: 'broadcast', event: 'gift', payload: { to: id } }); return ok; } catch { return false; } }
  async collect() { try { const l = await this.rpc('take_gifts', { p_id: this.uid, p_secret: this.secret }); if (l?.length) this.on.gift(Math.min(6, l.length), null, l.map(q => q.nick).join(', ')); } catch {} }
  // ---- moving to a friend's world ----
  static world(t) { const m = String(t).match(/[?&]w=([a-z0-9]+)/i), w = plain(m ? m[1] : t); return okWorld(w) ? w : ''; }
  async exists(w) { return (await this.rpc('list_cities', { p_world: w })).length > 0; }
  async move(w) { if (this.ch) await this.sb.removeChannel(this.ch); this.ch = null; this.linked = false; this.state = 'off'; this.peers = []; this.here_.clear(); this.saved.clear(); this.market = []; this.team = []; this.effortSent = -1; this.problem = ''; this.world = w; this.sent = 0; this.last = ''; return this.join(); }

  // ---- finding and following cities of any world ----
  cards(l) { const t = v => String(v ?? '').replace(/[\u0000-\u001f\u007f-\u009f\u200b-\u200f\u2028-\u202e\u2066-\u2069]/g, '').slice(0, 24); return l.filter(c => c.id !== this.uid).map(c => { const nick = t(c.nick) || 'Someone'; this.nicks.set(c.id, nick); return { id: c.id, nick, name: t(c.name) || 'Unnamed', era: c.era, pop: c.pop, day: c.day, playing: c.playing, open: c.open !== false }; }); }
  async find(text) { return this.cards(await this.rpc('search_cities', { p_text: String(text).slice(0, 40) })); }
  /** Who follows me, whom I follow, and whether strangers may find my city. */
  async reach() { try { const a = { p_id: this.uid, p_secret: this.secret }, [m, l] = await Promise.all([this.rpc('my_reach', a), this.rpc('followed_cities', a)]); if (m[0]) { this.findable = m[0].findable; this.followers = m[0].followers; } this.following = new Map(this.cards(l).map(c => [c.id, c])); this.on.reach(); return true; } catch { return false; } }
  async setFindable(on) { try { const ok = await this.rpc('set_findable', { p_id: this.uid, p_secret: this.secret, p_on: on }); if (ok) this.findable = on; return ok; } catch { return false; } }
  async follow(id, on) { try { const ok = await this.rpc('follow_city', { p_id: this.uid, p_secret: this.secret, p_target: id, p_on: on }); if (ok) await this.reach(); return ok; } catch { return false; } }

  // ---- guestbook: a stamp, never free text ----
  async sign(id, stamp) { try { const ok = await this.rpc('sign_guestbook', { p_id: this.uid, p_secret: this.secret, p_city: id, p_stamp: stamp }); if (ok) this.tell(id); return ok; } catch { return false; } }
  async book(id = this.uid) { try { const l = await this.rpc('read_guestbook', { p_id: this.uid, p_secret: this.secret, p_city: id }); return l.map(g => ({ ...this.cards([{ id: g.visitor, nick: g.nick, name: g.name }])[0], open: g.open, stamp: g.stamp, days: g.days })).filter(g => g.id); } catch { return null; } }

  // ---- trade ----
  async shop() { try { this.market = await this.rpc('list_offers', { p_world: this.world }); this.on.market(); } catch {} }
  tell(to) { this.ch?.send({ type: 'broadcast', event: 'market', payload: { to } }); this.shop(); }
  async offer(good, amount, price) { try { const id = await this.rpc('post_offer', { p_id: this.uid, p_secret: this.secret, p_good: good, p_amount: amount, p_price: price }); if (id) this.tell(); return !!id; } catch { return false; } }
  async takeBack(id) { try { const ok = await this.rpc('cancel_offer', { p_id: this.uid, p_secret: this.secret, p_offer: id }); this.tell(); return ok; } catch { return false; } }
  /** The bought lot, null when someone was faster. */
  async buy(o) { try { const l = await this.rpc('buy_offer', { p_id: this.uid, p_secret: this.secret, p_offer: o.id }); this.tell(o.seller); return l?.[0] || null; } catch { return null; } }
  async sales() { try { const l = await this.rpc('take_sales', { p_id: this.uid, p_secret: this.secret }); if (l?.length) this.on.sales(l); } catch {} }

  // ---- weekly challenge ----
  async effort() { try { this.team = await this.rpc('world_effort', { p_world: this.world }); this.on.market(); } catch {} }
  async addEffort(n) { if (!this.joined || n === this.effortSent) return; try { if (await this.rpc('add_effort', { p_id: this.uid, p_secret: this.secret, p_amount: Math.min(1e5, n) })) this.effortSent = n; } catch {} }

  // ---- recovery code ----
  async backup(save, fresh) { const c = this.recovery || (fresh ? code(20) : ''); if (!c || this.keeping) return false; this.keeping = true; try { const data = await lock(c, { save, me: { id: this.uid, secret: this.secret }, world: this.world, nick: this.nick }); if (data.length > 150000) { this.keepProblem = 'This city has too many loose bricks for a recovery code. Copy the full save instead.'; return false; } if (await this.rpc('put_backup', { p_key: await lockId(c), p_data: data })) { this.recovery = c; put('brickford-recovery', c); this.keptAt = Date.now(); this.keepProblem = ''; return true; } return false; } catch { return false; } finally { this.keeping = false; } }
  /** Opens a backup and makes this browser the same player. Returns the save. */
  async recover(t) { const c = plain(t); if (c.length !== 20) throw new Error('A recovery code has 20 letters and digits'); const d = await this.rpc('get_backup', { p_key: await lockId(c) }).catch(() => { throw new Error('The backup cannot be reached. Try again in a moment.'); }); if (!d) throw new Error('No city found for this code. Check it for typing mistakes.'); return { ...await unlock(c, d), recovery: c }; }
  become(b) { if (typeof b.me?.id === 'string' && typeof b.me?.secret === 'string') put('brickford-player', JSON.stringify({ id: b.me.id, secret: b.me.secret })); if (okWorld(b.world)) put('brickford-world', b.world); put('brickford-nick', String(b.nick || '').slice(0, 24)); put('brickford-recovery', b.recovery); put('brickford-noted', '1'); }
  async quit() { try { await this.rpc('remove_city', { p_id: this.uid, p_secret: this.secret }); } catch { return false; } if (this.ch) await this.sb.removeChannel(this.ch); this.ch = null; this.linked = false; this.peers = []; this.here_.clear(); this.saved.clear(); this.state = 'off'; this.last = ''; this.sent = 0; this.findable = null; this.followers = 0; this.following = new Map(); return true; }
}
export { encode };
