// Phrase-level prosody statistics. Works on frame arrays {rms[], f0[], clar[]} at 100 frames/s. Same code for film (node) and reference (browser page).
function summarize2(F, t0, t1) {
  const q = (a, p) => { if (!a.length) return NaN; const b = Array.from(a).sort((x, y) => x - y); const i = (b.length - 1) * p; const lo = Math.floor(i), hi = Math.ceil(i); return b[lo] + (b[hi] - b[lo]) * (i - lo); };
  const mean = a => a.reduce((s, v) => s + v, 0) / (a.length || 1);
  const sd = a => { const m = mean(a); return Math.sqrt(mean(a.map(v => (v - m) * (v - m)))); };
  const r2 = v => Math.round(v * 100) / 100;
  const i0 = Math.max(0, Math.floor(t0 * 100)), i1 = Math.min(F.rms.length, Math.floor(t1 * 100));
  const rms = F.rms.slice(i0, i1), f0 = F.f0.slice(i0, i1), cl = F.clar.slice(i0, i1); const n = rms.length;
  const sm = rms.map((_, i) => { let s = 0, c = 0; for (let k = Math.max(0, i - 2); k <= Math.min(n - 1, i + 2); k++) { s += Math.pow(10, rms[k] / 10); c++; } return 10 * Math.log10(s / c); });
  const top = q(sm, 0.9), thr = top - 25;
  const isV = i => cl[i] >= 0.6 && sm[i] > thr && f0[i] >= 70 && f0[i] <= 320;
  const allst = []; for (let i = 0; i < n; i++) if (isV(i)) allst.push(12 * Math.log2(f0[i] / 100));
  const gmed = q(allst, 0.5);
  // segment into phrases
  const segs = []; let run = 0, start = -1;
  for (let i = 0; i <= n; i++) {
    const quiet = i >= n || sm[i] < thr;
    if (quiet) { run++; if (run === 18 && start >= 0) { segs.push([start, i - 17]); start = -1; } }
    else { if (start < 0) start = i; run = 0; }
  }
  if (start >= 0) segs.push([start, n]);
  const ph = [];
  for (const [a, b] of segs) {
    if (b - a < 50) continue;
    const st = []; for (let i = a; i < b; i++) if (isV(i)) st.push(12 * Math.log2(f0[i] / 100) - gmed);
    if (st.length < 25) continue;
    const med = q(st, 0.5); const k = Math.max(3, Math.floor(st.length * 0.2));
    const on = q(st.slice(0, k), 0.5), off = q(st.slice(-k), 0.5);
    const con = []; for (let c = 0; c < 8; c++) { const s = st.slice(Math.floor(c * st.length / 8), Math.floor((c + 1) * st.length / 8)); con.push(q(s, 0.5) - med); }
    // syllable-nucleus proxy: level peaks >= 2 dB above preceding dip, >= 80 ms apart, voiced nearby
    let peaks = 0, lastPeak = -100, dip = sm[a];
    for (let i = a + 1; i < b - 1; i++) {
      if (sm[i] < dip) dip = sm[i];
      if (sm[i] >= sm[i - 1] && sm[i] > sm[i + 1] && sm[i] - dip >= 2 && i - lastPeak >= 8 && cl[i] >= 0.45 && sm[i] > top - 18) { peaks++; lastPeak = i; dip = sm[i]; }
    }
    ph.push({ dur: (b - a) / 100, med, range: q(st, 0.95) - q(st, 0.05), on, off, con, rate: peaks / ((b - a) / 100), peak: q(sm.slice(a, b), 0.95) });
  }
  const cons = ph.map(p => p.con); const mc = []; for (let c = 0; c < 8; c++) mc.push(mean(cons.map(v => v[c])));
  let ssT = 0, ssR = 0; for (const v of cons) for (let c = 0; c < 8; c++) { ssT += v[c] * v[c]; ssR += (v[c] - mc[c]) * (v[c] - mc[c]); }
  // mean pairwise correlation of contours (sampled)
  const corr = (u, v) => { const mu = mean(u), mv = mean(v); let a = 0, b = 0, c = 0; for (let i = 0; i < u.length; i++) { a += (u[i] - mu) * (v[i] - mv); b += (u[i] - mu) ** 2; c += (v[i] - mv) ** 2; } return a / Math.sqrt(b * c + 1e-9); };
  let cs = 0, cn = 0; for (let i = 0; i < cons.length; i += 1) for (let j = i + 1; j < cons.length; j += 3) { cs += corr(cons[i], cons[j]); cn++; }
  const drop = ph.map(p => p.off - p.on);
  return { phrases: ph.length, global_median_hz: r2(100 * Math.pow(2, gmed / 12)),
    phrase_dur_mean: r2(mean(ph.map(p => p.dur))), phrase_dur_cv: r2(sd(ph.map(p => p.dur)) / mean(ph.map(p => p.dur))), phrase_dur_p10: r2(q(ph.map(p => p.dur), 0.1)), phrase_dur_p90: r2(q(ph.map(p => p.dur), 0.9)),
    phrase_median_sd_st: r2(sd(ph.map(p => p.med))), phrase_range_mean_st: r2(mean(ph.map(p => p.range))), phrase_range_sd_st: r2(sd(ph.map(p => p.range))),
    end_minus_start_mean_st: r2(mean(drop)), end_minus_start_sd_st: r2(sd(drop)), frac_falling_gt2st: r2(drop.filter(d => d < -2).length / drop.length), frac_rising_gt2st: r2(drop.filter(d => d > 2).length / drop.length), frac_flat: r2(drop.filter(d => Math.abs(d) <= 2).length / drop.length),
    mean_contour_st: mc.map(r2), contour_var_explained_by_mean: r2(1 - ssR / ssT), contour_mean_pairwise_corr: r2(cs / cn),
    syl_rate_mean: r2(mean(ph.map(p => p.rate))), syl_rate_cv: r2(sd(ph.map(p => p.rate)) / mean(ph.map(p => p.rate))), phrase_peak_level_sd_dB: r2(sd(ph.map(p => p.peak))) };
}
// word-timing statistics from [ms, word] onsets
function wordStats(words, t0, t1, winSec) {
  const mean = a => a.reduce((s, v) => s + v, 0) / (a.length || 1); const sd = a => { const m = mean(a); return Math.sqrt(mean(a.map(v => (v - m) * (v - m)))); };
  const r2 = v => Math.round(v * 100) / 100;
  const w = words.filter(x => x[0] / 1000 >= t0 && x[0] / 1000 < t1 && !/^[\[>]/.test(x[1]) && !/\]$/.test(x[1]));
  const rates = []; for (let t = t0; t + winSec <= t1; t += winSec) rates.push(w.filter(x => x[0] / 1000 >= t && x[0] / 1000 < t + winSec).length * 60 / winSec);
  const gaps = []; for (let i = 1; i < w.length; i++) gaps.push((w[i][0] - w[i - 1][0]) / 1000);
  const big = g => gaps.filter(v => v >= g).length;
  return { words: w.length, span_s: r2(t1 - t0), wpm_overall: r2(w.length * 60 / (t1 - t0)), win_s: winSec, wpm_win_mean: r2(mean(rates)), wpm_win_sd: r2(sd(rates)), wpm_win_cv: r2(sd(rates) / mean(rates)), wpm_win_min: Math.min(...rates), wpm_win_max: Math.max(...rates),
    onset_gaps_ge_1s: big(1), ge_1p5s: big(1.5), ge_2s: big(2), ge_3s: big(3), per_min_ge_1p5s: r2(big(1.5) * 60 / (t1 - t0)), max_gap: r2(Math.max(...gaps)) };
}
if (typeof module !== 'undefined') module.exports = { summarize2, wordStats };
