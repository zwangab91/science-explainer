// voicestats.js - rhythm and pitch statistics of a narration track.
// Written for the independent review of the twin paradox film (Fable, 1 Jan 2027).
// The same routine was run on the finished film and on the reference video, so the numbers can be compared.
//
// Use:   ffmpeg -i narration_or_film.wav -ac 1 -ar 16000 -c:a pcm_s16le mono16k.wav
//        node run_voicestats.js mono16k.wav [start_seconds] [end_seconds]
//
// What it reports (all from the sound alone):
//   pauses  : silences of 0.15 s or more (1-5 kHz band, threshold 12 dB under the 75th percentile level)
//   runs    : stretches of speech between pauses of 0.25 s or more
//   pitch   : median pitch, and the 5th to 95th percentile spread in semitones
//   phrases : per run: spread of median pitch from run to run, pitch span inside a run, level spread
//
// Measured on 1 Jan 2027 (film = Kokoro narration in the 12:17 cut; reference = 3Blue1Brown, human voice):
//                                         film     reference
//   share of time silent                  27.8 %   16.8 %
//   median pause                          0.48 s   0.32 s
//   stops of 0.45 s or more, per minute   18.0     6.5
//   median unbroken run of speech         1.35 s   2.52 s
//   pitch spread, 5th-95th percentile     9.6 st   13.4 st
//   run-to-run SD of median pitch         1.34 st  2.05 st
//   longest silence                       1.49 s   3.42 s
// These are proxies. A track can pass them and still sound wrong; a person has to listen.
function voiceStats(x, fs, opt) {
  opt = opt || {};
  const N = x.length, hop = Math.round(fs * 0.01), nF = Math.floor(N / hop) - 4;
  // --- biquad helpers (RBJ cookbook, Butterworth Q) ---
  function biquad(type, f0) {
    const w = 2 * Math.PI * f0 / fs, c = Math.cos(w), s = Math.sin(w), al = s / (2 * Math.SQRT1_2);
    let b0, b1, b2; const a0 = 1 + al, a1 = -2 * c, a2 = 1 - al;
    if (type === 'hp') { b0 = (1 + c) / 2; b1 = -(1 + c); b2 = (1 + c) / 2; } else { b0 = (1 - c) / 2; b1 = 1 - c; b2 = (1 - c) / 2; }
    return [b0 / a0, b1 / a0, b2 / a0, a1 / a0, a2 / a0];
  }
  function run(inp, co) { const o = new Float32Array(inp.length); let x1 = 0, x2 = 0, y1 = 0, y2 = 0; const [b0, b1, b2, a1, a2] = co;
    for (let i = 0; i < inp.length; i++) { const xi = inp[i]; const y = b0 * xi + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2; x2 = x1; x1 = xi; y2 = y1; y1 = y; o[i] = y; } return o; }
  const xf = new Float32Array(N); for (let i = 0; i < N; i++) xf[i] = x[i] / 32768;
  // band 1-5 kHz (two cascaded sections each way) for speech/pause decisions
  let b = run(run(xf, biquad('hp', 1000)), biquad('hp', 1000)); const fhi = Math.min(5000, fs * 0.45); b = run(run(b, biquad('lp', fhi)), biquad('lp', fhi));
  const E = new Float32Array(nF), L = new Float32Array(nF);
  for (let k = 0; k < nF; k++) { let s = 0, s2 = 0; const a = k * hop; for (let i = a; i < a + 2 * hop; i++) { s += b[i] * b[i]; } for (let i = a; i < a + 4 * hop && i < N; i++) { s2 += xf[i] * xf[i]; }
    E[k] = 10 * Math.log10(s / (2 * hop) + 1e-12); L[k] = 10 * Math.log10(s2 / (4 * hop) + 1e-12); }
  const sorted = Float32Array.from(E).sort(); const q = p => sorted[Math.min(nF - 1, Math.floor(p * nF))];
  const ref = q(0.75);                      // level of ordinary speech in the band
  const thr = (opt.thrAbs !== undefined) ? opt.thrAbs : ref - (opt.drop || 12);
  const hist = []; for (let d = -70; d <= -10; d += 2) { let c = 0; for (let k = 0; k < nF; k++) if (E[k] >= d && E[k] < d + 2) c++; hist.push(Math.round(c / nF * 1000)); }
  // speech mask with gap closing (<0.10 s) and blip removal (<0.05 s)
  const m = new Uint8Array(nF); for (let k = 0; k < nF; k++) m[k] = E[k] > thr ? 1 : 0;
  function segs(val) { const o = []; let a = -1; for (let k = 0; k <= nF; k++) { const v = k < nF && m[k] === val; if (v && a < 0) a = k; if (!v && a >= 0) { o.push([a, k]); a = -1; } } return o; }
  for (const [a, e] of segs(0)) if (e - a < 10) m.fill(1, a, e);
  for (const [a, e] of segs(1)) if (e - a < 5) m.fill(0, a, e);
  const t0 = opt.t0 || 0, t1 = opt.t1 || N / fs;
  const sil = segs(0).map(([a, e]) => [a * 0.01, e * 0.01]).filter(([a, e]) => a > t0 && e < t1);
  const P = sil.map(([a, e]) => e - a).filter(d => d >= 0.15);
  const edges = [0.15, 0.25, 0.35, 0.45, 0.55, 0.7, 0.85, 1.0, 1.25, 1.5, 2, 3, 5, 1e9];
  const ph = edges.slice(0, -1).map((lo, i) => P.filter(d => d >= lo && d < edges[i + 1]).length);
  const Ps = P.slice().sort((a, b) => a - b); const pq = p => Ps.length ? Ps[Math.min(Ps.length - 1, Math.floor(p * Ps.length))] : 0;
  const span = t1 - t0, silTot = P.reduce((a, b) => a + b, 0);
  // --- pitch: low-pass 900 Hz, decimate to about 8 kHz, normalised autocorrelation, 40 ms window, 10 ms hop ---
  const dec = Math.max(1, Math.round(fs / 8000)), fd = fs / dec; let lp = run(run(xf, biquad('lp', 900)), biquad('lp', 900));
  const M = Math.floor(N / dec), y = new Float32Array(M); for (let i = 0; i < M; i++) y[i] = lp[i * dec];
  const win = Math.round(fd * 0.04), hp2 = Math.round(fd * 0.01);
  const nP = Math.floor((M - win - Math.ceil(fd / 60) - 2) / hp2); let F0 = new Float32Array(nP);
  function track(fmin, fmax, vth) { const lmin = Math.max(2, Math.floor(fd / fmax)), lmax = Math.ceil(fd / fmin); const out = new Float32Array(nP); const r = new Float32Array(lmax + 2);
    for (let k = 0; k < nP; k++) { const a = k * hp2; if (!m[Math.min(nF - 1, k)]) continue;
      let e0 = 0; for (let i = 0; i < win; i++) e0 += y[a + i] * y[a + i]; if (e0 < 1e-6) continue;
      let best = 0, bl = 0;
      for (let l = lmin - 1; l <= lmax + 1; l++) { let s = 0, e1 = 0; for (let i = 0; i < win; i++) { s += y[a + i] * y[a + i + l]; e1 += y[a + i + l] * y[a + i + l]; } r[l] = s / Math.sqrt(e0 * e1 + 1e-12); }
      for (let l = lmin; l <= lmax; l++) { if (r[l] > r[l - 1] && r[l] >= r[l + 1]) { const v = r[l] * (1 - 0.15 * l / lmax); if (v > best) { best = v; bl = l; } } }
      if (bl && r[bl] > vth) { const den = 2 * (r[bl - 1] - 2 * r[bl] + r[bl + 1]); const d = den ? (r[bl - 1] - r[bl + 1]) / den : 0; out[k] = fd / (bl + d); } }
    return out; }
  const first = track(opt.fmin || 70, opt.fmax || 450, 0.6); const tmp = []; for (let k = 0; k < nP; k++) if (first[k] > 0) tmp.push(first[k]); tmp.sort((p, q2) => p - q2);
  const rough = tmp[Math.floor(tmp.length / 2)];
  F0 = track(rough / 1.75, rough * 1.9, 0.6);   // second pass: stay within about an octave of the speaker's median
  const voiced = []; for (let k = 0; k < nP; k++) if (F0[k] > 0 && k * 0.01 > t0 && k * 0.01 < t1) voiced.push(F0[k]);
  const vs = Float32Array.from(voiced).sort(); const fq = p => vs[Math.min(vs.length - 1, Math.floor(p * vs.length))]; const f0med = fq(0.5);
  const st = f => 12 * Math.log2(f / f0med);
  // --- phrases: runs of speech between pauses >= 0.25 s ---
  const big = sil.filter(([a, e]) => e - a >= 0.25); const runs = []; let prev = t0; for (const [a, e] of big) { if (a - prev >= 0.3) runs.push([prev, a]); prev = e; } if (t1 - prev >= 0.3) runs.push([prev, t1]);
  const PR = [];
  for (const [a, e] of runs) { const ka = Math.round(a * 100), ke = Math.min(nP, Math.round(e * 100)); const f = []; const lv = []; let peaks = 0;
    for (let k = ka; k < ke; k++) { if (F0[k] > 0) f.push(st(F0[k])); if (m[k]) lv.push(L[k]); }
    if (f.length < 12 || e - a < 0.6) continue; f.sort((p, q2) => p - q2); lv.sort((p, q2) => p - q2);
    // syllable nuclei: local maxima of the smoothed level, at least 2 dB above the preceding dip, in voiced frames
    const sm = []; for (let k = ka; k < ke; k++) { let s = 0, c = 0; for (let j = -3; j <= 3; j++) { if (k + j >= 0 && k + j < nF) { s += L[k + j]; c++; } } sm.push(s / c); }
    let dip = sm[0]; for (let i = 1; i < sm.length - 1; i++) { if (sm[i] < dip) dip = sm[i]; if (sm[i] > sm[i - 1] && sm[i] >= sm[i + 1] && sm[i] - dip >= 2 && F0[ka + i] > 0) { peaks++; dip = sm[i]; } }
    let sp = 0; for (let k = ka; k < ke; k++) sp += m[k]; sp *= 0.01;
    PR.push({ a, d: e - a, med: f[Math.floor(f.length / 2)], span: f[Math.floor(f.length * 0.95)] - f[Math.floor(f.length * 0.05)], lev: lv[Math.floor(lv.length * 0.8)], rate: peaks / Math.max(0.2, sp) }); }
  const col = key => PR.map(p => p[key]); const mean = a => a.reduce((s, v) => s + v, 0) / a.length; const sd = a => { const mu = mean(a); return Math.sqrt(mean(a.map(v => (v - mu) * (v - mu)))); };
  const med = a => { const s = a.slice().sort((p, q2) => p - q2); return s[Math.floor(s.length / 2)]; };
  const rd = (v, n) => Math.round(v * Math.pow(10, n || 2)) / Math.pow(10, n || 2);
  return { fs, seconds: rd(span, 1), ref75: rd(ref, 1), thr: rd(thr, 1), hist,
    pauses: { n: P.length, perMin: rd(P.length / span * 60, 1), share: rd(silTot / span * 100, 1), median: rd(pq(0.5)), p10: rd(pq(0.1)), p25: rd(pq(0.25)), p75: rd(pq(0.75)), p90: rd(pq(0.9)), max: rd(Ps[Ps.length - 1] || 0), iqrOverMedian: rd((pq(0.75) - pq(0.25)) / (pq(0.5) || 1)), edges: edges.slice(0, -1), counts: ph,
      longest: sil.map(([a, e]) => [rd(e - a), rd(a, 1)]).sort((p, q2) => q2[0] - p[0]).slice(0, 12) },
    runs: { n: runs.length, medianDur: rd(med(runs.map(r => r[1] - r[0]))), p90Dur: rd(runs.map(r => r[1] - r[0]).sort((p, q2) => p - q2)[Math.floor(runs.length * 0.9)]), maxDur: rd(Math.max(...runs.map(r => r[1] - r[0]))) },
    pitch: { medianHz: rd(f0med, 0), p5st: rd(st(fq(0.05)), 1), p95st: rd(st(fq(0.95)), 1), voicedShare: rd(voiced.length / (span * 100) * 100, 0) },
    phrases: { n: PR.length, medPitchSD: rd(sd(col('med'))), spanMean: rd(mean(col('span')), 1), spanSD: rd(sd(col('span')), 1), levelSD: rd(sd(col('lev'))), levelRange: rd(Math.max(...col('lev')) - Math.min(...col('lev')), 1), rateMean: rd(mean(col('rate'))), rateCV: rd(sd(col('rate')) / mean(col('rate')) * 100, 1) } };
}
if (typeof module !== 'undefined') module.exports = voiceStats;
