// Shared prosody feature extractor. Same code runs in the browser page (reference video) and in node (the film).
// Input: mono float samples at sample rate sr. Decimates to ~12 kHz, then per 10 ms hop: RMS (dB) and F0 by normalized autocorrelation.
function makeFeat(sr) {
  const dec = Math.round(sr / 12000); const fs = sr / dec;
  const hop = Math.round(fs * 0.010), win = Math.round(fs * 0.040);
  const minLag = Math.floor(fs / 320), maxLag = Math.ceil(fs / 65);
  let acc = 0, cnt = 0; const buf = []; const rms = [], f0 = [], clar = [];
  let lp = 0;
  function frame() {
    const x = buf.slice(0, win);
    let m = 0; for (let i = 0; i < win; i++) m += x[i]; m /= win;
    let e = 0; for (let i = 0; i < win; i++) { x[i] -= m; e += x[i] * x[i]; }
    const r = 10 * Math.log10(e / win + 1e-12);
    let best = 0, bl = 0;
    if (e > 1e-9) {
      const ac = new Float32Array(maxLag + 2);
      for (let L = minLag - 1; L <= maxLag + 1; L++) {
        let s = 0, e1 = 0, e2 = 0; const n = win - L;
        for (let i = 0; i < n; i++) { s += x[i] * x[i + L]; e1 += x[i] * x[i]; e2 += x[i + L] * x[i + L]; }
        ac[L] = s / Math.sqrt(e1 * e2 + 1e-12);
      }
      // pick the first strong peak (avoid octave-down errors): highest peak, then prefer shorter lag within 0.9 of it
      let gmax = 0; for (let L = minLag; L <= maxLag; L++) if (ac[L] > ac[L - 1] && ac[L] >= ac[L + 1] && ac[L] > gmax) gmax = ac[L];
      for (let L = minLag; L <= maxLag; L++) if (ac[L] > ac[L - 1] && ac[L] >= ac[L + 1] && ac[L] >= 0.92 * gmax) { best = ac[L]; 
        const a = ac[L - 1], b = ac[L], c = ac[L + 1]; const d = (a - c) / (2 * (a - 2 * b + c) || 1); bl = L + d; break; }
    }
    rms.push(r); clar.push(best); f0.push(best > 0 ? fs / bl : 0);
  }
  return {
    push(s) {
      for (let i = 0; i < s.length; i++) {
        acc += s[i]; cnt++;
        if (cnt === dec) { buf.push(acc / dec); acc = 0; cnt = 0; if (buf.length >= win) { frame(); buf.splice(0, hop); } }
      }
    },
    rms, f0, clar, fs
  };
}
function q(a, p) { if (!a.length) return NaN; const b = Array.from(a).sort((x, y) => x - y); const i = (b.length - 1) * p; const lo = Math.floor(i), hi = Math.ceil(i); return b[lo] + (b[hi] - b[lo]) * (i - lo); }
function mean(a) { return a.reduce((s, v) => s + v, 0) / (a.length || 1); }
function sd(a) { const m = mean(a); return Math.sqrt(mean(a.map(v => (v - m) * (v - m)))); }
function r2(v) { return Math.round(v * 100) / 100; }
// summarize frames in [t0, t1) seconds
function summarize(F, t0, t1) {
  const i0 = Math.max(0, Math.floor(t0 * 100)), i1 = Math.min(F.rms.length, Math.floor(t1 * 100));
  const rms = F.rms.slice(i0, i1), f0 = F.f0.slice(i0, i1), cl = F.clar.slice(i0, i1); const n = rms.length;
  // smoothed level (50 ms)
  const sm = rms.map((_, i) => { let s = 0, c = 0; for (let k = Math.max(0, i - 2); k <= Math.min(n - 1, i + 2); k++) { s += Math.pow(10, rms[k] / 10); c++; } return 10 * Math.log10(s / c); });
  const top = q(sm, 0.9);              // typical loud speech level
  const out = { seconds: r2(n / 100), top_dB: r2(top), floor_dB: r2(q(sm, 0.05)) };
  for (const drop of [20, 25]) {
    const thr = top - drop; const pauses = [], phrases = []; let run = 0, sp = 0;
    for (let i = 0; i <= n; i++) {
      const quiet = i < n && sm[i] < thr;
      if (quiet) { run++; } else { if (run >= 18) { pauses.push(run / 100); if (sp > 0) phrases.push(sp / 100); sp = 0; } else { sp += run; } run = 0; if (i < n) sp++; }
    }
    if (sp > 0) phrases.push(sp / 100);
    const tot = pauses.reduce((s, v) => s + v, 0);
    const bins = [0.18, 0.3, 0.45, 0.6, 0.8, 1.0, 1.5, 2.0, 3.0, 1e9]; const hist = new Array(bins.length - 1).fill(0);
    for (const p of pauses) for (let b = 0; b < bins.length - 1; b++) if (p >= bins[b] && p < bins[b + 1]) hist[b]++;
    out['pause_' + drop] = { n: pauses.length, per_min: r2(pauses.length / (n / 6000)), frac_time: r2(tot / (n / 100)), mean: r2(mean(pauses)), median: r2(q(pauses, 0.5)), p10: r2(q(pauses, 0.1)), p25: r2(q(pauses, 0.25)), p75: r2(q(pauses, 0.75)), p90: r2(q(pauses, 0.9)), max: r2(Math.max(0, ...pauses)), cv: r2(sd(pauses) / mean(pauses)),
      hist_bins: '0.18-0.3|0.3-0.45|0.45-0.6|0.6-0.8|0.8-1.0|1.0-1.5|1.5-2|2-3|3+', hist,
      phrase_n: phrases.length, phrase_mean: r2(mean(phrases)), phrase_median: r2(q(phrases, 0.5)), phrase_cv: r2(sd(phrases) / mean(phrases)), phrase_p90: r2(q(phrases, 0.9)) };
  }
  // pitch: voiced = clarity >= 0.6, level within 25 dB of top, f0 70..320
  const st = []; for (let i = 0; i < n; i++) if (cl[i] >= 0.6 && sm[i] > top - 25 && f0[i] >= 70 && f0[i] <= 320) st.push(12 * Math.log2(f0[i] / 100));
  const med = q(st, 0.5);
  out.pitch = { voiced_frac: r2(st.length / n), median_hz: r2(100 * Math.pow(2, med / 12)), sd_st: r2(sd(st)), p05_p95_range_st: r2(q(st, 0.95) - q(st, 0.05)), p25_p75_range_st: r2(q(st, 0.75) - q(st, 0.25)) };
  // level dynamics among speech frames
  const spk = sm.filter(v => v > top - 20); out.level = { sd_dB: r2(sd(spk)), p10_p90_dB: r2(q(spk, 0.9) - q(spk, 0.1)) };
  return out;
}
if (typeof module !== 'undefined') module.exports = { makeFeat, summarize, q, mean, sd, r2 };
