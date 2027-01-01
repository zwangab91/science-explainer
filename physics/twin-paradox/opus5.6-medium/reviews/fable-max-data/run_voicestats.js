// node run_voicestats.js mono16k.wav [start_seconds] [end_seconds]   (16-bit PCM, mono, 16 kHz)
const fs = require('fs'); const voiceStats = require('./voicestats.js');
const file = process.argv[2]; if (!file) { console.error('usage: node run_voicestats.js mono16k.wav [t0] [t1]'); process.exit(1); }
const buf = fs.readFileSync(file);
let off = 12, dataOff = 0, dataLen = 0, ch = 1, sr = 16000, bits = 16;
while (off < buf.length - 8) { const id = buf.toString('ascii', off, off + 4), sz = buf.readUInt32LE(off + 4);
  if (id === 'fmt ') { ch = buf.readUInt16LE(off + 10); sr = buf.readUInt32LE(off + 12); bits = buf.readUInt16LE(off + 22); }
  if (id === 'data') { dataOff = off + 8; dataLen = Math.min(sz, buf.length - off - 8); break; }
  off += 8 + sz + (sz % 2); }
if (ch !== 1 || bits !== 16) { console.error('need 16-bit mono PCM; got', ch, 'channels,', bits, 'bits'); process.exit(1); }
const x = new Int16Array(buf.buffer.slice(buf.byteOffset + dataOff, buf.byteOffset + dataOff + dataLen - (dataLen % 2)));
const opt = { drop: 12 }; if (process.argv[3]) opt.t0 = parseFloat(process.argv[3]); if (process.argv[4]) opt.t1 = parseFloat(process.argv[4]);
const r = voiceStats(x, sr, opt);
const c = r.pauses.counts, stops = c.slice(3).reduce((a, b) => a + b, 0);
console.log(JSON.stringify(r, null, 1));
console.log('\nsummary: silent ' + r.pauses.share + ' % | median pause ' + r.pauses.median + ' s | stops >= 0.45 s per minute ' + (stops / r.seconds * 60).toFixed(1) +
  ' | median run ' + r.runs.medianDur + ' s | pitch spread ' + (r.pitch.p95st - r.pitch.p5st).toFixed(1) + ' st | run-to-run pitch SD ' + r.phrases.medPitchSD + ' st | longest silence ' + r.pauses.max + ' s');
