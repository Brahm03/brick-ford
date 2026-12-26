// Wraps the exported models as JSON, because some hosts do not serve .glb files. Run "gltf-transform quantize" first.
import fs from 'fs';
for (const g of ['common', 'old', 'new']) fs.writeFileSync(`web/models/${g}-2.json`, JSON.stringify({ glb: fs.readFileSync(`/tmp/q_${g}.glb`).toString('base64') }));
