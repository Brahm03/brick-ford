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
  weather(rain, wind) { if (!this.c) return; const t = this.c.currentTime, m = this.on ? 1 : 0; this.rain.gain.setTargetAtTime(rain * .11 * m, t, .6); this.wind.gain.setTargetAtTime(Math.max(0, wind - .6) * .09 * m, t, .8); }
}
