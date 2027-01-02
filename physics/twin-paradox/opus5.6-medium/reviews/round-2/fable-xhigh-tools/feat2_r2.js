// round-2 driver: node feat2_r2.js frames.json [words.json t0 t1]
const fs = require('fs'); const { summarize2, wordStats } = require('./feat2.js');
const F = JSON.parse(fs.readFileSync(process.argv[2]));
console.log(JSON.stringify(summarize2(F, 0, 1e9)));
if (process.argv[3]) { const W = JSON.parse(fs.readFileSync(process.argv[3])).map(o => [Math.round(o.t * 1000), o.w]); const t0 = +process.argv[4], t1 = +process.argv[5];
  console.log(JSON.stringify(wordStats(W, t0, t1, 20))); console.log(JSON.stringify(wordStats(W, t0, t1, 10))); }
