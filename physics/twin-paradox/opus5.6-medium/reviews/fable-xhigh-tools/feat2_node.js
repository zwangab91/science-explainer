const fs = require('fs'); const { summarize2, wordStats } = require('./feat2.js');
const F = JSON.parse(fs.readFileSync(process.argv[2]));
console.log(JSON.stringify(summarize2(F, 0, 1e9), null, 0));
if (process.argv[3]) { const W = JSON.parse(fs.readFileSync(process.argv[3])).map(o => [Math.round(o.t * 1000), o.w]); console.log(JSON.stringify(wordStats(W, 4, 729, 20))); console.log(JSON.stringify(wordStats(W, 4, 729, 10))); }
