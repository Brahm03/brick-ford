cd /home/claude/city/blender
for n in ${@:-uz us uk}; do NAT=$n python3 build.py > build_$n.log 2>&1 || tail -5 build_$n.log; for e in old new; do (cd .. && npx gltf-transform quantize raw_$n-$e.glb /tmp/q_$n-$e.glb --quantize-normal 8 --quantize-texcoord 10 --quantize-position 14 >/tmp/q.log 2>&1 || tail -3 /tmp/q.log); done; done
cd /home/claude/city && node packs.mjs ${@:-uz us uk}
