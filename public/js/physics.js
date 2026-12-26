// Rigid bodies (Rapier). 1 stud is about 0.3 m at city scale, so real gravity is 32 studs/s2.
import * as THREE from 'three';
let R = null;
const M = new THREE.Matrix4(), P = new THREE.Vector3(), Q = new THREE.Quaternion(), S = new THREE.Vector3();
const G = 32, LIMIT = 750;

export class Physics {
  constructor(pool, fx) { this.pool = pool; this.fx = fx; this.live = []; this.walls = new Map(); this.acc = 0; this.wind = 0; }
  async init() {
    try { R = await import('rapier'); R = R.default?.init ? R.default : R; await R.init(); this.w = new R.World({ x: 0, y: -G, z: 0 });
      this.ground = new Map(); this.ok = true;
    } catch (e) { console.warn('Physics engine unavailable, using simple falling', e); this.ok = false; }
  }
  /** Solid ground only where there is land; elsewhere bricks sink into the sea. */
  land(tiles, size) { if (!this.ok) return; const want = new Set(tiles.map(t => t[0])); for (const [k, c] of this.ground) if (!want.has(k)) { this.w.removeCollider(c, false); this.ground.delete(k); } for (const [k, x, z] of tiles) if (!this.ground.has(k)) this.ground.set(k, this.w.createCollider(R.ColliderDesc.cuboid(size / 2, 1, size / 2).setTranslation(x, -1, z).setFriction(.75).setRestitution(.12))); }
  /** Standing building: debris bounces off it. */
  wall(id, x, z, w, h, d) { if (!this.ok) return; this.unwall(id); this.walls.set(id, this.w.createCollider(R.ColliderDesc.cuboid(w / 2, h / 2, d / 2).setTranslation(x, h / 2, z).setFriction(.6))); }
  unwall(id) { const c = this.walls.get(id); if (c) { this.w.removeCollider(c, true); this.walls.delete(id); } }

  /** brick: {shape,w,h,d,rot,mat,color}, matrix: its base-centred transform. */
  spawn(brick, matrix, vel, spin, life = 8) {
    matrix.decompose(P, Q, S); const c = new THREE.Vector3(0, brick.h / 2, 0).applyQuaternion(Q).add(P);
    while (this.live.length >= LIMIT) this.kill(this.live[0]);
    const o = { ...brick, item: this.pool.add(brick.shape, brick.w, brick.h, brick.d, brick.rot, brick.mat, matrix, brick.color), life, p: c, q: Q.clone(), v: vel.clone(), a: spin.clone(), k: 1 };
    if (this.ok) {
      const b = this.w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(c.x, c.y, c.z).setRotation(Q).setLinvel(vel.x, vel.y, vel.z).setAngvel(spin).setAngularDamping(.25).setCcdEnabled(brick.ball || false));
      const g = .965, long = brick.rot >= 4, r = brick.w / 2 * g; let cd;
      if (brick.shape === 5) cd = R.ColliderDesc.ball(brick.w / 2); else if (brick.shape === 3 || brick.shape === 4) { const half = (long ? brick.d : brick.h) / 2 * g; cd = brick.shape === 4 && !long ? R.ColliderDesc.cone(half, r) : R.ColliderDesc.cylinder(half, r); if (brick.rot === 4) cd.setRotation({ x: .7071, y: 0, z: 0, w: .7071 }); if (brick.rot === 5) cd.setRotation({ x: 0, y: 0, z: .7071, w: .7071 }); }
      else cd = R.ColliderDesc.cuboid(brick.w / 2 * g, brick.h / 2 * g, brick.d / 2 * g);
      cd.setDensity(brick.density || 1).setFriction(.5).setRestitution(.18); this.w.createCollider(cd, b); o.body = b;
    }
    this.live.push(o); return o;
  }
  kill(o) { o.item.batch.remove(o.item); if (o.body) this.w.removeRigidBody(o.body); this.live.splice(this.live.indexOf(o), 1); }
  clear() { while (this.live.length) this.kill(this.live[0]); }
  step(dt) {
    if (!this.live.length) return; this.acc = Math.min(this.acc + dt, .05); let hit = 0;
    while (this.acc >= 1 / 60) { this.acc -= 1 / 60; if (this.ok) { if (this.shake > 0) for (const o of this.live) if (Math.random() < .08) o.body.applyImpulse({ x: (Math.random() - .5) * o.body.mass() * 14, y: Math.random() * o.body.mass() * 4, z: (Math.random() - .5) * o.body.mass() * 14 }, true); this.w.step(); } }
    for (const o of [...this.live]) {
      if (o.body) { const t = o.body.translation(), r = o.body.rotation(), v = o.body.linvel(); if (o.v.y < -9 && v.y > -3) hit = Math.max(hit, -o.v.y * o.w * o.d); o.v.set(v.x, v.y, v.z); o.p.set(t.x, t.y, t.z); o.q.set(r.x, r.y, r.z, r.w); }
      else { o.v.y -= G * dt; o.p.addScaledVector(o.v, dt); if (o.p.y < o.h / 2) { o.p.y = o.h / 2; if (o.v.y < -4) hit = 10; o.v.y *= -.25; o.v.x *= .7; o.v.z *= .7; o.a.multiplyScalar(.6); } o.q.multiply(new THREE.Quaternion(o.a.x * dt / 2, o.a.y * dt / 2, o.a.z * dt / 2, 1)).normalize(); }
      if (o.p.y < -1 && !o.wet) { o.wet = true; this.fx.splash?.(o.p, o.w); if (o.body) { o.body.setLinearDamping(5); o.body.setAngularDamping(4); o.body.setGravityScale(.25, true); } }
      o.life -= dt; if (o.life < 0 || o.p.y < -6) { o.k -= dt * 1.6; if (o.k <= 0 || o.p.y < -6) { this.kill(o); continue; } }
      P.set(0, -o.h / 2 * o.k, 0).applyQuaternion(o.q).add(o.p); o.item.batch.set(o.item, M.compose(P, o.q, S.setScalar(o.k)));
    }
    if (hit) this.fx.thud?.(Math.min(1, hit / 60));
  }
}
