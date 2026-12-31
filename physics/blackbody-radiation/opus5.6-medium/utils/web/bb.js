import {clamp,lerp} from './util.js';
const D=await(await fetch('/bb.json')).json();
export const RJ=D.rj;
// linear sRGB chromaticity (Y=1) and log10 luminance (cd/m2) of a black body
export function bb(T){const x=clamp((T-D.T0)/D.dT,0,D.bb.length-1.001),i=Math.floor(x),f=x-i;return D.bb[i].map((v,k)=>lerp(v,D.bb[i+1][k],f))}
export function wl(l){if(l<380||l>780)return[0,0,0];const x=clamp((l-380)/5,0,D.spec.length-1.001),i=Math.floor(x),f=x-i;return D.spec[i].map((v,k)=>lerp(v,D.spec[i+1][k],f))}
// display colour for a wave of wavelength l (nm), with muted stand-ins for the invisible
export function band(l){const c=wl(clamp(l,405,645)).slice();const m=Math.max(...c);let v=c.map(x=>.02+.98*Math.max(0,x)/m);{const q=clamp((l-598)/27);v=v.map((x,k)=>lerp(x,[1,.035,.02][k],q))}const ir=[.40,.035,.03],uv=[.36,.30,.62];const a=clamp((l-690)/110),b=clamp((400-l)/28);return v.map((x,k)=>lerp(lerp(x,ir[k],a),uv[k],b))}
export const css=(c,a=1)=>`rgba(${c.map(x=>Math.round(255*Math.pow(clamp(x),1/2.2))).join(',')},${a})`;
export const planck=x=>x<1e-4?1:x/Math.expm1(x);
export const C2=1.438777e7; // nm K
