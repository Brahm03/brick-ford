// Small synthesised sounds; no files.
export class Sound {
  constructor() { this.on = true; this.last = 0; }
  start() {
    if (this.c) { if (this.c.state !== 'running') this.c.resume().catch(() => {}); return; }
    try { this.c = new AudioContext(); } catch { return; } const c = this.c, n = this.noise = c.createBuffer(1, c.sampleRate * 2, c.sampleRate), d = n.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    this.out = c.createGain(); this.out.gain.value = .5; this.out.connect(c.destination); this.rain = this.loop(2600, .5); this.wind = this.loop(320, .8);
  }
  loop(f, q) { const s = this.c.createBufferSource(), b = this.c.createBiquadFilter(), g = this.c.createGain(); s.buffer = this.noise; s.loop = true; b.type = 'bandpass'; b.frequency.value = f; b.Q.value = q; g.gain.value = 0; s.connect(b).connect(g).connect(this.out); s.start(); return g; }
  hit(f, len, vol, type = 'bandpass') { if (!this.c || !this.on) return; const t = this.c.currentTime, s = this.c.createBufferSource(), b = this.c.createBiquadFilter(), g = this.c.createGain(); s.buffer = this.noise; b.type = type; b.frequency.value = f; b.Q.value = 2.5; g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.0008, t + len); s.connect(b).connect(g).connect(this.out); s.start(t, Math.random()); s.stop(t + len); }
  tone(f, len, vol, delay = 0) { if (!this.c || !this.on) return; const t = this.c.currentTime + delay, o = this.c.createOscillator(), g = this.c.createGain(); o.type = 'triangle'; o.frequency.value = f; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + .01); g.gain.exponentialRampToValueAtTime(.0008, t + len); o.connect(g).connect(this.out); o.start(t); o.stop(t + len); }
  click(v = .5) { const now = performance.now(); if (now - this.last < 28) return; this.last = now; this.hit(2300 + Math.random() * 1400, .045, v * .9); this.hit(700, .03, v * .4); }
  thud(v) { const now = performance.now(); if (now - (this.th || 0) < 60) return; this.th = now; this.hit(190 + Math.random() * 120, .22, v * 1.1, 'lowpass'); this.hit(1500 + Math.random() * 1500, .06, v * .4); }
  splash(p, w) { const now = performance.now(); if (now - (this.sp || 0) < 70) return; this.sp = now; this.hit(700 + Math.random() * 500, .3, .22); }
  good() { this.tone(660, .16, .13); this.tone(880, .3, .13, .1); }
  bad() { this.tone(300, .2, .14); this.tone(225, .35, .14, .13); }
  thunder() { this.hit(90, 2.4, 1.6, 'lowpass'); setTimeout(() => this.hit(140, 1.6, .8, 'lowpass'), 260); }
  /** Everyday noise of the city. near: 0 far above to 1 in the street; busy: 0 to 1 by the number of people. */
  city({ old, set, near, busy, night, rain, walk, hour, dt, rides }) {
    if (!this.c || !this.on) { if (this.hum) for (const g of [this.hum, this.talk]) g.gain.value = 0; return; } const t = this.c.currentTime, day = 1 - night, dry = 1 - Math.min(1, rain) * .8, k = near * busy;
    if (!this.hum) { this.hum = this.loop(110, .6); this.talk = this.loop(560, 1.1); } this.hum.gain.setTargetAtTime(old ? 0 : k * (.3 + .3 * day), t, .5); this.talk.gain.setTargetAtTime(k * day * dry * (.022 + .016 * Math.sin(t * 2.3) * Math.sin(t * .71)) * (old ? 1.25 : .9), t, .12);
    const now = c => Math.random() < c * dt, v = .35 + near * .65, sing = (f, n, vol) => { for (let q = 0; q < n; q++) this.tone(f * (1 + (Math.random() - .3) * .16), .05 + Math.random() * .05, vol, q * (.07 + Math.random() * .05)); };
    if (now(.28 * day * dry * (.3 + near))) sing(2500 + Math.random() * 1600, 2 + Math.floor(Math.random() * 4), .022 * v);                     // birds
    if (now(1.5 * night * dry * near)) for (let q = 0; q < 3; q++) this.tone(4300, .035, .008 * v, q * .06);                                 // crickets
    if (old && now(.55 * k * day)) { const n = 3 + Math.floor(Math.random() * 4), f = 900 + Math.random() * 500; for (let q = 0; q < n; q++) { this.tone(f * 2.4, .16, .016 * v, q * .42); this.tone(f, .07, .02 * v, q * .42); } }   // a hammer on an anvil
    if (old && rides && now(.5 * k)) for (let q = 0; q < 8; q++) setTimeout(() => this.hit(q % 2 ? 850 : 640, .05, .1 * v), q * 125 + (q % 2) * 45);   // hooves
    if (!old && now(.09 * k)) for (const f of [392, 494]) this.tone(f, .22, .02 * v);                                                          // a car horn
    if (!old && now(.16 * k * day)) for (const q of [0, .13]) this.tone(2350, .22, .014 * v, q);                                               // a bicycle bell
    const h = Math.floor(hour * 24); if (h !== this.hour) { const was = this.hour; this.hour = h; if (was !== undefined && old && set !== 'uz' && h >= 7 && h <= 21 && h % 3 === 0 && busy > .15) for (let q = 0; q < 3; q++) for (const [m, a] of [[1, .05], [2.01, .028], [2.74, .02], [5.1, .008]]) this.tone(294 * m, 2.2 / Math.sqrt(m), a * v, q * 1.05); }   // the town bell
  }
  boom(v = 1) { this.hit(85, .9, .5 * v, 'lowpass'); for (let q = 0; q < 6; q++) setTimeout(() => this.hit(2600 + Math.random() * 2500, .05, .05 * v), 160 + Math.random() * 500); }
  weather(rain, wind) { if (!this.c) return; const t = this.c.currentTime, m = this.on ? 1 : 0; this.rain.gain.setTargetAtTime(rain * .11 * m, t, .6); this.wind.gain.setTargetAtTime(Math.max(0, wind - .6) * .09 * m, t, .8); }
}
