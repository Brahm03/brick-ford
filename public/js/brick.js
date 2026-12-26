// Plastic bricks: geometry for loose pieces and the one material everything shares.
import * as THREE from 'three';

export const U = {
  uTime: { value: 0 }, uNight: { value: 0 }, uSnow: { value: 0 }, uWet: { value: 0 }, uRain: { value: 0 },
};
// Material ids, stored in uv.y by the Blender export.
export const PLA = 0, WIN = 1, WAT = 2, MET = 3, PAINT = 4, LAMP = 5;

export function plastic() {
  const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .27, metalness: 0 });
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U);
    s.vertexShader = s.vertexShader
      .replace('#include <common>', `#include <common>
        attribute vec4 aTint; varying vec4 vTint; varying vec2 vAm; varying vec3 vWP; varying vec3 vWN;`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
        mat4 mI = mat4(1.0);
        #ifdef USE_INSTANCING
          mI = instanceMatrix;
        #endif
        vTint = aTint; vAm = uv; vWP = (modelMatrix * mI * vec4(transformed, 1.0)).xyz; vWN = normalize(mat3(modelMatrix) * mat3(mI) * normal);`);
    s.fragmentShader = s.fragmentShader
      .replace('#include <common>', `#include <common>
        varying vec4 vTint; varying vec2 vAm; varying vec3 vWP; varying vec3 vWN;
        uniform float uTime, uNight, uSnow, uWet, uRain;
        float h11(float p){ p = fract(p * .1031); p *= p + 33.33; return fract(p * (p + p)); }
        float h31(vec3 p){ p = fract(p * .1031); p += dot(p, p.zyx + 31.32); return fract((p.x + p.y) * p.z); }
        float n3(vec3 p){ vec3 i = floor(p), f = fract(p); f = f*f*(3.-2.*f);
          return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),
                     mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z); }
        float gAO, gSnow; int gM;`)
      .replace('#include <color_fragment>', `#include <color_fragment>
        gM = int(floor(vAm.y * 8.0 + .02)); gAO = gM == ${WIN} ? 1.0 : vAm.x;
        if (gM == ${PAINT}) diffuseColor.rgb *= vTint.rgb;
        float nz = n3(vWP * 1.7);
        gSnow = uSnow * smoothstep(.45, .8, vWN.y + (nz - .5) * .5) * smoothstep(.25, .55, gAO);
        gSnow = clamp(gSnow * (1.15 + nz * .4), 0., 1.);
        diffuseColor.rgb *= mix(1.0, .74, uWet * (1. - gSnow) * (gM == ${WAT} ? 0. : 1.));
        diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.86, .9, .95), gSnow);`)
      .replace('#include <roughnessmap_fragment>', `float roughnessFactor = roughness;
        { float fine = n3(vWP * 9.0);                      // handling marks: plastic is never evenly glossy
          roughnessFactor += (fine - .5) * .16;
          if (gM == ${WIN}) roughnessFactor = .07; if (gM == ${WAT}) roughnessFactor = .05; if (gM == ${MET}) roughnessFactor = .3;
          roughnessFactor = mix(roughnessFactor, .17, uWet * (.55 + .45 * smoothstep(.2, .8, vWN.y)));
          roughnessFactor = mix(roughnessFactor, .85, gSnow); }`)
      .replace('#include <metalnessmap_fragment>', `float metalnessFactor = gM == ${MET} ? .9 * (1. - gSnow) : 0.0;`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        { vec3 q = vWP * 5.0; vec3 wob = vec3(n3(q), n3(q + 17.), n3(q + 43.)) - .5;
          normal = normalize(normal + wob * (.018 + .22 * gSnow));
          if (uRain > .01 && vWN.y > .985 && vWP.y < .8) {                 // drops landing in puddles
            vec2 g = vWP.xz * 1.3, id = floor(g), f = fract(g) - .5; float r = h11(id.x * 17. + id.y * 131.), t = fract(uTime * .9 + r);
            float d = length(f - (r - .5) * .3), w = sin((d - t * .45) * 46.) * smoothstep(.07, 0., abs(d - t * .45)) * (1. - t);
            normal = normalize(normal + mat3(viewMatrix) * vec3(f.x, 0., f.y) * w * 1.6 * uRain); } }`)
      .replace('#include <emissivemap_fragment>', `
        if (gM == ${WIN}) { float r = h11(vAm.x * 91.7 + vTint.w * 37.3), on = step(r, .62) * smoothstep(.0, 1., uNight * 1.6 - r * .6);
          totalEmissiveRadiance += on * mix(vec3(1., .62, .26), vec3(1., .82, .55), h11(r * 77.)) * 1.5; diffuseColor.rgb *= .55; }
        if (gM == ${LAMP}) totalEmissiveRadiance += diffuseColor.rgb * (.12 + 4.5 * uNight);`)
      .replace('#include <aomap_fragment>', `#include <aomap_fragment>
        reflectedLight.indirectDiffuse *= gAO; reflectedLight.indirectSpecular *= mix(.25, 1., gAO) * gAO;
        reflectedLight.directDiffuse *= mix(.55, 1., gAO); reflectedLight.directSpecular *= mix(.4, 1., gAO);`);
  };
  return m;
}

// ---- loose brick geometry, same bevels and studs as the Blender models ----
class Mesher {
  constructor(mat) { this.p = []; this.n = []; this.u = []; this.i = []; this.v = (mat + .5) / 8; }
  vert(p, n, ao = 1) { this.p.push(...p); this.n.push(...n); this.u.push(ao, this.v); return this.p.length / 3 - 1; }
  poly(a, ref) {
    const g = k => new THREE.Vector3().fromArray(this.p, a[k] * 3), x = g(1).sub(g(0)), y = g(2).sub(g(0));
    if (x.cross(y).dot(ref) < 0) a = a.slice().reverse();
    for (let k = 1; k < a.length - 1; k++) this.i.push(a[0], a[k], a[k + 1]);
  }
  done() {
    const g = new THREE.BufferGeometry(), n = this.p.length / 3;
    g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(this.n, 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute(this.u, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(n * 3).fill(1), 3)); g.setIndex(this.i); return g;
  }
}
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
function box(m, w, h, d, y0 = 0) {
  const hs = [w / 2, h / 2, d / 2], b = Math.min(.045, w * .2, h * .2, d * .2), id = {};
  const nm = (ax, k) => ax + ':' + k.join();
  for (let ax = 0; ax < 3; ax++) for (const s of [-1, 1]) for (const a of [-1, 1]) for (const c of [-1, 1]) {
    const k = [0, 0, 0], o1 = (ax + 1) % 3, o2 = (ax + 2) % 3; k[ax] = s; k[o1] = a; k[o2] = c;
    const p = k.map((q, i) => q * (hs[i] - (i === ax ? 0 : b))); p[1] += y0 + h / 2; const n = [0, 0, 0]; n[ax] = s; id[nm(ax, k)] = m.vert(p, n, p[1] < .1 ? .75 : 1);
  }
  for (let ax = 0; ax < 3; ax++) { const o1 = (ax + 1) % 3, o2 = (ax + 2) % 3;
    for (const s of [-1, 1]) { const r = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([a, c]) => { const k = [0, 0, 0]; k[ax] = s; k[o1] = a; k[o2] = c; return id[nm(ax, k)]; }); const n = [0, 0, 0]; n[ax] = s; m.poly(r, V3(...n)); }
    for (const a of [-1, 1]) for (const c of [-1, 1]) { const k0 = [0, 0, 0]; k0[o1] = a; k0[o2] = c; const k1 = k0.slice(); k0[ax] = -1; k1[ax] = 1; const n = [0, 0, 0]; n[o1] = a; n[o2] = c; m.poly([id[nm(o1, k0)], id[nm(o1, k1)], id[nm(o2, k1)], id[nm(o2, k0)]], V3(...n)); } }
  for (const x of [-1, 1]) for (const y of [-1, 1]) for (const z of [-1, 1]) { const k = [x, y, z]; m.poly([0, 1, 2].map(ax => id[nm(ax, k)]), V3(x, y, z)); }
}
function lathe(m, prof, seg, ox = 0, oy = 0, oz = 0, bottom = false) {
  const s = m.p.length / 3; for (const [r, y, nr, ny, ao = 1] of prof) for (let i = 0; i < seg; i++) { const a = 2 * Math.PI * i / seg, c = Math.cos(a), q = Math.sin(a); m.vert([ox + r * c, oy + y, oz + r * q], [nr * c, ny, nr * q], ao); }
  for (let k = 0; k < prof.length - 1; k++) for (let i = 0; i < seg; i++) { const j = (i + 1) % seg; m.i.push(s + k * seg + i, s + (k + 1) * seg + i, s + (k + 1) * seg + j, s + k * seg + i, s + (k + 1) * seg + j, s + k * seg + j); }
  const t = s + (prof.length - 1) * seg; for (let i = 1; i < seg - 1; i++) m.i.push(t, t + i + 1, t + i);
  if (bottom) { const b = []; for (let i = 0; i < seg; i++) { const a = 2 * Math.PI * i / seg; b.push(m.vert([ox + prof[0][0] * Math.cos(a), oy + prof[0][1], oz + prof[0][0] * Math.sin(a)], [0, -1, 0], .7)); } for (let i = 1; i < seg - 1; i++) m.i.push(b[0], b[i], b[i + 1]); }
}
const stud = (m, x, y, z, seg = 12) => lathe(m, [[.3, 0, 1, 0, .55], [.3, .16, 1, 0], [.27, .2, 0, 1]], seg, x, y, z);

/** Geometry with its base at y = 0. Shapes: box, smooth, slope, cylinder, cone, ball, window. */
export function brickGeo(shape, w, h, d, mat = PAINT, rot = 0) {
  const m = new Mesher(mat);
  if (shape <= 1) { box(m, w - .014, h - .01, d - .014); if (shape === 0) { const nx = Math.max(1, Math.floor(w + .25)), nz = Math.max(1, Math.floor(d + .25)); for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) stud(m, -w / 2 + (i + .5) * w / nx, h - .012, -d / 2 + (j + .5) * d / nz); } }
  else if (shape === 2) {
    const side = rot % 2 === 1, run = side ? w : d, wd = side ? d : w, r = run / 2 - .008, q = wd / 2 - .008, lip = Math.min(.26, h * .3), l = Math.hypot(run, h - lip), a = rot * Math.PI / 2, c = Math.cos(a), s = Math.sin(a);
    const R = ([x, y, z]) => [x * c + z * s, y, -x * s + z * c], f = (ps, n) => m.poly(ps.map(p => m.vert(R(p), R(n))), V3(...R(n)));
    f([[-q, h, -r], [-q, lip, r], [q, lip, r], [q, h, -r]], [0, run / l, (h - lip) / l]); f([[-q, 0, r], [q, 0, r], [q, lip, r], [-q, lip, r]], [0, 0, 1]); f([[-q, 0, -r], [q, 0, -r], [q, h, -r], [-q, h, -r]], [0, 0, -1]);
    f([[q, 0, -r], [q, 0, r], [q, lip, r], [q, h, -r]], [1, 0, 0]); f([[-q, 0, -r], [-q, 0, r], [-q, lip, r], [-q, h, -r]], [-1, 0, 0]); f([[-q, 0, -r], [q, 0, -r], [q, 0, r], [-q, 0, r]], [0, -1, 0]);
  } else if (shape === 6) {                                    // framed window
    m.v = (PAINT + .5) / 8; box(m, w - .014, .3, d - .014); box(m, w - .014, .3, d - .014, h - .3);
    const col = new Mesher(PAINT); box(col, .28, h - .6, d * .7, .3); const s = m.p.length / 3; for (const sx of [-1, 1]) { const o = m.p.length / 3; for (let k = 0; k < col.p.length; k += 3) m.vert([col.p[k] + sx * (w / 2 - .16), col.p[k + 1], col.p[k + 2]], col.n.slice(k, k + 3)); m.i.push(...col.i.map(k => k + o)); }
    m.v = (WIN + .5) / 8; box(m, w - .6, h - .6, .2, .3); m.v = (PAINT + .5) / 8; for (let i = 0; i < w; i++) stud(m, -w / 2 + i + .5, h - .012, 0);
    const g = m.done(), c = g.attributes.color, u = g.attributes.uv; for (let i = 0; i < c.count; i++) if (u.getY(i) < .25) c.setXYZ(i, .33, .57, .72); return g;
  } else {
    const long = rot >= 4, r = w / 2, L = long ? d : h, seg = r < .3 ? 10 : r < 1 ? 18 : 28;
    if (shape === 3) { lathe(m, [[r - .01, 0, 1, 0, .8], [r - .01, L - .06, 1, 0], [r - .07, L, 0, 1]], seg, 0, 0, 0, true); if (!long && r >= .42) { const k = Math.floor(r - .05); const off = r < .95 ? [0] : Array.from({ length: 2 * k }, (_, i) => i - k + .5); for (const x of off) for (const z of off) if (Math.hypot(x, z) + .32 <= r) stud(m, x, L - .012, z, 10); } }
    else if (shape === 4) { const t = .3, k = Math.hypot(L, r * (1 - t)), a = L / k, c = r * (1 - t) / k; lathe(m, [[r - .01, 0, a, c, .8], [r * t, L, a, c], [r * t * .7, L + .02, 0, 1]], seg, 0, 0, 0, true); }
    else { const pr = []; for (let k = 0; k < 9; k++) { const t = .15 + (Math.PI - .17) * k / 8; pr.push([r * Math.sin(t), r - r * Math.cos(t), Math.sin(t), -Math.cos(t)]); } lathe(m, pr, seg); }
    if (long) { const g = m.done(); g.translate(0, -L / 2, 0); if (rot === 4) g.rotateX(Math.PI / 2); else g.rotateZ(Math.PI / 2); g.translate(0, r, 0); return g; }
  }
  return m.done();
}

/** Growing list of copies of one geometry. */
export class Batch {
  constructor(scene, geo, mat, { cap = 16, shadow = true, receive = true } = {}) { this.scene = scene; this.geo = geo; this.mat = mat; this.opt = { shadow, receive }; this.items = []; this.make(cap); }
  make(cap) {
    const old = this.mesh, g = new THREE.BufferGeometry(); g.index = this.geo.index; for (const k in this.geo.attributes) g.setAttribute(k, this.geo.attributes[k]);
    const t = new THREE.InstancedBufferAttribute(new Float32Array(cap * 4).fill(1), 4); g.setAttribute('aTint', t);
    const m = this.mesh = new THREE.InstancedMesh(g, this.mat, cap); m.count = 0; m.castShadow = this.opt.shadow; m.receiveShadow = this.opt.receive; m.frustumCulled = false; m.visible = false; this.cap = cap; this.tint = t;
    if (old) { m.instanceMatrix.array.set(old.instanceMatrix.array); t.array.set(old.geometry.attributes.aTint.array); m.count = old.count; m.visible = old.visible; this.scene.remove(old); old.dispose(); }
    this.scene.add(m);
  }
  add(matrix, tint = [1, 1, 1], seed = Math.random()) {
    if (this.items.length === this.cap) this.make(this.cap * 2);
    const it = { at: this.items.length, batch: this }; this.items.push(it); this.mesh.count = this.items.length; this.mesh.visible = true;
    this.tint.setXYZW(it.at, tint[0], tint[1], tint[2], seed); this.tint.needsUpdate = true; this.set(it, matrix); return it;
  }
  set(it, matrix) { this.mesh.setMatrixAt(it.at, matrix); this.mesh.instanceMatrix.needsUpdate = true; }
  remove(it) {
    const last = this.items.pop(); if (last !== it) { const m = this.mesh.instanceMatrix.array, t = this.tint.array; m.copyWithin(it.at * 16, last.at * 16, last.at * 16 + 16); t.copyWithin(it.at * 4, last.at * 4, last.at * 4 + 4); last.at = it.at; this.items[it.at] = last; }
    this.mesh.count = this.items.length; this.mesh.visible = this.items.length > 0; this.mesh.instanceMatrix.needsUpdate = this.tint.needsUpdate = true;
  }
  clear() { this.items.length = 0; this.mesh.count = 0; this.mesh.visible = false; }
}

/** Loose bricks of any size, batched by shape. */
export class BrickPool {
  constructor(scene, mat) { this.scene = scene; this.mat = mat; this.map = new Map(); }
  add(shape, w, h, d, rot, mat, matrix, color) {
    const r = shape === 2 || (shape >= 3 && rot >= 4) ? rot : 0, tinted = mat === PLA || mat === PAINT, k = [shape, w, h, d, r, mat, tinted ? '' : color].join(); let b = this.map.get(k);
    if (!b) { const g = brickGeo(shape, w, h, d, mat === PLA ? PAINT : mat, r); if (!tinted) { const c = g.attributes.color; for (let i = 0; i < c.count; i++) c.setXYZ(i, ...color); } this.map.set(k, b = new Batch(this.scene, g, this.mat, { cap: 8 })); }
    return b.add(matrix, color);
  }
}
