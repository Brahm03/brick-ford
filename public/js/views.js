// Three more ways to look at a city: City check (coloured homes), Walk (street level) and Photo.
// None of them changes the simulation.
import * as THREE from 'three';
import { TILE, N, HALF, ROLES, WEATHER, val } from './data.js';
import { key } from './sim.js';
import { tileX } from './world.js';

const BAD = new THREE.Color('#d1261b'), MID = new THREE.Color('#f6c324'), GOOD = new THREE.Color('#0f6fc6'), GIVER = new THREE.Color('#ffffff'), W = N * TILE, EYE = 2, STEP = 1.3, clamp = THREE.MathUtils.clamp;
export const CHECKS = {
  happy: { name: 'Happiness', icon: 'mood', ok: h => h.happy >= 68, bad: h => h.happy < 45, none: 'No home is unhappy.', some: (n, all) => `${n} of ${all} homes ${n === 1 ? 'is' : 'are'} unhappy.`, legend: ['Unhappy', 'So-so', 'Happy'] },
  fun: { name: 'Fun', icon: 'fun' }, health: { name: 'Health', icon: 'health' }, safety: { name: 'Safety', icon: 'safety' }, school: { name: 'School', icon: 'school' },
  dirt: { name: 'Air', icon: 'dirt', ok: h => !(h.dirt > .5), bad: h => h.dirt > 2, none: 'The air is clean at every home.', some: (n, all) => `${n} of ${all} homes ${n === 1 ? 'has' : 'have'} dirty air. Move factories and power away from them.`, legend: ['Dirty', 'Some smoke', 'Clean'] },
};
const FROM = { fun: 12, health: 40, safety: 60, school: 90 };   // people in town before anyone asks for it (see Sim.step)

export class Views {
  /** g: what the views need from the game. */
  constructor(g) {
    this.g = g; this.walk = null; this.photo = null; this.check = ''; this.stick = { x: 0, y: 0 }; this.look = null; this.next = 0; const { $ } = g;
    this.boxes = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), new THREE.MeshBasicMaterial({ transparent: true, opacity: .7, depthWrite: false, toneMapped: false, fog: false }), N * N); this.disks = new THREE.InstancedMesh(new THREE.CircleGeometry(1, 72).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: GOOD, transparent: true, opacity: .13, depthWrite: false, depthTest: false, toneMapped: false, fog: false }), 400);
    for (const m of [this.disks, this.boxes]) { m.count = 0; m.visible = false; m.frustumCulled = false; g.scene.add(m); } this.disks.renderOrder = 4; this.boxes.renderOrder = 7; this.boxes.setColorAt(0, GOOD);
    $('checks').innerHTML = Object.entries(CHECKS).map(([k, c]) => `<button data-k="${k}">${g.svg(c.icon)}${c.name}</button>`).join(''); $('checks').onclick = e => { const k = e.target.closest('button')?.dataset.k; if (k) { g.sound.click(.4); this.setCheck(k); } };
    $('chclose').onclick = () => this.setCheck(''); $('chgo').onclick = () => { const l = this.badHomes(); if (!l.length) return; const h = l[this.next++ % l.length]; g.fly(tileX(h.i), tileX(h.j), 70); g.select({ id: h.id }); };
    $('wkstop').onclick = () => this.setWalk(false); $('wkphoto').onclick = () => this.setPhoto(true);
    $('phw').innerHTML = Object.keys(WEATHER).map(k => `<option value="${k}">${WEATHER[k].name}</option>`).join(''); $('phw').onchange = e => { this.photo.weather = e.target.value; }; $('pht').oninput = e => { this.photo.hour = +e.target.value / 96; this.clockText(); }; $('phb').onchange = e => { this.photo.blur = e.target.checked; };
    $('phdone').onclick = () => this.setPhoto(false); $('phtake').onclick = () => this.take(); $('shback').onclick = () => { $('shot').hidden = true; $('shimg').removeAttribute('src'); this.file = null; }; $('shsave').onclick = () => this.save();
    $('shsend').onclick = () => navigator.share({ files: [this.file], title: 'Brickford' }).catch(() => {});
    // looking around: drag anywhere on the picture. Walking by touch: the pad.
    const c = g.renderer.domElement; c.addEventListener('pointerdown', e => { if (this.walk && !this.look) this.look = { id: e.pointerId, x: e.clientX, y: e.clientY }; });
    addEventListener('pointermove', e => { const l = this.look, w = this.walk; if (!l || !w || e.pointerId !== l.id) return; const k = e.pointerType === 'touch' ? .0052 : .0038; w.yaw += (e.clientX - l.x) * k; w.pitch = clamp(w.pitch + (e.clientY - l.y) * k, -1.1, 1.2); l.x = e.clientX; l.y = e.clientY; });
    for (const n of ['pointerup', 'pointercancel']) addEventListener(n, e => { if (this.look?.id === e.pointerId) this.look = null; });
    const pad = $('pad'), nub = pad.firstElementChild, put = e => { const r = pad.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * 2 - 1, y = (e.clientY - r.top) / r.height * 2 - 1, l = Math.max(1, Math.hypot(x, y)); this.stick = { x: x / l, y: y / l }; nub.style.transform = `translate(${this.stick.x * 34}px,${this.stick.y * 34}px)`; }, rest = () => { this.stick = { x: 0, y: 0 }; nub.style.transform = ''; };
    pad.onpointerdown = e => { pad.setPointerCapture(e.pointerId); put(e); }; pad.onpointermove = e => { if (pad.hasPointerCapture(e.pointerId)) put(e); }; pad.onpointerup = pad.onpointercancel = rest; this.rest = rest;
  }
  get free() { return this.g.mode === 'play' || this.g.mode === 'visit'; }
  /** Back to the normal view. */
  off() { this.setPhoto(false); this.setWalk(false); this.setCheck(''); }
  mark() { const c = document.body.classList; c.toggle('walk', !!this.walk); c.toggle('photo', !!this.photo); c.toggle('check', !!this.check); this.g.$('phblur').hidden = !!this.walk || !this.g.post.on; }
  /** Keys that belong to a view. True when the key is used up. */
  key(k, e) {
    if (!this.free) return false; if (k === 'escape') { if (this.photo) { if (this.g.$('shot').hidden) this.setPhoto(false); else this.g.$('shback').click(); return true; } if (this.walk) { this.setWalk(false); return true; } if (this.check && !this.g.busy) { this.setCheck(''); return true; } return false; }
    if (k === 'p') { this.setPhoto(!this.photo); return true; } if (k === 'v') { this.setWalk(!this.walk); return true; } if (k === 'c' && !e.ctrlKey && !e.metaKey && this.g.mode === 'play' && !this.walk && !this.photo) { this.setCheck(this.check ? '' : 'happy'); return true; }
    if (this.walk && k.startsWith('arrow')) e.preventDefault(); return !!(this.walk || this.photo) && !/^([wasdqe]|shift|arrow\w+)$/.test(k);
  }

  // ---- City check ----
  setCheck(k) {
    const g = this.g, on = !!k; if (on && g.mode !== 'play') return; if (on) { this.setWalk(false); this.setPhoto(false); } if (k === this.check) return; this.check = k; this.next = 0; this.boxes.visible = this.disks.visible = on; this.mark(); g.$('check').hidden = !on; for (const b of g.$('checks').children) b.setAttribute('aria-pressed', b.dataset.k === k); g.overlay(); this.tick();
  }
  homes() { return [...this.g.sim.buildings.values()].filter(b => b.role === 'home' && b.cover); }
  isBad(h) { const c = CHECKS[this.check]; return c.bad ? c.bad(h) : !h.cover[this.check]; }
  badHomes() { return this.homes().filter(h => this.isBad(h)).sort((a, b) => a.happy - b.happy); }
  /** Repaints the boxes and the text; called with every update of the numbers. */
  tick() {
    if (!this.check) return; const g = this.g, { sim, world } = g, k = this.check, c = CHECKS[k], homes = this.homes(), m = new THREE.Matrix4(); let n = 0, d = 0;
    const box = (b, colour) => { const o = world.shown.get(b.id); if (!o || n >= N * N) return; const s = b.s * TILE - .5; this.boxes.setMatrixAt(n, m.makeScale(s, world.info[o.name].h + .5, s).setPosition(tileX(b.i) + (b.s - 1) * 4, .1, tileX(b.j) + (b.s - 1) * 4)); this.boxes.setColorAt(n++, colour); };
    for (const h of homes) { box(h, this.isBad(h) ? BAD : c.ok && !c.ok(h) ? MID : GOOD); }
    if (!c.ok) for (const b of sim.buildings.values()) { if (!b.linked || !(k === 'fun' ? sim.v(b, 'fun') : b.role === k)) continue; box(b, GIVER); const r = sim.v(b, 'radius') * TILE; if (r && d < 400) this.disks.setMatrixAt(d++, m.makeScale(r, 1, r).setPosition(tileX(b.i) + (b.s - 1) * 4, .4, tileX(b.j) + (b.s - 1) * 4)); }
    this.boxes.count = n; this.disks.count = d; this.boxes.instanceMatrix.needsUpdate = this.disks.instanceMatrix.needsUpdate = true; this.boxes.instanceColor.needsUpdate = true;
    const bad = homes.filter(h => this.isBad(h)).length, all = homes.length, soon = FROM[k] && sim.peak < FROM[k]; let t = !all ? 'Build homes first.' : c.ok ? bad ? c.some(bad, all) : c.none : bad ? `${bad} of ${all} homes ${bad === 1 ? 'is' : 'are'} too far from ${k === 'fun' ? 'anything fun' : k === 'health' ? 'health care' : k === 'safety' ? 'help in a fire' : 'a school'}.` : 'Every home can reach it.'; if (all && soon && bad) t += ` People ask for it from ${FROM[k]} inhabitants on.`;
    if (k === 'happy' && all) { const w = {}; for (const h of homes) { const p = sim.problem(h); if (p) w[g.lack[p]] = (w[g.lack[p]] || 0) + 1; } for (const [q, name] of [['fun', 'Nothing fun nearby'], ['health', 'No health care nearby'], ['safety', 'No fire help nearby'], ['school', 'No school nearby']]) if (sim.miss?.[q]) w[name] = sim.miss[q]; const l = Object.entries(w).sort((a, b) => b[1] - a[1]).slice(0, 3); if (l.length) t += `<ul>${l.map(([a, x]) => `<li>${a}<em>${x} home${x > 1 ? 's' : ''}</em></li>`).join('')}</ul>`; }
    const lg = c.legend ? [['#d1261b', c.legend[0]], ['#f6c324', c.legend[1]], ['#0f6fc6', c.legend[2]]] : [['#d1261b', 'Too far'], ['#0f6fc6', 'In reach'], ['#fff', 'Gives it']], h = `<p class="lg">${lg.map(([x, y]) => `<i style="background:${x}"></i>${y}`).join('')}</p><div>${t}</div>`; if (h !== this.was) g.$('chtext').innerHTML = this.was = h; g.$('chgo').hidden = !bad;
  }

  // ---- Walk ----
  ground(x, z) { const X = Math.floor(x + HALF), Z = Math.floor(z + HALF); if (X < 0 || Z < 0 || X >= W || Z >= W || !this.g.sim.land[key(X >> 3, Z >> 3)]) return 1e9; if (this.g.world.life.solid.has(Z * W + X)) return 9; const s = this.g.sim, i = X >> 3, j = Z >> 3; if (s.isRoad(i, j)) { const a = x - tileX(i), b = z - tileX(j), A = Math.abs(a) > 2.6, B = Math.abs(b) > 2.6; return (A && B) || (A && !s.isRoad(i + Math.sign(a), j)) || (B && !s.isRoad(i, j + Math.sign(b))) ? .54 : .21; } return Math.max(.21, this.g.world.top[Z * W + X]); }
  /** Highest ground under the feet, or something huge where nobody can stand. */
  under(x, z) { let h = 0; for (const [a, b] of [[.45, .45], [-.45, .45], [.45, -.45], [-.45, -.45]]) h = Math.max(h, this.ground(x + a, z + b)); return h; }
  setWalk(on) {
    const g = this.g, { ctl, camera, sim } = g; if (on === !!this.walk || (on && !this.free)) return;
    if (on) {
      this.setCheck(''); g.setFlat(false); g.setTool({ kind: 'look' }); g.select(null); g.still(); const back = g.camNow(), t = ctl.target; let best = null, bd = 1e9; // start on the nearest road, facing along it
      for (const [k, r] of sim.grid.entries()) { if (r !== 'road') continue; const i = k % N, j = (k / N) | 0, F = g.world.life.feast; if (F && Math.hypot(tileX(i) - F.x, tileX(j) - F.z) < 15) continue; const d = Math.hypot(tileX(i) - t.x, tileX(j) - t.z); if (d < bd) { bd = d; best = [i, j]; } }
      let x, z, yaw = Math.atan2(t.x - camera.position.x, t.z - camera.position.z); if (best) { const [i, j] = best; x = tileX(i); z = tileX(j); const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]].map(([a, b]) => { let n = 0; while (sim.isRoad(i + a * (n + 1), j + b * (n + 1))) n++; return [n, Math.atan2(a, b)]; }).sort((a, b) => b[0] - a[0]); if (dirs[0][0]) yaw = dirs[0][1]; x -= Math.cos(yaw) * 3.1; z += Math.sin(yaw) * 3.1; }
      else { x = z = 0; for (let r = 0; r < HALF && this.under(x, z) > 2; r += .5) { x = Math.cos(r * 2.4) * r; z = Math.sin(r * 2.4) * r; } if (this.under(x, z) > 2) return g.toast('There is no room to stand here'); }
      this.walk = { x, z, y: Math.min(3, this.under(x, z)), yaw, pitch: 0, pace: 0, step: 0, back }; ctl.enabled = false; this.rest(); g.$('wkhint').hidden = false; g.$('wkhint').textContent = g.touch ? 'Pad to walk, drag to look around' : 'W A S D or arrows to walk, drag to look around, Shift to run';
    } else { const b = this.walk.back; this.walk = this.look = null; ctl.enabled = true; ctl.target.fromArray(b); camera.position.fromArray(b, 3); camera.up.set(0, 1, 0); g.select(null); }
    this.mark(); g.setQuality(g.quality); if (!on) ctl.update(); else this.move(0, {});
  }
  move(dt, keys) {
    const w = this.walk, { ctl, camera, sound } = this.g; w.yaw += ((keys.arrowleft || keys.q ? 1 : 0) - (keys.arrowright || keys.e ? 1 : 0)) * dt * 2;
    let f = (keys.w || keys.arrowup ? 1 : 0) - (keys.s || keys.arrowdown ? 1 : 0) - this.stick.y, s = (keys.d ? 1 : 0) - (keys.a ? 1 : 0) + this.stick.x; const l = Math.hypot(f, s); if (l > 1) { f /= l; s /= l; }
    const v = (keys.shift ? 15 : 7.5) * dt, sn = Math.sin(w.yaw), cs = Math.cos(w.yaw), dx = (sn * f - cs * s) * v, dz = (cs * f + sn * s) * v, ox = w.x, oz = w.z, stuck = this.under(w.x, w.z) > w.y + STEP;   // a house may have been built on this spot
    for (let n = 0, k = Math.ceil(Math.max(Math.abs(dx), Math.abs(dz)) / .3); n < k; n++) { if (stuck || this.under(w.x + dx / k, w.z) <= w.y + STEP) w.x += dx / k; if (stuck || this.under(w.x, w.z + dz / k) <= w.y + STEP) w.z += dz / k; }
    w.x = clamp(w.x, -HALF + 1, HALF - 1); w.z = clamp(w.z, -HALF + 1, HALF - 1); const h = this.under(w.x, w.z); if (h < 1e8 && h <= w.y + STEP) w.y += (h - w.y) * Math.min(1, dt * (h > w.y ? 14 : 7));
    const went = Math.hypot(w.x - ox, w.z - oz); w.pace += went; if (w.pace > 2.6) { w.pace = 0; sound.click(.07); } w.step += went; if (w.step > 25) this.g.$('wkhint').hidden = true; const bob = Math.sin(w.step * 2.4) * .05;
    camera.position.set(w.x, w.y + EYE + bob, w.z); const c = Math.cos(w.pitch) * 10; ctl.target.set(w.x + sn * c, camera.position.y + Math.sin(w.pitch) * 10, w.z + cs * c); camera.lookAt(ctl.target);
  }

  // ---- Photo ----
  setPhoto(on) {
    const g = this.g, { $ } = g; if (on === !!this.photo || (on && !this.free)) return;
    if (on) { this.setCheck(''); if (!this.walk) g.setFlat(false); g.setTool({ kind: 'look' }); g.select(null); const t = g.sim.t % 1; this.photo = { hour: t, weather: g.sim.weather, blur: g.tilt }; $('pht').value = Math.round(t * 96); $('phw').value = g.sim.weather; $('phb').checked = g.tilt; this.clockText(); }
    else { this.photo = null; $('shot').hidden = true; $('shimg').removeAttribute('src'); this.file = null; }
    $('photobar').hidden = !on; this.mark();
  }
  clockText() { const q = Math.round(this.photo.hour * 96) % 96; this.g.$('phc').textContent = `${String(q >> 2).padStart(2, '0')}:${String(q % 4 * 15).padStart(2, '0')}`; }
  async take() {
    const g = this.g, { renderer, post, world, $ } = g, w = innerWidth, h = innerHeight, q = renderer.getPixelRatio(), d = Math.max(q, Math.min(4, (g.touch ? 1900 : 2560) / Math.max(w, h))), c = document.createElement('canvas'); $('phtake').disabled = true;
    try {
      renderer.setPixelRatio(d); renderer.setSize(w, h, false); if (post.on) post.size(w, h, d); world.px.value *= d / q; renderer.shadowMap.needsUpdate = true; g.frame(0); c.width = renderer.domElement.width; c.height = renderer.domElement.height; const x = c.getContext('2d'); x.drawImage(renderer.domElement, 0, 0); if ($('phn').checked) this.label(x, c.width, c.height);
    } finally { g.setQuality(g.quality); $('phtake').disabled = false; }
    const url = c.toDataURL('image/jpeg', .92), b = await (await new Promise(r => c.toBlob(r, 'image/jpeg', .92))).arrayBuffer(), name = `${g.sim.name.replace(/[^\p{L}\p{N} _-]/gu, '').trim() || 'Brickford'}.jpg`; if (!this.photo) return; this.file = new File([b], name, { type: 'image/jpeg' }); $('shimg').src = url; $('shsend').hidden = !navigator.canShare?.({ files: [this.file] }); $('shot').hidden = false; g.sound.tone?.(880, .05, .05);
  }
  /** A white tile with the name of the city, in the corner of the picture. */
  label(x, w, h) {
    const { sim, money } = this.g, u = Math.max(w, h) / 100, font = getComputedStyle(document.body).fontFamily, a = sim.name, b = this.g.tr(`${money(sim.pop)} people, day ${Math.floor(sim.t) + 1}`), s = window.BRICKFORD ? location.host : ''; x.textBaseline = 'alphabetic'; x.font = `800 ${2.1 * u}px ${font}`; const wa = x.measureText(a).width; x.font = `400 ${1.25 * u}px ${font}`; const wide = Math.max(wa, x.measureText(b).width, x.measureText(s).width) + 3 * u, tall = (s ? 7.4 : 5.7) * u, X = 2 * u, Y = h - tall - 2.2 * u;
    x.fillStyle = '#d9dcd9'; for (let k = X + u * .7; k + 1.3 * u < X + wide; k += 2.05 * u) x.fillRect(k, Y - .5 * u, 1.3 * u, .6 * u); x.shadowColor = '#0008'; x.shadowBlur = u; x.shadowOffsetY = .4 * u; x.fillStyle = '#fbfaf6'; x.fillRect(X, Y, wide, tall); x.shadowColor = '#0000'; x.fillStyle = '#a9b2b6'; x.fillRect(X, Y + tall - .35 * u, wide, .35 * u);
    x.fillStyle = '#1b2327'; x.font = `800 ${2.1 * u}px ${font}`; x.fillText(a, X + 1.5 * u, Y + 2.8 * u); x.font = `400 ${1.25 * u}px ${font}`; x.fillStyle = '#4c575d'; x.fillText(b, X + 1.5 * u, Y + 4.6 * u); if (s) { x.fillStyle = '#0a5ea8'; x.fillText(s, X + 1.5 * u, Y + 6.3 * u); }
  }
  save() { const u = URL.createObjectURL(this.file), a = document.createElement('a'); a.href = u; a.download = this.file.name; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 30000); this.g.toast(this.g.touch ? 'If nothing was saved, hold your finger on the picture' : 'Picture saved to your downloads', 'good'); }
}
