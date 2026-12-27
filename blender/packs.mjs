// One file per nation and era: models, brick lists for building and collapse, and colours.
import fs from 'fs'; import zlib from 'zlib';
for (const n of process.argv.slice(2)) for (const e of ['old', 'new']) { const i = JSON.parse(fs.readFileSync(`info_${n}-${e}.json`)), s = JSON.stringify({ glb: fs.readFileSync(`/tmp/q_${n}-${e}.glb`).toString('base64'), t: i.t, colors: i.colors }); fs.writeFileSync(`web/models/${n}-${e}-1.json`, s); console.log(n, e, (s.length / 1e6).toFixed(2), 'MB,', (zlib.gzipSync(s).length / 1e6).toFixed(2), 'MB sent,', Object.keys(i.t).length, 'models'); }
