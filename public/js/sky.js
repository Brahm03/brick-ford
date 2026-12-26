// Sky, sun, sea and falling weather.
import * as THREE from 'three';
import { U } from './brick.js';

const C = h => new THREE.Color(h), mixC = (a, b, t) => a.clone().lerp(b, t);
const KEYS = [ // sun height, zenith, horizon, sunlight, strength, ambient
  [-.25, C('#050a1c'), C('#101c38'), C('#8fb0ff'), .35, .1], [-.06, C('#16244e'), C('#5a4a6b'), C('#9fb0ff'), .3, .2],
  [.04, C('#33558f'), C('#f0a26a'), C('#ff9a55'), 1.6, .5], [.2, C('#3f7fc4'), C('#e8d3b4'), C('#ffd9a6'), 3.0, .8], [.5, C('#2f74c8'), C('#bcd9ee'), C('#fff1dc'), 3.9, 1]];

export class Sky {
  constructor(renderer, scene) {
    this.r = renderer; this.scene = scene; this.day = .4; this.now = { cloud: .3, fog: .0012, light: 1, rain: 0, snow: 0, flash: 0 };
    this.u = { zen: { value: C('#2f74c8') }, hor: { value: C('#bcd9ee') }, sun: { value: new THREE.Vector3(0, 1, 0) }, sunC: { value: C('#fff') }, cov: { value: .3 }, dark: { value: 0 }, time: U.uTime, night: U.uNight, flash: { value: 0 } };
    const mat = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: this.u,
      vertexShader: 'varying vec3 d; void main(){ d = position; vec4 p = projectionMatrix * vec4(mat3(modelViewMatrix) * position, 1.); gl_Position = p.xyww; }',
      fragmentShader: `varying vec3 d; uniform vec3 zen, hor, sun, sunC; uniform float cov, dark, time, night, flash;
        float h(vec2 p){ vec3 q = fract(vec3(p.xyx) * .1031); q += dot(q, q.yzx + 33.33); return fract((q.x + q.y) * q.z); }
        float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h(i), h(i+vec2(1,0)), f.x), mix(h(i+vec2(0,1)), h(i+vec2(1,1)), f.x), f.y); }
        float fbm(vec2 p){ float a = .5, s = 0.; for (int i = 0; i < 6; i++){ s += a * n(p); p = mat2(1.6,1.2,-1.2,1.6) * p; a *= .5; } return s; }
        void main(){ vec3 v = normalize(d); float y = max(v.y, 0.); vec3 c = mix(hor, zen, pow(smoothstep(0., .75, y), .55));
          float s = max(dot(v, sun), 0.), clear = 1. - clamp(cov * .9, 0., .97);
          c += sunC * (pow(s, 6.) * .12 + pow(s, 60.) * .25) * (.3 + .7 * clear); c += sunC * smoothstep(.99955, .9998, s) * 30. * clear * step(-.02, sun.y);
          if (night > .3 && v.y > 0.) { vec2 q = v.xz / (v.y + .3) * 120.; float st = h(floor(q)); c += step(.9965, st) * smoothstep(.45, .0, length(fract(q) - .5)) * night * 1.4 * clear; }
          if (v.y > .01) { vec2 q = v.xz / (v.y + .22) * 1.5 + time * .006; float f = fbm(q), g = fbm(q + sun.xz * .12);
            float a = smoothstep(.72 - cov * .42, .95 - cov * .3, f); vec3 lit = mix(hor * 1.05, vec3(1.) * dot(sunC, vec3(.33)) + hor * .3, .5) * (1.15 - .75 * smoothstep(.3, .9, g) * (.5 + cov * .5));
            lit = mix(lit, hor * .55, dark); c = mix(c, lit * (1. - .8 * night), a * smoothstep(.01, .16, v.y) * .95); }
          c = mix(c, hor * .55, smoothstep(0., -.25, v.y)); c += flash * vec3(.7, .8, 1.);
          gl_FragColor = vec4(c, 1.);
          #include <tonemapping_fragment>
          #include <colorspace_fragment>
        }` });
    this.dome = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 24), mat); this.dome.frustumCulled = false; this.dome.renderOrder = -1; scene.add(this.dome);
    this.envScene = new THREE.Scene(); this.envScene.add(new THREE.Mesh(this.dome.geometry, mat)); this.envScene.children[0].frustumCulled = false;
    this.pmrem = new THREE.PMREMGenerator(renderer); this.envAt = -9;

    const L = this.light = new THREE.DirectionalLight('#fff', 3); L.castShadow = true; L.shadow.bias = -.0004; L.shadow.normalBias = .06; L.shadow.radius = 2.2; scene.add(L, L.target);
    this.hemi = new THREE.HemisphereLight('#cfe4ff', '#6b7a55', .25); scene.add(this.hemi); scene.fog = new THREE.FogExp2('#bcd9ee', .001);
    this.sea(); this.rainfall(); this.snowfall();
  }
  sea() {
    const S = 256, px = new Uint8Array(S * S * 4), W = []; for (let k = 0; k < 26; k++) W.push([Math.round((Math.random() - .5) * 22), Math.round((Math.random() - .5) * 22), Math.random() * 6.3]);
    const hgt = new Float32Array(S * S); for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) { let h = 0; for (const [a, b, p] of W) h += Math.sin((a * x + b * y) / S * 6.2832 + p) / (1.5 + Math.hypot(a, b)); hgt[y * S + x] = h; }
    for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) { const g = (a, b) => hgt[((b + S) % S) * S + (a + S) % S], n = new THREE.Vector3(g(x - 1, y) - g(x + 1, y), g(x, y - 1) - g(x, y + 1), .55).normalize(), o = (y * S + x) * 4; px[o] = n.x * 127 + 128; px[o + 1] = n.y * 127 + 128; px[o + 2] = n.z * 127 + 128; px[o + 3] = 255; }
    const t = new THREE.DataTexture(px, S, S); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 8; t.repeat.set(60, 60); t.needsUpdate = true;
    const m = this.seaMat = new THREE.MeshStandardMaterial({ color: '#0d4457', roughness: .08, metalness: 0, normalMap: t, normalScale: new THREE.Vector2(.55, .55) });
    m.onBeforeCompile = s => { s.uniforms.uTime = U.uTime; s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uTime;').replace('#include <normal_fragment_maps>', `
        vec3 mA = texture2D(normalMap, vNormalMapUv + uTime * vec2(.006, .004)).xyz * 2. - 1., mB = texture2D(normalMap, vNormalMapUv * .37 - uTime * vec2(.003, .0045)).xyz * 2. - 1.;
        vec3 mapN = normalize(vec3((mA.xy + mB.xy) * normalScale, 1.)); normal = normalize(tbn * mapN);`); };
    const g = new THREE.PlaneGeometry(2400, 2400); this.water = new THREE.Mesh(g, m); this.water.rotation.x = -Math.PI / 2; this.water.position.y = -1.0; this.water.receiveShadow = true; this.scene.add(this.water);
  }
  rainfall() {
    const n = 5200, p = new Float32Array(n * 6), e = new Float32Array(n * 2), g = new THREE.BufferGeometry(); for (let i = 0; i < n; i++) { const a = [Math.random(), Math.random(), Math.random()]; p.set(a, i * 6); p.set(a, i * 6 + 3); e[i * 2 + 1] = 1; }
    g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('e', new THREE.BufferAttribute(e, 1));
    this.rainU = { uTime: U.uTime, c: { value: new THREE.Vector3() }, s: { value: 60 }, a: { value: 0 }, wind: { value: .1 }, col: { value: C('#cfdce8') } };
    this.rain = new THREE.LineSegments(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: this.rainU,
      vertexShader: 'attribute float e; uniform vec3 c; uniform float uTime, s, wind; varying float f; void main(){ vec3 b = vec3(s, s * .9, s); vec3 p = position; float sp = 1.5 + position.x * .6; p.y = fract(p.y - uTime * sp); p = fract(p + vec3(p.y * -wind, 0., 0.) - c / b) * b - b * .5; p.xz += c.xz; p.y += c.y + b.y * .3; p.y += e * s * .035; p.x -= e * s * .035 * wind; f = 1. - e * .8; gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.); }',
      fragmentShader: 'uniform float a; uniform vec3 col; varying float f; void main(){ gl_FragColor = vec4(col, a * f * .42); \n#include <colorspace_fragment>\n }' })); this.rain.frustumCulled = false; this.scene.add(this.rain);
  }
  snowfall() {
    const n = 5200, p = new Float32Array(n * 3).map(() => Math.random()), g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3));
    this.snowU = { ...this.rainU, a: { value: 0 }, px: { value: 1 } };
    this.snow = new THREE.Points(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: this.snowU,
      vertexShader: 'uniform vec3 c; uniform float uTime, s, wind, px; void main(){ vec3 b = vec3(s, s * .9, s), p = position; p.y = fract(p.y - uTime * (.05 + p.x * .04)); p.x += sin(uTime * .6 + position.z * 40.) * .012 - p.y * wind * .4; p.z += cos(uTime * .5 + position.x * 50.) * .012; p = fract(p - c / b) * b - b * .5; p.xz += c.xz; p.y += c.y + b.y * .3; vec4 v = viewMatrix * vec4(p, 1.); gl_Position = projectionMatrix * v; gl_PointSize = px * (.16 + .12 * position.z) / -v.z; }',
      fragmentShader: 'uniform float a; uniform vec3 col; void main(){ float d = length(gl_PointCoord - .5); gl_FragColor = vec4(vec3(1.) * max(col.r, .25), a * smoothstep(.5, .2, d)); \n#include <colorspace_fragment>\n }' })); this.snow.frustumCulled = false; this.scene.add(this.snow);
  }
  /** hour: 0..1 with noon at .5. want: entry of WEATHER. */
  update(dt, hour, want, target, dist, camera, px) {
    const n = this.now, k = 1 - Math.exp(-dt * .9); for (const q of ['cloud', 'fog', 'light']) n[q] += (want[q] - n[q]) * k; n.rain += ((want.rain || 0) - n.rain) * k; n.snow += ((want.snow || 0) - n.snow) * k;
    U.uWet.value += ((want.rain ? 1 : want.snow ? .15 : 0) - U.uWet.value) * (1 - Math.exp(-dt * (want.rain ? .35 : .12))); U.uSnow.value += ((want.snow ? 1 : 0) - U.uSnow.value) * (1 - Math.exp(-dt * (want.snow ? .16 : .25))); U.uRain.value = Math.min(1, n.rain);
    const a = (hour - .25) * Math.PI * 2, sh = Math.sin(a) * .82 + .1, dir = new THREE.Vector3(Math.cos(a) * .85, sh, .42 + .2 * Math.cos(a)).normalize(); let i = 0; while (i < KEYS.length - 2 && sh > KEYS[i + 1][0]) i++;
    const A = KEYS[i], B = KEYS[i + 1], t = THREE.MathUtils.clamp((sh - A[0]) / (B[0] - A[0]), 0, 1), night = THREE.MathUtils.smoothstep(-sh, -.12, .1); U.uNight.value = Math.max(night, THREE.MathUtils.clamp((.45 - n.light) * 1.6, 0, .5));
    const grey = THREE.MathUtils.clamp((n.cloud - .4) * 1.3, 0, .92), zen = mixC(A[1], B[1], t), hor = mixC(A[2], B[2], t), lum = c => c.r * .3 + c.g * .6 + c.b * .1, over = c => mixC(c, new THREE.Color().setScalar(lum(c) * .8 + .015), grey).multiplyScalar(1 - .5 * grey * Math.max(0, 1.12 - n.light));
    if (n.rain > 1.05 && Math.random() < dt * .22) { n.flash = 1; this.onFlash?.(); } n.flash = Math.max(0, n.flash - dt * 3.2); const fl = n.flash > .55 || (n.flash > .2 && n.flash < .4) ? n.flash : 0;
    this.u.zen.value.copy(over(zen)); this.u.hor.value.copy(over(hor)); this.u.cov.value = n.cloud; this.u.dark.value = THREE.MathUtils.clamp(1 - n.light * 1.6, 0, .85); this.u.flash.value = fl * .5; this.u.sun.value.copy(dir); const sc = mixC(A[3], B[3], t); this.u.sunC.value.copy(sc);
    this.scene.fog.color.copy(this.u.hor.value); this.scene.fog.density = n.fog; if (night > .5) this.scene.fog.density *= .8;
    const from = sh > -.03 ? dir : new THREE.Vector3(-dir.x, Math.max(.45, -dir.y), dir.z).normalize(), L = this.light, fade = THREE.MathUtils.clamp(Math.abs(sh + .03) * 14, 0, 1);
    L.color.copy(sc); L.intensity = THREE.MathUtils.lerp(A[4], B[4], t) * n.light * fade + fl * 5; this.hemi.intensity = .3 + .1 * THREE.MathUtils.lerp(A[5], B[5], t);
    const R = THREE.MathUtils.clamp(dist * .85, 34, 118), cam = L.shadow.camera; if (Math.abs(cam.right - R) > R * .04) { cam.left = cam.bottom = -R; cam.right = cam.top = R; cam.near = 1; cam.far = 420; cam.updateProjectionMatrix(); }
    const tx = 2 * cam.right / L.shadow.mapSize.x * 8; L.target.position.set(Math.round(target.x / tx) * tx, 0, Math.round(target.z / tx) * tx); L.position.copy(L.target.position).addScaledVector(from, 210); L.target.updateMatrixWorld();
    this.scene.environmentIntensity = .95; const stamp = hour * 60 + n.cloud * 9 + n.light * 9; if (Math.abs(stamp - this.envAt) > .7) { this.envAt = stamp; const fl0 = this.u.flash.value; this.u.flash.value = 0; const rt = this.pmrem.fromScene(this.envScene, 0, .1, 10); this.u.flash.value = fl0; this.scene.environment = rt.texture; this.env?.dispose(); this.env = rt; }
    this.seaMat.color.set('#0d4457').multiplyScalar(1 - .55 * grey); this.seaMat.normalScale.setScalar(.4 + .35 * Math.min(1.4, n.rain) + .15 * want.wind);
    this.rainU.c.value.copy(target); this.rainU.s.value = THREE.MathUtils.clamp(dist * 1.5, 30, 190); this.rainU.a.value = Math.min(1, n.rain); this.rainU.wind.value = .05 + want.wind * .09; this.rainU.col.value.copy(this.u.hor.value).multiplyScalar(1.1).addScalar(.12); this.rain.visible = n.rain > .02; this.snowU.a.value = n.snow; this.snowU.px.value = px * 1.9; this.snow.visible = n.snow > .02;
  }
}
