// Free-electron photoemission from sodium: work function 2.36 eV, Fermi energy 3.24 eV, 300 K.
import {rng} from './util.js';
export const PHI=2.36,EF=3.24,KT=.02585,HC=1239.842;
export const hf=l=>HC/l;
export function sampler(seed){const r=rng(seed);
 // returns null (stays in metal) or {K, ct, ph}: kinetic energy outside (eV), cos of exit angle, azimuth. Energy and parallel momentum conserved.
 return lam=>{let E;for(;;){E=r()*(EF+.6);if(r()*Math.sqrt(EF+.6)<Math.sqrt(E)/(1+Math.exp((E-EF)/KT)))break}
  const e=E+hf(lam),mu=2*r()-1,ph=r()*6.2832,n=e*mu*mu;if(mu<=0||n<=EF+PHI)return null;const K=e-EF-PHI;return{K,ct:Math.sqrt((n-EF-PHI)/K),ph}}}
const Y={};export function yieldAt(lam){const k=Math.round(lam);if(Y[k]!=null)return Y[k];
 // escape probability by quadrature (deterministic)
 let a=0,b=0;for(let i=0;i<1500;i++){const E=(i+.5)/1500*(EF+.6),w=Math.sqrt(E)/(1+Math.exp((E-EF)/KT));b+=w;const e=E+hf(k),q=(EF+PHI)/e;if(q<1)a+=w*.5*(1-Math.sqrt(q))}return Y[k]=a/b}
export function condSampler(seed){const r=rng(seed);const C={};
 return lam=>{const k=Math.round(lam);if(!C[k]){let m=0,c=[];for(let i=0;i<600;i++){const E=(i+.5)/600*(EF+.6),e=E+hf(k),q=(EF+PHI)/e;m+=q<1?Math.sqrt(E)/(1+Math.exp((E-EF)/KT))*(1-Math.sqrt(q)):0;c.push(m)}C[k]=c}
  const c=C[k],x=r()*c[599];let i=0;while(c[i]<x)i++;const E=(i+r())/600*(EF+.6),e=E+hf(k),q=Math.min(.999999,(EF+PHI)/e),mu=Math.sqrt(q)+(1-Math.sqrt(q))*r();const K=Math.max(1e-4,e-EF-PHI);return{K,ct:Math.sqrt(Math.max(0,Math.min(1,(e*mu*mu-EF-PHI)/K))),ph:r()*6.2832}}}
// display colour (linear RGB) of a wavelength in nm
export function rgb(l){let r=0,g=0,b=0;if(l<440){r=(440-l)/70;b=1}else if(l<490){g=(l-440)/50;b=1}else if(l<510){g=1;b=(510-l)/20}else if(l<580){r=(l-510)/70;g=1}else if(l<645){r=1;g=(645-l)/65}else r=1;
 return [Math.min(1,r)*1+.0,g*.85,b].map(x=>Math.min(1,Math.max(0,x))).map((x,i)=>x+[.0,.03,.02][i])}
export const css=l=>{const c=rgb(l).map(x=>Math.round(255*Math.pow(x,1/2.2)*.97));return`rgb(${c})`};
