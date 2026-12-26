// Final image: scene, lens blur by real depth, glow, tone mapping.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { Pass, FullScreenQuad } from 'three/addons/postprocessing/Pass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

class LensPass extends Pass {
  constructor(scene, camera) {
    super(); this.scene = scene; this.camera = camera; this.rt = new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, samples: 4 }); this.rt.depthTexture = new THREE.DepthTexture(4, 4);
    this.u = { t: { value: null }, z: { value: null }, px: { value: new THREE.Vector2() }, near: { value: 1 }, far: { value: 1 }, focus: { value: 60 }, amount: { value: 7 }, limit: { value: 9 } };
    this.quad = new FullScreenQuad(new THREE.ShaderMaterial({ uniforms: this.u, depthTest: false, depthWrite: false, vertexShader: 'varying vec2 v; void main(){ v = uv; gl_Position = vec4(position.xy, 0., 1.); }',
      fragmentShader: `varying vec2 v; uniform sampler2D t, z; uniform vec2 px; uniform float near, far, focus, amount, limit;
        float dist(vec2 p){ float d = texture2D(z, p).x; return near * far / (far - d * (far - near)); }
        float blur(float d){ return clamp(abs(d - focus) / d * amount - .35, 0., limit); }
        void main(){ vec3 c = texture2D(t, v).rgb; if (amount < .1) { gl_FragColor = vec4(c, 1.); return; }
          float d0 = dist(v), b0 = blur(d0), n = 1.; float a = 0., r = .8;
          for (int i = 0; i < 34; i++) { if (r > limit) break; vec2 q = v + vec2(cos(a), sin(a)) * px * r; vec3 s = min(texture2D(t, q).rgb, vec3(3.5)); float d = dist(q), b = blur(d); if (d > d0) b = clamp(b, 0., b0 * 2.); float m = smoothstep(r - .6, r + .6, b); c += mix(c / n, s, m); n += 1.; a += 2.39996; r += .95 / r * (limit * limit / 81. + .35); }
          c /= n; vec2 e = v - .5; c *= 1. - dot(e, e) * .28; gl_FragColor = vec4(c, 1.); }` }));
  }
  setSize(w, h) { this.rt.setSize(w, h); this.u.px.value.set(1 / w, 1 / h); }
  render(r, write) { r.setRenderTarget(this.rt); r.clear(); r.render(this.scene, this.camera); this.u.t.value = this.rt.texture; this.u.z.value = this.rt.depthTexture; this.u.near.value = this.camera.near; this.u.far.value = this.camera.far; r.setRenderTarget(this.renderToScreen ? null : write); this.quad.render(r); }
}
export class Post {
  constructor(renderer, scene, camera) {
    this.r = renderer; this.scene = scene; this.camera = camera; this.composer = new EffectComposer(renderer); this.lens = new LensPass(scene, camera); this.bloom = new UnrealBloomPass(new THREE.Vector2(256, 256), .22, .5, 1.1);
    this.composer.addPass(this.lens); this.composer.addPass(this.bloom); this.composer.addPass(new OutputPass()); this.on = true;
  }
  size(w, h, dpr) { this.composer.setPixelRatio(dpr); this.composer.setSize(w, h); this.dpr = dpr; }
  render(focus, amount, night) { if (!this.on) { this.r.setRenderTarget(null); this.r.render(this.scene, this.camera); return; } this.lens.u.focus.value = focus; this.lens.u.amount.value = amount * this.dpr; this.lens.u.limit.value = 5 * this.dpr + 1; this.bloom.strength = .1 + .3 * night; this.composer.render(); }
}
