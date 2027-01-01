// usage: node feat_node.js file.raw(f32le mono) sr outjson [t0 t1 ...pairs]
const fs = require('fs'); const { makeFeat, summarize } = require('./feat.js');
const [,, file, srs, out, ...rest] = process.argv; const sr = +srs;
const b = fs.readFileSync(file); const x = new Float32Array(b.buffer, b.byteOffset, b.length / 4);
const F = makeFeat(sr); const CH = 48000; for (let i = 0; i < x.length; i += CH) F.push(x.subarray(i, Math.min(x.length, i + CH)));
const res = { frames: F.rms.length, whole: summarize(F, 0, 1e9) };
for (let i = 0; i + 1 < rest.length; i += 2) res[`${rest[i]}-${rest[i + 1]}`] = summarize(F, +rest[i], +rest[i + 1]);
fs.writeFileSync(out, JSON.stringify(res, null, 1));
fs.writeFileSync(out.replace('.json', '.frames.json'), JSON.stringify({ rms: Array.from(F.rms, v => Math.round(v * 10) / 10), f0: Array.from(F.f0, v => Math.round(v * 10) / 10), clar: Array.from(F.clar, v => Math.round(v * 100) / 100) }));
console.log(JSON.stringify(res.whole));
